"""What if building crews grow before firms feel a shortage? In the plan run, crews grow only when they are nearly full and scarce, and new workers take two years, so none arrive before 2031. The project's energy model
instead has the workforce grow every year: about 7% more workers a year to 2029, from what utilities, unions and developers already do, and about 12% from 2030 with the plan's training (energy/demand_response.csv,
cap_work_growth rows; ranges 3 to 11% and 7 to 15% after productivity). Here crews never fall behind that path; they can still grow faster when firms want more. Output per worker grows 3% a year in both.
'early' starts the plan's 12% in 2029. 'low' uses the low end of both ranges. Every supply chain is held to growth it has shown (held.py), except in 'free', which is the published plan run with the crew path.
  python3 -m gridsim.crews run ; python3 -m gridsim.crews compare      # writes data/results/crews.json"""
import hashlib, json, os, sys, time, numpy as np
from .base import *
from . import held as H, industry as I, runs, sim, policy as PO, adequacy as AD, world as w
# name: (workers added a year before the plan's training, after it, first year of it, hold other chains to their records)
CASES = {'plan~crews=path': (.07, .12, 2030, True), 'plan~crews=early': (.07, .12, 2029, True), 'plan~crews=low': (.03, .07, 2030, True), 'plan~crews=free': (.07, .12, 2030, False)}
CV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()+H.HV.encode()).hexdigest()[:10]


class Crews(sim.Sim):
    def __init__(s, p, how): s.how = how; super().__init__(p); s.path = float(s.ch['crew'].K[0])

    def limits(s, y, step):
        a, b, t0, _ = s.how; c = s.ch['crew']
        for q in range(max(s.last+1, 2027), y+1): s.path *= 1+c.drift+(b if q >= t0 else a)
        if y <= 2036: c.K = c.K+np.maximum(s.path/(1+c.drift)**step-c.at(y), 0)      # as long as the ramp lasts; after that crews follow demand again
        return super().limits(y, step)


def one(name):
    t = time.time(); how = CASES[name]
    try:
        runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); H.TOP.clear(); H.TOP.update(H.FULL if how[3] else {}); I.Chain.settle = H.settle_; AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        s = Crews(runs.scenario(PO.SWITCHES), how); s.run(); o = runs.pack(s); o['cversion'] = CV; f = f'{runs.OUT}/{name}.json'; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f); return name, round(time.time()-t), *[round(float(s.out[y]['clean_share']), 4) for y in (2030, 2035, 2040, 2050)]
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-1500:]


def compare():
    from . import export as X; from .dollars import USD; out = dict(dollars=2026, cases={k: dict(zip(('workers_before', 'workers_with_plan', 'plan_from', 'others_held'), v)) for k, v in CASES.items()}, runs={})
    for n in ('plan', 'plan~held=all', *CASES):
        d = json.load(open(f'{runs.OUT}/{n}.json')); assert runs.done(n) and ('~crews' not in n or d['cversion'] == CV) and ('~held' not in n or d['hversion'] == H.HV), n; nat = X.pack(n)[0]['nat']; r = out['runs'][n] = {}; print(n)
        for y in (2027, 2028, 2029, 2030, 2031, 2032, 2033, 2035, 2037, 2040, 2050):
            o = d['out'][str(y)]; i = w.YEARS.index(y); b = {k: round((sum(o['add'].get(k, [0]))+sum(o['arrive'].get(k, [0])))/o['step']/1e3, 1) for k in ('wind', 'solar', 'offwind')}; c = o['chains']; lm = {k: round(float(c[k]['used'][0]), 2) for k in ('crew', 'equip', 'wind', 'solar')}
            r[y] = dict(clean=nat['clean'][i], co2=nat['co2'][i], cost=round(nat['cost_total'][i]*USD, 1), built_gw=b, crews=round(float(c['crew']['capacity'][0])/1e3, 1), used=lm, regions_full=int((np.array(o['conn']) > 1).sum()))
            print('  ', y, r[y]['clean'], *b.values(), 'sum', round(sum(b.values())), 'crews', r[y]['crews'], lm, 'conn full', r[y]['regions_full'], 'cost', r[y]['cost'])
    json.dump(out, open(DATA+'/results/crews.json', 'w'), indent=0)


if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, list(CASES)): print(*r, flush=True)
elif __name__ == '__main__': compare()
