"""Collects the random mixes run in full, for tests/estimate.js.   python3 tests/mixes.py && node tests/estimate.js data/results/mixes.json"""
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import DATA
from gridsim.runs import OUT, SW, VERSION
from gridsim import export as X
o = []
for f in sorted(glob.glob(OUT+'/mix*.json')):
    n = os.path.basename(f)[:-5]; a, b = X.pack(n); o.append(dict(name=n, on=[s for s in SW if b['setting'][s] not in (False, 'none')], nat={k: a['nat'][k] for k in ('clean', 'co2')}))
json.dump(o, open(DATA+'/results/mixes.json', 'w')); print(len(o))
