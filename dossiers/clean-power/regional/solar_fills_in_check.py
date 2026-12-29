"""What changes when solar can take up demand that wind can't meet (DEC-2026-12-04-47; the arithmetic behind memo 13, ../memos/13-solar-fills-in.md).

Role: MOD-energy shares new demand among sources by cost. When turbine supply limits wind, it passes the unmet demand to gas, carbon capture and nuclear (the 'firm options' step), never to solar.
This runs a temporary copy in which wind that is short costs more until buyers want no more than can be built, so solar and the others compete for the rest at their own cost, and the same for solar.
Status: a finished check on MOD-energy 0.6.0 (commit a86e82ac), the only version it runs on; 0.7.0 has the rule itself. Writes nothing and books nothing. Run: python3 dossiers/clean-power/regional/solar_fills_in_check.py [--years]
"""
import os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wind_factory_check as f   # noqa: E402

WANT = "      const eW = wantW * w.cf.newWind, eS = wantS * w.cf.newSolar;\n"
f.PATCH = f.PATCH + [
    ('      const wantS = Math.max(nn <= 2', '      let wantS = Math.max(nn <= 2'), ('      const wantW = Math.max(nn <= 2', '      let wantW = Math.max(nn <= 2'),
    (WANT, '''      const want0 = [wantS, wantW];   // what investors want before anything runs short: the total demand to be met
      if (w.fill) { const top = [Math.min(readyS, KS), Math.min(readyW, KW)], cf = [w.cf.newSolar, w.cf.newWind], eff = [effS, effW], add = [0, 0];
        const at2 = t => { const a = [Math.exp(-(effS + add[0]) / sc), Math.exp(-(effW + add[1]) / sc), ws[2], ws[3], ws[4]], as = a.reduce((p, q) => p + q, 0), ad = a[0] + a[1] + a[3] + a[4];
          return (need * a[t] / as + w.dispSpeed * disp(eff[t] + add[t]) * a[t] / ad) / (cf[t] * 8.76); };
        for (let k = 0; k < 12; k++) for (const t of [1, 0]) { add[t] = 0; if (at2(t) > top[t]) { let lo = 0, hi = 400; for (let i = 0; i < 30; i++) { add[t] = (lo + hi) / 2; if (at2(t) > top[t]) lo = add[t]; else hi = add[t]; } } }
        if (add[1] > 0) wantS = Math.max(wantS, (() => { const x = add[0]; add[0] = 0; const v = at2(0); add[0] = x; return v; })());
        if (add[0] > 0) wantW = Math.max(wantW, (() => { const x = add[1]; add[1] = 0; const v = at2(1); add[1] = x; return v; })()); }
''' + WANT),
    ('const wantE = (wantS * w.cf.newSolar + wantW * w.cf.newWind) * 8.76', 'const wantE = (want0[0] * w.cf.newSolar + want0[1] * w.cf.newWind) * 8.76'),
    ('wantSolar: wantS,', 'wantSolar: wantS, top: Math.min(readyS, KS), readyS, KS, gridcap: grid,'),
]
FILL = {'fill': True}
D = 'decided'
CASES = {'as booked': (D, {}), 'as booked + solar fills in': (D, FILL)}
for name, r in {'factories respond': f.rule(), 'factories respond, orders': f.rule(orders=10), 'slow factories': f.rule(**f.S), 'slow factories, orders': f.rule(orders=10, **f.S)}.items():
    CASES[name] = (D, r); CASES[name + ' + solar fills in'] = (D, {**r, **FILL})
CAP = f.m.config()['world'].get('vreCap') or f.c.m.config()['cases'][0].get('world', {}).get('vreCap')
for name, r in {'factories never faster than the record': f.rule(gmax={'wind': 0.27, 'windzone': 0.11}), 'factories take 3 years, not 2': f.rule({'wind.lead': 'high'}), 'factories start at 10 GW a year': f.rule(start=10),
                'no limit on wind developers': f.rule(zones=0), 'a fifth more crews and equipment': {**f.rule(), 'vreCap': {k: v * 1.2 for k, v in CAP.items()}}, 'a fifth fewer crews and less equipment': {**f.rule(), 'vreCap': {k: v * 0.8 for k, v in CAP.items()}},
                '20 GW a year more grid connections': {**f.rule(), 'gridBase': 44}, 'a fifth more crews and equipment, 20 GW more connections': {**f.rule(), 'gridBase': 44, 'vreCap': {k: v * 1.2 for k, v in CAP.items()}}}.items():
    CASES[name + ' + solar fills in'] = (D, {**r, **FILL})
CASES['crews and equipment slow too, factories respond + solar fills in'] = ('decided_slow', {**f.rule(), **FILL})
for k, n in (('decided_slow', 'crews and equipment slow too'), ('cl', 'current law')):
    CASES[n] = (k, {}); CASES[n + ' + solar fills in'] = (k, FILL)


def main():
    r, debt = f.run(CASES), f.t.Debt()
    print('| Case | GW 2030 | 2033 | 2035 | of it wind, 2035 | Clean 2030 | Clean 2035 | Clean 2040 | Payments 2030-39, $bn | Debt FY2040, FY2056, points against as booked |\n| --- |' + ' ---: |' * 9)
    for n, x in r.items():
        k = CASES[n][0]
        a = f.m.accounts(x.values())
        e = debt.effect(x, r['crews and equipment slow too' if k == 'decided_slow' else 'as booked']) if k != 'cl' else None
        print(f'| {n} | ' + ' | '.join(f"{x[y]['build']['built']:.0f}" for y in f.GOAL) + f" | {x[2035]['build']['wind']:.0f} | " + ' | '.join(f"{100 * x[y]['cleanShare']:.1f}%" for y in (2030, 2035, 2040))
              + f" | {sum(a[y]['acp'] for y in range(2030, 2040)):.0f} | " + (f'{e[0]:+.2f}, {e[1]:+.2f} |' if e else ' |'))
    if '--years' in sys.argv:
        for n in r:
            print(f'\n{n}, GW a year\n| Year | Built | Wind | Solar | wants solar | solar ready | solar factories | grid | crews and equipment |\n| --- |' + ' ---: |' * 8)
            for y in range(2027, 2041):
                b = r[n][y]['build']
                print(f"| {y} | " + ' | '.join('-' if v is None else f'{v:.0f}' for v in (b['built'], b['wind'], b['built'] - b['wind'], b['wantSolar'], b['readyS'], b['KS'], b['gridcap'], b['ceiling'])) + ' |')


if __name__ == '__main__':
    main()
