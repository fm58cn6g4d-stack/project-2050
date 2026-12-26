"""Runs the project's national energy model (models/tools/energy) as it stood at a named commit, and saves its yearly numbers.
  python3 etl/n1_national.py e109e7d data/national_model.csv            car, truck and heat pump demand for every run
  python3 etl/n1_national.py 7cfc52f data/national_model_current.csv    comparison figures on the page and in the card
  add --check to compare with the saved file instead of writing it
It works in a temporary copy taken from git, so the energy model and its results are never touched. The engine works out yearly electricity use by
cars, trucks, heat pumps and factory heat (TWh) but doesn't return it, so the copy gets one added line that returns those four values. No equation changes."""
import sys,json,csv,os,io,subprocess,tarfile,tempfile
GRID=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT=os.path.normpath(os.path.join(GRID,'..','..','..'))
args=[a for a in sys.argv[1:] if a!='--check']; CHECK='--check' in sys.argv
if len(args)!=2: sys.exit(__doc__)
SAVE=os.path.abspath(args[1]); TMP=tempfile.TemporaryDirectory(); T=TMP.name
tarfile.open(fileobj=io.BytesIO(subprocess.run(['git','-C',ROOT,'archive',args[0],'models','library/text'],check=True,stdout=subprocess.PIPE).stdout)).extractall(T,filter='data')
os.chdir(T+'/models/tools/energy'); ENG='engine/cfd-model.js'; js=open(ENG,encoding='utf-8').read(); ROW='rows.push({ year: y,'; assert js.count(ROW)==1,'the engine has changed: check where it returns a year'
open(ENG,'w',encoding='utf-8').write(js.replace(ROW,ROW+' evTWh: evKWh, trkTWh, hpTWh, ltTWh,'))      # evKWh is already in TWh: billions of miles times kWh a mile
sys.path.insert(0,os.getcwd())
import baaja_run as b, model as m
C={c[0]:c for c in b.cases()}; D=C['decided_L']; cl=C['cl_L']
drop=lambda k,n:(n,n,{a:v for a,v in D[2].items() if a not in k},m.PRICE)
cs=[cl,D,C['decided_E'],C['decided_L_dclow'],C['decided_L_dchigh'],drop(['standards'],'no_vehicle_std'),drop(['heatStd'],'no_heat_std'),drop(['weatherize'],'no_wx'),drop(['credits'],'no_credits')]
def case(c,l,p,pr):
    p=dict(p);w=p.pop('_world',None)
    return dict(id=c,label=l,policy=p,price=pr,**({'world':w} if w else {}))
cfg=m.config(); world=dict(cfg['world'],txDemand=b.tx_demand(),**b.demand_world())
R=m.run_engine(dict(cases=[case(*x[:4]) for x in cs],mcDraws=0,mcSeed=cfg['mcSeed'],world=world,keep=['build','evTWh','trkTWh','hpTWh','ltTWh']))['cases']
buf=io.StringIO(newline='');w=csv.writer(buf);w.writerow('case year price2025 power_mt clean_share gen_twh wind solar coal gascc gasct nuclear ccs cap_coal cap_cc cap_ct cap_wind cap_solar cap_storage cap_nuclear retail_c_kwh built_gw ev_twh truck_twh heatpump_twh retro_mt'.split())
for k,x in R.items():
    for r in x:
        g=r['gen'];c=r['cap'];w.writerow([k,r['year']]+[round(v or 0,3) for v in (r['price'] or 0,r['power'],r['cleanShare'],r['G'],g.get('wind',0),g.get('solar',0),g.get('coal',0),g.get('cc',0),g.get('ct',0),g.get('nuclear',0),g.get('ccs',0),c['coal'],c['cc'],c['ct'],c['wind'],c['solar'],c['stor'],c['nuc'],r['retail'],(r.get('build') or {}).get('built',0) or 0,r['evTWh'],r['trkTWh'],r['hpTWh'],r.get('retroCapt') or 0)])
for k in R:
    for y in (2025,2030,2035,2040,2050):
        r=R[k][y-2025];print(k,y,*(round(r[q]) for q in('evTWh','trkTWh','hpTWh','ltTWh','G','power')),round(r['cleanShare'],3),round(r['cap']['coal']),round(r.get('retroCapt') or 0,1))
new=buf.getvalue()
if CHECK:
    old=open(SAVE,newline='').read(); same=old.replace('\r','')==new.replace('\r',''); print('same as' if same else 'DIFFERENT from',args[1])
    if not same:
        A,B=(list(csv.reader(io.StringIO(q))) for q in (old,new)); d=[(x[0],x[1],A[0][i],x[i],y[i]) for x,y in zip(A,B) for i in range(min(len(x),len(y))) if x[i]!=y[i]]; print(len(A),len(B),'rows;',len(d),'cells differ',d[:12])
    sys.exit(not same)
open(SAVE,'w',newline='').write(new)
