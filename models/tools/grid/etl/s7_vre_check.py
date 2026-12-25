"""How much existing wind and solar plants really produced in 2024 against the ReEDS site profiles (2035-design equipment), by zone.
The ratio corrects existing plants in every later year; 2025 stays out of it, so the backtest is a real test. It also carries what small plants outside the list produce. Writes data/vre_ratio.csv."""
import glob, json, sys, numpy as np, pandas as pd
sys.path.insert(0, '..'); from gridsim.base import *; from common import EIA
g = pd.read_excel(glob.glob(EIA+'/923_24/*2_3_4_5*')[0], sheet_name='Page 1 Generation and Fuel Data', header=5, engine='calamine'); g.columns = [str(c).replace('\n', ' ').strip() for c in g.columns]
nm = [c for c in g.columns if c.lower().startswith('netgen')]; g['net'] = g[nm].apply(pd.to_numeric, errors='coerce').sum(axis=1); F = pd.read_pickle(RAW+'/fleet_zone.pkl'); F['z'] = F.zone; pz = F.drop_duplicates('pid').set_index('pid').zone; g['z'] = g['Plant Id'].map(pz); fu = g['Reported Fuel Type Code'].astype(str); out = []
for t, f in (('wind', 'WND'), ('solar', 'SUN')):
    c = json.load(open(RAW+f'/cf_{t}_cols.json')); m = np.load(RAW+f'/cf_{t}.npy', mmap_mode='r').mean((0, 2)); q = groups_2025(F[F.tech == t], 2024); q = q[~q.pid.isna()]; have = set(g[fu.eq(f)]['Plant Id']); 
    one = Z.groupby('st').r.agg(lambda v: v.iloc[0] if len(v) == 1 else None).to_dict(); one['DC'] = 'MD'; r_ = g[fu.eq(f)].copy(); r_['z'] = r_.z.fillna(r_['Plant State'].map(one)); a = r_.groupby('z').net.sum()/1e6; un = r_[r_.z.isna()].groupby('Plant State').net.sum()/1e6   # all recorded output, small plants outside the generator list included
    for st_, v in un.items():
        zz = [z for z in Z[Z.st == st_].r if z in a.index]; tot_ = sum(a[z] for z in zz)
        for z in zz: a[z] += v*a[z]/tot_ 
    for z, u in q.groupby('z'):
        mw = (u.mw*u.share).sum(); k = f'{z}|0'
        if k in c and mw > 50: e = mw*m[c.index(k)]*8760/1e6; out.append(dict(tech=t, zone=z, mw_2024=mw, model_twh=e, actual_twh=a.get(z, np.nan)))
o = pd.DataFrame(out); nat = o.groupby('tech')[['model_twh', 'actual_twh']].sum(); nat['ratio'] = nat.actual_twh/nat.model_twh; print(nat.round(3)); o['ratio'] = o.actual_twh/o.model_twh; o['w'] = o.mw_2024/(o.mw_2024+500); o['ratio_used'] = np.clip(o.w*o.ratio.fillna(1)+(1-o.w)*o.tech.map(nat.ratio), .5, 1.15)
o.drop(columns='w').to_csv(DATA+'/vre_ratio.csv', index=False, float_format='%.4g'); nat.to_csv(DATA+'/vre_ratio_us.csv', float_format='%.4g'); pass
