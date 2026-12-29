"""Do new power lines help solar keep its value? What the energy model's permitting boost (pmValue) does, for solar and for wind.

Role: the arithmetic behind the update to solar-value.md. Runs a temporary copy of MOD-energy (0.8.0) with the boost split into one switch for solar and one for wind; writes nothing and books nothing.
Debt figures apply the change in the model to the booked case; they are not full booking runs. Run: python3 dossiers/clean-power/regional/solar_lines_check.py
"""
import copy, os, sys, tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_comparison as c      # noqa: E402
import energy_model_timing as t   # noqa: E402  (only its Debt class, which reads the budget as booked now)

m = c.m
TESTS = {'as booked: a quarter for both': {}, 'solar gets no boost': {'pmSolar': 0}, 'solar gets none, wind 17%': {'pmSolar': 0, 'pmWind': 0.17}, 'wind gets no boost': {'pmWind': 0}, 'neither': {'pmSolar': 0, 'pmWind': 0},
         "the simulator's sizes: solar 3%, wind 5%": {'pmSolar': 0.03, 'pmWind': 0.05}}
YEARS = (2030, 2033, 2035)


def engine(tmp):
    here = c.engine(tmp)
    f = os.path.join(here, 'engine', 'cfd-model.js')
    s = open(f, encoding='utf-8').read()
    for old, new in (('w.vfSolar * (1 - w.pmValue * phi)', 'w.vfSolar * (1 - (w.pmSolar === undefined ? w.pmValue : w.pmSolar) * phi)'),
                     ('w.vfWind * (1 - w.pmValue * phi) * d.windShare, 0.4, 1);', 'w.vfWind * (1 - (w.pmWind === undefined ? w.pmValue : w.pmWind) * phi) * d.windShare, 0.4, 1); S.values = [vfS, vfW, phi];'),
                     ('rows.push({ year: y,', 'rows.push({ year: y, values: S.values,')):
        assert s.count(old) == 1, 'the engine changed: ' + old
        s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)
    return here


def main():
    cfg = m.config()
    base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases'] if x['id'] in ('decided', 'decided_slow', 'decided_fast', 'cl')}
    cases = []
    for k in base:
        for n, w in TESTS.items():
            x = copy.deepcopy(base[k])
            x['id'], x['world'] = f'{k}|{n}', {**(x.get('world') or {}), **w}
            cases.append(x)
    here = m.HERE
    with tempfile.TemporaryDirectory() as tmp:
        m.HERE = engine(tmp)
        out = m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['values', 'build']))['cases']
    m.HERE = here
    r, debt = {k: {x['year']: x for x in v} for k, v in out.items()}, t.Debt()
    old, law0 = (r[k + '|' + next(iter(TESTS))] for k in ('decided', 'cl'))
    print(f'booked debt {debt.d0[0]:.3f}, {debt.d0[1]:.3f}')
    print('| Year | Plan: permitting effect | solar share | solar value | wind share | wind value | Current law: permitting effect | solar share | value | wind share | value |')
    for y in (2030, 2035, 2040, 2050):
        print(f'| {y} | ' + ' | '.join(f'{x[y]["values"][2]:.2f} | {x[y]["gen"]["solar"] / x[y]["G"]:.0%} | {x[y]["values"][0]:.0%} | {x[y]["gen"]["wind"] / x[y]["G"]:.0%} | {x[y]["values"][1]:.0%}' for x in (old, law0)) + ' |')
    print('\n| Test | GW connected 2030 / 2033 / 2035 | Clean, plan 2035 / 2040 / 2050 | Clean, current law 2035 / 2050 | Solar value, plan 2035 / 2040 / 2050 | Payments, credits FY2030-39, $bn | GHG 2035 / 2040, change | GHG 2030-50, Mt more | Debt FY2040, FY2056, points |')
    for n in TESTS:
        p, law = r['decided|' + n], r['cl|' + n]
        e, a = debt.effect(p, old), m.accounts(p.values())
        s = lambda k: sum(a[y][k] for y in range(2030, 2040))   # noqa: E731
        print(f'| {n} | ' + ' / '.join(f'{p[y]["build"]["built"]:.0f}' for y in YEARS) + ' | ' + ' / '.join(f'{100 * p[y]["cleanShare"]:.1f}' for y in (2035, 2040, 2050)) + ' | ' + ' / '.join(f'{100 * law[y]["cleanShare"]:.1f}' for y in (2035, 2050))
              + ' | ' + ' / '.join(f'{p[y]["values"][0]:.0%}' for y in (2035, 2040, 2050)) + f' | {s("acp"):.0f}, {s("credits"):.0f} | ' + ' / '.join(f'{p[y]["ghgNet"] - old[y]["ghgNet"]:+.0f} Mt' for y in (2035, 2040))
              + f' | {sum(p[y]["ghgNet"] - old[y]["ghgNet"] for y in range(2030, 2051)):+,.0f} | {e[0]:+.2f}, {e[1]:+.2f} |')

    print('\n| The plan\'s range | GW 2030 / 2033 / 2035 | Clean 2035 / 2040 | with no boost for solar | Debt FY2056, points |')
    for k in ('decided_slow', 'decided_fast'):
        a, b = r[k + '|' + next(iter(TESTS))], r[k + '|solar gets no boost']
        clean = lambda x: ' / '.join(f'{100 * x[y]["cleanShare"]:.1f}' for y in (2035, 2040))   # noqa: E731
        print(f'| {k} | ' + ' / '.join(f'{b[y]["build"]["built"]:.0f}' for y in YEARS) + f' | {clean(a)} | {clean(b)} | {debt.effect(b, a)[1]:+.2f} |')


if __name__ == '__main__':
    main()
