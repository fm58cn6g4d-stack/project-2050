"""What the energy model's results owe to three of its rules: when owners react to the plan, how fast coal can close, and its solar floor.

Role: the arithmetic behind part 4 of model-comparison.md as it stood at commit 54bc38f8. Runs a temporary copy of MOD-energy with small switches added; writes nothing and books
nothing. Status: a finished what-if on MOD-energy 0.4.0 (commit 00ad57ae). MOD-energy 0.5.0 fixes what it found, inside the model, so this no longer
runs on main: check out that commit, rebuild, then python3 dossiers/clean-power/regional/energy_model_timing.py

Switches: lawYear (before it, owners and builders expect no carbon price), retCap (the most coal, GW, that can close in a year before the 2040 rule),
coalPath (GW of coal open by year, from the grid simulator: coal-dates/results.txt).
"""
import copy, json, os, shutil, subprocess, sys, tempfile

sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'models', 'tools', d) for d in ('energy', '', 'financing-protection')] + [os.path.join(ROOT, 'models', 'bookings')]
import model as m      # noqa: E402
import packages as K   # noqa: E402

RECORD = 14.9          # GW of coal closed in 2015, the most in any year (EIA, Today in Energy, February 7, 2023)
LAW = 2029             # the plan's carbon price is assumed to become law in 2029
OFFSET, DIVIDEND = m.OFFSET, m.P['dividend_share']
SIM = {2025: 170, 2026: 165, 2030: 139.4, 2031: 137.1, 2032: 113.4, 2033: 102.8, 2034: 96.5, 2035: 94.7, 2037: 93.3, 2039: 93.3, 2040: 0, 2050: 0}
# the simulator's plan run by year; 2025 and 2026 are the energy model's own fleet and an assumption, 2039 holds 2037's level
WINDOW = range(2030, 2040)


def line(points):
    k = sorted(points)
    out = {}
    for y in range(2026, 2051):
        a, b = max(x for x in k if x <= y), min(x for x in k if x >= y)
        out[str(y)] = points[a] if a == b else points[a] + (points[b] - points[a]) * (y - a) / (b - a)
    return out


def engine(tmp):
    for d in ('energy', 'carbon'):
        shutil.copytree(os.path.join(ROOT, 'models', 'tools', d), os.path.join(tmp, d))
    f = os.path.join(tmp, 'energy', 'engine', 'cfd-model.js')
    s = open(f, encoding='utf-8').read()
    for old, new in (('const P = price, Pe = pricePath ?', 'const P = price, Pe = (w.lawYear && y < w.lawYear) ? P : pricePath ?'),
                     ('ret = Math.min(S.coal, ret); S.coal -= ret;',
                      'if (w.retCap && y + 1 < 2040) ret = Math.min(ret, w.retCap); if (w.coalPath) ret = Math.max(0, S.coal - w.coalPath[String(y + 1)]); '
                      'ret = Math.min(S.coal, ret); S.coal -= ret;')):
        assert s.count(old) == 1, 'this what-if runs on MOD-energy 0.4.0 (commit 00ad57ae) only; 0.5.0 has its fixes. The engine changed: ' + old
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
    return os.path.join(tmp, 'energy', 'engine.js')


def run(cases):
    cfg = m.config()
    base = {c['id']: {k: v for k, v in c.items() if k not in ('mc', 'households')} for c in cfg['cases']}
    todo = []
    for name, (kind, world) in cases.items():
        c = copy.deepcopy(base[kind])
        c['id'], c['world'] = name, {**(c.get('world') or {}), **world}
        todo.append(c)
    with tempfile.TemporaryDirectory() as tmp:
        js, p = engine(tmp), os.path.join(tmp, 'cfg.json')
        json.dump(dict(cases=todo, mcDraws=0, mcSeed=1, world=cfg['world'], keep=[]), open(p, 'w'))
        out = subprocess.run(['node', js, p], check=True, capture_output=True, text=True).stdout
    return {k: {r['year']: r for r in v} for k, v in json.loads(out)['cases'].items()}


