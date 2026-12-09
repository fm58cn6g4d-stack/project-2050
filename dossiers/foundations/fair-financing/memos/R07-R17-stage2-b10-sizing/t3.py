import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
for r in ('HEC','H7w','H7h','HEX','H7x','HCUwg','HCUg','HCW','EDUPg','VATg','C1','P1','LVc','F3'):
    m = C['meta'][r]
    print(r, m['side'], round(m['tn'],3), m['label'][:110])
    print('   af', [round(AF[r][y],2) for y in YEARS])
    print('   raw', [round(C['raw'][r][y],3) for y in YEARS] if C['raw'][r] else None)
