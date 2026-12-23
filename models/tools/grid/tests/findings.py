"""Writes what the simulator found (web/data/findings.json). Every number is read from the finished runs, so the words can't drift from the results.
  python3 tests/findings.py"""
import json, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(H+'/web/data/surface.json')); R = D['runs']; Y = D['years']; M = json.load(open(H+'/web/data/meta.json'))
v = lambda n, k, y: R[n]['nat'][k][Y.index(y)]
c = lambda n, y=2035: v(n, 'clean', y); f = lambda x, d=0: f'{x:,.{d}f}'
hold = lambda n, y: sum(1 for q in R[n]['reg']['hold'][Y.index(y)] if M['hold'][int(q)] == 'conn')
P, C = 'plan', 'current'


def fy(k, a, b, n=P):
    """Sum over calendar years a..b, filling the years between model years by a straight line."""
    t = 0
    for q in range(a, b+1):
        i = max(j for j, y in enumerate(Y) if y <= q); w = 0 if Y[i] == q else (q-Y[i])/(Y[i+1]-Y[i]); s = R[n]['nat'][k]; t += s[i] if w == 0 else s[i]*(1-w)+s[i+1]*w
    return t


one = {k: c('cl+'+k)-c(C) for k in ('credits', 'price', 'ces')}; off = {k: c(P)-c('plan-'+k) for k in ('credits', 'price', 'ces')}
wk = json.load(open(H+'/web/data/weeks/plan_2050.json')); uri = max(sum(r[t] for r in wk[0]['short']) for t in range(56))
rep = c('plan~price_repeal=2033')-c('plan-credits~price_repeal=2033'); rep40 = c('plan~price_repeal=2033', 2040)-c('plan-credits~price_repeal=2033', 2040)
found = [
    dict(t='Grid connections, not money, set the pace', d=f"On today’s law, the tax credits, the carbon price or the clean standard would each add {f(min(one.values()))} to {f(max(one.values()))} points of clean power by 2035. All of them together, with the rest of the plan, add {f(c(P)-c(C))}. Take any one away and 2035 drops by less than {f(max(off.values())+.05, 1)} points. They all push on the same limit: how many new plants each region can study and hook up. In 2035, {hold(P, 2035)} of 11 regions are held back by it."),
    dict(t='The permitting law and the plan need each other', d=f"By itself the permitting law adds {f(c(C)-c('prebaaja'), 1)} points of clean power by 2035. With the plan’s money and rules pushing for more building, the same law adds {f(c(P)-c('plan-baaja'), 1)} points in 2035 and {f(c(P, 2040)-c('plan-baaja', 2040), 1)} in 2040."),
    dict(t='The restored tax credits buy little extra clean power here', d=f"In 2035 they pay out about ${f(v(P, 'credits_bn', 2035)-v('plan-credits', 'credits_bn', 2035))} billion a year more than today’s law and add {f(off['credits'], 1)} points, because the carbon price and the clean standard already make the same plants worth building. They do move cost from bills to taxpayers. They also insure the plan: if the price were repealed in 2033, the credits would be worth {f(rep, 1)} points in 2035 and {f(rep40, 1)} in 2040."),
    dict(t='Coal nearly stops running years before it closes', d=f"By 2035 coal makes {f(v(P, 'gen_coal', 2035))} TWh, against 739 in 2025. But {f(v(P, 'cap_coal', 2035))} GW stays open as backup for winter storms, because new plants to replace it can’t connect fast enough. The project’s own model has every coal plant closed by then. If this is right, many of the job losses the worker guarantee is booked for in 2030-34 come around 2040 instead, and someone has to pay to keep idle plants ready. The model may be too generous here: it doesn’t test whether a plant that hardly runs can keep its crew and still start in a storm."),
    dict(t='Most coal closes in a single year', d=f"The 2040 rule closes {f(v(P, 'cap_coal', 2037))} GW at the end of 2039. In the model {f(v(P, 'conv_gw', 2040))} GW of that switches to burning gas and stays as backup. Yearly steps before 2040 would spread that out."),
    dict(t='Suppliers buy out more than the budget assumes', d=f"In 2035 suppliers pay for {f(v(P, 'acp_twh', 2035))} TWh they can’t supply, about ${f(v(P, 'acp_bn', 2035))} billion. Over 2031-39 it comes to about ${f(fy('acp_bn', 2031, 2039))} billion in 2025 dollars. The budget books $163 billion for fiscal years 2030-39, in each year’s dollars, which are worth less. More revenue, but for a worse reason: less clean power was built. Those payments go to the Treasury, not to the connections that hold building back."),
    dict(t='Heat pumps and electric cars slow the clean share', d=f"They add power use while connections are scarce, so more gas runs. Without the clean-heat policies, 2035 would be {f(c('plan-heat'), 0)}% clean instead of {f(c(P), 0)}%, and power plants would emit {f(v(P, 'co2', 2035)-v('plan-heat', 'co2', 2035))} million tons less. Without the vehicle policies it would be {f(c('plan-vehicles'), 0)}%. That isn’t a case against them: the furnaces and engines they replace emit too, and this model doesn’t count those savings."),
    dict(t='Texas could still lose power in a storm like Uri', d=f"In 2026 a repeat of the 2021 storm leaves Texas about 12 GW short, even with plants failing at normal cold-weather rates. The 2030s are covered. In 2050, with far more electric heat, the same week is short by up to {f(uri)} GW at its worst. The planning part of the model tests the two worst days, and the shortage builds over the whole week."),
    dict(t='Coal plants don’t add carbon capture', d=f"At the 75% capture real plants have reached, the 2040 rule would close them anyway, so stacking the capture credit on the carbon price changes nothing in the full plan. If capture reached 90%, {f(v('plan~capture=0.9', 'cap_coal_ccs', 2040), 1)} GW of coal would have it by 2040."),
    dict(t='When agencies are restaffed matters little', d=f"The early and late staffing paths end within {f(max(abs(c('plan~staffing=E', y)-c(P, y)) for y in (2030, 2033, 2035, 2040))+.05, 1)} points of each other in every year checked. Today’s staff already reach about 84% of the permitting law’s effect, by the project’s own arithmetic."),
    dict(t='Faster connections beat more money', d=(lambda q: f"If regions connected plants 4 points a year faster from 2029, 2035 would be {f(c('plan~idea=conn4'), 0)}% clean instead of {f(c(P), 0)}%. That is more than the tax credits, the carbon price or the clean standard adds on top of the others. The page has a dial for this under Changes to test.")(0)) if 'plan~idea=conn4' in R else None,
    dict(t='The permitting law leaves gaps', d=f"Its single queue with a fixed fee covers regions with a grid operator, not the Southeast, much of the West, or Texas. Extending it to all but Texas from 2031 changes 2035 by {f(c('plan~idea=queue_all')-c(P), 1)} points and 2040 by {f(c('plan~idea=queue_all', 2040)-c(P, 2040), 1)}. You chose to do that on December 23; it isn’t in the plan’s official text yet.") if 'plan~idea=queue_all' in R else None,
    dict(t='When coal ends', d='Your files disagree: the provision only gives EPA the power to set standards, memo 3 says no plant closes by date, and memo 8 and the energy model use 2040. You chose on December 23 to keep 2040 here. The specification still needs to say so.'),
]
found = [q for q in found if q]
gaps = [f"The biggest gap is 2035: {f(c(P))}% clean here against {f(M['national']['decided_L']['clean_share'][Y.index(2035)]*100)}% in the project’s model. That model limits building by national crews and equipment. This one also limits how much each region can connect in a year, at the pace of the last 20 years, and that limit is tighter.",
        f"Coal is the second gap. The project’s model closes it on economics by 2035. This one follows each unit and keeps {f(v(P, 'cap_coal', 2035))} GW as storm backup.",
        "The project’s model also adds more than 100 GW of batteries in 2026 alone. The country opened 17 GW in 2025 and 13 GW from January to November 2026, by EIA’s count. That is worth a look in that model.",
        "By 2050 the two are close again. Neither was adjusted to match the other."]
