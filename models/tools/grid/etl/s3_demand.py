"""Demand. 2025: hourly by zone from EIA-930 (balancing areas and subregions) for shape, EIA-861M state sales for the yearly level.
Weather years 2016-2023: ReEDS historical state demand (Zenodo 18462671) for shape. Hourly foreign exchange from EIA-930.
Times are Central Standard, hour beginning (UTC-6). Writes demand25.npy, demand_wy.npy (raw), zone_energy.csv, foreign25.npy, ba930.pkl."""
import pandas as pd, numpy as np, h5py, json
from common import *
Z = pd.read_csv(DATA+'/zones.csv'); zs = Z.r.tolist()
MAP = {  # zone: 930 areas whose hourly shape it takes (BA or BA/subregion)
 'AL':'SOCO','GA':'SOCO','MS':'SOCO MISO/8910','TN':'TVA','AR':'MISO/8910','LA':'MISO/8910','TX_MISO':'MISO/8910','FL':'FPL FPC TEC JEA FMPP','NC':'DUK CPLE','SC':'SCEG SC DUK',
 'KY':'LGEE PJM/EKPC','OH':'PJM/AEP PJM/ATSI PJM/DAY PJM/DEOK','WV':'PJM/AP PJM/AEP','PA':'PJM/PL PJM/PE PJM/DUQ PJM/PN PJM/ME PJM/AP','NJ':'PJM/PS PJM/JC PJM/AE','DE':'PJM/DPL','MD':'PJM/BC PJM/PEP PJM/DPL PJM/AP',
 'VA_E':'PJM/DOM','VA_W':'PJM/AEP','IL_PJM':'PJM/CE','IL_MISO':'MISO/0004','IN':'MISO/0006 PJM/AEP','MI':'MISO/0027','WI':'MISO/0027 MISO/0001','MN':'MISO/0001','IA':'MISO/0035','MO':'MISO/0035 SWPP/KCPL AECI',
 'ND':'MISO/0001 SWPP/WAUE','SD':'SWPP/WAUE','NE':'SWPP/NPPD SWPP/OPPD SWPP/LES','KS':'SWPP/WR SWPP/KCPL SWPP/SECI','OK':'SWPP/OKGE SWPP/CSWS SWPP/WFEC SWPP/GRDA','TX_SPP':'SWPP/SPS SWPP/CSWS',
 'TX_ERCOT_E':'ERCO/COAS ERCO/EAST ERCO/NCEN ERCO/SCEN ERCO/SOUT','TX_ERCOT_W':'ERCO/FWES ERCO/WEST ERCO/NRTH','NM':'PNM EPE','AZ':'AZPS SRP TEPC','NV':'NEVP','UT':'PACE','WY':'PACE WACM','CO':'PSCO WACM','ID':'IPCO',
 'MT':'NWMT','WA':'BPAT PSEI SCL TPWR AVA GCPD','OR':'PGE PACW BPAT','CA_N':'CISO/PGAE BANC TIDC','CA_S':'CISO/SCE CISO/SDGE LDWP IID','NY_NYCLI':'NYIS/ZONJ NYIS/ZONK','NY_UP':'NYIS/ZONA NYIS/ZONB NYIS/ZONC NYIS/ZOND NYIS/ZONE NYIS/ZONF NYIS/ZONG NYIS/ZONH NYIS/ZONI',
 'ME':'ISNE/4001','NH':'ISNE/4002','VT':'ISNE/4003','CT':'ISNE/4004','RI':'ISNE/4005','MA':'ISNE/4006 ISNE/4007 ISNE/4008'}
