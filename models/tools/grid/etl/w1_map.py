"""Map geometry for the page: everything projected once (Albers equal area, EPSG 5070) onto a 1000 x 620 sheet, in tenths of a unit."""
import json, numpy as np, pandas as pd, geopandas as gpd, warnings; warnings.filterwarnings('ignore')
from shapely.geometry import MultiPolygon, LineString, shape, Point
from shapely.ops import unary_union, transform
from pyproj import Transformer
from common import *
from s2_fleet import topo
TR = Transformer.from_crs(4326, 5070, always_xy=True); X0, Y0, K = -2362000, 3177000, 1000/4640000
P = lambda x, y: (lambda q: ((q[0]-X0)*K, (Y0-q[1])*K))(TR.transform(np.asarray(x, float), np.asarray(y, float)))
proj = lambda g: transform(lambda x, y, z=None: P(x, y), g)
I = lambda v: int(round(v*10))
def rings(g, tol, amin=.6):
    g = g.simplify(tol).buffer(0); ps = [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area > amin] or [max(getattr(g, 'geoms', [g]), key=lambda q: q.area)]; out = []
    for p in ps:
        for r in [p.exterior]+[h for h in p.interiors if h.length > 6]:
            c = [(I(a), I(b)) for a, b in r.coords]; d = [c[0][0], c[0][1]]
            for a, b in zip(c[:-1], c[1:]): d += [b[0]-a[0], b[1]-a[1]]
            out.append(d)
    return out
if __name__ == '__main__':
    Z = pd.read_csv(DATA+'/zones.csv'); cz = pd.read_csv(DATA+'/county_zone.csv', dtype=str).set_index('FIPS').r; cs = pd.read_csv(REEDS+'/zones/county_state.csv', dtype=str)
    fc = [c for c in cs.columns if cs[c].str.fullmatch(r'\d{5}').all()][0]; sc = [c for c in cs.columns if cs[c].str.fullmatch(r'[A-Z]{2}').all()][0]; f2s = {a[:2]: b for a, b in zip(cs[fc], cs[sc])}; one = {s: r for s, r in zip(Z.st, Z.r) if (Z.st == s).sum() == 1}; one['DC'] = 'MD'; by = {}
    for f, n, g in topo(RAW+'/counties.json', 'counties'):
        s = f2s.get(f[:2]) or ('DC' if f[:2] == '11' else None)
        if f[:2] in ('02', '15') or int(f[:2]) > 56 or s is None: continue
        z = one.get(s) or cz.get(f); by.setdefault(z, []).append(proj(g).buffer(.03))
    M = {}; lab = {}
    for z in Z.r: u = unary_union(by[z]); M[z] = rings(u, .45); big = max(getattr(u, 'geoms', [u]), key=lambda q: q.area); q = big.representative_point() if not big.contains(big.centroid) else big.centroid; lab[z] = [I(q.x), I(q.y)]
    st = [rings(proj(g), .5) for f, n, g in topo(RAW+'/states.json', 'states') if f not in ('02', '15') and int(f) <= 56]
    L = {}; nl = 0
    for kv, ps in json.load(open(RAW+'/lines.json')):
        c = '765' if kv >= 700 else '500' if kv >= 450 else '345' if kv >= 300 else '230'
        for p in ps:
            x, y = P([a for a, b in p], [b for a, b in p])
            if len(x) < 2 or x.min() < -5 or x.max() > 1005: continue
            ln = LineString(zip(x, y)).simplify(.35); k = [(I(a), I(b)) for a, b in ln.coords]; d = [*k[0]]
            for a, b in zip(k[:-1], k[1:]): d += [b[0]-a[0], b[1]-a[1]]
            if ln.length > .8: L.setdefault(c, []).append(d); nl += 1
    geo = [rings(proj(gpd.GeoSeries.from_wkt([str(shape(dict(type='Polygon', coordinates=[p])))])[0].buffer(0)), 1.2, 3) for p in json.load(open(DATA+'/storage_geology.json')) if len(p) > 3]; zp = {}
    json.dump(dict(w=1000, h=620, zones=M, label=lab, states=st, lines=L, geology=[r for g in geo for r in g]), open('../web/data/map.json', 'w'), separators=(',', ':'))
    # plants of 20 MW and up, grouped by site and type
    m = pd.read_csv(DATA+'/plants_map.csv'); m = m[m.zone.notna() & (m.mw >= 20) & m.lat.notna()]; x, y = P(m.lon, m.lat); T = ['coal', 'gascc', 'gasct', 'gasst', 'oil', 'nuclear', 'hydro', 'psh', 'wind', 'offwind', 'solar', 'csp', 'battery', 'geo', 'bio', 'other']; zi = {z: i for i, z in enumerate(Z.r)}
    json.dump(dict(types=T, p=[[a, T.index(t), round(w), I(u), I(v), zi[z], int(b), o] for a, t, w, u, v, z, b, o in zip(m.plant, m.tech, m.mw, x, y, m.zone, m.y0.fillna(0), m.owner)]), open('../web/data/plants.json', 'w'), separators=(',', ':'))
    import os; print({f: os.path.getsize('../web/data/'+f)//1000 for f in os.listdir('../web/data')}, 'kB; lines', nl, 'plants', len(m), 'geology', len(geo))
