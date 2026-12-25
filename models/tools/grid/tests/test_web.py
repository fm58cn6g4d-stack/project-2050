"""The page's design mode must give the same answers as the Python model. Solves the same systems both ways.
  python3 tests/test_web.py"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import *
from gridsim import week as k
from gridsim.runs import OUT
CASES = [(c, y, n) for c, y in (('current', 2030), ('plan', 2035), ('plan', 2050)) for n in ('year', 'Winter Storm Uri', 'Low-wind, low-sun winter days')]


def main():
    have = [q for q in CASES if os.path.exists(f'{HERE}/web/data/design/{q[0]}_{q[1]}.json')]; names = ['year']+k.WNAMES
    js = json.loads(subprocess.run(['node', HERE+'/tests/test_web.js']+[f'{c}_{y}:{names.index(n)}' for c, y, n in have], capture_output=True, text=True, check=True).stdout); worst = 0; rows = []
    for (c, y, n), j in zip(have, js):
        d = json.load(open(f'{OUT}/{c}.json')); sy = k.system(d['out'][str(y)], y, d['setting']); q = k.inputs(sy, k.shapes(n)); o = k.solve(sy, q); W = q['wt']; p = dict(co2=o['co2'], cost=o['run_cost'], short=float((o['short']@W).sum()), load=float((q['load']@W).sum()))
        e = max(abs(j['co2']-p['co2'])/p['co2'], abs(j['cost']-p['cost'])/abs(p['cost']), abs(j['load']-p['load'])/p['load'], abs(j['short']-p['short'])/p['load']); worst = max(worst, e); rows.append(dict(case=c, year=y, week=n, python={a: round(b, 2) for a, b in p.items()}, page={a: round(j[a], 2) for a in p}, seconds=round(j['sec'], 1))); print(c, y, n, p, {a: round(j[a], 3) for a in p}, 'sec', j['sec'], flush=True)
    os.makedirs(DATA+'/results', exist_ok=True); json.dump(dict(worst=worst, rows=rows), open(DATA+'/results/web.json', 'w'), indent=1); print('largest difference', f'{worst:.3%}'); return worst < .005


if __name__ == '__main__': sys.exit(0 if main() else 1)
