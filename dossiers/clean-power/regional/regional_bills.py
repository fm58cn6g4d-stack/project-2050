"""Electric bills by region: the plan against current law, a typical home, before the carbon dividend.
Role: a design aid for bills.md in this folder. It is NOT a project model of record: it books nothing.
Usage: python regional_bills.py <folder with regional_check.py's saved cases> <EIA's 2024 average monthly bill workbook, table_5A.xlsx>
Method: each region's change in power supply cost comes from regional_check.py: new plants (wind and solar after a 30% credit under the plan),
fuel and the carbon price, upkeep of the coal plants current law keeps open, the cost of coal plants switched to gas, and power bought less power sold. Every region is then shifted by the same number of cents, so that the average
matches the national model's change in the retail price. The result is multiplied by the region's average home use in 2024."""
import sys, json, csv, os
import pandas as pd
IN, XLS = sys.argv[1].rstrip('/') + '/', sys.argv[2]
REG = 'CAL NWP MTN SW TEX CENT MIDW MIDA NY NE CAR SE TEN FLA'.split()
NAME = dict(CAL='California', NWP='Northwest', MTN='Mountain', SW='Southwest', TEX='Texas', CENT='Plains', MIDW='Midwest and mid-South', MIDA='Mid-Atlantic', NY='New York', NE='New England', CAR='Carolinas', SE='Southeast', TEN='Tennessee Valley', FLA='Florida')
# Whole states stand in for grid regions (working choice)
ST = dict(CAL=['California'], NWP=['Washington', 'Oregon', 'Idaho', 'Montana'], MTN=['Colorado', 'Utah', 'Nevada', 'Wyoming'], SW=['Arizona', 'New Mexico'], TEX=['Texas'],
          CENT=['Kansas', 'Oklahoma', 'Nebraska', 'North Dakota', 'South Dakota'], MIDW=['Minnesota', 'Iowa', 'Wisconsin', 'Michigan', 'Indiana', 'Illinois', 'Missouri', 'Arkansas', 'Louisiana', 'Kentucky'],
          MIDA=['Pennsylvania', 'New Jersey', 'Maryland', 'Delaware', 'District of Columbia', 'Virginia', 'West Virginia', 'Ohio'], NY=['New York'], NE=['New England'],
          CAR=['North Carolina', 'South Carolina'], SE=['Georgia', 'Alabama', 'Mississippi'], TEN=['Tennessee'], FLA=['Florida'])
NAT = {2035: 1.15, 2040: .78}         # cents a kWh, 2025 dollars: MOD-energy 0.8.0's retail price, the decided set less current law (results.json); 1.30 and 1.10 on 0.4.0
COAL = {2035: 117.9, 2040: 102.7}     # GW of coal plants still open under current law (MOD-energy 0.8.0), shared by where today's are
KEPT = {2035: 99.0, 2040: 0}          # the same under the plan: most stand by until their closing dates
COAL_FOM = .05                        # their yearly upkeep, $bn per GW ($50 a kW, working choice). What the plan closes is a saving; their fuel is already in `run`
SWITCHED = {2035: (29.0, 6.4), 2040: (32.9, 8.0)}      # GW of coal plants switched to gas by then: the plan, current law (MOD-energy 0.8.0; regional_check.py's `conv`), shared the same way
SW_COST = .085 * .466 + .67 * COAL_FOM                 # their yearly cost, $bn per GW: MOD-energy's $466 a kW to switch (424 in 2022 dollars, the average over today's units, gas line included) at 8.5% a year, plus upkeep at 67% of a coal plant's

def pay(case, credit, coal=0, switched=0):
    o = json.load(open(IN + f'out_{case}.json')); p = o['pay']
    fl = {r['region']: float(r['coal']) for r in csv.DictReader(open(IN + 'fleet.csv'))}; t = sum(fl.values())
    return [(credit * (p['Cs'][i] + p['Cw'][i] + p['Co'][i]) + sum(p[k][i] for k in ('Cc', 'Ct', 'Cf', 'Cb')) + p['run'][i] + (coal * COAL_FOM + switched * SW_COST) * fl[r] / t + p['buy'][i], p['demand'][i]) for i, r in enumerate(REG)]

def delta(year, plan, credit=.7, scale=False):
    a, b = pay(plan, credit, KEPT[year], SWITCHED[year][0]), pay(f'{year}_law_none', 1.0, COAL[year], SWITCHED[year][1])
    raw = [100 * (x[0] / x[1] - y[0] / y[1]) for x, y in zip(a, b)]; L = [x[1] for x in a]; m = sum(p * q for p, q in zip(raw, L)) / sum(L)
    return dict(zip(REG, [r * NAT[year] / m if scale else r - m + NAT[year] for r in raw])), m

if __name__ == '__main__':
    d = pd.read_excel(XLS, header=None).dropna(); d = {str(r[0]).strip(): (float(r[1]), float(r[2]), float(r[4])) for r in d.values if str(r[1]).replace('.', '').isdigit()}
    n = {r: sum(d[s][0] for s in ST[r]) for r in REG}; kwh = {r: sum(d[s][0] * d[s][1] for s in ST[r]) / n[r] for r in REG}; bill = {r: sum(d[s][0] * d[s][2] for s in ST[r]) / n[r] for r in REG}
    V = {'2035': (2035, '2035_plan_phase'), '2035, scaled': (2035, '2035_plan_phase', .7, True), '2035, no lines': (2035, '2035_plan_none'), '2040': (2040, '2040_plan_policy35'), '2040, scaled': (2040, '2040_plan_policy35', .7, True), '2040, no lines': (2040, '2040_plan_none')}
    D = {k: delta(*v) for k, v in V.items()}; print('average before the shift, cents a kWh:', {k: round(v[1], 2) for k, v in D.items()})
    out = {k: {r: v[0][r] * kwh[r] / 100 for r in REG} for k, v in D.items()}
    print('| Region | Use, kWh a month | Bill, 2024 | ' + ' | '.join(out) + ' |'); print('| --- |' + ' ---: |' * (2 + len(out)))
    for r in REG: print(f'| {NAME[r]} | {kwh[r]:,.0f} | ${bill[r]:,.0f} | ' + ' | '.join(f'{out[k][r]:+.0f}' for k in out) + ' |')
    print('| All | ' + f'{sum(n[r] * kwh[r] for r in REG) / sum(n.values()):,.0f} | ${sum(n[r] * bill[r] for r in REG) / sum(n.values()):,.0f} | ' + ' | '.join(f'{sum(n[r] * out[k][r] for r in REG) / sum(n.values()):+.0f}' for k in out) + ' |')
