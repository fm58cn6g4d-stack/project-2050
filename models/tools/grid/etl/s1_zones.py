"""Zones: ReEDS's published 54-zone set (z54) with Virginia split east/west using the 90-zone set's pair, so Northern
Virginia's load is visible. Writes zones.csv, county_zone.csv, links.csv (existing transfer limits and new-line cost)."""
import pandas as pd, numpy as np, math, json
from common import *
Z = REEDS + '/zones/'
def load(zs):
    h = pd.read_csv(f'{Z}{zs}/hierarchy.csv'); m = pd.read_csv(f'{Z}{zs}/zonehash.csv'); c = pd.read_csv(f'{Z}{zs}/county2zone.csv', dtype={'FIPS': str})
    return h, m, c
h54, m54, c54 = load('z54'); h90, m90, c90 = load('z90')
hier = pd.concat([h54[h54.r != 'VA'], h90[h90.r.isin(['VA_E', 'VA_W'])]], ignore_index=True)
nodes = pd.concat([m54[m54.r != 'VA'], m90[m90.r.isin(['VA_E', 'VA_W'])]], ignore_index=True)
va = c90[c90.r.isin(['VA_E', 'VA_W'])]
cz = pd.concat([c54[c54.r != 'VA'], va], ignore_index=True)
missing = set(c54[c54.r == 'VA'].FIPS) - set(va.FIPS)
assert not missing, missing
z = hier.merge(nodes, on='r')
NAMES = dict(CA_N='Northern California', CA_S='Southern California', IL_MISO='Downstate Illinois', IL_PJM='Chicago area (northern Illinois)',
  NY_NYCLI='New York City and Long Island', NY_UP='Upstate New York', TX_ERCOT_E='East Texas grid (ERCOT: Houston, Dallas, Austin, San Antonio)',
  TX_ERCOT_W='West Texas grid (ERCOT)', TX_MISO='Southeast Texas (Beaumont, outside ERCOT)', TX_SPP='Texas Panhandle and northeast Texas (outside ERCOT)',
  VA_E='Eastern Virginia (with Northern Virginia)', VA_W='Western Virginia')
ST = dict(AL='Alabama',AR='Arkansas',AZ='Arizona',CO='Colorado',CT='Connecticut',DE='Delaware',FL='Florida',GA='Georgia',IA='Iowa',ID='Idaho',IN='Indiana',KS='Kansas',KY='Kentucky',LA='Louisiana',MA='Massachusetts',MD='Maryland and D.C.',ME='Maine',MI='Michigan',MN='Minnesota',MO='Missouri',MS='Mississippi',MT='Montana',NC='North Carolina',ND='North Dakota',NE='Nebraska',NH='New Hampshire',NJ='New Jersey',NM='New Mexico',NV='Nevada',OH='Ohio',OK='Oklahoma',OR='Oregon',PA='Pennsylvania',RI='Rhode Island',SC='South Carolina',SD='South Dakota',TN='Tennessee',UT='Utah',VT='Vermont',WA='Washington',WI='Wisconsin',WV='West Virginia',WY='Wyoming')
z['name'] = [NAMES.get(r) or ST[r] for r in z.r]
z = z.sort_values('r').reset_index(drop=True)
z[['r','name','st','interconnect','transreg','transgrp','nercr','node_lat','node_lon']].to_csv(DATA+'/zones.csv', index=False, float_format='%.4f')
cz.loc[cz.FIPS.isin(['36005', '36047', '36061', '36081', '36085']), 'r'] = 'NY_NYCLI'   # the published zone holds only Long Island; its name and New York's real bottleneck need the five boroughs
cz.sort_values('FIPS').to_csv(DATA+'/county_zone.csv', index=False)

# transfer limits: published pairs by zone hash
itl = pd.read_csv(REEDS+'/transmission/itl_NARIS.csv')
L = {(a, b): (f, r) for a, b, f, r in itl[['md5_from','md5_to','MW_forward','MW_reverse']].values}
tcd = pd.read_csv(REEDS+'/transmission/transmission_cost_distance.csv')
C = {}
for r in tcd.itertuples(): C[(frozenset((r.start, r.end)), r.polarity)] = (r.voltage, r.cost_MUSD, r.length_miles)
hs = dict(zip(z.r, z.md5)); h90d = dict(zip(m90.r, m90.md5)); h54d = dict(zip(m54.r, m54.md5))
def lim(a, b):
    if (a, b) in L: return L[(a, b)]
    if (b, a) in L: return L[(b, a)][::-1]
def cost(a, b, p): return C.get((frozenset((a, b)), p))
rows = []
for i in pd.read_csv(Z+'z54/interfaces_r.csv').interface:
    a, b = i.split('~~')
    if 'VA' in (a, b): continue
    rows.append((a, b, hs[a], hs[b], 'z54'))
