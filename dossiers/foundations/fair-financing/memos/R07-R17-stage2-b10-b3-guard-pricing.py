#!/usr/bin/env python3
"""Pricing for memo R07-R17-stage2-b10-b3-guard: B3 on the booked rows, on the decade average and by year, with the B3
guard booked as option B (`DEC-2026-12-08-05`), and who the tier reaches (read-only; books nothing; prints results,
writes JSON to argv[1] if given).

Role: the reproducible record behind the memo's part 3 (the booked results). Status: analysis, not part of the common
rebuild. The sizing that chose the shape is in R07-R17-stage2-b10-sizing/ beside this file.
  * B3 on the 3% line exactly as `models/bookings/household_distribution.py` reads it (FY2030-39 average);
  * B3 by year: every row reweighted by its own year path (`d3.annual_fraction`), the line drawn on that year's income,
    as `B3-levers-pricing.py` reads FY2035-39 (rows added outside Q-G stay flat); the tier's row, INC1U, is one of them;
  * the tier as booked (`rules.inc1_upper_tier`): its cost at 2029 law, the tax units paid, and how much of it reaches
    the B3 group and the households over the line in FY2039 (before the tier).
Run from the repository root after the common rebuild (it reads build/ledger.json):
    python3 dossiers/foundations/fair-financing/memos/R07-R17-stage2-b10-b3-guard-pricing.py [OUT.json]
"""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT/'models/bookings'), str(ROOT/'models/tools'), str(ROOT/'models/tools/financing-protection'),
                str(ROOT/'models/tools/household')]
import household_distribution as HD
import health_financing as HF
import provisions as P
import rules as RU
import goal_cost as GC
from params import law

D, opts, drop, rows, R, hh, HFm, PP = HD.setup()
B = hh.B
H = B['households']
X = HF.keys()[4]
U = X['B']['units']
ig40 = X['grow']
grow = (P.per_household('gdp', 2034, 2029) + P.per_household('gdp', 2035, 2029)) / 2
old = {u['hh']: True for u in B['units'] if max(u['age_h'], u['age_s'] or 0) >= 65}
base = HD.household_bases(B, HF, P)
net, _ = HD.spread(D, rows, H, base)
YEARS = list(range(2030, 2040))
grp = lambda h: h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh'])   # HD.build()'s B3 group
S = [h for h in H if grp(h) and h['g5'] <= 4]
WS = sum(h['weight'] for h in S)

def b3(netv, gr=grow):
    return 100 * sum(h['weight'] for h in S if netv[h['hh']] < -HD.B3_LINE * max(h['expanded'] * gr, 1.0)) / WS

gph = {y: P.per_household('gdp', y, 2029) for y in range(2030, 2037)}
for y in range(2037, 2041):
    gph[y] = gph[2036] * (ig40 / gph[2036]) ** ((y - 2036) / 4)

def row_amount(rid):
    for r_, _, _, a, _, _ in D.ROWS:
        if r_ == rid: return a
    return D.OPTIONS[rid][1] if rid in D.OPTIONS else None

af = {}
for rid in rows:
    amt = row_amount(rid)
    if amt:
        a = {y: D.annual_fraction(rid, amt, y) for y in YEARS}
        tot = sum(a.values())
        af[rid] = {y: (a[y] / (tot / 10) if tot else 1.0) for y in YEARS}
    else:
        af[rid] = {y: 1.0 for y in YEARS}       # rows added outside Q-G: flat (as B3-levers-pricing.py)
net_y = {}
for y in YEARS:
    ry = {rid: dict(r, parts=[(k, tn * af[rid][y]) for k, tn in r['parts']]) for rid, r in rows.items()}
    net_y[y], _ = HD.spread(D, ry, H, base)
flat = sorted(rid for rid in rows if all(v == 1.0 for v in af[rid].values()))

out = {'b3_avg': b3(net), 'by_year': {y: b3(net_y[y], gph[y]) for y in YEARS}}
out['by_year_mean'] = sum(out['by_year'].values()) / 10
out['b3_3539'] = b3({h['hh']: sum(net_y[y][h['hh']] for y in range(2035, 2040)) / 5 for h in H}, (gph[2036] + gph[2037]) / 2)
print('B3 booked, FY2030-39 average: %.3f%%' % out['b3_avg'])
print('B3 by year:', ' '.join('%d %.2f' % (y, v) for y, v in out['by_year'].items()), '| mean %.2f' % out['by_year_mean'])
print('B3 FY2035-39 reading: %.2f%%' % out['b3_3539'])
print('flat rows (no own year path):', len(flat))

# ---- the tier as booked: who it reaches (B3 group and the households over the line without it)
L29 = law(2029)
W = {u['tid']: u['weight'] for u in U}
unit = {u['tid']: RU.inc1_upper_tier(u, L29) for u in U}
hhv = {}
for u in U:
    hhv[u['hh']] = hhv.get(u['hh'], 0.0) + unit[u['tid']]
c29 = sum(W[t] * v for t, v in unit.items()) / 1e9
units = sum(W[t] for t, v in unit.items() if v > 0) / 1e6
inS = {h['hh'] for h in S}
toS = sum(W[u['tid']] * unit[u['tid']] for u in U if u['hh'] in inS) / 1e9 / c29
# the households over the line in FY2039 without the tier: its row taken out of that year's reading
if 'INC1U' in rows:
    ry = {rid: dict(r, parts=[(k, tn * af[rid][2039]) for k, tn in r['parts']]) for rid, r in rows.items() if rid != 'INC1U'}
    n39, _ = HD.spread(D, ry, H, base)
else:
    n39 = net_y[2039]
over = [h for h in S if n39[h['hh']] < -HD.B3_LINE * max(h['expanded'] * gph[2039], 1.0)]
wo = sum(h['weight'] for h in over)
reach_over = sum(h['weight'] for h in over if hhv.get(h['hh'], 0) > 0) / wo * 100
cost_over = sum(h['weight'] * hhv.get(h['hh'], 0) for h in over) / 1e9 / c29 * 100
reach_S = sum(h['weight'] for h in S if hhv.get(h['hh'], 0) > 0) / WS * 100
out['tier'] = dict(cost_2029_bn=c29, units_m=units, share_to_b3_group_q1q4=100 * toS, reach_b3_group_pct=reach_S,
                   b3_2039_without=100 * wo / WS, reach_over_line_2039_pct=reach_over, cost_share_over_line_2039_pct=cost_over)
print('tier as booked: $%.2fB at 2029 law, %.1fM tax units; %.0f%% of its cost to the B3 group (Q1-Q4), reaching %.0f%% of '
      'its households; FY2039 over the line without it: %.1f%%, of whom %.0f%% reached, %.0f%% of the cost on them'
      % (c29, units, 100 * toS, reach_S, 100 * wo / WS, reach_over, cost_over))
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1, default=str))
