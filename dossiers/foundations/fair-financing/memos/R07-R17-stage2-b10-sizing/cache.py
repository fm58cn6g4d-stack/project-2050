#!/usr/bin/env python3
"""Build a cache of per-row household contributions for the B3 group, so year-by-year B3 can be recomputed fast.
Role: the first step of the batch 10 sizing (README.md). Status: a record of the sizing; books nothing.
    python3 cache.py [OUT.pkl]      # reads the tree at P2050_ROOT (default: this repository); OUT defaults to cache.pkl here
Run it on the tree the sizing was done on (commit fab5a62d, the booked rows with the tier at a rate of 0), after
`bash models/tools/run-all.sh` has built build/ there."""
import csv, json, os, sys, pickle, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('P2050_ROOT', HERE.parents[4])).resolve()
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / 'cache.pkl'
os.chdir(ROOT)
sys.path[:0] = [str(ROOT/'models/bookings'), str(ROOT/'models/tools'), str(ROOT/'models/tools/financing-protection'),
                str(ROOT/'models/tools/household')]
import household_distribution as HD
import health_financing as HF
import provisions as P
import rules as RU
from params import law
t0 = time.time()
D, opts, drop, rows, R, hh, HFm, PP = HD.setup()
B = hh.B; H = B['households']
X = HF.keys()[4]; U = X['B']['units']; ig40 = X['grow']
grow = (P.per_household('gdp', 2034, 2029) + P.per_household('gdp', 2035, 2029)) / 2
old = {u['hh']: True for u in B['units'] if max(u['age_h'], u['age_s'] or 0) >= 65}
base = HD.household_bases(B, HF, P)
YEARS = list(range(2030, 2040))
grp = lambda h: h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh'])
S = [h for h in H if grp(h) and h['g5'] <= 4]
Sid = [h['hh'] for h in S]
print('setup', time.time()-t0, len(H), len(S), len(rows)); sys.stdout.flush()
gph = {y: P.per_household('gdp', y, 2029) for y in range(2030, 2037)}
for y in range(2037, 2041):
    gph[y] = gph[2036] * (ig40 / gph[2036]) ** ((y - 2036) / 4)
def row_amount(rid):
    for r_, _, _, a, _, _ in D.ROWS:
        if r_ == rid: return a
    return D.OPTIONS[rid][1] if rid in D.OPTIONS else None
af, raw = {}, {}
for rid in rows:
    amt = row_amount(rid)
    if amt:
        a = {y: D.annual_fraction(rid, amt, y) for y in YEARS}
        raw[rid] = a
        tot = sum(a.values())
        af[rid] = {y: (a[y] / (tot / 10) if tot else 1.0) for y in YEARS}
    else:
        af[rid] = {y: 1.0 for y in YEARS}; raw[rid] = None
contrib = {}
for i, rid in enumerate(rows):
    n, _ = HD.spread(D, {rid: rows[rid]}, H, base)
    contrib[rid] = [n[k] for k in Sid]
print('spread', time.time()-t0); sys.stdout.flush()
net_full, _ = HD.spread(D, rows, H, base)
hfields = ['hh','weight','expanded','g5','wages','children','market'] 
Sx = [{k: h.get(k) for k in hfields} for h in S]
ufields = None
Uin = [dict(tid=u['tid'], hh=u['hh'], weight=u['weight'], age_h=u['age_h'], age_s=u['age_s'], wage_h=u['wage_h'], se_h=u['se_h'], wage_s=u['wage_s'], se_s=u['se_s'], t_fs=u['t_fs'], t_agi=u['t_agi'], kids=RU.eitc_kids(u)) for u in U]
L29 = law(2029)
meta = {rid: dict(side=r['side'], label=r['label'], parts=r['parts'], tn=sum(t for _, t in r['parts'])) for rid, r in rows.items()}
pickle.dump(dict(S=Sx, contrib=contrib, af=af, raw=raw, gph=gph, grow=grow, meta=meta, net_full=[net_full[k] for k in Sid],
                 U=Uin, L29=L29, B3_LINE=HD.B3_LINE), open(OUT, 'wb'))
print('done', time.time()-t0)
