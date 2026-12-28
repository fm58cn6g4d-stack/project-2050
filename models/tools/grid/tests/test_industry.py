"""Do the supply-chain rules (gridsim/industry.py) fit past booms? Prices come first and the rule must give the growth in output that followed.
  Wind, 2004-2012: sets the response for wind, so this one is a fit, not a test.
  Transformers, gas turbines and solar modules: does the response fitted to wind also explain them? It doesn't: it gives over twice the growth in transformers, far too much in gas turbines and too little in solar.
  So each chain's response is set from its own record, and only the shape of the rule is shared. These are fits, not proof that the rule predicts.
   python3 tests/test_industry.py   writes data/results/industry.json"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import DATA, A
from gridsim.industry import TAB, crf
v = lambda c, k: float(TAB[c].loc[k, 'value'])
# U.S. turbine prices, 2018 $/kW, read from the plotted orders in LBNL's 2018 report, figure 45 (industry_drivers.csv, H); about 40% of the rise over 2002 was scarcity (makers' pay and margins and the unexplained part; LBNL-5119E, table ES-1)
P = {2002: 845, 2003: 1115, 2004: 1130, 2005: 1400, 2006: 1435, 2007: 1500, 2008: 1700, 2009: 1730, 2010: 1530}; BASE, SCARCE = 800., .40; COST = 365*1.166      # factories, 2008 $ to 2018 $
ADD = {2003: 1.7, 2004: .4, 2005: 2.2, 2006: 2.6, 2007: 5.3, 2008: 8.4, 2009: 10.0, 2010: 4.8, 2011: 6.6, 2012: 13.3}      # GW built (EIA-860M)
q_ = lambda rent, cost, years: rent/crf(.12, years)/cost
two = lambda y: (ADD[y]+ADD[y-1])/2; actual = (two(2012)/two(2006))**(1/6)-1
growth = lambda r: np.mean([np.exp(r*np.log(max(q_(SCARCE*(P[y]-BASE), COST, 5), 1)))-1 for y in range(2004, 2011)]); fit = min(np.arange(.05, 1, .005), key=lambda r: abs(growth(r)-actual)); R = {}
R['wind'] = dict(kind='fit', years='2006-2012', growth_actual=round(actual, 3), growth_rule=round(float(growth(v('wind', 'response'))), 3), response_fitted=round(float(fit), 3), response_used=v('wind', 'response'))
say = lambda n, years, act, rent, cost, yrs, note: R.__setitem__(n, dict(kind='carried over from wind', years=years, growth_actual=round(act, 3), growth_with_wind_response=round(float(np.exp(fit*np.log(max(q_(rent, cost, yrs), 1)))-1), 3), growth_rule=round(float(np.exp(v(n, 'response')*np.log(max(q_(rent, cost, yrs), 1)))-1), 3), note=note))
say('equip', '2023-2026', ((1700+70+410+930)/1700)**(1/3)-1, .4*v('equip', 'price'), v('equip', 'capacity_cost'), 5, 'About 1,700 large units a year supplied (343 made here, a fifth of the total: DOE); announced additions 70, 410 and 930 units (Wood Mackenzie, September 2025)')
say('turbine', '2025-2030', (30/20)**(1/5)-1, A['turbine_premium_now']*1e3, v('turbine', 'capacity_cost'), 5, "GE Vernova's plan, 20 to 30 GW a year. Far slower than prices alone would give: makers remember 2002")
say('solar', '2022-2025', (71/8)**(1/3)-1, v('solar', 'credit'), v('solar', 'capacity_cost'), 10, 'U.S. module plants, about 8 to 71 GW a year, drawn by the factory credit rather than by prices')
json.dump(R, open(DATA+'/results/industry.json', 'w'), indent=1)
for k, r in R.items(): print(k, r)
