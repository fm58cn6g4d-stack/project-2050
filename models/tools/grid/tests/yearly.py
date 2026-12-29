"""Yearly figures of the main runs and the slow and fast sets, for comparison with MOD-energy. Money is in 2025 dollars, as in the saved runs. Wind includes offshore, gas includes oil. Writes data/results/yearly.csv.   python3 tests/yearly.py"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim import world as w, export as X, runs
from gridsim.base import DATA
K = ['clean', 'co2', 'cap_coal', 'cap_wind', 'cap_solar', 'cap_battery', 'cap_long_storage', 'cap_gas', 'gen_solar', 'gen_wind', 'gen_gas', 'gen_coal', 'gen_total', 'load', 'curt', 'acp_twh', 'acp_bn']; R = []
for n in ('plan', 'current', 'plan?set=slow', 'plan?set=fast'):
    assert runs.done(n), n; q = X.pack(n)[0]['nat']; O = json.load(open(f'{runs.OUT}/{n}.json'))['out']; q['gen_total'] = [sum(map(sum, O[str(y)]['gen'].values())) for y in w.YEARS]; g = lambda k: [sum(O[str(y)]['cap'][k])/1e3 for y in w.YEARS]; q['cap_battery'], q['cap_long_storage'] = g('battery'), g('ldes')      # the page's storage figure adds the two
    R += [dict(run=n, year=y, **{k: round(float(q[k][i]), 2) for k in K}) for i, y in enumerate(w.YEARS)]
with open(DATA+'/results/yearly.csv', 'w', newline='') as f: c = csv.DictWriter(f, R[0].keys()); c.writeheader(); c.writerows(R)
P = {(r['run'], r['year']): r for r in R}; Y = w.YEARS


def total(n, k, a, b):      # skipped years sit on a straight line between the years solved
    t = 0
    for y in range(a, b+1): i = max(j for j, q in enumerate(Y) if q <= y); u = P[n, Y[i]][k]; t += u if Y[i] == y else u+(P[n, Y[i+1]][k]-u)*(y-Y[i])/(Y[i+1]-Y[i])
    return round(t, 1)


for r in R:
    if r['year'] in (2030, 2031, 2032, 2033, 2034, 2035, 2037, 2040, 2050): print(*r.values())
print({n: total(n, 'acp_bn', 2031, 2039) for n in ('plan', 'plan?set=slow', 'plan?set=fast')})
