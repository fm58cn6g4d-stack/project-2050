"""Makes the page's week-by-week results (web/data/weeks), the design mode's starting systems, weather and constants (web/data/design) and weekindex.json.
  python3 -m gridsim.pages"""
import os, sys, json, numpy as np
from multiprocessing import get_context
from .base import *
from . import world as w, week as k
from .runs import OUT
W = HERE+'/web/data'; YEARS = [2026, 2030, 2035, 2040, 2050]; CASES = ['current', 'plan']
ABOUT = {'Winter Storm Uri': 'February 12 to 18, 2021. Record cold reached deep into Texas; millions of homes there lost power, some for days.',
         'Winter Storm Elliott': 'December 20 to 26, 2022. A fast freeze across the eastern half of the country. Utilities in Tennessee and the Carolinas had to cut power to some customers.',
         'Western heat wave': 'September 2 to 8, 2022. California hit record demand and came close to rolling blackouts.',
         'Low-wind, low-sun winter days': 'January 11 to 17, 2019. The two winter days from 2016 to 2023 when wind and sun together gave the country the least power for its demand.',
         'A typical spring week': 'April 16 to 22, 2023. Mild weather, strong sun and wind, and low demand: when extra wind and solar goes to waste.',
         'A typical hot week': 'July 25 to 31, 2023. Air conditioning runs hard across the East and Texas.'}
R1 = lambda a, d=2: [[round(float(x), d)+0. for x in r] for r in a]
reg = lambda a: np.stack([a[w.RI == r].sum(0) for r in range(w.NG)])/1e3
INT = lambda a, s=1: np.round(np.asarray(a, float)*s).astype(int).ravel().tolist()


def one(cy):
    c, y = cy; d = json.load(open(f'{OUT}/{c}.json')); sy = k.system(d['out'][str(y)], y, d['setting']); res = []; bad = []
    J = dict(cap={t: INT(v) for t, v in sy['cap'].items()}, vre={t: [INT(a), INT(b)] for t, (a, b) in sy['vre'].items()}, **{t: INT(sy[t]) for t in ('flex', 'nuclear', 'geo', 'batt', 'batt_mwh', 'psh', 'ldes', 'link', 'dc', 'base')}, **{t: float(sy[t]) for t in ('ev', 'hp', 'roof', 'carbon')}, year=y, gas=sy['gas'], q45g=[round(float(x), 2) for x in sy['q45g']], q45c=sy['q45c'], capt=sy['capt'], sc=[round(float(x), 3) for x in sy['sc']])
    json.dump(J, open(f'{W}/design/{c}_{y}.json', 'w'), separators=(',', ':'))
    for n in k.WNAMES:
        sh = k.shapes(n); q = k.inputs(sy, sh); o = k.solve(sy, q); T = q['load'].shape[1]
        if o['status'] != 'Optimal': bad.append((c, y, n, o['status']))
        av = {t: sy['vre'][t][0][:, None]*sh['old'][t]+sy['vre'][t][1][:, None]*sh['new'][t] for t in sy['vre']}; f = o['vre']/np.maximum(q['vre'], 1e-6); nuc = sy['nuclear'][:, None]*sh['av']['nuclear']; net = np.zeros((NZ, T)); np.add.at(net, LK.ia.values, o['flow']); np.add.at(net, LK.ib.values, -o['flow'])
        res.append({m: R1(reg(v)) for m, v in dict(coal=o['coal']+o['coalccs'], hydro=o['hydro'], gas=sum(o[t] for t in k.TT if t[:4] != 'coal'), nuclear=nuc, wind=(av['wind']+av['offwind'])*f, solar=av['solar']*f, battery=o['discharge'], other=q['must']-nuc, net=net, short=o['short'], load=q['load'], charge=o['charge']).items()})
    json.dump(res, open(f'{W}/weeks/{c}_{y}.json', 'w'), separators=(',', ':')); return c, y, [round(float(np.array(r['short']).sum(0).max()), 1) for r in res], bad


def fixed():
    mc = np.zeros((NZ, 12)); mu = np.zeros((NZ, 12))
    for t, v in w.MUST.items(): mu += v; mc += v if t in ('geo', 'csp') else 0
    f2 = lambda a, d=3: [[round(float(x), d) for x in r] for r in a]; f1 = lambda a, d=4: [round(float(x), d) for x in a]
    C = dict(zones=ZS, links=[[int(a), int(b), round(f), round(r), round(h, 3), round(l, 5)] for a, b, f, r, h, l in zip(LK.ia, LK.ib, LK.mw_fwd, LK.mw_rev, LK.hurdle, LK.loss)], gasAEO={c: {y: f1([w._ng[c].loc[y, w._cd[ST[z]]] for z in ZS]) for y in YEARS} for c in ('central',)}, gasRatio=f1(w._ratio), gasShape=f2(np.clip(w._shape, .5, 4), 4), coalFuel=f1(k.COALF), hr={t: f1(v) for t, v in k.HRZ.items()}, vom=w.VOM, hydro=f2(w.HYD/(DAYS*24), 1), imports=f2(w.IMP, 1), must=f2(mu, 1), mustClean=f2(mc, 1), mustCO2=round(float(sum((v*DAYS*24).sum()*w.MUST_CO2.get(t, 0) for t, v in w.MUST.items())/1e6), 1), hcap=f1(w.HCAP*.9, 1), share=f1(w._rs, 7), hpZ=f1(w.HP_Z, 7), ev25=float(w.NAT.loc[('cl_L', 2025), 'ev_twh']), rteB=A['rte_battery'], rteP=A['rte_psh'], ny=ZI['NY_NYCLI'], ma=ZI['MA'])
    json.dump(C, open(W+'/design/constants.json', 'w'), separators=(',', ':'))
    for i, n in enumerate(['year']+k.WNAMES):
        s = k.shapes(n); json.dump(dict(N=NZ, T=int(s['T']), wt=[float(x) for x in s['wt']], cyc=INT(s['cyc']), month=INT(s['month']), gasx=float(s['gasx']), ev=[float(x) for x in s['ev']], load=INT(s['load'], 1000), hp=INT(s['hp'], 1e7), old={t: INT(v, 1000) for t, v in s['old'].items()}, new={t: INT(v, 1000) for t, v in s['new'].items()}, av={t: INT(v, 1000) for t, v in s['av'].items()}), open(f'{W}/design/shape_{i}.json', 'w'), separators=(',', ':'))
    json.dump(dict(years=YEARS, weeks=[dict(n=n, start=str(d), about=ABOUT[n]) for n, d in zip(k.WNAMES, k.WK['start'])], shapes=['A typical year']+k.WNAMES, storms=[1+k.WNAMES.index(n) for n in ('Winter Storm Uri', 'Winter Storm Elliott', 'Low-wind, low-sun winter days', 'Western heat wave', 'A typical hot week')]), open(W+'/weekindex.json', 'w'), separators=(',', ':'))


if __name__ == '__main__':
    os.makedirs(W+'/weeks', exist_ok=True); os.makedirs(W+'/design', exist_ok=True); fixed(); print('fixed files done', flush=True)
    if len(sys.argv) < 2:
        with get_context('spawn').Pool(int(os.environ.get("GRID_PROCS", 4))) as p:
            for r in p.imap_unordered(one, [(c, y) for c in CASES for y in YEARS]): print(*r, flush=True)
