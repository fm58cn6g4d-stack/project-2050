"""How much grid work a new GW of wind and solar needs, and what that does to the line-worker goal (the December 30 note in ../memos/14-line-workers.md).

Role: a test beside MOD-energy, with the plan's cases as booked. It writes nothing and books nothing.
The model connects gridBase + gridPerPt x (the grid's growth in % a year) GW a year. One point of growth is about $30 billion a year of transmission work
(TX_BASE_CAPEX_BN in models/tools/delivery/demand_world.py), so gridPerPt = 26 means about $1.15 billion a year for each GW above the first 24.
Each test changes gridPerPt and moves gridBase the other way, so that today's 50 GW a year at 1% growth stays the same. Run: python3 dossiers/clean-power/regional/grid_work_check.py
"""
import copy, os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'models', 'tools', 'energy'))
import model as m      # noqa: E402

BN_PER_POINT, TODAY_GW, BOOKED = 30.0, 50, 26
CASES = [('decided', '70,000 (booked)'), ('lines_45', '45,000'), ('lines_free', 'no limit')]


def main():
    cfg = m.config(); base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases']}; todo = []
    for k, _ in CASES:
        for per in (BOOKED, 40, 50, 94):
            x = copy.deepcopy(base[k]); x['id'] = f'{k}|{per}'; x['world'] = dict(x.get('world') or {}, gridPerPt=per, gridBase=TODAY_GW - per); todo.append(x)
    out = m.run_engine(dict(cases=todo, mcDraws=0, mcSeed=1, world=cfg['world'], keep=['build']))['cases']
    print('| Transmission work for each added GW, $ billion a year | Line workers above trend by 2036 | GW in 2030 | 2033 | 2035 | Clean power in 2035 | 2040 |\n| ---: | --- | ---: | ---: | ---: | ---: | ---: |')
    for per in (BOOKED, 40, 50, 94):
        for k, name in CASES:
            r = {v['year']: v for v in out[f'{k}|{per}']}
            print(f"| {BN_PER_POINT / per:.2f} | {name} | " + ' | '.join(f"{r[y]['build']['built']:.0f}" for y in (2030, 2033, 2035)) + ' | ' + ' | '.join(f"{100 * r[y]['cleanShare']:.1f}%" for y in (2035, 2040)) + ' |')


if __name__ == '__main__': main()
