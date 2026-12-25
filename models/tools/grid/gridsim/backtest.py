"""Backtest: dispatch the real 2025 fleet, hour by hour through all 52 weeks, against 2025 demand, fuel prices and weather, and compare
with EIA's records. No plan policy. Run: python3 -m gridsim.backtest [dt hours]."""
import sys, json, time, numpy as np, pandas as pd
from multiprocessing import Pool
from .base import *
from . import dispatch
VT = ['wind', 'solar', 'offwind']
_r = pd.read_csv(DATA+'/vre_ratio.csv'); RAT = {(r.tech, r.zone): r.ratio_used for r in _r.itertuples()}; RATN = pd.read_csv(DATA+'/vre_ratio_us.csv').set_index('tech').ratio.to_dict()   # 2024 performance against the site profiles


MODE = dict(commit=True, self=True, spin=True)
REGI = np.array([sorted(set(Z.transreg)).index(r) for r in Z.transreg])


def setup(scale_vre=False, year_cf=None):
    load = np.load(RAW+'/demand25.npy').astype(float); imp = np.load(RAW+'/foreign25.npy').astype(float); T = 8760; tm = temps(2024) if False else temps_2025()
    fl = pd.read_pickle(RAW+'/fleet_zone.pkl'); fl = groups_2025(fl); fl['z'] = fl.zone.map(ZI)
    gz = pd.read_csv(DATA+'/gen2025_zone.csv'); gm = pd.read_csv(DATA+'/gen2025_zone_month.csv').set_index(['zone', 'tech']); gm.columns = range(12)
    chp = fl.sector.isin(['Industrial CHP', 'Commercial CHP', 'Industrial Non-CHP', 'Commercial Non-CHP'])
    must = imp.copy(); actual = {(r.zone, r.tech): r.net for r in gz.itertuples()}; g_must = {}
    # must-take: nuclear, geothermal, biomass, other, at recorded monthly output (they do not follow prices); on-site industrial plants likewise
    ind = industrial_share()
    for (z, t), r in gm.iterrows():
        sh = 1. if t in ('nuclear', 'geo', 'bio', 'other', 'csp') else ind.get((z, t), 0.) if t in ('gascc', 'gasct', 'gasst', 'coal', 'oil') else 0.
        if sh > 0:
            prof = np.maximum(r.values.astype(float), 0)*sh/(DAYS*24); must[ZI[z]] += prof[MON]; g_must[(z, t)] = float((prof*DAYS*24).sum())
    # wind and solar available: site profiles at existing plants, multi-year mean energy; hour-by-hour shape from EIA-930 2025 where the area reports it
    vre, vp = vre_2025(fl)
    d = fl[~chp & fl.tech.isin(['coal', 'gascc', 'gasct', 'gasst', 'oil'])].copy(); d['cap'] = d.mw*d.share
    cu = pd.read_csv(DATA+'/coal_units.csv').set_index(['pid', 'gid']); cu = cu[~cu.index.duplicated()]; c = d.tech.eq('coal'); k = list(zip(d.pid, d.gid)); sf = pd.read_csv(DATA+'/fuel2025_coal_state.csv', index_col=0).usd_mmbtu
    d['fuel_c'] = [cu.fuel_usd.get(i, np.nan) if a else np.nan for i, a in zip(k, c)]; d['fuel_c'] = d.fuel_c.fillna(d.st.map(sf)).fillna(2.48); d['hr'] = [cu.hr.get(i, 10.9) if a else h for i, a, h in zip(k, c, d.hr)]
    gp = gas_price_2025()[:, MON]; sc = state_carbon(2025); th = []
    for (z, t), q in d.groupby(['z', 'tech']):
        q = q.copy(); q['mc0'] = q.hr*q.fuel_c if t == 'coal' else q.hr; q['g'] = 0; q = q.sort_values('mc0'); q['g'] = quant_groups(q, 'mc0', {'coal': 3, 'gascc': 3, 'gasct': 2}.get(t, 1))
        for g, u in q.groupby('g'):
            cp = u.cap.sum(); 
            if cp < 5: continue
            hr = np.average(u.hr, weights=u.cap); f = np.full(T, np.average(u.fuel_c, weights=u.cap)) if t == 'coal' else np.full(T, 16.6) if t == 'oil' else gp[z]
            co2 = {'coal': .0957, 'oil': .0745}.get(t, .05291); vom = {'coal': A['vom_coal'], 'gascc': A['vom_gascc'], 'gasct': A['vom_gasct'], 'gasst': A['vom_gasst'], 'oil': 8.}[t]
            th.append(dict(z=z, tech=t, cap=cp*avail(t, tm[z], MON), mc=hr*(f+co2*sc[z])+vom, minload={'coal': A['coal_min_load'], 'gascc': A['gascc_min_load']}.get(t, 0) if MODE['commit'] or t == 'coal' else 0, must=(A['selfcommit']*float((u.cap*(~u.sector.astype(str).str.startswith('IPP'))).sum()/cp) if t == 'coal' and MODE['self'] else 0.), hr=hr, co2=co2, capmw=cp))
    hy = np.zeros((NZ, 12)); 
    for (z, t), r in gm.iterrows():
        if t == 'hydro': hy[ZI[z]] += np.maximum(r.values.astype(float), 0)
    hc = fl[fl.tech == 'hydro'].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values
    st = []
    for t, r, hrs in (('battery', A['rte_battery'], A['battery_hours_existing']), ('psh', A['rte_psh'], A['psh_hours'])):
        for z, q in fl[fl.tech == t].groupby('z'):
            p = (q.mw*q.share).sum(); e = ((q.mwh.fillna(q.mw*hrs) if t == 'battery' else q.mw*hrs)*q.share).sum(); st.append(dict(z=z, p=p*.97, e=e, rte=r, tech=t))
    return dict(load=load, must=must, vre=vre, vparts=vp, th=th, hy=hy, hc=hc, st=st, g_must=g_must, actual=actual)


