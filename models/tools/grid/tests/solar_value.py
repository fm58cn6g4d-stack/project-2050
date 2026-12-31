"""What wind and solar earn beside the average price of power, in the plan and today's law. Writes data/results/solar_value.json (2025 dollars). Books nothing.
  python3 tests/solar_value.py            # repeats the two runs, reading prices by hour and zone; checks each against the saved run
  python3 tests/solar_value.py batteries  # the finished systems of 2040 and 2050, run again with a quarter more or fewer batteries and nothing else changed
  python3 tests/solar_value.py lines      # the same for the lines between zones, both directions: a quarter fewer, a quarter more, half more (2035, 2040, 2050). Lines inside a zone aren't in the model, so this can't speak for them
Prices are what one more megawatt-hour is worth in a year in which the model both builds and runs the system. The average is a plant that runs all the time, zones weighted by demand."""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from multiprocessing import get_context
from gridsim import world as w, runs, sim, policy as PO, adequacy as AD, week as k
from gridsim.base import *
Y = (2030, 2035, 2040, 2050); R, S = slice(0, w.NR), slice(w.NR, w.NT); F = DATA+'/results/solar_value.json'


def output(s, t):
    """MW available from technology t by zone and time step: what was there at the start and what the run has built."""
    ex = w.VRE0[t]+s.pipe[t]; v = np.zeros((NZ, w.NT))
    for z in range(NZ):
        if ex[z] > 0: v[z] += ex[z]*w.CF[t][w.z_col(t, z, 0)]*w.RAT.get((t, ZS[z]), w.RATN.get(t, .92))
    for i, b in enumerate(w.BINS.itertuples()):
        if b.tech == t and s.vnew[i] > 0: v[b.z] += s.vnew[i]*w.CF[t][b.col]
    return v


def shares(pr, out, waste, load, wt, cap=None, capflat=None):
    """Average price; what t earned per MWh delivered and per MWh available; and with storm hours and capacity payments, if given."""
    m = load/load.sum(); avg = float(m@(pr@wt)/wt.sum()); de = out-waste; rev = float(((pr*de)@wt).sum()); e, a = float((de@wt).sum()), float((out@wt).sum()); r = dict(average=avg, delivered=rev/e, available=rev/a, share_delivered=rev/e/avg, share_available=rev/a/avg, twh=e/1e6, waste=1-e/a)
    if cap is not None: av2 = avg+float(m@capflat)/8760; r2 = (rev+cap)/a; r.update(average_all=av2, available_all=r2, share_all=r2/av2)
    return {q: round(float(x), 4) for q, x in r.items()}


def one(n):
    runs.timed(60); AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/{n}.npz'); sim.BASIS.update({q[1:]: (z['c'+q[1:]], z['r'+q[1:]]) for q in z.files if q[0] == 'c'}); ref = json.load(open(f'{runs.OUT}/{n}.json')); s = sim.Sim(runs.scenario(PO.SWITCHES if n == 'plan' else ['baaja'])); res = {}
    for i, y in enumerate(s.years):
        s.year(y, y-(s.years[i-1] if i else 2025)); o = s.out[y]; q = ref['out'][str(y)]; assert abs(o['clean_share']-q['clean_share']) < 1e-4 and abs(o['co2'].sum()-sum(q['co2'])) < .1, 'not the saved run'
        if y not in Y: continue
        d = s.m.dual('bal'); pr = d[:, R]/w.WT_ALL[None, R]; st = d[:, S]; tot = {t: output(s, t) for t in ('solar', 'wind', 'offwind')}; al = np.maximum(sum(tot.values()), 1e-6); cu = np.minimum(np.maximum(s.m.val('curt'), 0), al); rt = AD.rating(y); pay = AD.PJ*max(s.pjmv, 0.); ld = np.array(o['load'], float); res[y] = {}
        big = np.argsort(-np.bincount(w.RI, tot['solar'][:, R]@w.WT, w.NG))[:5]; places = {'national': np.ones(NZ, bool), **{w.REG[g]: w.RI == g for g in big}}
        for t in ('solar', 'wind'):
            ex = (w.VRE0[t]+s.pipe[t])+np.bincount(w.BINS.z.values, s.vnew*(w.BINS.tech.values == t), NZ); cap = (st*tot[t][:, S]).sum(1)+pay*rt[t]*ex; flat = st.sum(1)+pay
            res[y][t] = {p: shares(pr[m], tot[t][m][:, R], (cu*tot[t]/al)[m][:, R], ld[m], w.WT, cap[m].sum(), flat[m]) for p, m in places.items() if tot[t][m].sum() > 0}
        res[y]['mix'] = dict(solar_share=round(sum(o['gen']['solar'])/sum(map(sum, o['gen'].values())), 4), battery_gw=round(sum(o['cap']['battery'])/1e3, 1), long_storage_gw=round(sum(o['cap']['ldes'])/1e3, 1))
    return n, res


def batt(a):
    n, y, f, what = a; d = json.load(open(f'{runs.OUT}/{n}.json')); sy = k.system(d, y)
    if what == 'batteries': sy['batt'], sy['batt_mwh'] = sy['batt']*f, sy['batt_mwh']*f
    else: a, b, l = LK.mw_fwd.values, LK.mw_rev.values, sy['link']; sy['link'], sy['link_rev'] = f*(a+l)-a, f*(b+l)-b
    sh = k.shapes('year'); q = k.inputs(sy, sh); o = k.solve(sy, q); r = {}; wa = np.maximum(q['vre']-o['vre'], 0)
    for t in ('solar', 'wind'): v = sy['vre'][t][0][:, None]*sh['old'][t]+sy['vre'][t][1][:, None]*sh['new'][t]; r[t] = shares(o['price'], v, wa*v/np.maximum(q['vre'], 1e-6), q['load']@sh['wt'], sh['wt'])
    return n, y, f, r


if __name__ == '__main__':
    D = json.load(open(F)) if os.path.exists(F) else {}
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4))) as p:
        if sys.argv[1:] == ['lines']:
            D['lines'] = [dict(run=n, year=y, lines=f, **r) for n, y, f, r in p.map(batt, [(n, y, f, 'lines') for n in ('plan', 'current') for y in (2035, 2040, 2050) for f in (.75, 1., 1.25, 1.5)], chunksize=1)]
            D['line_gw'] = {n: {y: round(float(sum(o['linkcap']))/1e3, 1) for y, o in json.load(open(f'{runs.OUT}/{n}.json'))['out'].items()} for n in ('plan', 'plan-baaja', 'plan-baaja-gridlaw', 'current', 'prebaaja')}
        elif sys.argv[1:] == ['batteries']: D['batteries'] = [dict(run=n, year=y, batteries=f, **r) for n, y, f, r in p.map(batt, [(n, y, f, 'batteries') for n in ('plan', 'current') for y in (2040, 2050) for f in (.75, 1., 1.25)])]
        else: D['runs'] = dict(p.map(one, ['plan', 'current']))
    json.dump(D, open(F, 'w'), indent=1); print('written')
