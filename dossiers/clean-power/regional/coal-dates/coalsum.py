import json,os,sys,numpy as np
from multiprocessing import get_context
from gridsim import export as X, runs, week as k, world as w, pjm as J, pages, alone
from gridsim.base import *
D=RAW+'/coal'; N=['base','all','utility','idle']; YR=[2030,2031,2032,2033,2034,2035,2037,2040]
for m in (X,J,alone): m.OUT=D
def wk(a):
    c,y,n=a
    if n=='PJM storm': r=J.storm((c,y,True,True)); return c,y,n,r['short'],r['gwh'],''
    sy=k.system(json.load(open(f'{D}/{c}.json'))['out'][str(y)],y,runs.scenario(runs.SW)); q=k.inputs(sy,k.shapes(n)); o=k.solve(sy,q); u=np.stack([o['short'][w.RI==r].sum(0) for r in range(w.NG)])/1e3
    return c,y,n,round(float(u.sum(0).max()),1),round(float(u.sum()*3)),', '.join(f'{w.REG[i]} {u[i].max():.1f}' for i in np.argsort(-u.max(1)) if u[i].max()>.1)
if __name__=='__main__':
    for c in N:
        n,_=X.pack(c)[:2] if isinstance(X.pack(c),tuple) else (X.pack(c),0); n=n['nat']; o=json.load(open(f'{D}/{c}.json'))['out']; i=[w.YEARS.index(y) for y in YR]; print('\nCASE',c,'| year | '+' | '.join(map(str,YR)))
        for lab,key in (('coal GW','cap_coal'),('coal TWh','gen_coal'),('power CO2 Mt','co2'),('clean %','clean'),('system cost $bn/yr','cost_total'),('cost $/MWh','cost_mwh'),('avg wholesale price $/MWh','price'),('gas GW open','cap_gas'),('gas TWh','gen_gas'),('wind GW open','cap_wind'),('solar GW open','cap_solar'),('storage GW open','cap_battery'),('gas built GW/yr','build_gas'),('wind built GW/yr','build_wind'),('solar built GW/yr','build_solar'),('batteries built GW/yr','build_battery'),('standard payments $bn','acp_bn'),('carbon price receipts, power $bn','carbon_bn'),('shortfall in planning stress days GW','short')): print(lab,*[n[key][j] for j in i],sep=' | ')
        print('PJM short GW',*[round(o[str(y)]['pjm']['short']/1e3,1) for y in YR],sep=' | ')
    jobs=[(c,y,n) for c in N for y in (2035,2037,2040) for n in [*k.WNAMES,'PJM storm']]
    with get_context('spawn').Pool(3) as p:
        print('\nHard weeks: case, year, week, worst GW short, GWh, where'); [print(*r,sep=' | ') for r in p.imap(wk,jobs) if r[3]>.05]
