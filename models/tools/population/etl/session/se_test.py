# How much does the Southeast result depend on which lines run hourly? 100% station shares, 2050. Changes no output.
src=open('/home/claude/src/official_bands.py').read()
import re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src[:src.index("out['DS']=")])
base=set(out[50,'served']);near=lambda pts:{x for x in(cty(lo,la) for la,lo in pts) if x}
q=lambda names:{f for n in names for f in Q[(Q.station==n)].f.dropna()}
CA=q(['Charlotte, NC','Spartanburg, SC','Greenville, SC','Atlanta, GA'])|{'45045','45083'}
PI=q(['Raleigh, NC','Cary, NC','Durham, NC','Burlington, NC','Greensboro, NC','High Point, NC','Salisbury, NC','Kannapolis, NC','Charlotte, NC'])
SL=PI|near([(35.98,-78.51),(36.33,-78.40)])|q(['Petersburg, VA','Richmond, VA'])
VA=q(['Richmond, VA','Ashland, VA','Fredericksburg, VA','Quantico, VA','Woodbridge, VA','Alexandria, VA'])
AS=q(['Macon, GA','Griffin, GA','Savannah, GA'])
nm=pd.read_csv('/home/claude/page/counties.csv',dtype=str).set_index('fips')['name']
print({k:[nm.get(f) for f in sorted(v-base)] for k,v in dict(CA=CA,PI=PI,SL=SL,VA=VA,AS=AS).items()})
def run(x):
    out[50,'served']=base|x;d=steer(2050);return (d.groupby(stt).sum()/1e6).round(2),d
T={}
for k,v in {'draft':set(),'+Charlotte-Atlanta':CA,'+Raleigh-Charlotte':PI,'+S-Line,R-C':SL,'+DC-Richmond':VA,'CA+SL+VA':CA|SL|VA,'all+Atl-Sav':CA|SL|VA|AS}.items(): T[k],d=run(v)
T=pd.DataFrame(T).loc[['37','13','45','51','47','12','01','48','06','42','24','36']];T.index='NC GA SC VA TN FL AL TX CA PA MD NY'.split();print(T.to_string());print('check draft equals live',np.abs(run(set())[1]-pickle.load(open(O+'official.pkl','rb'))['DS'][2050]).max())
s=run(set())[1]
for k in('37','13','45'):
    z=s[stt==k].sort_values();print(k,[(nm[f],round(v/1e3)) for f,v in z.head(7).items()],'| up',[(nm[f],round(v/1e3)) for f,v in z.tail(3).items()])
