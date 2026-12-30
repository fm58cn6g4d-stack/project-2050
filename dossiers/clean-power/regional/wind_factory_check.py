"""Why the energy model falls short of the plan's wind and solar goals, and what closes the gap (DEC-2026-12-04-47).

Role: the arithmetic behind memo 12 (../memos/12-wind-factories.md). Runs a temporary copy of MOD-energy with the grid simulator's factory rule added; writes nothing and books nothing.
The rule (models/tools/grid/gridsim/industry.py; values read from models/tools/grid/data/industries.csv): makers add capacity when what buyers would pay for one more
unit, times the years of orders they can count on, is worth more than the factory. What buyers would pay comes from this engine's own demand: the extra cost at which
they would want no more than factories can make. The response is held to the range it was fitted on (QMAX), because the plan's prices go far beyond that record.
Status: a finished check on MOD-energy 0.6.0. MOD-energy 0.7.0 has the rule inside the model (makers.py), so this no longer runs on main: check out commit a86e82ac first.
Run: python3 dossiers/clean-power/regional/wind_factory_check.py [--years]
"""
import copy, csv, os, sys, tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_comparison as c      # noqa: E402
import energy_model_timing as t   # noqa: E402  (only its Debt class, which reads the budget as booked now)

m = c.m
TABLE = os.path.join(m.HERE, '..', 'grid', 'data', 'industries.csv')
GOAL = {2030: 70, 2033: 110, 2035: 140}
# From the grid simulator's session, December 29, 2026: wind's response was fitted on ratios (q) of about 1.1 to 3.2; the fastest quarter of wind areas grew 17% a year, a ratio of about 3.4.
QMAX = {'wind': 3.2, 'windzone': 3.4}
AREAS, AREA_TOP = 32.3, 0.25   # GW a year that wind developers in 55 areas start with (each area's best year, or 0.2 GW), and how far above normal they reached together in the simulator's plan run (2034: 53.1 of 42.0)
SLOW = {'all.response': 'low', 'all.lead': 'high', 'all.stretch': 'low', 'all.ahead': 'low'}


def table(sens):
    out = {}
    for r in csv.DictReader(open(TABLE, encoding='utf-8')):
        if r['chain'] in ('solar', 'wind', 'windzone'):
            out.setdefault(r['chain'], {})[r['key']] = float(r[sens.get(f"{r['chain']}.{r['key']}", sens.get(f"all.{r['key']}", 'value'))])
    return out


def rule(sens=None, start=None, orders=0, first=2029, years=2, areas=0, grants=0.3, qmax=QMAX, gmax=None, law=10, zones=AREAS):
    """The factory rule's settings. orders: GW a year of factory output that federal turbine orders bring, placed for `years` years from `first`. areas: GW a year added to what wind areas can take, each year 2029-33."""
    tab = table(sens or {})
    if start:
        tab['wind']['start'] = start * 1000
    pool = {'wind': {str(y): orders for y in range(first, first + years)}} if orders else {}
    if areas:
        pool['windzone'] = {str(y): areas for y in range(2029, 2034)}
    return {'makers': {**tab, 'credit': 2030, 'pub': grants, 'yearsLaw': law, 'yearsMkt': 5, 'expect': 2029, 'pool': pool, 'areas': zones, 'areaTop': AREA_TOP, 'qmax': qmax, 'gmax': gmax}}


