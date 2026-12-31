"""What holds building back, all at once? held.py, crews.py, reform.py and orders.py each test one thing. Here four of them are settings that can be combined, and a fifth limit is added that the simulator never had: line workers.
  crews    how building crews grow: 'short' (firms hire only when short), 'trend' (7% a year, no plan training), 'plan' (7%, then 12% from 2030 with the plan's training), 'low' (3%, then 7%)
  wires    line workers: 'none' (no limit, as in the main runs), 'goal' (45,000 more than the trend by 2036, the plan's goal), 'booked' (what the delivery model says the plan's supply measures deliver: 16,000 by 2036)
  permits  the permitting law: 'never' (as if it had not passed), 'once' (it clears the waiting projects, then studies grow as before), 'texas' (it also raises signings to Texas's rate for each unit of demand within four years)
  built    the share of connection agreements that become plants: 65% (fits 2023-2025) or 43% (all agreements of 2000-2022)
Every other supply chain is held to growth it has shown (held.py), unless a case says otherwise. ONE holds cases that change one more thing around the middle case.

Line workers. The delivery model gives how many more line workers there can be above the trend each year (delivery_model.feasible), and what they build: 2.5 on-site jobs per $1 million of transmission, three tenths of them line workers.
So 1,000 more line workers carry $1.33 billion a year more work, on top of today's $30 billion. The trend's own workers are taken to do today's pace of work and no more. After 2036 the number stays put: the training money ends in FY2035.
How much grid work does a new plant bring? Nobody publishes one number, so three readings. In the first two, long lines beyond today's 1,500 miles a year come first.
  'half'   the middle: half of today's $30 billion a year moves in step with the GW connected in a year (2024-2025 average; a battery counts half), and half is replacing and hardening what is there. Utilities put expansion at 50% of transmission investment (Edison
           Electric Institute's 2025 survey, in LBNL's Retail Electricity Price Trends, July 2026), and some of that serves new demand, not new plants. In the record, from 2014-16 to 2022-24 the GW opened in a year rose by 16
           and yearly spending by $4 billion after inflation: $0.25 billion for each GW, against $0.32 billion here (tests/grid_work.py)
  'step'   all of it moves in step. Hard on the plan: a test
  'own'    only what this model costs out itself: each plant's own line and substation, upgrades that keep projects from quitting, and long lines. A low estimate
A plant that opens where an old one closed, in the same region, can use its connection and needs neither. Each connection is used once.
  python3 -m gridsim.drivers run [name ...] ; python3 -m gridsim.drivers_compare      # writes data/results/drivers.json"""
import hashlib, itertools, json, os, sys, time, numpy as np, pandas as pd
from .base import *
from . import held as H, reform as F, industry as I, runs, sim, policy as PO, adequacy as AD, world as w, lp
CREWS = dict(short=None, trend=(.07, .07), plan=(.07, .12), low=(.03, .07)); WIRES = dict(none=None, goal=(3.5, 2029), booked=(1.5, 2030)); PERMITS = ('never', 'once', 'texas'); BUILT = {'65': 'value', '43': 'low', '78': 'high'}
key = lambda c, l, p, b: f'plan~drivers={c}.{l}.{p}.{b}'; MID = dict(crews='plan', wires='goal', permits='once', built='65')
CASES = {key(*k): dict(zip(('crews', 'wires', 'permits', 'built'), k)) for k in itertools.product(CREWS, WIRES, PERMITS, ('65', '43'))}
# one more change around the middle case. 'list': plants listed for 2027 and 2028 open at the rate past November lists did (LIST), not at this model's odds by status
ONE = dict(california=dict(permits='california'), half=dict(permits='half'), built78=dict(built='78'), step_goal=dict(reading='step'), step_booked=dict(reading='step', wires='booked'), own_booked=dict(reading='own', wires='booked'), orders=dict(orders=True), free=dict(free=True), list=dict(list=True), list_short=dict(list=True, crews='short'), nostaff=dict(staffing='none'))
CASES.update({f'plan~drivers=one.{k}': {**MID, **v} for k, v in ONE.items()})
# GW that opened over GW listed in EIA's November lists of 2021 to 2024, one year ahead (2027) and two (2028): averages of data/list_record.csv, written by etl/x4_list_record.py
_l = pd.read_csv(DATA+'/list_record.csv'); LIST = {2026+k: g.groupby('tech').ratio.mean().round(2).to_dict() for k, g in _l.groupby('years_ahead')}; _p = pd.read_csv(DATA+'/planned.csv'); LISTED = _p.groupby(['tech', 'yp']).mw.sum()
B30, PER_K, MILE = 30e9, 1e9/(2.5*.3), 4e6      # $ a year of transmission today; $ a year that 1,000 line workers build; $ a mile of long line
ME = open(os.path.abspath(__file__), 'rb').read()


