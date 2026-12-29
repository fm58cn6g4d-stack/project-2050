"""The energy model's side of model-comparison.md: its yearly figures, and the rules tested in part 4.

Role: runs MOD-energy as it stands with one or two assumptions changed at a time; writes nothing and books nothing.
Run: python3 dossiers/clean-power/regional/model_comparison.py. The grid simulator's side is its own results file (named in model-comparison.md).
"""
import copy, os, sys

sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'models', 'tools', 'energy'), os.path.join(ROOT, 'models', 'tools')]
import model as m      # noqa: E402

FLAT, FADE = {'decline.solar': 0}, {'vfSolar': 3.0}      # solar's cost stays at its 2025 level; solar loses value faster as more is built (2.2 in the model)
TESTS = {'as it is': {}, 'no minimum wind and solar build': {'floor.solar': 0, 'floor.wind': 0}, 'solar cost stops falling after 2025': FLAT,
         'solar loses value faster': FADE, 'both solar changes': {**FLAT, **FADE}, 'gas 25% cheaper': {'gasPower': 2.925}}


def main():
    cfg = m.config()
    base = {c['id']: {k: v for k, v in c.items() if k not in ('mc', 'households')} for c in cfg['cases']}
    cases = [base[k] for k in ('decided', 'decided_slow', 'decided_fast', 'cl', 'coal_noloan')]
    for k in ('decided', 'cl'):
        for name, world in TESTS.items():
            c = copy.deepcopy(base[k])
            c['id'], c['world'] = f'{k}: {name}', {**(c.get('world') or {}), **world}
            cases.append(c)
    c = copy.deepcopy(base['decided'])
    c['id'], c['policy']['ces'] = 'decided: no clean standard', None
    cases.append(c)
    runs = m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=1, world=cfg['world'], keep=[]))['cases']
    pay = lambda r, a, z, infl=0: sum((r[y]['cesAcp'] or 0) * (1 + infl) ** (y - 2025) for y in range(a, z + 1))   # noqa: E731
    for k in ('decided', 'decided_slow', 'decided_fast', 'cl', 'coal_noloan'):
        r = {x['year']: x for x in runs[k]}
        print(f'\n{k}: payments, $bn: {pay(r, 2031, 2039):.1f} over 2031-39 in 2025 dollars, {pay(r, 2030, 2039, 0.022):.1f} over FY2030-39 nominal')
        print('| Year | Clean | CO2, Mt | Coal, GW | Wind | Solar | Batteries | Solar, TWh | All power, TWh | Payments, 2025 $bn |')
        for y in (2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040, 2050):
            q, cap = r[y], r[y]['cap']
            print(f'| {y} | {100 * q["cleanShare"]:.1f}% | {q["power"]:,.0f} | ' + ' | '.join(f'{cap[z]:,.0f}' for z in ('coal', 'wind', 'solar', 'stor'))
                  + f' | {q["gen"]["solar"]:,.0f} | {q["G"]:,.0f} | {q["cesAcp"] or 0:.1f} |')
    print('\n| Test | Clean 2035 | 2040 | 2050 | Batteries 2035, GW | 2050 | Solar 2050, TWh | Wind 2050, TWh | Payments 2031-39, 2025 $bn |')
    for k, v in runs.items():
        if ':' in k:
            r = {x['year']: x for x in v}
            print(f'| {k} | ' + ' | '.join(f'{100 * r[y]["cleanShare"]:.1f}%' for y in (2035, 2040, 2050)) + f' | {r[2035]["cap"]["stor"]:.0f} | {r[2050]["cap"]["stor"]:.0f} | '
                  f'{r[2050]["gen"]["solar"]:,.0f} | {r[2050]["gen"]["wind"]:,.0f} | {pay(r, 2031, 2039):.0f} |')


if __name__ == '__main__':
    main()
