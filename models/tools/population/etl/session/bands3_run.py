import re
import rasterio,numpy as np,pandas as pd,pickle,json,glob,re
from rasterio.features import rasterize
from scipy.spatial import cKDTree
R='/home/claude/philmorefield/iclus_v3/population/inputs/raw_files/ORNL/';O='/home/claude/out/'
G,NM,ST=pickle.load(open(O+'geo.pkl','rb'));m=pickle.load(open(O+'model.pkl','rb'));F=list(m['P'].index)
# existing transit, federal National Transit Map, Sept 2026
S=[]
for k in('4e9c3966','554c6325'):
    t=json.load(open(glob.glob(f'/tmp/claude-tool-results/*/mcp-Firecrawl-blob-*{k}.json')[0]))['rawHtml'];t=re.sub(r'</?(html|head|body|pre)[^>]*>','',t);j=json.loads(t);print(k,len(j['features']),j.get('exceededTransferLimit'));S+=[x['attributes'] for x in j['features']]
S=pd.DataFrame(S);S=S[S.stop_lat.between(17,72)&S.stop_lon.between(-180,-60)&(S.stop_lat.abs()>1)];S['sub']=S.stop_type.str.contains(r'(?:^|;)1(?:;|$)')
g_=S.assign(a=(S.stop_lat*250).round(),b=(S.stop_lon*200).round()).groupby(['a','b']).agg(lat=('stop_lat','mean'),lon=('stop_lon','mean'),sub=('sub','max'),n=('stop_name','first')).reset_index();print('stops',len(S),'distinct places',len(g_),'subway',int(g_['sub'].sum()))
cr=pd.read_csv(O+'official.csv');cr=cr[cr.part=='Commuter rail today'];g_=pd.concat([g_,pd.DataFrame(dict(lat=cr.lat,lon=cr.lon,sub=False,n=cr.station))],ignore_index=True)   # today's commuter stops belong in every network
PG=[('SODO/W Seattle: Delridge',-122.3615,47.5665),('Avalon',-122.3735,47.5637),('Alaska Junction',-122.3868,47.5611),('Denny',-122.3385,47.6185),('South Lake Union',-122.3435,47.6235),('Seattle Center',-122.3560,47.6240),('Smith Cove',-122.3760,47.6335),('Interbay',-122.3765,47.6475),('Ballard Market St',-122.3790,47.6687),('Fremont',-122.3500,47.6520),('Wallingford',-122.3340,47.6612),('West Alderwood',-122.2790,47.8290),('Ash Way',-122.2570,47.8520),('Mariner',-122.2370,47.8800),('SW Everett Industrial',-122.2700,47.9230),('SR 526/Evergreen',-122.2050,47.9230),('Everett Station',-122.1975,47.9755),('South Federal Way',-122.3130,47.2900),('Fife',-122.3560,47.2430),('Portland Avenue',-122.4090,47.2420),('Tacoma Dome',-122.4275,47.2395),('Sprague',-122.4690,47.2420),('Union',-122.4820,47.2420),('Stevens',-122.4970,47.2420),('Tacoma Community College',-122.5230,47.2430)]
PL=[('DC Metro 2056',n_,lo,la,ph<=3) for _,n_,lo,la,ph in json.load(open(O+'dc.json'))]
PX=pd.read_csv(O+'portland_years.csv');PX=PX[PX.plan=='Portland 2055 plan'];assert len(PX)==38
PL+=[('Portland 2055 plan',a,b,c,o<=2050) for a,b,c,o in zip(PX.station,PX.longitude,PX.latitude,PX.opens)]
PL+=[('Salish Sea 2050',n_,lo,la,True) for n_,lo,la in PG]+[('Salish Sea 2050','South Kirkland',-122.1970,47.6440,True),('Salish Sea 2050','Factoria',-122.1690,47.5790,False),('Salish Sea 2050','Eastgate',-122.1520,47.5800,False),('Salish Sea 2050','Issaquah',-122.0600,47.5420,False)]
PL=pd.DataFrame(PL,columns=['plan','n','lon','lat','by50']);PL['opens']=0;PL.loc[PL.plan=='Portland 2055 plan','opens']=PX.opens.values;print(PL.groupby('plan').agg(n=('n','size'),by50=('by50','sum')))
# tract centers and risk
C=pd.read_csv(O+'cenpop.csv',dtype=str,encoding='utf-8-sig');C.columns=[c.strip().lstrip('\ufeff') for c in C.columns];C['id']=C.STATEFP+C.COUNTYFP+C.TRACTCE;C=C[C.STATEFP<'60'];C['LATITUDE']=C.LATITUDE.astype(float);C['LONGITUDE']=C.LONGITUDE.astype(float)
TX=open(glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-device_bash-rqajmpxtqlap*.txt')[0]).read();assert 'END' in TX
hi={}
for l in TX.split('\n'):
    if re.match(r'^\d{5}:',l):
        k_,v=l.split(':')
        for x in v.split(','): hi[k_+x[:6]]=(int(x[6]),int(x[7]),x[8:10],int(x[10:]))
ct_={k_[:2]+k_[5:]:v for k_,v in hi.items() if k_[:2]=='09'}
get=lambda i:hi.get(i) or (ct_.get(i[:2]+i[5:]) if i[:2]=='09' else None) or (0,0,'',0)
G_=[get(i) for i in C.id];C['pd']=[g[0] for g in G_];C['pq']=[g[1] for g in G_];C['hz']=[g[2] for g in G_];C['rt']=[g[3]/10 for g in G_]
rr={}
for l in open(O+'tractrate.txt'):
    if re.match(r'^\d{5}:',l):
        a_,v=l.strip().split(':')
        for x in v.split(','): rr[a_+x[:6]]=(int(x[6:8])/10,int(x[8:10])/10)
rc={k_[:2]+k_[5:]:v for k_,v in rr.items() if k_[:2]=='09'};g2=[rr.get(i) or (rc.get(i[:2]+i[5:]) if i[:2]=='09' else None) or (9,9) for i in C.id]
miss=sum(1 for a,b in zip(g2,C.pq) if a==(9,9) and b);print('flagged without a rate',miss)
C['rt']=[x[0] if x!=(9,9) else r_ for x,r_ in zip(g2,C.rt)];C['pd']=[int(a and x[0]>=1) for a,x in zip(C.pd,g2)];C['pq']=[int(a and x[1]>=1) for a,x in zip(C.pq,g2)]
sl=pd.read_pickle(O+'cmra_t.pkl').set_index('GEOID').RCP45LATE_MEAN_SLR.fillna(0).clip(lower=0);own=set(C.id);sp=sl[~sl.index.isin(own)];sb=sp.groupby(sp.index.str[:9]).mean()   # old tracts since split or renumbered: siblings share the average
C['sl']=C.id.map(sl);un=C.sl.isna();C.loc[un,'sl']=C.id[un].str[:9].map(sb);C['sl']=C.sl.fillna(0);print('slr tracts',int((C.sl>=10).sum()),'via parent',int((un&(C.sl>0)).sum()))
C['p']=C.POPULATION.astype(float);C['d']=((C.pd==1)|(C.sl>=10)).astype(int);C['q']=((C.pq==1)|(C.pd==1)|(C.sl>=10)).astype(int);C['r']=C.d+2*C.q
print('people M  past',C.p[C.pd==1].sum()/1e6,'slr>=10',C.p[C.sl>=10].sum()/1e6,'union d',C.p[C.d==1].sum()/1e6,'q',C.p[C.q==1].sum()/1e6,'slr proportional',(C.p*C.sl).sum()/1e8,'slr only',C.p[(C.sl>=10)&(C.pd==0)].sum()/1e6)
C['cf']=C.STATEFP+C.COUNTYFP;C['cf']=C.cf.replace({'02063':'02261','02066':'02261'});C.to_pickle(O+'tracts.pkl')
def xyz(lo,la): lo,la=np.radians(np.asarray(lo,float)),np.radians(np.asarray(la,float));return np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]*3958.8
g={}
for y in(2030,2050):
    d=rasterio.open(f'{R}LandCast {y}/population/landcast{y}');a=d.read(1).astype('f4');a[(a<0)|(a==d.nodata)]=0;g[y]=a;T=d.transform
