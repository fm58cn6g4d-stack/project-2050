"""Runs scenarios in parallel and saves each as plain data (results outside the repository; page extracts are made by export.py).
  python3 -m gridsim.runs base | singles | pairs | variants | ranges | holdout   (each skips what is already done with the current code version)"""
import sys, os, json, time, itertools, hashlib, numpy as np
from multiprocessing import get_context
from .base import RAW, DATA
from . import policy as PO
OUT = RAW+'/runs10'; os.makedirs(OUT, exist_ok=True)
# Which code and data made a run: everything the model reads from the repository. If any of it changes, old results no longer count as current. Raw downloads aren't covered; new results from them go to a new folder.
CODE = ('base.py', 'world.py', 'policy.py', 'lines.py', 'sim.py', 'lp.py', 'adequacy.py', 'industry.py')
INPUTS = ('assumptions.csv', 'industries.csv', 'retail_rooftop.csv', 'links.csv', 'nerc_minimum.csv', 'nuclear_sites.csv', 'pjm_accreditation.csv', 'pjm_requirement.csv', 'ties_alternative.csv', 'ties_notexas.csv', 'ties_midwest20.csv', 'coal_storage_miles.csv', 'coal_units.csv', 'gas_switch.csv', 'county_zone.csv', 'fuel2025_gas_state_month.csv', 'gen2025_zone_month.csv', 'national_model.csv', 'planned.csv', 'storage_zones.json', 'vre_ratio.csv', 'zone_energy.csv', 'zones.csv', 'vre_bins_wind.csv', 'vre_bins_solar.csv', 'vre_bins_offwind.csv', 'research/data_centers_by_state.csv', 'research/nuclear_events.csv', 'research/siting_restrictions_by_state.csv', 'research/transmission_projects.csv', 'research/connection_agreements.csv')
VERSION = hashlib.sha256(b''.join(open(f, 'rb').read() for f in [os.path.join(os.path.dirname(os.path.abspath(__file__)), c) for c in CODE]+[os.path.join(DATA, c) for c in INPUTS])).hexdigest()[:12]
SW = PO.SWITCHES
key = lambda on: '+'.join(s for s in SW if s in on) or 'none'


def scenario(on=(), **kw): return PO.setting(**{**{'baaja': False}, **{s: PO.ON[s] for s in on}, **kw})


