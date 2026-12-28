"""Runs a given system (capacity by zone and type in one year of a scenario) through a full week in time order, or through the typical year.
The same small model, written the same way, runs in the page's design mode (web/solver.js); tests/test_web.py compares the two."""
import sys, json, numpy as np
from .base import *
from . import world as w, policy as PO
from .lp import LP
WK = np.load(RAW+'/weeks.npz'); WNAMES = [str(x) for x in WK['names']]; TT = ['coal', 'coalccs', 'gascc', 'gascc_new', 'gasct', 'gasct_new', 'gasst', 'oil', 'gasccs']
CLS = dict(coal='coal', coalccs='coal', gascc='gascc', gascc_new='gascc', gasct='gasct', gasct_new='gasct', gasst='gasst', oil='oil', gasccs='gascc')
HRZ = {}
for _g, _t in (('cc', 'gascc'), ('ct', 'gasct'), ('st', 'gasst'), ('oil', 'oil')):
    q = w.THERM[w.THERM.tech == _t]; m_ = q.groupby('z').apply(lambda u: np.average(u.hr, weights=u.mw), include_groups=False); HRZ[_t] = m_.reindex(range(NZ)).fillna(np.average(q.hr, weights=q.mw)).values
_c = w.COAL.groupby('z').apply(lambda u: pd.Series(dict(hr=np.average(u.hr, weights=u.mw), f=np.average(u.fuel_usd, weights=u.mw))), include_groups=False); HRZ['coal'] = _c.hr.reindex(range(NZ)).fillna(10.8).values; COALF = _c.f.reindex(range(NZ)).fillna(2.5).values
GASX = {'Winter Storm Uri': 6., 'Winter Storm Elliott': 6., 'Low-wind, low-sun winter days': 2., 'Western heat wave': 1.2}
r3 = lambda a, dt: a.reshape(*a.shape[:-1], -1, dt).mean(-1)