ids=[f for f in F if f[:2] not in('02','15') and not G[f].is_empty]
z=rasterize([(G[f],i+1) for i,f in enumerate(ids)],out_shape=a.shape,transform=T,dtype='int32');r,c=np.nonzero(((g[2030]>0)|(g[2050]>0))&(z>0));k=z[r,c]-1
lon=T[2]+(c+.5)*T[0];lat=T[5]+(r+.5)*T[4];p=xyz(lon,lat);area=(T[0]*69.17)*np.cos(np.radians(lat))*(abs(T[4])*69.0)
ri=C.r.values[cKDTree(xyz(C.LONGITUDE,C.LATITUDE)).query(p,workers=2)[1]]
st=m['d']['st'];w=g[2030][r,c];print('grid share in high-risk d',w[(ri&1)>0].sum()/w.sum(),'q',w[(ri&2)>0].sum()/w.sum())
def dist(on,mx): s=np.array([(x['lon'],x['lat']) for i,x in enumerate(st) if m['sth'][on].get(i,9999)<=mx]);return cKDTree(xyz(s[:,0],s[:,1])).query(p,workers=2)[0]
out={'transit':g_,'planned':PL}
def lt(on): e=PL[PL.by50] if on else PL;return np.r_[g_.lon,e.lon],np.r_[g_.lat,e.lat]
for net,on in((50,1),(70,0)):
    dt=cKDTree(xyz(*lt(on))).query(p,workers=2)[0]
    dh=dist(on,60);df=dist(on,30);da=np.minimum(dh,dt);b=np.select([df<=1,dh<=1,dt<=1,da<=3,da<=10,da<=25],[0,1,2,3,4,5],6);nr=b<=2
    for y in(2030,2050):
        w=g[y][r,c];q=np.zeros((len(ids),7));np.add.at(q,(k,b),w);out[net,y]=pd.DataFrame(q,index=ids);print(net,y,(q.sum(0)/q.sum()).round(4))
        for h,bit in(('d',1),('q',2)):
            v=np.zeros(len(ids));np.add.at(v,k,w*(nr&((ri&bit)>0)));out[net,y,h]=pd.Series(v,ids)
    v=np.zeros(len(ids));np.add.at(v,k,area*nr);out[net,'area']=pd.Series(v,ids)
    for h,bit in(('d',1),('q',2)): v=np.zeros(len(ids));np.add.at(v,k,area*(nr&((ri&bit)>0)));out[net,'area',h]=pd.Series(v,ids)
    w=g[2030][r,c];print('near people in high-risk d',w[nr&((ri&1)>0)].sum()/w[nr].sum(),'q',w[nr&((ri&2)>0)].sum()/w[nr].sum())
