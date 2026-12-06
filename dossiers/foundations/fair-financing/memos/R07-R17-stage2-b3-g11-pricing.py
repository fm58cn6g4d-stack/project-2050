#!/usr/bin/env python3
"""Scratch pricing for memo R07-R17-stage2-b3-g11: the B3 guard on the 3% line, on P4 as chosen (read-only; books nothing).

Role: the reproducible record behind the memo's part 1. Status: analysis, not part of the common rebuild.
It reuses the two pricers beside it rather than re-deriving them:
  * `R07-R17-packages-pricing.py` part 2: the household rows, B3 on the 3% line, D3 by fifth, the surtax row;
  * `R07-R17-P4-trims-pricing.py`: the trims' dollars (`C`) and how each reaches a household row (its part 7, copied
    below as `trim_rows` for Espen's set: DEC-2026-12-06-02, both fund rates held, DEC-2026-12-06-03, -04);
  * `B3-levers-pricing.py`: the guard levers (per tax unit, 2029 dollars at full effect, with each one's year profile).
P4 at the booked 2.88% VAT, three surtax points from FY2037, the trims on their household rows: B3 about 10.18%.
Each guard lever is then scaled until B3 is at most 10% (and, for a margin, 9.5%). Its cost grows with GDP from its
first year, and its debt effect is `goal_cost.py --estimate`'s arithmetic (each year's cost as a `once` item).
Run from the repository root after the common rebuild (it reads build/ledger.json):
    python3 dossiers/foundations/fair-financing/memos/R07-R17-stage2-b3-g11-pricing.py
"""
import collections, csv, io, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

# ---- the household machinery (packages pricer, part 2) in its own namespace
src = open(HERE / 'R07-R17-packages-pricing.py').read()
part2 = src[src.index('# ---- part 2: the household tests'):src.index('L = {}\ndef sx')] + \
    "def sx(points): return {'SURX': dict(side='cost', parts=[('surtax', ded_tn * points)], label='s')}\n"
hh = {'__file__': str(HERE / 'R07-R17-packages-pricing.py'), 'sys': sys}
exec(compile(part2, 'packages-part2', 'exec'), hh)
rows, H, b3, fifths, scaled, sx = hh['rows'], hh['H'], hh['b3'], hh['fifths'], hh['scaled'], hh['sx']

# ---- the trims (P4 pricer): its menu C, the leave offset, and part 7's row mapping
p4src = open(HERE / 'R07-R17-P4-trims-pricing.py').read()
p4 = {'__file__': str(HERE / 'R07-R17-P4-trims-pricing.py'), '__name__': 'p4'}
_argv = sys.argv; sys.argv = ['p4', 'nohh']
exec(compile(p4src[:p4src.index('def vat_to_target')], 'p4', 'exec'), p4)
sys.argv = _argv
C, RULES, GC, NOW = p4['C'], p4['RULES'], p4['GC'], p4['NOW']
ESPEN = ['1', '2', '3', '5', '24', '7', '8', '10', '32', '34', '33', '17', '17h', '9', '12', '13']   # DEC-2026-12-06-02
GDP = {int(r['year']): float(r['gdp_bn']) for r in RULES}
def decade_tn(i):
    t = 0.0
    for it in C[i]:
        k, yr, a = it.split(':'); yr = int(yr); a = float(a)
        t += (-a if yr <= 2039 else 0) if k == 'once' else sum(-a / 100 * GDP[x] for x in range(max(yr, 2030), 2040))
    return t / 1000
HHROW = {'3': 'EDU', '33': 'EDU', '5': 'LAB10', '12': 'F2', '13': 'H9'}
EDUB_EDU = ('9', '10'); ZERO = {'1': ('E12', 'AI4a'), '2': ('NSC10',)}; HALF = {'32': 'LAB9'}
def row_tn(rid): return sum(float(t) for _, t in rows[rid]['parts'])
def trim_rows(ids):
    cut = collections.defaultdict(float); ch = {}; extra = {}
    for i in ids:
        if i in ZERO:
            for rid in ZERO[i]: ch[rid] = 0.0
        elif i in HALF: ch[HALF[i]] = 0.5
        elif i in HHROW: cut[HHROW[i]] += decade_tn(i)
    for rid, t in cut.items(): ch[rid] = max(0.0, 1 - t / row_tn(rid))
    e = sum(decade_tn(i) for i in ids if i in EDUB_EDU)
    if e:
        parts = list(rows['EDUB']['parts']); ed = sum(float(v) for k, v in parts if k == 'education')
        f = max(0.0, 1 - e / ed)
        extra['EDUB'] = dict(rows['EDUB'], parts=[(k, float(v) * (f if k == 'education' else 1)) for k, v in parts])
    return ch, extra
tr, ex = trim_rows(ESPEN)
P4NET = scaled(dict({'VATg': 1.0, 'VATRg': 1.0}, **tr), dict(sx(3), **ex))
print('B3 booked %.2f%%; P4 without trims %.2f%%; P4 as chosen %.2f%%' % (
    b3(hh['net0']), b3(scaled({}, sx(3))), b3(P4NET)))
print('D3 by fifth, P4 as chosen ($ a year, FY2030-39):', fifths(P4NET))

