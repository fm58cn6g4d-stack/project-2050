"""Turns saved runs into the page's data files (web/data). Whole-country and region numbers for every run go in surface.json; zone detail, coal units
and lines go in one file per run, loaded when needed."""
import json, os, sys, glob, numpy as np, pandas as pd
from .base import *
from . import world as w, policy as PO
from .runs import OUT, SW, catalog, VERSION
from . import sim as _sim   # adds each coal unit's distance to storage rock to world.COAL
def nn(o):
    return {k: nn(v) for k, v in o.items()} if isinstance(o, dict) else [nn(v) for v in o] if isinstance(o, (list, tuple)) else None if isinstance(o, float) and o != o else o


W = HERE+'/web/data'; os.makedirs(W+'/s', exist_ok=True)
GRP = {'coal': ['coal', 'coalccs'], 'gas': ['gascc', 'gasct', 'gasst', 'gasccs', 'oil'], 'nuclear': ['nuclear'], 'hydro': ['hydro', 'psh'], 'wind': ['wind', 'offwind'], 'solar': ['solar'], 'battery': ['battery', 'ldes'], 'other': ['geo', 'bio', 'other']}
CLEAN = ['wind', 'solar', 'offwind', 'hydro', 'nuclear', 'geo']; HOLD = ['none', 'conn', 'crew', 'equip', 'turbine', 'wind', 'siting', 'permits']
YR = w.YEARS; reg = lambda v: np.bincount(w.RI, np.asarray(v, float), w.NG)
JOBS = .18*1.25


