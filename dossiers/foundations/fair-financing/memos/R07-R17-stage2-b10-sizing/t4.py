import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
pay = np.zeros(N); agi = np.zeros(N); nunit = np.zeros(N); eligpay = np.zeros(N); joint=np.zeros(N); nw=np.zeros(N)
for i, u in enumerate(U):
    j = UHH[i]
    if j < 0: continue
    p = max(u['wage_h']+u['se_h'],0)+max(u['wage_s']+u['se_s'],0)
    pay[j] += p; agi[j] = max(agi[j], u['t_agi']); nunit[j] += 1
    if not u['kids'] and max(u['age_h'], u['age_s'] or 0) < 65:
        eligpay[j] += p
    joint[j] = joint[j] or u['t_fs']=='joint'
    nw[j] += (u['wage_h']+u['se_h']>0) + (u['wage_s']+u['se_s']>0)
np.save(str(HERE / 'prof.npy'), np.vstack([pay, agi, nunit, eligpay, joint, nw]))
g5 = np.array([h['g5'] for h in S])
def wq(x, m, qs=(10,25,50,75,90)):
    o = np.argsort(x[m]); xs = x[m][o]; cw = np.cumsum(w[m][o]); cw/=cw[-1]
    return [round(float(xs[np.searchsorted(cw, q/100)])) for q in qs]
for y in (2034, 2035, 2039):
    over = NETY[y] < -thr[y]
    gap = -NETY[y] - thr[y]
    print('FY', y, 'over share', round(100*w[over].sum()/WS,2))
    for lab, x in (('pay(2029$)', pay), ('agi', agi), ('expanded', exp_), ('gap $ (yr)', gap), ('loss % income', -NETY[y]/np.maximum(exp_*gph[y],1)*100)):
        print('  ', lab, 'over:', wq(x, over), ' all group:', wq(x, np.ones(N,bool)))
    print('   by fifth over-share', {q: round(100*w[over & (g5==q)].sum()/w[g5==q].sum(),1) for q in range(1,5)}, 'joint share among over', round(w[over & (joint>0)].sum()/w[over].sum(),2))
    # bands of pay
    bands = [0,10e3,20e3,30e3,40e3,50e3,60e3,80e3,100e3,150e3,1e9]
    print('   over-rate by pay band', [(int(bands[k]/1e3), round(100*w[over&(pay>=bands[k])&(pay<bands[k+1])].sum()/max(w[(pay>=bands[k])&(pay<bands[k+1])].sum(),1),1), round(100*w[(pay>=bands[k])&(pay<bands[k+1])].sum()/WS,1)) for k in range(len(bands)-1)])
    print('   over-rate by agi band', [(int(bands[k]/1e3), round(100*w[over&(agi>=bands[k])&(agi<bands[k+1])].sum()/max(w[(agi>=bands[k])&(agi<bands[k+1])].sum(),1),1)) for k in range(len(bands)-1)])
    # oracle: cheapest households to lift to bring to 10%
    need = w[over].sum() - 0.10*WS
    o = np.argsort(gap[over]); g = gap[over][o]; ww = w[over][o]; cw = np.cumsum(ww)
    k = np.searchsorted(cw, need)
    print('   oracle min cost to reach 10%% (group only): $%.1fB in FY%d $' % ((g[:k+1]*ww[:k+1]).sum()/1e9, y), 'max gap lifted', round(g[k]))
    # decomposition of over hh loss share by row