assert set(MAP) == set(zs)
def idx(s): return ((pd.to_datetime(s, format='mixed') - pd.Timestamp('2025-01-01 07:00')) / pd.Timedelta('1h')).round().astype(int)  # UTC hour ending -> CST hour beginning
b = pd.concat([pd.read_csv(f'{EIA}/930_BALANCE_2025_{h}.csv', low_memory=False, thousands=',') for h in ('Jan_Jun', 'Jul_Dec')]); b['h'] = idx(b['UTC Time at End of Hour'])
s = pd.concat([pd.read_csv(f'{EIA}/930_SUB_2025{h}.csv', low_memory=False, thousands=',') for h in 'ab']); s['h'] = idx(s['UTC Time at End of Hour']); s['k'] = s['Balancing Authority']+'/'+s['Sub-Region'].astype(str).str.zfill(4).where(s['Sub-Region'].astype(str).str.isdigit(), s['Sub-Region'].astype(str))
def clean(p):
    p = p.reindex(range(8760)).astype(float)
    m = p.rolling(24*7, center=True, min_periods=24).median(); p = p.where((p > .25*m) & (p < 2.5*m)); return p.interpolate(limit_direction='both').ffill().bfill()
B = clean(b.pivot_table(index='h', columns='Balancing Authority', values='Demand (MW) (Adjusted)', aggfunc='mean')); S = clean(s.pivot_table(index='h', columns='k', values='Demand (MW)', aggfunc='mean')); A = pd.concat([B, S], axis=1)
sh = np.stack([A[[k for k in MAP[z].split()]].sum(axis=1).values for z in zs])
e930 = {z: A[MAP[z].split()].sum().sum()/1e6 for z in zs}
# yearly level: state sales (861M, 2025) grossed up; split states use 930 subregion energy
r = pd.read_excel(EIA+'/x_xls_sales_revenue.xlsx', header=2, engine='calamine'); r.columns = [str(c).strip() for c in r.columns]; r = r.reset_index() if 'Year' not in r.columns else r
r = r[pd.to_numeric(r.Year, errors='coerce').eq(2025)]; sal = r.groupby('State')['Megawatthours.4'].sum()/1e6; assert r.Month.nunique() == 12
g = pd.read_csv(DATA+'/gen2025_state.csv'); tot = g.net.sum()/1e6
i = pd.concat([pd.read_csv(f'{EIA}/930_INTERCHANGE_2025_{h}.csv', low_memory=False, thousands=',') for h in ('Jan_Jun', 'Jul_Dec')]); i['h'] = idx(i['UTC Time at End of Hour'])
f = i[i.DIBA_Region.isin(['CAN', 'MEX'])]; fz = {'BPAT':'WA','CISO':'CA_S','ERCO':'TX_ERCOT_E','ISNE/HQT':'MA','ISNE/NBSO':'ME','MISO/IESO':'MI','MISO/MHEB':'MN','NWMT':'MT','NYIS':'NY_UP','SWPP':'ND','WAUW':'MT'}
F = np.zeros((len(zs), 8760))
for (ba, d), q in f.groupby(['Balancing Authority', 'Directly Interconnected Balancing Authority']):
    z = fz.get(ba) or fz.get(f'{ba}/{d}'); v = q.groupby('h')['Interchange (MW)'].mean().reindex(range(8760)).fillna(0).values
    if z: F[zs.index(z)] -= np.clip(v, -6000, 6000)   # positive = import to the U.S. zone
netimp = F.sum()/1e6
sales48 = sal.reindex(STATES48).sum(); need = tot + netimp; print('sales', sales48, 'net gen', tot, 'net import', netimp)
# on-site industrial and commercial generation used on site (923 direct use) sits with its host state; approximated by the gap after 5% losses
gap = need - sales48*1.05; print('gap to allocate as on-site use', gap)
P = pd.read_pickle(RAW+'/fleet.pkl'); ind = P[P.sheet.eq('Operating') & P.sector.isin(['Industrial CHP','Commercial CHP','Industrial Non-CHP','Commercial Non-CHP']) & ~P.tech.isin(['solar','wind','battery'])].groupby('st').mw.sum().reindex(STATES48).fillna(0)
stE = sal.reindex(STATES48)*1.05 + gap*ind/ind.sum(); stE['MD'] += stE['DC']; E = {}
split = {'CA': ['CA_N','CA_S'], 'IL': ['IL_PJM','IL_MISO'], 'NY': ['NY_NYCLI','NY_UP']}
one = Z.groupby('st').r.agg(list)
for st, q in one.items():
    if len(q) == 1: E[q[0]] = stE[st]
    elif st in split: t = sum(e930[z] for z in q); E.update({z: stE[st]*e930[z]/t for z in q})
