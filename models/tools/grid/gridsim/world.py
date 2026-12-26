"""Static inputs of the forward model: time slices, fleets, costs, demand paths, regional limits."""
import numpy as np, pandas as pd, json
from .base import *
from . import policy as PO
S_ = np.load(RAW+'/slices.npz'); WT = S_['wt']; NR = len(WT); NT = S_['load'].shape[1]; NS = NT-NR; DT = 3; MO = S_['month']; WT_ALL = np.concatenate([WT, np.full(NS, 3*.1)])
CF = {t: S_[t].copy() for t in ('wind', 'solar', 'offwind')}; _r = pd.read_csv(DATA+'/vre_ratio.csv'); RAT = {(r.tech, r.zone): r.ratio_used for r in _r.itertuples()}; RATN = {'wind': .81, 'solar': .82, 'offwind': .92}
CC = {t: {c: i for i, c in enumerate(json.load(open(RAW+f'/cf_{t}_cols.json')))} for t in CF}
E25 = pd.read_csv(DATA+'/zone_energy.csv').twh_2025.values*1e6
REG = sorted(set(Z.transreg)); RI = np.array([REG.index(r) for r in Z.transreg]); NG = len(REG)
YEARS = [2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040, 2043, 2046, 2050]
crf = lambda r, n: r/(1-(1+r)**-n)
ATB = lambda f: pd.read_csv(REEDS+f'/plant_characteristics/{f}.csv')
interp = lambda y, xs, vs: float(np.interp(y, xs, vs))


def lohi(p, k, which):
    r = ROWS[k]; return float(r['value' if which == 'central' else which])


ROWS = {r['key']: r for r in csv.DictReader(open(DATA+'/assumptions.csv'))}
_s = ATB('upv_ATB_2024_moderate').set_index('t').capcost; _w = ATB('ons-wind_ATB_2024_moderate'); _w = _w.groupby('Year')[_w.columns[3]].first(); _b = ATB('battery_ATB_2024_moderate').set_index('t').capcost_energy


def capex(tech, y, which='central'):
    """$/MW (or $/MWh for battery energy), 2025 dollars."""
    g = lambda k: lohi(None, k, which); y = min(max(y, 2026), 2050)
    if tech == 'solar': return g('cap_solar_2026')*_s[y]/_s[2026]*1e3*(1 if True else 0)
    if tech == 'wind': return g('cap_wind_2026')*_w[y]/_w[2026]*1e3
    if tech == 'offwind': return g('cap_offwind_2030')*1e3
    if tech == 'batt_p': return g('cap_batt_kw')*interp(y, [2026, 2030, 2050], [1.05, 1, .85])*1e3
    if tech == 'batt_e': return g('cap_batt_kwh')*_b[y]/_b[2026]*1e3
    if tech == 'gascc': return (g('cap_gascc')-A['turbine_premium_now'])*1e3
    if tech == 'gasct': return (g('cap_gasct')-A['turbine_premium_now'])*1e3
    return {'nuclear': g('cap_nuclear'), 'geo': g('cap_geo'), 'gasccs': g('cap_gasccs'), 'ldes': g('cap_ldes')}[tech]*1e3      # their costs fall with what gets built (sim.cheap)


FOM = dict(solar=20e3, wind=32e3, offwind=87e3, batt_p=30e3, batt_e=0., gascc=35e3, gasct=22e3, nuclear=150e3, geo=145e3, gasccs=62e3, ldes=25e3)   # $/MW-yr, NREL ATB 2024 in 2025 dollars
LIFE = dict(solar=30, wind=30, offwind=30, batt_p=20, batt_e=20, gascc=30, gasct=30, nuclear=40, geo=30, gasccs=30, ldes=30)
VOM = dict(gascc=A['vom_gascc'], gasct=A['vom_gasct'], gasst=A['vom_gasst'], oil=8., gasccs=4.9, nuclear=3., coal=A['vom_coal'])

