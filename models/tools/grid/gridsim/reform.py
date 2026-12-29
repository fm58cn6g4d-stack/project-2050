"""What if the permitting law kept connection studies faster for good? The plan run lets the law clear the projects already waiting, once; after that, study capacity grows as it always has. Here the regions the law covers
also raise what they sign each year, in even steps, to a set amount for each TWh they used in 2025. The yardstick is what other regions signed in 2025 (LBNL, Queued Up 2026): Texas 6.7 GW per 100 TWh, California 8.0, the Plains 5.4,
the Midwest 2.0. Every other supply chain is held to growth it has shown (held.py), so connections matter.
The other risk is tested too: agreements that don't become plants. PJM counts 103 GW of agreements since 2020 and 23 GW opened (March 2026).
The law covers grid-operator regions from 2030 and, with the plan's own provision, the rest from 2032; Texas is outside it. That the law would do this is an assumption. A June 2026 review found no evidence yet that recent
reforms process requests faster (Advanced Energy United, in Utility Dive).
  python3 -m gridsim.reform run ; python3 -m gridsim.reform compare      # writes data/results/reform.json"""
import hashlib, json, os, sys, time, numpy as np
from .base import *
from . import held as H, industry as I, runs, sim, policy as PO, adequacy as AD, world as w
E25 = np.bincount(w.RI, w.E25, w.NG)/1e8      # 100 TWh, 2025
RTO = np.array([r in ('CAISO', 'ISONE', 'MISO', 'NYISO', 'PJM', 'SPP') for r in w.REG]); TX = np.array([r == 'ERCOT' for r in w.REG]); FROM = np.where(RTO, 2030, 2032)
# name: (GW signed a year per 100 TWh, years to get there, share of agreements built: 65%, or 43%, the share of all agreements signed in 2000-2022)
CASES = {'plan~reform=half': (3.35, 7, 'value'), 'plan~reform=texas': (6.7, 4, 'value'), 'plan~reform=california': (8.0, 3, 'value'), 'plan~reform=texas_fewbuilt': (6.7, 4, 'low'), 'plan~reform=none_fewbuilt': (0., 4, 'low')}
RV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()+H.HV.encode()).hexdigest()[:10]


class Reform(sim.Sim):
    def __init__(s, p, goal, over, few):
        s.goal, s.over = goal, over; super().__init__(p)
        if few: s.a = {**s.a, 'conn_built_most': s.a['conn_built']}      # projects stopped by permits or local opposition can't be saved by paying for grid upgrades

    def limits(s, y, step):
        st = s.ch['studies']; now = st.at(y); s.begin = np.where(FROM > y, now, getattr(s, 'begin', now)); part = np.clip((y-FROM+1)/s.over, 0, 1)*~TX; floor = s.begin+(np.maximum(s.goal*E25*1e3, s.begin)-s.begin)*part
        st.K = st.K+np.maximum(floor-now, 0); return super().limits(y, step)


def one(name):
    t = time.time(); goal, over, built = CASES[name]
    try:
        runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); H.TOP.clear(); H.TOP.update(H.FULL); I.Chain.settle = H.settle_; AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = Reform(runs.scenario(PO.SWITCHES, **({} if built == 'value' else {'sens': {'conn_built': built}})), goal, over, built == 'low'); s.run(); o = runs.pack(s); o['rversion'] = RV; f = f'{runs.OUT}/{name}.json'; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f)
        return name, round(time.time()-t), *[round(float(s.out[y]['clean_share']), 4) for y in (2033, 2035, 2040, 2050)]
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-1500:]


def compare():
    from . import export as X; from .dollars import USD; out = dict(dollars=2026, cases={k: dict(gw_per_100twh=a, years=b, share_built=c) for k, (a, b, c) in CASES.items()}, runs={})
    for n in ('plan~held=all', *CASES, 'plan~held=crews'):
        d = json.load(open(f'{runs.OUT}/{n}.json')); assert runs.done(n) and ('~reform' not in n or d['rversion'] == RV) and ('~held' not in n or d['hversion'] == H.HV), n; nat = X.pack(n)[0]['nat']; r = out['runs'][n] = {}; print(n)
        for y in (2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040, 2050):
            o = d['out'][str(y)]; i = w.YEARS.index(y); b = {k: round((sum(o['add'].get(k, [0]))+sum(o['arrive'].get(k, [0])))/o['step']/1e3, 1) for k in ('wind', 'solar', 'offwind')}
            r[y] = dict(clean=nat['clean'][i], co2=nat['co2'][i], cost=round(nat['cost_total'][i]*USD, 1), built_gw=b, studied_gw=round(sum(o['chains']['studies']['capacity'])/1e3), regions_full=int((np.array(o['conn']) > 1).sum()))
            print('  ', y, r[y]['clean'], *b.values(), 'sum', round(sum(b.values())), 'studied', r[y]['studied_gw'], 'full', r[y]['regions_full'], 'cost', r[y]['cost'], 'co2', r[y]['co2'])
    json.dump(out, open(DATA+'/results/reform.json', 'w'), indent=0)


if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, list(CASES)): print(*r, flush=True)
elif __name__ == '__main__': compare()
