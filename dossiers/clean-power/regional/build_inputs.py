"""Builds the inputs for regional_check.py (fleet.csv and profiles.npz) from downloaded EIA files.
Role: one-off data step for regional_check.py. Usage: python build_inputs.py <folder with the EIA files> <output folder>
Needs pandas and openpyxl (not in the project's standard-library checks; nothing else imports this file)."""
import sys, numpy as np, pandas as pd
D, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
NWP = 'AVA AVRN BPAT CHPD DOPD GCPD GRID PACW PGE PSEI SCL TPWR'.split()      # Washington and Oregon
MTN = 'GWA IPCO NWMT WWA PACE NEVP PSCO WACM WAUW'.split()                    # the rest of EIA's Northwest region
OWN = dict([(b, 'NWP') for b in NWP] + [(b, 'MTN') for b in MTN])
REG = ['CAL', 'NWP', 'MTN', 'SW', 'TEX', 'CENT', 'MIDW', 'MIDA', 'NY', 'NE', 'CAR', 'SE', 'TEN', 'FLA']
STEP = 3
def num(s): return pd.to_numeric(s.astype(str).str.replace(',', ''), errors='coerce')

def balance(files):
    df = pd.concat([pd.read_csv(D + f, low_memory=False) for f in files])
    df['r'] = df['Balancing Authority'].map(OWN).fillna(df['Region'])
    df['t'] = pd.to_datetime(df['UTC Time at End of Hour'])
    pick = lambda name: next(c for c in df.columns if c.startswith(name) and c.endswith('(Adjusted)'))
    cols = {'demand': [pick('Demand (MW)')], 'forecast': ['Demand Forecast (MW)'], 'nuclear': [pick('Net Generation (MW) from Nuclear')],
            'hydro': [pick('Net Generation (MW) from Hydro')], 'solar': [c for c in df.columns if 'from Solar' in c and c.endswith('(Adjusted)')],
            'wind': [c for c in df.columns if 'from Wind' in c and c.endswith('(Adjusted)')],
            'other': [c for c in df.columns if ('Other Fuel' in c or 'Geothermal' in c) and c.endswith('(Adjusted)')]}
    out = pd.DataFrame({'r': df.r, 't': df.t})
    for k, cs in cols.items(): out[k] = sum(num(df[c]).fillna(0) for c in cs)
    # EIA-930 has isolated zero or tiny readings; mark a region-hour with demand below 40% of its median as missing and interpolate
    g = out.groupby(['r', 't']).sum().reset_index()
    w = {k: g.pivot(index='t', columns='r', values=k)[REG] for k in cols}
    bad = w['demand'] < 0.4 * w['demand'].median()
    for k in w:
        x = w[k].mask(bad) if k != 'forecast' else w[k].replace(0, np.nan)
        w[k] = x.interpolate(limit_direction='both').clip(lower=0)
    print(files[0], 'region-hours patched:', int(bad.sum().sum()))
    return w

def fleet():
    x = pd.ExcelFile(D + 'november_generator2026.xlsx')
    op, pl = (pd.read_excel(x, s, header=2) for s in ('Operating', 'Planned'))
    eia = pd.read_csv(D + 'EIA930_BALANCE_2025_Jul_Dec.csv', usecols=['Balancing Authority', 'Region']).drop_duplicates().set_index('Balancing Authority')['Region'].to_dict()
    eia.update(OWN)
    for d in (op, pl):
        d['r'], d['mw'] = d['Balancing Authority Code'].map(eia), num(d['Net Summer Capacity (MW)']).fillna(0)
    re = pd.read_excel(x, 'Retired', header=2)
    re['r'], re['mw'] = re['Balancing Authority Code'].map(eia), num(re['Net Summer Capacity (MW)']).fillna(0)
    return op[op.r.notna()], pl[pl.r.notna()], re[re.r.notna()]

def installed(op, tech, when):
    s = op[op.Technology.isin(tech)]
    on = pd.to_datetime(dict(year=s['Operating Year'], month=s['Operating Month'].clip(1, 12), day=15), errors='coerce')
    return np.array([[s.mw[(s.r == r) & (on <= m)].sum() for r in REG] for m in when])

SOL, WND, OFF = ['Solar Photovoltaic', 'Solar Thermal with Energy Storage', 'Solar Thermal without Energy Storage'], ['Onshore Wind Turbine'], ['Offshore Wind Turbine']
def cf(w, op, key, tech):
    mon = w[key].index.to_period('M').to_timestamp()
    u = sorted(set(mon)); cap = dict(zip(u, installed(op, tech, u)))
    C = np.array([cap[m] for m in mon])
    return pd.DataFrame(np.where(C > 150, w[key].values / np.maximum(C, 1), np.nan), index=w[key].index, columns=REG).clip(0, 1)