PATCH = [
    ('bld = { want: wantS + wantW,',
     'bld = { wind: mW, wantWind: wantW, wantSolar: wantS, ceiling: w.vreCap ? w.vreCap[String(y + 1)] : null, turbines: KW, readyWind: readyW, readySolar: readyS, want: wantS + wantW,'),
    ('KS = w.k0.solar; KW = w.k0.wind; }',
     '''KS = w.k0.solar; KW = w.k0.wind; if (w.makers) { S.mk = {}; for (const n of ['solar', 'wind']) S.mk[n] = { K: w.makers[n].start / 1000, rent: 0, coming: {}, q: 0 }; if (w.makers.areas) S.mk.windzone = { K: w.makers.areas, rent: 0, coming: {}, q: 0 }; KW = Math.min(S.mk.wind.K * (1 + w.makers.wind.stretch), w.makers.areas ? w.makers.areas * (1 + (w.makers.areaTop || 0.25)) : 1e9); KS = S.mk.solar.K * (1 + w.makers.solar.stretch); } }'''),
    ('      KS = gk(mS, KS, w.kGrow.solar); KW = gk(mW, KW, w.kGrow.wind);',
     '''      if (w.makers) { const M = w.makers, MK = S.mk;
        const wantAt = (tech, x) => { const e2 = [effS, effW]; e2[tech] += x; const a = [Math.exp(-e2[0] / sc), Math.exp(-e2[1] / sc), ws[2], ws[3], ws[4]], as = a.reduce((p, q) => p + q, 0), ad = a[0] + a[1] + a[3] + a[4];
          return (need * a[tech] / as + w.dispSpeed * disp(e2[tech]) * a[tech] / ad) / ((tech ? w.cf.newWind : w.cf.newSolar) * 8.76); };
        const run = (nm, tech, used, avg, vf, cf, first) => { const T = M[nm], k = MK[nm], lead = nm === 'windzone' ? T.lead * (1 - 0.5 * phi) : T.lead, yb = y + 1, law = (pol.credits || pol.ces) && y >= M.expect;   // yb: the year the plants are built; makers decide at its end
          let lo = 0, hi = 400; const lim = avg; if (wantAt(tech, 0) > lim) { for (let i = 0; i < 40; i++) { const md = (lo + hi) / 2; if (wantAt(tech, md) > lim) lo = md; else hi = md; } } else hi = 0;
          const util = used / avg, now = first && (util > 0.8 || nm === 'windzone') ? hi * vf * mc * cf * 8.76 / w.fcr * 1000 : 0;             // $ a MW a buyer would pay above today's cost
          k.rent = 0.5 * k.rent + 0.5 * now; const open = Object.values(k.coming).reduce((a, b) => a + b, 0), busy = nm === 'windzone' ? clamp(util, 0, 1) : clamp((util - 0.8) / 0.2, 0, 1);
          const on45 = pol.credits && yb >= M.credit && yb <= 2039, old = yb > T.credit_ends ? 0 : ({ 2030: .75, 2031: .5, 2032: .25 }[yb] || 1), cr = (T.credit || 0) * (on45 ? 1 : old), pub = on45 && T.credit ? M.pub : 0;
          const yrs = law ? M.yearsLaw : M.yearsMkt, ann = (1 - Math.pow(1.12, -yrs)) / 0.12, left = Math.max(0, k.rent - T.price * T.slope * open / k.K);
          k.q = (left + cr) * ann / (T.capacity_cost * (1 - pub)); const g = Math.min((M.gmax && M.gmax[nm]) || 9, busy * T.response * Math.log(Math.max(1, Math.min(k.q, (M.qmax && M.qmax[nm]) || 1e9)))), plan = k.K + open;
          const up = Math.max(plan, Math.min(plan * (1 + g), nm === 'windzone' ? 1e9 : Math.max(plan, used * T.ahead))); const on = yb + Math.max(1, Math.round(lead)); k.coming[on] = (k.coming[on] || 0) + up - plan;
          if (M.pool && M.pool[nm]) { const p = M.pool[nm][String(yb)]; if (p) { const t = yb + Math.round(lead); k.coming[t] = (k.coming[t] || 0) + p; } }
          if (yb >= 2030) k.K = Math.max(k.K * (1 - T.idle_close * Math.max(0, 0.8 - util)), Math.min(k.K, 0.5 * (nm === 'windzone' ? M.areas : T.start / 1000)));
          k.K += k.coming[yb + 1] || 0; delete k.coming[yb + 1]; };
        const cF = MK.wind.K * (1 + M.wind.stretch), cA = M.areas ? MK.windzone.K * (1 + (M.areaTop || 0.25)) : 1e9;
        run('solar', 0, mS, MK.solar.K, vfS, w.cf.newSolar, true); run('wind', 1, mW, MK.wind.K, vfW, w.cf.newWind, true); if (M.areas) run('windzone', 1, mW, MK.windzone.K, vfW, w.cf.newWind, true);
        KS = MK.solar.K * (1 + M.solar.stretch); KW = Math.min(MK.wind.K * (1 + M.wind.stretch), M.areas ? MK.windzone.K * (1 + (M.areaTop || 0.25)) : 1e9); bld.mk = { Ka: M.areas ? MK.windzone.K : 0, qa: M.areas ? MK.windzone.q : 0, Kw: MK.wind.K, Ks: MK.solar.K, qw: MK.wind.q, qs: MK.solar.q, rw: MK.wind.rent, rs: MK.solar.rent }; }
      else { KS = gk(mS, KS, w.kGrow.solar); KW = gk(mW, KW, w.kGrow.wind); }'''),
]


def engine(tmp):
    here = c.engine(tmp)
    f = os.path.join(here, 'engine', 'cfd-model.js')
    s = open(f, encoding='utf-8').read()
    for old, new in PATCH:
        assert s.count(old) == 1, 'this check runs on MOD-energy 0.6.0 (commit a86e82ac) only; 0.7.0 has its factory rule. The engine changed: ' + old
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
    return here


