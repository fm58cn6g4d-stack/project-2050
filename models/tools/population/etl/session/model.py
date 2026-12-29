import pandas as pd,numpy as np,json,glob,pickle,re
from shapely.geometry import Point
from shapely.strtree import STRtree
O='/home/claude/out/';R='/home/claude/philmorefield/iclus_v3/population/inputs/raw_files/'
B,H,U,IC=[pd.read_pickle(O+n+'.pkl') for n in('B','H','U','IC')];G,NM,ST=pickle.load(open(O+'geo.pkl','rb'))
F=B.index;st=F.str[:2];Y=[2020,2030,2040,2050,2060,2070]
def gi(S,key):   # growth index from 2020, by county
    g=S.div(S[2020],axis=0); return g.reindex(key).set_axis(F)
gH=gi(H,F);gU=gi(U,B.us);gI=gi(IC,B.ic)
L=[np.log(x) for x in(gH,gU,gI)];names=['Hauer','USFS','EPA']
p20,p24=B.p20.astype(float),B.p24.astype(float)
# ---------- 1. comparison, every source stretched to the same US total
out={}
tot={n:{y:float((p20*np.exp(l[y])).sum()/1e6) for y in Y} for n,l in zip(names,L)}
out['raw']={'Hauer':(H.sum()/1e6).round(1).to_dict(),'USFS':(U.sum()/1e6).round(1).to_dict(),'EPA':(IC.sum()/1e6).round(1).to_dict()}
ok=~(L[1][2050].isna()|L[2][2050].isna())
def rel(l,y,m=ok):
    w=p20[m]*np.exp(l[y][m]); return w/w.sum()/(p20[m]/p20[m].sum())   # share change vs nation
bt={}
act=np.log(p24/p20)[ok]/4; an=np.log(p24[ok].sum()/p20[ok].sum())/4
w=p20[ok]
def wc(a,b,w): 
    a=a-np.average(a,weights=w);b=b-np.average(b,weights=w);return np.average(a*b,weights=w)/np.sqrt(np.average(a*a,weights=w)*np.average(b*b,weights=w))
for n,l in zip(names,L):
    pr=l[2030][ok]/10; pr=pr-np.log((w*np.exp(pr*10)).sum()/w.sum())/10
    a=act-an
    e=pr-a; bt[n]=dict(corr=round(wc(pr,a,w),3),mae=round(float(np.average(abs(e),weights=w)*100),3),signright=round(float(w[(pr>0)==(a>0)].sum()/w.sum()),3))
med=pd.concat([l[2030][ok] for l in L],axis=1).median(axis=1)/10
pr=med-np.log((w*np.exp(med*10)).sum()/w.sum())/10;a=act-an
bt['Median']=dict(corr=round(wc(pr,a,w),3),mae=round(float(np.average(abs(pr-a),weights=w)*100),3),signright=round(float(w[(pr>0)==(a>0)].sum()/w.sum()),3))
bt['No change in shares']=dict(corr=None,mae=round(float(np.average(abs(a),weights=w)*100),3))
print('backtest',json.dumps(bt,indent=0))
# within-state test, and the pair used for the map
def test(l):
    a=np.log(p24/p20)[ok]/4;pr=l[ok]/10;z=st[ok];ww=p20[ok]
    dm=lambda v:v-(v*ww).groupby(z).transform('sum')/ww.groupby(z).transform('sum')
    a,pr=dm(a),dm(pr);return dict(corr=round(wc(pr,a,ww),3),mae=round(float(np.average(abs(pr-a),weights=ww)*100),3),flat=round(float(np.average(abs(a),weights=ww)*100),3))
