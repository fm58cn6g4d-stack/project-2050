import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
# B' and B'+timing (memo part 2): option B's shape from tax year 2035 at the rate that holds FY2035-39 at 10%, uniform
# (B', options.json "T1w all but 2034") or year by year; then the health contribution's FY2034 wave (HCUwg) moved into
# FY2031-33 until FY2034 reads 10% (t10.py's "pull fwd to FY2031-33"), so every year holds
T1w = dict(pay_cap=100000, po_start=100000, po_end=130000, pay_floor=70000)
ua = ua_vec(**T1w); hha = hh_vec(ua); c29 = (UW * ua).sum() / 1e9
req = {y: solve_year(y, hha, 10.0) for y in YEARS}; req[2034] = 0.0
raw = C['raw']['HCUwg']; tot = sum(raw.values())
def with_wave(new):
    af = dict(AF); af['HCUwg'] = {y: new.get(y, 0) / (tot / 10) for y in YEARS}
    return af
lo, hi = 0.0, 1.0
for _ in range(25):
    f = (lo + hi) / 2
    if b3(net_year(2034, with_wave({**raw, 2034: raw[2034] * f})), thr[2034]) <= 10: lo = f
    else: hi = f
moved = raw[2034] * (1 - lo)
new = {**raw, 2034: raw[2034] * lo, 2031: raw[2031] + moved / 3, 2032: raw[2032] + moved / 3, 2033: raw[2033] + moved / 3}
af = with_wave(new)
nety = {y: net_year(y, af) for y in YEARS}
netavg = sum(CON[r] * sum(af[r][y] for y in YEARS) / 10 for r in rows)
print('FY2034 wave moved: $%.1fB into FY2031-33' % (moved * 1000))
for lab, kp in (("B' (uniform)", {y: (max(req.values()) if y >= 2035 else 0.0) for y in YEARS}), ("B' (year by year)", req)):
    for timing in (False, True):
        ny = nety if timing else NETY
        by = {y: b3(ny[y] + kp[y] * hha * gph[y], thr[y]) for y in YEARS}
        win = sum(kp[y] * gph[y] for y in YEARS) / 10
        avg = b3((netavg if timing else NETAVG) + hha * win, thr_avg)
        cp = {y: c29 * (kp.get(y, 0) if y < 2040 else kp[2039]) * GDP[y] / GDP[2029] for y in range(2030, 2057)}
        if timing:
            for y in YEARS:
                cp[y] = cp.get(y, 0) - (new.get(y, 0) - raw[y]) * 1000    # receipts earlier lower the deficit earlier
        lv, d = debt(cp)
        print('%-18s %-8s rates %s | B3 %s avg %.2f | cost FY2040 $%.1fB | debt %+.2f FY2040, %+.2f FY2050, %+.2f FY2056 (%.3f, %.3f, %.2f)' % (
            lab, '+timing' if timing else '', [round(kp[y], 3) for y in range(2034, 2040)], [round(by[y], 2) for y in YEARS], avg,
            cp[2040], d[2040], d[2050], d[2056], lv[2040], lv[2050], lv[2056]))
