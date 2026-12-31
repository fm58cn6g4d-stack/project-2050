"""Reads the finished runs of gridsim/people.py and compares them by region: demand, shortages in the worst storm hours, new lines, prices and cost. Money comes out in 2026 dollars.
'stations' tests whether access to trains would change where people choose to live, on an early draft of an illustrative rail network (workshop sketch). '_full' versions move all the growth that could be steered: an upper limit, not a forecast.
  python3 -m gridsim.people_compare          # writes data/results/people_runs.json and the page's web/data/people.json (just the second: add the word page)"""
import json, os, sys, numpy as np
from multiprocessing import get_context
from .base import *
from . import world as w, runs, people as Q, week as k, pjm as J, export as X
from .dollars import USD
Y = [2030, 2035, 2040, 2050]; ALL = ['plan', 'current', *Q.RUNS]; reg = lambda v: np.bincount(w.RI, np.asarray(v, float), w.NG)
_sys, _inp = k.system, k.inputs


def _system(d, y):
    """The storm-week model rebuilds demand from national totals; a people run saves where its homes, cars and heat pumps are, so use that."""
    sy = _sys(d, y); q = d['out'][str(y)]['parts'].get('zones'); sy['zones'] = q
    if q: sy['base'] = np.array(q['base'])*1e6
    return sy


def _inputs(sy, sh):
    q = _inp(sy, sh); z = sy.get('zones')
    if z: q['load'] = q['load']+z['car_twh']*1.05e6*(np.array(z['cars'])-w._rs)[:, None]*sh['ev'][None]+sy['hp']*1.05e6*(np.array(z['heat'])-w.HP_Z)[:, None]*sh['hp']
    return q


k.system, k.inputs = _system, _inputs


def storm(a):
    n, y, m = a
    if m == 'PJM': r = J.storm((n, y, True, True)); v = np.zeros(w.NG); v[w.REG.index('PJM')] = r['short']; return n, y, 'December 2022 repeat, 2022 failures and little help', v.tolist()
    sy = k.system(json.load(open(f'{runs.OUT}/{n}.json')), y); o = k.solve(sy, k.inputs(sy, k.shapes(m))); return n, y, m, (np.stack([o['short'][w.RI == r].sum(0) for r in range(w.NG)]).max(1)/1e3).tolist()


def lines(d, y):
    """New lines carrying power by year y, GW, half counted at each end; and national miles and GW."""
    v = np.zeros(NZ); mi = gw = 0
    for l in d['lines']:
        if l['done'] and 2025.99 < l['done'] <= y+.5 and l['a'] is not None and l['b'] is not None and l['mw']: v[l['a']] += l['mw']/2e3; v[l['b']] += l['mw']/2e3; mi += l['miles'] or 0; gw += l['mw']/1e3
    return reg(v), mi, gw


def page():
    """The page's table: region by region, each setting beside the main run, for the plan and today's law."""
    D = json.load(open(DATA+'/results/people_runs.json')); S = {}; G = D['regions']; ppl = {s: {y: reg(Q.people(y, s)) for y in Y} for s in Q.SETTINGS}; now = reg(Q.PZ.people_2024.values)
    for q in D['storms']:
        if not q['week'].startswith('December 2022 repeat'): a = S.setdefault(q['run'], {}).setdefault(str(q['year']), [0.]*len(G)); S[q['run']][str(q['year'])] = [max(x, z) for x, z in zip(a, q['gw'])]
    f = lambda n: dict(load={y: [round(x, 1) for x in r['load']] for y, r in D['runs'][n].items()}, lines={y: [round(x, 1) for x in r['lines']] for y, r in D['runs'][n].items()}, spend={y: [round(x, 1) for x in r['spend']] for y, r in D['runs'][n].items()}, short={y: [round(x, 1) for x in v] for y, v in S[n].items()}, nat={y: {a: float(r['nat'][a]) for a in ('load', 'clean', 'co2', 'cost', 'line_gw')} for y, r in D['runs'][n].items()}, pjm={str(q['year']): max(q['gw']) for q in D['storms'] if q['run'] == n and q['week'].startswith('December 2022 repeat')})
    json.dump(dict(regions=G, dollars=2026, people=dict(now=[round(x) for x in now], **{s: {str(y): [round(x) for x in v] for y, v in o.items()} for s, o in ppl.items()}), runs={n: f(n) for n in ALL}), open(HERE+'/web/data/people.json', 'w'), separators=(',', ':'))


if __name__ == '__main__' and sys.argv[1:] == ['page']: page()
elif __name__ == '__main__':
    R = {}
    for n in ALL:
        assert (Q.done(n) if '~people' in n else runs.done(n)), n+' has not been run'; d = json.load(open(f'{runs.OUT}/{n}.json')); nat = X.pack(n)[0]['nat']; r = R[n] = {}
        for y in Y:
            o = d['out'][str(y)]; i = w.YEARS.index(y); ld = np.array(o['load'], float); pr = np.array(o['price'], float); g, mi, gw = lines(d, y)
            r[y] = dict(load=reg(ld).round(2).tolist(), price=(reg(ld*pr)/reg(ld)*USD).round(2).tolist(), spend=(reg(ld*pr)/1e3*USD).round(2).tolist(), lines=g.round(2).tolist(), plan_short=(reg(o['suns'])/1e3).round(2).tolist(), pjm_short=round(o['pjm']['short']/1e3, 2),
                nat=dict(load=round(float(ld.sum()), 1), base=round(o['parts']['base'], 2), dc=round(o['parts']['dc'], 2), clean=nat['clean'][i], co2=nat['co2'][i], coal=nat['cap_coal'][i], cost=round(nat['cost_total'][i]*USD, 1), price=round(nat['price'][i]*USD, 2), miles=round(mi), line_gw=round(gw, 1), curt=nat['curt'][i], wait=nat['wait'][i]))
    jobs = [(n, y, m) for n in ALL for y in (2035, 2040, 2050) for m in [*k.WNAMES[:4], 'PJM']]
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4))) as p: S = p.map(storm, jobs)
    json.dump(dict(regions=list(w.REG), years=Y, dollars=2026, runs=R, storms=[dict(run=a, year=b, week=c, gw=[round(x, 2) for x in v]) for a, b, c, v in S]), open(DATA+'/results/people_runs.json', 'w'), indent=0)
    page(); print('written')