pair=(L[0][2030].fillna(L[1][2030])+L[1][2030].fillna(L[0][2030]))/2
wi={n:test(l[2030]) for n,l in list(zip(names,L))+[('Pair',[None])][:0]};wi['Pair']=test(pair)
pr=pair[ok]/10;pr=pr-np.log((w*np.exp(pr*10)).sum()/w.sum())/10
bt['Pair']=dict(corr=round(wc(pr,a,w),3),mae=round(float(np.average(abs(pr-a),weights=w)*100),3),signright=round(float(w[(pr>0)==(a>0)].sum()/w.sum()),3))
print('within state',wi)
# national path
def nat(t):
    cbo=np.interp(t,[2026,2035,2055,2070],[349,357,364,364]); return 341.784857*(1+(357/349)**(1/9)-1)*cbo/349*1e6
N={y:nat(y) for y in Y[1:]};print('nation',{k:round(v/1e6,1) for k,v in N.items()})
# each source on that total → people by county 2050, 2070
E={}
for y in(2050,2070):
    E[y]=pd.DataFrame({n:p20*np.exp(l[y]) for n,l in zip(names,L)})
    E[y]=E[y].where(ok,np.nan); share=N[y]*(p24[ok].sum()/p24.sum()); E[y]=E[y]/E[y].sum()*share
sp=(E[2050].max(axis=1)/E[2050].min(axis=1));
for n in names: E[2050][n+'g']=E[2050][n]/p24-1
d=(np.sign(E[2050][[n+'g' for n in names]])[ok]).sum(axis=1).abs()
print('counties where all three agree on direction',int((d==3).sum()),'of',int(ok.sum()),'pop share',p24[ok][d==3].sum()/p24[ok].sum())
print('spread >1.25',int((sp[ok]>1.25).sum()),p24[ok][sp[ok]>1.25].sum()/p24[ok].sum(),' >1.5',int((sp[ok]>1.5).sum()),p24[ok][sp[ok]>1.5].sum()/p24[ok].sum(),'median',sp[ok].median(),'popw median',sp[ok].repeat((p24[ok]/1e4).round().astype(int)).median())
# state view incl UVA
uva=pd.read_csv('/home/claude/src/uva26.csv',dtype={'f':str}).set_index('f')
S=E[2050][names].groupby(st).sum()/1e6; uvs=uva['2050']/uva['2050'].sum()*N[2050]/1e6
S['UVA']=uvs;S['now']=p24.groupby(st).sum()/1e6;S['n']=[ST[s] for s in S.index]
S=S.drop(['02','15']);S['rng']=S[names].max(axis=1)-S[names].min(axis=1)
print(S.sort_values('rng',ascending=False).head(16).round(2).to_string())
print('state err vs UVA (M, sum abs)',{n:round(float((S[n]-S.UVA).abs().sum()),1) for n in names}, 'median', )
# ---------- 2. on trend: UVA state shares x CBO total x median county growth
ls=np.log(uva/uva.sum());sh={2030:ls['2030'],2040:ls['2040'],2050:ls['2050']};step=(ls['2050']-ls['2040'])/2
sh[2060]=sh[2050]+step;sh[2070]=sh[2060]+step
g24=[l[2030]*0.4 for l in L]
P={2024:p24.copy()}
for y in Y[1:]:
    m=pd.concat([l[y]-g for l,g in zip(L[:2],g24[:2])],axis=1).mean(axis=1)
    q=p24*np.exp(m); s=np.exp(sh[y]);s=s/s.sum()*N[y]; P[y]=q*(s.reindex(st).values/q.groupby(st).transform('sum').values)
P=pd.DataFrame(P)
print('trend totals',(P.sum()/1e6).round(2).to_dict());print('shrinking 2070',int((P[2070]<P[2024]).sum()),P[2024][P[2070]<P[2024]].sum()/1e6)
# ---------- 3. stations
d=json.load(open('/home/claude/out/planner.json'))
ids=[f for f in F if not G[f].is_empty];tr=STRtree([G[f] for f in ids])
sc=[]
for s in d['st']:
    p=Point(s['lon'],s['lat']);
    k=[j for j in tr.query(p) if G[ids[j]].covers(p)]
    if k: sc.append(ids[k[0]])
    else:
        j=int(tr.nearest(p)); sc.append(ids[j] if G[ids[j]].distance(p)<0.03 and s['s'] not in('BC','ON','QC') else None)
