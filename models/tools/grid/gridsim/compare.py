"""Sets the finished runs beside outside studies (data/results/outside.json), each with the likely reason for the gap.
  python3 -m gridsim.compare"""
import json
from .base import *
from . import world as w
from .runs import OUT
from .lines import INTER
D = {n: json.load(open(f'{OUT}/{n}.json')) for n in ('current', 'prebaaja', 'plan')}; M = LK.miles.values; F = LK.mw_fwd.values
tw = lambda n, y, m=slice(None): float(((np.array(D[n]['out'][str(y)]['linkcap'])-F)*M)[m].sum())/1e6; T0 = float((F*M).sum())/1e6; g = lambda n, y, *t: sum(sum(D[n]['out'][str(y)]['gen'][x]) for x in t); tot = lambda n, y: sum(sum(v) for v in D[n]['out'][str(y)]['gen'].values())
a = (T0+tw('current', 2040))/(T0+tw('prebaaja', 2040))-1; b = (tw('current', 2040, INTER)-tw('current', 2030, INTER))/10; bp = (tw('plan', 2040, INTER)-tw('plan', 2030, INTER))/10; c = (T0+tw('plan', 2050))/T0; cc = (T0+tw('current', 2050))/T0
sh = {k: g('current', 2050, *t)/tot('current', 2050)*100 for k, t in dict(gas=('gascc', 'gasct', 'gasst', 'gasccs'), wind=('wind', 'offwind'), solar=('solar',), coal=('coal', 'coalccs')).items()}; gr = (sum(D['current']['out']['2050']['load'])/w.E25.sum()*1e6-1)*100
R = [dict(n='RFF: the permitting law brings about 30% more transmission by 2041', v=f'{a*100:.0f}% more here, 2040', d='This model builds fewer lines from the law because it follows only lines between its 55 regions, holds building to the project’s yearly limit on line miles, and keeps many lines stalled over who pays. The project’s own calibration also lands at about 60% of RFF’s figure.'),
     dict(n='Rhodium: 1.9 to 2.6 TW-miles a year of new lines between regions with the law', v=f'{b:.1f} here; {bp:.1f} with the plan', d='A TW-mile is a thousand gigawatt-miles. Rhodium lets lines be built wherever they pay. Here each must clear planning, cost sharing and permits, and many stall.'),
     dict(n='DOE planning study: 2.1 to 2.6 times the 2020 grid by 2050', v=f'{c:.1f} times here with the plan, {cc:.1f} under today’s law', d='DOE’s study asks what would be cheapest with few limits. This one asks what could be built, one line at a time.'),
     dict(n='EIA Annual Energy Outlook 2026, 2050: about 40% gas, 20% wind, 20% solar', v=f"{sh['gas']:.0f}% gas, {sh['wind']:.0f}% wind, {sh['solar']:.0f}% solar here, today’s law", d=f"This model keeps more coal ({sh['coal']:.0f}% of power in 2050) and builds less gas, because gas plant costs here follow July 2026 quotes and turbines are scarce. EIA expects 25% to 50% more power use by 2050 across its cases; here it is {gr:.0f}% more.")]
pj = np.array(Z.transreg) == 'PJM'; short = max(sum(np.array(D['current']['out'][str(y)]['suns'], float)[pj]) for y in (2029, 2030))/1e3
R.append(dict(n='PJM’s auction, December 22, 2026: 16.3 GW short of its reserve target for 2029-30', v=f'{short:.0f} GW short in the storms here', d='PJM’s target holds a cushion above any one storm; this model holds 8% above demand in each test storm. So the two can both be true, but this model is likely too easy on the Mid-Atlantic in 2029-30.'))
json.dump(R, open(DATA+'/results/outside.json', 'w'), indent=1, ensure_ascii=False); [print(r['v'], '|', r['n']) for r in R]; print('TW-miles between zones today', round(T0, 1))
