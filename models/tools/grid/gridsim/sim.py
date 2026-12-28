"""The forward simulation, 2026 to 2050. Each model year: (1) lines, plants and closures already decided arrive; (2) a cost-minimizing step builds and
dispatches within the year's limits (connections by region, and one national pool of crews, equipment and turbines shared by everything); (3) each coal
unit's owner looks at the year's prices and decides to run, give notice, convert or retrofit; (4) new lines start where price gaps pay for them.
No foresight beyond the known carbon price path in new gas plants' costs. Money: 2025 dollars."""
import sys, time, json, zlib, numpy as np, pandas as pd
from .base import *
from . import world as w, policy as PO, lines as LN, adequacy as AD
from .lp import LP
from .industry import Chain, TAB, learn
R = slice(0, w.NR); S = slice(w.NR, w.NT); T = w.NT; WTA = w.WT_ALL
CREW = dict(solar=1., wind=1.15, offwind=2.5, batt=.35, gascc=.7, gasct=.35, gasccs=1.6, nuclear=5., geo=2.5, ldes=.6, dc=.9, line=5.)      # solar-equivalent GW per GW built; lines per 1,000 miles (labeled assumption)
EQUIP = dict(solar=1., wind=1., offwind=1.2, batt=1., gascc=1., gasct=1., gasccs=1., nuclear=1., geo=1., ldes=1., dc=1.1, line=4.)         # large transformers and switchgear per GW built
CONN_W = dict(solar=1., wind=1., offwind=1., batt=.5, gascc=1., gasct=1., gasccs=1., nuclear=1., geo=1., ldes=.5)                            # batteries often share a solar plant's connection
PTC, CRED_YRS, TAX = 30., 10, .257                                                                                                           # 45Y about $30/MWh for ten years; 48E 30% (2025 dollars)


def conn_base():
    """What each region connected in its best recent year, all types, 2021-2026 (EIA-860M)."""
    f = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = f[(f.sheet == 'Operating') & (f.y0 >= 2021)]; f['r'] = f.zone.map(dict(zip(Z.r, Z.transreg))); f['m'] = f.mw*np.where(f.tech.eq('battery'), .5, 1); g = f.groupby(['r', 'y0']).m.sum().unstack().fillna(0); return np.array([g.loc[r].nlargest(2).mean() for r in w.REG])


CONN0 = conn_base()


def agreements():
    """Connection agreements signed each year, by region: GW as this model counts connections (a battery as half). LBNL reports five regions by year; for the rest, the agreements still waiting to be built, over the average wait in those five."""
    d = pd.read_csv(DATA+'/research/connection_agreements.csv'); yr = [f'a{y}' for y in range(2016, 2026)]; k = d.a2025.notna(); wait = d.signed_gw[k].sum()/d.a2025[k].sum(); d.loc[~k, yr] = np.repeat((d.signed_gw[~k]/wait).values[:, None], 10, 1)
    tot = d.solar_gw+d.storage_gw+d.wind_gw+d.gas_gw; wt = (tot-.5*d.storage_gw)/tot; A = np.zeros((w.NG, 10)); U = np.zeros(w.NG); own = dict(zip(w.REG, CONN0))
    for i, r in d.iterrows():
        m = r.model_regions.split(); t = sum(own[x] for x in m)
        for x in m: j = w.REG.index(x) if isinstance(w.REG, list) else list(w.REG).index(x); A[j] = r[yr].values.astype(float)*wt[i]*own[x]/t*1e3; U[j] = (r.active_gw-r.signed_gw)*wt[i]*own[x]/t*1e3
    return A, U


SIGNED, WAITING = agreements()
LED = ('offwind', 'nuclear', 'geo', 'gasccs', 'ldes')      # young technologies, whose costs here fall with what gets built, not with the calendar
CHAINS = ('crew', 'equip', 'turbine', 'wind', 'solar', 'battery', 'offwind', 'nuclear', 'geo', 'gasccs', 'ldes', 'line')
ROWOF = dict(wind='windind', solar='solarind', battery='battind', offwind='ofsind', nuclear='nucind', geo='geoind', gasccs='ccsind', ldes='ldind')      # the optimizer's row for each chain
GOAL = ([2030, 2033, 2035], [70., 110., 140.])      # the plan's build goal for wind and solar, GW a year (DEC-2026-12-04-47)
BASIS = {}      # starting points from the current-law run, by year