def shapes(name, dt=3):
    """Weather, demand shape and equipment availability for one stretch of time; 'year' is the 8 weighted typical days."""
    if name == 'year': i = slice(0, w.NR); f = lambda a: a[:, i]; load, temp, mo = f(w.S_['load']), f(w.TEMP), w.MO[i]; cf = {t: f(w.CF[t]) for t in w.CF}; wt = w.WT; av = {t: f(w.AV[t]) for t in w.AV}; cyc = np.repeat(np.arange(8), 8); gx = 1.; nm = None
    else:
        k = WNAMES.index(name); load, temp = r3(WK['load'][k], dt), r3(WK['temp'][k], dt); T = load.shape[1]; mo = np.full(T, int(WK['month'][k])); cf = {}
        for t in ('wind', 'solar', 'offwind'):
            c = r3(WK[t][k], dt).copy()
            for n, j in w.CC[t].items():
                if not n.endswith('|0'): c[j] *= {'wind': A['new_wind_derate'], 'solar': A['new_solar_derate'], 'offwind': .92}[t]
            cf[t] = c
        storm = name in ('Winter Storm Uri', 'Winter Storm Elliott', 'Low-wind, low-sun winter days', 'Western heat wave'); av = {t: np.stack([avail(t, temp[z], mo) for z in range(NZ)]) if not storm else 1-np.interp(temp, *FO[PM[t]]) for t in w.AV}; wt = np.full(T, float(dt)); cyc = np.zeros(T, int); gx = GASX.get(name, 1.)
    T = load.shape[1]; old = {}; new = {}
    for t in cf:
        o, n = np.zeros((NZ, T)), np.zeros((NZ, T))
        for z in range(NZ):
            j = w.z_col(t, z, 0)
            if j is not None: o[z] = cf[t][j]*w.RAT.get((t, ZS[z]), w.RATN[t])
            c = [w.CC[t][f'{ZS[z]}|{b}'] for b in (1, 2) if f'{ZS[z]}|{b}' in w.CC[t]]
            if c: n[z] = cf[t][c].mean(0)
        old[t], new[t] = o, n
    hl = np.maximum(17-temp, 0)/w._cop(temp); norm = np.maximum((np.maximum(17-w.TEMP[:, :w.NR], 0)/w._cop(w.TEMP[:, :w.NR])@w.WT), 1e-9); hod = (np.arange(T)*dt+1) % 24; ev = np.array([w._ev[int(h//3)] for h in hod])/w._ev.mean()/8760
    return dict(load=load, hp=hl/norm[:, None], ev=ev, old=old, new=new, av=av, wt=wt, cyc=cyc, month=mo, gasx=gx, T=T, dt=dt)


def system(d, y):
    """The parts of a scenario year this model needs, by zone (MW)."""
    o, p = d['out'][str(y)], d['setting']; a = lambda t: np.array(o['cap'].get(t, np.zeros(NZ)), float); vn = {t: np.array(o['vnew'][t], float) for t in o['vnew']}; gn = {t: np.array(o['gnew'][t], float) for t in o['gnew']}; cp = PO.carbon_price(y, p['price_first'], p['price_repeal'], p['price_scale']) if p['price'] else 0.
    cap = dict(coal=a('coal'), coalccs=a('coalccs'), gascc=np.maximum(a('gascc')-gn['gascc'], 0), gascc_new=gn['gascc'], gasct=np.maximum(a('gasct')-gn['gasct'], 0), gasct_new=gn['gasct'], gasst=a('gasst'), oil=a('oil'), gasccs=a('gasccs')); v = {t: (np.maximum(a(t)-vn[t], 0), vn[t]) for t in ('wind', 'solar', 'offwind')}
    parts, dc = o['parts'], np.array(o['dcload'], float)*1e6; dc = np.maximum(dc-np.array(o['dcwait'], float)*8760, 0)
    sh_ = p.get('sens', {}).get('dc_flex_share'); flex = (float(w.ROWS['dc_flex_share'][sh_ or 'value']) if p['largeload'] and y >= 2030 else 0.)*np.maximum(dc-np.array(d['out'][str(p['flex_from'])]['dcload'], float)*1e6, 0)/8760
    return dict(flex=flex, cap=cap, vre=v, nuclear=a('nuclear'), geo=a('geo'), batt=a('battery'), batt_mwh=np.array(o['batt_mwh'], float), psh=a('psh'), ldes=a('ldes'), link=np.array(o['linkcap'], float)-LK.mw_fwd.values, dc=dc, ev=parts['ev'], hp=parts['hp'], base=(w.E25-w.dc_zone(2025))*(1+w.BASEG(p['demand']))**(y-2025)*np.array(o['demand_response'], float), roof=o['roof_gw'], carbon=cp, year=y, q45g=np.array(o['q45g'], float), q45c=float(o['q45c']), capt=p['capture'], gas=p['gas'], sc=np.maximum(state_carbon(y)*1.03**min(y-2026, 20), cp))


def inputs(sy, sh):
    """Numbers for the small model: demand, must-take, wind and solar, plant limits and running costs, zone by time step."""
    y, T, mo = sy['year'], sh['T'], sh['month']; g = w._ng[sy['gas']]; b = np.array([g.loc[min(y, 2050), w._cd[ST[z]]] for z in ZS]); f = w.interp(y, [2025, 2035], [1, .5]); gp = np.minimum((b*(1+(w._ratio-1)*f))[:, None]*np.clip(w._shape[:, mo], .5, 4)*sh['gasx'], 40)
    load = sy['base'][:, None]*sh['load']/8760+sy['dc'][:, None]/8760+(sy['ev']-w.NAT.loc[('cl_L', 2025), 'ev_twh'])*1.05e6*w._rs[:, None]*sh['ev'][None]+sy['hp']*1.05e6*w.HP_Z[:, None]*sh['hp']-sy['roof']*1e3*w.ROOFZ[:, None]*sh['old']['solar']/.82*.68
    must = sy['nuclear'][:, None]*sh['av']['nuclear']+sy['geo'][:, None]*.9+w.IMP[:, mo]; must[ZI['NY_NYCLI']] += 750; must[ZI['MA']] += 720
    for k, v in w.MUST.items(): must += v[:, mo]
    vre = sum(sy['vre'][t][0][:, None]*sh['old'][t]+sy['vre'][t][1][:, None]*sh['new'][t] for t in sy['vre']); cap = np.stack([sy['cap'][t][:, None]*sh['av'][CLS[t]] for t in TT]); sc = sy['sc'][:, None]
    gasc = lambda hr, vom, c=0: hr*(gp+.05291*(1-c)*sc)+vom; cf = COALF[:, None]*(1+.002*(y-2025)); hr = lambda t: HRZ[t][:, None]
    F = lambda a: np.broadcast_to(a, (NZ, T)); mc = np.stack([F(hr('coal')*(cf+.0957*sc)+w.VOM['coal']), F(hr('coal')*1.443*(cf+.0957*((1-sy['capt'])*sc+sy['capt']*(25-sy['q45c'])))+w.VOM['coal']+6.2), gasc(hr('gascc'), w.VOM['gascc']), gasc(6.4, w.VOM['gascc']), gasc(hr('gasct'), w.VOM['gasct']), gasc(9.5, w.VOM['gasct']), gasc(hr('gasst'), w.VOM['gasst']), np.broadcast_to(hr('oil')*(16.6+.0742*sc)+w.VOM['oil'], (NZ, T)), 7.1*(gp+.05291*(.1*sc+.9*(25-sy['q45g'][:, None])))+w.VOM['gasccs']])
    co2 = np.stack([HRZ['coal']*.0957, HRZ['coal']*1.443*.0957*(1-sy['capt']), HRZ['gascc']*.05291, np.full(NZ, 6.4*.05291), HRZ['gasct']*.05291, np.full(NZ, 9.5*.05291), HRZ['gasst']*.05291, HRZ['oil']*.0742, np.full(NZ, 7.1*.05291*.1)]); hy = w.HYD[:, mo]/(DAYS[mo]*24)
    return dict(load=load, must=must, vre=vre, cap=cap, mc=mc, co2=co2, hy=hy, hcap=w.HCAP*.9, wt=sh['wt'], cyc=sh['cyc'])


def solve(sy, q, basis=None):
    """Least-cost running of a fixed system. No building, no plant start-up rules: a plain test of whether the lights stay on and what it costs to run.
    In a single week each deeper slice of a shortage costs slightly more, so a shortage is shared over hours and zones as operators do, and its worst hour is well defined."""
    T = q['load'].shape[1]; spread = q['cyc'].max() == 0; m = LP(); W = q['wt'][None]; dt = 3; L = len(LK); f = LK.mw_fwd.values+sy['link']; r = LK.mw_rev.values+sy.get('link_rev', sy['link']); zi = np.arange(NZ)
    p = m.var('p', (len(TT), NZ, T), 0, q['cap'], q['mc']*W[None]); v = m.var('v', (NZ, T), 0, q['vre'], -.5*W); u = m.var('u', (NZ, T), 0, np.maximum(q['load'], 0)*(.03 if spread else 1), 10000*W); x = m.var('x', (NZ, T), 0, np.inf, 1.*W); h = m.var('h', (NZ, T), np.minimum(.35*q['hy'], q['hcap'][:, None]), q['hcap'][:, None], 0.)
    hc = (LK.hurdle.values[:, None]+.02)*W; a = m.var('a', (L, T), 0, f[:, None], hc); b = m.var('b', (L, T), 0, r[:, None], hc); B = m.rows('bal', (NZ, T), q['load']-q['must'], q['load']-q['must']); [m.add(B, p[i], 1.) for i in range(len(TT))]; m.add(B, v, 1.); m.add(B, u, 1.); D_ = np.maximum(q['load'], 0); more = [m.var(f'u{i}', (NZ, T), 0, .03*D_ if i < 8 else D_, (10000+100*i)*W) for i in range(1, 9)] if spread else []; [m.add(B, z, 1.) for z in more]; m.add(B, x, -1.); m.add(B, h, 1.); fl = m.var('fl', (NZ, T), 0, sy['flex'][:, None] if q['cyc'].max() == 0 else 0., 300.*W); m.add(B, fl, 1.)      # interruptible data centers turn down in a storm week
    ia, ib, ls = LK.ia.values, LK.ib.values, LK.loss.values[:, None]; m.add(B[ia], a, -1.); m.add(B[ib], a, 1-ls); m.add(B[ib], b, -1.); m.add(B[ia], b, 1-ls)
    cy = q['cyc']; nc = cy.max()+1; e = np.zeros((NZ, nc)); [e.__setitem__((slice(None), k), q['hy'][:, cy == k].sum(1)) for k in range(nc)]; H = m.rows('hy', (NZ, nc), 0, e); m.add(H[:, cy], h, 1.)
    first = np.r_[True, cy[1:] != cy[:-1]]; last = np.array([np.where(cy == k)[0][-1] for k in range(nc)]); prev = np.where(first, last[cy], np.arange(T)-1)
    for n, P0, E0, rt in (('b', sy['batt'], sy['batt_mwh'], A['rte_battery']), ('s', sy['psh'], sy['psh']*10, A['rte_psh']), ('l', sy['ldes'], sy['ldes']*100, .45)):
        s_ = np.sqrt(rt); c = m.var('c'+n, (NZ, T), 0, P0[:, None], .4*W); d = m.var('d'+n, (NZ, T), 0, P0[:, None], .4*W); g = m.var('g'+n, (NZ, T), 0, E0[:, None]); wk = n == 'l' and nc == 1; r0 = np.zeros((NZ, T)); r0[:, 0] = E0 if wk else 0; k = m.rows('k'+n, (NZ, T), r0, r0); m.add(k, g, 1.); m.add(k[:, 1:] if wk else k, g[:, prev[1:]] if wk else g[:, prev], -1.); m.add(k, c, -dt*s_); m.add(k, d, dt/s_); m.add(B, c, -1.); m.add(B, d, 1.)
    m.solve(solver='simplex', time=120, basis=basis); g = m.val; W1 = q['wt']; out = {t: g('p')[i] for i, t in enumerate(TT)}; out.update(vre=g('v'), short=g('u')+sum(g(f'u{i}') for i in range(1, 9)) if spread else g('u'), flexed=g('fl'), hydro=g('h'), charge=g('cb')+g('cs')+g('cl'), discharge=g('db')+g('ds')+g('dl'), flow=g('a')-g('b'), price=m.dual('bal')/W, co2=float(sum((g('p')[i]*q['co2'][i][:, None]*W1).sum() for i in range(len(TT)))/1e6), run_cost=float(sum((g('p')[i]*q['mc'][i]*W1).sum() for i in range(len(TT)))/1e9), obj=m.obj, status=m.status, basis=m.basis, spill=q['vre']-g('v'))
    return out
