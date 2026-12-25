"""Fleet: every U.S. generator in EIA-860M (November 2026) with zone, type, owner type, controls, and 2025 output, heat rate,
fuel cost and CO2 from EIA-860 and EIA-923 (2025 final). Writes fleet.parquet (raw, not committed) and committed extracts:
coal_units.csv, plants_map.csv, fleet_agg.csv, planned.csv, noncontig.csv, gen2025_state.csv."""
import pandas as pd, numpy as np, json
from shapely.geometry import shape, Point, Polygon, MultiPolygon
from shapely import STRtree
from common import *
num = lambda s: pd.to_numeric(s, errors='coerce')
def rd(s):
    d = pd.read_excel(EIA+'/860m_nov.xlsx', sheet_name=s, header=2, engine='calamine'); d.columns = [c.strip() for c in d.columns]
    d = d[num(d['Plant ID']).notna()].copy()
    for c in d.columns:
        if 'MW' in c or 'Year' in c or 'Month' in c or 'itude' in c: d[c] = num(d[c])
    d['Plant ID'] = d['Plant ID'].astype(int); d['Generator ID'] = d['Generator ID'].astype(str).str.strip(); d['sheet'] = s; return d
F = pd.concat([rd(s) for s in ['Operating', 'Planned', 'Retired', 'Operating_PR', 'Planned_PR']], ignore_index=True)
F = F.rename(columns={'Plant ID':'pid','Generator ID':'gid','Plant Name':'plant','Entity ID':'eid','Entity Name':'entity','Plant State':'st','County':'county',
  'Balancing Authority Code':'ba','Sector':'sector','Nameplate Capacity (MW)':'np','Net Summer Capacity (MW)':'mw','Net Winter Capacity (MW)':'mww','Technology':'tech0',
  'Prime Mover Code':'pm','Energy Source Code':'fuel','Operating Year':'y0','Operating Month':'m0','Planned Retirement Year':'yr','Planned Retirement Month':'mr',
  'Retirement Year':'yrr','Retirement Month':'mrr','Planned Operation Year':'yp','Planned Operation Month':'mp','Nameplate Energy Capacity (MWh)':'mwh','Latitude':'lat','Longitude':'lon'})
F['mw'] = F.mw.fillna(F.np); F['mww'] = F.mww.fillna(F.mw)
def tech(t, pm):
    t = str(t)
    if 'Coal' in t or t == 'Petroleum Coke': return 'coal'
    for k, v in [('Combined Cycle','gascc'),('Combustion Turbine','gasct'),('Internal Combustion','gasct'),('Natural Gas Steam','gasst'),('Compressed Air','other'),('Other Natural Gas','gasct'),
                 ('Other Gases','other'),('Petroleum Liquids','oil'),('Nuclear','nuclear'),('Pumped','psh'),('Hydro','hydro'),('Offshore','offwind'),('Onshore','wind'),('Solar Photo','solar'),
                 ('Solar Thermal','csp'),('Batter','battery'),('Flywheel','battery'),('Geothermal','geo'),('Wood','bio'),('Landfill','bio'),('Municipal','bio'),('Waste','bio')]:
        if k in t: return v
    return 'other'
F['tech'] = [tech(a, b) for a, b in zip(F.tech0, F.pm)]
# --- zone by county polygon
def topo(path, obj):
    t = json.load(open(path)); (sx, sy), (tx, ty) = t['transform']['scale'], t['transform']['translate']; arcs = []
    for a in t['arcs']:
        x = y = 0; p = []
        for dx, dy in a: x += dx; y += dy; p.append((x*sx+tx, y*sy+ty))
        arcs.append(p)
    def ring(r):
        o = []
        for i in r:
            s = arcs[i] if i >= 0 else arcs[~i][::-1]; o += s if not o else s[1:]
        return o
    out = []
    for g in t['objects'][obj]['geometries']:
        ps = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']] if g['type'] == 'Polygon' else []
        out.append((str(g['id']), g['properties'].get('name'), MultiPolygon([Polygon(ring(p[0]), [ring(h) for h in p[1:] if len(ring(h))>3]) for p in ps if len(ring(p[0]))>3]).buffer(0)))
    return out