# fuel: AEO 2026 by census division, moved to each zone by its 2025 price ratio; monthly shape from 2025
_cd = {}
for k, v in dict(New_England='CT MA ME NH RI VT', Mid_Atlantic='NJ NY PA', East_North_Central='IL IN MI OH WI', West_North_Central='IA KS MN MO ND NE SD', South_Atlantic='DE FL GA MD NC SC VA WV', East_South_Central='AL KY MS TN', West_South_Central='AR LA OK TX', Mountain='AZ CO ID MT NM NV UT WY', Pacific='CA OR WA').items():
    for s in v.split(): _cd[s] = k
GP25 = gas_price_2025(); _shape = GP25/GP25.mean(1, keepdims=True)
_ng = {c: pd.read_csv(REEDS+f'/fuelprices/ng_AEO_2026_{f}.csv').set_index('year') for c, f in (('central', 'baseline'), ('low', 'HOG'), ('high', 'LOG'))}
_ratio = np.array([np.clip(GP25[i].mean()/_ng['central'].loc[2025, _cd[ST[z]]], .6, 1.6) for i, z in enumerate(ZS)])
STRESS_GAS = {0: 6., 1: 6., 2: 2., 3: 1.2}   # storm days: gas price multiple of the month's average (Uri, Elliott, low-wind days); labeled assumption


def gas_price(y, which='central', mult=1.):
    """zone x slice, $/MMBtu. Differences between zones fade by half by 2035 as in AEO's division prices."""
    d = _ng[which]; b = np.array([d.loc[min(y, 2050), _cd[ST[z]]] for z in ZS]); f = interp(y, [2025, 2035], [1, .5]); p = (b*(1+(_ratio-1)*f))[:, None]*np.clip(_shape[:, MO], .5, 4)*mult
    for e, m in STRESS_GAS.items(): s = slice(NR+16*e, NR+16*(e+1)); p[:, s] = np.minimum(p[:, s]*m, 40)
    return p


# non-coal thermal units and must-take output
_f = pd.read_pickle(RAW+'/fleet_zone.pkl'); _f = _f[(_f.sheet == 'Operating') & ~_f.Status.astype(str).str.startswith('(OS)')].copy(); _f['z'] = _f.zone.map(ZI)
CHP = _f.sector.isin(['Industrial CHP', 'Commercial CHP', 'Industrial Non-CHP', 'Commercial Non-CHP'])
_t = _f[~CHP & _f.tech.isin(['gascc', 'gasct', 'gasst', 'oil'])].copy(); AGE = dict(gascc=50, gasct=60, gasst=68, oil=62); _t['ret'] = np.fmin(_t.yr.fillna(2100)+1, np.maximum(_t.y0+_t.tech.map(AGE), 2030)); _t['grp'] = np.where(_t.tech.eq('gascc'), np.where(_t.hr < 7.15, 'cc_a', 'cc_b'), np.where(_t.tech.eq('gasct'), 'ct', np.where(_t.tech.eq('gasst'), 'st', 'oil')))
THERM = _t[['z', 'tech', 'grp', 'mw', 'hr', 'ret']].reset_index(drop=True); AGE0 = _t.y0.values
OLD = THERM.groupby(['z', 'grp']).apply(lambda q: np.average(q.hr, weights=q.mw), include_groups=False).rename('hr').reset_index(); TG = {'cc_a': 'gascc', 'cc_b': 'gascc', 'ct': 'gasct', 'st': 'gasst', 'oil': 'oil'}
_gm = pd.read_csv(DATA+'/gen2025_zone_month.csv').set_index(['zone', 'tech']); _ind = pd.read_pickle(RAW+'/ind_share.pkl')
MUST = {}; HYD = np.zeros((NZ, 12))
for (z, t), r in _gm.iterrows():
    v = np.maximum(r.values.astype(float), 0)
    if t == 'hydro': HYD[ZI[z]] += v*1.03   # 2025 was about 3% below the 2013-2022 mean (ReEDS net_gen_existing_hydro)
    k = t if t in ('geo', 'bio', 'other', 'csp') else 'chp_'+t if _ind.get((z, t), 0) > 0 else None
    if k: MUST.setdefault(k, np.zeros((NZ, 12)))[ZI[z]] += v*(1 if not k.startswith('chp') else _ind[(z, t)])/(DAYS*24)
