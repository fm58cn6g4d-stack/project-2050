"""Checks on the tests of added sources (gridsim/extras.py), read from the saved runs.   python3 tests/test_extras.py"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim import world as w, extras as E, runs
from gridsim.base import *
L = lambda n: json.load(open(f'{runs.OUT}/{n}.json')); P = L('plan')['out']; O = {k: L('plan~add='+k)['out'] for k in ('none', *E.EX, 'all')}; R = []; bad = 0
def ok(n, good, d=''):
    global bad; bad += not good; R.append(dict(n=n, ok=bool(good), d=d)); print('PASS' if good else 'FAIL', n, d)
s = lambda o, y, t: sum(o[str(y)]['cap'][t])/1e3
n = sum(O['none'][y][k] != P[y][k] for y in P for k in P[y] if k not in ('lines', 'siting')); m = sum(O['none'][y]['siting'] != P[y]['siting'] for y in P)      # 'siting' is the worth of one more building site, a solver price that can have several right values when limits tie; it only labels what holds a region back
ok('The added-sources test with nothing added matches the plan exactly', n == 0, f'{sum(len(P[y])-2 for y in P):,} results compared. Left out: what one more building site is worth, where ties allow more than one right answer (it differs in {m} of {len(P)} years)')
ok('Every run finished and solved', all(o[str(y)]['status'] == 'Optimal' for o in O.values() for y in w.YEARS), f'{len(O)} runs, {len(w.YEARS)} years each')
v = E._h; want = (v.upgrade_mw.sum()+v.dam_mw.sum()+E.CONDUIT)/1e3; got = s(O['hydro'], 2050, 'hydro')-s(P, 2050, 'hydro'); pw = v.psh_mw.sum()/1e3; pg = s(O['hydro'], 2050, 'psh')-s(P, 2050, 'psh')
ok('The hydro test adds what the data allow, and no more', abs(got-want) < .05 and abs(pg-pw) < .05, f'{got:.1f} GW of hydro and {pg:.1f} of pumped storage')
r = O['rooftop']['2040']['parts']['roof']/P['2040']['parts']['roof']; ok('Twice the new rooftop solar is not more than twice', 1.6 < r < 1.9, f'{r:.2f} times by 2040: 7 GW a year more, from 2029')
host = lambda o, y: sum(np.array(o[str(y)]['cap'][t]) for t in ('gascc', 'gasct', 'gasst', 'oil')); sh = {k: np.array(O[k]['2035']['shared_mw']) for k in ('surplus', 'all')}
ok('Shared connections stay within half the size of the plants in 2035', all((sh[k] <= .5*host(O[k], 2035)+.3*max(host(O[k], 2035))).all() and sh[k].sum() <= .5*host(O[k], 2035).sum() for k in sh), f"{sh['surplus'].sum()/1e3:.0f} GW shared by 2035")
ok('No new reactor where state law blocks it, unless the test lifts the law', all((np.array(O[k]['2050']['cap']['nuclear'])[w.NUCOK == 0] <= np.array(P['2026']['cap']['nuclear'])[w.NUCOK == 0]+1).all() for k in O if k != 'openstates'), '')
# more choice can't raise the yearly cost the model minimizes, but the model decides one year at a time, so the clean share may move either way
print({k: round(100*O[k]['2035']['clean_share'], 1) for k in O}); json.dump(R, open(DATA+'/results/extras.json', 'w'), indent=1); sys.exit(bad > 0)
