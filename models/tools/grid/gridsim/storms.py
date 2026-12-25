"""Do the real storms cause shortages in the right places? The fleet of the day, the storm's own weather and demand, hour by hour for the week.
Texas in Winter Storm Uri also lost gas supply and unprotected equipment far beyond the national outage curves: the 'as it happened' run uses the
loss FERC and NERC reported; the plain run shows what the standard curves alone give."""
import sys, numpy as np, pandas as pd
from .base import *
from . import dispatch, backtest as B
WK = np.load(RAW+'/weeks.npz'); NAMES = list(WK['names']); E25 = pd.read_csv(DATA+'/zone_energy.csv').twh_2025.values*1e6; SM = np.load(RAW+'/state_mean.npy'); SM25 = np.load(RAW+'/state_mean25.npy'); _sh = E25/np.array([E25[[i for i, q in enumerate(ZS) if ST[q] == ST[z]]].sum() for z in ZS])   # each state's demand that year; zones by their 2025 share


def storm(name, year, texas_loss=None):
    i = NAMES.index(name); T = 168; mo = int(WK['month'][i]); tm = WK['temp'][i]; load = (WK['load'][i]*SM25[:, None]-(SM25-SM[year-2016])[:, None])*_sh[:, None]; F = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = groups_2025(F, year); f['z'] = f.zone.map(ZI); f = f[~f.sheet.eq('Planned')]
    if year == 2021: f = f[(f.y0 < 2021)]
    gp = np.minimum(gas_price_2025()[:, mo]*5, 40); must = np.zeros((NZ, T)); fo = lambda t: 1-np.interp(tm, *FO[PM[t]]); th = []
    for t in ('nuclear', 'geo', 'bio', 'other'): must += f[f.tech == t].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values[:, None]*(fo(t) if t == 'nuclear' else .6)
    vre = np.zeros((NZ, T))
    for t in B.VT:
        cols = json.load(open(RAW+f'/cf_{t}_cols.json'))
        for z, u in f[f.tech == t].groupby('z'):
            k = f'{ZS[z]}|0'
            if k in cols: vre[z] += u.mw.sum()*WK[t][i][cols.index(k)]*B.RAT.get((t, ZS[z]), .85)
    lost = np.zeros((NZ, T))
    for (z, t), u in f[f.tech.isin(['coal', 'gascc', 'gasct', 'gasst', 'oil'])].groupby(['z', 'tech']):
        a = fo(t)[z]; mw = u.mw.sum()
        if texas_loss and ZS[z].startswith('TX_ERCOT') and t != 'oil': cold = np.clip((2-tm[z])/8, 0, 1); a = a*(1-cold*texas_loss)
        lost[z] += mw*(1-a); hr = np.average(u.hr.fillna(10.8), weights=u.mw) if t != 'coal' else 10.6; th.append(dict(z=z, tech=t, cap=mw*a, mc=np.full(T, hr*{'coal': 2.5, 'oil': 16.6}.get(t, gp[z])+4), minload=0))
    hc = f[f.tech == 'hydro'].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values; gm = pd.read_csv(DATA+'/gen2025_zone_month.csv'); h = np.zeros(NZ)
    for r in gm[gm.tech == 'hydro'].itertuples(): h[ZI[r.zone]] = max(r[3+mo], 0)
    e = h/(DAYS[mo]*24)*T; st = [dict(z=z, p=u.mw.sum(), e=u.mw.sum()*(10 if t == 'psh' else 2.5), rte=.82, tech=t) for t in ('psh', 'battery') for z, u in f[f.tech == t].groupby('z')]; lim = lambda c: LK[c].values.astype(float); new = LK.source.astype(str).str.contains('new corridor').values
    r = dispatch.run(load*1., must, vre, th, (np.zeros((NZ, T)), np.repeat(hc[:, None]*.9, T, 1), e), st, lim('mw_fwd'), lim('mw_rev'), spread=True); u = r['uns']
    q = pd.DataFrame(dict(zone=ZS, region=Z.transreg, short_gwh=u.sum(1)/1e3, peak_short_gw=u.max(1)/1e3, lost_gw=lost.max(1)/1e3, min_temp_c=tm.min(1), price=np.median(r['price'], 1), load_peak=load.max(1)/1e3, reserve=(sum_by(th, T)+must+vre+hc[:, None]-load).min(1)/1e3)); q['peak_short_gw'] = [u[i, (u[Z.transreg.values == q.region[i]]).sum(0).argmax()]/1e3 for i in range(NZ)]; return q, r      # each zone's share of its region's worst hour, so a region's zones add up to it


def sum_by(th, T):
    a = np.zeros((NZ, T))
    for g in th: a[g['z']] += g['cap']
    return a


if __name__ == '__main__':
    for nm, y, tl in (('Winter Storm Uri', 2021, None), ('Winter Storm Uri', 2021, .42), ('Winter Storm Elliott', 2022, None)):
        q, r = storm(nm, y, tl); print('==', nm, 'Texas gas and coal loss at full cold:', tl, r['status']); print(q[q.short_gwh > 1].round(1).to_string()); g = q.groupby('region')[['reserve', 'lost_gw', 'load_peak', 'short_gwh']].sum(); g['reserve_pct'] = g.reserve/g.load_peak*100; print(g.sort_values('reserve_pct').head(6).round(1).to_string())
