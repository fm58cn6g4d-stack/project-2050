"""Power for the project's high-speed rail lines, and a second supply for each. Not part of any main run: about a terawatt-hour a year is too little to move them. Books nothing.
What it answers, for the ten lines opening by 2053 (data/rail_lines.csv, the rail session's plan, version 3 draft):
  1. how much electricity each line takes, by year, and which zone of this model it falls in;
  2. where each supply point could get a second feed that doesn't share the first one's line or substations, how long it would be, how much of the path is high fire hazard, and a rough cost;
  3. where the nearest line is far enough away that even the first feed is a real project.
Supply points. Las Vegas: the three sites agreed with Southern California Edison (Hesperia, Barstow, Ivanpah), placed at the towns. Dallas-Houston: 13, the federal review's count, evenly spaced. Elsewhere one about every 30 miles, California's own standard.
A second feed: the nearest line of 100-345 kV that names no substation the first one names and never comes within a quarter mile of it (they'd likely meet at a substation the map doesn't name), tapped at least APART miles from any part of the first line. Straight distance times 1.3 (MISO's allowance for routing).
What this can't see: whether a line has room, whether two lines meet at a substation further back, or land, permits and local opposition. Utilities' own studies decide those.
  python3 -m gridsim.rail      # needs etl/r1_rail_lines.py first; writes data/results/rail.json"""
import json, sys, urllib.parse, urllib.request, numpy as np, pandas as pd, pyproj
from shapely.geometry import shape, Point, LineString
from shapely import transform as _tf
from shapely.ops import unary_union, nearest_points, linemerge
from .base import *
MI = 1609.344; APART = 5.; TOUCH = .25; REACH = 15.; RISKY = .1; ROUTE = 1.3; NEAR = 40.; R = RAW+'/rail'
# kWh a train-mile, everything the line buys. Low: Siemens' simulation for Las Vegas, trains only, 21.5 (its energy report to California's Air Resources Board, 2023), plus 5% losses. Middle: the federal review of Dallas-Houston, trains 35.4 (248,200 MWh over 80 trains a day and 240 miles),
# plus California's 12.7% for stations and yards and 4% losses. High: that review's whole system, 467,143 MWh
KWH = dict(low=21.5*1.05, middle=248200e3/(80*365*240)*1.1267*1.04, high=467143e3/(80*365*240)); BUSY = 2.3      # busiest hour over the average: 44.2 MW in the federal review of Las Vegas (2023) against this file's middle average for it
# $ million, 2025, raised 4% to 2026 (MISO's rate). Overhead mile: Southern California Edison 115 kV rural; San Diego Gas & Electric low and high complexity. Buried mile, 115 kV: Edison, flat; its 1.5 and 2.0 factors for hills and mountains. Connection station: Edison 115 kV, PG&E 230 kV, Edison 230 kV
COST = dict(low=(2.19, 7.13, 8.85), middle=(4.32, 7.13*1.5, 19.), high=(8.64, 7.13*2, 32.)); UP = 1.04
ZONE = dict(blw={'CA_S': 1.}, chsr1={'CA_N': 1.}, gil={'CA_N': 1.}, palm={'CA_S': 1.}, hdc={'CA_S': 1.}, dfwhou={'TX_ERCOT_E': 1.}, cltatl={'NC': .15, 'SC': .45, 'GA': .40}, seapdx={'WA': .97, 'OR': .03}, la={'CA_S': 1.}, nhp={'CT': .8, 'RI': .2})      # by who supplies it: Edison for all of Las Vegas; elsewhere by rough miles in each state
SECTIONS = dict(chsr1=['M2M', 'CP1', 'CP2-3', 'CP4', 'LGA'], gil=['J-Y'], palm=['B-P'], la=['P-B', 'B-LA']); SITES = dict(blw=[('Hesperia', 34.43, -117.37), ('Barstow', 34.88, -117.03), ('Ivanpah', 35.55, -115.45)]); COUNT = dict(dfwhou=13)
FWD = pyproj.Transformer.from_crs(4326, 5070, always_xy=True).transform; BACK = pyproj.Transformer.from_crs(5070, 4326, always_xy=True).transform
transform = lambda f, g: _tf(g, f, interleaved=False)
WHP = 'https://imagery.geoplatform.gov/iipp/rest/services/Fire_Aviation/USFS_EDW_RMRS_WildfireHazardPotentialClassified/ImageServer/getSamples'      # Forest Service, 2023: 1 very low to 5 very high, 6 can't burn, 7 water


