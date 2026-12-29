# DRAFT stand-in for the official Project 2050 rail plan, for population estimates only. Not a plan.
# Base: today's Amtrak, commuter, subway and light rail stations (federal data). New towns and dates: repo corridor files. Town choices are ours (estimated).
import json,glob,re,pandas as pd,numpy as np
O='/home/claude/out/';J=lambda k:json.loads(re.sub(r'</?(html|head|body|pre)[^>]*>','',json.load(open(glob.glob(f'/tmp/claude-tool-results/*/*{k}.json')[0]))['rawHtml']))
F=lambda k:pd.DataFrame([x['attributes'] for x in J(k)['features']])
cm=pd.concat([F('51fe74ab'),F('aa468711')]);cm=cm[cm.stop_lat.between(17,72)&cm.stop_lon.between(-180,-60)];assert not J('aa468711').get('exceededTransferLimit')
cm=cm.assign(a=(cm.stop_lat*250).round(),b=(cm.stop_lon*200).round()).drop_duplicates(['a','b'])
am=F('ab3d796a');am=am[(am.StnType=='TRAIN')&~am.State.isin(['ON','QC','BC'])&~am.StationName.str.contains('Festival|State Fair|Allensworth')]
P=json.load(open(O+'planner.json'))['st'];R=[]
def geo(n,s):
    c=[x for x in P if x['s']==s and (x['b']==n or x['n']==n)] or [x for x in P if x['s']==s and (n in x['b'] or n in x['n'])]
    if c: return c[0]['lat'],c[0]['lon']
    q=am[(am.StationName.str.startswith(n))&(am.State==s)];return (q.lat.iloc[0],q.lon.iloc[0]) if len(q) else MAN.get(n+'|'+s)
MAN={k:v for k,v in zip('College Station|TX;Hesperia|CA;Marion|NC;King City|CA;Soledad|CA;Kings Mountain|NC;Geneseo|IL;Mansfield|OH;Beaumont|CA;Loma Linda|CA;Radford|VA;Wytheville|VA;Harrington|DE;Fuquay-Varina|NC;Lillington|NC;Ruston|LA;Seymour|IN;Menomonie|WI;Cambridge|MN;Superior|WI;Casa Grande|AZ;Wiscasset|ME;San Ysidro|CA;Red Bluff|CA;Neenah|WI;The Dalles|OR;Plymouth|IN;Morris|IL'.split(';'),
 [(30.61,-96.31),(34.43,-117.30),(35.684,-82.009),(36.213,-121.126),(36.425,-121.326),(35.245,-81.341),(41.448,-90.154),(40.758,-82.515),(33.929,-116.977),(34.048,-117.261),(37.132,-80.576),(36.948,-81.085),(38.924,-75.578),(35.584,-78.800),(35.399,-78.816),(32.523,-92.638),(38.959,-85.890),(44.876,-91.919),(45.573,-93.224),(46.721,-92.104),(32.880,-111.757),(44.003,-69.666),(32.545,-117.030),(40.178,-122.236),(44.186,-88.463),(45.595,-121.179),(41.344,-86.310),(41.357,-88.421)])}
miss=[]
def add(txt,s,kind,y,why):
    for n in txt.split(','):
        n=n.strip();st=s
        if '|' in n: n,st=n.split('|')
        g=geo(n,st)
        if g and [x for x in P if x['s']==st and (x['b']==n or x['n']==n)]==[] and n+'|'+st not in MAN: print('loose match',n,st,[(x['n'],round(x['lat'],3),round(x['lon'],3)) for x in P if x['s']==st and (n in x['b'] or n in x['n'])][:2])
        if g: R.append((n+', '+st,g[0],g[1],kind,y,why))
        else: miss.append((n,st,why))