class Sim:
    def __init__(s, p, years=None, log=False):
        s.ret = w.THERM.ret.values.copy(); s.p = {**PO.OFF, **p}; s.years = years or w.YEARS; s.log = log; s.a = {k: (float(v['value']) if p.get('sens', {}).get(k) is None else float(v[p['sens'][k]])) for k, v in w.ROWS.items()} if 'sens' in p else {k: float(v['value']) for k, v in w.ROWS.items()}
        s.phi = PO.permit_effect(p); s.staff = PO.staff_index(p); s.ccs_early = np.zeros(NZ); s.new = {t: np.zeros(NZ) for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'geo', 'ldes')}
        s.bp = np.zeros(NZ); s.be = np.zeros(NZ); s.vnew = np.zeros(len(w.BINS)); s.vcred = np.zeros(len(w.BINS)); s.pipe = {t: np.zeros(NZ) for t in ('wind', 'solar', 'offwind', 'gascc', 'gasct')}
        s.addf = np.zeros(len(LK)); s.coal = w.COAL.copy(); s.coal['state'] = 'run'; s.coal['close'] = np.nan; s.coal['why'] = ''; s.coal['neg'] = 0; s.coal['margin'] = np.nan; s.coal['ccs_on'] = np.nan; s.coal['conv'] = False; s.coal['idle'] = 0.; s.coal['haz'] = 0.; s.coal['draw'] = [-np.log(1-(zlib.crc32(f'{i}/{j}'.encode())+.5)/2**32) for i, j in zip(s.coal.pid, s.coal.gid)]; s.coal['sw'] = 0.; s.swcost = 0.; s.coal['loan'] = 0; s.coal['moved'] = 0; s.coal['loandate'] = np.nan; s.coal['hist'] = [[] for _ in range(len(s.coal))]
        s.dcprev = 0.; s.safe = 0.; s.lines = [dict(l, start=None) for l in LN.named()]; s.nl = 0; s.share29 = None; s.gasmult = 1.; s.retired_mw = np.zeros(NZ); s.reuse = np.zeros(NZ); s.ccgas = []; s.out = {}; s.dcshort = np.zeros(NZ); s.last = 2025; s.lastb = None; s.bases = {}; s.cohort = []; s.intermw = 0.; s.paid = {}; s.ccs_started = 0.
        # announced coal closures, held by federal orders while those continue
        c = s.coal; sch = c.yr.notna(); c.loc[sch, 'close'] = c.yr[sch]+c.mr[sch].fillna(12)/12; held = sch & (c.close < s.a['hold_until']); c['held'] = held; c.loc[held, 'close'] = max(s.a['hold_until'], 0)+1.; c.loc[sch, 'why'] = 'announced'
        ez = lambda k: 2. if p.get('ease') in (k, 'all') else 1.; sn = {**({f'all.{k}': p['build'] for k in ('response', 'start', 'ahead')} if p.get('build', 'central') != 'central' else {}), **(p.get('sens') or {})}
        s.ch = {k: Chain(k, sn, ease=ez('build')) for k in CHAINS}; s.ch['windzone'] = Chain('windzone', sn, k0=np.maximum(w.WINDTOP, s.a['wind_zone_start_mw']), ease=ez('build')); s.ch['solarzone'] = Chain('solarzone', sn, k0=np.maximum(w.SOLTOP, s.a['solar_zone_start_mw']), ease=ez('build')); s.ch['studies'] = Chain('studies', sn, k0=SIGNED[:, 9], ease=ez('conn'))
        s.signed = {q: SIGNED[:, q-2016] for q in range(2016, 2026)}; s.built_us = {k: 0. for k in (*LED, 'wind', 'solar', 'battery')}; s.dcz = {}; s.dfac = np.ones(NZ); s.p0 = None; s.roof = 0.; s.oldlow = {}; s.refused = (0., 0.); s.backlog = WAITING*s.a['conn_reach_share']
        s.phase_lines(2026)

    # ---- lines
    def phase_lines(s, y0):
        """Give each named line a stage calendar ending at its expected date; before construction, the date moves with the permitting law."""
        for l in s.lines:
            l['done'] = None; yr = l['year']
            if yr is None or l['stage'] == 'cancelled': l['status'] = 'cancelled' if l['stage'] == 'cancelled' else 'no date'; continue
            i = LN.STAGES.index(l['stage']); early = i < 3; dl = 0.
            if early: dl = (2.0 if i == 2 else 3.0)*(1-s.phi[2035] if s.p['baaja'] else 1.)+s.p['linedelay']   # announced dates assume permits go to plan; without the law, add the usual slip
            l['done'] = yr+dl; k = max(1, 5-i); l['cal'] = {LN.STAGES[j]: 2026+(l['done']-2026)*(j-i)/k for j in range(i, 6)}; l['origin'] = 'named'

    def line_work(s, y):
        """Miles of 345 kV+ line under construction this year (each line's miles spread over its construction stage)."""
        m = 0.
        for l in s.lines:
            if l.get('done') and l.get('cal') and 'construction' in l['cal'] and l['cal']['construction'] <= y+.5 and l['done'] >= y: m += (l['miles'] or 60)/max(1., l['done']-l['cal']['construction'])
        return m+250.   # local and replacement 345 kV work always under way (assumption)

    def capmiles(s, y):
        """Line miles the country's crews can build in year y: a supply chain like the others, which grows when lines that would pay wait for crews."""
        return float(s.ch['line'].at(y)[0])

    def fits(s, con, done, mi):
        """Whether one more line fits under the yearly mile limit in every year it would be built. Announced lines go first and are not held to it."""
        return all(s.line_work(q)+(mi or 60)/max(1., done-con) <= s.capmiles(q) for q in range(int(np.ceil(con-.5)), int(done)+1))

    def start_lines(s, y, step, val):
        """Start new lines on corridors where the value of moving one more megawatt beats its yearly cost, best first, within planning and crew limits."""
        p, a = s.p, s.a; phi = s.phi[min(y, 2050)]; plan = LN.durations; busy = {}
        for l in s.lines:
            if l.get('status') == 'stalled' and l.get('start') and y-l['start'] < 6: busy[l['link']] = 1e9; continue
            if l.get('done') and l['done'] > y and l['link'] is not None: busy[l['link']] = busy.get(l['link'], 0)+l['mw']
        cand = []; money = p['gridmoney'] and 2030 <= y <= 2039
        for k, r in LK.iterrows():
            inter = LN.INTER[k]; ac = r.type == 'AC' and r.ac_cost_musd == r.ac_cost_musd and r.miles < 400; mw = LN.KVMW.get(int(r.kv), 1500) if r.kv == r.kv and r.kv != '' and ac else 2000
            cost = (float(r.ac_cost_musd) if ac else (float(r.dc_cost_musd) if r.dc_cost_musd == r.dc_cost_musd else r.miles*2.34)+.39*mw)*1e6*(1.6 if ac and r.kv == 765 else 1.)
            ann = cost*(w.crf(a['wacc'], 40)+.015)/mw*(.75 if money else 1.)       # federal grants, loans and capacity contracts cover part of the cost (assumption: a quarter in value)
            cand.append((val[k]/ann, k, 'inter' if inter else 'intra', mw, cost, r.miles))
            if r.type == 'AC' and r.mw_fwd > 1000 and r.miles < 250 and not any(l['link'] == k and l['kind'] == 'reconductor' for l in s.lines if 'kind' in l): cand.append((val[k]/(cost*.45*(w.crf(a['wacc'], 40)+.01)/(.35*r.mw_fwd)), k, 'reconductor', .35*r.mw_fwd, cost*.45, r.miles*.8))
        cand.sort(key=lambda c: -c[0]); near = np.zeros(NZ); refused = [0., 0.]      # two lines from the same place share one price gap: each one started this year halves the case for the next beside it
        for bc, k, kind, mw, cost, mi in cand:
            bc = bc*.5**(max(near[LK.ia[k]], near[LK.ib[k]])/step)
            if bc < (1.0 if p['utilrules'] and kind == 'reconductor' and y >= 2030 else 1.25): continue
            if busy.get(k, 0) > 1.0*max(LK.mw_fwd[k]+s.addf[k], 2000): continue
            if not s.add_line(k, kind, mw, cost, mi, y, phi, f'price gap pays {bc:.1f} times its yearly cost'): refused = [max(refused[0], bc), refused[1]+mi]; continue
            near[LK.ia[k]] += 1; near[LK.ib[k]] += 1; busy[k] = busy.get(k, 0)+mw
        s.refused = refused
        if p['gridlaw'] and y >= 2030:   # CLI-6A.01: regions must file lines that reach NERC's 35 GW; started in thirds over 2030-2032 whether or not price gaps pay
            nm = pd.read_csv(DATA+{'nerc': '/nerc_minimum.csv', 'chosen': '/ties_alternative.csv', 'notexas': '/ties_notexas.csv', 'midwest20': '/ties_midwest20.csv'}[p['ties']]); nm['k'] = [tuple(sorted((str(a), str(b)))) for a, b in zip(nm.zone_a, nm.zone_b)]; nm = nm[nm.zone_a.notna()].groupby('k', sort=False).agg(mw=('mw', 'max'), zone_a=('zone_a', 'first'), zone_b=('zone_b', 'first')).reset_index(); frac = min(1., (y-2029)/3)
            for i, r in nm[nm.zone_a.notna()].iterrows():
                x, z = ZI[r.zone_a], ZI[r.zone_b]; k = LN.KD.get((min(x, z), max(x, z)))
                if k is None or i/len(nm) > frac or ('min', i) in s.paid: continue
                need = r.mw*p['gridlaw_gw']/35-sum(l['mw'] for l in s.lines if l.get('done') and l['link'] == k)
                if need < 300: s.paid[('min', i)] = y; continue
                d = LK.loc[k]
                if s.add_line(k, 'inter', need, float(d.dc_cost_musd if d.dc_cost_musd == d.dc_cost_musd else d.miles*2.34)*1e6*max(1, need/2000)+.39e6*need, d.miles, y, phi, 'required by the transfer minimum', law=True): s.paid[('min', i)] = y
        if p['builder'] and y >= 2031:     # CLI-10.03: stalled listed lines go to the public builder a year after listing; first power about 2037 (baaja.py line_arrival), not inside Texas
            for l in s.lines:
                if l.get('status') == 'stalled' and l['inter'] and y-l['start'] >= 1 and not (l['link'] is not None and Z.interconnect[LK.ia[l['link']]] == 'texas' == Z.interconnect[LK.ib[l['link']]]) and s.nb < 2*step:
                    dur = [0, 0, 5-2.5*phi, .5 if p['delivery'] else 1., 3., 0]; dn = max(p['builder_first'], y+sum(dur))
                    if not s.fits(dn-3, dn, l['miles']): continue
                    l['done'] = dn; l['taken'] = y; l['status'] = 'built by the public builder'; l['cal'] = {'permits': y, 'equipment ordered': l['done']-3.5, 'construction': l['done']-3, 'energized': l['done']}; s.nb += 1; l['why'] += '; stalled, then taken up by the public builder of last resort'

    def add_line(s, k, kind, mw, cost, mi, y, phi, why, law=False):
        tx_ = Z.interconnect[LK.ia[k]] == 'texas' == Z.interconnect[LK.ib[k]]; d = LN.durations(s.p, phi, s.staff[min(y, 2050)], kind, y, tx_, s.a['tx_permit_years']); st = np.cumsum([y]+d[:-1]); r = LK.loc[k]; st_ = (not law) and LN.stall(k, sum(1 for l in s.lines if l['link'] == k and l.get('start')), s.p, phi, kind, 'texas' in (Z.interconnect[r.ia], Z.interconnect[r.ib]) and Z.interconnect[r.ia] != Z.interconnect[r.ib])
        if not st_ and not s.fits(float(st[-3 if kind != 'x' else -3]), float(st[-1]), mi): return False
        s.nl += 1; s.lines.append(dict(id=f'L{s.nl}', name=f'{Z.name[r.ia]} to {Z.name[r.ib]}'+(' upgrade' if kind == 'reconductor' else ' line'), a=int(r.ia), b=int(r.ib), link=int(k), mw=float(mw), miles=float(mi), kv=r.kv, type='reconductor' if kind == 'reconductor' else r.type, kind=kind, stage='need identified', start=y, cost=float(cost), why=why, inter=bool(LN.INTER[k]),
            status='stalled' if st_ else 'moving', done=None if st_ else float(st[-1]), cal=dict(zip(LN.STAGES, [float(x) for x in st])), origin='model', geo=[Z.node_lat[r.ia], Z.node_lon[r.ia], Z.node_lat[r.ib], Z.node_lon[r.ib]]))
        return True

    # ---- national and regional limits
    def aid(s, y, k):
        """What the law does for makers in chain k in year y: (factory credit, $ a unit; public share of the cost of new capacity; years of orders they can count on; how fast permits let them move)."""
        p = s.p; T_ = TAB[k]; sn = p.get('sens') or {}; v = lambda n, d=0.: float(T_.loc[n, sn.get(f'{k}.{n}', sn.get(f'all.{n}', 'value'))]) if n in T_.index else d; plan = p['credits'] and y >= np.ceil(p['credits_from'])      # CLI-1A.01 restores 45X and 48C from tax year 2030, through 2039; later if the law passes later
        law = 0. if y > v('credit_ends', 0) else {2030: .75, 2031: .5, 2032: .25}.get(y, 1.); cr = v('credit')*(max(p['credit_scale'], law) if plan and y <= 2039 else law); pub = .30*p['credit_scale'] if plan and y <= 2039 and v('factory', 0) else 0.
        if k in ('crew', 'line') and p['delivery'] and y >= 2029-p['delivery_lead']: pub = v('training_share')      # CLI-14.03 and the apprenticeship line pay for training
        sure = s.a['orders_years_law'] if (p['price'] or p['ces'] or p['credits'] or (p['delivery'] and k == 'equip')) and y >= p['expect_from'] else s.a['orders_years_market']
        return cr, pub, sure

    def limits(s, y, step):
        """What each chain can deliver this year at normal prices, and the grid connections each region can open."""
        p, a = s.p, s.a; g = lambda k: a[k]; o = {k: float(s.ch[k].open(y, step)[0]) for k in CHAINS}; o['windzone'] = s.ch['windzone'].open(y, step); s.ch['solarzone'].open(y, step)
        rto = np.array([1. if r in ('CAISO', 'ISONE', 'MISO', 'NYISO', 'PJM', 'SPP') else 0. if r == 'ERCOT' else g('conn_baaja_other') for r in w.REG])      # section 2106 covers grid-operator regions; Texas is outside the law
        reach = lambda q: np.where(p['queue'] & (q >= 2032) & (np.array(w.REG) != 'ERCOT'), 1., rto)*(1. if q >= 2030 else .25)
        # Connections: what opens in a year is the average of the agreements signed two to five years before, times the share that get built. Signings follow the region's capacity to study requests, which grows while
        # projects are worth more than studies cost; where the permitting law's rules apply (one queue, a fixed fee, one decision), the projects already waiting also get their answers, over a few years
        st = s.ch['studies']
        for q in range(s.last+1, y+1):
            clear = np.minimum(s.backlog, WAITING*g('conn_reach_share')/g('conn_clear_years')*s.phi[min(q, 2050)]*reach(q)); s.backlog = s.backlog-clear; s.signed[q] = st.at(q)+clear      # the pile of waiting projects is used up; after that, study capacity alone sets the pace
        st.open(y, step); CO = np.mean([s.signed.get(q, s.signed[2025]) for t in range(s.last+1, y+1) for q in range(t-5, t-1)], axis=0)*g('conn_built')*(1+p['conn_extra'])**max(0, min(y, 2040)-2028); loc = np.zeros(w.NG)
        for l in s.lines:   # lines inside a region also open local connections: 0.15 GW a year for each GW-class project in its first five years
            if l.get('done') and l['done'] <= y < l['done']+5 and l['a'] is not None: loc[w.RI[l['a']]] += 150.*(1 if l['link'] is None else .5)
        o['conn'] = CO+loc
        # some signed projects quit over the bill for grid upgrades: more are built if someone pays it, at the cost of the projects that quit
        o['conn_more'] = CO*(g('conn_built_most')/g('conn_built')-1); o['conn_more_cost'] = g('conn_quit_cost')*1e3*(1-(g('grid_money_share') if p['gridmoney'] and 2031 <= y <= 2040 else 0.))
        return o

    def cheap(s, t, y):
        """How much cheaper or dearer a technology is than its reference path because of what this run has built (each doubling of cumulative output cuts cost by the learning rate)."""
        k = {'batt_p': 'battery', 'batt_e': 'battery'}.get(t, t)
        if k not in s.built_us or 'learn_rate' not in TAB[k].index: return 1.
        T_ = TAB[k]; sn = s.p.get('sens') or {}; v = lambda n: float(T_.loc[n, sn.get(f'{k}.{n}', sn.get('all.'+n, 'value'))]); us = s.built_us[k]/1e3
        if k in LED: base = v('world_2025'); return max(learn(base+us+v('world_adds')*max(0, y-2025), base, v('learn_rate')), .4)
        ref = v('world_2025')+v('world_adds')*(y-2025); return float(np.clip(learn(max(ref+us-v('us_reference')*(s.last-2025), .5*ref), ref, v('learn_rate')), .6, 1.5))

    def demand_now(s, y, step):
        """Demand by zone, with what people and data centers do about prices since the last year solved."""
        p, a = s.p, s.a; nat = {q: w.dc_twh(q, p['demand'] if p['demand'] != 'pjm' else 'central') for q in (s.last, y)}
        if not s.dcz: s.dcz[2025] = w.dc_zone(2025)
        prev = s.dcz[s.last]; add = max(nat[y]-nat[s.last], 0.)*1e6*s.__dict__.get('dclevel', 1.); wt = w.DCG*s.__dict__.get('dcpull', np.ones(NZ)); s.dcz[y] = prev+add*wt/wt.sum(); dc = s.dcz[y]+(w.pjm_extra(y) if p['demand'] == 'pjm' else 0.); s.dcall = {**s.__dict__.get('dcall', {2025: s.dcz[2025]}), y: dc}
        return w.demand(y, p, dc=dc, factor=s.dfac, roof_gw=s.roof)

    def dc_at(s, q): return s.dcall[max(k for k in s.dcall if k <= max(q, 2025))]

    # ---- one year
    def year(s, y, step, probe=False):
        p, a = s.p, s.a; cp = PO.carbon_price(y, p['price_first'], p['price_repeal'], p['price_scale']) if p['price'] else 0.; sc = np.maximum(state_carbon(y)*1.03**min(y-2026, 20), cp)     # a state price is credited against the federal one (assumption): the higher applies
        s.roof += s.rooftop(y, step); L, parts, dc = s.demand_now(y, step); gp = w.gas_price(y, p['gas'], s.gasmult); lim = s.limits(y, step); mul = np.ones(T); mul[S] = 1+a['stress_margin']; L = L*mul; MO = w.MO
        # arrivals from the announced pipeline
        P = w.PIPE[(w.PIPE.yon > s.last) & (w.PIPE.yon <= y)]; got = {}; vstep = y-s.last
        for t in ('wind', 'solar', 'offwind', 'gascc', 'gasct'): v = P[P.tech.eq(t) | (P.tech.eq('gasst') if t == 'gasct' else False)].groupby('z').b.sum().reindex(range(NZ)).fillna(0).values; s.pipe[t] += v; got[t] = v
        pb = P[P.tech == 'battery']; bp = pb.groupby('z').b.sum().reindex(range(NZ)).fillna(0).values; be = pb.assign(e=pb.mwh*pb.b/pb.mw).groupby('z').e.sum().reindex(range(NZ)).fillna(0).values; s.bp += bp; s.be += be
        s.safe += (got['wind'].sum()+got['solar'].sum())/1e3 if y > 2027 else 0
        for l in s.lines:
            if l.get('done') and not l.get('on') and l['done'] <= y+.5:
                l['on'] = True
                if l['link'] is not None and l['done'] > 2025: s.addf[l['link']] += l['mw']
        fwd = LK.mw_fwd.values+s.addf; rev = LK.mw_rev.values+s.addf
        c = s.coal; live = (c.state.eq('run') | c.state.eq('notice')) & ~(c.close <= y+.5) | c.state.eq('ccs')
        newly = (c.state.isin(['run', 'notice'])) & (c.close <= y+.5); c.loc[newly, 'state'] = 'closed'; mwc = c[newly & ~c.conv].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values; s.reuse += mwc; s.closed_now = c[newly]
        co = c[live & ~c.state.eq('ccs')]; m = LP(); G = []; av = w.AV; hu = lambda t: w.THERM[(s.ret > y)]
        th = hu(0).groupby(['z', 'grp']).mw.sum()
        def add(z, tech, cap, hr, co2, fuel, av_, name, vom, minl=0., cc=None, new=None, capt=0.): G.append(dict(z=z, tech=tech, cap=cap, mc=hr*(fuel+co2*(1-capt)*sc[z])+vom, av=av_, name=name, hr=hr, co2=co2*(1-capt), minl=minl, new=new, capt=capt, fuel=fuel, t45=0.))
        for r in w.OLD.itertuples(): t = w.TG[r.grp]; add(r.z, t, th.get((r.z, r.grp), 0.), r.hr, .05291 if t != 'oil' else .0742, gp[r.z] if t != 'oil' else np.full(T, 16.6), av[t][r.z], r.grp, w.VOM[t])
        conv = c[c.conv & (c.close <= y+.5)]; cvz = (c.sw.groupby(c.z).sum() if not p['switch_end'] or y < p['switch_end'] else pd.Series(dtype=float)); cx = c[c.state.eq('ccs')]; run_ = c[live & ~(c.state.eq('ccs') & (c.ccs_on <= y))]
        for (z, g), idx in w.CG.items():
            u = run_[run_.index.isin(idx)]; u0 = c.loc[idx]; W = u.mw.values if len(u) else u0.mw.values; u_ = u if len(u) else u0
            add(z, 'coal', float(u.mw.sum()), np.average(u_.hr, weights=W), np.average(u_.co2r, weights=W), np.full(T, np.average(u_.fuel_usd, weights=W)*(1+.002*(y-2025))), av['coal'][z], 'coal', w.VOM['coal'], a['coal_min_load'])
        CAP = p['capture']
        for z in w.CZ:
            q_ = c[c.z == z]; add(z, 'gasst', cvz.get(z, 0.), float(np.average(q_.hr, weights=q_.mw))*(1+a['switch_hr']), .05291, gp[z], av['gasst'][z], 'coal converted to gas', w.VOM['coal']*.75, new='switch')
            on = cx[(cx.z == z) & (cx.ccs_on <= y)]; u_ = on if len(on) else c[c.z == z]; hr = np.average(u_.hr, weights=u_.mw)*1.443; t45 = s.q45(y, on.ccs_on.min(), sc[z], True) if len(on) else 0.
            add(z, 'coalccs', float(on.mw.sum())*(1-.307), hr, .0957, np.full(T, np.average(u_.fuel_usd, weights=u_.mw)), av['coal'][z], 'coal with capture', w.VOM['coal']+6.2+hr*.0957*CAP*(25-t45), .4, capt=CAP); G[-1]['t45'] = t45
        for z in range(NZ): add(z, 'gascc', s.new['gascc'][z]+s.pipe['gascc'][z], 6.4, .05291, gp[z], av['gascc'][z], 'gascc_new', w.VOM['gascc'], new='gascc'); add(z, 'gasct', s.new['gasct'][z]+s.pipe['gasct'][z], 9.5, .05291, gp[z], av['gasct'][z], 'gasct_new', w.VOM['gasct'], new='gasct')
        for z in range(NZ):
            if STOR[z]: ge = s.q45(y, 2035, sc[z]); add(z, 'gasccs', s.ccs_early[z], 7.1, .05291, gp[z], av['gascc'][z], 'gas with capture, opened by 2037', w.VOM['gasccs']+7.1*.05291*.9*(25-ge), capt=.90); G[-1]['t45'] = ge      # today's 45Q covers only plants begun by 2032
            if STOR[z]: gn = s.q45(y, y, sc[z]); add(z, 'gasccs', s.new['gasccs'][z]-s.ccs_early[z], 7.1, .05291, gp[z], av['gascc'][z], 'gas with capture', w.VOM['gasccs']+7.1*.05291*.9*(25-gn), new='gasccs', capt=.90); G[-1]['t45'] = gn