print('stations outside US',sum(x is None for x in sc))
def best(on):
    b={};nm={}
    for l in d['lines']:
        if l['t'] in('W','M') or l.get('moon'): continue
        off=(l.get('y') or l.get('p2')) if on else l.get('o5')
        if off: continue
        hw=l['h5'] if on and l.get('h5') else l['hw']
        for i in l['s']:
            f=sc[i]
            if f and hw<b.get(f,9999): b[f]=hw;nm[f]=i
            if hw and hw<sth[on].get(i,9999): sth[on][i]=hw
    return b,nm
sth={0:{},1:{}}
b50,n50=best(1);b70,n70=best(0)
hw=pd.DataFrame({'h50':pd.Series(b50),'h70':pd.Series(b70)}).reindex(F)
tcy=pd.Series([f in pickle.load(open(O+'bands2.pkl','rb'))['tcounty'] for f in F],F)
srv={y:((hw.h50 if y<=2050 else hw.h70)<=60)|tcy for y in Y[1:]}
print('served counties',{y:(int(s.sum()),round(P[y][s].sum()/P[y].sum(),3)) for y,s in srv.items()}, 'any 2050',int(hw.h50.notna().sum()),int(hw.h70.notna().sum()))
# nearest hourly station by distance from centroid
def near(on):
    pts=[(i,d['st'][i]) for i,h in sth[on].items() if h<=60]; la=np.radians([p['lat'] for _,p in pts]);lo=np.radians([p['lon'] for _,p in pts]);r={}
    for f in ids:
        c=G[f].centroid;a,o=np.radians(c.y),np.radians(c.x);h=np.sin((la-a)/2)**2+np.cos(a)*np.cos(la)*np.sin((lo-o)/2)**2;k=h.argmin();r[f]=(pts[k][1]['n'],round(2*3958.8*np.arcsin(np.sqrt(h[k])),0))
    r['51610']=r['51059'];return r