def route(k, st):
    if k == 'blw': return transform(FWD, unary_union([shape(f['geometry']) for f in json.load(open(R+'/i15.json'))['features']]))
    if k in SECTIONS: q = {f['properties']['Section']: shape(f['geometry']) for f in json.load(open(R+'/ca.json'))['features']}; return transform(FWD, unary_union([q[s] for s in SECTIONS[k]]))
    return transform(FWD, LineString([(r.lon, r.lat) for r in st.itertuples()]))


def points(k, g, miles):
    if k in SITES: return [(n, nearest_points(g, Point(*FWD(lo, la)))[0]) for n, la, lo in SITES[k]]
    g = linemerge(g) if g.geom_type != 'LineString' else g; parts = list(getattr(g, 'geoms', [g])); P = [p.interpolate(d) for p in parts for d in np.arange(0, p.length, 400.)]; n = COUNT.get(k) or max(2, round(miles/30)); a, b = np.array([(p.x, p.y) for p in P]), None
    ends = np.array([a[0], a[-1]]); axis = ends[1]-ends[0] if len(parts) == 1 else a.max(0)-a.min(0)
    if len(parts) > 1: u = np.linalg.svd(a-a.mean(0), full_matrices=False)[2][0]; P = [P[i] for i in np.argsort(a@u)]      # pieces in order along the route
    return [(f'{k} {i+1}', P[int((i+.5)/n*len(P))]) for i in range(n)]


def hazard(segs):
    """Share of each path that is high or very high wildfire hazard, sampled every quarter mile."""
    out = []; pts = []; ix = []
    for i, s in enumerate(segs):
        for q in getattr(s, 'geoms', [s]):
          for d in np.arange(0, max(q.length, 1.), 400.):
            p = q.interpolate(d); pts.append(transform(BACK, p)); ix.append(i)
    val = np.zeros(len(pts))
    for a in range(0, len(pts), 400):
        q = dict(geometry=json.dumps(dict(points=[[p.x, p.y] for p in pts[a:a+400]], spatialReference=dict(wkid=4326))), geometryType='esriGeometryMultipoint', returnFirstValueOnly='true', f='json'); d = json.load(urllib.request.urlopen(urllib.request.Request(WHP, urllib.parse.urlencode(q).encode()), timeout=90))
        assert 'samples' in d, str(d)[:300]
        for s in d['samples']: val[a+s['locationId']] = float(s['value']) if s['value'] not in ('NoData', '') else 6
    ix = np.array(ix); return [float(np.isin(val[ix == i], (4, 5)).mean()) for i in range(len(segs))]


def kv(p):
    """Kilovolts, or the low end of the class where only a class is given (100, 220); None outside 100 to 345."""
    v = p['VOLTAGE'] or 0; v = v if v > 0 else {'100-161': 100, '220-287': 220, '345': 345}.get(p['VOLT_CLASS'], 0); return v if 100 <= v <= 345 else None


def feeds(k, g, miles):
    L = json.load(open(f'{R}/hv_{k}.json'))['features']; L = [(f['properties'], transform(FWD, shape(f['geometry']))) for f in L if f['geometry'] and kv(f['properties']) and f['properties']['STATUS'] in (None, 'IN SERVICE', 'NOT AVAILABLE')]; out, G, near1 = [], [], []; name = lambda p: {s for s in (p['SUB_1'], p['SUB_2']) if s and s != 'NOT AVAILABLE'}
    for n, p in points(k, g, miles):
        near = sorted(((x[1].distance(p)/MI, i) for i, x in enumerate(L)), key=lambda t: t[0]); d1, i1 = near[0]; q1, g1 = L[i1]; two = None
        for d, i in near:
            if d > NEAR: break
            q, h = L[i]
            if name(q) & name(q1) or h.distance(g1) < TOUCH*MI: continue
            away = h.difference(g1.buffer(APART*MI))
            if away.is_empty: continue
            t = nearest_points(away, p)[0]; e = t.distance(p)/MI
            if two is None or e < two[0]: two = (e, i, t)
        ll = transform(BACK, p); o = dict(site=n, lat=round(ll.y, 3), lon=round(ll.x, 3), first=dict(miles=round(d1, 1), kv=kv(q1), owner=q1['OWNER'], ends=sorted(name(q1))))
        if two: q = L[two[1]][0]; tl = transform(BACK, two[2]); o['second'] = dict(miles=round(two[0]*ROUTE, 1), kv=kv(q), owner=q['OWNER'], ends=sorted(name(q)), lat=round(tl.y, 3), lon=round(tl.x, 3)); o['_seg'] = LineString([(p.x, p.y), (two[2].x, two[2].y)])
        out.append(o); G.append((name(q1), g1)); near1.append(g1.intersection(p.buffer(REACH*MI)))
    for i, o in enumerate(out):      # does a neighboring supply point already stand on another line, with no substation in common? Then the railway can be built to ride through the loss of this one
        o['backed'] = any(not G[i][0] & G[j][0] and G[i][1].distance(G[j][1]) > TOUCH*MI for j in (i-1, i+1) if 0 <= j < len(out))
    for o, h in zip(out, hazard(near1)): o['first']['high_hazard'] = round(h, 2)      # share of the first line within 15 miles that crosses high fire hazard
    ok = [o for o in out if '_seg' in o]
    for o, h in zip(ok, hazard([o.pop('_seg') for o in ok])):
        s = o['second']; s['bury_miles'] = round(s['miles']*h, 1); s['cost_musd'] = {c: round(UP*((s['miles']-s['bury_miles'])*a+s['bury_miles']*b+t), 1) for c, (a, b, t) in COST.items()}
    return out