MUST_CO2 = {'chp_coal': 1.02, 'chp_gascc': .39, 'chp_gasct': .52, 'chp_gasst': .60, 'chp_oil': .85, 'bio': .15, 'other': .42}   # t/MWh from EIA-923 fuel use
IMP = np.stack([np.load(RAW+'/foreign25.npy')[:, MON == m].mean(1) for m in range(12)], 1)
HCAP = _f[_f.tech == 'hydro'].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values
PSH = _f[_f.tech == 'psh'].groupby('z').mw.sum(); BAT = _f[_f.tech == 'battery'].assign(e=lambda q: q.mwh.fillna(q.mw*A['battery_hours_existing'])).groupby('z')[['mw', 'e']].sum()
OLDV = {('batt' if t == 'battery' else t): _f[_f.tech == t][['mw', 'y0']] for t in ('wind', 'solar', 'offwind', 'battery')}      # today's plants by age: replaced in place at the end of their lives, at full cost
WINDTOP = _f[_f.tech.eq('wind') & _f.y0.between(2005, 2025)].groupby(['z', 'y0']).mw.sum().groupby('z').max().reindex(range(NZ)).fillna(0).values      # each zone's best year for land wind, MW
SOLTOP = _f[_f.tech.eq('solar') & _f.y0.between(2015, 2026)].groupby(['z', 'y0']).mw.sum().groupby('z').max().reindex(range(NZ)).fillna(0).values      # each zone's best year for solar, MW
NUCOK = pd.read_csv(DATA+'/nuclear_sites.csv').set_index('zone').allowed.reindex(ZS).values.astype(float)      # 0 where state law blocks new reactors
VRE0 = {t: _f[_f.tech == t].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values for t in ('wind', 'solar', 'offwind')}
TEMP = S_['temp']; AV = {t: np.stack([avail(t, TEMP[z], MO) for z in range(NZ)]) for t in ('coal', 'gascc', 'gasct', 'gasst', 'oil', 'nuclear')}
for t in AV:   # maintenance is not scheduled into a storm: in stress events only weather-driven outages apply
    f = FO[PM[t]]; AV[t][:, NR:] = 1-np.interp(TEMP[:, NR:], *f)

# nuclear by year: real units, announced restarts, uprates, construction and closures (data/research/nuclear_events.csv)
NUC0 = _f[_f.tech == 'nuclear'].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values


def nuclear(y):
    c = NUC0.copy(); a = lambda z, mw, yr: c.__setitem__(ZI[z], c[ZI[z]]+(mw if y >= yr else 0))
    for z, mw, yr in NUC_EV: a(z, mw, yr)
    return c


NUC_EV = []
_n = pd.read_csv(DATA+'/research/nuclear_events.csv'); _pz = dict(zip(_f.pid, _f.zone)); NUC_NOTE = []
for r in _n.itertuples():
    e = getattr(r, 'eia_plant_id_if_any'); z = None; mw = r.mw; yr = r.expected_year if r.expected_year == r.expected_year else r.year_high
    if mw != mw or r.name.startswith('Hermes') or r.name.startswith('V.C.') or r.name.startswith('Salem') or ';' in str(r.state): continue   # no capacity, not decided, or may overlap another row
    z = {'MI': 'MI', 'PA': 'PA', 'IA': 'IA', 'WY': 'WY', 'TN': 'TN', 'TX': 'TX_ERCOT_E', 'OH': 'OH', 'MD': 'MD', 'IL': 'IL_PJM' if 'Dresden' in r.name else 'IL_MISO', 'GA': 'GA', 'CA': 'CA_N'}.get(r.state)
    yr = {'Palisades': 2027}.get(r.name, yr if yr == yr else 2032); yr = int(yr)+(2 if r.event == 'new' else 0)   # first-of-a-kind reactors: two years later than announced (labeled assumption)
    if r.event == 'closure': yr = 2031; mw = -min(mw, NUC0[ZI[z]])
    NUC_EV.append((z, mw, yr)); NUC_NOTE.append((r.name, z, mw, yr, r.event))