def catalog():
    base = {'current': scenario(['baaja']), 'plan': scenario(SW), 'prebaaja': scenario([])}; NOOP = ('certfix',); pol = [s for s in SW if s != 'baaja' and s not in NOOP]; ACT = [s for s in SW if s not in NOOP]   # the money-only policy changes no plant or line
    singles = {f'cl+{s}': scenario(['baaja', s]) for s in pol}; singles.update({f'plan-{s}': scenario([q for q in SW if q != s]) for s in ACT})
    pairs = {f'cl+{a}+{b}': scenario(['baaja', a, b]) for a, b in itertools.combinations(pol, 2)}; pairs.update({f'plan-{a}-{b}': scenario([q for q in SW if q not in (a, b)]) for a, b in itertools.combinations(ACT, 2)})
    # Policies that move the results most. A pair is run when at least one of the two is here and the other is too, or when it is a case worth showing; the rest are left out
    # because one of the two hardly changes anything alone.
    BIG = dict(cl=('credits', 'price', 'ces', 'pps', 'heat', 'refi'), plan=('baaja', 'credits', 'price', 'ces', 'pps', 'gridmoney', 'heat', 'vehicles')); SHOW = {('price', 'ccs45q'), ('baaja', 'staffing'), ('baaja', 'delivery'), ('pps', 'gridlaw'), ('baaja', 'gridlaw'), ('baaja', 'builder'), ('ces', 'gridlaw')}
    keep = lambda n: (lambda q: all(x in BIG['cl' if n.startswith('cl') else 'plan'] for x in q) or tuple(sorted(q, key=SW.index)) in {tuple(sorted(x, key=SW.index)) for x in SHOW})([x for x in n.replace('+', '-').split('-')[1:]]); pairs_all = pairs; pairs = {k: v for k, v in pairs.items() if keep(k)}
    # threes among the five policies whose effects overlap most, for the quick estimate of mixes that weren't run
    T5 = ('credits', 'price', 'ces', 'pps', 'heat'); triples = {'cl+'+'+'.join(q): scenario(['baaja', *q]) for q in itertools.combinations([s for s in SW if s in T5], 3)}; triples.update({'plan-'+'-'.join(q): scenario([x for x in SW if x not in q]) for q in itertools.combinations([s for s in SW if s in T5], 3)})
    V = dict(price_repeal=2033, price_first=2033, price_scale=[.5, 1.5], ces_cap=[20., 80.], ces_first=2033, credits_from=2031., pps_year=[2035, 2045], gridlaw_gw=[17.5, 70.], builder_first=2039, capture=.9, delivery_lead=[1, 2], staffing=['E', 'none']); var = {}
    for k, v in V.items():
        for x in (v if isinstance(v, list) else [v]): var[f'plan~{k}={x}'] = scenario(SW, **{k: x})
    var['plan~ces=70_90'] = scenario(SW, ces_2035=.70, ces_2040=.90); var['cl~staffing=E'] = scenario(['baaja'], staffing='E'); var['plan-credits~price_repeal=2033'] = scenario([q for q in SW if q != 'credits'], price_repeal=2033)
    # changes tested on top of the plan, none adopted: Texas turning the offer down, 20 GW from the Midwest to the Mid-Atlantic, turn-down for all new data center use or for sites connecting now, and faster or slower connections
    I = dict(notexas=dict(ties='notexas'), midwest20=dict(ties='midwest20'), flexall=dict(sens={'dc_flex_share': 'high'}), flexnow=dict(flex_from=2026), flexnowall=dict(flex_from=2026, sens={'dc_flex_share': 'high'}), conn2=dict(conn_extra=.02), conn4=dict(conn_extra=.04), conn6=dict(conn_extra=.06), connm2=dict(conn_extra=-.02))
    for k, v in I.items(): var[f'plan~idea={k}'] = scenario(SW, **v)
    var['cl~idea=conn4'] = scenario(['baaja'], **I['conn4']); var['plan~before_dec23'] = scenario([q for q in SW if q not in ('queue', 'largeload')], ties='nerc'); var['plan~demand=pjm'] = scenario(SW, demand='pjm'); var['cl~demand=pjm'] = scenario(['baaja'], demand='pjm'); var['plan~pjm_rule=off'] = scenario(SW, pjm_rule=False); var.update({f'{b}{x}': scenario(on, **({'demand': 'pjm'} if 'pjm' in x else {})) for b, on in (('cl', ['baaja']), ('plan', SW)) for x in ('~idea=nogas', '~demand=pjm+nogas')}); var['plan~demand=pjm+flexnowall'] = scenario(SW, demand='pjm', **I['flexnowall'])
    for x in (.5, 0.): var[f'plan~expect_share={x}'] = scenario(SW, expect_share=x)      # owners and builders count on half the scheduled carbon price, or look only at this year's
    var['plan~coal_early=True'] = scenario(SW, coal_early=True); var['plan~switch_end=2045'] = scenario(SW, switch_end=2045); var['plan~switch_loan=False'] = scenario(SW, switch_loan=False); var['plan~loan_dates=False'] = scenario(SW, loan_dates=False); var['plan~coal_early=True+loan_dates=False'] = scenario(SW, coal_early=True, loan_dates=False); var.update({f'plan~ease={x}': scenario(SW, ease=x) for x in ('conn', 'build', 'all')})      # switched units stop burning gas, or lose the refinancing; the building limits doubled from 2029
    # packages of the untested changes: connections 4 or 6 points a year faster, with every new data center able to turn down
    for n in (4, 6): var[f'plan~idea=package{n}'] = scenario(SW, conn_extra=n/100, flex_from=2026, sens={'dc_flex_share': 'high'})
    R = {}
    for b, on in (('current', ['baaja']), ('plan', SW)):
        for k in ('demand', 'gas', 'capcost', 'build'):
            for x in ('low', 'high'): R[f'{b}?{k}={x}'] = scenario(on, **{k: x})
        # what drives each part of the system, one at a time (gridsim/industry.py; data/industries.csv)
        for k in ('all.response', 'all.lead', 'all.ahead', 'all.capacity_cost', 'wind.response', 'crew.response', 'equip.response', 'turbine.response', 'solar.response', 'studies.response', 'windzone.response', 'solarzone.response', 'all.learn_rate', 'orders_years_law' if b == 'plan' else 'orders_years_market', 'conn_built', 'conn_quit_cost', 'conn_clear_years', 'demand_elasticity', 'dc_siting', 'dc_elasticity', 'roof_price_elasticity', 'roof_value_elasticity', 'wacc'):
            for x in ('low', 'high'): R[f'{b}?{k}={x}'] = scenario(on, sens={k: x})
        for k in ('coal_odds_loss', 'coal_odds_base', 'nuclear_zone_mw') if b == 'current' else ('coal_stick_iou', 'coal_odds_loss', 'coal_odds_base', 'nuclear_zone_mw', 'coal_look_years', 'build_look_years', 'switch_cap', 'switch_loan_value', 'pool_share', 'crew.training_share'):
            for x in ('low', 'high'): R[f'{b}?{k}={x}'] = scenario(on, sens={k: x})
        for x in (4,): R[f'{b}?linedelay={x}'] = scenario(on, linedelay=x)
    # whole sets of assumptions, to see what outcomes they give together. None is a forecast
    X = {}
    fast = dict(sens={'all.response': 'high', 'all.lead': 'low', 'all.ahead': 'high', 'all.learn_rate': 'high'}); slow = dict(sens={'all.response': 'low', 'all.lead': 'high', 'all.ahead': 'low', 'all.learn_rate': 'low'})
    SETS = dict(fast=fast, slow=slow, surge=dict(demand='high', gas='low'), scarce=dict(demand='high', gas='high', capcost='high', sens=dict(slow['sens'], wacc='high')), calm=dict(demand='low', gas='low'), clean_luck=dict(capcost='low', gas='high', sens=dict(fast['sens'], wacc='low')),
                local_no=dict(sens={**{f'{z}.{k}': x for z in ('windzone', 'solarzone') for k, x in dict(response='low', lead='high', stretch='low', slope='high').items()}, 'studies.response': 'low'}), thrifty=dict(sens={'demand_elasticity': 'high', 'roof_price_elasticity': 'high', 'roof_value_elasticity': 'high'}))
    for b, on in (('current', ['baaja']), ('plan', SW)): X.update({f'{b}?set={k}': scenario(on, **v) for k, v in SETS.items()})
    for k, x, e in (('aid_more', 1.5, 'high'), ('aid_less', .5, 'low')): X[f'plan?set={k}'] = scenario(SW, credit_scale=x, sens={'crew.training_share': e, 'line.training_share': e, 'pool_share': e})      # the plan's incentives half again as large, or half as large
    X['plan?set=doubt'] = scenario(SW, expect_share=.5, sens={'orders_years_law': 'low', 'build_look_years': 'low', 'coal_look_years': 'low'})      # investors expect the plan's laws to be cut back
    import random; g = random.Random(2050); H = {}      # random mixes no other run covers, to test the page's quick estimate
    while len(H) < 24:
        q = [s for s in ACT if s == 'baaja' or g.random() < .3+.4*(len(H) % 2)]
        if 4 <= len(q)-1 <= len(ACT)-4: H[f'mix{len(H)+1}'] = scenario(q)
    return dict(base=base, singles=singles, variants=var, ranges=R, pairs=pairs, triples=triples, sets=X, holdout=H, rest={k: v for k, v in pairs_all.items() if k not in pairs})


