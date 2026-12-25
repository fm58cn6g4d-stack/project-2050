"""Tests asked for by the regional grid session: coal units that the 2040 rule would close get fixed earlier dates. Outside the model's own code; writes only to raw/coal.
  coalrun.py base | sched | all | utility | idle"""
import sys, os, json, math, time, numpy as np, pandas as pd
from gridsim import world as w, policy as PO, runs, sim
from gridsim.base import *
D = RAW+'/coal'; C = w.COAL; mode = sys.argv[1]
last = lambda c: math.ceil(c-.5)-1      # last year a unit runs, by the model's own rule (gone once close <= y+.5)


class CSim(sim.Sim):
    force = {}; conv = {}; rec = {}
    def coal_decide(s, y, step, sc, capval):
        c = s.coal; z = c.z.values; mc = (c.hr*(c.fuel_usd*(1+.002*(y-2025))+c.co2r*sc[z])+s.a['vom_coal']).values; av = w.AV['coal'][z]; pays = s.pr[z] > mc[:, None]
        s.rec[y] = dict(hours=np.where(pays, av, 0.)[:, :w.NR]@w.WT, capval=capval[z]/1e3)
        super().coal_decide(y, step, sc, capval); s.rec[y].update(margin=c.margin.values.copy(), neg=c.neg.values.copy())
        if y >= 2029:
            for i, d in s.force.items():
                if c.at[i, 'state'] in ('run', 'notice'): c.at[i, 'close'] = d; c.at[i, 'state'] = 'notice' if d <= y+2 else 'run'; c.at[i, 'why'] = 'plan test: fixed closing date'; c.at[i, 'conv'] = self_conv[i]


def go(name, **kw):
    runs.timed(60.); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.clear(); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
    t = time.time(); s = CSim(runs.scenario(runs.SW, **kw)).run(); o = runs.pack(s); json.dump(o, open(f'{D}/{name}.json', 'w')); print(name, round(time.time()-t), 'seconds', {y: round(float(s.out[y]['coal_mw'])/1e3, 1) for y in s.years if 2030 <= y <= 2040}, flush=True); return s, o


if mode == 'base':
    s, o = go('base'); P = json.load(open(runs.OUT+'/plan.json'))['out']; diff = [(y, k) for y in P for k in P[y] if k != 'lines' and P[y][k] != o['out'][y][k]]; print('same as the plan run:', not diff, diff[:3])
    K = pd.DataFrame(dict(pid=C.pid, gid=C.gid, plant=C.plant, st=C.st, county=C.county, zone=C.zone, kind=C.kind, mw=C.mw, y0=C.y0)); K['last'] = [last(x) if x == x else None for x in s.coal.close]; K['why'] = s.coal.why; K['conv'] = s.coal.conv; K['late'] = s.coal.close.eq(2039.99)
    r = s.rec; K['hours35'] = r[2035]['hours'].round(); K['short35'] = r[2035]['capval'] > 170; stick = np.where(C.kind.eq('merchant'), 0, 10.); K['held'] = np.any([(r[y]['neg'] >= 2) & (r[y]['capval'] > 170) for y in (2029, 2030, 2031, 2032, 2033, 2034, 2035, 2037)], 0); K.to_pickle(D+'/units.pkl')
    L = K[K.late]; print(len(L), round(L.mw.sum()/1e3, 1), 'GW late;', L.groupby('kind').mw.agg(['sum', 'count']), 'short', L[L.short35].mw.sum(), 'held', L[L.held].mw.sum(), 'conv', L[L.conv].mw.sum()); print(K[~K.late].groupby('last').mw.sum()/1e3); print(L.hours35.describe())
elif mode == 'sched':
    K = pd.read_pickle(D+'/units.pkl'); own = {y: K[~K.late & K['last'].eq(y)].mw.sum() for y in range(2033, 2040)}; T = K[K.late].mw.sum(); lo, hi = 0., 1e5
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if sum(max(m-v, 0) for v in own.values()) < T else (lo, m)
    tgt = {y: max(hi-v, 0) for y, v in own.items()}; q = K[K.late].sort_values(['short35', 'hours35', 'y0']); ys = list(tgt); cum = np.cumsum(list(tgt.values())); mid = q.mw.cumsum()-q.mw/2; yr = [ys[min(int(np.searchsorted(cum, x)), 6)] for x in mid]; K['fixed'] = pd.Series(yr, index=q.index); K.to_pickle(D+'/units.pkl')
    print('level', round(hi/1e3, 1), 'own', {y: round(v/1e3, 1) for y, v in own.items()}, 'late units', (K.groupby('fixed').mw.sum()/1e3).round(1).to_dict(), 'utility only', (K[K.kind.ne('merchant')].groupby('fixed').mw.sum()/1e3).round(1).to_dict())
else:
    K = pd.read_pickle(D+'/units.pkl'); self_conv = K.conv.to_dict(); f = K[K.late & (K.kind.ne('merchant') if mode == 'utility' else True)] if mode != 'idle' else K[:0]
    CSim.force = {i: float(y)+.99 for i, y in f.fixed.items()}; s, o = go(mode, **({'coal_idle': True} if mode == 'idle' else {}))
    if mode == 'idle': print(s.coal[s.coal.why.str.startswith('plan test')].groupby('close').mw.sum())
    if f.shape[0]: bad = [i for i, y in f.fixed.items() if last(s.coal.close[i]) != y]; print('forced units', len(f), 'not on their date', len(bad))
