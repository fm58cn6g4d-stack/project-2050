import pandas as pd,numpy as np,pyogrio,rdata,json,re,warnings;warnings.filterwarnings('ignore')
R='/home/claude/philmorefield/iclus_v3/population/inputs/raw_files/'
# Census V2024
c=pd.read_excel(R+'Census/2024/intercensal/co-est2024-pop.xlsx',header=None,skiprows=5,usecols=range(7));c.columns=['name','base','y20','y21','y22','y23','y24']
c=c[c.name.astype(str).str.startswith('.')];c.name=c.name.str[1:]
print('census',len(c),c.y20.sum(),c.y24.sum())
f=pd.read_excel(R+'USFS/RDS-2019-0041/Data/US county population and income projections by SSP.xlsx',sheet_name='SSP2 POP',header=2)
f.columns=['name','fips']+[str(x)[:4] for x in f.columns[2:]];f=f[pd.to_numeric(f.fips,errors='coerce').notna()];f.fips=f.fips.astype(int).astype(str).str.zfill(5)
print('usfs',len(f),(f.iloc[:,2:].astype(float).sum()/1e3).round(1).to_dict()); 
i=pyogrio.read_dataframe(R+'EPA/ICLUS_v2/ICLUS_v2_1_1_population.gdb',read_geometry=False)
print('iclus',len(i));print(i.sample(8,random_state=1)[['ICLUSGEOID','ICLUS_NAME','STATE','TOTALPOP10','SSP22050']])
r=rdata.read_rda('/home/claude/peterberr/us_county_hsm/Intermediate_results/CountyProjections.RData')
s=r['ss'];h=pd.DataFrame([{'fips':str(g),**{str(int(y)):p for y,p in zip(d.YEAR,d.Population)}} for g,d in zip(s.GEOID,s.data)])
print('hauer',len(h),(h.iloc[:,1:].sum()/1e6).round(1).iloc[::10].to_dict())
l=pd.read_csv('/home/claude/dl/l50.csv');l.fip=l.fip.astype(int).astype(str).str.zfill(5);print('lyme2050',len(l),l['pop'].sum())
m=h.merge(l,left_on='fips',right_on='fip');print('ratio hauer/lyme', (m['2050']/m['pop']).describe())
for n,d in dict(c=c,f=f,i=i,h=h).items(): d.to_pickle(f'/home/claude/out/{n}.pkl')
print(set(h.fips)-set(f.fips).__or__(set()) and len(set(h.fips)-set(f.fips)), len(set(f.fips)-set(h.fips)),sorted(set(f.fips)-set(h.fips))[:40],sorted(set(h.fips)-set(f.fips))[:90])
