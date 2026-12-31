"""How much of what EIA lists as planned opens on time? EIA-860M's November lists of 2021 to 2024 against what had opened by its November 2026 list. One year ahead, solar usually falls short; two years ahead, more opens than was listed,
because developers report late. Openings in 2026 are left out: the year isn't over. Writes data/list_record.csv.
  python3 -I etl/x4_list_record.py FOLDER_WITH_OLD_LISTS NOVEMBER_2026_LIST      # https://www.eia.gov/electricity/data/eia860m/ (archive/xls/november_generatorYYYY.xlsx)"""
import os, sys, pandas as pd
T = {'Solar Photovoltaic': 'solar', 'Onshore Wind Turbine': 'wind', 'Batteries': 'battery'}


def read(f, sheet, year):
    d = pd.read_excel(f, sheet_name=sheet, header=2, engine='calamine'); d.columns = [c.strip() for c in d.columns]; d = d[d.Technology.isin(T)]
    return pd.to_numeric(d['Nameplate Capacity (MW)'], errors='coerce').groupby([d.Technology.map(T), pd.to_numeric(d[year], errors='coerce')]).sum()/1e3


if __name__ == '__main__':
    op = read(sys.argv[2], 'Operating', 'Operating Year'); out = []
    for v in (2021, 2022, 2023, 2024):
        p = read(f'{sys.argv[1]}/november_generator{v}.xlsx', 'Planned', 'Planned Operation Year')
        out += [dict(list_year=v, years_ahead=k, tech=t, listed_gw=round(p[(t, v+k)], 2), opened_gw=round(op[(t, v+k)], 2), ratio=round(op[(t, v+k)]/p[(t, v+k)], 3)) for k in (1, 2) for t in ('solar', 'wind', 'battery') if v+k < 2026]
    d = pd.DataFrame(out); d.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'list_record.csv'), index=False); print(d.groupby(['years_ahead', 'tech']).ratio.agg(['mean', 'min', 'max']).round(2))
