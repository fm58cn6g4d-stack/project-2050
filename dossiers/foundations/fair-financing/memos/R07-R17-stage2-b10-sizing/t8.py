import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
def show(tag, p, target=10.0, skip=None, start=None, path=False):
    ua = ua_vec(**p); hha = hh_vec(ua)
    req = {y: solve_year(y, hha, target) for y in YEARS}
    if skip: req[skip] = 0.0
    kmax = max(req.values()); first = start or min(y for y in YEARS if req[y] > 0)
    kp = dict(req) if path else {y: (kmax if y >= first else 0) for y in YEARS}
    if path:   # held at the 2039 level after; make sure 2039 value is the one held
        pass
    e = evaluate(ua, kp)
    maxc = (kmax*0.01*((p.get('pay_cap',20000)-p.get('pay_floor',0)))) if p.get('flat') is None else kmax*p['flat']
    width = p.get('po_end',130000)-p.get('po_start',90000)
    by = e['by']
    over = [y for y in YEARS if by[y] > 10.0 + 1e-9]
    d = dict(tag=tag, p=p, rate_pct=round(kmax,3), path={y: round(kp[y],3) for y in YEARS}, first=first, max_credit_2026=round(maxc), po_marginal_single_pct=round(100*maxc/width,1),
             by={y: round(by[y],2) for y in YEARS}, max_b3=round(max(by.values()),2), over=over, avg=round(e['avg'],2),
             cost_first=round(e['cost'][first],1), cost40=round(e['cost'][2040],1), cost40_gdp=round(100*e['cost'][2040]/GDP[2040],3),
             d40=round(e['d'][2040],2), d50=round(e['d'][2050],2), d56=round(e['d'][2056],2),
             lv40=round(e['lv'][2040],3), lv50=round(e['lv'][2050],3), lv56=round(e['lv'][2056],2),
             reach_pay=None)
    print(json.dumps(d)); return d
R = []
B = dict(pay_cap=20000, po_start=90000, po_end=130000)
R.append(show('1 base every yr, uniform from TY2034', B))
R.append(show('1p base every yr, rate by year', B, path=True))
R.append(show('1a base all but 2039', B, skip=2039))
R.append(show('1b base <=10.5 all yrs', B, target=10.5))
R.append(show('1c base all but 2034 (from 2035 as booked)', B, skip=2034))
T1 = dict(pay_cap=100000, po_start=110000, po_end=120000, pay_floor=70000)
T1w = dict(pay_cap=100000, po_start=100000, po_end=130000, pay_floor=70000)
T1x = dict(pay_cap=100000, po_start=100000, po_end=140000, pay_floor=60000)
for nm, p in (('T1', T1), ('T1w', T1w), ('T1x', T1x)):
    R.append(show(nm+' every yr', p)); R.append(show(nm+' every yr path', p, path=True))
    R.append(show(nm+' <=10.5', p, target=10.5)); R.append(show(nm+' all but 2034', p, skip=2034))
T2 = dict(pay_cap=100000, po_start=90000, po_end=100000, pay_floor=70000)
R.append(show('T2 all but 2034', T2, skip=2034))
T2w = dict(pay_cap=100000, po_start=90000, po_end=120000, pay_floor=60000)
R.append(show('T2w all but 2034', T2w, skip=2034))
json.dump(R, open(HERE / 'options.json','w'), indent=1)
