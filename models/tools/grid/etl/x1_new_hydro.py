"""Room for new hydropower by zone, from ReEDS's public supply curves: upgrades at existing plants, power added to dams that have none, and ten-hour pumped storage.
Writes data/new_hydro.csv.  python3 etl/x1_new_hydro.py   (needs GRID_RAW, GRID_REEDS)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import *
from gridsim.geo import zone_at
H = pd.read_csv(REEDS+'/supply_curve/hydcap.csv').set_index(['tech', 'class']); K = pd.read_csv(REEDS+'/supply_curve/hydcost.csv').set_index(['tech', 'class']); CPI04, CPI22 = 1.70, 1.10      # to 2025 dollars, consumer prices
c2p = pd.read_csv(REEDS+'/zones/z134/county2zone.csv', dtype=str); st = pd.read_csv(REEDS+'/zones/z134/hierarchy.csv').set_index('r').st; one = {s: r for s, r in zip(Z.st, Z.r) if (Z.st == s).sum() == 1}; cz = dict(zip(*[pd.read_csv(DATA+'/county_zone.csv', dtype=str)[k] for k in ('FIPS', 'r')]))
p2z = {}
for p, g in c2p.groupby('r'):
    v = pd.Series([one.get(st[p]) or cz.get(f) for f in g.FIPS]).dropna(); p2z[p] = v.mode()[0] if len(v) else ('MD' if st[p] == 'DC' else None)
cf = pd.read_csv(REEDS+'/hydro/hydcf_fixed.csv').rename(columns={'*i': 'i'}); cf = cf[cf.i.str.lower().eq('hydnpnd')].groupby('r').value.mean()
o = pd.DataFrame(0., index=ZS, columns=['upgrade_mw', 'upgrade_usd_kw', 'dam_mw', 'dam_usd_kw', 'dam_cf', 'psh_mw', 'psh_usd_kw'])
for name, T in (('upgrade', ('hydUD', 'hydUND')), ('dam', ('hydNPD', 'hydNPND'))):
    for (t, c), r in H.iterrows():
        if t not in T: continue
        for p, mw in r.items():
            if mw > 0 and p2z.get(p): z = p2z[p]; o.loc[z, name+'_mw'] += mw; o.loc[z, name+'_usd_kw'] += mw*K.loc[(t, c), p]*CPI04; o.loc[z, 'dam_cf'] += mw*cf.get(p, .5) if name == 'dam' else 0
    o[name+'_usd_kw'] /= o[name+'_mw'].clip(lower=1)
o['dam_cf'] /= o.dam_mw.clip(lower=1)
q = pd.read_csv(REEDS+'/supply_curve/supplycurve_psh-10hr_reference.csv').sort_values('capital_adder_per_mw'); left = 10000.
for r in q.itertuples():      # the cheapest sites, at most one gigawatt in a zone, until ten gigawatts are placed
    if left <= 0: break
    z = zone_at(r.up_reservoir_latitude, r.up_reservoir_longitude); z = ZS[z] if z is not None else None
    if z is None or o.loc[z, 'psh_mw'] >= 1000: continue
    m = min(r.capacity, 1000-o.loc[z, 'psh_mw'], left); o.loc[z, 'psh_usd_kw'] = (o.loc[z, 'psh_usd_kw']*o.loc[z, 'psh_mw']+m*r.capital_adder_per_mw/1e3*CPI22)/(o.loc[z, 'psh_mw']+m); o.loc[z, 'psh_mw'] += m; left -= m
o.round(3).rename_axis('zone').to_csv(DATA+'/new_hydro.csv'); print(o[['upgrade_mw', 'dam_mw', 'psh_mw']].sum()); print(o[o.psh_mw > 0][['psh_mw', 'psh_usd_kw']]); print((o.dam_mw*o.dam_usd_kw).sum()/o.dam_mw.sum(), (o.upgrade_mw*o.upgrade_usd_kw).sum()/o.upgrade_mw.sum(), (o.dam_mw*o.dam_cf).sum()/o.dam_mw.sum())