def industrial_share():
    g = pd.read_pickle(RAW+'/ind_share.pkl'); return g


def temps_2025():
    """2025 temperatures are not in the ReEDS file (it ends in 2024), so outages use the 2016-2023 hourly mean by zone with 2025's month: mild on extremes."""
    return np.mean([temps(y) for y in (2018, 2021, 2022, 2023)], axis=0)


def vre_2025(fl):
    b = pd.read_pickle(RAW+'/ba930.pkl'); vp = {}; tot = np.zeros((NZ, 8760)); num = lambda c: pd.to_numeric(b[c], errors='coerce').fillna(0)
    col = {k: [c for c in b.columns if c.startswith(f'Net Generation (MW) from {n}') and 'Adjusted' in c] for k, n in (('wind', 'Wind'), ('solar', 'Solar'))}
    for k in col: b[k] = sum(num(c) for c in col[k])
    H = {k: b.pivot_table(index='h', columns='Balancing Authority', values=k, aggfunc='mean').reindex(range(8760)).fillna(0) for k in col}; ts = {k: v.sum() for k, v in H.items()}
    BA = {'ERCOT': ['ERCO'], 'MISO': ['MISO'], 'SPP': ['SWPP'], 'PJM': ['PJM'], 'NYISO': ['NYIS'], 'ISONE': ['ISNE'], 'CAISO': ['CISO'], 'SERTP': ['SOCO', 'DUK', 'CPLE', 'TVA'], 'FRCC': ['FPL', 'FPC', 'TEC'], 'WestConnect': ['PSCO', 'AZPS', 'SRP', 'PNM', 'WACM'], 'NorthernGrid': ['BPAT', 'PACE', 'NWMT', 'IPCO', 'NEVP']}
    tr = dict(zip(Z.r, Z.transreg)); offs = np.arange(8760)
    for t in VT:
        cols = json.load(open(RAW+f'/cf_{t}_cols.json')); cf = np.load(RAW+f'/cf_{t}.npy', mmap_mode='r'); q = fl[fl.tech == t]
        for z, u in q.groupby('z'):
            n = f'{ZS[z]}|0'
            if n not in cols: continue
            y = cf[:, cols.index(n)]; mw = (u.mw*u.share).sum(); mean = float(y.mean())*RAT.get((t, ZS[z]), RATN.get(t, .9)); k = 'wind' if t != 'solar' else 'solar'; s = H[k][[c for c in BA[tr[ZS[z]]] if ts[k].get(c, 0) > 2e5]].sum(axis=1).values
            shape = s/s.mean() if s.sum() > 5e5 else np.asarray(y[2])/y[2].mean(); shape = np.clip(shape, 0, .97/max(mean, .05)); shape = shape*min(1., 1/shape.mean()) if shape.mean() > 0 else shape
            e = mw*mean*shape; vp[(t, z)] = (mw, mean); tot[z] += e
    return tot, vp


def week(a):
    D, w, dt = a; s = slice(w*168, min(8760, (w+1)*168) if w < 51 else 8760); f = lambda x: x[..., s].reshape(*x.shape[:-1], -1, dt).mean(-1); mo = MON[s][::dt]; n = (s.stop-s.start)
    e = np.array([D['hy'][:, m] for m in mo]).T*dt/(DAYS[mo]*24); lo = np.minimum(.35*e/dt, D['hc'][:, None]); hi = np.repeat(D['hc'][:, None]*.92, len(mo), 1)
    th = [dict(g, cap=f(g['cap']), mc=f(g['mc'])) for g in D['th']]
    r = dispatch.run(f(D['load']), f(D['must']), f(D['vre']), th, (np.minimum(lo, hi), hi, e.sum(1)*1.0), D['st'], LK.mw_fwd.values*1., LK.mw_rev.values*1., dt=dt, spin=A['spin'] if MODE['spin'] else None, reg=REGI)
    P = r['p']*dt; k = [(g['z'], g['tech']) for g in D['th']]
    return dict(p=P.sum(1), vre=(r['vre']*dt).sum(1), hyd=(r['hyd']*dt).sum(1), uns=(r['uns']*dt).sum(1), fwd=(r['fwd']*dt).sum(1), rev=(r['rev']*dt).sum(1), dis=(r['dis']*dt).sum(1), ch=(r['ch']*dt).sum(1), price=(r['price']*f(D['load'])).sum(1), pl=f(D['load']).sum(1), status=r['status'], av=(f(D['vre'])*dt).sum(1), n=r['n'])