H,W='hourly','few'
add('Rancho Cucamonga,Hesperia,Victorville,Palmdale,Las Vegas|NV','CA',H,2035,'Brightline West and High Desert')
add('Merced,Fresno,Hanford,Bakersfield,Palmdale,Burbank,Los Angeles,Gilroy,San Jose,Millbrae,San Francisco','CA',H,2045,'California high-speed')
add('Bellingham,Everett,Seattle,Tacoma,Olympia,Portland|OR','WA',H,2041,'Cascadia high-speed')
add('Fort Worth,Arlington,Dallas,College Station,Houston','TX',H,2039,'Texas high-speed')
add('Phoenix|AZ,Kingman|AZ,Las Vegas','NV',H,2045,'Phoenix–Las Vegas')
add('Houston,San Antonio,San Marcos,Austin,Temple,Waco','TX',H,2049,'Texas Triangle closure')
for t,s,y,w in(('Charlotte|NC,Spartanburg,Greenville,Atlanta|GA','SC',2040,'Charlotte–Atlanta'),('Asheville,Marion,Morganton,Hickory,Statesville','NC',2038,'Asheville'),('Macon,Savannah,Griffin','GA',2037,'Atlanta–Savannah'),
 ('Baton Rouge,Gonzales,LaPlace','LA',2031,'Baton Rouge'),('Palmer','MA',2036,'Boston–Albany'),('King City,Soledad','CA',2040,'Central Coast'),('Kings Mountain','NC',2034,'Kings Mountain'),('Moline,Geneseo','IL',2028,'Quad Cities'),
 ('Columbus,Dayton,Springfield,Delaware,Mansfield','OH',2040,'3C+D'),('Indio,Beaumont,Loma Linda','CA',2037,'Coachella'),('Fort Collins,Loveland,Longmont,Boulder,Littleton,Castle Rock,Colorado Springs,Pueblo','CO',2035,'Front Range'),
 ('Christiansburg,Radford,Wytheville,Bristol','VA',2033,'Virginia'),('Corsicana,College Station','TX',2040,'Dallas–Houston conventional'),('Middletown,Dover,Harrington,Salisbury|MD,Berlin|MD','DE',2037,'Diamond State'),('Fuquay-Varina,Lillington','NC',2038,'Fayetteville–Raleigh'),
 ('Rosenberg,Seguin','TX',2040,'Houston–San Antonio'),('Shreveport,Ruston,Monroe,Vicksburg|MS','LA',2040,'I-20'),('Louisville,Columbus|IN,Seymour|IN','KY',2039,'Louisville–Indianapolis'),('Madison,Watertown,Eau Claire,Menomonie','WI',2041,'Madison–Eau Claire'),
 ('Billings,Bozeman,Livingston,Helena,Missoula,Miles City,Glendive,Bismarck|ND,Dickinson|ND,Jamestown|ND','MT',2039,'North Coast Hiawatha'),('Cambridge,Hinckley,Duluth,Coon Rapids,Superior|WI','MN',2032,'Northern Lights'),('Phoenix,Tempe,Casa Grande,Tucson','AZ',2038,'Phoenix–Tucson'),
 ('Reading,Pottstown,Phoenixville','PA',2040,'Reading'),('Scranton,Mount Pocono,East Stroudsburg','PA',2033,'Scranton'),('Wilmington,Wallace,Goldsboro','NC',2038,'Wilmington'),('Winston-Salem','NC',2038,'Winston-Salem'),('Rockland,Wiscasset,Bath','ME',2034,'Downeaster'),
 ('Wichita,Arkansas City','KS',2039,'Heartland Flyer'),('San Ysidro,Marysville,Red Bluff','CA',2035,'California extensions'),('Green Bay,Appleton,Oshkosh,Neenah,Fond du Lac','WI',2038,'Green Bay'),('St. Joseph','MO',2038,'St. Joseph'),
 ('Akron,Youngstown','OH',2045,'Cleveland–Pittsburgh'),('Montgomery','AL',2045,'Alabama'),('Brenham','TX',2045,'Austin–Houston'),('Binghamton,Cortland','NY',2045,'Syracuse'),('Santa Fe,Walsenburg|CO','NM',2045,'Pueblo–Santa Fe'),
 ('Nampa,Boise,Pocatello,Shoshone,Ogden|UT,Baker City|OR,La Grande|OR,Pendleton|OR,The Dalles|OR,Hood River|OR','ID',2045,'Pioneer'),
 ('Dalton|GA,Chattanooga,Murfreesboro,Nashville,Jackson,Memphis','TN',2060,'Nashville–Memphis'),('Fort Wayne,Warsaw,Plymouth,Valparaiso,Lima|OH,Columbus|OH','IN',2060,'Midwest Connect'),('Peoria,Ottawa,Morris','IL',2060,'Peoria'),('Hannibal','MO',2060,'Hannibal')): add(t,s,W,y,w)
