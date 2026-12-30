"""Public maps for gridsim/rail.py, kept in the raw folder (GRID_RAW/rail): high-speed rail routes, power lines of 100 kV and up near them, and the Forest Service's wildfire hazard along possible feeds is asked for later, by rail.py.
Routes: California High-Speed Rail Authority's statewide alignment; Interstate 15 (Census road file) for Las Vegas-Rancho Cucamonga, which the line follows; elsewhere straight lines between the plan's stations, so off by miles in places.
Power lines: Homeland Infrastructure Foundation-Level Data (HIFLD), as served by Esri, last changed August 2025.
  python3 etl/r1_rail_lines.py"""
import csv, json, os, sys, urllib.parse, urllib.request
from common import *
O = RAW+'/rail'; os.makedirs(O, exist_ok=True)
CA = 'https://services3.arcgis.com/rGGp0aiv6Rf11t2H/arcgis/rest/services/HSR_Statewide_Alignment/FeatureServer/1'; I15 = 'https://services5.arcgis.com/kXwWWeP6QRuTrV6b/arcgis/rest/services/Brightline_West_Alignment/FeatureServer/1'
HV = 'https://services2.arcgis.com/FiaPA4ga0iQKduv3/ArcGIS/rest/services/US_Electric_Power_Transmission_Lines/FeatureServer/0'


def ask(u, **q):
    q = dict(dict(where='1=1', outFields='*', outSR=4326, f='geojson'), **q); return json.load(urllib.request.urlopen(urllib.request.Request(u+'/query', urllib.parse.urlencode(q).encode()), timeout=90))


if __name__ == '__main__':
    json.dump(ask(CA), open(O+'/ca.json', 'w')); json.dump(ask(I15), open(O+'/i15.json', 'w'))
    st = {}
    for r in csv.DictReader(open(DATA+'/rail_stations.csv')): st.setdefault(r['line'], []).append((float(r['lon']), float(r['lat'])))
    for k, p in st.items():
        f = f'{O}/hv_{k}.json'; m = .75; box = [min(x for x, _ in p)-m, min(y for _, y in p)-m, max(x for x, _ in p)+m, max(y for _, y in p)+m]; got = []; n = 0
        while True:
            d = ask(HV, where="(VOLTAGE>=100 OR VOLT_CLASS IN ('100-161','220-287','345'))", geometry=','.join(map(str, box)), geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects', outFields='ID,TYPE,STATUS,OWNER,VOLTAGE,VOLT_CLASS,SUB_1,SUB_2', orderByFields='OBJECTID_1', resultOffset=n, resultRecordCount=1000)['features']; got += d; n += len(d)
            if len(d) < 1000: break
        json.dump(dict(type='FeatureCollection', features=got), open(f, 'w')); print(k, len(got), flush=True)
