"""Page data for the Sources tab (web/data/extras.json): the tests in extras.py, how much of each source the plan has, and what a new steady source would be worth.
  python3 -m gridsim.sources"""
import json, os, numpy as np
from .base import *
from . import world as w, export as X, extras as E, runs
KEEP = ('clean', 'co2', 'cap_coal', 'gen_gas', 'build_gas', 'cost_mwh', 'cost_total', 'acp_twh', 'short', 'cap_battery', 'price', 'curt')
if __name__ == '__main__':
    miss = [k for k in ('none', *E.EX, 'all') if not E.done(k)]; assert not miss, f'not run: {miss}'
    P = json.load(open(runs.OUT+'/plan.json'))['out']; N0 = json.load(open(runs.OUT+'/plan~add=none.json'))['out']
    diff = [(y, k) for y in P for k in P[y] if k not in ('lines', 'siting') and N0[y][k] != P[y][k]]; assert not diff, f'the test with nothing added must match the plan: {diff[:5]}'
    YR = w.YEARS; R = {'plan': {k: X.pack('plan')[0]['nat'][k] for k in KEEP}}; J = {}
    for k in (*E.EX, 'all'):
        o = json.load(open(f'{runs.OUT}/plan~add={k}.json'))['out']; J[k] = o; n = X.pack(f'plan~add={k}')[0]['nat']; R[k] = {q: n[q] for q in KEEP}; R[k]['pjm'] = [round(o[str(y)]['pjm']['short']/1e3, 1) for y in YR]
    for k in R:      # cost over all power people use, rooftop included, so that panels at home don't look dear only because they shrink the grid's sales
        o = P if k == 'plan' else J[k]; R[k]['cost_use'] = [round(R[k]['cost_total'][i]*1e3/(sum(o[str(y)]['load'])+o[str(y)]['parts']['roof']), 2) for i, y in enumerate(YR)]
    R['plan']['pjm'] = [round(P[str(y)]['pjm']['short']/1e3, 1) for y in YR]; J['plan'] = P; pop = w._rs; S = {}
    for k, o in J.items():      # how much of each source, GW, and the ones the main charts lump together
        f = lambda t: [round(sum(o[str(y)]['cap'][t])/1e3, 1) for y in YR]; S[k] = {t: f(t) for t in ('geo', 'nuclear', 'hydro', 'psh', 'battery', 'ldes', 'solar', 'wind', 'offwind', 'gasccs')}; S[k]['roof_twh'] = [round(o[str(y)]['parts']['roof']) for y in YR]; S[k]['shared'] = [round(sum(o[str(y)].get('shared_mw') or [0])/1e3, 1) for y in YR]; S[k]['hours'] = [round(sum(o[str(y)]['batt_mwh'])/max(sum(o[str(y)]['cap']['battery']), 1), 1) for y in YR]; S[k]['gen'] = {t: [round(sum(o[str(y)]['gen'][t])) for y in YR] for t in ('geo', 'nuclear', 'hydro', 'bio')}
    V = {}
    for y in YR:
        q = N0[str(y)]; f = q['firm']; v = (np.array(f['energy'])+f['ces']-np.array(f['conn']))/(.9*8760); V[y] = dict(us=round(float(np.average(v, weights=pop))), reg=[round(float(np.average(v[w.RI == i], weights=pop[w.RI == i]))) for i in range(w.NG)], fuel=round(q['gasprice']+.05291*q['carbon'], 1), gas=round(q['gasprice'], 1), carbon=round(q['carbon']), ces=round(q['cesprice'], 1), fuel_ces=round(q['gasprice']+.05291*q['carbon']+q['cesprice']/6.4, 1))
    json.dump(dict(years=YR, runs=R, amount=S, worth=V, notes=E.EX, regions=list(w.REG)), open(HERE+'/web/data/extras.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    i35, i40, i50 = (YR.index(y) for y in (2035, 2040, 2050))
    for k, r in R.items(): print(f"{k:10}", 'clean', [r['clean'][i] for i in (i35, i40, i50)], 'co2', [r['co2'][i] for i in (i35, i40, i50)], 'coal35', r['cap_coal'][i35], 'cost', [r['cost_use'][i] for i in (i35, i40, i50)], 'pjm', r['pjm'][3:8], 'buyout35', r['acp_twh'][i35], 'geo/nuc', [(S[k]['geo'][i], S[k]['nuclear'][i]) for i in (i35, i40, i50)], 'sh', S[k]['shared'][i35], 'short', r['short'][i35])