def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, np.ndarray): return [round(float(x), 4) for x in o.ravel()] if o.ndim == 1 else [clean(x) for x in o]
    if isinstance(o, (np.floating, float)): return None if o != o else round(float(o), 5)
    if isinstance(o, (np.integer,)): return int(o)
    return o


def pack(s):
    bad = {y: o['status'] for y, o in s.out.items() if o['status'] != 'Optimal'}
    if bad: raise RuntimeError(f'not solved: {bad}')      # a year without a true solution must not be saved as a result
    L = [{k: l.get(k) for k in ('id', 'name', 'a', 'b', 'link', 'mw', 'miles', 'kv', 'type', 'kind', 'stage', 'start', 'done', 'status', 'why', 'origin', 'geo', 'cal', 'inter', 'source', 'year', 'cost', 'taken')} for l in s.lines]
    C = [dict(i=int(i), state=r['state'], close=r['close'], why=r['why'], conv=bool(r['conv']), loan=int(r['loan']), moved=int(r['moved']), ccs_on=r['ccs_on'], held=bool(r['held']), hist=r['hist']) for i, r in s.coal.iterrows()]
    return clean(dict(version=VERSION, years=s.years, out={y: {k: v for k, v in o.items() if k != 'lines'} for y, o in s.out.items()}, lines=L, coal=C, setting=s.p))


