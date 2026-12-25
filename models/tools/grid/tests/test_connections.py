"""Does the model's connection rule fit what opened? Capacity opened in a year is the average of the agreements signed two to five years before, times the share that get built (gridsim/sim.py, limits). Checked on 2023-2025,
from agreements signed in 2018-2023 (LBNL Queued Up 2026), in the five regions where LBNL reports signings by year. The share built, 65%, comes from what happened to agreements signed in 2015-2019, not from this test.
Also shows the rule used until version 0.5: each region's best two recent years, grown at the long trend.   python3 tests/test_connections.py   writes data/results/connections.json"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import *
f = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = f[f.sheet.isin(['Operating', 'Retired']) & f.tech.isin(['wind', 'solar', 'offwind', 'gascc', 'gasct', 'gasst', 'battery', 'nuclear'])].copy(); f['r'] = f.zone.map(dict(zip(Z.r, Z.transreg))); t = f.assign(w=f.mw/1e3).pivot_table(index='y0', columns='r', values='w', aggfunc='sum').fillna(0)
d = pd.read_csv(DATA+'/research/connection_agreements.csv'); d = d[d.a2025.notna()]; share = float(pd.read_csv(DATA+'/assumptions.csv').set_index('key').value['conn_built']); R = {}
al = f.assign(w=f.mw*np.where(f.tech.eq('battery'), .5, 1)/1e3).pivot_table(index='y0', columns='r', values='w', aggfunc='sum').fillna(0); g = float(np.exp(np.polyfit(np.arange(2005, 2026), np.log(al.loc[2005:2025].sum(axis=1).values), 1)[0])-1)
for r in d.itertuples():
    k = r.model_regions; R[k] = dict(limit=round(share*float(np.mean([np.mean([getattr(r, f'a{q}') for q in range(y-5, y-1)]) for y in (2023, 2024, 2025)])), 1), actual=round(float(t.loc[2023:2025, k].mean()), 1), old=round(float(al.loc[2010:2015, k].nlargest(2).mean()*(1+g)**9), 1), old_actual=round(float(al.loc[2023:2025, k].mean()), 1))
o = dict(regions=R, total=dict(limit=round(sum(v['limit'] for v in R.values()), 1), actual=round(sum(v['actual'] for v in R.values()), 1)), miss=round(sum(abs(v['limit']-v['actual']) for v in R.values())/sum(v['actual'] for v in R.values()), 3), old_miss=round(sum(abs(v['old']-v['old_actual']) for v in R.values())/sum(v['old_actual'] for v in R.values()), 3))
json.dump(o, open(DATA+'/results/connections.json', 'w'), indent=1); print(json.dumps(o, indent=1))