def trips(r, y):
    if y < r.opens: return 0.
    if y >= r.later_year: return float(max(r.trips_later, r.trips_after_2046 if pd.notna(r.raised_by) and y >= r.raised_by else 0))
    return r.trips_opening+(r.trips_later-r.trips_opening)*(y-r.opens)/max(r.later_year-r.opens, 1)      # grows evenly to its later number


def main():
    T, ST = pd.read_csv(DATA+'/rail_lines.csv'), pd.read_csv(DATA+'/rail_stations.csv'); YR = list(range(2032, 2056)); out = dict(kwh_train_mile={k: round(v, 1) for k, v in KWH.items()}, busiest_hour=BUSY, years=YR, lines=[])
    for r in T.itertuples():
        g = route(r.line, ST[ST.line == r.line]); gwh = {c: [round(trips(r, y)*2*r.miles*365*k/1e6, 1) for y in YR] for c, k in KWH.items()}; f = feeds(r.line, g, r.miles); two = [o['second'] for o in f if 'second' in o]
        o = dict(line=r.line, name=r.name, opens=r.opens, miles=r.miles, map_miles=round(g.length/MI), zones=ZONE[r.line], gwh=gwh, busy_mw_2055=round(gwh['middle'][-1]*1e3/8760*BUSY), sites=f, second_feeds=len(two), first=[s['site'] for s in f if not s['backed'] or s['first']['high_hazard'] >= RISKY], first_cost_musd={c: round(sum(s['second']['cost_musd'][c] for s in f if 'second' in s and (not s['backed'] or s['first']['high_hazard'] >= RISKY))) for c in COST}, second_miles=round(sum(s['miles'] for s in two), 1), bury_miles=round(sum(s['bury_miles'] for s in two), 1), cost_musd={c: round(sum(s['cost_musd'][c] for s in two)) for c in COST}); out['lines'].append(o)
        print(f"{r.name[:48]:50} {r.opens} {o['map_miles']:4}/{r.miles} mi  {len(f):2} sites  first feed up to {max(s['first']['miles'] for s in f):4.1f} mi   second: {len(two)}, {o['second_miles']} mi ({o['bury_miles']} high hazard) $M {o['cost_musd']}   GWh 2055 {gwh['low'][-1]:.0f}-{gwh['middle'][-1]:.0f}-{gwh['high'][-1]:.0f}, {o['busy_mw_2055']} MW   needed first: {len(o['first'])} {o['first_cost_musd']['middle']}", flush=True)
    out['twh'] = {c: [round(sum(l['gwh'][c][i] for l in out['lines'])/1e3, 3) for i in range(len(YR))] for c in KWH}; out.update({q: {c: sum(l[q][c] for l in out['lines']) for c in COST} for q in ('cost_musd', 'first_cost_musd')}); Z = {}
    for l in out['lines']:
        for z, p in l['zones'].items(): Z.setdefault(z, np.zeros(len(YR))); Z[z] += p*np.array(l['gwh']['middle'])
    out['zone_gwh_middle'] = {z: [round(float(x), 1) for x in v] for z, v in Z.items()}; json.dump(out, open(DATA+'/results/rail.json', 'w'), separators=(',', ':')); i = [YR.index(y) for y in (2035, 2045, 2050, 2055)]; print('TWh 2035/45/50/55', {c: [v[j] for j in i] for c, v in out['twh'].items()}, out['cost_musd'], out['first_cost_musd'], {z: round(float(v[YR.index(2050)])) for z, v in Z.items()})


if __name__ == '__main__': main()
