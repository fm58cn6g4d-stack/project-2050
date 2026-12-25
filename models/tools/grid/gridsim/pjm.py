"""The Mid-Atlantic page's numbers (web/data/pjm.json): rated supply against PJM's requirement in each run, PJM's own projection beside it, and a repeat of
Winter Storm Elliott with the plant failures PJM recorded.   python3 -m gridsim.pjm"""
import json, os
from multiprocessing import get_context
from .base import *
from . import week as k, adequacy as AD
from .runs import OUT, done
GR = [('coal', ('coal', 'coalccs')), ('gas', ('gascc', 'gasct', 'gasst', 'oil', 'gasccs')), ('nuclear', ('nuclear',)), ('hydro', ('water',)), ('wind', ('wind', 'offwind')), ('solar', ('solar',)), ('battery', ('battery', 'ldes')), ('other', ('dr', 'other', 'links')), ('flex', ('datacenters',))]
CASES = ['current', 'plan', 'cl~demand=pjm', 'plan~demand=pjm', 'plan~pjm_rule=off', 'plan~before_dec23', 'plan~idea=flexall', 'plan~idea=flexnow', 'plan~idea=flexnowall', 'plan~demand=pjm+flexnowall', 'plan~idea=midwest20', 'plan~idea=notexas', 'plan~idea=conn4', 'plan~idea=package4', 'plan~idea=package6', 'plan~pps_year=2035', 'plan~pps_year=2045', 'cl~idea=nogas', 'plan~idea=nogas', 'cl~demand=pjm+nogas', 'plan~demand=pjm+nogas', 'plan-credits', 'plan-baaja', 'plan-heat', 'plan-vehicles', 'plan-largeload', 'plan-pps']
# PJM's own report on the storm (July 17, 2023), figures 29 and 38: at the worst hour 33,404 MW of 86,058 MW of gas and 7,165 of 45,183 MW of coal were out; over December 23-25 gas was 77% available
WORST = dict(gas=1-33404/86058, coal=1-7165/45183); REST = dict(gas=.77, coal=1-7165/45183); GASC = ('gascc', 'gascc_new', 'gasct', 'gasct_new', 'gasst', 'gasccs')


def storm(a):
    c, y, real, alone = a; d = json.load(open(f'{OUT}/{c}.json')); sy = k.system(d['out'][str(y)], y, d['setting']); sh = k.shapes('Winter Storm Elliott'); q = k.inputs(sy, sh); P = np.where(AD.PJ)[0]
    if real:      # the week runs December 20 to 26 in three-hour steps: December 24 is steps 32 to 39
        for i, t in enumerate(k.TT):
            g = 'gas' if t in GASC else 'coal' if t.startswith('coal') else None
            if g:
                for s, e, r in ((28, 32, REST), (32, 40, WORST), (40, 48, REST)): q['cap'][i][P, s:e] = np.minimum(q['cap'][i][P, s:e], sy['cap'][t][P, None]*r[g])
    if alone:      # neighbors can spare only the 3.5 GW PJM itself sets aside for emergency imports
        e = AD.PJ[LK.ia.values] != AD.PJ[LK.ib.values]; f, b = LK.mw_fwd.values+sy['link'], LK.mw_rev.values+sy['link']; into = np.where(AD.PJ[LK.ib.values], f, b)[e].sum(); sy['link_rev'] = np.where(e, b*3500/into-LK.mw_rev.values, sy['link']); sy['link'] = np.where(e, f*3500/into-LK.mw_fwd.values, sy['link'])
    o = k.solve(sy, q); u = o['short'][P].sum(0); f = o['flexed'][P].sum(0); L = q['load'][P].sum(0)
    return dict(case=c, year=y, real=real, alone=alone, peak=round(float(L.max())/1e3, 1), short=round(float(u.max())/1e3, 1), hours=int((u > 100).sum()*3), gwh=round(float(u.sum())*3/1e3), flexed=round(float(f.max())/1e3, 1), elsewhere=round(float((o['short'].sum(0)-u).max())/1e3, 1))


if __name__ == '__main__':
    C = {}
    for c in CASES:
        if not done(c): print('not run', c); continue
        O = json.load(open(f'{OUT}/{c}.json'))['out']; Y = [int(y) for y in O]; p = [O[str(y)]['pjm'] for y in Y]; r = lambda v: [round(float(x)/1e3, 1) for x in v]
        C[c] = dict(years=Y, need=r(q['need'] for q in p), have=r(q['have'] for q in p), short=r(q['short'] for q in p), peak=r(q['peak'] for q in p), price=[round(q['price']/365) for q in p], parts={g: r(sum(q['parts'].get(t, 0.) for t in ts) for q in p) for g, ts in GR})
        print(c, dict(zip(Y, C[c]['short'])), 'price', C[c]['price'][3:11])
    q = AD._q; own = dict(years=[int(y) for y in q.index], peak=[round(x/1e3, 1) for x in q.pjm_forecast_peak_mw], need=[round(a*b/1e3, 1) for a, b in zip(q.fpr, q.pjm_forecast_peak_mw)], have=[round(x/1e3, 1) for x in q.pjm_projected_ucap_mw], short=[round(max(-x, 0)/1e3, 1) for x in q.pjm_projected_surplus_ucap_mw])
    jobs = [(c, y, r, al) for c in ('current', 'plan') if done(c) for y in (2029, 2030, 2035, 2040) for r, al in ((False, False), (True, False), (True, True))]
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 2))) as pool: st = pool.map(storm, jobs)
    for s in st: print(s)
    json.dump(dict(cases=C, own=own, storm=st, scale=round(AD.scale(), 3)), open(HERE+'/web/data/pjm.json', 'w'), ensure_ascii=False, separators=(',', ':'))
