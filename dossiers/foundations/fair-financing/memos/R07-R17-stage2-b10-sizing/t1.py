import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
print('avg', b3(NETAVG, thr_avg))
print({y: round(v,2) for y, v in by_year().items()})
print('base debt', {y: BASE[y]['debt_gdp'] for y in (2040,2050,2056)})