def pack(name):
    d = json.load(open(f'{OUT}/{name.replace("/", "_")}.json')); assert d.get('version') == VERSION, f'{name} was run with other code: rerun it'; O = [d['out'].get(str(y)) for y in YR]; A_ = lambda o, k: np.array(o[k], float); N = {}; Rg = {}; Zz = {}; mil = LK.miles.values
    put = lambda D, k, v: D.setdefault(k, []).append(v); lines = d['lines']; prevlc = LK.mw_fwd.values.copy()
    for i, (y, o) in enumerate(zip(YR, O)):
        if o is None: continue
        gen = {t: np.array(v, float) for t, v in o['gen'].items()}; cap = {t: np.array(v, float) for t, v in o['cap'].items()}; tg = sum(gen.values()); cl = sum(gen[t] for t in CLEAN)+.9*gen['gasccs']; ld = A_(o, 'load'); c2 = A_(o, 'co2'); pr = A_(o, 'price')
        put(N, 'clean', round(o['clean_share']*100, 2)); put(N, 'co2', round(c2.sum(), 1)); put(N, 'price', round(float(np.average(pr, weights=ld)), 2)); put(N, 'load', round(ld.sum(), 1))
        for g, t in GRP.items(): put(N, 'cap_'+g, round(sum(cap.get(x, np.zeros(NZ)).sum() for x in t)/1e3, 1)); put(N, 'gen_'+g, round(sum(gen.get(x, np.zeros(NZ)).sum() for x in t), 1))
        put(N, 'cap_coal_ccs', round(cap['coalccs'].sum()/1e3, 2)); st = o['step']; ad = o['add']; ar = o['arrive']; b = {t: (sum(ad.get(t, [0]))+sum(ar.get(t, [0])))/1e3/st for t in ('solar', 'wind', 'offwind', 'gascc', 'gasct')}; b['battery'] = sum(ad['battery'])/1e3/st
        put(N, 'build_solar', round(b['solar'], 1)); put(N, 'build_wind', round(b['wind']+b['offwind'], 1)); put(N, 'build_battery', round(b['battery'], 1)); put(N, 'build_gas', round(b['gascc']+b['gasct'], 1)); put(N, 'build_firm', round(sum(sum(ad[t]) for t in ('nuclear', 'geo', 'gasccs', 'ldes'))/1e3/st, 2))
        c = o['cost']; tot = sum(c.values()); put(N, 'cost_mwh', round(tot*1e3/ld.sum(), 2)); [put(N, 'cost_'+k, round(v, 1)) for k, v in c.items()]; put(N, 'cost_total', round(tot, 1))
        for k in ('acp_twh', 'acp_bn', 'carbon_bn', 'credits_bn', 'q45_bn', 'grid_public_bn', 'aid_bn', 'capex_bn', 'gasprice', 'gas_leak', 'capture', 'carbon', 'phi', 'need', 'cesprice'): put(N, k, round(float(o[k]), 3))
        put(N, 'curt', round(sum(o['curt']), 1)); put(N, 'short', round(sum(o['suns'])/1e3, 2)); put(N, 'wait', round(sum(o['dcwait'])/1e3, 2)); put(N, 'dc', round(o['parts']['dc'], 0)); put(N, 'ev', round(o['parts']['ev'], 0)); put(N, 'hp', round(o['parts']['hp'], 0)); put(N, 'miles', round(o['miles'], 0))
        lc = np.array(o['linkcap'], float); put(N, 'inter_gw', round(float((lc-LK.mw_fwd.values)[LINTER].sum())/1e3, 1)); put(N, 'line_gw', round(float((lc-LK.mw_fwd.values).sum())/1e3, 1)); put(N, 'twmiles', round(float(((lc-LK.mw_fwd.values)*mil).sum())/1e6, 2)); prevlc = lc
        lm, bd = o['lim'], o['bind']; put(N, 'lim_crew', round(lm['crew']/1e3)); put(N, 'use_crew', round((o['used']['crew']+(sum(CW[t]*sum(ad.get(t, [0])) for t in CW)+CWB*o['bnew'])/st)/1e3)); put(N, 'lim_conn', round(sum(o['connlim'])/1e3))
        for k in ('crew', 'equip', 'turbine', 'wind'): put(N, 'hold_'+k, round(bd[k]/1e3, 1))
        if name in ('current', 'plan') or '?set=' in name:
            for k, c in o['chains'].items():
                if k in ('windzone', 'solarzone', 'offwind', 'gasccs'): continue
                q = np.array(c['capacity'], float); u = q*np.array(c['used'], float); put(N, 'mk_'+k, round(float(q.sum())/1e3, 2)); put(N, 'mu_'+k, round(float(u.sum())/1e3, 2))
        # regions
        R = {'clean': reg(cl)/np.maximum(reg(tg), .1)*100, 'co2': reg(c2), 'price': reg(pr*ld)/np.maximum(reg(ld), .1), 'load': reg(ld), 'short': reg(o['suns'])/1e3, 'wait': reg(o['dcwait'])/1e3, 'cap_conn': np.array(o['connlim'])/1e3}
        for g, t in GRP.items(): R['cap_'+g] = reg(sum(cap.get(x, np.zeros(NZ)) for x in t))/1e3; R['gen_'+g] = reg(sum(gen.get(x, np.zeros(NZ)) for x in t))
        # what holds a region back: the most valuable limit, in $ a kilowatt a year
        pend = np.zeros(w.NG); vl = np.array(o['vlink'], float)
        for k in range(len(LK)):
            wait = any(l['link'] == k and l['origin'] and ((l.get('cal') or {}).get('permits', 9e9) <= y < (l.get('cal') or {}).get('construction', 0) or (l['start'] is not None and l['start'] <= y and (l['status'] == 'stalled' or y < (l.get('taken') or 0)))) for l in lines)
            if wait: pend[[w.RI[LK.ia[k]], w.RI[LK.ib[k]]]] = np.maximum(pend[[w.RI[LK.ia[k]], w.RI[LK.ib[k]]]], min(vl[k], 4e5)*.5)
        H = np.stack([np.full(w.NG, 5e3), np.array(o['conn'], float), np.full(w.NG, bd['crew']), np.full(w.NG, bd['equip']), np.full(w.NG, bd['turbine']), np.full(w.NG, bd['wind']*.5), np.array(o['siting'], float), pend]); R['hold'] = H.argmax(0); R['holdv'] = H.max(0)/1e3
        for k, v in R.items(): put(Rg, k, [round(float(x), 1 if k not in ('hold',) else 0) for x in v])
        # zones
        Z_ = {'clean': cl/np.maximum(tg, .05)*100, 'co2': c2, 'price': pr, 'load': ld, 'short': A_(o, 'suns')/1e3, 'wait': A_(o, 'dcwait')/1e3, 'curt': A_(o, 'curt'), 'net': tg-ld}
        for g in ('coal', 'gas', 'nuclear', 'hydro', 'wind', 'solar', 'battery', 'other'): Z_['c_'+g] = sum(cap.get(x, np.zeros(NZ)) for x in GRP[g])/1e3
        for g in ('coal', 'gas', 'nuclear', 'hydro', 'wind', 'solar', 'other'): Z_['g_'+g] = sum(gen.get(x, np.zeros(NZ)) for x in GRP[g])
        for k, v in Z_.items(): put(Zz, k, [round(float(x), 1) for x in v])
        put(Zz, 'flow', [round(float(x), 1) for x in o['flow']]); put(Zz, 'lcap', [round(float(x)/1e3, 1) for x in lc])
    WHY = sorted({c['why'] for c in d['coal']}); C = []
    for c in d['coal']:
        cls = c['close']; op = cls is None or c['state'] == 'ccs'; C.append([None if op else round(cls, 1), 1 if c['conv'] and c['state'] != 'ccs' else 0, c['ccs_on'], WHY.index(c['why']), [h[2] for h in c['hist']]])
    left = lambda y: sum(m for m, c in zip(w.COAL.mw, C) if c[0] is None or c[0] > y+.5); conv = lambda y: sum(m for m, c in zip(w.COAL.mw, C) if c[1] and c[0] is not None and c[0] <= y+.5); _t, _p, N['premium_bn'] = 0., YR[0]-1, []
    for y in YR: _t += (d['out'][str(y)].get('scarcity_bn') or 0.)*(y-_p); _p = y; N['premium_bn'].append(round(_t, 1))      # yearly payments, so far, for paying makers' higher prices while they are full
    N['conv_twh'] = [round(float(np.sum(d['out'][str(y)]['conv_twh'])), 1) for y in YR]; N['conv_co2'] = [round(float(np.sum(d['out'][str(y)]['conv_co2'])), 1) for y in YR]; N['jobs_lost'] = [round(JOBS*(w.COAL.mw.sum()-left(y)-conv(y))) for y in YR]; N['conv_gw'] = [round(conv(y)/1e3, 1) for y in YR]; N['coal_closed'] = [sum(1 for c in C if c[0] is not None and c[0] <= y+.5) for y in YR]
    L = [dict(id=l['id'], n=l['name'], a=l['a'], b=l['b'], k=l['link'], mw=round(l['mw'] or 0), mi=round(l['miles'] or 0), t=l['type'], kd=l.get('kind'), g=[round(x, 2) if x is not None else None for x in l['geo']], c={k: round(v, 1) for k, v in (l.get('cal') or {}).items()}, d=None if l['done'] is None else round(l['done'], 1), s=l['status'], why=l.get('why'), o=l['origin'], src=l.get('source'), st=l.get('start'), stage=l.get('stage'), usd=round((l.get('cost') or 0)/1e9, 2)) for l in lines]
    return dict(id=name, nat=N, reg=Rg), dict(id=name, z=Zz, coal=C, why=WHY, lines=L, setting={k: v for k, v in d['setting'].items()})


