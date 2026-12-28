"""Power sources and tools the plan's main runs leave out or hold at a modest level, tested on top of the adopted plan. None is adopted policy.
  python3 -m gridsim.extras [names]
Each test changes the finished model from the outside, so the main runs and their fingerprint stay as they are; the test 'none' must reproduce the plan run exactly
(tests/test_extras.py). Every number below is sourced or marked as an assumption. The page shows the same notes (EX)."""
import sys, os, json, time, hashlib, numpy as np, pandas as pd
from multiprocessing import get_context
from .base import *
from . import world as w, policy as PO, runs
from .lp import LP
from . import sim
OUT = runs.OUT; XV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()+open(DATA+'/new_hydro.csv', 'rb').read()).hexdigest()[:10]
ramp = lambda y, a, b: float(np.clip((y-a)/(b-a), 0, 1))
CONDUIT = 1410.      # MW, Oak Ridge National Laboratory 2022
EX = {
    'rooftop': 'Much more new rooftop solar from 2029: 7 GW a year on top of what households buy. Half as much home battery power as solar, holding three hours, run as one power plant.',
    'evflex': 'Half of car charging moves within the day to the cheapest hours. One car in ten can also feed 5 kW back, up to 20 kWh a day.',
    'gets': 'Sensors, power-flow controls and better wire add 15% to every AC link by 2033, and help regions connect plants 1 point a year faster.',
    'surplus': 'Solar and batteries share the grid connection of a gas or oil plant and skip the queue. They run when that plant doesn’t. Up to 5% of those plants’ size a year, half in all.',
    'hydro': 'All the upgrades and powered dams in ReEDS’s public data (about 10 GW), every pipe and canal Oak Ridge found (1.4 GW), and 10 GW of new pumped storage, built 2030 to 2045.',
    'geo': 'New-style geothermal at the low end of the national lab’s costs, with twice the room by 2040 and faster growth.',
    'smr': 'Small reactors at the low end of the national lab’s costs, with twice the building pace. State limits stay.',
    'openstates': 'States drop their limits on new reactors. Costs and pace as in the plan.'}
PARTS = {'all': list(k for k in EX if k != 'openstates'), 'none': []}
HYDRO = pd.read_csv(DATA+'/new_hydro.csv').set_index('zone').reindex(ZS); _h = HYDRO.fillna(0)


class XLP(LP):
    """The plan's linear program, with a chance to add to it just before the first solve and to read its prices after."""
    owner = None

    def solve(s, **k):
        o = XLP.owner; F = sys._getframe(1).f_locals if o is not None else None
        if o is not None and not getattr(s, '_x', False):
            s._x = True; n0, m0 = s.n, s.m
            for q in ('lo', 'hi', 'rl', 'ru'): setattr(s, q, [np.concatenate(getattr(s, q)).copy()])
            s.lo0, s.hi0, s.rl0, s.ru0 = s.lo[0], s.hi[0], s.rl[0], s.ru[0]; o.extend(s, F); s.added = (s.n-n0, s.m-m0)
        b = k.get('basis')
        if b is not None and hasattr(s, 'added') and len(b[0]) == s.n-s.added[0] and len(b[1]) == s.m-s.added[1]: k['basis'] = (np.r_[b[0], np.zeros(s.added[0], 'i1')], np.r_[b[1], np.ones(s.added[1], 'i1')])
        return super().solve(**k)


