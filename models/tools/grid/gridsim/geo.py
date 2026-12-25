"""Zone lookup by coordinates."""
import json, sys, os
from .base import *
sys.path.insert(0, HERE+'/etl')
_c = None


def zone_at(lat, lon):
    global _c
    if lat != lat or lon != lon: return None
    from shapely.geometry import Point; from shapely import STRtree
    if _c is None:
        from s2_fleet import topo; import csv as _csv
        C = [c for c in topo(RAW+'/counties.json', 'counties') if c[0][:2] not in ('02', '15', '72', '60', '66', '69', '78')]; one = {s: r for s, r in zip(Z.st, Z.r) if (Z.st == s).sum() == 1}
        cz = {r['FIPS']: r['r'] for r in _csv.DictReader(open(DATA+'/county_zone.csv'))}; cs = pd.read_csv(REEDS+'/zones/county_state.csv', dtype=str); fc = [c for c in cs.columns if cs[c].str.fullmatch(r'\d{5}').all()][0]; sc = [c for c in cs.columns if cs[c].str.fullmatch(r'[A-Z]{2}').all()][0]
        _c = (C, STRtree([c[2] for c in C]), one, cz, {a[:2]: b for a, b in zip(cs[fc], cs[sc])})
    C, T, one, cz, f2s = _c; P = Point(lon, lat); i = T.query(P, predicate='within'); f = C[int(i[0]) if len(i) else int(T.nearest(P))][0]; s = f2s[f[:2]]
    z = one.get(s) or cz.get(f) or ('MD' if s == 'DC' else None); return ZI[z] if z else None