dh=dist(50==50,60);df=dist(True,30);sg={};pc=['41051','41067','41005','53011','41009','53015','41047','41071','53059'];ki=[ids.index(f) for f in pc]
for s0 in(0,2031,2036,2038,2040,2042):
    e=PL[PL.by50&(PL.opens<=s0)];dt=cKDTree(xyz(np.r_[g_.lon,e.lon],np.r_[g_.lat,e.lat])).query(p,workers=2)[0]
    da=np.minimum(dh,dt);b=np.select([df<=1,dh<=1,dt<=1,da<=3,da<=10,da<=25],[0,1,2,3,4,5],6);nr=b<=2;o={}
    for y in(2030,2050): q=np.zeros((len(ids),7));np.add.at(q,(k,b),g[y][r,c]);o[y]=pd.DataFrame(q,index=ids).loc[pc]
    for h,bit in(('',3),('d',1),('q',2)):
        ok=nr if h=='' else nr&((ri&bit)>0)
        for nm,ww in(('area',area),('w',g[2030][r,c])): v=np.zeros(len(ids));np.add.at(v,k,ww*ok);o[nm+h]=pd.Series(v,ids).loc[pc]
    sg[s0]=o
out['stages']=sg
tr=cKDTree(xyz(C.LONGITUDE,C.LATITUDE));rows=[]
def lk(lo,la): return C.iloc[tr.query(xyz([lo],[la]))[1][0]]
for i_,x in enumerate(st):
    h=m['sth'][0].get(i_,9999);h5=m['sth'][1].get(i_,9999)
    if h>60 or not m['sc'][i_]: continue
    c_=lk(x['lon'],x['lat']);rows.append(dict(kind='National rail',n=x['n'],f=m['sc'][i_],lon=x['lon'],lat=x['lat'],hw=h,by50=int(h5<=60),d=c_.d,q=c_.q,pd=c_.pd,hz=c_.hz,rt=c_.rt,sl=c_.sl))
for _,x in PL.iterrows():
    c_=lk(x.lon,x.lat);rows.append(dict(kind=x.plan,n=x.n,f=c_.cf,lon=x.lon,lat=x.lat,hw=0,by50=int(x.by50),opens=int(x.opens),d=c_.d,q=c_.q,pd=c_.pd,hz=c_.hz,rt=c_.rt,sl=c_.sl))
Z=pd.DataFrame(rows);Z.to_pickle(O+'stations.pkl');print(Z.groupby('kind').agg(n=('n','size'),risky=('d','sum'),q=('q','sum')));print(Z[Z.d==1].hz.str[0].value_counts().to_dict(),'slr only',int(((Z.d==1)&(Z.pd==0)).sum()))
idx=STRt=None
import shapely;from shapely.strtree import STRtree
tt=STRtree([G[f] for f in ids]);tc=set()
for a_,b_ in zip(*lt(0)):
    h=[ids[j] for j in tt.query(shapely.Point(a_,b_)) if G[ids[j]].covers(shapely.Point(a_,b_))];tc.update(h[:1])
out['tcounty']=tc;print('counties with transit',len(tc))
pickle.dump(out,open(O+'bands3.pkl','wb'))
