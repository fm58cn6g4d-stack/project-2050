import sys,os,csv,json,numpy as np
from gridsim import world as w, runs, sim
from gridsim.base import *
case=sys.argv[1]; D=sys.argv[2]; R={}
class V(sim.Sim):
    def coal_decide(s,y,step,sc,capval):
        c=s.coal; live=c.state.isin(['run','notice','ccs']).values; mw=np.bincount(c.z.values[live],c.mw.values[live],NZ); super().coal_decide(y,step,sc,capval); cv=np.full(NZ,np.nan); g=c.groupby('z').cv.first(); cv[g.index]=g.values; R[y]=(s.pr[:,:w.NR].copy(),capval/1e3,cv,mw)
z=np.load(f'{runs.OUT}/basis/{case}.npz'); sim.BASIS.update({q[1:]:(z['c'+q[1:]],z['r'+q[1:]]) for q in z.files if q[0]=='c'}); runs.timed(60.)
s=V(runs.scenario(runs.SW if case=='plan' else ['baaja'])).run(); P=json.load(open(f'{runs.OUT}/{case}.json'))['out']; print(case,max(abs(P[str(y)]['clean_share']-round(float(s.out[y]['clean_share']),5)) for y in s.years),max(abs(sum(P[str(y)]['cap']['coal'])-s.out[y]['cap']['coal'].sum()) for y in s.years))
T=(20,30,40,60); W=w.WT; rows=[]
for y,(pr,cap,cv,mw) in R.items():
    X=[]
    for i in range(NZ):
        r=[pr[i]@W/W.sum()]
        for t in T: k=pr[i]>t; r+=[(pr[i][k]@W[k])/W[k].sum() if k.any() else '', W[k].sum()]
        r+=[cap[i],cv[i],mw[i]]; X.append(r); rows.append([case,y,ZS[i],ST[ZS[i]]]+[round(float(v),2) if v!='' and v==v else '' for v in r])
    A=np.array([[np.nan if v=='' else v for v in r] for r in X],float); m=A[:,-1]
    if m.sum()>0:
        h=[2,4,6,8]; n=[(A[:,0]*m).sum()/m.sum()]
        for j in range(4): hh=(A[:,h[j]]*m).sum()/m.sum(); n+=[np.nansum(A[:,h[j]-1]*A[:,h[j]]*m)/max(np.nansum(A[:,h[j]]*m),1e-9),hh]
        n+=[np.nansum(A[:,9]*m)/m.sum(),np.nansum(A[:,10]*m)/m.sum(),m.sum()]; rows.append([case,y,'US (by coal MW)','']+[round(float(v),2) for v in n])
csv.writer(open(f'{D}/local_{case}.csv','w')).writerows(([['case','year','zone','state','price_avg']+[q for t in T for q in (f'price_above_{t}',f'hours_above_{t}')]+['capacity_price_usd_kw_yr','cv_usd_kw_yr','coal_mw_open']] if case=='plan' else [])+rows)
c=s.coal; csv.writer(open(f'{D}/units_{case}.csv','w')).writerows([['pid','gid','plant','state','kind','mw','close','why','to_gas']]+[[r.pid,r.gid,r.plant,r.st,r.kind,r.mw,'' if r.close!=r.close else round(r.close,2),r.why,int(r.conv and r.close==r.close)] for r in c.itertuples()])
