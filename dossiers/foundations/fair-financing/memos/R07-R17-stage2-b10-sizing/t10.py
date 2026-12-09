import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
raw = C['raw']['HCUwg']; tot = sum(raw.values())
def run(new):
    af = dict(AF); af['HCUwg'] = {y: new.get(y, 0)/(tot/10) for y in YEARS}
    return {y: b3(net_year(y, af), thr[y]) for y in YEARS}
lo, hi = 0.0, 1.0
for _ in range(25):
    f = (lo+hi)/2
    v = run({**raw, 2034: raw[2034]*f})
    if v[2034] <= 10: lo = f
    else: hi = f
f = lo; moved = raw[2034]*(1-f)
print('FY2034 HCUwg fraction for B3=10:', round(f,3), 'moved $B', round(moved*1000,1))
for lab, new in (('pull fwd to FY2031-33', {**raw, 2034: raw[2034]*f, 2031: raw[2031]+moved/3, 2032: raw[2032]+moved/3, 2033: raw[2033]+moved/3}),
                 ('pull fwd to FY2033', {**raw, 2034: raw[2034]*f, 2033: raw[2033]+moved}),
                 ('defer to FY2035', {**raw, 2034: raw[2034]*f, 2035: raw[2035]+moved}),
                 ('waive', {**raw, 2034: raw[2034]*f})):
    v = run(new)
    dlt = {y: (new.get(y,0)-raw[y])*1000 for y in YEARS}
    lv, d = debt({y: -x for y, x in dlt.items() if abs(x) > 1e-9})
    print(lab, [round(v[y],2) for y in YEARS], {y: round(x,1) for y,x in dlt.items() if abs(x)>.05}, {k: round(x,3) for k,x in d.items()})
