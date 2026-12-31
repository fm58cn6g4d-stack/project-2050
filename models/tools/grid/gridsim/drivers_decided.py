"""The plan as decided on December 29, 2026, added to the settings of drivers.py without making its runs stale. Two decisions came while those ran:
  wires 'raised'    line workers about 70,000 above the trend by 2036 (DEC-2026-12-29-08 and -11): 5 points a year from 2029, the pace memo 14 tests. 'goal' in drivers.py is the earlier goal of about 45,000
  crews 'plan29'    the plan's building training starts in 2029, not 2030 (DEC-2026-12-29-10): 7%, then 12% from 2029. 'plan' in drivers.py starts in 2030
Everything else is drivers.py's. The one-change cases (two.*) are drawn around the decided plan.
  python3 -m gridsim.drivers_decided run [name ...]"""
import hashlib, itertools, json, os, sys
from . import drivers as V, runs
BASE = V.DV; V.WIRES['raised'] = (5.0, 2029); V.CREWS['plan29'] = V.CREWS['plan']; MID = {**V.MID, 'crews': 'plan29', 'wires': 'raised'}
CASES = {V.key(*k): dict(zip(('crews', 'wires', 'permits', 'built'), k)) for k in itertools.product(('plan29', 'short', 'trend', 'low'), V.WIRES, V.PERMITS, ('65', '43')) if k[0] == 'plan29' or k[1] == 'raised'}
ONE = {k: {a: b for a, b in v.items() if not (a == 'wires' and b == 'booked')} for k, v in V.ONE.items() if not k.endswith('_booked')}; ONE['own'] = dict(reading='own'); ONE['step'] = ONE.pop('step_goal')
CASES.update({f'plan~drivers=two.{k}': {**MID, **v} for k, v in ONE.items()}); V.CASES.update(CASES)
DV = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()+BASE.encode()+V.inputs_used().encode()).hexdigest()[:10]


class Decided(V.Drivers):
    def limits(s, y, step):
        if s.c['crews'] == 'plan29' and max(s.last+1, 2027) <= 2029 <= y: d = s.ch['crew'].drift; a, b = V.CREWS['plan29']; s.path *= (1+d+b)/(1+d+a)      # 2029 grows at the training rate
        return super().limits(y, step)


def one(name): V.DV = DV; V.Drivers = Decided; return V.one(name)


def ready(n): return runs.done(n) and json.load(open(f'{runs.OUT}/{n}.json')).get('dversion') == DV


if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import get_context
    todo = [n for n in (['plan~drivers='+a for a in sys.argv[2:]] or CASES) if not ready(n)]; print(len(todo), 'to run', flush=True)
    with get_context('spawn').Pool(int(os.environ.get('GRID_PROCS', 4)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(one, todo): print(*r, flush=True)
