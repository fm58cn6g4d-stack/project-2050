"""How much of the plan's building rests on supply chains growing faster than they ever have? The rule in industry.py is growth = response x ln(q). Each response was set from a record in which q was about 1 to 3.
In the plan run q reaches 10 to 80, far outside it. These runs hold q to a top value, chain by chain, and change nothing else. A check from the outside, like people.py: the main runs and their fingerprint stay as they are.
  python3 -m gridsim.held run          # the runs in CASES
  python3 -m gridsim.held compare      # writes data/results/held.json"""
import hashlib, inspect, json, os, sys, textwrap, time, numpy as np
from .base import *
from . import industry as I, runs, sim, policy as PO, adequacy as AD, people as Q
G = lambda c, g: float(np.exp(g/float(I.TAB[c].loc['response', 'value'])))      # the q at which the rule gives a growth of g a year
# records, from the basis notes in data/industries.csv: wind factories 27% a year (2006-12); wind areas 11% in the middle one, 17% at the upper quarter; solar areas 43%; crews 24% (solar installation, 2012-16); transformers 22% (2023-26); connection studies 20% (signings, 2016-25). Battery and solar factories aren't held: the factory credit set their record, and they rarely limit building
FITTED = dict(wind=3.2, windzone=G('windzone', .17)); RECORD = dict(wind=G('wind', .27), windzone=G('windzone', .11)); ALL = dict(RECORD, windzone=G('windzone', .17), solarzone=G('solarzone', .43), crew=G('crew', .24), equip=G('equip', .22)); FULL = dict(ALL, studies=G('studies', .20))
CASES = {'plan~held=factories': dict(wind=3.2), 'plan~held=wind': FITTED, 'plan~held=record': RECORD, 'plan~held=crews': ALL, 'plan~held=all': FULL}
src = textwrap.dedent(inspect.getsource(I.Chain.settle)); old = 'np.log(np.maximum(s.q, 1))'; assert src.count(old) == 1
TOP = {}; ns = dict(vars(I), TOP=TOP); exec(src.replace(old, 'np.log(np.clip(s.q, 1, TOP.get(s.name, 1e12)))'), ns); settle_ = ns['settle']
HV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()[:10]


def one(name):
    t = time.time()
    try:
        runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); TOP.clear(); TOP.update(CASES[name] or {}); I.Chain.settle = settle_; AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = sim.Sim(runs.scenario(PO.SWITCHES), **(dict(years=[2026, 2027, 2028, 2029, 2030, 2031]) if name == 'same' else {})); s.run()
        if name == 'same':
            R = json.load(open(f'{runs.OUT}/plan.json'))['out']; return name, 'largest difference 2026-31', max(np.abs(np.array(o['load'], float)-np.array(R[str(y)]['load'], float)).max()+abs(o['clean_share']-R[str(y)]['clean_share']) for y, o in s.out.items())
        o = runs.pack(s); o['hversion'] = HV; f = f'{runs.OUT}/{name}.json'; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f); return name, round(time.time()-t), *[round(float(s.out[y]['clean_share']), 4) for y in (2035, 2040, 2050)]
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-1500:]


def compare():
    from . import export as X, world as w; from .dollars import USD; out = dict(dollars=2026, top_q={k: {a: round(b, 2) for a, b in v.items()} for k, v in CASES.items() if k != 'same'}, runs={})
    for n in ['plan', *[k for k in CASES if k != 'same'], 'plan?set=slow', 'current']:
        d = json.load(open(f'{runs.OUT}/{n}.json')); assert runs.done(n) and ('~held' not in n or d['hversion'] == HV), n; nat = X.pack(n)[0]['nat']; r = out['runs'][n] = {}
        for y in (2030, 2033, 2035, 2040, 2050):
            o = d['out'][str(y)]; i = w.YEARS.index(y); b = {k: round((sum(o['add'].get(k, [0]))+sum(o['arrive'].get(k, [0])))/o['step']/1e3, 1) for k in ('wind', 'solar', 'offwind')}
            r[y] = dict(clean=nat['clean'][i], co2=nat['co2'][i], cost=round(nat['cost_total'][i]*USD, 1), missed=nat['acp_bn'][i], built_gw=b, wind_factories=round(o['chains']['wind']['capacity'][0]/1e3, 1), wind_developers=round(sum(o['chains']['windzone']['capacity'])/1e3, 1))
    json.dump(out, open(DATA+'/results/held.json', 'w'), indent=0)
    for n, r in out['runs'].items(): print(n, {y: (v['clean'], v['cost'], *v['built_gw'].values()) for y, v in r.items()})


CASES['same'] = {}      # with nothing held, the first years must match the main run
if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, list(CASES)): print(*r, flush=True)
elif __name__ == '__main__': compare()
