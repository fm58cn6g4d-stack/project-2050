import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import time
t=time.time()
ua = ua_vec(); print('check c29 at 1%', (UW*ua).sum()/1e9, time.time()-t)
hha = hh_vec(ua)
req = {y: solve_year(y, hha) for y in YEARS}
print('base shape: required rate per year (%)', {y: round(v,2) for y,v in req.items()})
req105 = {y: solve_year(y, hha, 10.5) for y in YEARS}
print('  to 10.5:', {y: round(v,2) for y,v in req105.items()})