def run(cases):
    cfg = m.config()
    base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases']}
    todo = []
    for n, (kind, w) in cases.items():
        x = copy.deepcopy(base[kind])
        x['id'], x['world'] = n, {**(x.get('world') or {}), **w}
        todo.append(x)
    here = m.HERE
    with tempfile.TemporaryDirectory() as tmp:
        m.HERE = engine(tmp)
        try:
            out = m.run_engine(dict(cases=todo, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['build']))['cases']
        finally:
            m.HERE = here
    return {k: {x['year']: x for x in v} for k, v in out.items()}


D, S = 'decided', dict(sens=SLOW)
CASES = {'as booked (turbine factories grow at a fixed rate)': (D, {}), 'factories respond': (D, rule()),
         'factories respond, never faster than the record': (D, rule(gmax={'wind': 0.27, 'windzone': 0.11})), 'factories respond, no limit on the response': (D, rule(qmax=None)),
         'factories take 3 years, not 2': (D, rule({'wind.lead': 'high'})), 'factories start at 10 GW a year': (D, rule(start=10)), 'wind areas start at 22 GW a year': (D, rule(zones=22)), 'slow factories': (D, rule(**S)),
         'factories respond, bigger factory grants (50%)': (D, rule(grants=0.5)), 'slow factories, bigger grants (50%)': (D, rule(grants=0.5, **S)),
         'factories respond, wind areas opened early (3 GW a year)': (D, rule(areas=3)), 'slow factories, wind areas opened early': (D, rule(areas=3, **S)),
         'factories respond, orders 5 GW a year': (D, rule(orders=5)), 'slow factories, orders 5 GW a year': (D, rule(orders=5, **S)),
         'factories respond, orders 10 GW a year': (D, rule(orders=10)), 'slow factories, orders 10 GW a year': (D, rule(orders=10, **S)),
         'start at 10 GW, orders 10 GW a year': (D, rule(start=10, orders=10)), 'slow factories, the same orders a year later': (D, rule(orders=10, first=2030, **S)),
         'crews and equipment slow too, as booked': ('decided_slow', {}), 'crews and equipment slow too, slow factories': ('decided_slow', rule(**S)), 'crews and equipment slow too, orders 10 GW a year': ('decided_slow', rule(orders=10, **S)),
         'current law, as booked': ('cl', {}), 'current law, factories respond': ('cl', rule())}


def main():
    r, debt = run(CASES), t.Debt()
    same = max(abs(r['current law, as booked'][y]['cleanShare'] - r['current law, factories respond'][y]['cleanShare']) for y in range(2026, 2051))
    print(f'Goals: {GOAL}. Current law: the clean share moves by at most {100 * same:.2f} points.')
    print('| Case | GW 2030 | 2033 | 2035 | of it wind, 2035 | Clean 2035 | Clean 2040 | GHG avoided 2030-50, Mt | Payments 2030-39, $bn | Credits, $bn | Debt FY2040, FY2056, points |\n| --- |' + ' ---: |' * 10)
    law = sum(r['current law, as booked'][y]['ghgNet'] for y in range(2030, 2051))
    for n, x in r.items():
        if CASES[n][0] == 'cl':
            continue
        a, e = m.accounts(x.values()), debt.effect(x, r['crews and equipment slow too, as booked' if CASES[n][0] == 'decided_slow' else 'as booked (turbine factories grow at a fixed rate)'])
        tot = lambda k: sum(a[y][k] for y in range(2030, 2040))   # noqa: E731
        print(f'| {n} | ' + ' | '.join(f"{x[y]['build']['built']:.0f}" for y in GOAL) + f" | {x[2035]['build']['wind']:.0f} | {100 * x[2035]['cleanShare']:.1f}% | {100 * x[2040]['cleanShare']:.1f}% | {law - sum(x[y]['ghgNet'] for y in range(2030, 2051)):,.0f} | "
              f"{tot('acp'):.0f} | {tot('credits'):.0f} | {e[0]:+.2f}, {e[1]:+.2f} |")
    if '--years' in sys.argv:
        for n in ('as booked (turbine factories grow at a fixed rate)', 'factories respond', 'slow factories'):
            print(f'\n{n}, GW a year\n| Year | Built | Wind | Investors want: wind | Turbine and area limit | Solar | Investors want: solar | Crews and equipment |\n| --- |' + ' ---: |' * 7)
            for y in range(2030, 2041):
                b = r[n][y]['build']
                print(f"| {y} | {b['built']:.0f} | {b['wind']:.0f} | {b['wantWind']:.0f} | {b['turbines']:.0f} | {b['built'] - b['wind']:.0f} | {b['wantSolar']:.0f} | {b['ceiling']:.0f} |")


if __name__ == '__main__':
    main()
