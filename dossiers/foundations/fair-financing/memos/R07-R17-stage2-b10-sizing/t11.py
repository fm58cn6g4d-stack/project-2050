import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
g5 = np.array([h['g5'] for h in S])
for y in (2034, 2039):
    over = NETY[y] < -thr[y]; q4n = (g5==4) & ~over; q4o = (g5==4)&over
    print(y, 'Q4 over vs Q4 not-over: mean $')
    for r in ('HEC','H7w','H7h','HEX','H7x','HCUwg','HCUg','HCW','EDUPg','VATg','C1'):
        f = lambda m: round((w[m]*AF[r][y]*CON[r][m]).sum()/w[m].sum())
        print('  ', r, f(q4o), f(q4n))
    f = lambda m: round((w[m]*NETY[y][m]).sum()/w[m].sum())
    print('   net', f(q4o), f(q4n), ' share of hh with H7w==0: over', round(w[q4o & (CON['H7w']==0)].sum()/w[q4o].sum(),2), 'not', round(w[q4n & (CON['H7w']==0)].sum()/w[q4n].sum(),2))
    print('   H7h==0 share: over', round(w[q4o & (CON['H7h']<=1)].sum()/w[q4o].sum(),2), 'not', round(w[q4n & (CON['H7h']<=1)].sum()/w[q4n].sum(),2))