class XSim(sim.Sim):
    def __init__(s, p, parts=(), **k): s.x = set(parts); s.sx = np.zeros(NZ); s.mine = np.zeros(NZ); s.exn = {}; super().__init__(p, **k); XLP.owner = s

    def year(s, y, step, probe=False):
        s.y0 = y-step; a = s.a; r = lambda f: f(y)-f(s.y0); ann = lambda usd_kw, mw, n: usd_kw*1e3*mw*w.crf(a['wacc'], n)      # $ a year
        s.__dict__.setdefault('annu', 0.); D = w.demand.__wrapped__ if hasattr(w.demand, '__wrapped__') else w.demand; X = s.x; s.exnow = {}
        if 'rooftop' in X:
            g = lambda q: 7.*np.clip(q-2028, 0, 12)+3.*max(0, q-2040); s.roofx = g(y); b = r(g)*.5e3*w.ROOFZ; s.bp += b; s.be += 3*b
            s.annu += ann(2300*w._s[min(max(y, 2026), 2050)]/w._s[2026], r(g)*1e3, 25)+ann(3000*w._b[min(max(y, 2026), 2050)]/w._b[2026], b.sum(), 15)      # installed cost to homes and shops, an assumption near today's quotes; falls as large solar and batteries do

            def d2(yy, p, _d=D, **kw):
                L, parts, dc = _d(yy, p, **kw); v = np.zeros_like(L)
                for z in range(NZ): v[z] = s.roofx*1e3*w.ROOFZ[z]*w.CF['solar'][w.z_col('solar', z, 0)]*.68
                parts = dict(parts, roof=parts['roof']+float((v[:, :w.NR]@w.WT).sum()/1e6)); return L-v, parts, dc
            d2.__wrapped__ = D; w.demand = d2
        if 'gets' in X:
            ac = LK.type.eq('AC').values; f = lambda q: .15*ramp(q, 2028, 2033); s.addf += np.where(ac, r(f)*LK.mw_fwd.values, 0); s.annu += r(f)/.15*.05*np.nansum(np.where(ac, LK.ac_cost_musd, 0))*1e6*w.crf(a['wacc'], 20)      # under 5% of the cost of rebuilding the line (DOE)
        if 'hydro' in X:
            f = lambda q: ramp(q, 2029, 2045); u = _h.upgrade_mw.values*r(f); base = np.maximum(w.HCAP, 1.); w.HYD = w.HYD*(1+u/base)[:, None]; hs = w.HYD.sum(0)/w.HYD.sum(); cd = CONDUIT*w.HCAP/w.HCAP.sum()*r(f); dm = _h.dam_mw.values*r(f)
            w.HYD = w.HYD+((dm*_h.dam_cf.values+cd*.5)*8760)[:, None]*hs[None]; w.HCAP = w.HCAP+u+dm+cd; ps = _h.psh_mw.values*r(f); w.PSH = w.PSH.reindex(range(NZ)).fillna(0)+ps
            s.annu += ann(1, (u*_h.upgrade_usd_kw.values+dm*_h.dam_usd_kw.values+cd*_h.dam_usd_kw.replace(0, 7200).values+ps*_h.psh_usd_kw.values).sum(), 50)
        O = super().year(y, step, probe)
        if 'surplus' in X: s.sx += np.maximum(s.m.val('x_share'), 0); O['shared_mw'] = s.sx.copy()
        O['firm'] = s.worth(y); O['xparts'] = sorted(X); return O

    def extend(s, m, F):
        y, yr, B, Tn = F['y'], F['step'], F['B'], w.NT; X = s.x; N = m.names; bal = N['row:bal']; a = s.a
        if 'geo' in X: m.ru0[N['row:geoind']] = max(0, min(10000., 450.*1.35**(y-2029)))*yr if y >= 2029 else 0.
        if 'smr' in X: m.ru0[N['row:nucind']] *= 2
        if 'evflex' in X:
            ev = (F['parts']['ev']-w.NAT.loc[('cl_L', 2025), 'ev_twh'])*1.05e6*w._rs; share = .5*ramp(y, 2028, 2033); base = share*np.maximum(ev, 0)[:, None]*w.EV_S[None]*F['mul'][None]
            dn = m.var('x_evdn', (NZ, Tn), 0, base, 0.); up = m.var('x_evup', (NZ, Tn), 0, 3*base.mean(1, keepdims=True), 0.); m.add(bal, dn, 1.); m.add(bal, up, -1.); cyc = np.arange(Tn)//8; k = m.rows('x_evday', (NZ, Tn//8), 0, 0); m.add(k[:, cyc], dn, 1.); m.add(k[:, cyc], up, -1.)
            car = np.maximum(ev, 0)/3.5*.10*ramp(y, 2030, 2038); P0, E0 = car*5e-3, car*20e-3; q = np.sqrt(.80); ch = m.var('x_ch', (NZ, Tn), 0, P0[:, None], 10*w.WT_ALL[None]); di = m.var('x_di', (NZ, Tn), 0, P0[:, None], 20*w.WT_ALL[None]); so = m.var('x_so', (NZ, Tn), 0, E0[:, None])      # a car uses about 3.5 MWh a year; $20 a MWh for battery wear (assumption)
            k = m.rows('x_soc', (NZ, Tn), 0, 0); m.add(k, so, 1.); m.add(k, so[:, F['prev']], -1.); m.add(k, ch, -3*q); m.add(k, di, 3/q); m.add(bal, ch, -1.); m.add(bal, di, 1.); s.exnow['v2h_gw'] = float(P0.sum()/1e3)
        if 'surplus' in X:
            G = F['G']; host = [i for i, g in enumerate(G) if g['tech'] in ('gascc', 'gasct', 'gasst', 'oil')]; zg = F['zg'][host]; cap = np.bincount(zg, [G[i]['cap'] for i in host], NZ); room = np.maximum(np.minimum(cap*.5-s.sx, .05*cap*yr), 0) if y >= 2029 else np.zeros(NZ)
            sx = m.var('x_share', (NZ,), 0, room, 0.); m.add(N['row:conn'][w.RI], sx, -1.); k = m.rows('x_real', (NZ,), 0, np.inf); j = np.where(B.tech.values == 'solar')[0]; m.add(k[B.z.values[j]], N['n'][j], 1.); m.add(k, N['n_bp'], .5); m.add(k, sx, -1.)
            sol = np.stack([w.CF['solar'][w.z_col('solar', z, 1) if w.z_col('solar', z, 1) is not None else 0] for z in range(NZ)]); k = m.rows('x_poi', (NZ, Tn), -np.inf, np.maximum(cap[:, None]-s.sx[:, None]*sol, 0)); m.add(k[zg], N['p'][host], 1.); m.add(k, sx[:, None], sol)      # plant and solar together never exceed the connection, which outlives a plant that closes

    def worth(s, y):
        """What one more megawatt of steady clean power is worth in each zone, $ a year at 90% output: energy, storms and the clean standard, less the room it takes in the connection queue."""
        m = s.m; v = m.dual('bal').sum(1)*.9; k = lambda n: float(m.dual(n)[0]); return dict(energy=v, ces=.9*8760*k('ces') if s.O['need'] else 0., conn=-m.dual('conn')[w.RI], pjm=max(s.pjmv, 0.))


