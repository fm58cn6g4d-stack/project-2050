import pandas as pd,numpy as np,json,glob,pyogrio,re
from shapely.geometry import shape,Point,Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely import make_valid
from shapely.strtree import STRtree
O='/home/claude/out/';R='/home/claude/philmorefield/iclus_v3/population/inputs/raw_files/'
T=json.load(open('/home/claude/dl/atlas/package/counties-10m.json'))
sx,sy=T['transform']['scale'];tx,ty=T['transform']['translate']
arcs=[(np.cumsum(np.array(a),0)*[sx,sy]+[tx,ty]) for a in T['arcs']]
def ring(r):
    p=[]
    for k in r:
        a=arcs[k] if k>=0 else arcs[~k][::-1]; p.extend(a.tolist()[1:] if p else a.tolist())
    return p
def geom(g):
    ps=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
    return make_valid(MultiPolygon([Polygon(ring(q[0]),[ring(h) for h in q[1:] if len(ring(h))>3]) for q in ps if len(ring(q[0]))>3]))
G={g['id']:geom(g) for g in T['objects']['counties']['geometries'] if g['id'][:2]<'60'}
NM={g['id']:g['properties']['name'] for g in T['objects']['counties']['geometries']}
ST={g['id']:g['properties']['name'] for g in T['objects']['states']['geometries']}
print('atlas',len(G),'empty',[(k,NM[k]) for k,g in G.items() if g.is_empty])
c=pd.read_pickle(O+'c.pkl')
def norm(s):
    s=s.lower().replace('ñ','n').replace('.','').replace("'",'').replace('saint ','st ').replace('sainte ','ste ')
    return re.sub(r'\s+','',s)
suf=r' (County|Parish|city|City and Borough|Borough|Census Area|Municipality)$'
look={}
for _,x in c.iterrows():
    n,s=x['name'].rsplit(', ',1)
    city=n.endswith(' city')
    look[(s,norm(re.sub(suf,'',n)),city)]=x
rows={};miss=[]
ct20={'09001':957419,'09003':899498,'09005':185186,'09007':164245,'09009':864835,'09011':268555,'09013':149788,'09015':116418}
ctb=c[c.name.str.endswith(', Connecticut')]
for f,n in NM.items():
    if f[:2]>='60': continue
    s=ST[f[:2]]
    if s=='Connecticut':
        k=ct20[f]/sum(ct20.values()); rows[f]=(ctb.y20.sum()*k,ctb.y24.sum()*k); continue
    big=int(f[2:])>=500 and s in('Virginia','Maryland','Missouri')
    x=look.get((s,norm(n),big))
    if x is None: x=look.get((s,norm(n),not big))
    if x is None: miss.append((f,n)); continue
    rows[f]=(x.y20,x.y24)
ch=c[c.name.str.contains('Chugach|Copper River')]; 
print('unmatched',miss)
if '02261' not in rows: rows['02261']=(ch.y20.sum(),ch.y24.sum())
B=pd.DataFrame(rows,index=['p20','p24']).T.sort_index(); print(len(B),B.sum(), c[['y20','y24']].sum().tolist())
# --- sources as growth series
yrs=[2020,2030,2040,2050,2060,2070]
h=pd.read_pickle(O+'h.pkl').set_index('fips');h=h.rename(index={'46113':'46102','02270':'02158'})
H=h[[str(y) for y in(2020,2030,2040,2050,2060)]].astype(float);H.columns=yrs[:5]; H[2070]=H[2060]*np.exp(np.log(H[2060]/H[2050]))
u=pd.read_pickle(O+'f.pkl').set_index('fips').iloc[:,1:].astype(float)*1000;u=u.rename(index={'46113':'46102'})[[str(y) for y in yrs]];u.columns=yrs
comb={'51901':'003 540','51903':'005 580','51907':'015 790 820','51909':'019','51911':'031 680','51913':'035 640','51918':'053 570 730','51919':'059 600 610','51921':'069 840','51923':'081 595','51929':'089 690','51931':'095 830','51933':'121 750','51939':'143 590','51941':'149 670','51942':'153 683 685','51944':'161 775','51945':'163 530 678','51947':'165 660','51949':'175 620','51951':'177 630','51953':'191 520','51955':'195 720','51958':'199 735'}
grp={f:[f] for f in u.index}
for k,v in comb.items(): grp[k]=['51'+a for a in v.split()]
grp['55901']=['55115','55078'];grp['04027']=['04027','04012'];grp['08013']=['08013','08014'];grp['35061']=['35061','35006']
ui={m:k for k,v in grp.items() for m in v}
i=pyogrio.read_dataframe(R+'EPA/ICLUS_v2/ICLUS_v2_1_1_population.gdb'); print(i.crs)
i=i.to_crs(4326) if i.crs and i.crs.to_epsg()!=4326 else i
tr=STRtree(list(i.geometry)); 
IC=i[['SSP2%d'%y for y in yrs]].astype(float);IC.columns=yrs
ii={};bad=[]
for f,g in G.items():
    if f[:2] in('02','15') : continue
    if g.is_empty: bad.append(f); continue
    p=g.representative_point(); hit=[k for k in tr.query(p) if i.geometry.iloc[k].covers(p)]
    ii[f]=hit[0] if hit else int(tr.nearest(p))
print('bad',bad);B['ic']=pd.Series(ii);B['us']=pd.Series(ui)
print('no usfs',B[B.us.isna()].index[:50].tolist()[:40],'no hauer',[f for f in B.index if f not in H.index],'no iclus',B.ic.isna().sum())
mc=i.ICLUS_NAME.values
B['icn']=[mc[int(k)] if k==k else '' for k in B.ic]
B.to_pickle(O+'B.pkl');H.to_pickle(O+'H.pkl');u.to_pickle(O+'U.pkl');IC.to_pickle(O+'IC.pkl')
import pickle;pickle.dump((G,NM,ST),open(O+'geo.pkl','wb'))
# check counties vs iclus 2010-ish: sum of counties by unit vs iclus 2020
s=B.groupby('ic').p20.sum();r=(IC.loc[s.index.astype(int),2020].values/s.values);print('iclus2020/census2020 ratio quantiles',np.quantile(r,[.01,.05,.25,.5,.75,.95,.99]))
s=B.groupby('us').p20.sum();r=(u.loc[s.index,2020].values/s.values);print('usfs ratio',np.quantile(r,[.01,.05,.25,.5,.75,.95,.99]))
r=(H.loc[[f for f in B.index if f in H.index],2020]/B.p20).dropna();print('hauer ratio',np.quantile(r,[.01,.05,.25,.5,.75,.95,.99]))
