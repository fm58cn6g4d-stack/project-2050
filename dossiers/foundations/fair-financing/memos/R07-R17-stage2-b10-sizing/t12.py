import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
g5 = np.array([h['g5'] for h in S])
over39 = NETY[2039] < -thr[2039]
for lab, p, k in (('base 4.52%', dict(pay_cap=20000, po_start=90000, po_end=130000), 4.522), ('T1w 6.52%', dict(pay_cap=100000, po_start=100000, po_end=130000, pay_floor=70000), 6.521), ('T1w 5.09% (10.5)', dict(pay_cap=100000, po_start=100000, po_end=130000, pay_floor=70000), 5.093)):
    ua = ua_vec(**p) * k; tot = (UW*ua).sum()
    inS = HHI >= 0
    recips = UW[ua > 0].sum()/1e6
    toS = (UW*ua)[inS].sum()/tot
    hha = hh_vec(ua)
    toOver = (w*hha)[over39].sum()/tot
    print(lab, 'cost29 $B %.1f' % (tot/1e9), 'recipient units %.1fM' % recips, 'avg $%.0f (2029$)' % (tot/recips/1e6), 'share to B3 group Q1-Q4 %.0f%%' % (100*toS), 'to FY2039 over-line hh %.0f%%' % (100*toOver),
          'group hh reached %.0f%%' % (100*w[hha>0].sum()/WS), 'over-line reached %.0f%%' % (100*w[over39 & (hha>0)].sum()/w[over39].sum()))
