"""Would the model's connection rule have predicted 2023-25 from what was known in 2015? Same rule as the model: each region's best two recent years, grown
at the long trend known then. Writes data/results/connections.json.   python3 tests/test_connections.py"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import *
f = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = f[f.sheet.isin(['Operating', 'Retired']) & f.tech.isin(['wind', 'solar', 'offwind', 'gascc', 'gasct', 'gasst', 'battery', 'nuclear'])].copy()
f['w'] = f.mw*np.where(f.tech.eq('battery'), .5, 1)/1e3; f['r'] = f.zone.map(dict(zip(Z.r, Z.transreg))); t = f.pivot_table(index='y0', columns='r', values='w', aggfunc='sum').fillna(0); al = t.sum(axis=1)
tr = lambda a, b: float(np.exp(np.polyfit(np.arange(a, b+1), np.log(al.loc[a:b].values), 1)[0])-1)
base = pd.Series({r: t.loc[2010:2015, r].nlargest(2).mean() for r in t}); act = t.loc[2023:2025].mean(); now = tr(2005, 2025); o = {}
for n, g in (('today', now), ('old', .05)): o[n] = dict(growth=round(g, 4), predicted=round(float(base.sum()*(1+g)**9), 1))
o.update(actual=round(float(act.sum()), 1), trend_2005_2015=round(tr(2005, 2015), 4), regions={r: dict(limit=round(float(base[r]*(1+now)**9), 1), actual=round(float(act[r]), 1)) for r in t})
json.dump(o, open(DATA+'/results/connections.json', 'w'), indent=1); print(json.dumps(o, indent=1))
