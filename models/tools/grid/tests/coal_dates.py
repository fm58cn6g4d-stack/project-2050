"""Closing dates for coal plants that take a refinancing loan (memo 11, option B; asked for by the regional grid session). Not adopted policy.
Writes GRID_RAW/coal9 and data/results/coal_dates.json; the model's own code and runs don't change.
  python3 tests/coal_dates.py base early ; python3 tests/coal_dates.py utility valve all early+utility early+valve early+all ; python3 tests/coal_dates.py sum
base     the plan again, keeping each unit's record; must match the plan run
early    the plan, but owners give notice as soon as a scheduled carbon price or closing date promises losses beyond what they will bear (coal_early); must match that run
utility  units of utilities, co-ops and public power that the 2040 rule would close get dates at each year's end, 2033 to 2039, so that all closings are as level as they can be
valve    the same, but a date moves by up to two years, never past 2039, while the unit's area is short of reliable power
all      dates for every late unit, private owners included
early+... the same three where owners give notice early, so that much less coal is left for the last year"""
import sys, os, json, math, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from multiprocessing import get_context
from gridsim import world as w, runs, sim, export as X, pjm as J, week as k
from gridsim.base import *
D = RAW+'/coal9'; C = w.COAL; os.makedirs(D, exist_ok=True); FREE = ('run', 'notice'); last = lambda c: math.ceil(c-.5)-1      # last year a unit runs, by the model's own rule


class CSim(sim.Sim):
    mode = 'base'; plan = {}; conv = {}; moved = {}; rec = {}
    def coal_decide(s, y, step, sc, capval):
        c = s.coal; z = c.z.values
        super().coal_decide(y, step, sc, capval); s.rec[y] = dict(short=capval[z]/1e3 > 170)
        if y < 2029: return
        for i, d in s.plan.items():
            if c.at[i, 'state'] not in FREE: continue
            d += s.moved.get(i, 0)
            if s.mode.endswith('valve') and y+.5 < d <= y+step+.5+.5 and s.rec[y]['short'][i] and s.moved.get(i, 0) < 2 and d < 2039.9: q = min(max(step, 1), 2-s.moved.get(i, 0), round(2039.99-d)); s.moved[i] = s.moved.get(i, 0)+q; d += q
            if c.at[i, 'close'] < d and str(c.at[i, 'why']).startswith(('uneconomic', 'age', 'announced')): continue      # its owner has chosen an earlier date
            c.at[i, 'close'] = d; c.at[i, 'state'] = 'notice' if d <= y+2 else 'run'; c.at[i, 'why'] = 'plan test: fixed closing date'; c.at[i, 'conv'] = s.conv.get(i, False)


def go(mode):
    try:
        runs.timed(60.); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.clear(); sim.BASIS.update({q[1:]: (z['c'+q[1:]], z['r'+q[1:]]) for q in z.files if q[0] == 'c'}); CSim.mode = mode; CSim.moved = {}; CSim.rec = {}
        if mode not in ('base', 'early'): K = pd.read_pickle(D+f"/units_{'early' if mode.startswith('early') else 'base'}.pkl"); f = K[K.late & (K.kind.ne('merchant') | mode.endswith('all'))]; CSim.plan = {i: float(v)+.99 for i, v in f.fixed.items()}; CSim.conv = K.conv.to_dict()
        t = time.time(); s = CSim(runs.scenario(runs.SW, coal_early=mode.startswith('early'))).run(); o = runs.pack(s); o['moved'] = {str(i): v for i, v in s.moved.items()}; json.dump(o, open(f'{D}/{mode}.json', 'w'))
        if mode in ('base', 'early'): sched(s, o, mode)
        return mode, round(time.time()-t), {y: round(float(s.out[y]['coal_mw'])/1e3, 1) for y in s.years if 2030 <= y <= 2040}, len(s.moved)
    except Exception: import traceback; return mode, 'ERROR', traceback.format_exc()[-900:]