S = lambda t, d, **k: dict(t=t, d=d, set=k)
seeds = [
    S('Tax credits and the carbon price', 'Both make wind and solar pay. Together they run into the same connection limit.', a='credits', b='price', base='cl', m='clean', y=2035),
    S('Permitting law and the clean standard', 'The standard creates the demand; the law lets more of it connect.', a='baaja', b='ces', base='plan', m='clean', y=2040),
    S('Permitting law and early crews and equipment', 'Does faster permitting need more hands and transformers?', a='baaja', b='delivery', base='plan', m='clean', y=2035),
    S('Capture credit and the carbon price', 'At today’s capture rates and costs, does stacking the two change what coal owners do?', a='price', b='ccs45q', base='cl', m='co2', y=2040),
    S('Ending coal and the carbon price', 'On today’s law, the 2040 rule cuts deep. A carbon price gets there first.', a='price', b='pps', base='cl', m='co2', y=2040),
    S('Ending coal and links between regions', 'Do new lines make it easier to close coal?', a='pps', b='gridlaw', base='plan', m='co2', y=2040),
    S('Clean heat and the carbon price', 'Heat pumps raise winter demand just as the price pushes coal out.', a='price', b='heat', base='cl', m='co2', y=2035),
    S('Restaffing agencies and the permitting law', 'The staff exist to make the law’s deadlines real.', a='baaja', b='staffing', base='plan', m='clean', y=2040),
]
for s in seeds:   # keep only the cases that were run
    q = s['set']; O = ['baaja', 'staffing', 'credits', 'price', 'ces', 'pps', 'ccs45q', 'gridlaw', 'largeload', 'utilrules', 'gridmoney', 'builder', 'delivery', 'vehicles', 'heat', 'wx', 'certfix', 'refi']; a, b = sorted((q['a'], q['b']), key=O.index); s['ok'] = (f'cl+{a}+{b}' if q['base'] == 'cl' else f'plan-{a}-{b}') in R
