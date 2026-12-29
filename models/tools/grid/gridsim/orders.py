"""What if someone placed firm orders for wind turbines early? Not in the plan: a test asked for by the project's work on the wind gap. Orders at the end of 2029 and of 2030 each bring 10 GW a year of new wind factories, which open after the usual lead time.
Makers count them as capacity already coming, and they close when idle like any other. What the orders cost isn't counted. Run twice: with every chain held to growth it has shown (held.py), and with the slow set.
  python3 -m gridsim.orders run ; python3 -m gridsim.orders compare      # writes data/results/orders.json"""
import hashlib, json, os, sys, time, numpy as np
from .base import *
from . import held as H, industry as I, runs, sim, policy as PO, adequacy as AD
MW, PLACED = 10000., (2029, 2030); CASES = {'plan~orders=held': ('plan~held=all', H.FULL), 'plan~orders=slow': ('plan?set=slow', {})}
OV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()+H.HV.encode()).hexdigest()[:10]


def one(name):
    t = time.time(); ref, top = CASES[name]
    try:
        runs.timed(float(os.environ.get('GRID_SIMPLEX', 60))); H.TOP.clear(); H.TOP.update(top); I.Chain.settle = H.settle_; AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
        p = runs.catalog()['sets'][ref] if '?' in ref else runs.scenario(PO.SWITCHES); s = sim.Sim(p); c = s.ch['wind']; on = [y+round(c.lead) for y in PLACED]; c.coming += [(y, np.array([MW])) for y in on]; s.run()
        o = runs.pack(s); o['oversion'] = OV; o['opens'] = on; f = f'{runs.OUT}/{name}.json'; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f); return name, round(time.time()-t), on, *[round(float(s.out[y]['clean_share']), 4) for y in (2033, 2035, 2040, 2050)]
    except Exception as e: import traceback; return name, 'ERROR', repr(e), traceback.format_exc()[-1500:]


def compare():
    from . import export as X, world as w; from .dollars import USD; out = dict(dollars=2026, orders_mw=MW, placed=PLACED, runs={})
    for n in [x for k, v in CASES.items() for x in (v[0], k)]:
        d = json.load(open(f'{runs.OUT}/{n}.json')); assert runs.done(n) and ('~orders' not in n or d['oversion'] == OV) and ('~held' not in n or d['hversion'] == H.HV), n; nat = X.pack(n)[0]['nat']; r = out['runs'][n] = dict(opens=d.get('opens'))
        for y in (2030, 2031, 2032, 2033, 2035, 2037, 2040, 2050):
            o = d['out'][str(y)]; i = w.YEARS.index(y); b = {k: round((sum(o['add'].get(k, [0]))+sum(o['arrive'].get(k, [0])))/o['step']/1e3, 1) for k in ('wind', 'solar', 'offwind')}; c = o['chains']
            r[y] = dict(clean=nat['clean'][i], co2=nat['co2'][i], cost=round(nat['cost_total'][i]*USD, 1), missed=nat['acp_bn'][i], built_gw=b, wind_factories=round(c['wind']['capacity'][0]/1e3, 1), factory_use=round(c['wind']['used'][0], 2), developers_full=int((np.array(c['windzone']['used']) >= .99).sum()))
        print(n, r['opens'])
        for y, v in r.items():
            if y != 'opens': print('  ', y, 'clean', v['clean'], 'built', *v['built_gw'].values(), 'sum', round(sum(v['built_gw'].values())), 'factories', v['wind_factories'], v['factory_use'], 'zones full', v['developers_full'], 'cost', v['cost'], 'missed', v['missed'], 'co2', v['co2'])
    json.dump(out, open(DATA+'/results/orders.json', 'w'), indent=0)


if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    with get_context('spawn').Pool(2, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, list(CASES)): print(*r, flush=True)
elif __name__ == '__main__': compare()