add('Atlanta|GA,Chattanooga,Nashville,Bowling Green|KY,Louisville|KY,Indianapolis|IN,Lafayette|IN','TN',H,2053,'Atlanta–Chicago high-speed')
add('Milwaukee,Madison,La Crosse,Rochester|MN,St. Paul|MN,Chicago|IL','WI',H,2051,'Chicago–Twin Cities high-speed')
print('not placed',miss)
# today's Amtrak: hourly only where about 12 or more round trips a day run (Northeast Corridor, Keystone east, Empire south, Hartford, Capitol, Surfliner south)
HR='''Washington, DC|New Carrollton, MD|BWI|Baltimore, MD|Aberdeen, MD|Wilmington, DE|Newark, DE|Philadelphia, PA|Trenton, NJ|Metropark|Princeton Junction|Newark, NJ|New York, NY|Stamford|New Haven|Bridgeport|New London|Providence|Kingston, RI|Route 128|Boston, MA|Old Saybrook|Harrisburg|Lancaster, PA|Elizabethtown|Paoli|Exton|Downingtown|Ardmore, PA|Croton|Yonkers|Poughkeepsie|Rhinecliff|Hudson, NY|Albany-R|Hartford|Meriden|Wallingford|Berlin, CT|Windsor|Springfield, MA|Sacramento, CA|Davis|Suisun|Fairfield-V|Martinez|Richmond, CA|Berkeley|Emeryville|Oakland|Los Angeles|Fullerton|Anaheim|Santa Ana|Irvine|San Juan C|Oceanside|Solana|San Diego'''
hr=am.StationName.str.match('('+'|'.join(re.escape(x) for x in HR.split('|'))+')')
R+=[(n,a,b,H if h else W,2026,'Amtrak today') for n,a,b,h in zip(am.StationName,am.lat,am.lon,hr)]
R+=[(n,a,b,'local',2026,'Commuter rail today') for n,a,b in zip(cm.stop_name,cm.stop_lat,cm.stop_lon)]
# rail transit projects in models/tools/transportation/transit_pipeline_data.py; stops spaced evenly along a hand-drawn line
L={'Second Avenue 2':(2032,3,'-73.9425,40.791 -73.937,40.804'),'Chicago Red Line':(2030,4,'-87.634,41.706 -87.635,41.692 -87.602,41.659'),'LA D Line':(2027,4,'-118.400,34.067 -118.445,34.060 -118.456,34.053'),'East San Fernando':(2032,11,'-118.449,34.180 -118.413,34.263'),
'Purple Line':(2028,21,'-77.094,38.984 -77.031,38.994 -76.988,38.993 -76.928,38.978 -76.872,38.948'),'Twin Cities Green':(2027,16,'-93.289,44.981 -93.322,44.951 -93.405,44.924 -93.452,44.861'),'Skyline':(2031,6,'-157.878,21.334 -157.860,21.298'),'BART Silicon Valley':(2038,4,'-121.868,37.351 -121.891,37.336 -121.937,37.353'),
'Miami Northeast':(2032,7,'-80.196,25.778 -80.146,25.958'),'Twin Cities Blue':(2031,13,'-93.277,44.983 -93.339,45.032 -93.383,45.131'),'LA Eastside':(2037,4,'-118.153,34.034 -118.150,34.005 -118.108,34.003'),'Southeast Gateway':(2036,9,'-118.243,33.989 -118.190,33.940 -118.082,33.867'),
'Broward South':(2031,3,'-80.148,26.011 -80.142,26.101'),'Austin':(2034,15,'-97.739,30.303 -97.744,30.265 -97.755,30.236 -97.700,30.217'),'Sacramento Streetcar':(2030,3,'-121.515,38.580 -121.500,38.582'),'Interborough':(2038,18,'-74.025,40.645 -73.950,40.632 -73.904,40.678 -73.891,40.747'),
'Sepulveda':(2043,7,'-118.449,34.211 -118.465,34.155 -118.445,34.070 -118.434,34.035'),'Baltimore Red':(2040,19,'-76.745,39.309 -76.653,39.293 -76.612,39.287 -76.545,39.292'),'Charlotte Red':(2038,10,'-80.850,35.230 -80.843,35.411 -80.846,35.548'),
'Interstate Bridge':(2035,3,'-122.678,45.614 -122.6745,45.6235 -122.672,45.629'),'Montgomery Park':(2031,4,'-122.6985,45.5335 -122.7115,45.5385'),'Tacoma Dome':(2036,4,'-122.313,47.290 -122.356,47.243 -122.4275,47.2395'),'West Seattle':(2037,3,'-122.3615,47.5665 -122.3868,47.5611'),'Ballard':(2042,8,'-122.3385,47.6185 -122.356,47.624 -122.376,47.6335 -122.379,47.6687')}
for n,(y,k,t) in L.items():
    p=np.array([[float(v) for v in q.split(',')] for q in t.split()]);d=np.r_[0,np.cumsum(np.hypot(*(np.diff(p,axis=0)*[np.cos(np.radians(p[0,1])),1]).T))];x=np.linspace(0,d[-1],k)
    R+=[(f'{n} {i+1}',np.interp(v,d,p[:,1]),np.interp(v,d,p[:,0]),'local',y,n) for i,v in enumerate(x)]
D=pd.DataFrame(R,columns=['station','lat','lon','service','opens','part']);D.to_csv(O+'official.csv',index=False)
print(len(D),D.groupby(['service',D.opens<=2050]).size());print(D[D.part=='Amtrak today'].service.value_counts().to_dict())
