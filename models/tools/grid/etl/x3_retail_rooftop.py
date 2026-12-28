"""Average retail power price and small-scale solar by state, 2025 (EIA-861M sales and revenue; EIA-861M small-scale solar). Writes data/retail_rooftop.csv.
  python3 etl/x3_retail_rooftop.py   (needs the two EIA workbooks in $GRID_RAW/eia)"""
import os, pandas as pd
RAW = os.environ['GRID_RAW']+'/eia/'; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_excel(RAW+'x_xls_sales_revenue.xlsx', sheet_name='Monthly-States', header=None, skiprows=3); d = d[d[0] == 2025]; g = d.groupby(2)[[20, 21]].sum(); r = (g[20]/g[21]*1e3).rename('retail_usd_mwh').astype(float).round(1)
s = pd.read_excel(RAW+'x_xls_small_scale_solar_2025.xlsx', sheet_name='Current Month', header=None, skiprows=3); s = s[s[2].astype(str).str.len() == 2].set_index(2); o = pd.concat([r, s[7].astype(float).round(1).rename('rooftop_mw_2025')], axis=1); o.index.name = 'state'; o = o[o.retail_usd_mwh.notna()]; o.to_csv(HERE+'/data/retail_rooftop.csv'); print(o.describe())