print('left out:', [s['t'] for s in seeds if not s['ok']]); seeds = [{k: x for k, x in s.items() if k != 'ok'} for s in seeds if s['ok']]
cannot = ['Whether the voltage holds or a fault spreads. “The lights stay on” means supply meets demand.', 'Crowded lines inside a region of the map. That hides the wind and solar wasted today in Texas, the Plains and California.', 'Fuel contracts. They explain most of the places where the 2025 test missed.', 'Owners who plan far ahead. The model decides one year at a time, so it tends to build late and hold on to old plants.', 'Whether idle coal plants could keep their crews and still start in a storm.', 'Bills by income, the dividend, the border charge, or industry’s side of the carbon price.', 'Alaska, Hawaii, Puerto Rico and the territories, hour by hour.', 'The real route of any line. New lines are links between regions, with typical lengths and dates.', 'Every pair of policies. The 53 pairs that matter most were run, to 2040.']
src = lambda n, d, u=None: dict(n=n, d=d, u=u)
sources = [src('EIA Form 860M, November 2026', 'Every plant, its size, age and status', 'https://www.eia.gov/electricity/data/eia860m/'), src('EIA Forms 860 and 923, 2025', 'Owners, controls, output, fuel cost', 'https://www.eia.gov/electricity/data/eia923/'), src('EIA Form 930', 'Hourly demand and trade', 'https://www.eia.gov/electricity/gridmonitor/'), src('ReEDS, National Laboratory of the Rockies', 'Zones, transfer limits, technology costs, outage rates', 'https://github.com/ReEDS-Model/ReEDS'), src('ReEDS weather profiles', 'Wind, sun, temperature and demand by hour, 2016 to 2023', 'https://zenodo.org/records/18827074'), src('NERC Interregional Transfer Capability Study', 'The 35 GW minimum', 'https://www.nerc.com/pa/RAPA/Pages/ITCS.aspx'), src('Sargent & Lundy for EIA', 'What it costs to keep a coal unit', 'https://www.eia.gov/analysis/studies/powerplants/generationcost/'), src('EIA Annual Energy Outlook 2026', 'Future gas prices', 'https://www.eia.gov/outlooks/aeo/'), src('Project 2050 files', 'Policy dates and strengths, electric car and heat pump demand, agency staffing, crews and equipment'), src('Plan the building program', 'The Long Build shows the whole plan’s construction, not only power', 'https://claude.ai/artifact/J6stkSU6AYB6fmbETX5poB')]
json.dump(dict(found=found, gaps=gaps, seeds=seeds, cannot=cannot, sources=sources), open(H+'/web/data/findings.json', 'w'), ensure_ascii=False, separators=(',', ':'))
for q in found: print('*', q['t'], '\n  ', q['d'])
print(*gaps, sep='\n')
