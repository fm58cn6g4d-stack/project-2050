"""Collects the combined runs of drivers.py and drivers_decided.py for the page and the model card. Kept apart so that changing it never makes the runs stale.
  python3 -m gridsim.drivers_compare      # writes data/results/drivers.json and web/data/drivers.json"""
import json, os, numpy as np
from .base import *
from . import drivers as V, drivers_decided as E, export as X, held as H, runs, world as w
from .dollars import USD
YS = [y for y in w.YEARS if y >= 2027]; GOAL = {2030: 70, 2033: 110, 2035: 140}
# 'plan' (training from 2030) was overtaken by the decision to start in 2029, and the one.* tests by two.*, so they stay out of the page
USE = {n: V.DV for n, c in V.CASES.items() if n not in E.CASES and '=one.' not in n and c['crews'] != 'plan'}; USE.update({n: E.DV for n in E.CASES})


def row(n):
    d = json.load(open(f'{runs.OUT}/{n}.json')); assert runs.done(n) and ('~drivers' not in n or d['dversion'] == USE[n]) and ('~held' not in n or d['hversion'] == H.HV), n
    nat = X.pack(n)[0]['nat']; r = {k: [] for k in ('clean', 'co2', 'cost', 'solar', 'wind', 'battery', 'crews', 'crew_use', 'wire_workers', 'wire_use', 'regions_full', 'transformer_use', 'wind_factory_use', 'short')}
    for y in YS:
        if str(y) not in d['out']:
            for k in r: r[k].append(None)
            continue
        o = d['out'][str(y)]; i = w.YEARS.index(y); c = o['chains']; b = lambda k: (sum(o['add'].get(k, [0]))+sum(o['arrive'].get(k, [0])))/o['step']/1e3; x = d.get('wires', {}).get(str(y)) or {}
        for k, v in dict(clean=nat['clean'][i], co2=nat['co2'][i], cost=round(nat['cost_total'][i]*USD, 1), solar=round(b('solar'), 1), wind=round(b('wind')+b('offwind'), 1), battery=round(b('battery'), 1), crews=round(c['crew']['capacity'][0]/1e3, 1), crew_use=round(c['crew']['used'][0], 2), wire_workers=x.get('workers_k'), wire_use=x.get('used'),
            regions_full=int((np.array(o['conn']) > 1).sum()), transformer_use=round(c['equip']['used'][0], 2), wind_factory_use=round(c['wind']['used'][0], 2), short=nat['short'][i] if 'short' in nat else None).items(): r[k].append(v)
    return r


def main():
    names = {n: n for n in ('plan', 'plan~held=all', 'current')}; names.update({n: n for n in USE}); D, miss = {}, [n for n in USE if not (E.ready(n) if n in E.CASES else V.ready(n))]
    assert not miss, f'{len(miss)} runs to go: {miss[:3]}'
    for n in names: D[n.replace('plan~drivers=two.', 'one.').replace('plan~drivers=', '')] = row(n)
    out = dict(dollars=2026, version=E.DV, years=YS, goal=GOAL, middle=[E.MID[k] for k in ('crews', 'wires', 'permits', 'built')], one={k: {**E.MID, **v} for k, v in E.ONE.items()}, line_workers_added_2036={k: round(V.workers(v)[2036]) for k, v in V.WIRES.items() if v}, gw_connected_now=round(V.connected()/1e3, 1), list_record=V.LIST, runs=D)
    for f in (DATA+'/results/drivers.json', HERE+'/web/data/drivers.json'): json.dump(out, open(f, 'w'), separators=(',', ':'))
    j = {y: i for i, y in enumerate(YS)}
    for n, r in D.items(): print(f'{n:28}', *[f"{y}: {r['solar'][j[y]]+r['wind'][j[y]]:5.0f}" for y in (2028, 2030, 2033, 2035)], ' clean', *[r['clean'][j[y]] for y in (2030, 2035, 2040, 2050)], ' cost', r['cost'][j[2035]], r['cost'][j[2050]], ' wires', r['wire_use'][j[2030]], r['wire_use'][j[2033]], r['wire_use'][j[2035]])


if __name__ == '__main__': main()