def year(D, dt=2, procs=4):
    with Pool(procs) as p: R = p.map(week, [(D, w, dt) for w in range(52)], chunksize=1)
    S = {k: sum(r[k] for r in R) for k in ('p', 'vre', 'hyd', 'uns', 'fwd', 'rev', 'dis', 'ch', 'price', 'pl', 'av')}; S['bad'] = [i for i, r in enumerate(R) if r['status'] != 'Optimal']; return S


FL = ['coal', 'gas', 'nuclear', 'wind', 'solar']
SUPER = {'SERTP': 'Southeast', 'FRCC': 'Florida', 'MISO': 'MISO', 'SPP': 'SPP', 'PJM': 'PJM', 'NYISO': 'New York', 'ISONE': 'New England', 'ERCOT': 'ERCOT', 'CAISO': 'California', 'WestConnect': 'Southwest and Rockies', 'NorthernGrid': 'Northwest'}


def table(D, S):
    """Zone x fuel generation, modeled and recorded (TWh), and CO2."""
    rows = {}; act = D['actual']; agg = lambda t: 'gas' if t.startswith('gas') else t
    add = lambda z, f, m: rows.__setitem__((z, f), rows.get((z, f), 0)+m/1e6)
    co = np.zeros(NZ)
    for g, p in zip(D['th'], S['p']): add(ZS[g['z']], agg(g['tech']), p); co[g['z']] += p*g['hr']*g['co2']/1e6
    for (z, t), v in D['g_must'].items(): add(z, agg(t), v)
    for z in range(NZ):
        av = sum(mw*c*8760 for (t, k), (mw, c) in D['vparts'].items() if k == z); sh = S['vre'][z]/max(S['av'][z], 1)
        for (t, k), (mw, c) in D['vparts'].items():
            if k == z: add(ZS[z], 'solar' if t == 'solar' else 'wind', S['av'][z]*(mw*c*8760/av)*sh)
        add(ZS[z], 'hydro', S['hyd'][z])
    a = {}
    for (z, t), v in act.items():
        f = 'wind' if t == 'offwind' else agg(t); a[(z, f)] = a.get((z, f), 0)+v/1e6
    t = pd.DataFrame({'model': rows, 'actual': a}).fillna(0); t.index.names = ['zone', 'fuel']; t = t.reset_index(); t['region'] = t.zone.map(dict(zip(Z.r, Z.transreg))).map(SUPER); return t, co


def report(D, S):
    t, co = table(D, S); n = t[t.fuel.isin(FL+['hydro', 'oil'])].groupby('fuel')[['model', 'actual']].sum(); n['pct'] = (n.model/n.actual-1)*100
    g = pd.read_csv(DATA+'/gen2025_zone.csv'); ca = g.co2.sum()/1e6; ind = industrial_share(); must = sum(r.co2*(1 if r.tech in ('bio', 'other') else ind.get((r.zone, r.tech), 0)) for r in g.itertuples())/1e6
    r = t[t.fuel.isin(FL)].groupby(['region', 'fuel'])[['model', 'actual']].sum().reset_index(); tot = r.groupby('region').actual.transform('sum'); r = r[r.actual > .10*tot].copy(); r['pct'] = (r.model/r.actual-1)*100
    return n, dict(model=co.sum()+must, actual=ca), r


def flows(S, i930=None):
    tr = Z.transreg.map(SUPER).tolist(); F = {}
    for k, l in LK.iterrows():
        a, b = tr[l.ia], tr[l.ib]
        if a != b: key = tuple(sorted((a, b))); F[key] = F.get(key, 0)+(1 if a == key[0] else -1)*(S['fwd'][k]-S['rev'][k])/1e6
    return F


if __name__ == '__main__':
    t0 = time.time(); MODE.update({k: False for k in ('commit', 'self', 'spin')} if 'plain' in sys.argv else {}); dt = int(sys.argv[1]) if len(sys.argv) > 1 else 2; D = setup(); S = year(D, dt); n, c, r = report(D, S); print('bad weeks', S['bad'], 'unserved TWh', S['uns'].sum()/1e6, 'by zone', {ZS[i]: round(v/1e6, 2) for i, v in enumerate(S['uns']) if v > 1e4})
    print(n.round(1).to_string()); print('CO2 Mt', {k: round(v) for k, v in c.items()}, 'pct', round((c['model']/c['actual']-1)*100, 1)); print(r.round(1).to_string())
    print('flows TWh', {k: round(v, 1) for k, v in flows(S).items()}); print('curtailed TWh by region', pd.Series((S['av']-S['vre'])/1e6).groupby(Z.transreg).sum().round(2).to_dict()); print('avg price', {k: round(v, 1) for k, v in (pd.Series(S['price']).groupby(Z.transreg).sum()/pd.Series(S['pl']).groupby(Z.transreg).sum()).items()}); print('sec', round(time.time()-t0))
    pd.to_pickle((D, S), RAW+'/backtest.pkl')
