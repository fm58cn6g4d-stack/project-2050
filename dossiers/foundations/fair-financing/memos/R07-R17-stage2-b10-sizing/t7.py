import os, sys, itertools, json, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
def req_for(ua, target):
    hha = hh_vec(ua); return {y: solve_year(y, hha, target) for y in YEARS}
def score(ua, req):
    # uniform from first needed year at the max
    kmax = max(req.values()); first = min([y for y in YEARS if req[y] > 0] or [2039])
    e = evaluate(ua, {y: (kmax if y >= first else 0) for y in YEARS})
    return e['d'][2056], kmax, first, e
out = {}
shapes = []
for fl, cap, ps, width in itertools.product((40000, 50000, 60000, 70000, 80000, 90000), (80000, 100000, 120000, 150000, 200000), (90000, 100000, 110000, 120000, 130000, 150000), (10000, 20000, 30000, 40000, 60000)):
    if fl >= cap - 10000: continue
    shapes.append(('share', dict(pay_cap=cap, po_start=ps, po_end=ps+width, pay_floor=fl)))
for flat, fl, ps, width in itertools.product((1.0,), (30000, 40000, 50000, 60000, 70000, 80000), (90000, 100000, 110000, 120000, 130000, 150000), (10000, 20000, 30000, 40000, 60000)):
    shapes.append(('flat', dict(flat=flat*100, pay_floor=fl, po_start=ps, po_end=ps+width)))
for target in ('every', 'but1', '10.5'):
    best = []
    for kind, p in shapes:
        ua = ua_vec(**p)
        req = req_for(ua, 10.5 if target == '10.5' else 10.0)
        if target == 'but1':
            worst = max(YEARS, key=lambda y: req[y]); req = dict(req); req[worst] = 0.0
        if max(req.values()) == float('inf'): continue
        d56, kmax, first, e = score(ua, req)
        best.append((d56, kind, p, kmax, first, e['cost'][2040]))
    best.sort(key=lambda t: t[0])
    out[target] = best[:30]
    print('==', target)
    for b in best[:8]: print(' %.2f' % b[0], b[1], b[2], 'k=%.3f' % b[3], b[4], 'cost40 %.1f' % b[5])
pickle.dump(out, open(HERE / 'grid.pkl','wb'))
