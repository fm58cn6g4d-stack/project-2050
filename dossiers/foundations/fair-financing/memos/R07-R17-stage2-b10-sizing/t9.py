import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
base = by_year()
print('base', [round(base[y],2) for y in YEARS])
def without(rs, years=YEARS):
    return {y: b3(NETY[y] - sum(AF[r][y]*CON[r] for r in rs), thr[y]) for y in years}
for rs in (['HCUwg'], ['HEC'], ['HEC','H7w','H7h','HEX'], ['H7x'], ['HCUg'], ['HCUg','HCW'], ['EDUPg'], ['VATg'], ['C1'], ['P1','LVc'], ['MWc'] if 'MWc' in AF else []):
    if not rs: continue
    v = without(rs)
    print('-'.join(rs), [round(base[y]-v[y],2) for y in YEARS])
# group-level: over-line households in 2034 and 2039: average by row (nominal $) vs. all group Q4
for y in (2034, 2039):
    over = NETY[y] < -thr[y]
    print(y, 'over-line hh: mean $ by row (neg = cost)')
    top = sorted(rows, key=lambda r: (w[over]*AF[r][y]*CON[r][over]).sum())
    print('   ', [(r, round((w[over]*AF[r][y]*CON[r][over]).sum()/w[over].sum())) for r in top[:10]])
# timing: HCUwg reshaped (same decade total)
raw = C['raw']['HCUwg']; tot = sum(raw.values())
def reshape(new):  # new {y: $T}
    af = {r: AF[r] for r in rows}; af = dict(af)
    af['HCUwg'] = {y: new.get(y, 0)/(tot/10) for y in YEARS}
    ny = {y: net_year(y, af) for y in YEARS}
    return {y: b3(ny[y], thr[y]) for y in YEARS}, {y: (new.get(y,0)-raw[y])*1000 for y in YEARS}
alts = {
 'smooth FY2031-35 flat': {y: tot/5 for y in range(2031, 2036)},
 'cap FY2034 at FY2033 level, excess to FY2035': dict(raw, **{2034: raw[2033], 2035: raw[2035] + raw[2034]-raw[2033]}),
 'cap FY2034 at FY2033, excess spread FY2031-33 (pulled forward)': dict(raw, **{2034: raw[2033], 2031: raw[2031]+(raw[2034]-raw[2033])/3, 2032: raw[2032]+(raw[2034]-raw[2033])/3, 2033: raw[2033]+(raw[2034]-raw[2033])/3}),
 'FY2034 wave waived (not collected)': dict(raw, **{2034: raw[2033]}),
 'no HCUwg at all': {},
}
import fiscal_path as FP
for k, new in alts.items():
    v, dlt = reshape(new)
    # revenue change -> deficit change: less household HCU revenue = cost
    cost = {y: -d for y, d in dlt.items() if abs(d) > 1e-9}
    lv, d = debt(cost)
    print(k, [round(v[y],2) for y in YEARS], 'rev change $B', {y: round(x,1) for y, x in dlt.items() if abs(x)>0.05}, 'debt', {y: round(x,3) for y,x in d.items()})
