"""How much value the energy model gives solar as more is built, set against California, and what a lower value would change.

Role: the arithmetic behind solar-value.md. Runs a temporary copy of MOD-energy with switches added; writes nothing and books nothing.
Run: python3 dossiers/clean-power/regional/solar_value_check.py
"""
import copy, os, sys, tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_comparison as c      # noqa: E402
import energy_model_timing as t   # noqa: E402  (only its Debt class, which reads the budget as booked now)

m = c.m
TESTS = {'as it is': {}, 'solar is charged for the batteries built with it': {'payBatt': 1}, 'the same, and solar earns at most 80% of the average price': {'payBatt': 1, 'vfCap': 0.8},
         'faster permitting gives solar no value back': {'pmSolar': 0}, 'the same, and solar is charged for its batteries': {'pmSolar': 0, 'payBatt': 1},
         'solar earns at most 80% of the average price': {'vfCap': 0.8}, 'at most 65%': {'vfCap': 0.65}, 'batteries give nothing back': {'shiftBack': 0},
         'the simulator\'s costs': c.COSTS, 'the simulator\'s costs, and solar is charged for its batteries': {**c.COSTS, 'payBatt': 1}}
# The simulator (MOD-grid 0.6.0; models/tools/grid/data/results/solar_value.json and yearly.csv): solar's share of generation, batteries in GW, and what solar earned per MWh delivered against the average price
SIMULATOR = {('Plan', 2030): (0.144, 126.9, 0.832), ('Plan', 2035): (0.305, 195.3, 0.389), ('Plan', 2040): (0.353, 350.2, 0.512), ('Plan', 2050): (0.313, 358.9, 0.543),
             ('Current law', 2030): (0.143, 124.5, 0.835), ('Current law', 2035): (0.195, 126.1, 0.766), ('Current law', 2040): (0.218, 126.1, 0.732), ('Current law', 2050): (0.221, 130.6, 0.691)}
MOVED = {('Plan', 2030): 0.037, ('Plan', 2035): 0.053, ('Plan', 2040): 0.084, ('Plan', 2050): 0.075, ('Current law', 2030): 0.037, ('Current law', 2035): 0.035, ('Current law', 2040): 0.033, ('Current law', 2050): 0.031}   # share of a year's power that 4-hour batteries used daily can move
# California's grid operator: solar's share of load, batteries in GW (middle of the year, about), and solar's value against the average, read off a chart (Berkeley Lab, 2026)
CALIFORNIA = {2019: (0.15, 0.2, 0.65), 2022: (0.22, 4, 0.55), 2023: (0.26, 7, 0.40), 2024: (0.30, 11, 0.35), 2025: (0.34, 14.5, 0.65)}
LOAD = 215      # TWh a year, rounded (assumption); 4-hour batteries used once a day


def engine(tmp):
    here = c.engine(tmp)
    f = os.path.join(here, 'engine', 'cfd-model.js')
    s = open(f, encoding='utf-8').read()
    for old, new in (('w.vfSolar * (1 - w.pmValue * phi)', 'w.vfSolar * (1 - (w.pmSolar === undefined ? w.pmValue : w.pmSolar) * phi)'),
                     ('* d.storShift / G, 0.25, 1), vfW = clamp(', '* d.storShift / G, 0.25, w.vfCap || 1); S.solarValue = vfS; S.easing = w.pmValue * phi; const vfW = clamp('),
                     # the battery cost the engine adds with each GW of solar (0.35 GW, more when wind and solar output is wasted, as built below in the engine), less what the same firm capacity would cost from a gas turbine, per MWh of solar
                     ('const effS = lc(cS,', '''const pD = y + 1 <= 2038 ? 4 + (w.storDur38 - 4) * clamp((y + 1 - 2028) / 10, 0, 1) : w.storDur38 + (w.storDurEnd - w.storDur38) * (y + 1 - 2038) / 12,
        p0 = 0.28 + 0.72 * pD / 4, p1 = 0.28 + 0.72 * pD / 4 * (1 - w.storChem * clamp((y + 1 - 2030) / 10, 0, 1)), pK = (w.stCurt ? Math.min(w.stCurt.max, 0.35 * (1 + w.stCurt.a * Math.max(0, d.curtNet - w.stCurt.c0) / 0.05)) : 0.35) * p0 / p1;
      const effS = (w.payBatt || 0) * Math.max(0, pK * (cSt * p1 * w.fcr + w.fom.stor) - pK * Math.min(0.85, 0.6 + 0.05 * (pD - 4)) * (w.capex.ct * w.fcr + w.fom.ct) / 0.9) / (w.cf.newSolar * 8.76) + lc(cS,'''),
                     ('rows.push({ year: y,', 'rows.push({ year: y, solarValue: S.solarValue, easing: S.easing,')):
        assert s.count(old) == 1, 'the engine changed: ' + old
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
    return here


