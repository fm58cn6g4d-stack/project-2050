"""Loads processed data and builds the 2025 starting system. Money is in 2025 dollars; energy in MWh, power in MW."""
import os, json, csv
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DATA = os.path.join(HERE, 'data')
RAW = os.environ.get('GRID_RAW', '/tmp/claude-0/s/134521674073/scratchpad/raw'); REEDS = os.environ.get('GRID_REEDS', '/home/user/reeds-model/reeds/inputs')
A = {r['key']: float(r['value']) for r in csv.DictReader(open(DATA+'/assumptions.csv'))}
Z = pd.read_csv(DATA+'/zones.csv'); ZS = Z.r.tolist(); NZ = len(ZS); ZI = {z: i for i, z in enumerate(ZS)}; ST = dict(zip(Z.r, Z.st))
LK = pd.read_csv(DATA+'/links.csv'); LK['ia'] = LK.a.map(ZI); LK['ib'] = LK.b.map(ZI); hr = pd.read_csv(REEDS+'/zones/z54/hierarchy.csv').set_index('r').hurdlereg.to_dict(); hr.update(VA_E='PJM', VA_W='PJM')
LK['hurdle'] = [0. if hr[a] == hr[b] else A['hurdle_usd_mwh'] for a, b in zip(LK.a, LK.b)]
LK['loss'] = [min(.12, m/100*(A['loss_ac_per_100mi'] if t != 'DC' else A['loss_dc_per_100mi'])+(0 if t == 'AC' else .014)) for m, t in zip(LK.miles, LK.type)]
DAYS = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]); MON = np.repeat(np.arange(12), DAYS*24)
RGGI = 'CT DE ME MD MA NH NJ NY RI VT'.split()


def state_carbon(year):
    v = {}
    for z in ZS:
        s = ST[z]
        if s in RGGI or (s == 'VA' and year >= 2026.5): v[z] = A['rggi_2025'] if year < 2026 else A['rggi_2026']
        elif s == 'CA': v[z] = A['ca_carbon_2025'] if year < 2026 else A['ca_carbon_2026']
        elif s == 'WA': v[z] = A['wa_carbon_2025'] if year < 2026 else A['wa_carbon_2026']
    return np.array([v.get(z, 0.) for z in ZS])


def outage_curves():
    f = pd.read_csv(REEDS+'/plant_characteristics/outage_forced_temperature_murphy2019.csv', comment='#', encoding='utf-8-sig'); f = f[f.columns[:3]]; f.columns = ['pm', 't', 'o']; f = f[f.pm != 'prime_mover']; f = f.astype({'t': float, 'o': float})
    s = pd.read_csv(REEDS+'/plant_characteristics/outage_scheduled_monthly.csv')
    return {k: (g.t.values, g.o.values) for k, g in f.sort_values('t').groupby('pm')}, {k: g.sort_values('month').outage_frac.values for k, g in s.groupby('prime_mover')}


FO, SO = outage_curves()
PM = dict(coal='steam', gasst='steam', bio='steam', gascc='combined_cycle', gasct='combustion_turbine', oil='diesel', nuclear='nuclear', hydro='hydro_and_psh', psh='hydro_and_psh', other='steam', geo='steam')


def avail(tech, temp, month):
    """Share of capacity available, given temperature (C, zone x hour) and month index: correlated weather outages plus planned maintenance."""
    t, o = FO[PM[tech]]; sch = SO.get(PM[tech], SO['combustion_turbine'])
    return np.clip(1-np.interp(temp, t, o)-sch[month], 0, 1)


def temps(year):
    import h5py
    h = h5py.File(RAW+'/zen/temperature_state.h5'); c = [x.decode() for x in h['columns'][:]]; d = h[str(year)][:]; t0 = str(h[f'index_{year}'][0])
    if d.shape[0] == 8784: d = np.delete(d, slice(59*24, 60*24), 0)
    d = np.roll(d, -6, axis=0) if '00:00:00.0' in t0 and '-06' not in t0 else d       # file is in UTC; the model runs on Central Standard Time
    return np.stack([d[:, c.index(ST[z])] for z in ZS]).astype('f4')


def gas_price_2025():
    g = pd.read_pickle(RAW+'/eia/ngp.pkl').loc['2025']; g.index = range(1, 13); g = g/1.037; u = g['US']; f = pd.read_csv(DATA+'/fuel2025_gas_state_month.csv', index_col=0); f.columns = [int(float(c)) for c in f.columns]
    nb = dict(AR='LA', DE='PA', KY='TN', ME='MA', MN='IA', MO='KS', MS='AL', MT='ND', NH='MA', OK='KS', OR='ID', VT='MA', WA='ID', CO='WY', FL='GA', LA='TX', SC='NC', WV='PA')
    out = np.zeros((NZ, 12))
    for i, z in enumerate(ZS):
        s = ST[z]; a = g[s] if s in g else pd.Series(np.nan, index=range(1, 13)); b = f.loc[s].reindex(range(1, 13)) if s in f.index else a*np.nan; n = nb.get(s); d = g[n] if n in g else a*np.nan
        if n and n in f.index: d = d.fillna(f.loc[n].reindex(range(1, 13)))
        q = a.where(a > .5).fillna(b.where(b > .5)).fillna(d.where(d > .5)).fillna(u); out[i] = q.values
    return out


def quant_groups(d, col, k, w='mw'):
    """Split a zone's units into at most k groups of similar cost."""
    d = d.sort_values(col); c = d[w].cumsum()/d[w].sum(); return np.minimum((c.values-1e-9)*k, k-1).astype(int)


def groups_2025(fl, year=2025, kc=3, kg=3):
    """Dispatchable thermal groups by zone from the unit table, with each unit's months in service during the year."""
    G = []
    on = lambda d: np.clip(((np.minimum(d.yrr.fillna(2100)+(d.mrr.fillna(12))/12, year+1)-np.maximum(d.y0+(d.m0.fillna(6)-1)/12, year))), 0, 1)
    fl = fl.copy(); fl['share'] = on(fl); fl = fl[(fl.share > 0) & ~fl.Status.astype(str).str.startswith('(OS)')]
    return fl
