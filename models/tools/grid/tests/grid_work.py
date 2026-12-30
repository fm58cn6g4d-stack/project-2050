"""How much more is spent on transmission when more plants open? A check on the middle reading in gridsim/drivers.py. Spending: investor-owned utilities and stand-alone transmission companies, nominal (Edison Electric Institute,
Historical and Projected Transmission Investment: 2019 and 2020 Financial Reviews for 2014-2017, January 2026 chart for 2018-2024), brought to 2024 dollars with consumer prices (BLS, CPI-U yearly averages).
Plants opened: EIA-860M, November 2026, a battery counted as half. It shows how two series moved together over ten years, not what caused what. Needs GRID_RAW.
  PYTHONPATH=. python3 tests/grid_work.py"""
import numpy as np, pandas as pd
from gridsim.base import RAW
BN = {2014: 19.7, 2015: 20.6, 2016: 20.7, 2017: 21.9, 2018: 22.2, 2019: 23.7, 2020: 24.7, 2021: 25.1, 2022: 27.1, 2023: 30.0, 2024: 32.6}
CPI = {2014: 236.736, 2015: 237.017, 2016: 240.007, 2017: 245.120, 2018: 251.107, 2019: 255.657, 2020: 258.811, 2021: 270.970, 2022: 292.655, 2023: 304.702, 2024: 313.689}
f = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = f[f.sheet == 'Operating']; gw = (f.mw*np.where(f.tech.eq('battery'), .5, 1)).groupby(f.y0).sum()/1e3
real = {y: v*CPI[2024]/CPI[y] for y, v in BN.items()}; a, b = [2014, 2015, 2016], [2022, 2023, 2024]; m = lambda d, ys: np.mean([d[y] for y in ys])
print('GW opened', {y: round(float(gw[y]), 1) for y in BN}); print('$ billion, 2024 dollars', {y: round(v, 1) for y, v in real.items()})
print('from 2014-16 to 2022-24: GW', round(m(gw, b)-m(gw, a), 1), ' $ billion', round(m(real, b)-m(real, a), 1), ' each', round((m(real, b)-m(real, a))/(m(gw, b)-m(gw, a)), 2)); x = np.array([gw[y] for y in BN]); print('straight line through all years:', round(float(np.polyfit(x, list(real.values()), 1)[0]), 2), 'of $1 billion a GW')