E['VA_E'] = e930['VA_E']*.955 + .5; E['VA_W'] = stE['VA'] - E['VA_E']
er = e930['TX_ERCOT_E']+e930['TX_ERCOT_W']; onsite = gap*ind['TX']/ind.sum(); rest = stE['TX'] - er - onsite; print('TX outside ERCOT TWh', rest, 'VA', E['VA_E'], E['VA_W'])
E['TX_ERCOT_W'] = e930['TX_ERCOT_W']; E['TX_ERCOT_E'] = e930['TX_ERCOT_E'] + onsite*.8; E['TX_MISO'] = rest*.40 + onsite*.2; E['TX_SPP'] = rest*.60
tE = sum(E.values()); print('zone sum', tE, 'need', need); D = np.stack([sh[k]/sh[k].sum()*E[z]*1e6 for k, z in enumerate(zs)]); np.save(RAW+'/demand25.npy', D.astype('f4')); np.save(RAW+'/foreign25.npy', F.astype('f4'))
pd.DataFrame(dict(zone=zs, twh_2025=[E[z] for z in zs], peak_gw_2025=D.max(1)/1e3, import_twh=F.sum(1)/1e6)).to_csv(DATA+'/zone_energy.csv', index=False, float_format='%.3f')
# weather years 2016-2023 (15 blocks of 8760: 2007-13, 2016-23)
h = h5py.File(RAW+'/zen/demand_historic.h5'); cols = [c.decode() for c in h['columns'][:]]; t = [x.decode()[:13] for x in h['index_0'][:]]; H = h['data'][:].astype('f4')
yrs = [2007+k for k in range(7)]+[2016+k for k in range(8)]; assert t[7*8760].startswith('2016-01-01T00') and t[12*8760].startswith('2021-01-01T00'), (t[7*8760], t[12*8760])
W = np.zeros((8, len(zs), 8760), 'f4')
for y in range(8):
    for k, z in enumerate(zs):
        v = H[(7+y)*8760:(8+y)*8760, cols.index(Z.st[k])].copy()
        W[y, k] = v
# Uri: recorded ERCOT demand was cut by blackouts; use ERCOT's own day-ahead forecast where it was higher (EIA-930)
u = pd.read_csv(EIA+'/930_BALANCE_2021_Jan_Jun.csv', low_memory=False, thousands=','); u = u[u['Balancing Authority'].eq('ERCO')]; u['h'] = ((pd.to_datetime(u['UTC Time at End of Hour'], format='mixed')-pd.Timestamp('2021-01-01 07:00'))/pd.Timedelta('1h')).round().astype(int)
fcst = u.groupby('h')['Demand Forecast (MW)'].mean().reindex(range(8760)); act = u.groupby('h')['Demand (MW)'].mean().reindex(range(8760)); a, e = 24*44, 24*50; print('ERCOT Uri peak: recorded', act[a:e].max(), 'forecast', fcst[a:e].max())
for k, z in enumerate(zs):
    if z.startswith('TX_ERCOT'):
        ratio = (np.maximum(fcst[a:e], act[a:e])/act[a:e]).fillna(1).clip(1, 2).values; W[5, k, a:e] *= ratio
W /= W.mean(axis=2, keepdims=True); np.save(RAW+'/demand_wy_shape.npy', W)
B.to_pickle(RAW+'/ba_demand.pkl'); b.to_pickle(RAW+'/ba930.pkl'); i.to_pickle(RAW+'/int930.pkl'); print('coincident peak GW 2025', D.sum(0).max()/1e3, 'weather-year peak/mean', [(W[y]*np.array([E[z] for z in zs])[:, None]).sum(0).max()/tE for y in range(8)])