# ---- the guard levers (B3-levers pricer, up to its budget roll)
bsrc = open(HERE / 'B3-levers-pricing.py').read()
bl = {'__file__': str(HERE / 'B3-levers-pricing.py'), '__name__': 'b3levers'}
exec(compile(bsrc[:bsrc.index('# ---- whole budget roll')], 'b3levers', 'exec'), bl)
U, W, gph, YEARS = bl['U'], bl['W'], bl['gph'], bl['YEARS']
worker_credit, health_allowance, prof_flat, prof_row = bl['worker_credit'], bl['health_allowance'], bl['prof_flat'], bl['prof_row']
def working_age(f):
    """The guard is for the working-age group B3 counts: no unit whose head or spouse is 65 or older (Codex on #646;
    the B3-levers pricer's own levers test children only)."""
    return lambda u: 0.0 if max(u['age_h'], u['age_s'] or 0) >= 65 else f(u)
_wc, _ha = worker_credit, health_allowance
worker_credit = lambda *a: working_age(_wc(*a))
health_allowance = lambda *a: working_age(_ha(*a))
rb = json.loads((ROOT / 'models/data/recovery-budget.json').read_text())
gdp_rb = {r['year']: r['gdp_bn'] for r in rb['cases']['mixed']['rows']}

GUARDS = {
    'W': ('Worker credit for working-age units with no qualifying child: a rate of pay to $20K (2026 $), phased out '
          '$60-90K ($120-180K joint), from 2030 (memo B3-levers option 2s, scaled by its rate)',
          lambda s: [(worker_credit(0.0765 * s, 20_000, 60_000, 90_000), prof_flat(2030))]),
    'Ww': ('The same credit, wider: pay to $25K, phased out $75-110K ($150-220K joint), from 2030 (option B2\'s shape)',
           lambda s: [(worker_credit(0.0765 * s, 25_000, 75_000, 110_000), prof_flat(2030))]),
    'Wh': ('The same credit, phased out higher: pay to $20K, phased out $90-130K ($180-260K joint), from 2030',
           lambda s: [(worker_credit(0.0765 * s, 20_000, 90_000, 130_000), prof_flat(2030))]),
    'W35': ('The worker credit from 2035 only, when the health contribution and the VAT start (pay to $20K, $60-90K)',
            lambda s: [(worker_credit(0.0765 * s, 20_000, 60_000, 90_000), prof_flat(2035))]),
    'Wh35': ('The higher phase-out credit from 2035 only (pay to $20K, $90-130K)',
             lambda s: [(worker_credit(0.0765 * s, 20_000, 90_000, 130_000), prof_flat(2035))]),
    'Wn': ('The same credit, narrower: pay to $15K, phased out $35-50K ($70-100K joint), from 2030',
           lambda s: [(worker_credit(0.0765 * s, 15_000, 35_000, 50_000), prof_flat(2030))]),
    'A': ('Health contribution allowance for units with no qualifying child: the first part of AGI per adult not '
          'charged, from 2035 (memo B3-levers option 3, scaled by its $15,000)',
          lambda s: [(health_allowance(15_000 * s, True), prof_row('HCUg'))]),
}
cache = {}
def apply(parts):
    """(B3 on the 3% line, D3 fifths, yearly cost $B FY2030-56, households reached in the B3 group %)."""
    hhwin = collections.defaultdict(float); cost = {y: 0.0 for y in range(2030, 2057)}
    for f, prof in parts:
        pu = {u['tid']: f(u) for u in U}
        win = sum(prof[y] * gph[y] for y in YEARS) / 10
        for u in U: hhwin[u['hh']] += pu[u['tid']] * win
        c29 = sum(W[t] * v for t, v in pu.items()) / 1e9
        for y in cost: cost[y] += c29 * prof.get(y, 0.0) * gdp_rb[y] / gdp_rb[2029]
    new = {h['hh']: P4NET[h['hh']] + hhwin.get(h['hh'], 0.0) for h in H}
    return b3(new), fifths(new), cost
def debt(cost):
    items = ['once:%d:%.4f' % (y, c) for y, c in cost.items() if c]
    p56, p40, _ = GC.estimate(items, RULES)
    return p40, p56
def solve(key, target):
    lo, hi = 0.0, 4.0
    for _ in range(18):
        mid = (lo + hi) / 2
        if apply(GUARDS[key][1](mid))[0] <= target: hi = mid
        else: lo = mid
    return hi
out = {}
for key, (label, mk) in GUARDS.items():
    for target in (10.0, 9.5):
        s = solve(key, target)
        b, q, cost = apply(mk(s))
        d40, d56 = debt(cost)
        out['%s@%.1f' % (key, target)] = dict(label=label, scale=s, b3=b, d3=q, cost_2035=cost[2035], cost_2040=cost[2040],
                                             share_2040=100 * cost[2040] / gdp_rb[2040], debt_2040=d40, debt_2056=d56,
                                             vat_points=100 * cost[2040] / gdp_rb[2040] / 0.119)
        r = out['%s@%.1f' % (key, target)]
        print('%-3s to %.1f%%: scale %.3f | B3 %.2f%% | $%.1fB FY2035, $%.1fB FY2040 (%.3f%% of GDP, %.2f VAT points) | '
              'debt %+.2f FY2040, %+.2f FY2056 | D3 %s' % (key, target, s, b, cost[2035], cost[2040], r['share_2040'],
                                                          r['vat_points'], d40, d56, q))
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1))