# announced pipeline (EIA-860M planned units): share built and delay by status
_p = pd.read_csv(DATA+'/planned.csv'); _p = _p[_p.zone.isin(ZS)].copy(); _p['z'] = _p.zone.map(ZI); ST_P = {'(V)': (1, 0), '(TS)': (1, 0), '(U)': (.95, 0), '(T)': (.80, 0), '(L)': (.60, 1), '(P)': (.45, 1)}; _k = _p.Status.str.extract(r'^(\(\w+\))')[0]
_p['b'] = _p.mw*_k.map(lambda k: ST_P.get(k, (0, 0))[0]); _p['yon'] = np.maximum(_p.yp+_k.map(lambda k: ST_P.get(k, (0, 0))[1]), 2026); PIPE = _p[_p.tech.isin(['wind', 'solar', 'offwind', 'battery', 'gascc', 'gasct', 'gasst'])].copy(); PIPE['firm'] = _k.isin(['(V)', '(TS)', '(U)'])
PIPE.loc[PIPE.tech.eq('battery'), 'mwh'] = PIPE.mwh.fillna(PIPE.mw*3.2)

# demand
DR = {r['key']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'energy', 'demand_response.csv'), encoding='utf-8'))}
NAT = pd.read_csv(DATA+'/national_model.csv').set_index(['case', 'year']); _dc = pd.read_csv(DATA+'/research/data_centers_by_state.csv'); _cz = {}


def dc_twh(y, which='central'):
    g = lambda k: float(DR[k]['value' if which == 'central' else which]); a, b, c = g('dc_twh_2024'), g('dc_twh_2028'), g('dc_twh_2030')
    if y <= 2028: return a*(b/a)**((y-2024)/4)
    if y <= 2030: return b*(c/b)**((y-2028)/2)
    v = c
    for q in range(2031, y+1): v *= 1+(g('dc_growth_2031_32') if q <= 2032 else g('dc_growth_2033_40') if q <= 2040 else g('dc_growth_after_2040'))
    return v


_d = _dc.set_index('state'); _c0 = [c for c in _d.columns if c.startswith('twh')][0]; _split = {'CA_N': .55, 'CA_S': .45, 'IL_PJM': .92, 'IL_MISO': .08, 'NY_NYCLI': .35, 'NY_UP': .65, 'TX_ERCOT_E': .72, 'TX_ERCOT_W': .22, 'TX_MISO': .02, 'TX_SPP': .04, 'VA_E': .97, 'VA_W': .03}
DC0 = np.array([float(_d[_c0].get(ST[z], 0))*_split.get(z, 1) for z in ZS]); DCG = np.array([(max(float(_d.projected_twh_2030_high.get(ST[z], 0))-float(_d[_c0].get(ST[z], 0)), 0)+.3*float(_d[_c0].get(ST[z], 0)))*_split.get(z, 1) for z in ZS]); DC0 /= DC0.sum(); DCG /= DCG.sum()


def dc_zone(y, which='central'):
    if which == 'pjm': return dc_zone(y)+pjm_extra(y)
    return (dc_twh(2024)*DC0+max(dc_twh(y, which)-dc_twh(2024), 0)*DCG)*1e6


def pjm_extra(y):
    """The test case 'PJM's own forecast': more data centers in the Mid-Atlantic until the peak meets PJM's 2026 forecast on today's law."""
    from . import adequacy as AD
    if y < 2030: return np.zeros(NZ)
    L = demand(y, PO.CURRENT)[0][AD.PJ].sum(0).max(); q = DCG*AD.PJ; return max(AD.pjm_peak(y)/AD.scale()-L, 0)*8760*q/q.sum()


