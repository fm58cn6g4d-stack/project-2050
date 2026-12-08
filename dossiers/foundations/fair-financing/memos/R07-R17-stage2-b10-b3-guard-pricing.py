#!/usr/bin/env python3
"""Scratch pricing for memo R07-R17-stage2-b10-b3-guard: B3 on the booked rows, by year, and INC-1's upper tier sized
as a contingency (read-only; books nothing; prints results, writes JSON to argv[1] if given).

Role: the reproducible record behind the memo. Status: analysis, not part of the common rebuild.
  * B3 on the 3% line exactly as `models/bookings/household_distribution.py` reads it (FY2030-39 average);
  * B3 by year: every row reweighted by its own year path (`d3.annual_fraction`), the line drawn on that year's income,
    as `B3-levers-pricing.py` reads FY2035-39 (rows added outside Q-G stay flat);
  * the upper tier switched on through the household model's own rule (`rules.inc1_upper_tier`), from FY2035, its cost
    grown with GDP and its debt effect by `goal_cost.py --estimate`'s arithmetic;
  * crossing cases (every loss in the B3 group scaled up until B3 reads 10.1, 10.2 or 10.5%) and the rate that brings
    each back to 10%; and how much larger the health contribution or the VAT row would have to be to reach 10%.
Run from the repository root after the common rebuild (it reads build/ledger.json and build/debt-rules-of-thumb.csv):
    python3 dossiers/foundations/fair-financing/memos/R07-R17-stage2-b10-b3-guard-pricing.py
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

# ---- the upper tier, switched on (contingency, not booked): per tax unit at 2029 law, from FY2035 (prof_flat(2035))
L29 = law(2029)
W = {u['tid']: u['weight'] for u in U}
prof = {y: (1.0 if y >= 2035 else 0.0) for y in range(2030, 2057)}
win = sum(prof[y] * gph[y] for y in YEARS) / 10
rb = json.loads((ROOT / 'models/data/recovery-budget.json').read_text())
gdp = {r['year']: r['gdp_bn'] for r in rb['cases'][rb['adoption']['selected_architecture_case']]['rows']}
rules = list(csv.DictReader(open(ROOT / 'build/debt-rules-of-thumb.csv')))
unit1 = {u['tid']: RU.inc1_upper_tier(u, L29, dict(RU.INC1_UPPER, rate=0.01)) for u in U}   # at 1% (linear in rate)
hh1 = {}
for u in U:
    hh1[u['hh']] = hh1.get(u['hh'], 0.0) + unit1[u['tid']] * win
c29_1 = sum(W[t] * v for t, v in unit1.items()) / 1e9                                      # $B, 2029, at 1%
reach = sum(h['weight'] for h in S if hh1.get(h['hh'], 0) > 0) / WS * 100

def at(rate):
    s = rate / 0.01
    new = {h['hh']: net[h['hh']] + s * hh1.get(h['hh'], 0.0) for h in H}
    cost = {y: s * c29_1 * prof.get(y, 0) * gdp[y] / gdp[2029] for y in range(2030, 2057)}
    p56, p40, _ = GC.estimate(['once:%d:%.4f' % (y, c) for y, c in cost.items() if c], rules)
    return dict(rate=rate, b3=b3(new), cost_2035=cost[2035], cost_2040=cost[2040], share_2040=100 * cost[2040] / gdp[2040],
                vat_points=100 * cost[2040] / gdp[2040] / 0.119, debt_2040=p40, debt_2056=p56,
                max_2026=rate * 20000)
out['tier'] = {'reach_pct_of_group': reach, 'cost_2029_bn_at_1pct': c29_1}
out['tier_rates'] = {r: at(r) for r in (0.0025, 0.005, 0.01, 0.02)}
for r, v in out['tier_rates'].items():
    print('rate %.2f%%: B3 %.3f%% | $%.1fB FY2035, $%.1fB FY2040 (%.3f%% GDP, %.2f VAT pts) | debt %+.2f FY2040, %+.2f FY2056'
          % (100 * r, v['b3'], v['cost_2035'], v['cost_2040'], v['share_2040'], v['vat_points'], v['debt_2040'], v['debt_2056']))

# ---- contingency: the rate that brings B3 back to 10% if it crossed by d points (rows shifted so B3 reads 10+d).
# We cannot know which rows would push it over, so we read the local slope near the line: the tier's B3 effect per
# 0.1 point at rates near the memo's 0.5%, and what it costs.
d05 = out['b3_avg'] - out['tier_rates'][0.005]['b3']
out['per_0p1'] = {k: out['tier_rates'][0.005][k] / (d05 / 0.1) if d05 else None
                  for k in ('cost_2040', 'share_2040', 'debt_2056', 'debt_2040')}
print('at 0.5%%: B3 moves %.3f points; per 0.1 point: $%.1fB FY2040, %.4f%% GDP, %+.3f FY2056 debt' % (
    d05, out['per_0p1']['cost_2040'], out['per_0p1']['share_2040'], out['per_0p1']['debt_2056']))

# Crossing cases: every loss in the group's households scaled up until B3 reads 10.1, 10.2 or 10.5% (a stand-in for
# batch 11 or a later booking pushing it over), then the tier's rate that brings it back to 10%
def scaled_net(k):
    return {h['hh']: (net[h['hh']] * k if net[h['hh']] < 0 else net[h['hh']]) for h in H}
def solve(netv, target):
    lo, hi = 0.0, 0.2
    for _ in range(30):
        m = (lo + hi) / 2
        s = m / 0.01
        if b3({h['hh']: netv[h['hh']] + s * hh1.get(h['hh'], 0.0) for h in H}) <= target: hi = m
        else: lo = m
    return hi
out['crossing'] = {}
for tgt in (10.1, 10.2, 10.5):
    lo, hi = 1.0, 1.5
    for _ in range(30):
        m = (lo + hi) / 2
        if b3(scaled_net(m)) >= tgt: hi = m
        else: lo = m
    crossed = scaled_net(hi)
    rx = solve(crossed, 10.0)
    v = at(rx)
    out['crossing'][tgt] = dict(loss_scale=hi, b3_crossed=b3(crossed), **{k: x for k, x in v.items() if k != 'b3'})
    print('crossing to %.1f%% (losses x%.4f): rate back to 10%%: %.3f%% (max $%.0f a worker, 2026 $); $%.1fB FY2040 (%.3f%% GDP), %+.2f FY2040, %+.2f FY2056'
          % (out['crossing'][tgt]['b3_crossed'], hi, 100 * rx, v['max_2026'], v['cost_2040'], v['share_2040'], v['debt_2040'], v['debt_2056']))
cap, lo_, hi_ = RU.inc1_upper_amounts(L29)
out['amounts_2029'] = dict(pay_cap=cap, po_start=lo_, po_end=hi_)
print('2029 amounts:', out['amounts_2029'], '| reach in the B3 group: %.0f%%' % reach)
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1, default=str))

# ---- what would use up the headroom: one row scaled up until B3 reads 10% (the others as booked)
def scale_row(rid, k):
    rr = dict(rows); rr[rid] = dict(rows[rid], parts=[(a, tn * k) for a, tn in rows[rid]['parts']])
    return HD.spread(D, rr, H, base)[0]
out['headroom'] = {}
for rid in ('HCUg', 'VATg', 'LAB9', 'LAB10', 'AI4a', 'E12'):
    if rid not in rows: continue
    lo, hi = 1.0, 3.0
    if b3(scale_row(rid, hi)) < 10.0:
        out['headroom'][rid] = None; print(rid, 'does not reach 10% at x3'); continue
    for _ in range(18):
        m = (lo + hi) / 2
        if b3(scale_row(rid, m)) >= 10.0: hi = m
        else: lo = m
    tn = sum(t for _, t in rows[rid]['parts'])
    out['headroom'][rid] = dict(scale=hi, decade_tn=tn)
    print('%s (%s): B3 reaches 10%% at x%.3f of the row ($%.2fT over FY2030-39 booked)' % (rid, rows[rid]['label'][:60], hi, tn))
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1, default=str))