def workers(how):
    """Line workers above the trend, thousands, by year."""
    sys.path.insert(0, os.path.join(os.path.dirname(PO.HERE), 'delivery')); import delivery_model as D, demand_world as W; o = {}
    with W._Swap(D, params={'ceiling_pts_line_workers': ('value', how[0]), 'supply_start_line_workers': ('value', how[1])}):
        for y in range(2026, 2051): o[y] = max(0., D.feasible('line_workers', min(y, 2036), 'central')) if y >= how[1] else 0.
    return o


def inputs_used(): return json.dumps([{k: {y: round(x, 3) for y, x in workers(v).items()} for k, v in WIRES.items() if v}, LIST], sort_keys=True)      # the numbers read from other models and files, so a change there makes old runs stale


DV = hashlib.sha256(ME+F.RV.encode()+inputs_used().encode()).hexdigest()[:10]


def connected():
    """MW connected a year now, as this model counts connections: the average of 2024 and 2025 (EIA-860M)."""
    f = pd.read_pickle(RAW+'/fleet_zone.pkl'); f = f[(f.sheet == 'Operating') & f.y0.isin([2024, 2025])]; return float((f.mw*np.where(f.tech.eq('battery'), .5, 1)).sum()/2)


START = f'{runs.OUT}/basis/drivers-reused.npz'      # the middle case's solutions, once it has run: a quicker place to start for the runs with a line-worker limit. The optimum is the same
NOW = [None]      # the run being solved, so its extra row can be added just before the solver starts


class LP(lp.LP):
    def solve(s, **k):
        S = NOW[0]
        if S is not None and S.add_k is not None and 'row:wires' not in s.names and 'row:conn' in s.names: S.wires(s)
        b = k.get('basis')
        if b is not None and 'row:wires' in s.names and len(b[1]) == s.m-1-w.NG: k['basis'] = (np.r_[b[0], np.zeros(w.NG, 'i1')], np.r_[b[1], np.ones(1+w.NG, 'i1')])      # a start from a run without these rows: they begin slack
        return super().solve(**k)


