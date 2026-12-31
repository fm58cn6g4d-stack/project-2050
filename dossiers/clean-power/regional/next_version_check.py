"""The three corrections proposed for the energy model's next version, tested together: what 1% of grid growth costs, how much permitting helps solar and wind keep their value,
and how wind and solar share scarce building crews.

Role: the figures for the choice in memo 14's note and in solar-value.md part 6. Runs a temporary copy of MOD-energy (0.8.0); writes nothing and books nothing.
Debt figures apply the change in the model to the booked case; they are not full booking runs. Run: python3 dossiers/clean-power/regional/next_version_check.py
"""
import copy, os, sys, tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solar_lines_check as s     # noqa: E402

m, t = s.m, s.t
import line_workers as lw         # noqa: E402

# The third correction. The model shares scarce grid connections by the energy each source adds, but cut both sources by the same proportion when crews and equipment were the limit.
# So a looser grid limit handed crews from wind to solar. `shareCap` puts both limits through the energy rule.
SHARE = [('let mW = Math.min(wantW, readyW, KW, grid * eW / (eW + eS)), mS = Math.min(wantS, readyS, KS, grid - mW);',
          'const vcS = w.shareCap && w.vreCap ? w.vreCap[String(y + 1)] : null, gridS = vcS != null ? Math.min(grid, vcS) : grid; let mW = Math.min(wantW, readyW, KW, gridS * eW / (eW + eS)), mS = Math.min(wantS, readyS, KS, gridS - mW);'),
         ('mW = Math.min(wantW, readyW, KW, grid - mS);', 'mW = Math.min(wantW, readyW, KW, gridS - mS);')]
VALUE = {'pmSolar': 0.03, 'pmWind': 0.05}
CASES = {'decided': None, 'decided_slow': 'low', 'decided_fast': 'high', 'lines_45': 45, 'cl': False}   # which line-worker goal sets the limit (False: none applies)


def engine(tmp):
    here = s.engine(tmp); f = os.path.join(here, 'engine', 'cfd-model.js'); x = open(f, encoding='utf-8').read()
    for a, b in SHARE:
        assert x.count(a) == 1, 'the engine changed: ' + a
        x = x.replace(a, b)
    open(f, 'w', encoding='utf-8').write(x)
    return here


def crew(k, bn):
    A = copy.deepcopy(m.A); A['line_worker_grid_bn']['value'] = bn; g = CASES[k]
    return {} if g is False else {'lineCrew': lw.world(A, A['line_worker_goal'][g] if isinstance(g, str) else g)}


def main():
    cfg, todo = m.config(), []
    base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases'] if x['id'] in CASES}
    tests = {'as booked': lambda k: {}, 'control: $30 billion set by hand': lambda k: crew(k, 30), 'grid growth at $15 billion': lambda k: crew(k, 15), 'solar 3%, wind 5%': lambda k: VALUE, 'both': lambda k: {**crew(k, 15), **VALUE},
             'crews shared by energy': lambda k: {'shareCap': 1}, 'crews by energy, grid at $15 billion': lambda k: {**crew(k, 15), 'shareCap': 1},
             'all three': lambda k: {**crew(k, 15), **VALUE, 'shareCap': 1}, 'all three, at $10 billion': lambda k: {**crew(k, 10), **VALUE, 'shareCap': 1}, 'all three, at $30 billion': lambda k: {**crew(k, 30), **VALUE, 'shareCap': 1}}
    for k in base:
        for n, w in tests.items():
            x = copy.deepcopy(base[k]); x['id'], x['world'] = f'{k}|{n}', {**(x.get('world') or {}), **w(k)}; todo.append(x)
    here = m.HERE
    with tempfile.TemporaryDirectory() as tmp:
        m.HERE = engine(tmp)
        out = m.run_engine(dict(cases=todo, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['values', 'build', 'cap']))['cases']
    m.HERE = here
    r, debt = {k: {x['year']: x for x in v} for k, v in out.items()}, t.Debt()
    print(f'booked debt {debt.d0[0]:.3f}, {debt.d0[1]:.3f}\n| Case | Test | GW connected 2030 / 2033 / 2035 | Wind, 2035, GW | Clean 2035 / 2040 / 2050 | GHG 2030-50, Mt more | Debt FY2040, FY2056, points |\n| --- | --- | ---: | ---: | ---: | ---: | ---: |')
    for k in CASES:
        for n in tests:
            p, o = r[f'{k}|{n}'], r[f'{k}|as booked']; e = ('', '') if k == 'cl' else debt.effect(p, o)
            print(f'| {k} | {n} | ' + ' / '.join(f'{p[y]["build"]["built"]:.0f}' for y in s.YEARS) + f' | {p[2035]["cap"]["wind"]:.0f} | ' + ' / '.join(f'{100 * p[y]["cleanShare"]:.1f}' for y in (2035, 2040, 2050))
                  + f' | {sum(p[y]["ghgNet"] - o[y]["ghgNet"] for y in range(2030, 2051)):+,.0f} | ' + ('not a plan case' if k == 'cl' else f'{e[0]:+.3f}, {e[1]:+.3f}') + ' |')


if __name__ == '__main__': main()
