"""Reruns the 2025 test and the storm tests and saves the numbers (data/results/backtest.json). tests/collect.py adds the plain-words notes for the page.
  python3 -m gridsim.validate [storms]"""
import json, os, sys, time
from .base import *
from . import backtest as B, storms


def past():
    o = []
    for nm, y, tl in (('Winter Storm Uri', 2021, None), ('Winter Storm Uri', 2021, .42), ('Winter Storm Elliott', 2022, None)):
        q, _ = storms.storm(nm, y, tl); g = q.groupby('region')[['reserve', 'lost_gw', 'load_peak', 'short_gwh', 'peak_short_gw']].sum(); g['reserve_pct'] = g.reserve/g.load_peak*100
        o.append(dict(name=nm, extra_loss=tl, regions={k: {a: round(float(b), 1) for a, b in v.items()} for k, v in g.iterrows()}))
    return o


def main():
    os.makedirs(DATA+'/results', exist_ok=True); t = time.time()
    if 'storms' in sys.argv: R = json.load(open(DATA+'/results/backtest.json')); R['storms'] = past(); json.dump(R, open(DATA+'/results/backtest.json', 'w'), indent=1); return      # only the storms
    D = B.setup(); R = {}
    for mode, on in (('full', True), ('plain', False)):
        B.MODE.update({k: on for k in ('commit', 'self', 'spin')}); S = B.year(D, 3); n, c, r = B.report(D, S); cur = pd.Series((S['av']-S['vre'])/1e6).groupby(Z.transreg).sum()
        R[mode] = dict(national=[dict(fuel=f, model=round(q.model, 1), actual=round(q.actual, 1)) for f, q in n.iterrows()], co2={k: round(float(v), 1) for k, v in c.items()}, regional=[dict(region=q.region, fuel=q.fuel, model=round(q.model, 1), actual=round(q.actual, 1)) for q in r.itertuples()], flows=[[a, b, round(float(v), 1)] for (a, b), v in B.flows(S).items()], curtailed={k: round(float(v), 2) for k, v in cur.items()}, unserved_twh=round(float(S['uns'].sum()/1e6), 3), weeks_near_optimal=len(S['bad'])); print(mode, round(time.time()-t), 's', flush=True)
    R['storms'] = past()
    json.dump(R, open(DATA+'/results/backtest.json', 'w'), indent=1); print('saved', round(time.time()-t), 's')


if __name__ == '__main__': main()