nr={0:near(0),1:near(1)}
# ---------- 4. danger
fire=[x for x in open(O+'fire500.txt').read().split()]
assert all(x in set(F)|{'46113','02063','02066'} or x[:2]=='09' for x in fire),[x for x in fire if x not in set(F)]
frank={f:i+1 for i,f in enumerate(fire)}
isfire=pd.Series([frank.get(f,9999)<=314 for f in F],F)
import shapely
# open-coast line: outer boundary of the lower 48 within a Gulf/Atlantic box, tested by distance to a hand-drawn shoreline TX–NC
shore=shapely.LineString([(-97.15,25.95),(-97.2,27.6),(-95.3,28.9),(-93.8,29.68),(-92.0,29.5),(-90.2,29.1),(-89.2,29.1),(-89.0,30.2),(-87.5,30.25),(-85.7,29.95),(-85.0,29.6),(-84.0,30.05),(-83.0,29.1),(-82.75,27.9),(-82.1,26.6),(-81.8,25.95),(-81.1,25.12),(-80.3,25.2),(-80.05,26.7),(-80.55,28.4),(-81.3,29.9),(-81.4,31.0),(-80.6,32.2),(-79.2,33.2),(-78.0,33.87),(-76.6,34.65),(-75.53,35.25),(-75.85,36.55)])
k=np.cos(np.radians(30));sc2=lambda g:shapely.transform(g,lambda a:np.c_[a[:,0]*k,a[:,1]]*69.1)
sl=sc2(shore);coast=pd.Series([(not G[f].is_empty) and f[:2] in('48','22','28','01','12','13','45','37') and sc2(G[f]).distance(sl)<=25 for f in F],F)
dang=isfire|coast
L_=pd.read_pickle(O+'nri.pkl').reindex(F);geo=['ERQK','TSUN','VLCN']
loss={'d':L_.tot-L_[geo].sum(axis=1),'q':L_.tot};avgl={k:float((v*p24).sum()/p24.sum()) for k,v in loss.items()}
hi={k:v>=1.5*avgl[k] for k,v in loss.items()};cm=pd.read_pickle(O+'cmra_c.pkl').set_index('GEOID');cm.index=cm.index.to_series().replace({'46113':'46102'})
heat=pd.DataFrame({'h0':cm.HISTORIC_MEAN_TMAX95F,'h1':cm.RCP45MID_MEAN_TMAX95F.fillna(cm.RCP85MID_MEAN_TMAX95F)});heat=heat[~heat.index.duplicated()].reindex(F);print('no heat',[f for f in F if heat.h1.isna()[f]]);hot=heat.h1>=90
print('hot counties',int(hot.sum()),p24[hot].sum()/1e6)
lo={k:(v<avgl[k])&~coast&~isfire&~hot for k,v in loss.items()}
for k in loss: print('FEMA',k,'avg',round(avgl[k]),'high',int(hi[k].sum()),round(p24[hi[k]].sum()/1e6,1),'can receive',int(lo[k].sum()),round(p24[lo[k]].sum()/1e6,1))
print('fire',int(isfire.sum()),P[2024][isfire].sum()/1e6,'coast',int(coast.sum()),P[2024][coast].sum()/1e6,'either',int(dang.sum()),P[2024][dang].sum()/1e6)
# ---------- 5. where movers go: ACS 2018-2022 state→county
rows=[]
for ln in open(R+'ACS/2018_2022/migration/StxCty_US_ACS_2018-2022.txt',encoding='latin-1'):
    a,b,o=ln[0:3],ln[3:6],ln[6:9]
    if not o.isdigit(): continue
    m=re.match(r'\s*(\d+)',ln[30+0+30:] if False else ln[69:80]); rows.append((a[1:]+b,o[1:],ln[69:80]))
ab=[]
for ln in open(R+'ACS/2018_2022/migration/StxCty_US_ACS_2018-2022.txt',encoding='latin-1'):
    if not ln[6:9].isdigit() and ln[1:3]<'60': ab.append((ln[1:6],pd.to_numeric((ln[69:80].split() or ['0'])[0],errors='coerce')))
ab=pd.DataFrame(ab,columns=['f','n']);ab['f']=ab.f.replace({'02063':'02261','02066':'02261'});im=ab.groupby('f').n.sum().reindex(F).fillna(0)
c9=[f for f in F if f[:2]=='09'];nb=[f for f in F if f[:2] in('25','44')];im[c9]=p24[c9]*im[nb].sum()/p24[nb].sum()
print('arrivals from abroad a year M',im.sum()/1e6,(im/im.sum()*36.2e6).sort_values(ascending=False).head(12).round(-3).rename(index=NM).to_dict());z=im/im.sum()*36.2e6/p24;print('biggest rise',z.sort_values(ascending=False).head(12).round(2).rename(index=NM).to_dict())
A=pd.DataFrame(rows,columns=['to','frm','raw']);A['n']=pd.to_numeric(A.raw.str.strip().str.split().str[-1],errors='coerce')   # last item: 'District of Columbia' overruns its column
A=A[A.to.str[:2]<'60'];print(A.head(3),A.n.isna().sum(),'movers M',A.n.sum()/1e6); print('CT codes',sorted(A[A.to.str[:2]=='09'].to.unique()),'not in F',sorted(set(A.to)-set(F)))
A['to']=A.to.replace({'02063':'02261','02066':'02261'})
M=A.pivot_table(index='frm',columns='to',values='n',aggfunc='sum').reindex(columns=F).fillna(0)
if M.loc[:,[f for f in F if f[:2]=='09']].values.sum()==0:
    c9=[f for f in F if f[:2]=='09'];t=A[A.to.str[:2]=='09'].groupby('frm').n.sum();M[c9]=np.outer(t.reindex(M.index).fillna(0),(p24[c9]/p24[c9].sum()))