def blocks(df, start, weeks=1):
    a = df.loc[start:start + pd.Timedelta(hours=168 * weeks - 1)].values
    return a.reshape(len(a) // STEP, STEP, -1).mean(1)

op, pl, ret = fleet()
def in2025(tech):
    """Average capacity in service over 2025, for the backcast: plants opened by each month, plus those since retired that were still running."""
    ms = pd.date_range('2025-01-01', periods=12, freq='MS') + pd.Timedelta(days=14)
    q = ret[ret.Technology.isin(tech)]; day = lambda a: pd.to_datetime(dict(year=num(q[a + ' Year']), month=num(q[a + ' Month']).clip(1, 12), day=15), errors='coerce')
    on, off = day('Operating'), day('Retirement')
    gone = np.array([[q.mw[(q.r == r) & (on <= m) & (off > m)].sum() for r in REG] for m in ms])
    return (installed(op, tech, ms) + gone).mean(0)
y25 = balance(['EIA930_BALANCE_2025_Jan_Jun.csv', 'EIA930_BALANCE_2025_Jul_Dec.csv'])
y21, y22 = balance(['EIA930_BALANCE_2021_Jan_Jun.csv']), balance(['EIA930_BALANCE_2022_Jul_Dec.csv'])
store = {}
def add(tag, w, start, weeks):
    s, v = cf(w, op, 'solar', SOL), cf(w, op, 'wind', WND)
    dem = w['demand'].copy()
    if tag != 'y2025': dem['TEX'] = np.maximum(dem['TEX'], w['forecast']['TEX'])     # served load understates demand in Uri
    for k, d in (('demand', dem), ('nuclear', w['nuclear']), ('hydro', w['hydro']), ('other', w['other']), ('solar', s), ('wind', v)):
        store[f'{tag}_{k}'] = blocks(d, start, weeks)
add('y2025', y25, pd.Timestamp('2025-01-06 06:00'), 51)
add('uri', y21, pd.Timestamp('2021-02-12 06:00'), 1)          # Winter Storm Uri
add('heat', y22, pd.Timestamp('2022-09-02 06:00'), 1)         # the September 2022 Western heat wave
add('elliott', y22, pd.Timestamp('2022-12-20 06:00'), 1)      # Winter Storm Elliott
avg = {'2025': y25['demand'].mean().values, '2021': y21['demand'].mean().values, '2022': y22['demand'].mean().values}
G = lambda t: np.array([op.mw[(op.r == r) & op.Technology.isin(t)].sum() for r in REG])
P = lambda t: np.array([pl.mw[(pl.r == r) & pl.Technology.isin(t) & pl.Status.str.contains(r'\((?:U|V|TS)\)', regex=True)].sum() for r in REG])
cc = ['Natural Gas Fired Combined Cycle']
ct = ['Natural Gas Fired Combustion Turbine', 'Natural Gas Steam Turbine', 'Natural Gas Internal Combustion Engine', 'Petroleum Liquids', 'Natural Gas with Compressed Air Storage', 'Other Natural Gas']
COAL = ['Conventional Steam Coal', 'Coal Integrated Gasification Combined Cycle', 'Petroleum Coke']
fl = pd.DataFrame({'region': REG, 'solar': G(SOL), 'wind': G(WND), 'offshore': G(OFF), 'battery': G(['Batteries']), 'pumped': G(['Hydroelectric Pumped Storage']), 'gas_cc': G(cc), 'gas_peak': G(ct),
                   'coal': G(COAL), 'nuclear': G(['Nuclear']), 'hydro': G(['Conventional Hydroelectric']),
                   'uc_solar': P(SOL), 'uc_wind': P(WND), 'uc_offshore': P(OFF), 'uc_battery': P(['Batteries']), 'uc_gas_cc': P(cc), 'uc_gas_peak': P(ct),
                   **{'y25_' + k: in2025(t) for k, t in dict(solar=SOL, wind=WND, offshore=OFF, battery=['Batteries'], pumped=['Hydroelectric Pumped Storage'], gas_cc=cc, gas_peak=ct, coal=COAL).items()},
                   'avg_demand_2025': avg['2025'], 'avg_demand_2021h1': avg['2021'], 'avg_demand_2022h2': avg['2022'],
                   'avg_demand_2025h1': y25['demand'].loc[:'2025-06-30'].mean().values, 'avg_demand_2025h2': y25['demand'].loc['2025-07-01':].mean().values}).round(0)
fl.to_csv(OUT + 'fleet.csv', index=False)
np.savez_compressed(OUT + 'profiles.npz', **{k: v.astype('float32') for k, v in store.items()})
print(fl.set_index('region').T.to_string())
print('2025 capacity factors', {k: dict(zip(REG, np.round(store['y2025_' + k].mean(0), 3))) for k in ('solar', 'wind')})
print({k: int(np.isnan(v).sum()) for k, v in store.items() if np.isnan(v).any()})
