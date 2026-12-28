"""Compares coal closings with and without the closing dates that come with refinancing loans (CLI-11.07 as amended, memo 11 B, DEC-2026-12-28-03), on two views of how owners decide. Needs the four runs below
(python3 -m gridsim.runs base variants). Writes data/results/coal_dates.json; the page's findings read it.
  python3 tests/coal_dates.py
base            the plan as adopted: owners close at the odds fitted to the record, and loans come with dates
nodates         the same with no closing dates on the loans
early           owners give notice as soon as a scheduled carbon price or closing date promises losses beyond what they will bear (coal_early); loans come with dates
early+nodates   the same with no closing dates"""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from multiprocessing import get_context
from gridsim import world as w, runs, export as X, pjm as J, week as k
from gridsim.base import *
C = w.COAL; RUN = {'base': 'plan', 'nodates': 'plan~loan_dates=False', 'early': 'plan~coal_early=True', 'early+nodates': 'plan~coal_early=True+loan_dates=False'}; last = lambda c: math.ceil(c-.5)-1      # last year a unit runs, by the model's own rule


def wk(a):
    c, y, n = a
    if n == 'PJM storm': r = J.storm((RUN[c], y, True, True)); return dict(case=c, year=y, week='December 2022 repeat, 2022 failures and little help', gw=r['short'], gwh=r['gwh'], where='PJM')
    sy = k.system(json.load(open(f'{runs.OUT}/{RUN[c]}.json')), y); o = k.solve(sy, k.inputs(sy, k.shapes(n))); u = np.stack([o['short'][w.RI == r].sum(0) for r in range(w.NG)])/1e3
    return dict(case=c, year=y, week=n, gw=round(float(u.sum(0).max()), 1), gwh=round(float(u.sum()*3)), where=', '.join(f'{w.REG[i]} {u[i].max():.1f}' for i in np.argsort(-u.max(1)) if u[i].max() > .05))


if __name__ == '__main__':
    Y = [2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040]; R = {}
    for c, n in RUN.items():
        assert runs.done(n), f'{n} has not been run with this version'
        q = X.pack(n)[0]['nat']; d = json.load(open(f'{runs.OUT}/{n}.json')); g = {}; dated = {}
        for u in d['coal']:
            mw = C.mw[u['i']]/1e3
            if u['close'] is not None and u['state'] != 'ccs' and u['close'] < 2041: y = max(2026, last(u['close'])); g[y] = g.get(y, 0)+mw
            if u['loan'] and u['why'].startswith('takes'): y = last(u['close']); dated[y] = dated.get(y, 0)+mw
        L = [u for u in d['coal'] if u['loan']]; assert (d['setting']['loan_dates'] or not L) and all(C.kind[u['i']] != 'merchant' and u['close'] is not None and u['close'] < 2040 and u['moved'] <= 2 for u in L), 'the rules for dates'
        R[c] = dict(run=n, closed_by_year_end={y: round(g[y], 1) for y in sorted(g)}, loans_gw=round(sum(C.mw[u['i']] for u in L)/1e3, 1), closed_on_loan_date={y: round(dated[y], 1) for y in sorted(dated)}, moved=sum(1 for u in L if u['moved']), **{t: [q[t][w.YEARS.index(y)] for y in Y] for t in ('cap_coal', 'gen_coal', 'co2', 'clean', 'cost_total', 'cost_mwh', 'price', 'conv_gw', 'short', 'build_gas', 'build_battery')}, bills=[round(float(np.average(np.array(d['out'][str(y)]['bill_rise'])*w.RETAIL, weights=d['out'][str(y)]['load'])), 2) for y in Y], pjm=[round(d['out'][str(y)]['pjm']['short']/1e3, 1) for y in Y])
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 3))) as p: W = p.map(wk, [(c, y, m) for c in RUN for y in (2035, 2037, 2040) for m in [*k.WNAMES, 'PJM storm']])
    json.dump(dict(years=Y, runs=R, weeks=[r for r in W if r['gw'] > .05]), open(DATA+'/results/coal_dates.json', 'w'), indent=1)
    for c in RUN: print('== '+c, *[f'{a}: {b}' for a, b in R[c].items()], sep='\n  ')
    for r in W: r['gw'] > .05 and print(r)
