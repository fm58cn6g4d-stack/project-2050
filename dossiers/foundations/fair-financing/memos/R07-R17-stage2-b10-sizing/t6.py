import os, sys, itertools, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
print('check', (UW*ua_vec()).sum()/1e9)
res = []
def run(tag, ua, target=10.0, skip=None):
    hha = hh_vec(ua); c29 = (UW*ua).sum()/1e9
    req = {y: solve_year(y, hha, target) for y in YEARS}
    if skip: req[skip] = 0.0
    kmax = max(req.values())
    first = min([y for y in YEARS if req[y] > 0] or [2039])
    uni = {y: (kmax if y >= first else 0) for y in YEARS}
    # path: per year needed, held thereafter (non-decreasing not required)
    e_u = evaluate(ua, uni); e_p = evaluate(ua, req)
    return dict(tag=tag, c29=c29, req=req, kmax=kmax, first=first, uni=e_u, path=e_p)
grid = []
for fl, cap, ps, width in itertools.product((0, 20000, 40000, 60000), (20000, 40000, 60000, 80000, 100000, 150000), (90000, 110000, 130000, 150000, 175000), (20000, 40000, 60000)):
    if fl >= cap: continue
    ua = ua_vec(pay_cap=cap, po_start=ps, po_end=ps+width, pay_floor=fl)
    r = run((fl, cap, ps, ps+width), ua)
    grid.append((r['uni']['d'][2056], r['path']['d'][2056], r['tag'], r['kmax'], r['uni']['cost'][2040]))
grid.sort()
for g in grid[:15]: print('uni56 %.2f path56 %.2f' % (g[0], g[1]), g[2], 'k=%.2f%%' % g[3], 'cost40 %.1f' % g[4])
for fl, cap, ps, width in [(0,20000,90000,40000)]:
    pass
