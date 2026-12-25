"""Transmission lines for the map (HIFLD copy on ArcGIS, 230 kV and up). Drawn as geography only, never used for transfer capacity."""
import json, subprocess, urllib.parse, concurrent.futures as cf, os
from common import *
U='https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/US_Electric_Power_Transmission_Lines/FeatureServer/0/query'
def get(off):
    q=urllib.parse.urlencode(dict(where='VOLTAGE>=230',outFields='VOLTAGE,VOLT_CLASS,STATUS,OWNER',returnGeometry='true',outSR='4326',geometryPrecision=3,maxAllowableOffset=.01,f='json',resultOffset=off,resultRecordCount=1000,orderByFields='OBJECTID_1' if os.environ.get('OID1') else 'OBJECTID'))
    r=subprocess.run(['curl','-s','--max-time','60','--retry','3',U+'?'+q],capture_output=True,text=True).stdout; return json.loads(r)
r0=get(0)
if 'error' in r0: os.environ['OID1']='1'; r0=get(0)
print(r0.get('error'), len(r0.get('features',[])))
with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(get,range(0,12000,1000)))
fs=[f for r in R for f in r.get('features',[])]; print(len(fs))
out=[[round(f['attributes']['VOLTAGE']),[[[round(x,2),round(y,2)] for x,y in p] for p in f['geometry']['paths']]] for f in fs if f.get('geometry') and f['attributes']['VOLTAGE']<1200]
json.dump(out,open(RAW+'/lines.json','w'),separators=(',',':')); print(len(out), os.path.getsize(RAW+'/lines.json')/1e6)
