"""People by zone, from Project 2050's population model, and what homes and businesses used in 2025, by state and sector.
  python3 etl/p1_people.py <people.csv> <grid_inputs.csv>, both from the population model. The second holds the 100% versions of stations and danger
Writes data/people_zone.csv (people by zone, growth setting, immigration level and year) and data/sector_sales_2025.csv. Zones are made of whole counties, so no county is split."""
import sys, hashlib, pandas as pd
from common import *
p = pd.read_csv(sys.argv[1], dtype={'fips': str, 'state_fips': str}); g = pd.read_csv(sys.argv[2], dtype={'fips': str}); assert set(g.fips) == set(p.fips); p = p.merge(g[['fips', *[c for c in g.columns if c.startswith(('expected_stations_full_', 'expected_danger_full_'))]]], on='fips'); cz = pd.read_csv(DATA+'/county_zone.csv', dtype=str); assert not p.fips.duplicated().any() and not cz.FIPS.duplicated().any()
z = p.fips.map(cz.set_index('FIPS').r); ct = p.fips.str[:2] == '09'; z[ct] = 'CT'      # the population model has Connecticut's eight old counties, the zone list its nine planning regions; all of either is one zone
out = z.isna(); assert set(p.fips[out].str[:2]) == {'02', '15'}, 'only Alaska and Hawaii are off the map'
num = [c for c in p.columns if c == 'people_2024' or c.rsplit('_', 1)[-1] in ('2030', '2040', '2050')]; t = p[num].groupby(z).sum(); assert (t.sum()+p.loc[out, num].sum() == p[num].sum()).all(), 'totals'
t.index.name = 'zone'; t.to_csv(DATA+'/people_zone.csv')
c = pd.DataFrame(dict(all_counties=p[num].sum(), in_zones=t.sum(), alaska_hawaii=p.loc[out, num].sum())); c['gap'] = c.all_counties-c.in_zones-c.alaska_hawaii
print('counties', len(p), 'in zones', (~out).sum(), 'left off', out.sum(), 'zones', len(t), 'sha256', hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest()[:12]); print(c.loc[[q for q in num if 'expected' in q or q == 'people_2024']].to_string()); print('largest gap over all', len(num), 'columns:', c.gap.abs().max())
r = pd.read_excel(EIA+'/x_xls_sales_revenue.xlsx', header=2, engine='calamine'); r.columns = [str(q).strip() for q in r.columns]; r = r[pd.to_numeric(r.Year, errors='coerce').eq(2025)]; assert r.Month.nunique() == 12
k = ['Megawatthours', 'Megawatthours.1', 'Megawatthours.2', 'Megawatthours.3', 'Megawatthours.4']; s = r.groupby('State')[k].sum()/1e6; s.columns = ['homes', 'businesses', 'industry', 'transit', 'total']; assert (s.iloc[:, :4].sum(axis=1)-s.total).abs().max() < .01
s.round(3).to_csv(DATA+'/sector_sales_2025.csv'); print(s.sum())
