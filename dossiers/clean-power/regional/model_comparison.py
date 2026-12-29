"""The energy model's side of model-comparison.md: its yearly figures, and the rules tested in part 4.

Role: runs a temporary copy of MOD-energy, with one switch added (shiftBack), and changes a few assumptions at a time; writes nothing and books nothing.
Run: python3 dossiers/clean-power/regional/model_comparison.py. The grid simulator's side is its own results file (named in model-comparison.md).
"""
import copy, os, shutil, sys, tempfile

sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'models', 'tools', 'energy'), os.path.join(ROOT, 'models', 'tools')]
import model as m      # noqa: E402


def path(a, b):
    """The 2025 cost and yearly decline that pass through a cost in 2035 (a) and in 2050 (b), as the energy model sets costs."""
    d = 1 - (b / a) ** (1 / 15)
    return a / (1 - d) ** 10, d


# The grid simulator 0.6.0's plan run, 2025 dollars: $/kW in 2035 and 2050 with short lines (solar 34, wind 153), upkeep, output of new plants in 2035-50,
# and a 5.5% real return over 30 years. Sent by the simulator session, December 29, 2026. Fitted to 2035-50, so solar starts out too cheap before 2035.
SOL, WIN, BAT = path(875 + 34, 640 + 34), path(1417 + 153, 1163 + 153), path(1074, 816)
COSTS = {'capex.solar': SOL[0], 'decline.solar': SOL[1], 'fom.solar': 20, 'capex.wind': WIN[0], 'decline.wind': WIN[1], 'fom.wind': 32,
         'capex.stor': BAT[0], 'decline.stor': BAT[1], 'fom.stor': 30, 'cf.newSolar': 0.25, 'cf.newWind': 0.317, 'fcr': 0.0688}
FADE, NOBACK = {'vfSolar': 3.0}, {'shiftBack': 0}      # solar loses value faster as more is built (2.2 in the model); batteries give none of it back (3 in the model)
TESTS = {'as it is': {}, 'no minimum wind and solar build': {'floor.solar': 0, 'floor.wind': 0}, 'gas 25% cheaper': {'gasPower': 2.925},
         'the simulator\'s costs': COSTS, 'solar loses value faster': FADE, 'batteries give solar no value back': NOBACK,
         'the simulator\'s costs, and batteries give solar no value back': {**COSTS, **NOBACK}}


def engine(tmp):
    """Copies the energy model and turns its fixed 3 (how much value batteries give back to solar) into a switch."""
    for d in ('energy', 'carbon'):
        shutil.copytree(os.path.join(ROOT, 'models', 'tools', d), os.path.join(tmp, d))
    f, old = os.path.join(tmp, 'energy', 'engine', 'cfd-model.js'), '+ 3 * d.storShift / G, 0.25, 1)'
    s = open(f, encoding='utf-8').read()
    assert s.count(old) == 1, 'the engine changed: ' + old
    open(f, 'w', encoding='utf-8').write(s.replace(old, '+ (w.shiftBack === undefined ? 3 : w.shiftBack) * d.storShift / G, 0.25, 1)'))
    return os.path.join(tmp, 'energy')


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
    here = m.HERE
    with tempfile.TemporaryDirectory() as tmp:
        m.HERE = engine(tmp)
        runs = m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=1, world=cfg['world'], keep=[]))['cases']
    m.HERE = here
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