# every year and case keeps the same list of plant groups, even empty ones, so each solve can start from a relative's solution
        nu = w.nuclear(y); must = np.zeros((NZ, T)); mco2 = np.zeros((NZ, T)); nucg = (nu+s.new['nuclear'])[:, None]*w.AV['nuclear']; nucg[:, R] *= .985; must += nucg
        for k, v in w.MUST.items():
            x = v[:, MO]; must += x; mco2 += x*w.MUST_CO2.get(k, 0)
        must += s.new['geo'][:, None]*.90; imp = w.IMP[:, MO].copy(); nyz, maz = ZI['NY_NYCLI'], ZI['MA']; imp[nyz] += 1250*.6; imp[maz] += 1200*.6; must += imp       # Champlain Hudson and NECEC (assumption: 60% use, given Quebec's low water)
        # variables: build
        H = {}; B = w.BINS; nb = len(B); yc = min(y, 2050); cheap = {t: s.cheap(t, y) for t in ('solar', 'wind', 'offwind', 'batt_p', 'batt_e', *LED)}; cap_ = lambda t: w.capex(t, yc, p['capcost'])*cheap.get(t, 1.); ann = lambda t: cap_(t)*w.crf(a['wacc'], w.LIFE[t])+w.FOM[t]
        ctax = 1/(1-TAX); ptc = lambda sh: sh*PTC*ctax*w.crf(a['wacc'], 30)/w.crf(a['wacc'], CRED_YRS); itc = lambda sh: 1-sh*.30*ctax*(1-.15*TAX)
        csh = lambda t: PO.credit_share(p, t, y) if step == 1 else float(np.mean([PO.credit_share(p, t, q) for q in range(y-step+1, y+1)])); cs = {t: csh(t if t != 'batt' else 'battery') for t in ('solar', 'wind', 'offwind', 'batt', 'nuclear', 'geo', 'ldes')}; cs = {t: v*p['credit_scale'] if v > 0 and p['credits'] and y >= 2030 else v for t, v in cs.items()}; hs = s.a['safe_harbor_gw']-s.safe; frac = lambda t: (max(0., min(1., hs/(35*step))) if cs[t] == -1 else cs[t])
        yr = step; ub = np.zeros(nb); cost = np.zeros(nb); cfm = np.zeros(nb); 
        up = s.expect(y, a['build_look_years'], sc, cp); me = s.marginal() if y > s.years[0] else np.zeros((NZ, T)); WR = w.WT[None]      # each builder judges a plant on the carbon price expected over its first years, and on the power price that goes with it
        gain = lambda x: up*((me[:, R]*x[:, R])@w.WT)      # $/MW-yr more for a clean plant with this output, at the emission rate of whatever sets the price in the hours it runs
        for i, r in enumerate(B.itertuples()):
            t = r.tech; prof = w.CF[t][r.col]; e = prof[R]@w.WT; cfm[i] = e; ex = {'wind': 1.45e6, 'solar': 1.25e6, 'offwind': 5e6}[t]
            cost[i] = (cap_(t)+max(r.adder_usd_kw, 0)*1e3)*w.crf(a['wacc'], 30)+w.FOM[t]-ptc(frac(t))*e*(1 if t != 'offwind' else 1.35)-up[r.z]*float((me[r.z, R]*prof[R])@w.WT)
            ub[i] = max(r.pot-s.vnew[i], 0) if y >= {'solar': 2029, 'wind': 2030, 'offwind': 2033}[t] else 0
        n = m.var('n', (nb,), 0, ub, cost)
        yk = y >= 2028; nt = {}
        early = {t: v for t, v in dict(gascc=2031, gasct=2030, gasccs=2033, nuclear=2034, geo=2029, ldes=2030).items()}
        ngmax = {'gasccs': np.array([4000. if STOR[z] else 0 for z in range(NZ)]), 'nuclear': w.NUCOK*a['nuclear_zone_mw'], 'geo': GEO*1., 'ldes': np.full(NZ, 3000.), 'gascc': np.full(NZ, 6000.), 'gasct': np.full(NZ, 6000.)}
        # a gas plant runs in its best third of the hours (35%, an assumption): there it gains the higher price and pays for its own carbon
        best = np.sort(np.where(np.argsort(np.argsort(-(s.pr[:, R] if y > s.years[0] else np.zeros((NZ, w.NR))), axis=1), axis=1) < .35*w.NR, me[:, R], np.nan), axis=1); gasnet = lambda er: up*(er-np.nan_to_num(np.nanmean(best, axis=1)))*.35*8760
        for t in early:
            c0 = ann(t); 
            if t in ('nuclear', 'geo'): c0 = (cap_(t)*itc(max(cs[t], 0)))*w.crf(a['wacc'], w.LIFE[t])+w.FOM[t]
            if t == 'ldes': c0 = cap_(t)*itc(max(cs[t], 0))*w.crf(a['wacc'], w.LIFE[t])+w.FOM[t]
            if t == 'gasccs': c0 = c0+(1-w.crf(a['wacc'], 30)/w.crf(a['wacc'], 12))*s.q45(y, y, cp)*7.1*.05291*.9*8760*.85      # the credit lasts 12 years, the plant 30: spread it
            if t == 'gascc': c0 = c0+np.maximum(gasnet(.34), 0)                       # never counted as a gain: a growing clean fleet cuts its hours
            if t in ('nuclear', 'geo'): c0 = c0-gain(w.AV['nuclear'] if t == 'nuclear' else np.full((NZ, T), .9))
            nt[t] = m.var('n_'+t, (NZ,), 0, (ngmax[t]*yr if y >= early[t] else 0) if t != 'geo' else np.maximum(GEO-s.new['geo'], 0) if y >= 2029 else 0, c0)
        dy = np.sort(me[:, R].reshape(NZ, -1, 8), axis=2); batt_gain = up*(np.maximum(dy[:, :, 6:].mean(2)-dy[:, :, :2].mean(2)/a['rte_battery'], 0)@(w.WT.reshape(-1, 8).sum(1)/24))      # one megawatt-hour moved a day, from the hours with the cleanest marginal plant to the dirtiest
        # a coal unit that closes this year may switch to gas instead: its owner's choice, against every other way to supply the area. It pays for new burners and a pipeline over its remaining life, and two-thirds of a coal unit's fixed costs
        left = min(a['switch_life'], (p['switch_end'] or 9999)-y); can = newly.values & c.can_switch.values & (left >= 3); infl22 = 1.097
        sw_kw = (a['switch_cap']*(75/c.mw.values)**.35+c['pipe'].values)*infl22; sw_yr = sw_kw*w.crf(a['wacc'], max(left, 1))+.67*(a['fom_coal_a']+a['fom_coal_capex']+.126*(y-c.y0.values)+5.7*c.fgd.values)*1.30
        sw_lost = (0. if not p['refi'] or y < p['expect_from'] else a['switch_loan_value']*(1-(a['loan_gone_share'] if p['switch_loan'] else 0.)))*c.kind.ne('merchant').values; sw_yr = sw_yr+sw_lost      # a closing unit's whole debt can be refinanced; one that switches, only the part for equipment it shuts
        top = np.sort(np.where(np.argsort(np.argsort(-(s.pr[:, R] if y > s.years[0] else np.zeros((NZ, w.NR))), axis=1), axis=1) < .10*w.NR, me[:, R], np.nan), axis=1); swnet = np.maximum(up*(.6-np.nan_to_num(np.nanmean(top, axis=1)))*.10*8760, 0)      # it runs in about the best tenth of the hours; the rise in the carbon price to come counts there
        swu = m.var('switch_unit', (len(c),), 0, np.where(can, c.mw.values, 0.), sw_yr*1e3+swnet[c.z.values]); swz = m.var('switch', (NZ,), 0, np.inf, 0.); k = m.rows('switchz', (NZ,), 0, 0); m.add(k, swz, 1.); m.add(k[c.z.values], swu, -1.); nts = {**nt, 'switch': swz}
        np_ = m.var('n_bp', (NZ,), 0, 15000*yr if yk else 0, (cap_('batt_p')*itc(max(cs['batt'], 0)))*w.crf(a['wacc'], 20)+w.FOM['batt_p']); ne_ = m.var('n_be', (NZ,), 0, np.inf if yk else 0, np.maximum(cap_('batt_e')*itc(max(cs['batt'], 0))*w.crf(a['wacc'], 20)-batt_gain, 0))
        r_ = m.rows('dur', (NZ,), -np.inf, 0); m.add(r_, ne_, 1.); m.add(r_, np_, -8.); r_ = m.rows('durmin', (NZ,), 0, np.inf); m.add(r_, ne_, 1.); m.add(r_, np_, -2.)
        # data centers can be made to wait
        dcnew = np.maximum(dc-s.dc_at(2026), 0)/8760; dw = m.var('dcwait', (NZ,), 0, dcnew, a['dc_defer_usd_mw']+45*8760)
        fshare = a['dc_flex_share'] if p['largeload'] and y >= 2030 else 0.; elig = np.maximum(dc-s.dc_at(p['flex_from']), 0)/8760; flexmw = fshare*elig      # only sites that connect after the act
        dwo = m.var('dcwait_old', (NZ,), 0, np.maximum(dcnew-elig, 0), .2*a['dc_defer_usd_mw']); dwn = m.var('dcwait_new', (NZ,), 0, elig, 0.); k = m.rows('dcwho', (NZ,), 0, 0); m.add(k, dw, 1.); m.add(k, dwo, -1.); m.add(k, dwn, -1.)      # the newest sites wait first; a site still waiting can't be turned down
        fl = m.var('dcflex', (NZ, w.NS), 0, flexmw[:, None], 300.); k = m.rows('dcflexable', (NZ, w.NS), -np.inf, flexmw[:, None]); m.add(k, fl, 1.); m.add(k, dwn[:, None], fshare)
        # variables: dispatch
        ng = len(G); zg = np.array([g['z'] for g in G]); capm = np.stack([g['cap']*g['av'] for g in G]); mc = np.stack([np.broadcast_to(g['mc'], (T,)) for g in G]); isnew = np.array([g['new'] is not None for g in G]); WW = WTA[None, :]
        pv = m.var('p', (ng, T), 0, np.where(isnew[:, None], np.inf, capm), mc*WW); rr = m.rows('newcap', (int(isnew.sum()), T), -np.inf, capm[isnew]); idx = np.where(isnew)[0]; m.add(rr, pv[idx], 1.) if len(idx) else None
        for j, i in enumerate(idx): m.add(rr[j], np.full(T, nts[G[i]['new']][G[i]['z']]), -G[i]['av'])
        ex_v = {t: (w.VRE0[t]+s.pipe[t]) for t in ('wind', 'solar', 'offwind')}; vav = np.zeros((NZ, T)); vt = {t: np.zeros(NZ) for t in ex_v}
        for t in ex_v:
            for z in range(NZ):
                if ex_v[t][z] > 0: k = w.z_col(t, z, 0); vav[z] += ex_v[t][z]*w.CF[t][k]*w.RAT.get((t, ZS[z]), w.RATN.get(t, .92)); vt[t][z] = ex_v[t][z]*(w.CF[t][k][R]@w.WT)*w.RAT.get((t, ZS[z]), w.RATN.get(t, .92))
        for i, r in enumerate(B.itertuples()):
            if s.vnew[i] > 0: vav[r.z] += s.vnew[i]*w.CF[r.tech][r.col]; vt[r.tech][r.z] += s.vnew[i]*cfm[i]
        L_ = L; act = sum(v for a0, a1, v, _ in s.cohort if a0 <= y < a1)*1e9/PTC/max(sum(v.sum() for v in vt.values()), 1.); spill = .5+ptc(max(frac('wind'), frac('solar'), min(act, max(p['credit_scale'], 1.)))); cu = m.var('curt', (NZ, T), 0, np.inf, spill*WW)      # credits are paid on power delivered: throwing it away loses them
        un = m.var('uns', (NZ, T), 0, np.maximum(L_, 0), np.where(np.arange(T) < w.NR, a['voll']*WTA, a['voll_stress']*3.)[None])
        e = w.HYD[:, MO]*3/(w.DAYS_[MO]*24) if hasattr(w, 'DAYS_') else w.HYD[:, MO]*3/(DAYS[MO]*24); hlo = np.minimum(.35*e/3, w.HCAP[:, None]); hhi = np.repeat(w.HCAP[:, None]*.90, T, 1); hy = m.var('hyd', (NZ, T), hlo, np.maximum(hlo, hhi), 0.); nd = T//8; he = m.rows('hyde', (NZ, nd), 0, e.reshape(NZ, nd, 8).sum(2)*1.001); m.add(np.repeat(he[:, :, None], 8, 2).reshape(NZ, T), hy, 3.)
        fv = m.var('fwd', (len(LK), T), 0, fwd[:, None], (LK.hurdle.values[:, None]+.02)*WW); rv = m.var('rev', (len(LK), T), 0, rev[:, None], (LK.hurdle.values[:, None]+.02)*WW)
        bal = m.rows('bal', (NZ, T), L_-must-vav, L_-must-vav); t_ = np.arange(T)
        m.add(bal[zg], pv, 1.); m.add(bal, cu, -1.); m.add(bal, un, 1.); m.add(bal, hy, 1.); m.add(bal, dw[:, None], 1.*mul[None]); m.add(bal[:, w.NR:], fl, 1.)
        ia, ib, ls = LK.ia.values, LK.ib.values, LK.loss.values[:, None]; m.add(bal[ia], fv, -1.); m.add(bal[ib], fv, 1-ls); m.add(bal[ib], rv, -1.); m.add(bal[ia], rv, 1-ls)
        for i, r in enumerate(B.itertuples()):
            m.add(bal[r.z], np.full(T, n[i]), w.CF[r.tech][r.col]*(ub[i] > 0))
        m.add(bal, nt['nuclear'][:, None], w.AV['nuclear']); m.add(bal, nt['geo'][:, None], .9)
        # storage: batteries, pumped hydro (cycling within each day; within each two-day event), long-duration (drawn down in events)
        nb0 = w.BAT.mw.reindex(range(NZ)).fillna(0).values+s.bp; eb0 = w.BAT.e.reindex(range(NZ)).fillna(0).values+s.be; ph = w.PSH.reindex(range(NZ)).fillna(0).values
        cyc = np.concatenate([np.repeat(np.arange(w.NR//8), 8), np.repeat(w.NR//8+np.arange(w.NS//16), 16)]); prev = t_-1; first = np.r_[True, cyc[1:] != cyc[:-1]]; last = {k: np.where(cyc == k)[0][-1] for k in np.unique(cyc)}; prev = np.where(first, [last[k] for k in cyc], t_-1)
        for nm, P0, E0, rte, zz in (('b', nb0, eb0, a['rte_battery'], np.arange(NZ)), ('h', ph, ph*a['psh_hours'], a['rte_psh'], np.where(ph > 0)[0])):
            q = np.sqrt(rte); nz = len(zz); fx = nm == 'h'; ch = m.var('ch_'+nm, (nz, T), 0, P0[zz, None] if fx else np.inf, .4*WW); di = m.var('di_'+nm, (nz, T), 0, P0[zz, None] if fx else np.inf, .4*WW); so = m.var('so_'+nm, (nz, T), 0, E0[zz, None] if fx else np.inf)
            k = m.rows('soc_'+nm, (nz, T), 0, 0); m.add(k, so, 1.); m.add(k, so[:, prev], -1.); m.add(k, ch, -3*q); m.add(k, di, 3/q); m.add(bal[zz], ch, -1.); m.add(bal[zz], di, 1.)
            if not fx:
                k = m.rows('bpow', (nz, T), -np.inf, P0[:, None]); m.add(k, ch, 1.); m.add(k, di, 1.); m.add(k, np_[:, None], -1.); k = m.rows('bene', (nz, T), -np.inf, E0[:, None]); m.add(k, so, 1.); m.add(k, ne_[:, None], -1.)
        ld = m.var('ld', (NZ, w.NS), 0, np.inf, .5); k = m.rows('ldp', (NZ, w.NS), -np.inf, s.new['ldes'][:, None]*.95); m.add(k, ld, 1.); m.add(k, nt['ldes'][:, None], -.95); m.add(bal[:, w.NR:], ld, 1.)   # 100 hours covers a two-day event
        # PJM's reserve requirement: rated plants, storage and turn-down must cover the peak times PJM's factor, or the shortage carries the auction's price
        rt = AD.rating(y); PJ = AD.PJ; fac = AD.factor(y)*AD.scale(); ucap = {}
        def rated(t, v): ucap[t] = ucap.get(t, 0.)+float(v)
        for g in G:
            if PJ[g['z']]: rated(g['tech'], g['cap']*rt[g['tech']])
        rated('nuclear', (nu+s.new['nuclear'])[PJ].sum()*rt['nuclear']); rated('water', (w.HCAP+ph)[PJ].sum()*AD.WATER); rated('ldes', s.new['ldes'][PJ].sum()*rt['ldes']); rated('dr', AD.DR*rt['dr']); rated('other', AD.OTHER); rated('datacenters', flexmw[PJ].sum()*rt['dr'])
        for t in ex_v: rated(t, ex_v[t][PJ].sum()*rt[t])
        pb_ = PJ[B.z.values]; [rated(t, s.vnew[pb_ & (B.tech.values == t)].sum()*rt[t]) for t in ex_v]; edge = PJ[ia] != PJ[ib]; rated('links', s.addf[edge].sum()*a['pjm_link_credit'])
        want = fac*(L_/mul)[PJ].sum(0).max(); on_ = p['pjm_rule'] and y >= 2027; j4, j8 = rt['battery4'], (rt['battery8']-rt['battery4'])/4; zp = np.where(PJ)[0]
        b1 = m.var('pjm_batt', (1,), 0, AD.storage_room(y)*j4, 0.); b2 = m.var('pjm_batt_more', (1,), 0, np.inf, 0.); sh_ = m.var('pjm_short', (1,), 0, np.inf, a['pjm_price_cap'] if y < 2030 else a['pjm_price'])
        k = m.rows('pjm_b4', (1,), -np.inf, eb0[PJ].sum()*j4/4); m.add(k, b1, 1.); m.add(k, b2, 1.); m.add(np.full(len(zp), k[0]), ne_[zp], -j4/4)
        k = m.rows('pjm_b8', (1,), -np.inf, nb0[PJ].sum()*(j4-4*j8)+eb0[PJ].sum()*j8); m.add(k, b1, 1.); m.add(k, b2, 1.); m.add(np.full(len(zp), k[0]), np_[zp], -(j4-4*j8)); m.add(np.full(len(zp), k[0]), ne_[zp], -j8)
        k = m.rows('pjm', (1,), want-sum(ucap.values()) if on_ else -np.inf, np.inf); m.add(k, b1, 1.); m.add(k, b2, .5); m.add(k, sh_, 1.); i_ = np.where(pb_)[0]; m.add(np.full(len(i_), k[0]), n[i_], np.array([rt[t] for t in B.tech.values[i_]])*(ub[i_] > 0)); m.add(np.full(len(zp), k[0]), dw[zp], fac); m.add(np.full(len(zp), k[0]), dwn[zp], -fshare*rt['dr'])
        for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'ldes'): m.add(np.full(len(zp), k[0]), nt[t][zp], rt[t])
        m.add(np.full(len(zp), k[0]), swz[zp], rt['gasst'])
        # limits shared by the whole country
        lm = s.line_work(y)/1e3; dcg = (dc-s.dc_at(s.last)).sum()/8760*1.25/yr; used = dict(crew=CREW['line']*lm*1e3+CREW['dc']*dcg, equip=EQUIP['line']*lm*1e3+EQUIP['dc']*dcg); PB = dict(solar=got['solar'].sum(), wind=got['wind'].sum(), offwind=got['offwind'].sum(), batt=bp.sum(), gascc=got['gascc'].sum(), gasct=got['gasct'].sum())
        s.usedlim = {}; s.pre = {}; s.held_back = {}; XV = []

        def chain(row, k, ch, pre, less=0.):
            """One supply chain's row: normal output, then steps beyond it at rising prices."""
            n_ = len(ch.avg); r_ = m.rows(row, (n_,), -np.inf, np.maximum(ch.avg*yr-pre, 0)-less); s.pre[k] = np.broadcast_to(np.asarray(pre, float), (n_,)).copy()
            for j, (size, cost_) in enumerate(ch.steps(a['wacc'])): x_ = m.var(f'x_{row}{j}', (n_,), 0, size*yr, cost_); m.add(r_, x_, -1.); XV.append((k, f'x_{row}{j}', cost_))
            return r_
        for nm, C_ in (('crew', CREW), ('equip', EQUIP)):
            pre = used[nm]*yr+sum(C_[t]*v for t, v in PB.items()); s.held_back[nm] = C_['dc']*s.dcprev; k = chain(nm, nm, s.ch[nm], pre, s.held_back[nm]); s.usedlim[nm] = pre/yr
            for t in ('solar', 'wind', 'offwind'): j = np.where(B.tech.values == t)[0]; m.add(np.full(len(j), k[0]), n[j], C_[t])
            m.add(np.full(NZ, k[0]), np_, C_['batt'])
            for t in nt: m.add(np.full(NZ, k[0]), nt[t], C_[t])
            m.add(np.full(NZ, k[0]), dw, -C_['dc'])
        k = chain('turbine', 'turbine', s.ch['turbine'], got['gascc'].sum()+got['gasct'].sum()); [m.add(np.full(NZ, k[0]), nt[t], 1.) for t in ('gascc', 'gasct', 'gasccs')]
        k = chain('windind', 'wind', s.ch['wind'], got['wind'].sum()); j = np.where(B.tech.values == 'wind')[0]; m.add(np.full(len(j), k[0]), n[j], 1.)
        k = chain('windzone', 'windzone', s.ch['windzone'], got['wind']); m.add(k[B.z.values[j]], n[j], 1.)      # developers, landowners, local permits and crews in one area: an area new to wind starts small and grows if wind pays there
        k = chain('solarzone', 'solarzone', s.ch['solarzone'], got['solar']); j = np.where(B.tech.values == 'solar')[0]; m.add(k[B.z.values[j]], n[j], 1.)
        for t in ('solar', 'offwind'): j = np.where(B.tech.values == t)[0]; k = chain(ROWOF[t], t, s.ch[t], got[t].sum()); m.add(np.full(len(j), k[0]), n[j], 1.)
        k = chain('battind', 'battery', s.ch['battery'], be.sum()); m.add(np.full(NZ, k[0]), ne_, 1.)
        for t in ('nuclear', 'geo', 'gasccs', 'ldes'): k = chain(ROWOF[t], t, s.ch[t], 0.); m.add(np.full(NZ, k[0]), nt[t], 1.)
        # connections by region; a closed plant's own connection can be reused outside the queue
        preg = np.zeros(w.NG); [np.add.at(preg, w.RI, CONN_W[t]*got[t]) for t in ('wind', 'solar', 'offwind', 'gascc', 'gasct')]; np.add.at(preg, w.RI, .5*bp); ru = np.zeros(w.NG); np.add.at(ru, w.RI, s.reuse*.8)
        k = m.rows('conn', (w.NG,), -np.inf, np.maximum(lim['conn']*yr-preg, 0)+ru); m.add(k[w.RI[B.z.values]], n, 1.); m.add(k[w.RI], np_, .5); [m.add(k[w.RI], nt[t], CONN_W[t]) for t in nt]; cm = m.var('conn_more', (w.NG,), 0, lim['conn_more']*yr, lim['conn_more_cost']*w.crf(a['wacc'], 30)); m.add(k, cm, -1.); m.add(k[w.RI], swz, .8)      # a unit that switches keeps its own connection
        # clean electricity standard (tradable; suppliers may pay instead) and state standards
        tot = (L_[:, R]@w.WT); must_clean = (nucg[:, R]@w.WT).sum()+((s.new['geo']*.9*8760).sum()+w.MUST['geo'].sum()*730.5*1+w.MUST['csp'].sum()*730.5); vtot = sum(v.sum() for v in vt.values()); hydt = w.HYD.sum(); sh29 = s.share29 or .47; need = PO.ces_share(p, y, sh29/a['sales_share']); s.need = need
        acp = m.var('acp', (1,), 0, np.inf, p['ces_cap']*1e3); base = must_clean+vtot
        # yearly curtailment and captured output by zone, so the standards' national sums stay sparse; hydro's yearly energy is fixed by water
        cz_ = m.var('curt_z', (NZ,), 0, np.inf, 0.); k = m.rows('curt_z', (NZ,), 0, 0); m.add(k, cz_, 1000.); m.add(np.repeat(k[:, None], w.NR, 1), cu[:, R], -w.WT[None]/1.); base = base+hydt
        ccsi = [i for i, g in enumerate(G) if g['capt'] > 0]; cc_ = np.array([.9 if G[i]['capt'] >= .9 else 0. for i in ccsi])[:, None]; cg_ = m.var('capt_g', (len(ccsi),), 0, np.inf, 0.); k = m.rows('capt_g', (len(ccsi),), 0, 0); m.add(k, cg_, 1000.); m.add(np.repeat(k[:, None], w.NR, 1), pv[ccsi][:, R], -cc_*w.WT[None])
        k = m.rows('ces', (1,), need*a['sales_share']*tot.sum()-base, np.inf); m.add(k, acp, 1e3); m.add(np.full(nb, k[0]), n, cfm*(ub > 0)); m.add(np.full(NZ, k[0]), cz_, -1000.); m.add(np.full(len(ccsi), k[0]), cg_, 1000.); m.add(np.full(NZ, k[0]), nt['nuclear'], (w.AV['nuclear'][:, R]@w.WT)); m.add(np.full(NZ, k[0]), nt['geo'], .9*8760)
        m.add(np.full(NZ, k[0]), dw, need*a['sales_share']*8760)      # the law counts a share of what suppliers sell, not of all the power the grid carries
        rq, cq = w.state_req(y); grp = [w.RGRP[r] for r in Z.transreg]; gs = sorted(set(grp)); gi = np.array([gs.index(g) for g in grp]); ne = ((s.new['geo'][:, None]*.9)@np.full((1, 1), 8760)).ravel()+w.MUST['geo'].sum(1)*730.5+w.MUST['bio'].sum(1)*730.5+w.MUST['csp'].sum(1)*730.5; vz = sum(vt.values()); nz_ = nucg[:, R]@w.WT
        for nm, rqv, ex in (('rps', rq, ne+vz), ('sces', cq, ne+vz+nz_+w.HYD.sum(1)+w.IMP.sum(1)*730.5)):
            D = np.bincount(gi, rqv*a['sales_share']*tot, len(gs)); X = np.bincount(gi, ex, len(gs)); ac = m.var('acp_'+nm, (len(gs),), 0, np.inf, 50e3); k = m.rows(nm, (len(gs),), D-X, np.inf); m.add(k, ac, 1e3); m.add(k[gi[B.z.values]], n, cfm*(ub > 0)); m.add(k[gi], cz_, -1000.); 
            if nm == 'sces': m.add(k[gi], nt['nuclear'], w.AV['nuclear'][:, R]@w.WT)
            m.add(k[gi], nt['geo'], .9*8760)
        k_ = str(y); bs = BASIS.get(k_) if BASIS.get(k_) is not None else s.lastb; m.solve(time=100, solver='simplex', basis=bs)
        if m.status != 'Optimal': m.solve(time=600, solver='ipm', crossover='on')      # hard years: interior point, then a clean corner solution
        s.lastb = m.basis; s.m = m; O_iter = m.iters
        s.bases[k_] = m.basis
        g_ = m.val
        if m.status not in ('Optimal', 'Unknown'): print('WARN', y, m.status)
        # ---- read results
        price = m.dual('bal'); pr = price/WTA[None]; gen = g_('p'); e_ = gen[:, R]@w.WT; O = dict(year=y, status=m.status, n=m.n); fz = lambda t: np.bincount(zg, e_*np.array([g['tech'] == t for g in G]), NZ)/1e6
        co2 = np.bincount(zg, e_*np.array([g['hr']*g['co2'] for g in G]), NZ)/1e6+(mco2[:, R]@w.WT)/1e6; curt = g_('curt')[:, R]@w.WT; nn = np.maximum(g_('n'), 0); nn[nn < 1] = 0
        addv = {t: np.zeros(NZ) for t in ex_v}; bnp, bne = np.maximum(g_('n_bp'), 0), np.maximum(g_('n_be'), 0); s.bp += bnp; s.be += bne
        for i, r in enumerate(B.itertuples()):
            addv[r.tech][r.z] += nn[i]; vt[r.tech][r.z] += nn[i]*cfm[i]
        s.vnew += nn; NT_ = {t: np.where(g_('n_'+t) < 1, 0, g_('n_'+t)) for t in nt}
        for t in nt: s.new[t] += NT_[t]
        if y <= 2037: s.ccs_early += NT_['gasccs']
        
        if y > 2027: s.safe += (nn[B.tech.values == 'wind'].sum()+nn[B.tech.values == 'solar'].sum())/1e3 if cs['solar'] == -1 else 0
        # (the loan saving that a switching owner gives up is a transfer, so it isn't in the cost)
        x_ = np.maximum(g_('switch_unit'), 0); x_[x_ < 1] = 0; swv = np.bincount(c.z.values, x_, NZ); c['sw'] = c.sw.values+x_; c['conv'] = c.sw.values > .5*c.mw.values; c.loc[x_ > .5*c.mw.values, 'why'] = c.why+'; converted to burn gas'; s.swcost += float((x_*(sw_yr-sw_lost)).sum()*1e3); s.reuse = np.maximum(s.reuse-swv, 0)
        vsum = sum(vt.values()); cshare = curt/np.maximum(vsum, 1)
        gz = {t: vt[t]*(1-cshare)/1e6 for t in vt}; gz['hydro'] = g_('hyd')[:, R]@w.WT/1e6; gz['nuclear'] = (nucg[:, R]@w.WT+NT_['nuclear']*(w.AV['nuclear'][:, R]@w.WT))/1e6; gz['geo'] = (s.new['geo']*.9*8760+w.MUST['geo'].sum(1)*730.5)/1e6
        for t in ('coal', 'gascc', 'gasct', 'gasst', 'oil', 'gasccs', 'coalccs'): gz[t] = fz(t)
        for k in ('chp_gascc', 'chp_gasct', 'chp_gasst', 'chp_coal', 'chp_oil'): gz[k[4:]] = gz[k[4:]]+w.MUST[k].sum(1)*730.5/1e6
        gz['bio'] = w.MUST['bio'].sum(1)*730.5/1e6; gz['other'] = w.MUST['other'].sum(1)*730.5/1e6; gz['solar'] = gz['solar']+w.MUST['csp'].sum(1)*730.5/1e6
        capz = {t: ex_v[t]+0. for t in ex_v}
        for i, r in enumerate(B.itertuples()): capz[r.tech][r.z] += s.vnew[i]
        TT = w.THERM[s.ret > y].groupby(['tech', 'z']).mw.sum(); fr = lambda t: TT[t].reindex(range(NZ)).fillna(0).values if t in TT.index.get_level_values(0) else np.zeros(NZ)
        capz.update(coal=co.groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values+cx[cx.ccs_on > y].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values, coalccs=cx[cx.ccs_on <= y].groupby('z').mw.sum().reindex(range(NZ)).fillna(0).values*(1-.307), gascc=fr('gascc')+s.new['gascc']+s.pipe['gascc'], gasct=fr('gasct')+s.new['gasct']+s.pipe['gasct'], gasst=fr('gasst')+cvz.reindex(range(NZ)).fillna(0).values+swv, oil=fr('oil'), nuclear=nu+s.new['nuclear'], geo=s.new['geo'].copy(), gasccs=s.new['gasccs'].copy(), battery=nb0+bnp, ldes=s.new['ldes'].copy(), hydro=w.HCAP, psh=ph)
        # value of moving one more megawatt on each corridor, $/MW-year: price gap less losses and trading cost, both directions
        gap = lambda x, z_, l_: np.maximum(pr[z_]*(1-l_)-pr[x]-LK.hurdle.values[:, None], 0); vlink = (gap(ia, ib, ls)+gap(ib, ia, ls))[:, R]@w.WT+(np.minimum(np.maximum(price[ib]*(1-ls)-price[ia], 0), 15e3)+np.minimum(np.maximum(price[ia]*(1-ls)-price[ib], 0), 15e3))[:, S].sum(1)
        x2 = lambda k: -m.dual(k); bind = dict(crew=float(x2('crew')[0]), equip=float(x2('equip')[0]), turbine=float(x2('turbine')[0]), wind=float(x2('windind')[0])); connd = x2('conn')
        rz = -m.z[m.names['n']]; sit = np.zeros(w.NG); np.maximum.at(sit, w.RI[B.z.values], np.where(ub > 0, np.maximum(rz, 0), 0)); np.maximum.at(sit, w.RI, np.maximum(x2('windzone'), x2('solarzone'))); O['siting'] = sit
        # public money: production credits for ten years, investment credits when built, 45Q, and the federal share of grid lines
        for i, r in enumerate(B.itertuples()):
            if nn[i] > 0 and frac(r.tech) > 0: s.cohort.append((y, y+10, nn[i]*cfm[i]*(1-0)*frac(r.tech)*PTC*(1.35 if r.tech == 'offwind' else 1.)/1e9, r.z))
        for t in ('wind', 'solar', 'offwind'):
            if got[t].sum() > 0 and y <= 2030: s.cohort.append((y, y+10, sum(got[t][z]*(w.CF[t][w.z_col(t, z, 0)][R]@w.WT)*w.RAT.get((t, ZS[z]), .85) for z in range(NZ) if got[t][z] > 0)*PTC/1e9, -1))
        itc_ = .30*((bnp.sum()+bp.sum())*cap_('batt_p')+(bne.sum()+be.sum())*cap_('batt_e'))*max(cs['batt'], 0)+sum(.30*NT_[t].sum()*cap_(t)*max(cs[t], 0) for t in ('nuclear', 'geo', 'ldes')); O['credits_bn'] = sum(v for a0, a1, v, _ in s.cohort if a0 <= y < a1)+itc_/1e9/yr
        for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'ldes'): rated(t, NT_[t][PJ].sum()*rt[t])
        for t in ex_v: rated(t, addv[t][PJ].sum()*rt[t])
        rated('gasst', swv[PJ].sum()*rt['gasst'])      # coal units that switch to gas this year
        ucap['battery'] = float(g_('pjm_batt')[0]+.5*g_('pjm_batt_more')[0]); ucap['datacenters'] -= fshare*rt['dr']*float(g_('dcwait_new')[PJ].sum()); need_ = want-fac*float(g_('dcwait')[PJ].sum()); have_ = sum(ucap.values()); s.pjmv = 0. if not p['pjm_rule'] else a[f'pjm_auction_{y}']*365 if y <= 2028 else float(m.dual('pjm')[0]); O['pjm'] = dict(need=need_, have=have_, short=max(need_-have_, 0.), peak=need_/AD.factor(y), price=s.pjmv, parts=ucap)
        s.dcprev = float(g_('dcwait').sum()); acpv = float(g_('acp')[0])*1e3; cl = (gz['wind']+gz['solar']+gz['offwind']+gz['hydro']+gz['nuclear']+gz['geo']+.9*gz['gasccs']+(CAP if CAP >= .9 else 0)*gz['coalccs']).sum(); allg = sum(v.sum() for v in gz.values()); O['clean_share'] = cl/allg
        capval = price[:, S].sum(1); stress_uns = g_('uns')[:, S]
        load_twh = (tot-g_('dcwait')*8760)/1e6
        O.update(gen={t: v for t, v in gz.items()}, cap=capz, co2=co2, load=load_twh, curt=curt/1e6*1., uns=(g_('uns')[:, R]@w.WT)/1e6, suns=stress_uns.max(1), price=(pr[:, R]*L_[:, R])@w.WT/np.maximum(tot, 1), capval=capval, add={**addv, **NT_, 'battery': bnp+bp, 'battery_mwh': bne+be}, arrive=got, step=yr, conn=connd, connlim=lim['conn'], bind=bind, lim={k: float(lim[k]) for k in CHAINS},
            flow=((g_('fwd')[:, R]@w.WT)-(g_('rev')[:, R]@w.WT))/1e6, linkcap=fwd.copy(), vlink=vlink, dcwait=g_('dcwait'), roof_gw=s.roof, demand_response=s.dfac.copy(), cheap=dict(cheap), acp_twh=acpv/1e6, need=need, cesprice=float(m.dual('ces')[0]) if need else 0., carbon=cp, parts=parts, miles=lm*1e3, phi=s.phi[y], gasprice=float((gp[:, R]@w.WT).mean()/8760), dcload=dc/1e6, used=dict(s.usedlim))
        vn = {t: np.zeros(NZ) for t in ex_v}
        for i, r in enumerate(B.itertuples()): vn[r.tech][r.z] += s.vnew[i]
        O['vnew'] = vn; O['batt_mwh'] = eb0+bne; O['gnew'] = {t: s.new[t]+s.pipe[t] for t in ('gascc', 'gasct')}; O['conv_mw'] = cvz.reindex(range(NZ)).fillna(0).values+swv; i_sw = [i for i, g in enumerate(G) if g['new'] == 'switch']; O['conv_twh'] = float(sum(e_[i] for i in i_sw)/1e6); O['conv_co2'] = float(sum(e_[i]*G[i]['hr']*.05291 for i in i_sw)/1e6)
        O['bnew'] = float(bnp.sum()); O['capture'] = float(sum(e_[i]*G[i]['hr']*(.0957 if 'coal' in G[i]['tech'] else .05291)*G[i]['capt'] for i in range(ng) if G[i]['capt'])/1e6); fuelc = sum((gen[i][R]*(np.broadcast_to(G[i]['fuel'], (T,))[R]*G[i]['hr']))@w.WT for i in range(ng)); gasuse = sum(e_[i]*G[i]['hr'] for i in range(ng) if G[i]['tech'].startswith('gas'))/1e6
        O['vom_bn'] = sum(e_[i]*(w.VOM['coal']+6.2 if G[i]['tech'] == 'coalccs' else w.VOM[G[i]['tech']]) for i in range(ng))/1e9+gz['nuclear'].sum()*w.VOM['nuclear']/1e3; O['gas_tbtu'] = gasuse; O['fuel_bn'] = fuelc/1e9; O['carbon_bn'] = co2.sum()*cp/1e3; O['acp_bn'] = acpv*p['ces_cap']/1e9; O['coal_mw'] = float(capz['coal'].sum())
        nb_ = {t: addv[t].sum() for t in addv}; O['capex_bn'] = (sum((addv[t].sum()+got[t].sum())*cap_(t) for t in addv)+sum((NT_[t].sum()+(got[t].sum() if t in got else 0))*cap_(t) for t in nt)+(bnp.sum()+bp.sum())*cap_('batt_p')+(bne.sum()+be.sum())*cap_('batt_e'))/1e9/yr
        s.itc_yr = s.__dict__.get('itc_yr', 0.)+itc_*w.crf(a['wacc'], 20); s.grid_yr = sum(.25*(l.get('cost') or l['miles']*4e6) for l in s.lines if l.get('on') and l.get('start') and 2030 <= l['start'] <= 2039)*(w.crf(a['wacc'], 40)+.015) if p['gridmoney'] else 0.
        O['aid_bn'] = (sum(v for a0, a1, v, _ in s.cohort if a0 <= y < a1)*1e9+s.itc_yr+s.grid_yr)/1e9      # what credits and grid money take off customers' yearly costs; investment credits spread over 20 years
        O['spur_yr'] = float((nn*np.maximum(B.adder_usd_kw.values, 0)).sum())*1e3*w.crf(a['wacc'], 30); O['capex_bn'] += float((nn*np.maximum(B.adder_usd_kw.values, 0)).sum())*1e3/1e9/yr; O['conn_more_yr'] = float(np.maximum(m.val('conn_more'), 0).sum())*a['conn_quit_cost']*1e3*w.crf(a['wacc'], 30); O['cost'] = s.costs(y, O, capz, cap_, a, cp); O['q45_bn'] = float(sum(e_[i]*G[i]['hr']*(.05291 if G[i]['tech'] == 'gasccs' else .0957)*G[i]['capt']*G[i]['t45'] for i in range(ng) if G[i]['capt'])/1e9); O['grid_public_bn'] = (.25*sum((l.get('cost') or l['miles']*4e6) for l in s.lines if l.get('done') and l.get('start') and 2030 <= l['start'] <= 2039 and y-yr+.5 < l['done'] <= y+.5)/1e9/yr if p['gridmoney'] else 0.); qz = np.zeros(NZ); [qz.__setitem__(G[i]['z'], max(qz[G[i]['z']], G[i]['t45'])) for i in range(ng) if G[i]['tech'] == 'gasccs']; O['q45g'] = qz*(s.ccs_early.sum()/max(s.new['gasccs'].sum(), 1.) if y > 2037 else 1.); O['q45c'] = float(max([g['t45'] for g in G if g['tech'] == 'coalccs'], default=0.)); O['gas_leak'] = gasuse*1e6*.0189*.022*1.0/1e6     # million tons of methane at a 2.2% leak rate (assumption); 18.9 kg of methane in a million Btu
        if y <= 2029: s.share29 = O['clean_share']
        s.O = O; s.gp = gp; s.sc = sc; s.pr = pr; s.price = price; s.nxt = next((q for q in s.years if q > y), y+1)      # the next year solved: what owners decide now has to last until then
        gasref = s.__dict__.setdefault('gas0', gasuse); s.gasmult = float(np.clip((gasuse/ (gasref*interp_ref(y)))**.25, .85, 1.35))      # gas prices move with the power sector's own use (elasticity 0.25 against AEO's path; assumption)
        # connections used by reuse
        useN = np.zeros(NZ); np.add.at(useN, B.z.values, nn); useN += sum(NT_[t]*CONN_W[t] for t in nt)+.5*bnp; ug = np.zeros(w.NG); np.add.at(ug, w.RI, useN); over = np.maximum(ug-np.maximum(lim['conn']*yr-preg, 0), 0)/.8; tot_ = np.zeros(w.NG); np.add.at(tot_, w.RI, s.reuse); s.reuse = s.reuse*(1-np.minimum(over/np.maximum(tot_, 1e-6), 1))[w.RI]*.85**yr
        s.after(y, step, m, bind, connd, preg, ru, addv, NT_, bne, be, got, B, nn, price, L_, tot, need, O, XV); s.coal_decide(y, step, sc, capval); s.nb = 0; s.start_lines(y, step, vlink); O['lines'] = [(l['id'], l.get('status', ''), l.get('done')) for l in s.lines]; s.last = y; s.out[y] = O
        if s.log: print(y, m.status, m.iters, f"clean {O['clean_share']:.3f} CO2 {co2.sum():.0f} coal {O['coal_mw']/1e3:.0f} GW load {load_twh.sum():.0f} add s{(addv['solar'].sum()+got['solar'].sum())/1e3/yr:.0f} w{(addv['wind'].sum()+got['wind'].sum())/1e3/yr:.0f} b{(bnp.sum()+bp.sum())/1e3/yr:.0f} g{(NT_['gascc'].sum()+NT_['gasct'].sum()+got['gascc'].sum()+got['gasct'].sum())/1e3/yr:.0f} curt {curt.sum()/1e6:.0f} price {np.average(O['price'], weights=tot):.0f} dcwait {O['dcwait'].sum()/1e3:.1f} suns {O['suns'].sum()/1e3:.1f} acp {acpv/1e6:.0f} bind", {k: round(v/1e3) for k, v in bind.items()}, 'conn', {w.REG[i][:5]: round(v/1e3) for i, v in enumerate(connd) if v > 500}, 'lines', sum(1 for l in s.lines if l.get('on')), flush=True)
        return O

    def q45(s, y, on, sc, retro=False):
        """45Q value per ton stored that adds to the carbon price avoided, for a plant whose capture opened in `on`. Law today: $85 for 12 years if construction starts
        before 2033 (a retrofit takes seven years, a new plant about five), on top of any price avoided. With CLI-4R.01 (DEC-2026-11-14-01): a retrofit of an existing plant begun
        in 2030-39 gets both; all other capture earns the larger of the two."""
        begun = on-(7 if retro else 5); v = 85. if y < on+12 else 0.
        if s.p['ccs45q'] and retro: return v if begun <= 2039 else 0.
        if begun > 2032: return 0.
        return max(v-sc, 0.) if s.p['ccs45q'] else v

    def costs(s, y, O, capz, cap_, a, cp):
        """What the power system costs this year (billion 2025 dollars): fuel, running, and yearly payments on what has been built since 2025. Not a full revenue requirement: existing plants' and wires' past costs are left out."""
        c = 0; A_ = O['add']; s.annu = s.__dict__.setdefault('annu', 0.); g = O['arrive']; crf = lambda t: w.crf(a['wacc'], w.LIFE[t])
        for t in ('solar', 'wind', 'offwind'): s.annu += (A_[t].sum()+g[t].sum())*(cap_(t)*crf(t)+w.FOM[t])
        for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'geo', 'ldes'): s.annu += (A_[t].sum()+(g[t].sum() if t in g else 0))*(cap_(t)*crf(t)+w.FOM[t])
        s.annu += A_['battery'].sum()*(cap_('batt_p')*crf('batt_p')+w.FOM['batt_p'])+A_['battery_mwh'].sum()*cap_('batt_e')*crf('batt_e')
        s.annu += O['conn_more_yr']+O['spur_yr']      # grid upgrades that keep projects from quitting, at full cost, whoever pays; and each wind and solar plant's own line and substation
        s.annu += sum(g[t].sum() for t in ('gascc', 'gasct'))*a['turbine_premium_now']*1e3*crf('gascc')      # gas plants already ordered paid today's scarce-turbine price; new orders pay what the run produces
        ln = sum((l.get('cost') or l['miles']*4e6) for l in s.lines if l.get('on') and (l.get('done') or 0) > 2026)*(w.crf(a['wacc'], 40)+.015); fc = s.coal[s.coal.state.isin(['run', 'notice'])]; coalf = float((fc.mw*s.fom(fc, y)).sum()*1e3)
        ccs = s.coal[s.coal.state.eq('ccs')]; coalf += float((ccs.mw*s.fom(ccs, y)).sum()*1e3) if len(ccs) else 0.; on = ccs[ccs.ccs_on <= y]; capf = float(on.mw.sum())*.693*(a['cap_ccs_coal']*w.crf(a['ccs_hurdle'], 20)+33.7)*1e3+O['capture']*1e6*25.; coalf += s.swcost if not s.p['switch_end'] or y < s.p['switch_end'] else 0.; old = sum(float(q.mw[q.y0+(20 if t == 'batt' else 30) <= y].sum())*(cap_('batt_p')*crf('batt_p')+w.FOM['batt_p']+3*cap_('batt_e')*crf('batt_e') if t == 'batt' else cap_(t)*crf(t)+w.FOM[t]) for t, q in w.OLDV.items())
        return dict(fuel=O['fuel_bn'], vom=O['vom_bn'], new=s.annu/1e9, renew=old/1e9, capture=capf/1e9, lines=ln/1e9, coalfixed=coalf/1e9)

    def fom(s, c, y):
        """Yearly cost of keeping a coal unit, $/kW: operation, plus upkeep investment that rises with age and scrubbers. An owner who knows when a unit closes stops investing: that part falls in a straight line to nothing over the last years."""
        a = s.a; end = c.close.fillna(np.inf).values
        if s.p['pps'] and y >= s.p['expect_from']: end = np.where(c.state.eq('ccs'), np.inf, np.minimum(end, s.p['pps_year']))
        return (a['fom_coal_a']+(a['fom_coal_capex']+.126*(y-c.y0)+5.7*c.fgd)*np.clip((end-y)/a['coal_taper_years'], 0, 1))*1.30

    # ---- what makers, households, data centers and owners of old plants do about the year's prices
    def after(s, y, step, m, bind, connd, preg, ru, addv, NT_, bne, be, got, B, nn, price, L_, tot, need, O, XV):
        p, a = s.p, s.a; w_ = a['wacc']; ex = {}
        for k, nm, _ in XV: ex[k] = ex.get(k, 0.)+np.maximum(m.val(nm), 0)
        use = lambda k, row: (s.pre[k]+m.used(row)+ex[k]+s.held_back.get(k, 0.))/step      # sites that waited and now connect use crews and equipment too
        for k in CHAINS:
            if k == 'line': continue
            row = ROWOF.get(k, k); cr, pub, sure = s.aid(y, k); 
            if k == 'equip' and p['delivery']:      # CLI-14.03: the plan's pooled orders, placed from 2029 for the building its goals call for once new factories can open
                for q in range(max(y-step+1, 2029-p['delivery_lead']), y+1): on = q+round(s.ch[k].lead); s.ch[k].coming.append((on, np.array([max(np.interp(on, *GOAL)-np.interp(on-1, *GOAL), 0)*1e3*a['pool_share']])))
            s.ch[k].settle(y, step, use(k, row), -m.dual(row), w_, credit=cr, public=pub, years=sure, ahead=s.nxt-y)
        for k in ('windzone', 'solarzone'): z = s.ch[k]; z.lead = z.lead0*(1-.5*s.phi[min(y, 2050)]); z.settle(y, step, use(k, k), -m.dual(k), w_, years=s.aid(y, 'wind')[2], ahead=s.nxt-y)
        st = s.ch['studies']; st.avg = np.maximum(st.avg, 1e-9); st.settle(y, step, np.where(connd > 0, st.avg, st.avg*np.clip((preg+m.used('conn')+np.maximum(m.val('conn_more'), 0)-ru)/np.maximum(O['connlim']*step, 1), 0, 1)), connd, w_, years=1., ahead=s.nxt-y)
        ln = s.ch['line']; cr, pub, sure = s.aid(y, 'line'); ln.settle(y, step, [s.line_work(y)+s.refused[1]], [0.], w_, q=s.refused[0]/(1-pub), ahead=s.nxt-y)
        for k in s.built_us: s.built_us[k] += float(bne.sum()+be.sum() if k == 'battery' else addv[k].sum()+got[k].sum() if k in addv else NT_[k].sum())
        O['chains'] = {k: dict(capacity=c.avg.copy(), used=c.util.copy(), rent=c.rent.copy(), q=c.q.copy()) for k, c in s.ch.items()}
        # scarce equipment and crews cost everyone who orders this year more, not only the last buyer; plants already under way, lines and data centers signed earlier and keep their price
        O['scarcity_bn'] = float(sum((np.maximum(-m.dual(ROWOF.get(k, k)), 0)*(use(k, ROWOF.get(k, k))-s.pre[k]/step)).sum() for k in (*[c for c in CHAINS if c != 'line'], 'windzone', 'solarzone'))/1e9); s.annu += O['scarcity_bn']*1e9*step; O['cost']['new'] = s.annu/1e9      # this year's premium belongs in this year's cost
        # power bills: energy, the cost of being ready for storms, the clean standard, and in the Mid-Atlantic the price of PJM's capacity auction (real results through 2028), against the first year
        now = O['price']+(price[:, S]*L_[:, S]).sum(1)/np.maximum(tot, 1)+need*O['cesprice']+AD.PJ*max(s.pjmv, 0.)*O['pjm']['need']/max(tot[AD.PJ].sum(), 1); s.p0 = now if s.p0 is None else s.p0; rise = np.clip((now-s.p0)/w.RETAIL, -.4, 1.5); O['bill_rise'] = rise
        s.dfac *= ((1+rise)**a['demand_elasticity']/s.dfac)**(1-(1-a['demand_adjust'])**(s.nxt-y)); s.rise = rise
        s.dclevel = float((1+np.average(rise, weights=w.DCG))**a['dc_elasticity']); s.dcpull = ((1+rise)/np.average(1+rise, weights=w.DCG))**a['dc_siting']*np.where(O['dcwait'] > 1, 1-a['dc_wait_moves'], 1.)
        s.old_units(y, step, price)

    def rooftop(s, y, step):
        """Rooftop solar added (GW): the pace after the household credit ended, times what the price after credits and the value of the power do to sales."""
        a, p = s.a, s.p; tot = 0.
        for q in range(y-step+1, y+1):
            cr = .30*p['credit_scale'] if p['credits'] and np.ceil(p['credits_from']) <= q <= 2039 else 0.; cost = (w.capex('solar', q)/w.capex('solar', 2026))*(1-cr); val = 1+(float(np.average(s.rise, weights=w.E25)) if 'rise' in s.__dict__ else 0.); tot += a['roof_gw']*cost**a['roof_price_elasticity']*val**a['roof_value_elasticity']*max(0., 1-(s.roof+tot+a['roof_2025'])/a['roof_most'])
        return tot

    def old_units(s, y, step, price):
        """Owners of old gas and oil units keep them while they earn their upkeep, and close them when they don't. Announced dates stand unless the unit is needed."""
        a = s.a; T_ = w.THERM; mar = {}; pr = s.pr
        for r in w.OLD.itertuples():
            t = w.TG[r.grp]; av = w.AV[t][r.z]; mc = r.hr*((s.gp[r.z] if t != 'oil' else 16.6)+(.05291 if t != 'oil' else .0742)*s.sc[r.z])+w.VOM[t]
            mar[(r.z, r.grp)] = float((np.maximum(pr[r.z]-mc, 0)*av)[R]@w.WT+(np.maximum(price[r.z]-mc*WTA, 0)*av)[S].sum()+(max(s.pjmv, 0.)*AD.rating(y)[t if t != 'oil' else 'gasct'] if AD.PJ[r.z] else 0.))
        m_ = np.array([mar[k] for k in zip(T_.z, T_.grp)]); fx = T_.tech.map(dict(gascc=a['upkeep_cc'], gasct=a['upkeep_ct'], gasst=a['upkeep_st'], oil=a['upkeep_ct'])).values*1e3; nxt = s.nxt; on = s.ret > y
        keep = on & (s.ret <= nxt) & (m_ > fx) & (s.ret < w.THERM.ret.values+20); s.ret[keep] = nxt+1
        lose = on & (m_ < .5*fx); s.low = np.where(lose, s.__dict__.get('low', np.zeros(len(T_)))+step, 0); go = lose & (s.low >= 3) & (y-w.AGE0 > .75*w.THERM.tech.map(w.AGE).values)
        for k, i in T_[go].groupby(['z', 'grp']).groups.items(): i = np.array(sorted(i, key=lambda j: w.AGE0[j])); s.ret[i[:max(1, len(i)//4)]] = np.minimum(s.ret[i[:max(1, len(i)//4)]], nxt)      # the oldest quarter at a time

    # ---- what owners and builders expect
    def expect(s, y, years, sc, cp):
        """How much higher than this year's the carbon price will be on average over the years ahead, by zone, $/ton. Nobody counts on the plan before it is law, or foresees its repeal."""
        p = s.p
        if y < p['expect_from']: return np.zeros(NZ)
        rep = p['price_repeal'] if p['price_repeal'] and y >= p['price_repeal'] else None; f = lambda q: PO.carbon_price(q, p['price_first'], rep, p['price_scale']) if p['price'] else 0.
        return np.mean([np.maximum(state_carbon(q)*1.03**min(q-2026, 20), cp+p['expect_share']*(f(q)-cp)) for q in range(int(y)+1, int(y+years)+1)], axis=0)-sc

    def marginal(s):
        """Tons of CO2 a megawatt-hour of the plant that set each hour's price last time, read from the price as a gas plant's heat rate (none to a peaker's). Where coal sets the price this is too low."""
        return .05291*np.clip((s.pr-3.)/(s.gp+.05291*s.sc[:, None]), 0, 10.5)

    # ---- coal owners
    def coal_decide(s, y, step, sc, capval):
        p, a, c = s.p, s.a, s.coal; pr = s.pr; run = c.state.isin(['run', 'notice']); nxt = s.nxt
        z = c.z.values; mc = (c.hr*(c.fuel_usd*(1+.002*(y-2025))+c.co2r*sc[z])+a['vom_coal']).values; av = w.AV['coal'][z]; up = s.expect(y, a['coal_look_years'], sc, PO.carbon_price(y, p['price_first'], p['price_repeal'], p['price_scale']) if p['price'] else 0.); s.up = up
        spread = pr[z]+(up[:, None]*s.marginal())[z]-mc[:, None]-(c.hr*c.co2r*up[z]).values[:, None]      # judged on the carbon price expected over the next years: its own cost rises, and so does the power price
        day = lambda x: x.reshape(len(c), -1, 8); d = np.maximum(spread, 0)*1.; lo = np.where(spread < 0, spread*a['coal_min_load'], spread); dd = np.maximum(day(lo*av).sum(2), 0); en = dd[:, :w.NR//8]@w.WT[::8]/1e3; cv = (s.price[z]*av)[:, S].sum(1)/1e3-0; cv = np.minimum(cv+np.where(AD.PJ[z], max(s.pjmv, 0.)*AD.rating(y)['coal']/1e3, 0.), 200.)
        mar = en+cv-s.fom(c, y).values; was = c.margin.fillna(pd.Series(mar, c.index)).values.copy(); c['margin'] = mar; c['en'] = en; c['cv'] = cv; stick = c.kind.map(dict(merchant=0., iou=a['coal_stick_iou'], public=a['coal_stick_public'])).values.copy(); refi = p['refi'] and y >= 2029; stick0 = stick
        if refi: stick = np.where(c.loan.gt(0) if p['loan_dates'] else c.kind.ne('merchant'), np.minimum(stick, a['coal_stick_refi']), stick)      # only the owners who took a loan
        # each owner's yearly odds of closing: they rise with its losses over the last two decisions, the unit's age and a merchant owner, and fall with its size. Fitted to 2017-2021 closings and tested on 2022-2025
        # (tests/test_coal_history.py). Refinanced debt makes the same loss count for more. A unit closes when its odds have added up to a draw fixed in advance for that unit, so two runs differ only by what changes in them
        loss = np.maximum(-(mar+was)/2, -100.)+stick0-stick; odds = 1/(1+np.exp(-(a['coal_odds_base']+a['coal_odds_merchant']*c.kind.eq('merchant')+a['coal_odds_small']*(c.mw < 300)+a['coal_odds_age']*(y-c.y0-45)/10+a['coal_odds_loss']*loss))).values
        bad = mar < -stick; c['neg'] = np.where(bad, c.neg+step, 0); need = 2; held = y < a['hold_until']; tight = capval[z]/1e3 > 170
        # announced dates: an owner whose unit now earns well beyond its costs puts the closure off; one losing money keeps to it
        ann = run & c.why.str.startswith('announced') & (c.close > y+.5) & (c.close <= y+step+2) & (mar > 20) & ~c.held; c.loc[ann, 'close'] = c.close+3; c.loc[ann, 'why'] = 'announced, then put off: it is earning more than it costs'
        cf = np.where(spread > 0, av, 0.)[:, :w.NR]@w.WT/8760; c['idle'] = np.where(cf < .10, c.idle+step, 0) if 'idle' in c else 0*cf
        if p['coal_idle'] and y >= 2030:
            j = run & (c.idle >= 5) & c.close.isna(); c.loc[j, 'close'] = y+a['coal_notice']; c.loc[j, 'state'] = 'notice'; c.loc[j, 'why'] = 'plan test: it ran less than a tenth of the time for five years'
        # a regulated or public utility decides in its resource plan, filed every few years; a merchant owner can decide in any year
        cyc = max(1, int(round(a['plan_cycle_years']))); turn = c.kind.eq('merchant') | np.array([any((q+zlib.crc32(str(e).encode())) % cyc == 0 for q in range(y-step+1, y+1)) for e in c.entity])
        dated = c.loan.gt(0) & (c.close > y+a['coal_notice']+.5)      # a loan's closing date is the latest one: its owner may still close sooner
        free = run & (c.close.isna() | dated) & ~c.why.str.startswith(('uneconomic', 'age', 'plan')); cand = run & turn & ~c.why.str.startswith(('uneconomic', 'age', 'plan')) & (c.neg >= need) & (~(c.close <= y+a['coal_notice']+.5))
        # a test (coal_early): a scheduled carbon price or closing date is a known loss, so an owner facing losses beyond what it will bear gives notice in its next plan. It has no record behind it, and Britain's owners after 2015 didn't act so (tests/test_coal_history.py)
        known = p['coal_early'] and y >= p['expect_from'] and (p['price'] or p['pps'])
        if not held:
            c['haz'] = c.haz-np.log(1-odds)*step*free; drawn = free & (c.haz > c.draw)
            for r in range(w.NG):
                j = c.index[(drawn | (cand if known else False)) & (w.RI[z] == r)]; j = sorted(j, key=lambda i: mar[i]+stick[i]); lim_ = p['coal_cap']*step*c.mw[(w.RI[z] == r) & c.state.isin(['run', 'notice', 'ccs'])].sum()+300 if p['coal_cap'] else np.inf; tot = 0
                for i in j:
                    if tight[i]:
                        if c.loan[i] == 0: c.loc[i, 'why'] = 'its owner would close it, but it is held open: the area is short of reliable power'
                        continue
                    if tot+c.mw[i] > lim_: continue
                    tot += c.mw[i]; c.loc[i, 'state'] = 'notice'; c.loc[i, 'close'] = y+a['coal_notice']
                    share = c.hr[i]*c.co2r[i]*(sc[z[i]]+up[z[i]]); soon = up[z[i]] > .25*(sc[z[i]]+up[z[i]])
                    c.loc[i, 'why'] = ('uneconomic: '+(('the carbon price it expects adds $%.0f a megawatt-hour' if soon else 'the carbon price adds $%.0f a megawatt-hour') % share if share > 12 else 'power prices are below its running and upkeep costs')) if loss[i] > 0 else f'age: it covers its costs, but units like it, {y-int(c.y0[i])} years old, close at about {odds[i]:.0%} a year'
        # capture retrofits: owners weigh 45Q and the carbon price avoided against cost; begun 2030-2039, seven years to build, 3 GW a year, near suitable storage
        CAP = p['capture']
        if y >= 2030 and y <= 2039 and not (p['pps'] and CAP < .9):       # under the 2040 rule a unit that captures less than 90% counts as unabated and closes, so no owner starts one
            tstore = 25.; ok = run & (c.mw > 250) & (c.y0 > 1974) & c.fgd & c.hasco2; t45 = s.q45(y+7, y+7, 0., True); fcp = PO.carbon_price(min(y+10, 2050), p['price_first'], p['price_repeal'], p['price_scale']) if p['price'] else 0
            hr = c.hr*1.443; f = .85*8760*.693; rate = hr*c.co2r; val = (np.maximum((pr[z][:, R]*w.WT).sum(1)/8760, 0)-(hr*c.fuel_usd+a['vom_coal']+6.2)-rate*((1-CAP)*fcp)+rate*CAP*(t45-tstore))*f/1e3; capc = a['cap_ccs_coal']*w.crf(a['ccs_hurdle'], 12)*.693; net = val-(s.fom(c, y)+33.7*.693+capc); j = [i for i in np.argsort(-net.values) if ok[i] and net[i] > 0]; room = 3000.*step
            for i in j:
                if c.mw[i] > room or s.ccs_started+c.mw[i] > 25000: continue
                room -= c.mw[i]; s.ccs_started += c.mw[i]; c.loc[i, 'state'] = 'ccs'; c.loc[i, 'ccs_on'] = y+7; c.loc[i, 'close'] = np.nan; c.loc[i, 'why'] = 'adds carbon capture: the capture credit and the carbon price it avoids pay for it'
        if p['pps']:      # CLI-4A.01: no coal unit without capture after the end of 2039
            j = run & (c.close.isna() | (c.close >= p['pps_year'])) & (y >= p['pps_year']-3-step); c.loc[j, 'close'] = p['pps_year']-.01; c.loc[j, 'why'] = 'plan: the power plant standard ends coal without carbon capture by 2040'
        if refi and p['loan_dates'] and not held: s.loans(y, turn, (mar+was)/2, tight)
        # the grid operator looks again before the date: while an area is short of reliable power, a closing its owner chose waits
        late = c.state.eq('notice') & c.why.str.startswith(('uneconomic', 'age')) & (c.close <= nxt+.5) & tight; most = np.where(c.loan > 0, np.minimum(c.loandate+2, 2039.99), np.inf); most = np.minimum(most, p['pps_year']-.01) if p['pps'] else most; c.loc[late, 'close'] = np.maximum(np.minimum(nxt+1., most), c.close)[late]      # never past the 2040 rule, or two years past a loan's date
        for i, st, mg, cl in zip(c.index, c.state, c.margin, c.close): c.at[i, 'hist'].append((y, st, round(float(mg), 1)))

    def loans(s, y, turn, mar, tight):
        """CLI-11.07 as amended (memo 11 B, DEC-2026-12-28-03): a refinancing loan comes with a last closing date. Utilities, co-ops and public power may take one when they file their resource plan; private owners have no
        debt on customers' bills to refinance. Treasury spreads the dates over the year-ends from 2033 to 2039, oldest plants first and plants in short areas last, so that all closings are as level as they can be.
        An owner takes the loan if the interest it saves is worth more than what the unit would have earned between that date and the end of 2039 (or its 70th year, without the plan's 2040 rule).
        Where the area is short of reliable power as the date comes near, it moves by up to two years, never past 2039."""
        p, a, c = s.p, s.a, s.coal; r = a['wacc']; ys = [q for q in range(2033, 2040) if q >= y+a['coal_notice']]; last = lambda x: np.ceil(x-.5)-1; W = 'takes a refinancing loan, which came with a closing date'
        new = c[c.state.eq('run') & c.kind.ne('merchant') & c.loan.eq(0) & (c.close.isna() | (c.close >= 2039.9)) & turn]
        if ys and len(new):
            t = c[c.state.isin(['run', 'notice']) & c.close.notna() & ((c.close < 2039.9) | c.loan.gt(0))]; have = t.mw.groupby(last(t.close)).sum(); have = np.array([have.get(q, 0.) for q in ys]); lo, hi = 0., 1e6
            for _ in range(60): mid = (lo+hi)/2; lo, hi = (mid, hi) if np.maximum(mid-have, 0).sum() < new.mw.sum() else (lo, mid)
            o = new.assign(t=tight[new.index]).sort_values(['t', 'y0', 'pid', 'gid']); cum = np.cumsum(np.maximum(hi-have, 0)); q = np.array(ys)[np.minimum(np.searchsorted(cum, o.mw.cumsum()-o.mw/2), len(ys)-1)]
            save = a['switch_loan_value']*sum((1-k/20)/(1+r)**k for k in range(20))      # $/kW: interest saved on a balance paid down over 20 years
            for i, d in zip(o.index, q):
                end = p['pps_year'] if p['pps'] else max(c.y0[i]+70, y+10); lost = max(mar[i], 0)*sum((1+r)**(y-k) for k in range(int(d)+1, int(end)))
                if d < end and save > lost: c.loc[i, 'loan'] = y; c.loc[i, 'close'] = c.loc[i, 'loandate'] = d+.99; c.loc[i, 'why'] = W
        d = c[c.loan.gt(0) & c.state.isin(['run', 'notice']) & ~c.why.str.startswith(('uneconomic', 'age'))]
        for i in d.index[(d.close <= s.nxt+.5) & tight[d.index] & (d.moved < 2)]:
            k = int(min(2-c.moved[i], 2039-last(c.close[i]), max(1, s.nxt-last(c.close[i]))))
            if k > 0: c.loc[i, 'close'] += k; c.loc[i, 'moved'] += k
        c.loc[c.loan.gt(0) & c.state.eq('run') & (c.close <= y+a['coal_notice']+.99), 'state'] = 'notice'

    def run(s):
        for i, y in enumerate(s.years): s.year(y, y-(s.years[i-1] if i else 2025))
        return s


def interp_ref(y): return w.interp(y, [2026, 2030, 2040, 2050], [1, 1.05, 1.12, 1.18])   # AEO 2026 power-sector gas use rises slowly


# places with CO2 storage geology (NATCARB) and hot rock for enhanced geothermal
STOR = np.isin(ZS, json.load(open(DATA+'/storage_zones.json'))['zones']); _q = pd.read_csv(DATA+'/coal_storage_miles.csv').drop_duplicates(['pid', 'gid']).set_index(['pid', 'gid']).storage_miles
w.COAL['storage_miles'] = [_q.get(k, 999.) for k in zip(w.COAL.pid, w.COAL.gid)]; w.COAL['hasco2'] = w.COAL.storage_miles < 100     # within 100 miles of a saline formation (NATCARB)
GEO = np.zeros(NZ)
for _z, _v in dict(NV=9000, UT=7000, CA_N=5000, CA_S=5000, ID=4000, OR=4000, NM=3000, AZ=2000, CO=2500, WY=800, MT=500, WA=500, TX_ERCOT_E=2500, TX_ERCOT_W=1500, LA=500).items(): GEO[ZI[_z]] = _v   # MW by 2040 at most (labeled assumption from NREL enhanced geothermal supply curves and state resource)
if __name__ == '__main__':
    t = time.time(); s = Sim(PO.PLAN if len(sys.argv) > 1 and sys.argv[1] == 'plan' else PO.CURRENT, log=True, years=w.YEARS[:int(sys.argv[2])] if len(sys.argv) > 2 else None).run(); print('seconds', round(time.time()-t)); s.m = None; pd.to_pickle(s, RAW+f"/sim_{sys.argv[1] if len(sys.argv) > 1 else 'current'}.pkl")
