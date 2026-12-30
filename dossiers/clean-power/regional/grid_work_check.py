"""How much transmission work each 1% of grid growth takes, and what that does to the line-worker goal (the December 30 note in ../memos/14-line-workers.md).

Role: a test beside MOD-energy, with the plan's cases as booked. It writes nothing and books nothing.
The model's limit on grid growth (models/tools/energy/line_workers.py) says today's growth takes $30 billion a year (`line_worker_grid_bn`). That is all transmission spending
today, replacing old lines included. Princeton's Net-Zero America puts the added lines alone at about $7-11 billion for each 1% (2018 dollars). Each test changes that one input.
Run: python3 dossiers/clean-power/regional/grid_work_check.py
"""
import copy, os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'models', 'tools', 'energy'))
import model as m            # noqa: E402
import line_workers as lw    # noqa: E402

NZA = dict(less=(1310, 306, 1280), base=(3170, 673, 2210), more=(5820, 1309, 3560))   # Net-Zero America, 2050: GW of wind and solar; thousand GW-km added; $ billion of 2018 in service
POINT = 200_000 * 1.609 / 1000 * 0.01   # thousand GW-km in 1% of today's high-voltage grid (about 200,000 GW-miles, REPEAT 2022)


def main():
    for a, b in (('less', 'base'), ('base', 'more')):
        g, k, c = (y - x for x, y in zip(NZA[a], NZA[b]))
        print(f'Net-Zero America, {a} to {b}: ${c / g:.2f} billion for each GW of wind and solar; ${c / k * POINT:.1f} billion for each 1% of growth (2018 dollars)')
    cfg = m.config(); base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases']}; A = m.A; todo = []
    for bn in (30, 20, 15, 12):
        B = copy.deepcopy(A); B['line_worker_grid_bn']['value'] = bn
        for goal in (70, 45):
            x = copy.deepcopy(base['decided']); x['id'] = f'{bn}|{goal}'; x['world'] = dict(x.get('world') or {}, lineCrew=lw.world(B, goal)); todo.append(x)
    todo.append(dict(copy.deepcopy(base['lines_free']), id='free'))
    todo.append(dict(copy.deepcopy(base['decided']), id='booked'))
    out = {k: {r['year']: r for r in v} for k, v in m.run_engine(dict(cases=todo, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['build']))['cases'].items()}
    same = all(abs(out['booked'][y]['build']['built'] - out['30|70'][y]['build']['built']) < 1e-6 for y in out['booked'])
    print('Control: $30 billion with 70,000 is the booked case:', same)
    for k, r in out.items():
        print(f'{k:8}', [round(r[y]['build']['built']) for y in (2030, 2033, 2035)], 'clean', [round(100 * r[y]['cleanShare'], 1) for y in (2035, 2040)])


if __name__ == '__main__': main()