# Virginia: the split halves' links, taken from z90; where z90 also splits the neighbor, its parts are added up
part = {'OH': ['OH_S','OH_N'], 'NC': ['NC_SE','NC_PJM'], 'KY': ['KY_PJM','KY_MISO'], 'TN': ['TN'], 'WV': ['WV'], 'MD': ['MD'], 'DE': ['DE']}
va_rows = []
for v in ['VA_E', 'VA_W']:
    for nb, ps in part.items():
        fw = rv = 0; co = None
        for p in ps:
            l = lim(h90d[v], h90d[p])
            if l: fw += l[0]; rv += l[1]; co = co or (h90d[v], h90d[p])
        if co: va_rows.append((nb, v, rv, fw, co))
l = lim(h90d['VA_E'], h90d['VA_W']); va_rows.append(('VA_E', 'VA_W', l[0], l[1], (h90d['VA_E'], h90d['VA_W'])))
def hav(a, b):
    la, lo, lb, lp = map(math.radians, (a.node_lat, a.node_lon, b.node_lat, b.node_lon))
    return 7918*math.asin(math.sqrt(math.sin((lb-la)/2)**2+math.cos(la)*math.cos(lb)*math.sin((lp-lo)/2)**2))
Zi = z.set_index('r'); out = []
KV2MW = {}  # typical transfer added by one new single-circuit line, from the ReEDS conductor table
cd = pd.read_csv(REEDS+'/transmission/conductor_ac_acss.csv'); print(cd.head(12).to_string())
def add(a, b, f, r, ca, cb, typ, src):
    ac = cost(ca, cb, 'ac'); dc = cost(ca, cb, 'dc'); d = hav(Zi.loc[a], Zi.loc[b])
    out.append(dict(a=a, b=b, type=typ, mw_fwd=round(f), mw_rev=round(r), km_v=ac[0] if ac else '', miles=round(max(1.3*d, ac[2] if ac else 0), 1),
        ac_cost_musd=round(ac[1]*max(1, 1.3*d/ac[2]), 1) if ac else '', dc_cost_musd=round(dc[1]*max(1, 1.3*d/dc[2]), 1) if dc else '', source=src))
for a, b, ha, hb, s in rows:
    f, r = lim(ha, hb); add(a, b, f, r, ha, hb, 'AC', 'ReEDS itl_NARIS z54')
for a, b, f, r, co in va_rows: add(a, b, f, r, *co, 'AC', 'ReEDS itl_NARIS z90 (Virginia split)')
for r in pd.read_csv(Z+'z54/b2b.csv').itertuples(): add(r.r, r.rr, r.MW, r.MW, hs[r.r], hs[r.rr], 'B2B', 'ReEDS z54 b2b')
# existing long-distance DC lines: endpoints fall in these zones
for n, mw, a, b in [('Pacific DC Intertie',3100,'OR','CA_S'),('Square Butte',500,'ND','MN'),('CU',1000,'ND','MN'),('Path 27 (Intermountain)',2400,'UT','CA_S'),
                    ('Cross Sound Cable',330,'CT','NY_NYCLI'),('Neptune Cable',660,'NJ','NY_NYCLI')]:
    add(a, b, mw, mw, hs[a], hs[b], 'DC', f'ReEDS hvdc_existing: {n}')
o = pd.DataFrame(out).rename(columns={'km_v': 'kv'}); o.to_csv(DATA+'/links.csv', index=False)
print(len(z), 'zones', len(o), 'links'); print(o.groupby('type').agg(n=('a','size'), gw=('mw_fwd','sum')))
print(o[o.a.str.contains('VA')|o.b.str.contains('VA')].to_string()); print(o[o.ac_cost_musd==''].to_string())
# corridors with no AC link today that named projects or NERC's recommendations would open (zero capacity now)
new = []
for a, b, n in [('TX_ERCOT_E','MS','Southern Spirit'), ('TX_ERCOT_W','CO','NERC ITCS'), ('TX_ERCOT_W','OK','NERC ITCS'), ('TX_ERCOT_W','NM','draft regional design, PR #757')]:
    d = 1.3*hav(Zi.loc[a], Zi.loc[b]); new.append(dict(a=a, b=b, type='DC', mw_fwd=0, mw_rev=0, kv='', miles=round(d, 1), ac_cost_musd='', dc_cost_musd=round(d*2.34, 1), source=f'new corridor ({n}); DC cost about $2.34M a mile, the median of the ReEDS DC routes'))
o = pd.concat([o, pd.DataFrame(new)], ignore_index=True); dcm = o[(o.dc_cost_musd != '') & (o.type == 'AC')]; print('median DC $M/mile', (dcm.dc_cost_musd.astype(float)/dcm.miles).median()); o.to_csv(DATA+'/links.csv', index=False)

# transfer limits the published set gets wrong, replaced from the grid operators' own studies
for r in pd.read_csv(DATA+'/limit_overrides.csv').itertuples():
    k = o.index[(o.a == r.a) & (o.b == r.b) & (o.type == r.type)]; assert len(k) == 1, (r.a, r.b); o.loc[k, ['mw_fwd', 'mw_rev', 'source']] = [r.mw_fwd, r.mw_rev, 'override: '+r.source]
o.to_csv(DATA+'/links.csv', index=False)