class Drivers(sim.Sim):
    def __init__(s, p, c):
        s.c = c; super().__init__(p); s.path = float(s.ch['crew'].K[0]); s.add_k = workers(WIRES[c['wires']]) if WIRES[c['wires']] else None; s.gw0 = connected(); s.part = 1. if c.get('reading') == 'step' else .5; s.wire_out = {}
        if c['built'] == '43': s.a = {**s.a, 'conn_built_most': s.a['conn_built']}      # as in reform.py
        if c['built'] == '78': s.a = {**s.a, 'conn_built_most': max(s.a['conn_built_most'], s.a['conn_built'])}
        if c.get('orders'): t = s.ch['wind']; t.coming += [(y+round(t.lead), np.array([10000.])) for y in (2029, 2030)]

    def limits(s, y, step):
        g = CREWS[s.c['crews']]; k = s.ch['crew']
        if g:
            for q in range(max(s.last+1, 2027), y+1): s.path *= 1+k.drift+(g[1] if q >= 2030 else g[0])
            if y <= 2036: k.K = k.K+np.maximum(s.path/(1+k.drift)**step-k.at(y), 0)
        goal = dict(half=(3.35, 7), texas=(6.7, 4), california=(8., 3)).get(s.c['permits'])
        if goal:
            st = s.ch['studies']; now = st.at(y); s.begin = np.where(F.FROM > y, now, getattr(s, 'begin', now)); part = np.clip((y-F.FROM+1)/goal[1], 0, 1)*~F.TX
            st.K = st.K+np.maximum(s.begin+(np.maximum(goal[0]*F.E25*1e3, s.begin)-s.begin)*part-now, 0)
        s.now = (y, step); P = w.PIPE[(w.PIPE.yon > s.last) & (w.PIPE.yon <= y)]; wt = P.tech.map(lambda t: sim.CONN_W.get({'battery': 'batt', 'gasst': 'gasct'}.get(t, t), 1.)).astype(float); s.came = float((P.b*wt).sum())
        ad = P[P.tech.isin(['solar', 'wind', 'offwind'])]; s.came_own = float(ad.b.sum())*65e3; return super().limits(y, step)      # the middle solar and wind sites here cost about $65 a kW to hook up

    def money(s, y, step):
        """$ a year of grid work line workers can do beyond long lines, averaged over the years this step covers."""
        more = np.mean([s.add_k[q] for q in range(y-step+1, y+1)])*PER_K; own0 = 1500*MILE+45e3*65e3      # today's own work: long lines, and hookups for about 45 GW
        if s.c.get('reading') == 'own': return max(own0+more-s.line_work(y)*MILE, 0.)
        return max(s.part*B30+more-max(s.line_work(y)-1500, 0.)*MILE, 0.)

    def wires(s, m):
        y, step = s.now; own = s.c.get('reading') == 'own'; s.pool = np.zeros(w.NG); np.add.at(s.pool, w.RI, s.reuse*.8); s.kept = s.reuse.copy(); s.cap = s.money(y, step)*step; V = m.names; co = {}
        if own: s.first, u = s.came_own, 65e3; co['n'] = np.maximum(w.BINS.adder_usd_kw.values, 0)*1e3; co['conn_more'] = s.a['conn_quit_cost']*1e3; co['n_bp'] = 0.
        else:
            u = s.part*B30/s.gw0; s.first = s.came*u; co['n'] = u; co['n_bp'] = .5*u; co.update({'n_'+t: sim.CONN_W[t]*u for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'geo', 'ldes')})
        k = m.rows('wires', (1,), -np.inf, max(s.cap-s.first, 0.)/1e6)      # $ million, to keep the numbers near the others in size
        for v, c in co.items(): ix = V[v].ravel(); m.add(np.full(len(ix), k[0]), ix, np.broadcast_to(np.asarray(c)/1e6, ix.shape))
        # connections of closed plants, reused region by region: no more than closed there, and no more than is built there
        z = m.var('reused', (w.NG,), 0, s.pool, 0.); m.add(np.full(w.NG, k[0]), z, -u/1e6); q = m.rows('reused', (w.NG,), -np.inf, 0.); m.add(q, z, 1.); m.add(q[w.RI[w.BINS.z.values]], V['n'], -(co['n']/u if own else 1.))
        if not own: m.add(q[w.RI], V['n_bp'], -.5); [m.add(q[w.RI], V['n_'+t], -sim.CONN_W[t]) for t in ('gascc', 'gasct', 'gasccs', 'nuclear', 'geo', 'ldes')]      # 'own' charges only wind and solar hookups, so only those can be saved, and no more than they'd cost

    def year(s, y, step, probe=False):
        r = super().year(y, step, probe)
        if s.add_k is not None:
            u = float(s.m.used('wires')[0])*1e6; z = np.maximum(s.m.val('reused'), 0); left = (s.kept*.85**step*(1-np.minimum(z/np.maximum(s.pool, 1e-6), 1))[w.RI]); s.reuse = np.minimum(s.reuse, left)      # a connection counted here is used up, even where the region's queue had room
            s.wire_out[y] = dict(workers_k=round(float(np.mean([s.add_k[q] for q in range(y-step+1, y+1)])), 1), can_bn=round(s.cap/step/1e9, 1), used=round((s.first+max(u, 0.))/max(s.cap, 1.), 3), reused_gw=round(float(z.sum())/1e3, 1), closed_gw=round(float(s.pool.sum())/1e3, 1))      # plants already listed count too, and can pass 100%
        return r


def one(name):
    t = time.time(); c = CASES[name]
    try:
        sim.LP = LP; runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); H.TOP.clear(); H.TOP.update({} if c.get('free') else H.FULL); I.Chain.settle = H.settle_; AD.scale(); sim.BASIS.clear(); z = np.load(START if os.path.exists(START) and c['wires'] != 'none' else f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        if c.get('list'):
            for y, d in LIST.items():
                for tech, x in d.items(): q = w.PIPE.tech.eq(tech) & w.PIPE.yon.eq(y); w.PIPE.loc[q, 'b'] *= x*LISTED[(tech, y)]/w.PIPE.b[q].sum()
        on = [q for q in PO.SWITCHES if not (c['permits'] == 'never' and q in ('baaja', 'queue'))]; kw = {} if c['built'] == '65' else {'sens': {'conn_built': BUILT[c['built']]}}
        if 'staffing' in c: kw['staffing'] = c['staffing']
        s = Drivers(runs.scenario(on, **kw), c); NOW[0] = s; s.run(); o = runs.pack(s); (np.savez(START, **{a+k: v[i] for k, v in s.bases.items() if v is not None for i, a in enumerate('cr')}) if c == MID else None); o['dversion'] = DV; o['wires'] = s.wire_out; f = f'{runs.OUT}/{name}.json'; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f)
        return name, round(time.time()-t), *[round(float(s.out[y]['clean_share']), 4) for y in (2030, 2035, 2040, 2050)]
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-1500:]


def ready(n):
    f = f'{runs.OUT}/{n}.json'
    if not runs.done(n): return False
    return json.load(open(f)).get('dversion') == DV


if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    todo = [n for n in (['plan~drivers='+a for a in sys.argv[2:]] or CASES) if not ready(n)]; print(len(todo), 'to run', flush=True)
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, todo): print(*r, flush=True)
