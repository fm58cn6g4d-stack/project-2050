"""Runs scenarios in parallel and saves each as plain data (results outside the repository; page extracts are made by export.py).
  python3 -m gridsim.runs base | singles | pairs | variants | ranges | holdout   (each skips what is already done with the current code version)"""
import sys, os, json, time, itertools, hashlib, numpy as np
from multiprocessing import get_context
from .base import RAW
from . import policy as PO
OUT = RAW+'/runs'; os.makedirs(OUT, exist_ok=True); VERSION = '1'
SW = PO.SWITCHES
key = lambda on: '+'.join(s for s in SW if s in on) or 'none'


def scenario(on=(), **kw): return PO.setting(**{**{'baaja': False}, **{s: PO.ON[s] for s in on}, **kw})


def catalog():
    base = {'current': scenario(['baaja']), 'plan': scenario(SW), 'prebaaja': scenario([])}; NOOP = ('largeload', 'certfix'); pol = [s for s in SW if s != 'baaja' and s not in NOOP]; ACT = [s for s in SW if s not in NOOP]   # the two money-only policies change no plant or line
    singles = {f'cl+{s}': scenario(['baaja', s]) for s in pol}; singles.update({f'plan-{s}': scenario([q for q in SW if q != s]) for s in ACT})
    pairs = {f'cl+{a}+{b}': scenario(['baaja', a, b]) for a, b in itertools.combinations(pol, 2)}; pairs.update({f'plan-{a}-{b}': scenario([q for q in SW if q not in (a, b)]) for a, b in itertools.combinations(ACT, 2)})
    V = dict(price_repeal=2033, price_first=2033, price_scale=[.5, 1.5], ces_cap=[20., 80.], ces_first=2033, credits_from=2031., pps_year=[2035, 2045], gridlaw_gw=[17.5, 70.], builder_first=[2035, 2039], delivery_lead=[1, 2], staffing=['E', 'none']); var = {}
    for k, v in V.items():
        for x in (v if isinstance(v, list) else [v]): var[f'plan~{k}={x}'] = scenario(SW, **{k: x})
    var['plan~ces=70/90'] = scenario(SW, ces_2035=.70, ces_2040=.90); var['cl~staffing=E'] = scenario(['baaja'], staffing='E'); var['plan-credits~price_repeal=2033'] = scenario([q for q in SW if q != 'credits'], price_repeal=2033)
    R = {}
    for b, on in (('current', ['baaja']), ('plan', SW)):
        for k in ('demand', 'gas', 'capcost', 'build'):
            for x in ('low', 'high'): R[f'{b}?{k}={x}'] = scenario(on, **{k: x})
        for k in ('conn_growth_law', 'conn_growth_baaja', 'wacc', 'hold_until', 'coal_stick_iou', 'turbine_growth', 'wind_growth', 'stress_margin'):
            for x in ('low', 'high'): R[f'{b}?{k}={x}'] = scenario(on, sens={k: x})
        for x in (2, 4): R[f'{b}?linedelay={x}'] = scenario(on, linedelay=x)
    import random; g = random.Random(2050); H = {}      # random mixes no other run covers, to test the page's quick estimate
    while len(H) < 12:
        q = [s for s in ACT if s == 'baaja' or g.random() < .3+.4*(len(H) % 2)]
        if 4 <= len(q)-1 <= len(ACT)-4: H[f'mix{len(H)+1}'] = scenario(q)
    return dict(base=base, singles=singles, variants=var, ranges=R, pairs=pairs, holdout=H)


def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, np.ndarray): return [round(float(x), 4) for x in o.ravel()] if o.ndim == 1 else [clean(x) for x in o]
    if isinstance(o, (np.floating, float)): return None if o != o else round(float(o), 5)
    if isinstance(o, (np.integer,)): return int(o)
    return o


def pack(s):
    L = [{k: l.get(k) for k in ('id', 'name', 'a', 'b', 'link', 'mw', 'miles', 'kv', 'type', 'kind', 'stage', 'start', 'done', 'status', 'why', 'origin', 'geo', 'cal', 'inter', 'source', 'year', 'cost')} for l in s.lines]
    C = [dict(i=int(i), state=r['state'], close=r['close'], why=r['why'], conv=bool(r['conv']), ccs_on=r['ccs_on'], held=bool(r['held']), hist=r['hist']) for i, r in s.coal.iterrows()]
    return clean(dict(years=s.years, out={y: {k: v for k, v in o.items() if k != 'lines'} for y, o in s.out.items()}, lines=L, coal=C, setting=s.p))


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


def one(a):
    name, p = a; f = f'{OUT}/{name.replace("/", "_")}.json'; t = time.time()
    try:
        from . import sim; sim.BASIS.clear(); q = RAW+'/plan_ckpt.npz' if name == 'plan' and os.path.exists(RAW+'/plan_ckpt.npz') else parent(name)
        if q: z = np.load(q); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = sim.Sim(p, log=os.environ.get('GRID_LOG') == '1')
        for i, y in enumerate(s.years):
            s.year(y, y-(s.years[i-1] if i else 2025))
            if name == 'plan': np.savez_compressed(f'{RAW}/plan_ckpt', **{f'c{k}': b[0] for k, b in s.bases.items() if b is not None}, **{f'r{k}': b[1] for k, b in s.bases.items() if b is not None})   # keep the long run's progress
        json.dump(pack(s), open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f)
        if name.count('+')+name.count('-')+name.count('?')+name.count('~') <= 1: os.makedirs(OUT+'/basis', exist_ok=True); np.savez_compressed(f'{OUT}/basis/{name.replace("/", "_")}', **{f'c{k}': b[0] for k, b in s.bases.items() if b is not None}, **{f'r{k}': b[1] for k, b in s.bases.items() if b is not None})
        o = s.out[2035]; return name, round(time.time()-t), round(o['clean_share'], 3), round(float(o['co2'].sum()))
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-600:]


if __name__ == '__main__':
    cat = catalog(); todo = {}
    for g in sys.argv[1:]: todo.update(cat[g] if g in cat else {g: next(c[g] for c in cat.values() if g in c)})
    todo = [(k, v) for k, v in todo.items() if not os.path.exists(f'{OUT}/{k.replace("/", "_")}.json')]; print(len(todo), 'to run', flush=True)
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=8) as p:
        for r in p.imap_unordered(one, todo): print(*r, flush=True)
