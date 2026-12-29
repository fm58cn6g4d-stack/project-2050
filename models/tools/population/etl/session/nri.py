import pandas as pd,numpy as np,pickle
O='/home/claude/out/'
d=pd.read_csv('/home/claude/nri/c/NRI_Table_Counties.csv',dtype={'STCOFIPS':str},low_memory=False).set_index('STCOFIPS')
hz=['IFLD','CFLD','HRCN','ERQK','WFIR','HWAV','CWAV','TRND','SWND','HAIL','LTNG','WNTW','ISTM','LNDS','TSUN','VLCN','AVLN']
X=pd.DataFrame({'pop':d.POPULATION})
for h in hz:
    X[h]=d.get(h+'_EALB',pd.Series(0.,d.index)).fillna(0)+d.get(h+'_EALPE',pd.Series(0.,d.index)).fillna(0)
print('check vs composite',X[hz].sum().sum()/1e9,(d.EAL_VALB+d.EAL_VALPE).sum()/1e9)
ct={'09001':['09120','09190'],'09003':['09110'],'09005':['09160'],'09007':['09130'],'09009':['09170','09140'],'09011':['09180'],'09013':['09110'],'09015':['09150']}
for k,v in ct.items(): X.loc[k]=X.loc[v].sum()
if '02261' not in X.index: X.loc['02261']=X.loc[[i for i in('02063','02066') if i in X.index]].sum()
P=pickle.load(open(O+'model.pkl','rb'));F=P['P'].index;print('missing',[f for f in F if f not in X.index])
X=X.reindex(F);L=X[hz].div(X['pop'].clip(lower=1),axis=0);L['tot']=L.sum(axis=1);L['pop']=X['pop']
L.to_pickle(O+'nri.pkl')
if __name__=='__main__':
    p24=P['P'][2024];nat=(L.tot*p24).sum()/p24.sum();print('national $/person',nat,{h:round((L[h]*p24).sum()/p24.sum(),1) for h in hz})
    NM=pickle.load(open(O+'geo.pkl','rb'))
    n=lambda f:NM[1][f]+','+NM[2][f[:2]]
    for t in(1.5,2,2.5,3): k=L.tot>=t*nat;print(t,'x',int(k.sum()),round(p24[k].sum()/1e6,1),round(p24[k].sum()/p24.sum(),3))
    k=L.tot>=2*nat;top=L[hz].idxmax(axis=1);print(top[k].value_counts().to_dict());print('pop by top',(p24[k].groupby(top[k]).sum()/1e6).round(1).to_dict())
    print('biggest flagged',[(n(f),round(L.tot[f]),top[f]) for f in p24[k].sort_values(ascending=False).index[:40]])
    print('sel',[(n(f),round(L.tot[f]),{h:round(L[h][f]) for h in hz if L[h][f]>40}) for f in('04013','32003','48201','12086','12095','12071','06037','06075','53033','11001','49035','48029','22071','37021','06007','46102','36061')])
    t=pd.read_csv('/home/claude/nri/t/NRI_Table_Tribal_Counties.csv',dtype={'STCOFIPS':str},low_memory=False)
    print(t.HIFLD_TYPE.value_counts(dropna=False).head(12),t.FEDREG2020.astype(str).str[:30].value_counts().head(4),t.JURS_TYPE.value_counts(dropna=False).head(10));print(t.STCOFIPS.nunique())
    T=P['trib'];z=t[t.STCOFIPS.isin(T.index[T])].groupby('STCOFIPS').HIFLD_AREA.apply(lambda s:list(set(map(str,s)))[:3]);print({n(f):z.get(f,'NOT IN TABLE') for f in T.index[T]})