_pop = pd.read_csv(REEDS+'/load/EIA_loadbystate.csv'); _rs = E25/E25.sum()
_rr = pd.read_csv(DATA+'/retail_rooftop.csv').set_index('state'); RETAIL = np.array([_rr.retail_usd_mwh[ST[z]] for z in ZS]); _zst = pd.Series(E25).groupby([ST[z] for z in ZS]).transform('sum').values; ROOFZ = np.array([_rr.rooftop_mw_2025[ST[z]] for z in ZS])*E25/_zst; ROOFZ = .5*ROOFZ/ROOFZ.sum()+.5*_rs      # new rooftop solar: half where it is today, half with demand (assumption)
_hdd = np.stack([np.maximum(17-temps(y), 0).mean(1) for y in (2018, 2019, 2020)]).mean(0); HP_Z = _rs*_hdd**1.0; HP_Z /= HP_Z.sum()
_cop = lambda t: np.clip(1.7+.065*(t+8), 1.3, 4.2); _hl = np.maximum(17-TEMP, 0)/_cop(TEMP); HP_S = _hl/np.maximum((_hl[:, :NR]@WT)[:, None], 1e-9)          # heat pump use follows temperature, with efficiency falling in the cold
_hod = np.tile(np.arange(8)*3+1, NT//8); _ev = np.array([1.35, 1.25, .8, .65, .75, .85, 1.15, 1.2]); EV_S = np.tile(_ev/_ev.mean(), NT//8)/8760                                      # assumption: mostly evening and overnight charging, about 30% managed
BASEG = lambda w: float(DR['base_load_growth']['value' if w in ('central', 'pjm') else w])


def demand(y, p, dc=None, factor=None, roof_gw=None):
    """Demand by zone and slice (MW), plus its parts in TWh. Vehicles, heat pumps and Weatherization come from the project's energy model, policy by policy."""
    w = p['demand']; dc = dc_zone(y, w) if dc is None else dc; dc25 = dc_zone(2025); c, d = NAT.loc[('cl_L', y)], NAT.loc[('decided_L', y)]; ev0 = NAT.loc[('cl_L', 2025), 'ev_twh']
    ev = (c.ev_twh+c.truck_twh) if not p['vehicles'] else (d.ev_twh+d.truck_twh); hp = c.heatpump_twh; nv, nh, nx = (NAT.loc[(k, y)] for k in ('no_vehicle_std', 'no_heat_std', 'no_wx')); cr = NAT.loc[('no_credits', y)]
    y1 = min(y+1, 2050); wxadd = max(NAT.loc[('decided_L', y1)].heatpump_twh-NAT.loc[('no_wx', y1)].heatpump_twh, 0) if y >= 2030 else 0.     # Weatherization's heat pumps a year earlier than the project's model has them (DEC-2026-12-22-18)
    if p['heat']: hp = nx.heatpump_twh
    if p['wx']: hp += wxadd
    base = (E25-dc25)*(1+BASEG(w))**(y-2025)*(1. if factor is None else factor); roof = np.zeros((NZ, NT)); add = A['roof_gw']*(y-2025) if roof_gw is None else roof_gw   # GW of new rooftop solar; the simulation passes its own
    for z in range(NZ): roof[z] = add*1e3*ROOFZ[z]*CF['solar'][z_col('solar', z, 0)]*.68
    L = base[:, None]*S_['load']/8760+dc[:, None]/8760+(ev-ev0)*1.05e6*_rs[:, None]*EV_S[None]+hp*1.05e6*HP_Z[:, None]*HP_S-roof
    return L, dict(base=base.sum()/1e6, dc=dc.sum()/1e6, ev=ev, hp=hp, roof=float((roof[:, :NR]@WT).sum()/1e6)), dc


def z_col(t, z, b):
    k = f'{ZS[z]}|{b}'
    if k in CC[t]: return CC[t][k]
    for q in (1, 2, 3):
        if f'{ZS[z]}|{q}' in CC[t]: return CC[t][f'{ZS[z]}|{q}']
    return None


# candidate wind and solar: cost steps, less the share of counties with bans or severe limits (Sabin Center, 2026)
_cn = pd.read_csv(DATA+'/county_zone.csv', dtype=str).groupby('r').size(); _si = pd.read_csv(DATA+'/research/siting_restrictions_by_state.csv').set_index('state').county_level_count; _nc = pd.Series({s: sum(_cn[z] for z in ZS if ST[z] == s) for s in set(ST.values())})
OPENS = {s: 1-min(.75, float(_si.get(s, 0))/_nc[s]) for s in _nc.index}
BINS = pd.concat([pd.read_csv(DATA+f'/vre_bins_{t}.csv') for t in ('wind', 'solar', 'offwind')], ignore_index=True); BINS['z'] = BINS.zone.map(ZI); BINS['col'] = [CC[t][f'{z}|{b}'] for t, z, b in zip(BINS.tech, BINS.zone, BINS.bin)]
BINS['pot'] = BINS.gw_potential*1e3*[OPENS[ST[z]] if t != 'offwind' else 1 for t, z in zip(BINS.tech, BINS.zone)]
for t in ('wind', 'solar'):   # existing plants have used the best sites first
    for z in range(NZ):
        u = VRE0[t][z]
        for i in BINS.index[(BINS.tech == t) & (BINS.z == z)]: q = min(u, BINS.pot[i]*.8); BINS.loc[i, 'pot'] -= q; u -= q
# coal units
COAL = pd.read_csv(DATA+'/coal_units.csv'); COAL = COAL[~COAL.Status.str.startswith('(OS)') & ~COAL.sector.isin(['Industrial CHP', 'Commercial CHP', 'Industrial Non-CHP', 'Commercial Non-CHP'])].reset_index(drop=True); COAL['z'] = COAL.zone.map(ZI)
COAL['kind'] = np.where(COAL.owner.isin(['Independent power producer', 'Industrial', 'Commercial']) | COAL.sector.str.startswith('IPP'), 'merchant', np.where(COAL.owner.eq('Investor-owned utility'), 'iou', 'public'))
_sw = pd.read_csv(DATA+'/gas_switch.csv', dtype={'gid': str}).set_index(['pid', 'gid']); _sw = _sw.loc[list(zip(COAL.pid, COAL.gid.astype(str)))]; COAL['pipe'] = _sw.pipe_usd22_kw.values; COAL['can_switch'] = _sw.can_switch.values.astype(bool) & (COAL.mw.values > 25)
# new plants run a little below the 2035-design profiles
for _t0, _d0 in (('wind', A['new_wind_derate']), ('solar', A['new_solar_derate']), ('offwind', .92)):
    for _n0, _i0 in CC[_t0].items():
        if not _n0.endswith('|0'): CF[_t0][_i0] = CF[_t0][_i0]*_d0
CG = {}; CZ = sorted(COAL.z.unique())
for _z, _q in COAL.assign(mc=COAL.hr*COAL.fuel_usd).sort_values('mc').groupby('z'):
    _g = quant_groups(_q, 'mc', 2) if len(_q) > 1 else np.zeros(len(_q), int)
    for _i in np.unique(_g): CG[(_z, int(_i))] = _q.index[_g == _i].tolist()
# states with clean or renewable standards (ReEDS), changed for 2025-26 laws (research/state_clean_laws_changes.csv)
RPS = pd.read_csv(REEDS+'/state_policies/rps_fraction.csv').pivot_table(index='t', columns='st', values='rps_all').ffill(); CESS = pd.read_csv(REEDS+'/state_policies/ces_fraction.csv'); CESS.columns = ['t', 'st', 'v']; CESS = CESS.pivot_table(index='t', columns='st', values='v').ffill()
RGRP = {r: ('WECC' if r in ('CAISO', 'NorthernGrid', 'WestConnect') else 'East' if r in ('MISO', 'SPP', 'PJM') else r) for r in REG}


def state_req(y):
    a = np.array([0 if ST[z] == 'AZ' else RPS.loc[min(y, RPS.index.max())].get(ST[z], 0) for z in ZS]); b = np.array([0 if ST[z] == 'NC' else CESS.loc[min(y, CESS.index.max())].get(ST[z], 0) if ST[z] in CESS.columns else 0 for z in ZS])
    return np.nan_to_num(a), np.maximum(np.nan_to_num(b), np.nan_to_num(a))