def sched(s, o, mode):
    P = json.load(open(runs.OUT+('/plan.json' if mode == 'base' else '/plan~coal_early=True.json')))['out']; diff = [(y, q) for y in P for q in P[y] if q not in ('lines', 'siting') and P[y][q] != o['out'][y][q]]; assert not diff, f'the run did not repeat: {diff[:4]}'
    K = pd.DataFrame(dict(pid=C.pid, gid=C.gid, plant=C.plant, st=C.st, kind=C.kind, mw=C.mw, y0=C.y0)); K['last'] = [last(x) if x == x else None for x in s.coal.close]; K['conv'] = s.coal.conv; K['late'] = s.coal.close.eq(2039.99); K['short'] = s.rec[2035]['short']
    own = {y: K[~K.late & K['last'].eq(y)].mw.sum() for y in range(2033, 2040)}; T = K[K.late].mw.sum(); lo, hi = 0., 1e5
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if sum(max(m-v, 0) for v in own.values()) < T else (lo, m)
    tgt = {y: max(hi-v, 0) for y, v in own.items()}; q = K[K.late].sort_values(['short', 'y0']); ys = list(tgt); cum = np.cumsum(list(tgt.values())); mid = q.mw.cumsum()-q.mw/2; K['fixed'] = pd.Series([ys[min(int(np.searchsorted(cum, x)), 6)] for x in mid], index=q.index); K.to_pickle(f'{D}/units_{mode}.pkl')
    print(mode, 'level', round(hi/1e3, 1), 'closing anyway', {y: round(v/1e3, 1) for y, v in own.items()}, 'dates, all late', (K.groupby('fixed').mw.sum()/1e3).round(1).to_dict(), 'utilities', (K[K.kind.ne('merchant')].groupby('fixed').mw.sum()/1e3).round(1).to_dict(), 'late in short areas', round(K[K.late & K.short].mw.sum()/1e3, 1), 'late that switch', round(K[K.late & K.conv].mw.sum()/1e3, 1), flush=True)


def wk(a):
    c, y, n = a
    if n == 'PJM storm': r = J.storm((c, y, True, True)); return dict(case=c, year=y, week='December 2022 repeat, 2022 failures and little help', gw=r['short'], gwh=r['gwh'], where='PJM')
    sy = k.system(json.load(open(f'{D}/{c}.json')), y); o = k.solve(sy, k.inputs(sy, k.shapes(n))); u = np.stack([o['short'][w.RI == r].sum(0) for r in range(w.NG)])/1e3
    return dict(case=c, year=y, week=n, gw=round(float(u.sum(0).max()), 1), gwh=round(float(u.sum()*3)), where=', '.join(f'{w.REG[i]} {u[i].max():.1f}' for i in np.argsort(-u.max(1)) if u[i].max() > .05))


def wk0(a): J.OUT = D; return wk(a)


if __name__ == '__main__':
    A = sys.argv[1:]; n = int(os.environ.get('GRID_PROCS', 3))
    if A != ['sum']:
        with get_context('spawn').Pool(n, maxtasksperchild=1) as p: [print(*r, flush=True) for r in p.imap_unordered(go, A)]
    else:
        X.OUT = D; N = [c for c in ('base', 'utility', 'valve', 'all', 'early', 'early+utility', 'early+valve', 'early+all') if os.path.exists(f'{D}/{c}.json')]; Y = [2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040]; R = {}
        for c in N:
            q = X.pack(c)[0]['nat']; d = json.load(open(f'{D}/{c}.json')); g = {}
            for u in d['coal']:
                if u['close'] is not None and u['state'] != 'ccs' and u['close'] < 2041: y = max(2026, last(u['close'])); g[y] = g.get(y, 0)+C.mw[u['i']]/1e3
            R[c] = dict(closed_by_year_end={y: round(g[y], 1) for y in sorted(g)}, moved=len(d['moved']), **{t: [q[t][w.YEARS.index(y)] for y in Y] for t in ('cap_coal', 'gen_coal', 'co2', 'clean', 'cost_total', 'cost_mwh', 'price', 'conv_gw', 'short', 'build_gas', 'build_battery')}, bills=[round(float(np.average(np.array(d['out'][str(y)]['bill_rise'])*w.RETAIL, weights=d['out'][str(y)]['load'])), 2) for y in Y], pjm=[round(d['out'][str(y)]['pjm']['short']/1e3, 1) for y in Y])
        with get_context('spawn').Pool(n) as p: W = p.map(wk0, [(c, y, m) for c in N for y in (2035, 2037, 2040) for m in [*k.WNAMES, 'PJM storm']])
        json.dump(dict(years=Y, runs=R, weeks=[r for r in W if r['gw'] > .05]), open(DATA+'/results/coal_dates.json', 'w'), indent=1)
        for c in N: print('== '+c, *[f'{a}: {b}' for a, b in R[c].items()], sep='\n  ')
        for r in W: r['gw'] > .05 and print(r)