if __name__ == '__main__':
    cz = pd.read_csv(DATA+'/county_zone.csv', dtype={'FIPS': str}).set_index('FIPS').r; Z = pd.read_csv(DATA+'/zones.csv')
    one = Z.groupby('st').r.agg(list); one = {k: v[0] for k, v in one.items() if len(v) == 1}; one['DC'] = 'MD'
    C = [c for c in topo(RAW+'/counties.json', 'counties')]; tree = STRtree([c[2] for c in C])
    # some county codes changed (Connecticut); those states have one zone, so the state decides
    def zone(st, lat, lon):
        if st in one: return one[st]
        if st not in ('CA','IL','NY','TX','VA') or lat != lat: return None
        P = Point(lon, lat); ids = [i for i in tree.query(P) if C[i][2].contains(P)] or [int(tree.nearest(P))]
        return cz.get(C[ids[0]][0])
    F['zone'] = [zone(a, b, c) for a, b, c in zip(F.st, F.lat, F.lon)]
    print('contiguous rows without a zone:', F[F.st.isin(STATES48) & F.zone.isna()].shape[0], F[F.st.isin(STATES48) & F.zone.isna()].mw.sum())
    # --- owner type
    U = pd.read_excel(EIA+'/860/1___Utility_Y2025.xlsx', header=1, engine='calamine'); U = dict(zip(num(U['Utility ID']), U['Entity Type']))
    F['etype'] = num(F.eid).map(U)
    OT = {'I':'Investor-owned utility','C':'Co-op','M':'Municipal utility','P':'Public power district','S':'State power agency','F':'Federal','Q':'Independent power producer','IND':'Industrial','COM':'Commercial'}
    F['owner'] = F.etype.map(OT).fillna(F.sector)
    # --- 2025 output, fuel and CO2 by plant and tech
    g = pd.read_excel(EIA+'/923/EIA923_Schedules_2_3_4_5_M_12_2025_Final.xlsx', sheet_name='Page 1 Generation and Fuel Data', header=5, engine='calamine')
    g.columns = [str(c).replace('\n', ' ').strip() for c in g.columns]
    el = [c for c in g.columns if c.startswith('Elec_MMBtu') or c.startswith('Elec_MMBTU')]; nm = [c for c in g.columns if c.lower().startswith('netgen')]
    assert len(el) == 12 and len(nm) == 12, (g.columns.tolist())
    for c in el+nm: g[c] = num(g[c])
    g = g.rename(columns={'Plant Id':'pid','Reported Prime Mover':'pm','Reported Fuel Type Code':'fuel','Plant State':'st','Net Generation (Megawatthours)':'net','Elec Fuel Consumption MMBtu':'mm'})
    g['net'] = g[nm].sum(axis=1); g['mm'] = g[el].sum(axis=1)
    fu = g.fuel.astype(str); pm = g.pm.astype(str)
    g['tech'] = np.select([fu.isin(['BIT','SUB','LIG','RC','WC','SGC','PC','ANT','COL']), fu.eq('NG')&pm.isin(['CA','CT','CS','CC']), fu.eq('NG')&pm.isin(['GT','IC','FC','OT','CE']), fu.eq('NG'),
        fu.isin(['DFO','RFO','JF','KER','WO','PG']), fu.eq('NUC'), pm.eq('PS'), fu.eq('WAT'), fu.eq('WND')&pm.eq('WS'), fu.eq('WND'), fu.eq('SUN')&pm.eq('PV'), fu.eq('SUN'), fu.eq('MWH'), fu.eq('GEO'),
        fu.isin(['WDS','WDL','BLQ','LFG','MSB','MSN','OBG','OBL','OBS','AB','SLW'])],
        ['coal','gascc','gasct','gasst','oil','nuclear','psh','hydro','offwind','wind','solar','csp','battery','geo','bio'], 'other')
    g['co2'] = g.mm*fu.map(CO2).fillna(0)
    G = g[g.pid != 99999]
    P = G.groupby(['pid','tech'])[['net','mm','co2']].sum()
    st = g[g.st.isin(STATES48)].groupby(['st','tech'])[['net','mm','co2']].sum().reset_index(); st.to_csv(DATA+'/gen2025_state.csv', index=False, float_format='%.0f')
    nat = st.groupby('tech')[['net','co2']].sum()/1e6; print((nat).round(1).to_string(), nat.sum().round(0).to_dict())
    # zone totals: plant rows by the plant's zone; state-level increments (99999) are shared by the state's zone shares
    pz = F.drop_duplicates('pid').set_index('pid').zone; g['zone'] = g.pid.map(pz); g.loc[g.zone.isna(), 'zone'] = g.st.map(one)
    fos = g[g.zone.notna() & g.tech.isin(['coal','gascc','gasct','gasst','oil'])].copy(); fos['ind'] = num(fos['EIA Sector Number']).isin([4, 5, 6, 7]); tt = fos.groupby(['zone','tech']).net.sum(); pd.to_pickle((fos[fos.ind].groupby(['zone','tech']).net.sum()/tt).clip(0, 1).dropna().to_dict(), RAW+'/ind_share.pkl')   # on-site industrial and commercial plants
    known = g[g.zone.notna()].groupby(['zone','tech'])[['net','mm','co2']].sum()
    un = g[g.zone.isna() & g.st.isin(STATES48)]; print('unzoned net TWh', un.net.sum()/1e6)
    for (s, t), r in un.groupby(['st','tech'])[['net','mm','co2']].sum().iterrows():
        zs = Z[Z.st == s].r.tolist(); w = known.reindex([(q, t) for q in zs]).net.fillna(0).clip(lower=0); w = w/w.sum() if w.sum() > 0 else w*0+1/len(w)
        for q, k in zip(zs, w): known.loc[(q, t), ['net','mm','co2']] = known.loc[(q, t)].fillna(0).values + r.values*k if (q, t) in known.index else r.values*k
    known.reset_index().to_csv(DATA+'/gen2025_zone.csv', index=False, float_format='%.0f')
    mon = g[g.zone.notna()].groupby(['zone','tech'])[nm].sum(); mon.columns = range(1, 13); mon.reset_index().to_csv(DATA+'/gen2025_zone_month.csv', index=False, float_format='%.0f')
    # --- unit output (page 4) and delivered fuel cost (page 5)
    u = pd.read_excel(EIA+'/923/EIA923_Schedules_2_3_4_5_M_12_2025_Final.xlsx', sheet_name='Page 4 Generator Data', header=5, engine='calamine'); u.columns = [str(c).replace('\n',' ').strip() for c in u.columns]
    un_ = [c for c in u.columns if c.lower().startswith('net generation') and 'year' not in c.lower()]
    u['net'] = u[un_].apply(num).sum(axis=1); u['gid'] = u['Generator Id'].astype(str).str.strip(); UN = u.groupby(['Plant Id','gid']).net.sum()
    f = pd.read_excel(EIA+'/923/EIA923_Schedules_2_3_4_5_M_12_2025_Final.xlsx', sheet_name='Page 5 Fuel Receipts and Costs', header=4, engine='calamine'); f.columns = [str(c).replace('\n',' ').strip().upper() for c in f.columns]
    f['mm'] = num(f['QUANTITY'])*num(f['AVERAGE HEAT CONTENT']); f['c'] = num(f['FUEL_COST'])/100; f['grp'] = f['FUEL_GROUP'].astype(str).str.lower()
    fc = f[f.c.notna() & (f.mm > 0) & (f.c > .2) & (f.c < 60)].copy(); fc['x'] = fc.c*fc.mm
    def avg(keys): a = fc.groupby(keys)[['x','mm']].sum(); return a.x/a.mm
    pl = avg(['PLANT ID','grp']); sf = avg(['PLANT STATE','grp']); usf = avg(['grp']); print('US delivered fuel $/MMBtu', usf.round(2).to_dict())
    for grp, n in [('coal','coal'),('natural gas','gas')]: sf.xs(grp, level=1).rename('usd_mmbtu').to_csv(f'{DATA}/fuel2025_{n}_state.csv', float_format='%.3f')
    f['mo'] = num(f.MONTH); m = fc.assign(mo=num(fc.MONTH)); m = m[m.grp.eq('natural gas')].groupby(['PLANT STATE','mo'])[['x','mm']].sum(); (m.x/m.mm).unstack().to_csv(DATA+'/fuel2025_gas_state_month.csv', float_format='%.3f')
    # --- controls
    A = pd.ExcelFile(EIA+'/860/6_1_EnviroAssoc_Y2025.xlsx', engine='calamine'); bg = A.parse('Boiler Generator', header=1); so = A.parse('Boiler SO2', header=1); nx = pd.read_excel(EIA+'/860/6_2_EnviroEquip_Y2025.xlsx', sheet_name='Emission Standards & Strategies', header=1, engine='calamine')
    key = lambda d, c: set(zip(num(d['Plant Code']), d[c].astype(str).str.strip()))
    fgd = key(so, 'Boiler ID'); ncol = [c for c in nx.columns if c.startswith('Nitrogen Oxide Control Existing')]; scr = key(nx[nx[ncol].isin(['SR']).any(axis=1)], 'Boiler ID')
    b2g = {}
    for p, b, i in zip(num(bg['Plant Code']), bg['Boiler ID'].astype(str).str.strip(), bg['Generator ID'].astype(str).str.strip()): b2g.setdefault((p, i), []).append((p, b))
    F['unit_net'] = [UN.get((p, i), np.nan) for p, i in zip(F.pid, F.gid)]
    F.to_parquet(RAW+'/fleet.parquet') if False else F.to_pickle(RAW+'/fleet.pkl')
    # --- coal units, one row each
    c = F[(F.tech == 'coal') & F.sheet.eq('Operating') & F.st.isin(STATES48) & ~F.tech0.eq('Petroleum Coke')].copy()
    pm_ = P.xs('coal', level='tech'); cap = c.groupby('pid').mw.sum()
    c['hr'] = [pm_.mm.get(p, np.nan)/pm_.net.get(p, np.nan) if pm_.net.get(p, 0) > 0 else np.nan for p in c.pid]; med = c.hr[(c.hr > 8) & (c.hr < 16)].median()
    c['hr_source'] = np.where((c.hr > 8) & (c.hr < 16), 'EIA-923 2025', 'fleet median (assumption)'); c['hr'] = np.where((c.hr > 8) & (c.hr < 16), c.hr, med)
    c['mwh25'] = [un if un == un else (pm_.net.get(p, 0)*w/cap[p]) for un, p, w in zip(c.unit_net, c.pid, c.mw)]
    c['co2r'] = [(pm_.co2.get(p, np.nan)/pm_.mm.get(p, np.nan)) if pm_.mm.get(p, 0) > 0 else .0957 for p in c.pid]
    c['fuel_usd'] = [pl.get((p, 'coal'), np.nan) for p in c.pid]; c['fuel_src'] = np.where(c.fuel_usd.notna(), 'EIA-923 plant 2025', 'EIA-923 state or U.S. average 2025')
    c['fuel_usd'] = [x if x == x else sf.get((s, 'coal'), usf['coal']) for x, s in zip(c.fuel_usd, c.st)]
    c['fgd'] = [any(b in fgd for b in b2g.get((p, i), [])) for p, i in zip(c.pid, c.gid)]; c['scr'] = [any(b in scr for b in b2g.get((p, i), [])) for p, i in zip(c.pid, c.gid)]
    c['fips'] = [C[([i for i in tree.query(Point(o, a)) if C[i][2].contains(Point(o, a))] or [int(tree.nearest(Point(o, a)))])[0]][0] for a, o in zip(c.lat, c.lon)]
    c = c.sort_values(['pid','gid'])[['pid','gid','plant','entity','owner','sector','st','county','fips','zone','ba','lat','lon','mw','mww','np','y0','yr','mr','Status','fuel','hr','hr_source','co2r','fuel_usd','fuel_src','mwh25','fgd','scr']]
    c.to_csv(DATA+'/coal_units.csv', index=False, float_format='%.5g'); print('coal', len(c), c.pid.nunique(), c.mw.sum(), c.owner.value_counts().to_dict(), c.fgd.mean(), c.scr.mean())
    # --- plants for the map
    M = F[F.sheet.isin(['Operating','Operating_PR'])].groupby(['pid','plant','st','tech','entity','owner'], dropna=False).agg(zone=('zone','first'), mw=('mw','sum'), mwh=('mwh','sum'), lat=('lat','first'), lon=('lon','first'), y0=('y0','min'), y1=('y0','max'), ret=('yr','min')).reset_index()
    M.to_csv(DATA+'/plants_map.csv', index=False, float_format='%.5g'); print('map rows', len(M))
    pl_ = F[F.sheet.isin(['Planned','Planned_PR'])][['pid','gid','plant','entity','owner','st','county','zone','tech','mw','mwh','yp','mp','Status','lat','lon']]; pl_.to_csv(DATA+'/planned.csv', index=False, float_format='%.5g')
    # --- heat rates by plant for gas and oil
    q = F[F.sheet.isin(['Operating','Retired'])&F.zone.notna()].copy()
    H = (P.mm/P.net)[(P.net > 1000)]; lim = dict(gascc=(6, 11), gasct=(7.5, 18), gasst=(8.5, 16), oil=(8.5, 18)); dflt = {}
    for t, (a, b) in lim.items():
        h = H.xs(t, level='tech'); h = h[(h > a) & (h < b)]; dflt[t] = float(h.median())
    q['hr'] = [H.get((p, t), np.nan) for p, t in zip(q.pid, q.tech)]
    q['hr'] = [np.nan if t not in lim else (h if lim[t][0] < h < lim[t][1] else dflt[t]) for h, t in zip(q.hr, q.tech)]; print('default heat rates', dflt)
    q.to_pickle(RAW+'/fleet_zone.pkl')
    nc = F[F.st.isin(['AK','HI','PR']) & F.sheet.str.startswith('Oper')].groupby(['st','tech']).agg(mw=('mw','sum'), n=('gid','size'), mwh=('mwh','sum')).reset_index(); nc.to_csv(DATA+'/noncontig.csv', index=False, float_format='%.0f'); print(nc.pivot(index='tech', columns='st', values='mw').to_string())