class Debt:
    """The change in debt if the budget's rows moved with a case: the clean standard's payments, the credits and the carbon price."""
    def __init__(self):
        self.f, self.b, self.old, self.u = K.m.load()
        self.g, self.d0 = self.f.growth_index(self.b, 'gdp'), None
        self.d0 = self.of({})

    def booked(self, i, y):
        return next(r for r in self.old['rows'] if r['id'] == i)['gf'].get(str(y), 0.0)

    def of(self, change):
        x = copy.deepcopy(self.old)
        rows = {r['id']: r for r in x['rows']}
        for i, path in change.items():
            for y, v in path.items():
                for q in ('gf', 'uni'):
                    rows[i][q][str(y)] = rows[i][q].get(str(y), 0.0) + v
        r = {z['year']: z['debt_gdp'] for z in K.m.build_case('mixed', self.f, self.b, x, self.u)['rows']}
        return r[2040], r[2056]

    def effect(self, new, old):
        A, B = m.accounts(new.values()), m.accounts(old.values())
        d = lambda k, y: A[min(y, 2050)][k] - B[min(y, 2050)][k]   # noqa: E731
        scale = sum(self.booked('CLI-1', y) for y in WINDOW) / sum(B[y]['credits'] for y in WINDOW)
        pay = {y: -(d('acp', y) if y <= 2050 else d('acp', 2050) * self.g[y] / self.g[2050]) for y in range(2030, 2057)}   # the model's own years to 2050, as clean_power_booking.py does
        price = {y: d('c1', y) if y <= 2050 else d('c1', 2050) * self.g[y] / self.g[2050] for y in range(2031, 2057)}
        ch = {'C3A': pay, 'CXA': {y: -OFFSET * v for y, v in pay.items()}, 'CLI-1': {y: scale * d('credits', y) for y in range(2030, 2051)},
              'C1T': {y: -(1 - OFFSET - DIVIDEND) * v for y, v in price.items()}}
        r = self.of(ch)
        return r[0] - self.d0[0], r[1] - self.d0[1]


def main():
    law, both = dict(lawYear=LAW), dict(lawYear=LAW, retCap=RECORD)
    cases = {'as is': ('decided', {}), "the simulator's coal fleet": ('decided', dict(coalPath=line(SIM))),
             'owners react from 2029': ('decided', law), 'and at most 14.9 GW a year': ('decided', both),
             'slow, as is': ('decided_slow', {}), 'slow, both changes': ('decided_slow', both),
             'fast, as is': ('decided_fast', {}), 'fast, both changes': ('decided_fast', both)}
    o, debt = run(cases), Debt()
    s = lambda c, k, a, z: sum(o[c][y][k] for y in range(a, z + 1))   # noqa: E731
    print(f'booked debt {debt.d0[0]:.3f}, {debt.d0[1]:.3f}')
    print('| Case | Coal closed 2026-29, GW | Coal open 2030 | 2035 | Batteries 2030 | 2035 | Clean 2030 | 2035 | 2040 | Payments 2030-39, $bn | Power CO2 2026-29, Mt | 2030-39 '
          '| GHG below 2005, 2030 | 2035 | 2040 | GHG added 2026-50, Mt | Debt FY2040, FY2056, points |')
    ref = 'as is'
    for n, r in o.items():
        ref = n if n.endswith('as is') else ref
        e = debt.effect(r, o[ref])
        c = lambda y, k: r[y]['cap'][k]   # noqa: E731
        acp = sum(m.accounts(r.values())[y]['acp'] for y in WINDOW)
        print(f'| {n} | {c(2025, "coal") - c(2029, "coal"):.0f} | {c(2030, "coal"):.0f} | {c(2035, "coal"):.0f} | {c(2030, "stor"):.0f} | {c(2035, "stor"):.0f} | '
              + ' | '.join(f'{100 * r[y]["cleanShare"]:.1f}%' for y in (2030, 2035, 2040)) + f' | {acp:.1f} | {s(n, "power", 2026, 2029):,.0f} | {s(n, "power", 2030, 2039):,.0f} | '
              + ' | '.join(f'{100 * r[y]["ghgBelow2005"]:.1f}%' for y in (2030, 2035, 2040)) + f' | {s(n, "ghgNet", 2026, 2050) - s(ref, "ghgNet", 2026, 2050):+,.0f} | {e[0]:+.3f}, {e[1]:+.3f} |')
    solar = {'as is': {}, 'no floor': {'floor.solar': 0}, 'solar cost stays at 2025 level': {'decline.solar': 0}, 'no floor, and cost stays': {'floor.solar': 0, 'decline.solar': 0},
             'solar loses value faster': {'vfSolar': 3.0}, 'no floor, and loses value faster': {'floor.solar': 0, 'vfSolar': 3.0}, 'gas 25% cheaper': {'gasPower': 2.925},
             'new plants never displace running ones': {'dispSpeed': 0}, "the simulator's coal fleet": {'coalPath': line({2025: 170, 2026: 165, 2030: 139, 2035: 111, 2040: 99, 2050: 96})}}
    print('\nCurrent law, 2050:\n| Change | Solar, TWh | Batteries, GW | Clean share |')
    for n, r in run({k: ('cl', v) for k, v in solar.items()}).items():
        print(f'| {n} | {r[2050]["gen"]["solar"]:,.0f} | {r[2050]["cap"]["stor"]:.0f} | {100 * r[2050]["cleanShare"]:.1f}% |')


if __name__ == '__main__':
    main()
