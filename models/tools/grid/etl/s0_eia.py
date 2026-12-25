"""Downloads EIA's plant, output, hourly demand and gas price files (public domain) to GRID_RAW/eia, and saves monthly gas prices paid by power plants by state (ngp.pkl)."""
import os, subprocess, glob, concurrent.futures as cf, pandas as pd
from common import EIA
B = 'https://www.eia.gov/electricity/data'; G = 'https://www.eia.gov/electricity/gridmonitor/sixMonthFiles'; S = 'AL AZ AR CA CO CT DE FL GA ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY US'.split()
F = {'860m_nov.xlsx': B+'/eia860m/xls/november_generator2026.xlsx', '860_2025.zip': B+'/eia860/xls/eia8602025.zip', '923_2025.zip': B+'/eia923/xls/f923_2025.zip', '923_2024.zip': B+'/eia923/archive/xls/f923_2024.zip', '930_SUB_2025a.csv': G+'/EIA930_SUBREGION_2025_Jan_Jun.csv', '930_SUB_2025b.csv': G+'/EIA930_SUBREGION_2025_Jul_Dec.csv', '930_ref.xlsx': 'https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx'}
F.update({f'930_{t}_{s}.csv': f'{G}/EIA930_{t}_{s}.csv' for s in ('2025_Jan_Jun', '2025_Jul_Dec', '2021_Jan_Jun', '2022_Jul_Dec') for t in ('BALANCE', 'INTERCHANGE')}); F.update({f'ng/{s}.xls': f"https://www.eia.gov/dnav/ng/xls/NG_PRI_SUM_DCU_{'NUS' if s == 'US' else 'S'+s}_M.xls" for s in S})
if __name__ == '__main__':
    os.makedirs(EIA+'/ng', exist_ok=True)
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda q: subprocess.run(['curl', '-sfL', '--retry', '4', '-o', f'{EIA}/{q[0]}', q[1]]), [(k, v) for k, v in F.items() if not os.path.exists(f'{EIA}/{k}')]))
    for z, d in (('860_2025.zip', '860'), ('923_2025.zip', '923'), ('923_2024.zip', '923_24')): subprocess.run(['unzip', '-qo', f'{EIA}/{z}', '-d', f'{EIA}/{d}'])
    o = {}
    for f in sorted(glob.glob(EIA+'/ng/*.xls')):
        d = pd.read_excel(f, sheet_name='Data 1', header=2); c = [x for x in d.columns if 'Electric Power' in str(x)]
        if c: o[os.path.basename(f)[:2]] = pd.to_numeric(d.set_index(pd.to_datetime(d.iloc[:, 0]))[c[0]], errors='coerce')
    pd.DataFrame(o).to_pickle(EIA+'/ngp.pkl')
