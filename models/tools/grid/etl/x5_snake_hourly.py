"""The four lower Snake River dams' real output, and Northwest hydropower and imports in January 2024. Writes data/snake_dams.csv for gridsim/dams.py. Downloads go to GRID_RAW/lsr.
Sources: U.S. Army Corps of Engineers, Dataquery (hourly power at Lower Granite, Little Goose, Lower Monumental and Ice Harbor, 2001 to 2026); EIA state electricity data (monthly) and EIA-930 (hourly, January to June 2024).
The hourly record adds up to EIA's yearly totals within 4% (6.05 million MWh against 6.04 in 2025; 10.64 against 10.28 in 2017).
  python3 etl/x5_snake_hourly.py          # about 5 minutes the first time"""
import calendar, concurrent.futures as cf, json, os, urllib.parse, urllib.request, numpy as np, pandas as pd
from common import *
O = RAW+'/lsr'; os.makedirs(O, exist_ok=True); CORPS = 'https://www.nwd-wc.usace.army.mil/dd/common/web_service/webexec/getjson?'; ST_M = 'https://www.eia.gov/electricity/data/state/generation_monthly.xlsx'; G930 = 'https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_{}_2024_Jan_Jun.csv'
AREAS = ['AVA', 'BPAT', 'CHPD', 'DOPD', 'GCPD', 'PACW', 'PGE', 'PSEI', 'SCL', 'TPWR', 'AVRN', 'GRID', 'IPCO', 'NWMT', 'GWA', 'WWA']      # the balancing areas of Washington, Oregon, Idaho and Montana; PacifiCorp's eastern part of Idaho is left out


def corps(a):
    y, h = a; s, e = (f'01/01/{y} 00:00', f'06/30/{y} 23:00') if h == 0 else (f'07/01/{y} 00:00', f'12/31/{y} 23:00'); q = urllib.parse.urlencode(dict(query=json.dumps([f'{d}.Power.Total.1Hour.1Hour.CBT-RAW' for d in ('LWG', 'LGS', 'LMN', 'IHR')]), startdate=s, enddate=e, timezone='PST'))
    for k in range(3):
        try: d = json.load(urllib.request.urlopen(CORPS+q, timeout=120)); break
        except Exception:
            if k == 2: raise
    return pd.DataFrame({n: pd.Series({r[0]: r[1] for t in v['timeseries'].values() for r in t.get('values', [])}, dtype=float) for n, v in d.items()})


def get(u, f):
    if not os.path.exists(f'{O}/{f}'): urllib.request.urlretrieve(u, f'{O}/{f}')
    return f'{O}/{f}'


def main():
    f = O+'/hourly.pkl'
    if not os.path.exists(f):
        with cf.ThreadPoolExecutor(3) as p: d = pd.concat(list(p.map(corps, [(y, h) for y in range(2001, 2027) for h in (0, 1)])))
        d.index = pd.to_datetime(d.index); d[~d.index.duplicated()].sort_index().to_pickle(f)
    d = pd.read_pickle(f); four = d.where((d >= -5) & (d < 1000)).sum(axis=1, min_count=4); four.to_pickle(O+'/four.pkl'); R = []
    x = pd.ExcelFile(get(ST_M, 'gen_state.xlsx'), engine='calamine'); t = x.parse('2024_Final', header=None); h = next(i for i in range(8) if str(t.iloc[i, 0]).strip().upper() == 'YEAR'); t.columns = [str(c).strip().upper() for c in t.iloc[h]]; t = t.iloc[h+1:, :6]; t.columns = ['y', 'm', 'st', 'type', 'src', 'mwh']
    t = t[t.src.astype(str).str.contains('Hydroelectric') & t.type.astype(str).str.contains('Total Electric Power Industry') & (t.m.astype(str) == '1')].set_index('st').mwh.astype(float)
    for z in ('WA', 'OR', 'ID', 'MT'): R.append((f'hydro_jan2024_{z}', t[z]/744, 'average MW', ST_M, 'Hydropower, January 2024'))
    when = lambda q: pd.to_datetime(q['UTC Time at End of Hour'], format='%m/%d/%Y %I:%M:%S %p')-pd.Timedelta(hours=8); num = lambda c: pd.to_numeric(c, errors='coerce')
    b = pd.read_csv(get(G930.format('BALANCE'), 'b24.csv'), low_memory=False, thousands=','); b = b[b['Balancing Authority'].isin(AREAS)]; c = next(c for c in b.columns if c.startswith('Net Generation (MW) from Hydro') and 'Adjusted' in c); hy = num(b[c]).groupby(when(b)).sum()['2024-01-01':'2024-01-31 23:00']
    i = pd.read_csv(get(G930.format('INTERCHANGE'), 'i24.csv'), low_memory=False, thousands=','); i = i[i['Balancing Authority'].isin(AREAS) & ~i['Directly Interconnected Balancing Authority'].isin(AREAS)]; imp = -num(i['Interchange (MW)']).groupby(when(i)).sum(); s = slice('2024-01-12', '2024-01-16 23:00')
    P = 'https://www.eia.gov/electricity/gridmonitor/'; C = 'https://www.nwd-wc.usace.army.mil/dd/common/dataquery/www/'
    R += [('hydro_peak_jan2024', hy.max(), 'MW', P, 'Highest hour of Northwest hydropower, January 2024 (EIA-930, 16 balancing areas)'), ('imports_jan2024_avg', imp[s].mean(), 'average MW', P, 'Net imports to those areas, January 12-16, 2024'), ('imports_jan2024_max', imp[s].max(), 'MW', P, 'Highest hour of net imports, January 12-16, 2024'), ('dams_jan2024_avg', four[s].mean(), 'average MW', C, 'Four dams together, January 12-16, 2024'), ('dams_jan2024_max', four[s].max(), 'MW', C, 'Highest hour, January 12-16, 2024')]
    m = four['2015':'2025']; R += [(f'dams_month_{k}', v, 'average MW', C, f'Four dams together, month {k}, average of 2015 to 2025') for k, v in m.groupby(m.index.month).mean().items()]
    pd.DataFrame(R, columns=['key', 'value', 'unit', 'source', 'note']).assign(value=lambda q: q.value.round().astype(int)).to_csv(DATA+'/snake_dams.csv', index=False)


if __name__ == '__main__': main()