def one(a):
    runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); t = time.time(); f = f'{OUT}/plan~add={a}.json'; keep = (w.HYD.copy(), w.HCAP.copy(), w.PSH.copy(), w.demand, w.capex, sim.GEO.copy(), w.NUCOK.copy())
    try:
        X = PARTS.get(a, [a]); p = PO.setting(**{**{'baaja': False}, **{q: PO.ON[q] for q in PO.SWITCHES}, **({'conn_extra': .01} if 'gets' in X else {}), **({'sens': {'nuclear_zone_mw': 'high'}} if 'smr' in X else {})}); sim.LP = XLP; c0 = w.capex
        g = {}
        for t_, fn, i in (('geo', 'geo_ATB_2024_advanced', 1.19), ('nuclear', 'nuclear-smr_ATB_2024_advanced', 1.10)):      # to 2025 dollars, consumer prices
            d = pd.read_csv(REEDS+f'/plant_characteristics/{fn}.csv'); g[t_] = i*(d[(d.Tech == 'egs') & (d.Depth == 'nearfield') & d['Geo class'].isin([1, 2, 3])].groupby('Year')['Cap cost 1000$/MW'].mean() if t_ == 'geo' else d.set_index('t').capcost)
        cheap = ([] if 'geo' not in X else ['geo'])+([] if 'smr' not in X else ['nuclear']); w.capex = lambda t, y, which='central': float(g[t][min(max(y, 2026), 2050)])*1e3 if t in cheap else c0(t, y, which)
        if 'geo' in X: sim.GEO = sim.GEO*2
        if 'openstates' in X: w.NUCOK = np.ones(NZ)
        sim.BASIS.clear(); z = np.load(f'{OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = XSim(p, parts=X).run(); o = runs.pack(s); o['xversion'] = XV; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f); return (a, round(time.time()-t), *[round(s.out[q]['clean_share'], 4) for q in (2035, 2040) if q in s.out])
    except Exception as e: import traceback; return a, 'ERROR', repr(e), traceback.format_exc()[-1200:]
    finally: w.HYD, w.HCAP, w.PSH, w.demand, w.capex, sim.GEO, w.NUCOK = keep; sim.LP = LP; XLP.owner = None


def done(a):
    f = f'{OUT}/plan~add={a}.json'; return os.path.exists(f) and (lambda o: o.get('xversion') == XV and o['version'] == runs.VERSION)(json.load(open(f)))


if __name__ == '__main__':
    todo = [k for k in (sys.argv[1:] or ['none', *EX, 'all']) if not done(k)]; print(len(todo), 'to run', flush=True)
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as p:
        for r in p.imap_unordered(one, todo): print(*r, flush=True)
