"""CO2 storage geology: the Energy Department's NATCARB saline formations (public domain; copy served on ArcGIS). Simplified for the map and used to
test whether a plant has suitable rock within reach. Writes data/storage_geology.json and data/coal_storage_miles.csv."""
import json, subprocess, urllib.parse, sys, pandas as pd, geopandas as gpd, warnings; warnings.filterwarnings('ignore')
from shapely.geometry import Point
from common import *
U = 'https://services1.arcgis.com/ZIL9uO234SBBPGL7/arcgis/rest/services/natcarb_saline_poly_shapefile/FeatureServer'
q = lambda u, **k: json.loads(subprocess.run(['curl', '-s', '--max-time', '50', '--retry', '3', u+'?'+urllib.parse.urlencode({**k})], capture_output=True, text=True).stdout)
m = q(U, f='json'); L = m['layers'][0]['id']; n = q(f'{U}/{L}/query', where='1=1', returnCountOnly='true', f='json')['count']; print(m['layers'], n); F = []
for o in range(0, n, 200): F += q(f'{U}/{L}/query', where='1=1', outFields='*', outSR=4326, returnGeometry='true', maxAllowableOffset=.05, geometryPrecision=3, f='geojson', resultOffset=o, resultRecordCount=200).get('features', [])
g = gpd.GeoDataFrame.from_features(F, crs=4326); print(len(g), list(g.columns)[:30]); g = g[g.geometry.notna()].to_crs(5070); g['geometry'] = g.buffer(0); u = g.union_all().simplify(6000); parts = [p for p in getattr(u, 'geoms', [u]) if p.area > 4e8]
c = pd.read_csv(DATA+'/coal_units.csv'); cp = gpd.GeoSeries([Point(b, a) for a, b in zip(c.lat, c.lon)], crs=4326).to_crs(5070); c['storage_miles'] = cp.distance(u).values/1609.34; c[['pid', 'gid', 'storage_miles']].to_csv(DATA+'/coal_storage_miles.csv', index=False, float_format='%.1f')
Z = pd.read_csv(DATA+'/zones.csv'); zp = gpd.GeoSeries([Point(b, a) for a, b in zip(Z.node_lat, Z.node_lon)], crs=4326).to_crs(5070); Z['ok'] = zp.distance(u).values < 160e3; json.dump(dict(zones=Z.r[Z.ok].tolist(), source=U), open(DATA+'/storage_zones.json', 'w')); print('zones with storage', Z.ok.sum(), 'coal units within 100 miles', (c.storage_miles < 100).mean())
w = gpd.GeoSeries(parts, crs=5070).to_crs(4326); json.dump([[[round(x, 2), round(y, 2)] for x, y in p.exterior.coords] for p in w if p.geom_type == 'Polygon'], open(DATA+'/storage_geology.json', 'w'), separators=(',', ':'))
