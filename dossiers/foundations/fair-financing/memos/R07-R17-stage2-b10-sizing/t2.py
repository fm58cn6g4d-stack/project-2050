import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import rules as RU
ua = unit_amounts(dict(RU.INC1_UPPER, rate=0.01)); c = cost29(ua); hha = hh_amounts(ua)
print('cost29 at 1%', c)
prof = {y: 1.0 if y >= 2035 else 0 for y in range(2030, 2057)}
win = sum(prof[y]*gph[y] for y in YEARS)/10
for r in (0.005, 0.02, 0.05, 0.10, 0.2):
    s = r/0.01
    cp = cost_path(c*s, prof)
    lv, d = debt(cp)
    print(r, 'avg', round(b3(NETAVG + s*hha*win, thr_avg),3), 'cost40', round(cp[2040],1), {k: round(v,2) for k,v in d.items()},
          {y: round(v,1) for y, v in by_year(tier_extra(s*hha, prof)).items()})
# who are the movers: top rows by contribution to group loss in 2034/2039 among households over the line
for y in (2033, 2034, 2035, 2039):
    over = NETY[y] < -thr[y]
    tot = {r: (w[over] * AF[r][y] * CON[r][over]).sum() / w[over].sum() for r in rows}
    top = sorted(tot.items(), key=lambda kv: kv[1])[:8]
    print(y, 'mean net of over-line hh', round((w[over]*NETY[y][over]).sum()/w[over].sum()), [(r, round(v), C['meta'][r]['label'][:40]) for r, v in top])
    pos = sorted(tot.items(), key=lambda kv: -kv[1])[:4]
    print('   offsets', [(r, round(v), C['meta'][r]['label'][:40]) for r, v in pos])
