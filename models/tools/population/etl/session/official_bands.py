import pickle,numpy as np,pandas as pd
src=open('/home/claude/src/bands3_run.py').read();exec(src[:src.index('def dist(')])
Q=pd.read_csv(O+'official.csv');out={}
def kd(e): return cKDTree(xyz(e.lon,e.lat)).query(p,workers=2)[0]
import shapely;from shapely.strtree import STRtree
gid=[f for f in F if not G[f].is_empty];tt=STRtree([G[f] for f in gid])
def cty(lo,la):
    q=shapely.Point(lo,la);k=[gid[j] for j in tt.query(q) if G[gid[j]].covers(q)];j=int(tt.nearest(q));return k[0] if k else (gid[j] if G[gid[j]].distance(q)<.05 else None)
Q['f']=[cty(a,b) for a,b in zip(Q.lon,Q.lat)];print('no county',Q[Q.f.isna()].station.tolist());sub=[cty(a,b) for a,b in zip(g_.lon,g_.lat)]
for net,lim in((50,2050),(70,2070)):
    e=Q[Q.opens<=lim];loc=pd.concat([e[e.service=='local'][['lon','lat']],g_[['lon','lat']]]);dh=kd(e[e.service=='hourly']);dw=kd(e[e.service=='few']);dt=kd(loc)
    da=np.minimum(np.minimum(dh,dw),dt);b=np.select([dh<=1,dt<=1,dw<=1,da<=3,da<=10,da<=25],[0,2,1,3,4,5],6);nr=b<=2;st_=(b==0)|(b==2)
    for y in(2030,2050):
        q=np.zeros((len(ids),7));np.add.at(q,(k,b),g[y][r,c]);out[net,y]=pd.DataFrame(q,index=ids);print(net,y,(q.sum(0)/q.sum()).round(4))
    v=np.zeros(len(ids));np.add.at(v,k,area*st_);out[net,'area']=pd.Series(v,ids)
    for h,bit in(('d',1),('q',2)):
        v=np.zeros(len(ids));np.add.at(v,k,area*(st_&((ri&bit)>0)));out[net,'area',h]=pd.Series(v,ids)
        v=np.zeros(len(ids));np.add.at(v,k,g[2050 if net==70 else 2030][r,c]*(nr&((ri&bit)>0)));out[net,'w',h]=pd.Series(v,ids)
    out[net,'served']=set(e[e.service!='few'].f.dropna())|set(x for x in sub if x)
    out[net,'nat']={'hourly':set(e[e.service=='hourly'].f.dropna()),'few':set(e[e.service=='few'].f.dropna())}
    N=e[e.service=='hourly'];z={}
    for f in ids:
        c0=G[f].centroid;a,o=np.radians(c0.y),np.radians(c0.x);la,lo=np.radians(N.lat.values),np.radians(N.lon.values);h=np.sin((la-a)/2)**2+np.cos(a)*np.cos(la)*np.sin((lo-o)/2)**2;j=int(h.argmin());z[f]=(N.station.iloc[j].split(', ')[0],round(2*3958.8*np.arcsin(np.sqrt(h[j]))))
    out[net,'near']=z
pj=Q[(Q.service=='local')&(Q.part!='Commuter rail today')];out['lp']=pj.groupby('f').size();out['tr']=set(x for x in sub if x)|set(pj.f.dropna());out['Q']=Q
# steering, same rule as the maximum network
P,M,trib=m['P'],m['M'],m['trib'];stt=pd.Series([f[:2] for f in F],F);p24=P[2024];CAP=.25
def steer(y):
    e=pd.Series([f in out[50 if y<=2050 else 70,'served'] for f in F],F).values&~trib.values;gr=(P[y]-p24).clip(lower=0);so=gr.where(~e&~trib.values,0);by=so.groupby(stt).sum();dl=-so.copy()
    for s,v in by.items():
        if v>0: w=M.loc[s].values*e;dl+=v*w/w.sum()
    cap=(P[y]*CAP).where(e,0);ad=dl.clip(lower=0)
    for _ in range(200):
        ov=(ad-cap).clip(lower=0)
        if ov.sum()<1: break
        ad=ad-ov;room=(cap-ad).clip(lower=0)
        for s,v in ov.groupby(stt).sum().items():
            if v>0: w=M.loc[s].values*(room.values>0);ad+=v*w/w.sum()
    return dl.clip(upper=0)+ad
out['DS']=pd.DataFrame({y:steer(y) for y in(2030,2040,2050,2060,2070)});print('moved at 100%',(out['DS'].clip(lower=0).sum()/1e6).round(1).to_dict(),'served',len(out[50,'served']),len(out[70,'served']),'share of people',round(p24[[f in out[50,'served'] for f in F]].sum()/p24.sum(),2))
pickle.dump(out,open(O+'official.pkl','wb'))
