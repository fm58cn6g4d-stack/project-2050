"""Hourly wind and solar by zone for weather years 2016-2023, from the ReEDS site profiles (Zenodo 18827074, 18826700, 22771083).
Existing plants take the profile of their nearest modeled site. New sites are ranked by delivered cost (site adder + distance to the
nearest mapped 230 kV+ line) and put in three cost steps per zone. Writes cf_<tech>.npy (raw: year x column x hour) and data/vre_bins.csv."""
import sys, json, h5py, numpy as np, pandas as pd
from scipy.spatial import cKDTree
from shapely.geometry import Point
from shapely import STRtree
from common import *
from s2_fleet import topo
tech = sys.argv[1]
SRC = dict(wind=('cf_wind-ons_reference.h5','supplycurve_wind-ons-reference.csv'), solar=('cf_upv_reference.h5','supplycurve_upv-reference.csv'), offwind=('cf_wind-ofs_limited.h5', None))[tech]
SPUR, POI = 4000., 100000.   # $/MW-mile and $/MW: labeled assumptions, see assumptions.csv (spur_usd_mw_mile, poi_usd_mw)
CUT = dict(wind=[5e3, 20e3, 60e3], solar=[20e3, 80e3, 250e3], offwind=[4e3, 15e3])[tech]
CAPEX = dict(wind=1.45e6, solar=1.25e6, offwind=5.0e6)[tech]
Z = pd.read_csv(DATA+'/zones.csv'); zs = Z.r.tolist(); cz = pd.read_csv(DATA+'/county_zone.csv', dtype={'FIPS': str}).set_index('FIPS').r
h = h5py.File(RAW+'/zen/'+SRC[0]); col = h['columns'][:]; pos = {int(g): i for i, g in enumerate(col)}
sm = pd.read_csv(RAW+'/zen/'+('sitemap_offshore.csv' if tech == 'offwind' else 'sitemap.csv')).set_index('sc_point_gid')
sc = pd.read_csv(RAW+('/zen/sc_wind-ofs_limited.csv' if tech == 'offwind' else '/r2/'+SRC[1])).set_index('sc_point_gid'); sc = sc[sc.index.isin(pos)].join(sm)
if 'capital_adder_per_mw' not in sc: sc['capital_adder_per_mw'] = 0.
rad = lambda a, b: np.c_[np.cos(np.radians(a))*np.cos(np.radians(b)), np.cos(np.radians(a))*np.sin(np.radians(b)), np.sin(np.radians(a))]
# zone of each site
C = topo(RAW+'/counties.json', 'counties'); C = [c for c in C if c[0][:2] not in ('02','15','72','60','66','69','78')]; tr = STRtree([c[2] for c in C]); byst = {s: r for s, r in zip(Z.st, Z.r) if (Z.st == s).sum() == 1}
stf = {k[:2]: v for k, v in pd.read_csv(REEDS+'/zones/county_state.csv', dtype=str).iloc[:, [0, 2]].values} if False else None
cs = pd.read_csv(REEDS+'/zones/county_state.csv', dtype=str); fc = [c for c in cs.columns if cs[c].str.fullmatch(r'\d{5}').all()][0]; sc_ = [c for c in cs.columns if cs[c].str.fullmatch(r'[A-Z]{2}').all()][0]; f2s = {a[:2]: b for a, b in zip(cs[fc], cs[sc_])}
def zone(lat, lon):
    P = Point(lon, lat); i = tr.query(P, predicate='within'); i = int(i[0]) if len(i) else int(tr.nearest(P)); f = C[i][0]; s = f2s.get(f[:2])
    return byst.get(s) or cz.get(f) or ('MD' if s == 'DC' else None)
