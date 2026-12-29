# county age groups and people per home, 2024-2050 (Hamilton-Perry on Census V2025, fitted to On trend and CBO age shares)
import pandas as pd,numpy as np,glob,pickle,openpyxl
O='/home/claude/out/';m=pickle.load(open(O+'model.pkl','rb'));P=m['P'];F=P.index;R='/home/claude/philmorefield/iclus_v3/population/inputs/raw_files/'
d=pd.read_csv(glob.glob('/tmp/claude-tool-results/*/*2480cc3a.csv')[0],encoding='latin-1',low_memory=False)
A='04 59 1014 1519 2024 2529 3034 3539 4044 4549 5054 5559 6064 6569 7074 7579 8084 85PLUS'.split();col=[f'AGE{a}_TOT' for a in A]
d['f']=d.STATE.astype(int).astype(str).str.zfill(2)+d.COUNTY.astype(int).astype(str).str.zfill(3);print(sorted(d.YEAR.unique()))
def yr(y):
    x=d[d.YEAR==y].set_index('f')[col].astype(float);x.columns=range(18)
    # Connecticut planning regions -> old counties by share; Alaska
    ct=[i for i in x.index if i[:2]=='09']
    if ct and '09110' in ct:
        mp={'09110':{'09003':.92,'09013':.08},'09120':{'09001':1},'09130':{'09007':1},'09140':{'09009':1},'09150':{'09015':1},'09160':{'09005':1},'09170':{'09009':1},'09180':{'09011':1},'09190':{'09001':1}}
        new={}
        for r,t in mp.items():
            for c,s in t.items(): new[c]=new.get(c,0)+x.loc[r]*s
        x=pd.concat([x.drop(ct),pd.DataFrame(new).T])
    ak=[i for i in('02063','02066') if i in x.index]
    if ak: x.loc['02261']=x.loc[ak].sum();x=x.drop(ak)
    return x.reindex(F)
a20,a24,a25=yr(2),yr(6),yr(7);print('missing',a24[a24[0].isna()].index.tolist(),a24.sum().sum()/1e6)
st=F.str[:2]
# survival-and-move ratios over five years
def ratio(n,o): r=n/o;return r
S20,S25=a20.groupby(st).sum(),a25.groupby(st).sum()
CCR=pd.DataFrame(index=F,columns=range(18),dtype=float);p=a25.sum(axis=1)
w=(p/(p+8000)).values
for g in range(1,18):
    o=a20[g-1] if g<17 else a20[16]+a20[17];n=a25[g];so=S20[g-1] if g<17 else S20[16]+S20[17]
    r=(n/o.replace(0,np.nan)).fillna(1);sr=(S25[g]/so).reindex(st).values
    CCR[g]=np.clip(r*w+sr*(1-w),sr*.5,sr*2)
cw=a25[0]/a25[[4,5,6,7,8]].sum(axis=1)
# national ages: CBO
wb=openpyxl.load_workbook(R+'CBO/57059-2025-09-Demographic-Projections/57059-2025-09-Demographic-Projections.xlsx',read_only=True)
ro=list(wb.worksheets[8].iter_rows(values_only=True));hd=ro[11] if ro[11][1]==0 or str(ro[11][1])=='0' else ro[10]
nat={}
for i,x in enumerate(ro):
    if x[0] is not None and str(x[0]).strip().isdigit():
        y=int(x[0]);v=np.array([float(c or 0) for c in x[1:102]]);nat[y]=nat.get(y,0)+v
def bands(v): return np.array([v[5*i:5*i+5].sum() for i in range(17)]+[v[85:].sum()])
assert abs(nat[2030].sum()/1e3-346)<15,nat[2030].sum()
sh={y:bands(nat[y])/nat[y].sum() for y in nat};base=a25.sum().values/a25.sum().sum()
adj=base/sh[2025];print('CBO vs Census 2025 by age',np.round(adj,3))
def target(y): t=sh[y]*adj;return t/t.sum()
tot={2025:None}
def ptot(y):
    k=[2024,2030,2040,2050];return np.array([np.interp(y,k,P.loc[f,k].astype(float)) for f in F])
X={2024:a24.mul(P[2024]/a24.sum(axis=1),axis=0)};cur=a25.copy()
for y in(2030,2035,2040,2045,2050):
    n=pd.DataFrame(0.,index=F,columns=range(18))
    for g in range(1,17): n[g]=cur[g-1]*CCR[g]
    n[17]=(cur[16]+cur[17])*CCR[17]
    n[0]=cw*n[[4,5,6,7,8]].sum(axis=1)
    ct=ptot(y);at=target(y)*ct.sum()
    for _ in range(200):
        n=n.mul(at/n.sum().values,axis=1);n=n.mul(ct/n.sum(axis=1).values,axis=0)
    cur=n;X[y]=n
    print(y,'65+ share',round(n[[13,14,15,16,17]].sum().sum()/n.sum().sum(),4),'fit',np.abs(n.sum().values/at-1).max())
# people per home: national householder rates by age (ACS 2024), each county scaled to its own 2024 size
ow=dict(zip('15 25 35 45 55 60 65 75 85'.split(),[830779,8151235,14448482,15568774,8374460,9696071,17098173,9620870,2846662]));rn=dict(zip(ow,[4373455,12011485,9185356,6673180,2894130,2925013,4476344,2441983,1120694]))
N24=a24.sum().values;g={'15':[3,4],'25':[5,6],'35':[7,8],'45':[9,10],'55':[11],'60':[12],'65':[13,14],'75':[15,16],'85':[17]}
hr=np.zeros(18)
for k,b in g.items(): hr[b]=(ow[k]+rn[k])/N24[b].sum()
print('householder rate',np.round(hr,3))
h=pd.read_csv(O+'acs.csv',dtype={'f':str}).set_index('f')
ct={'09001':['09120','09190'],'09003':['09110'],'09005':['09160'],'09007':['09130'],'09009':['09170','09140'],'09011':['09180'],'09013':['09110'],'09015':['09150'],'02261':['02063','02066']}
for k,v in ct.items():
    if k not in h.index: h.loc[k]=h.loc[v].mean()
h=h.reindex(F);s0=h.pph.fillna(2.5);im={y:(X[y]*hr).sum(axis=1)/X[y].sum(axis=1) for y in X}
H=pd.DataFrame({y:s0*im[2024]/im[y] for y in(2024,2030,2040,2050)})
for y in H: print(y,'people per home',round(P[y].sum()/(P[y]/H[y]).sum(),3))
G={'k':range(0,4),'y':range(4,7),'m':range(7,13),'o':range(13,16),'e':[16,17]}   # under 20, 20-34, 35-64, 65-79, 80+
Z=pd.DataFrame({f'a{n}{y%100}':X[y][list(b)].sum(axis=1) for y in(2024,2030,2040,2050) for n,b in G.items()})
print((Z.sum()/1e6).round(1).to_dict());print(H[2050].describe(),(H[2050]-H[2024]).describe())
pickle.dump(dict(Z=Z,H=H,h=h,X=X),open(O+'ages.pkl','wb'))
