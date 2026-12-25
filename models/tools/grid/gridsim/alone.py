"""Could each region get through a hard week with no help from its neighbors? Runs each year's system through every hard week twice: with the lines working as usual, and
with every line between regions held at zero. Plants fail at their usual rate for the temperature. Writes web/data/alone.json.   python3 -m gridsim.alone"""
import json, os, numpy as np
from multiprocessing import get_context
from .base import *
from . import week as k, world as w
from .runs import OUT, done
CASES = ['current', 'plan', 'plan~demand=pjm']; YEARS = [2026, 2030, 2035, 2040, 2050]
CROSS = w.RI[LK.ia.values] != w.RI[LK.ib.values]
reg = lambda a: np.stack([np.bincount(w.RI, a[:, t], w.NG) for t in range(a.shape[1])], 1)      # zones to regions, by time step


def one(a):
    c, y, n = a; d = json.load(open(f'{OUT}/{c}.json')); sy = k.system(d['out'][str(y)], y, d['setting']); q = k.inputs(sy, k.shapes(n)); L = reg(q['load']); o = []
    for alone in (False, True):
        s = dict(sy)
        if alone: s['link_rev'] = np.where(CROSS, -LK.mw_rev.values, sy['link']); s['link'] = np.where(CROSS, -LK.mw_fwd.values, sy['link'])
        r = k.solve(s, q); u = reg(r['short']); f = r['flow']; net = np.zeros((w.NG, L.shape[1]))
        for i in np.where(CROSS)[0]: net[w.RI[LK.ib[i]]] += f[i]; net[w.RI[LK.ia[i]]] -= f[i]
        assert not alone or np.abs(net).max() < 1e-3
        o.append(dict(gw=[round(float(x), 1) for x in u.max(1)/1e3], gwh=[round(float(x)) for x in u.sum(1)*3/1e3], hours=[int(x) for x in (u > 100).sum(1)*3], pct=[round(float(x), 2) for x in u.sum(1)/L.sum(1)*100], help=[round(float(x), 1) for x in net.max(1)/1e3]))
    return c, y, n, [round(float(x), 1) for x in L.max(1)/1e3], o


if __name__ == '__main__':
    cs = [c for c in CASES if done(c)]; jobs = [(c, y, n) for c in cs for y in YEARS for n in k.WNAMES]; R = {}
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 2))) as p:
        for c, y, n, peak, (a, b) in p.imap(one, jobs): R.setdefault(c, {}).setdefault(str(y), {})[n] = dict(peak=peak, tied=a, alone=b)
    json.dump(dict(cases=R, years=YEARS, weeks=k.WNAMES, regions=list(w.REG)), open(HERE+'/web/data/alone.json', 'w'), separators=(',', ':'))
    print(len(jobs), 'weeks')
