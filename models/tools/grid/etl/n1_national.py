"""Runs the project's national energy model (models/tools/energy) and saves the yearly numbers shown beside this one. Run it from a copy of that folder, so its own results are never rewritten:
  cp -r models/tools/energy /tmp/energy && cd /tmp/energy && GRID_DATA=<repo>/models/tools/grid/data python3 <this file>"""
import sys,json,csv,os
sys.path.insert(0,os.getcwd())
import baaja_run as b, model as m
C={c[0]:c for c in b.cases()}; D=C['decided_L']; cl=C['cl_L']
drop=lambda k,n:(n,n,{a:v for a,v in D[2].items() if a not in k},m.PRICE)
cs=[cl,D,C['decided_E'],C['decided_L_dclow'],C['decided_L_dchigh'],drop(['standards'],'no_vehicle_std'),drop(['heatStd'],'no_heat_std'),drop(['weatherize'],'no_wx'),drop(['credits'],'no_credits'),('retro1','retro1',dict(D[2]),m.PRICE)]
def case(c,l,p,pr):
    p=dict(p);w=p.pop('_world',None)
    if c=='retro1': w=dict(w or {},**m.retro(1)) if isinstance(m.retro(1),dict) and 'retro' in m.retro(1) else dict(w or {},retro=m.retro(1))
    return dict(id=c,label=l,policy=p,price=pr,**({'world':w} if w else {}))
cfg=m.config(); world=dict(cfg['world'],txDemand=b.tx_demand(),**b.demand_world())
R=m.run_engine(dict(cases=[case(*x[:4]) for x in cs],mcDraws=0,mcSeed=cfg['mcSeed'],world=world,keep=['build','evTWh','trkTWh','hpTWh','ltTWh']))['cases']
OUT=os.environ['GRID_DATA']+'/'
w=csv.writer(open(OUT+'national_model.csv','w'));w.writerow('case year price2025 power_mt clean_share gen_twh wind solar coal gascc gasct nuclear ccs cap_coal cap_cc cap_ct cap_wind cap_solar cap_storage cap_nuclear retail_c_kwh built_gw ev_twh truck_twh heatpump_twh retro_mt'.split())
for k,x in R.items():
    for r in x:
        g=r['gen'];c=r['cap'];w.writerow([k,r['year']]+[round(v or 0,3) for v in (r['price'] or 0,r['power'],r['cleanShare'],r['G'],g.get('wind',0),g.get('solar',0),g.get('coal',0),g.get('cc',0),g.get('ct',0),g.get('nuclear',0),g.get('ccs',0),c['coal'],c['cc'],c['ct'],c['wind'],c['solar'],c['stor'],c['nuc'],r['retail'],(r.get('build') or {}).get('built',0) or 0,r['evTWh'],r['trkTWh'],r['hpTWh'],r.get('retroCapt') or 0)])
for k in R:
    for y in (2025,2030,2035,2040,2050):
        r=R[k][y-2025];print(k,y,*(round(r[q]) for q in('evTWh','trkTWh','hpTWh','ltTWh','G','power')),round(r['cleanShare'],3),round(r['cap']['coal']),round(r.get('retroCapt') or 0,1))