from .lines import INTER as LINTER
CW = dict(solar=1., wind=1.15, offwind=2.5, gascc=.7, gasct=.35, gasccs=1.6, nuclear=5., geo=2.5, ldes=.6); CWB = .35


def all_runs(detail=('current', 'plan')):
    from .runs import catalog; S = {}; det = []; now = {k for c in catalog().values() for k in c}      # leaves out superseded tests
    for f in sorted(glob.glob(OUT+'/*.json')):
        n = os.path.basename(f)[:-5]
        if n.startswith('mix') or n not in now: continue
        a, b = pack(n); S[n] = dict(nat=a['nat'], reg=a['reg'] if n in ('current', 'plan') else {'hold': a['reg']['hold']})
        if n.count('+')+n.count('-') <= 1 and '?' not in n: fn = n.replace('+', '_p_').replace('-', '_m_').replace('~', '_v_').replace('=', '_'); json.dump(nn(b), open(f'{W}/s/{fn}.json', 'w'), separators=(',', ':'), allow_nan=False); det.append([n, fn])
    json.dump(nn(dict(years=YR, runs=S, detail=dict(det))), open(W+'/surface.json', 'w'), separators=(',', ':'), allow_nan=False); print(len(S), 'runs', len(det), 'with detail', os.path.getsize(W+'/surface.json')//1000, 'kB')


def meta():
    from .geo import zone_at; from pyproj import Transformer; TR = Transformer.from_crs(4326, 5070, always_xy=True); P = lambda a, b: [round((lambda q: v)(0), 1) for v in ((TR.transform(b, a)[0]+2362000)*1000/4640000, (3177000-TR.transform(b, a)[1])*1000/4640000)]
    SUP = {'SERTP': 'Southeast', 'FRCC': 'Florida', 'MISO': 'Midwest (MISO)', 'SPP': 'Plains (SPP)', 'PJM': 'Mid-Atlantic and Ohio Valley (PJM)', 'NYISO': 'New York', 'ISONE': 'New England', 'ERCOT': 'Texas (ERCOT)', 'CAISO': 'California', 'WestConnect': 'Southwest and Rockies', 'NorthernGrid': 'Northwest and Great Basin'}
    C = w.COAL; cz = [dict(p=r.plant, g=str(r.gid), o=r.entity, k=r.owner, st=r.st, co=r.county, mw=round(r.mw), y=int(r.y0), xy=P(r.lat, r.lon), z=int(r.z), hr=round(r.hr, 1), f=round(r.fuel_usd, 2), fgd=bool(r.fgd), scr=bool(r.scr), sm=round(r.storage_miles), yr=None if r.yr != r.yr else int(r.yr), gwh=round(r.mwh25/1e3), pid=int(r.pid)) for r in C.itertuples()]
    h = pd.read_csv(DATA+'/research/doe_202c_units.csv'); held = {}
    for r in h.itertuples():
        for u in str(r.unit_ids).split(';'): held[f'{int(r.eia_plant_id)}|{u.strip()}'] = dict(first=r.first_order_date, until=r.latest_order_expires, src=r.source_url, note=r.status_dec2026)
    asm = [{k: (r[k] if k != 'basis' else r[k]) for k in ('key', 'value', 'low', 'high', 'unit', 'tag', 'basis')} for r in csv.DictReader(open(DATA+'/assumptions.csv'))]+[dict(key=f"{r['chain']}.{r['key']}", **{k: r[k] for k in ('value', 'low', 'high', 'unit', 'tag', 'basis')}) for r in csv.DictReader(open(DATA+'/industries.csv'))]
    nm = pd.read_csv(DATA+'/national_model_current.csv'); nm = nm[nm.case.isin(['cl_L', 'decided_L'])]; nat = {c: {k: [round(float(g.set_index('year').loc[y, k]), 3) for y in YR] for k in ('clean_share', 'power_mt', 'cap_coal', 'cap_wind', 'cap_solar', 'cap_storage', 'gen_twh', 'built_gw', 'retail_c_kwh')} for c, g in nm.groupby('case')}
    nc = pd.read_csv(DATA+'/noncontig.csv'); ncx = {s: {r.tech: round(r.mw) for r in g.itertuples()} for s, g in nc.groupby('st')}
    ofs = pd.read_csv(DATA+'/research/offshore_wind_status.csv'); of = [dict(n=r.name, st=r.state_connected, mw=None if r.mw != r.mw else r.mw, xy=P(r.lat, r.lon) if r.lat == r.lat else None, s=r.status_dec2026, y=r.online_year_or_expected if r.online_year_or_expected == r.online_year_or_expected else None, src=r.source_url) for r in ofs.itertuples()]
    json.dump(nn(dict(years=YR, zones=[dict(id=r.r, n=r.name_, st=r.st, r=int(w.RI[i])) for i, r in enumerate(Z.rename(columns={'name': 'name_'}).itertuples())], regions=[dict(id=r, n=SUP[r]) for r in w.REG], links=[[int(a), int(b), t, int(f), round(m)] for a, b, t, f, m in zip(LK.ia, LK.ib, LK.type, LK.mw_fwd, LK.miles)], coal=cz, held=held, assumptions=asm, national=nat, noncontig=ncx, offshore=of, slices=json.load(open(DATA+'/slices.json')), hold=HOLD, opens={z: round(w.OPENS[ST[z]], 2) for z in ZS}, zpop=[round(float(x), 5) for x in w._rs])), open(W+'/meta.json', 'w'), separators=(',', ':'), allow_nan=False); print('meta', os.path.getsize(W+'/meta.json')//1000, 'kB')


if __name__ == '__main__': meta(); all_runs()