def parent(n):
    """The closest run already finished, whose solutions this one starts from."""
    c = []
    if '?' in n: c = [n.split('?')[0]]
    elif '~' in n: c = [n.split('~')[0].replace('cl', 'current') if n.startswith('cl') else n.split('~')[0]]
    elif n.startswith('cl+'): p = n.split('+'); c = ['+'.join(p[:-1]), 'cl+'+p[-1]] if len(p) > 2 else []; c.append('current')
    elif n.startswith('plan-'): p = n.split('-'); c = ['-'.join(p[:-1]), 'plan-'+p[-1]] if len(p) > 2 else []; c.append('plan')
    elif n.startswith('mix'): c = ['plan']
    else: c = ['current']
    c = [n]+c      # its own earlier solution first, when a run is repeated
    return next((f for f in (f'{OUT}/basis/{x}.npz' for x in c) if os.path.exists(f)), None)


def timed(limit):
    """Lets GRID_SIMPLEX shorten the first solver's time limit (both solvers reach the same optimum) and logs each solve."""
    from .lp import LP
    if getattr(LP, '_timed', None): return
    f = LP.solve; LP._timed = True

    def solve(s, **k):
        if k.get('solver') == 'simplex' and k.get('time') == 100: k['time'] = limit
        q = time.time(); r = f(s, **k); open(RAW+'/solves.txt', 'a').write(f"{os.getpid()} {k.get('solver')} {time.time()-q:.0f} {s.status} {s.iters}\n"); return r
    LP.solve = solve


def NoGas(sim):
    """A test: until 2035 no gas plant is built, anywhere, beyond those already announced."""
    class Late(sim.Sim):
        def limits(s, y, step):
            o = super().limits(y, step); c = s.ch['turbine']; s.r0 = s.__dict__.get('r0', c.response); c.response = 0. if y < 2035 else s.r0
            if y < 2035: c.avg = c.avg*0; o['turbine'] = 0.
            return o
    return Late


def one(a):
    timed(float(os.environ.get('GRID_SIMPLEX', 100)))
    name, p = a; f = f'{OUT}/{name.replace("/", "_")}.json'; t = time.time()
    try:
        from . import sim; sim.BASIS.clear(); q = RAW+'/plan_ckpt8.npz' if name == 'plan' and os.path.exists(RAW+'/plan_ckpt8.npz') else parent(name)
        if q: z = np.load(q); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = (NoGas(sim) if 'nogas' in name else sim.Sim)(p, log=os.environ.get('GRID_LOG') == '1')
        for i, y in enumerate(s.years):
            s.year(y, y-(s.years[i-1] if i else 2025))
            if name == 'plan': np.savez_compressed(f'{RAW}/plan_ckpt8', **{f'c{k}': b[0] for k, b in s.bases.items() if b is not None}, **{f'r{k}': b[1] for k, b in s.bases.items() if b is not None})   # keep the long run's progress
        json.dump(pack(s), open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f)
        if name.count('+')+name.count('-')+name.count('?')+name.count('~') <= 1: os.makedirs(OUT+'/basis', exist_ok=True); np.savez_compressed(f'{OUT}/basis/{name.replace("/", "_")}', **{f'c{k}': b[0] for k, b in s.bases.items() if b is not None}, **{f'r{k}': b[1] for k, b in s.bases.items() if b is not None})
        o = s.out[2035]; return name, round(time.time()-t), round(o['clean_share'], 3), round(float(o['co2'].sum()))
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-600:]


def done(k):
    """Finished with this version of the code and data."""
    f = f'{OUT}/{k.replace("/", "_")}.json'; h = open(f).read(200) if os.path.exists(f) else ''; return h.startswith('{"version":"'+VERSION+'"') and '2050]' in h      # and run to the last year


if __name__ == '__main__':
    cat = catalog(); todo = {}
    for g in sys.argv[1:]: todo.update(cat[g] if g in cat else {g: next(c[g] for c in cat.values() if g in c)})
    todo = [(k, v) for k, v in todo.items() if not done(k)]; print(len(todo), 'to run', flush=True)
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=8) as p:
        for r in p.imap_unordered(one, todo): print(*r, flush=True)