def main():
    print('| California | Solar share | Batteries, GW | Value by the model\'s rule | The rule without batteries | Observed, about |')
    for y, (share, gw, seen) in CALIFORNIA.items():
        rule = lambda back: min(1, max(0.25, 1 - 2.2 * share + back * gw * 4 * 0.365 / LOAD))   # noqa: E731
        print(f'| {y} | {share:.0%} | {gw} | {rule(3):.0%} | {rule(0):.0%} | {seen:.0%} |')
    cfg = m.config()
    base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases'] if x['id'] in ('decided', 'cl')}
    cases = []
    for k in base:
        for n, w in TESTS.items():
            x = copy.deepcopy(base[k])
            x['id'], x['world'] = f'{k}|{n}', {**(x.get('world') or {}), 'battShare': 0, **w}   # from the model as it was before 0.6.0, which charges solar for its batteries itself
            cases.append(x)
    here = m.HERE
    with tempfile.TemporaryDirectory() as tmp:
        m.HERE = engine(tmp)
        out = m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['solarValue', 'easing']))['cases']
    m.HERE = here
    r, debt = {k: {x['year']: x for x in v} for k, v in out.items()}, t.Debt()
    print('\n| Simulator | Solar share | Batteries, GW | The energy model\'s rule at that mix | The same without the easing for permitting | The simulator |')
    for k, (share, gw, seen) in SIMULATOR.items():
        ease = r[('decided' if k[0] == 'Plan' else 'cl') + '|as it is'][k[1] - 1]['easing']      # the engine prices next year's plants with this year's permitting
        rule = lambda e: min(1, max(0.25, 1 - 2.2 * (1 - e) * share + 3 * MOVED[k]))   # noqa: E731
        print(f'| {k[0]}, {k[1]} | {share:.0%} | {gw:.0f} | {rule(ease):.0%} | {rule(0):.0%} | {seen:.0%} |')
    print('\n| Year | Plan: solar share | Solar value | Current law: solar share | Solar value |')
    for y in (2030, 2035, 2040, 2045, 2050):
        print(f'| {y} | ' + ' | '.join(f'{r[k][y]["gen"]["solar"] / r[k][y]["G"]:.0%} | {r[k][y]["solarValue"]:.0%}' for k in ('decided|as it is', 'cl|as it is')) + ' |')
    print('\n| Test | Clean, plan 2035 / 2040 / 2050 | Clean, current law 2050 | Payments 2031-39, 2025 $bn | GHG avoided 2030-50, Mt | Debt FY2040, FY2056, points |')
    for n in TESTS:
        p, law = r['decided|' + n], r['cl|' + n]
        e = debt.effect(p, r['decided|as it is'])
        print(f'| {n} | ' + ' / '.join(f'{100 * p[y]["cleanShare"]:.0f}%' for y in (2035, 2040, 2050)) + f' | {100 * law[2050]["cleanShare"]:.0f}% | '
              f'{sum(p[y]["cesAcp"] or 0 for y in range(2031, 2040)):.0f} | {sum(law[y]["ghgNet"] - p[y]["ghgNet"] for y in range(2030, 2051)):,.0f} | {e[0]:+.2f}, {e[1]:+.2f} |')


if __name__ == '__main__':
    main()