sc['zone'] = [zone(a, b) for a, b in zip(sc.latitude, sc.longitude)]; sc = sc[sc.zone.notna()]
L = np.array([p for v, ps in json.load(open(RAW+'/lines.json')) for q in ps for a, b in zip(q[:-1], q[1:]) for p in np.linspace(a, b, max(2, int(np.hypot(b[0]-a[0], b[1]-a[1])/.05)))])
sc['miles'] = cKDTree(rad(L[:, 1], L[:, 0])).query(rad(sc.latitude, sc.longitude))[0]*3959
sc['adder'] = sc.capital_adder_per_mw + SPUR*sc.miles.clip(upper=60) + POI; sc['score'] = (CAPEX + sc.adder)/sc.cf
cols = []; W = []   # columns: name -> weights over sites
def addcol(name, sites, w): cols.append(name); W.append((np.array([pos[int(s)] for s in sites]), np.array(w, float)/np.sum(w)))
bins = []
for z in zs:
    q = sc[sc.zone == z].sort_values('score'); 
    if not len(q): continue
    cum = q.capacity.cumsum().values; lo = 0
    for b, c in enumerate(CUT):
        k = q[(cum > lo) & (cum <= c)] if (cum > lo).any() else q[:0]
        if not len(k) and (cum > lo).any(): k = q[(cum > lo)][:1]
        lo = max(c, cum[len(q[cum <= c])-1] if (cum <= c).any() else c)
        if not len(k): continue
        cap = k.capacity.sum(); n = f'{z}|{b+1}'; addcol(n, k.index, k.capacity)
        bins.append(dict(tech=tech, zone=z, bin=b+1, gw_potential=min(cap, c)/1e3, cf_site=np.average(k.cf, weights=k.capacity), adder_usd_kw=np.average(k.adder, weights=k.capacity)/1e3, miles_to_line=np.average(k.miles, weights=k.capacity)))
# existing and planned plants: nearest site
P = pd.read_pickle(RAW+'/fleet.pkl'); P = P[P.sheet.isin(['Operating','Planned']) & P.tech.eq(tech) & P.zone.notna() & P.lat.notna()]
al = sm[sm.index.isin(pos)]; T = cKDTree(rad(al.latitude, al.longitude)); near = al.index.values[T.query(rad(P.lat, P.lon))[1]]
for z, q in P.assign(g=near).groupby('zone'): w = q[q.sheet == 'Operating'] if (q.sheet == 'Operating').any() else q; addcol(f'{z}|0', w.g, w.mw)
yrs = range(2016, 2024); O = np.zeros((8, len(cols), 8760), 'f4'); ds = [k for k in h if k.startswith('cf_profile')]; at = dict(h[ds[0]].attrs); print(at, str(h['time_index_2016'][0]))
used = np.unique(np.concatenate([w[0] for w in W])); re = {u: i for i, u in enumerate(used)}; M = np.zeros((len(used), len(cols)), 'f4')
for j, (i, w) in enumerate(W): np.add.at(M[:, j], [re[u] for u in i], w)
for y in yrs:
    d = h[f'cf_profile_{y}'][:]; O[y-2016] = (d[:, used].astype('f4')@M).T; print(y, O[y-2016].mean(), flush=True)
s = float(at.get('scale_factor', 0)) or (1/ (np.round(O.max()/1.0) if O.max() <= 1.5 else 10**np.ceil(np.log10(O.max()/1.2)))); O = O*s if O.max() > 1.5 else O; print('scale', s, 'max', O.max(), 'mean', O.mean())
# the files are in UTC (solar noon falls at hour 18): shift to Central Standard Time. Solar is quoted per DC megawatt: convert to per AC megawatt
ILR = 1.34 if tech == 'solar' else 1.
O = np.roll(O.reshape(8, len(cols), -1), -6, axis=2)*ILR
for r in bins: r['gw_potential'] /= ILR
np.save(RAW+f'/cf_{tech}.npy', O); json.dump(cols, open(RAW+f'/cf_{tech}_cols.json', 'w'))
b = pd.DataFrame(bins); b['cf_profile'] = [O[:, cols.index(f'{z}|{k}')].mean() for z, k in zip(b.zone, b.bin)]; b.to_csv(DATA+f'/vre_bins_{tech}.csv', index=False, float_format='%.4g')
print(b.describe().round(3).to_string()); n = [c for c in cols if c.endswith('|0')]; print({c: round(float(O[:, cols.index(c)].mean()), 3) for c in n})
print('hour of day mean', O[:, :, :].reshape(8, len(cols), 365, 24).mean((0, 1, 2)).round(3))