c9=[f for f in F if f[:2]=='09'];r4=[f for f in F if f[:2]=='44']
rate=M[r4].sum(axis=1)/p24[r4].sum();M[c9]=np.outer(rate,p24[c9]);x=M.loc['25']+M.loc['44'];x[c9]=M.loc['44',r4].sum()/p24[r4].sum()*p24[c9];M.loc['09']=x
CAP=.25
trib=pd.Series([f in set('02050 02070 02158 02164 02180 02185 02188 02290 04001 30003 30035 30085 31173 35031 38005 38079 38085 46007 46017 46031 46041 46071 46095 46102 46121 46137 55078'.split()) for f in F],F)
assert trib.sum()==27
def steer(keep,src_=None):   # keep: bool per county that may receive; full-strength change (100%)
    D={}
    for y in Y[1:]:
        e=keep[y].values&~trib.values;gr=(P[y]-P[2024]).clip(lower=0);src=gr.where((~e if src_ is None else src_.values)&~trib.values,0);by=src.groupby(st).sum()
        dl=-src.copy()
        for s,v in by.items():
            if v<=0: continue
            w=M.loc[s].values*e
            dl+=v*w/w.sum()
        cap=(P[y]*CAP).where(e,0);add=dl.clip(lower=0)      # no county may gain more than CAP of its on-trend size
        for _ in range(200):
            over=(add-cap).clip(lower=0);x=over.sum()
            if x<1: break
            add=add-over;room=(cap-add).clip(lower=0)
            for s,v in over.groupby(st).sum().items():
                if v>0: w=M.loc[s].values*(room.values>0); add+=v*w/w.sum()
        D[y]=dl.clip(upper=0)+add
    return pd.DataFrame(D)
DS=steer(srv);DD=steer({y:lo['d'] for y in Y[1:]},hi['d']);DQ=steer({y:lo['q'] for y in Y[1:]},hi['q']);dang=hi['d']
for n,D in(('stations',DS),('danger',DD),('danger+quake',DQ)):
    print(n,'moved M at 100%',(D.clip(lower=0).sum()/1e6).round(2).to_dict(),'sum',D.sum().abs().max())
    x=D[2070].sort_values();print(' lose',[(NM[f],ST[f[:2]],int(v/1e3)) for f,v in x.head(8).items()]);print(' gain',[(NM[f],ST[f[:2]],int(v/1e3)) for f,v in x.tail(10)[::-1].items()])
def met(X,y): 
    return dict(total=X.sum()/1e6,rail=X[srv[y]].sum()/1e6,dang=X[dang].sum()/1e6,fire=X[isfire].sum()/1e6,coast=X[coast].sum()/1e6,grow=(X-P[2024]).clip(lower=0).sum()/1e6,lost=(P[2024]-X).clip(lower=0).sum()/1e6,shr=int((X<P[2024]).sum()))
for y in(2050,2070):
  for n,X in(('trend',P[y]),('stations60',P[y]+.6*DS[y]),('danger60',P[y]+.6*DD[y])): print(y,n,{k:round(v,2) for k,v in met(X,y).items()})
pickle.dump(dict(im=im,heat=heat,hot=hot,trib=trib,DQ=DQ,hi=hi,lo=lo,loss=loss,avgl=avgl,L_=L_,P=P,DS=DS,DD=DD,hw=hw,srv=srv,fire=isfire,frank=frank,coast=coast,E=E,S=S,bt=bt,ok=ok,nr=nr,sp=sp,N=N,M=M,raw=out['raw'],wi=wi,act=np.log(p24/p20)/4,L=L,sth=sth,sc=sc,d=d,uvs=uvs,names=names),open(O+'model.pkl','wb'))
