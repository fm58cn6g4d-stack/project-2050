#!/usr/bin/env python3
"""Scratch pricing of memo B3-levers' options (read-only on the repository; prints results, writes JSON to argv[1] if given).

Role: the reproducible record behind `B3-levers.md`. Status: analysis, not part of the common rebuild; books nothing.
Run after the common rebuild (it reads build/ledger.json):
    python3 dossiers/foundations/fair-financing/memos/B3-levers-pricing.py [out.json]
Option keys here -> memo: A = 1, B0 = 2, B3 = 2L, B1 = 2s, C2 = 3, C1 = 3 for every household, G = 4, F = the bridge
in option 4's note, H = 5 (D and E its parts). B2 is a variant not shown.


Each lever is a per-tax-unit amount on the household model's 2029 units. B3, D3 and F2 read it as the booked tools do
(FY2030-39 average, households, FY2034-35 income for the 2% line); A2 reads it in FY2040, 2026 dollars, on the
take-home test's worker units. Cost grows with nominal GDP from its first year; the whole-budget effect is rolled on
the booked path's own average interest rates.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT/'models/bookings'), str(ROOT/'models/tools'), str(ROOT/'models/tools/financing-protection'),
                str(ROOT/'models/tools/household')]
import household_distribution as HD
import health_financing as HF
import health_cost_review as HC
import provisions as P
from params import econ

D, opts, drop, rows, R, hh, HFm, PP = HD.setup()
B = hh.B
H = B['households']
X = HF.keys()[4]
U = X['B']['units']
hctx = HF.context()
price40 = hctx['price_2040']
ig40 = X['grow']                         # 2029 -> FY2040 nominal per household
grow = (P.per_household('gdp', 2034, 2029) + P.per_household('gdp', 2035, 2029)) / 2
old = {}
for u in B['units']:
    if max(u['age_h'], u['age_s'] or 0) >= 65:
        old[u['hh']] = True
base = HD.household_bases(B, HF, P)
net, _ = HD.spread(D, rows, H, base)
YEARS = list(range(2030, 2040))
LATE = list(range(2035, 2040))

# B3 read on FY2035-39 instead of the FY2030-39 average: every row reweighted by its own year path (annual_fraction)
def row_amount(rid):
    for r_, _, _, a, _, _ in D.ROWS:
        if r_ == rid: return a
    return D.OPTIONS[rid][1] if rid in D.OPTIONS else None
rows35 = {}
late_factor = {}
for rid, r in rows.items():
    amt = row_amount(rid)
    if amt:
        af = {y: D.annual_fraction(rid, amt, y) for y in YEARS}
        tot = sum(af.values())
        f = (sum(af[y] for y in LATE) / 5) / (tot / 10) if tot else 1.0
    else:
        f = 1.0                                   # rows added outside Q-G: flat
    late_factor[rid] = f
    rows35[rid] = dict(r, parts=[(k, tn * f) for k, tn in r['parts']])
net35, _ = HD.spread(D, rows35, H, base)
gph = {y: P.per_household('gdp', y, 2029) for y in range(2030, 2037)}   # 2029 -> y nominal per household
for y in range(2037, 2041):   # CBO's series end in 2036: geometric to the take-home test's own FY2040 growth
    gph[y] = gph[2036] * (ig40 / gph[2036]) ** ((y - 2036) / 4)
grow35 = (gph[2036] + gph[2037]) / 2          # FY2036-37 income for the 2% line when B3 is read on FY2035-39
q35 = {}
for g in range(1, 6):
    S_ = [h for h in H if h['g5'] == g]; w_ = sum(h['weight'] for h in S_)
    q35['Q%d' % g] = sum(h['weight'] * net35[h['hh']] for h in S_) / w_
print('booked FY2035-39 average by fifth (check against household-distribution.md part 3):', {k: round(v) for k, v in q35.items()})
print('rows flat (no own path):', sorted(k for k, v in late_factor.items() if v == 1.0)[:40])

def kids(u): return u['n_dep'] > 0 and (u['n_dep_u6'] + u['n_dep_6_16'] + u['n_dep_17'] + u['n_dep_18'] + u['n_dep_19_23_student']) > 0
def earn(u): return max(u['wage_h'], 0) + max(u['wage_s'], 0) + max(u['se_h'], 0) + max(u['se_s'], 0)
def adults(u): return max(u['n_people'] - u['n_dep'], 1)
cpi_26_29 = econ('cpiu', 2029) / econ('cpiu', 2026)
cpi_21_29 = econ('cpiu', 2029) / 270.970   # BLS CPI-U annual average 2021

# ---- levers: amount per unit in 2029 dollars at full effect, and an activity profile by fiscal year (share of full)
def eitc(e, agi, joint, mx, pin_end, po_start, rate=0.153):
    c = min(e, pin_end) * rate
    c = min(c, mx)
    over = max(max(agi, e) - po_start, 0)
    return max(c - rate * over, 0.0)

def inc1(u):         # INC-1.01 as booked (2021 parameters indexed)
    if kids(u) or u['age_h'] < 19: return 0.0
    j = u['t_fs'] == 'joint'
    return eitc(earn(u), u['t_agi'], j, 1502 * cpi_21_29, 9820 * cpi_21_29, (11610 + (5950 if j else 0)) * cpi_21_29)

def lever_A(u):      # childless credit doubled: max $3,000 (2021 $), plateau to $25,000, phase-out 15.3%
    if kids(u) or u['age_h'] < 19: return 0.0
    j = u['t_fs'] == 'joint'
    new = eitc(earn(u), u['t_agi'], j, 3004 * cpi_21_29, 19640 * cpi_21_29, (25000 + (6000 if j else 0)) * cpi_21_29)
    return max(new - inc1(u), 0.0)

def worker_credit(rate, cap, lo, hi):
    """Refundable credit for units with no qualifying child: rate x each earner's pay up to cap (2026 $), phased out
    linearly over AGI lo-hi (2026 $, doubled for joint)."""
    def f(u):
        if kids(u): return 0.0
        c26 = cap * cpi_26_29
        amt = rate * (min(max(u['wage_h'] + u['se_h'], 0), c26) + min(max(u['wage_s'] + u['se_s'], 0), c26))
        m = 2 if u['t_fs'] == 'joint' else 1
        a, b = lo * m * cpi_26_29, hi * m * cpi_26_29
        left = 1.0 if u['t_agi'] <= a else 0.0 if u['t_agi'] >= b else (b - u['t_agi']) / (b - a)
        return amt * left
    return f

spec = HC.unified_spec(R=3.8, S=0.0, **HC.booked_exemption())
def health_allowance(allow26, childless_only):
    """The first allow26 (2026 $) of AGI per adult not charged by the base health contribution (FY2040 terms)."""
    ig = ig40 / price40
    def f(u):
        if childless_only and kids(u): return 0.0
        agi, n = u['t_agi'] * ig, max(u['n_people'], 1)
        fall = HC.unified_charge(agi, u['t_fs'], n, spec, 'base') - \
               HC.unified_charge(max(agi - allow26 * adults(u), 0), u['t_fs'], n, spec, 'base') if agi > 0 else 0.0
        return max(fall, 0.0) * price40 / ig40          # back to 2029 terms (the profile grows it)
    return f

def vat_rebate_extra(per_adult_2040):
    """An extra VAT rebate per adult ($, FY2040 nominal), G30's phase-out ($60-80K, joint $120-160K, 2026 $)."""
    def f(u):
        a, b = (120_000, 160_000) if u['t_fs'] == 'joint' else (60_000, 80_000)
        agi26 = u['t_agi'] * ig40 / price40   # FY2040 income in 2026 dollars, as the booked G30 rebate tests it (fiscal_revision)
        left = 1.0 if agi26 <= a else 0.0 if agi26 >= b else (b - agi26) / (b - a)
        # adults as the booked rebate counts them (fiscal_revision.rebate_kept): head, spouse and adult dependents
        n = 1 + (u['age_s'] >= 0) + u['n_dep_18'] + u['n_dep_19_23_student'] + u['n_dep_other']
        return per_adult_2040 * n * left / ig40
    return f

# wider C2: the worker transition credit for individual-market workers, on its booked path
import settlement_booking as SB
def wider_c2_base():
    saved = SB.medicare_worker
    try:
        SB.medicare_worker = lambda u: u['n_marketplace'] > 0 and u['n_employer_cov'] == 0
        return SB.credit_base('medicare')
    finally:
        SB.medicare_worker = saved
c2b = wider_c2_base()
nocov = SB.credit_base('nocov')
W = {u['tid']: u['weight'] for u in U}
ratio = sum(W[k] * v for k, v in c2b.items()) / sum(W[k] * v for k, v in nocov.items())
import take_home_views as THV
credit_path = {y: THV.th_credit(y) * ratio for y in range(2030, 2057)}     # $B nominal, the booked path with its after-window years
c2_tot29 = sum(W[k] * v for k, v in c2b.items())
scale = 1.0   # unit weights are already 2029 population weights (tax units sum to 197M; households to n29), so no rescaling
def lever_D(u):
    # unit's share of the FY2040 cost, put in 2029 terms
    return credit_path[2040] * 1e9 * c2b.get(u['tid'], 0.0) / (c2_tot29 * scale) / ig40

def prof_flat(start):
    return {y: (1.0 if y >= start else 0.0) for y in range(2030, 2057)}
def prof_row(rid):
    amt = D.OPTIONS[rid][1]
    f = {y: D.annual_fraction(rid, amt, y) for y in YEARS}
    ref = f[2039] / gph[2039]
    p = {y: f[y] / gph[y] / ref for y in YEARS}
    p.update({y: 1.0 for y in range(2040, 2057)})
    return p
def prof_credit():
    ref = credit_path[2040] / gph[2040]
    p = {y: credit_path[y] / gph[y] / ref for y in range(2030, 2041)}
    # after FY2040: the booked credit's own phase-down (calendar 2045-48, a quarter of 2048's 20% in FY2049; none from
    # FY2050), relative to FY2040 and net of GDP growth, since the cost is grown with GDP below
    gdp = {r['year']: r['gdp_bn'] for r in json.loads((ROOT/'models/data/recovery-budget.json').read_text())['cases']['mixed']['rows']}
    p.update({y: credit_path[y] / credit_path[2040] * gdp[2040] / gdp[y] for y in range(2041, 2057)})
    return p

print('profiles:', {r: [round(v, 2) for v in prof_row(r).values()][:10] for r in ('HCUg', 'VATRg')})

def until(p, end):
    return {y: (v if y < end else 0.0) for y, v in p.items()}
LEVERS0 = {
    'A': ('Childless earned income credit doubled (max $3,000 in 2021 dollars), from 2030', lever_A, prof_flat(2030)),
    'B1': ('Worker credit, no qualifying child: 7.65% of pay to $20K, phased out $60-90K ($120-180K joint), from 2030',
           worker_credit(0.0765, 20_000, 60_000, 90_000), prof_flat(2030)),
    'B2': ('Worker credit, no qualifying child: 7.65% of pay to $30K, phased out $75-110K ($150-220K joint), from 2030',
           worker_credit(0.0765, 30_000, 75_000, 110_000), prof_flat(2030)),
    'B3': ('Worker credit, no qualifying child: 10% of pay to $30K, phased out $75-120K ($150-240K joint), from 2030',
           worker_credit(0.10, 30_000, 75_000, 120_000), prof_flat(2030)),
    'C1': ('Health contribution: first $15,000 of AGI per adult not charged, every household', health_allowance(15_000, False), prof_row('HCUg')),
    'C2': ('Health contribution: first $15,000 of AGI per adult not charged, units with no qualifying child', health_allowance(15_000, True), prof_row('HCUg')),
    'D': ('Wider C2: the worker transition credit for individual-market workers', lever_D, prof_credit()),
    'E': ('VAT rebate up $150 an adult a point (doubled), same phase-out', vat_rebate_extra(150 * 2.88), prof_row('VATRg')),
}

LEVERS0['B0'] = ('Worker credit, no qualifying child: 7.65% of pay to $25K, phased out $70-100K ($140-200K joint), from 2030',
                 worker_credit(0.0765, 25_000, 70_000, 100_000), prof_flat(2030))
LEVERS = {k: (lab, [(f, pr)]) for k, (lab, f, pr) in LEVERS0.items()}
LEVERS['F'] = ('Bridge: B1 for FY2030-34, then C2 from the health contribution\'s start',
               [(LEVERS0['B1'][1], until(prof_flat(2030), 2035)), (LEVERS0['C2'][1], LEVERS0['C2'][2])])
LEVERS['G'] = ('B1 and C2 together', [(LEVERS0['B1'][1], prof_flat(2030)), (LEVERS0['C2'][1], LEVERS0['C2'][2])])
# The wider C2's aggregate cost is the booked credit's own dollar path times the groups' base ratio (Codex on #565):
# its per-unit amounts project household benefits with income per household, which must not also set the total.
COST_PATH = {id(lever_D): {y: credit_path[y] for y in range(2030, 2057)}}
LEVERS['H'] = ('Wider C2 and the doubled VAT rebate together', [(LEVERS0['D'][1], LEVERS0['D'][2]), (LEVERS0['E'][1], LEVERS0['E'][2])])
# ---- whole budget roll
rb = json.loads((ROOT/'models/data/recovery-budget.json').read_text())
rr = {r['year']: r for r in rb['cases']['mixed']['rows']}
def budget(cost_bn):
    E = 0.0; out = {}
    for y in range(2029, 2057):
        rate = rr[y]['interest_bn'] / rr[y-1]['debt_bn']
        c = cost_bn.get(y, 0.0)
        di = E * rate
        E += c + di
        out[y] = dict(cost=c, deficit=c + di, debt=E, debt_pct=100 * (rr[y]['debt_bn'] + E) / rr[y]['gdp_bn'],
                      dd=100 * E / rr[y]['gdp_bn'])
    return out

grp = lambda h: h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh'])
th = THV.build()
def b3(netv, gr=None):
    gr = grow if gr is None else gr
    S = [h for h in H if grp(h) and h['g5'] <= 4]
    w = sum(h['weight'] for h in S)
    return (100 * sum(h['weight'] for h in S if netv[h['hh']] < -0.02 * max(h['expanded'] * gr, 1.0)) / w,
            100 * sum(h['weight'] for h in S if netv[h['hh']] < 0) / w)
def a2(extra):
    n = a = 0.0
    for x in th['rows']:
        if x['q'] == 'Q5': continue
        n += x['w']; a += x['w'] * (x['views']['a2'] + extra.get(x['u']['tid'], 0.0) >= 0)
    return 100 * a / n

results = {'booked': dict(b3=b3(net), b3_late=b3(net35, grow35), a2=a2({}))}
print('booked', results['booked'])
cache = {}
for k, (label, parts) in LEVERS.items():
    hhwin = {}; hhlate = {}; q = {g: 0.0 for g in ('Q1','Q2','Q3','Q4','Q5')}; f2_q4_2030 = 0.0
    cost = {y: 0.0 for y in range(2030, 2057)}; a2x = {}; anyv = {}
    for f, prof in parts:
        per_unit = cache.setdefault(id(f), {u['tid']: f(u) for u in U})
        hhv = {}
        for u in U: hhv[u['hh']] = hhv.get(u['hh'], 0.0) + per_unit[u['tid']]
        win = sum(prof[y] * gph[y] for y in YEARS) / 10           # window average, 2029 -> nominal
        late = sum(prof[y] * gph[y] for y in LATE) / 5
        for hh_, v in hhv.items():
            hhwin[hh_] = hhwin.get(hh_, 0.0) + v * win
            hhlate[hh_] = hhlate.get(hh_, 0.0) + v * late
            if v > 0 and win > 0: anyv[hh_] = True
        for g in range(1, 6):
            S = [h for h in H if h['g5'] == g]; w = sum(h['weight'] for h in S)
            qq = sum(h['weight'] * hhv.get(h['hh'], 0.0) for h in S) / w
            q['Q%d' % g] += qq * win
            if g == 4: f2_q4_2030 += qq * prof[2030] * gph[2030]
        c29 = sum(W[t] * v for t, v in per_unit.items()) * scale / 1e9      # $B, 2029 terms, full effect
        if id(f) in COST_PATH:      # a lever with a booked dollar path: its cost is that path, not the household projection
            for y in cost: cost[y] += COST_PATH[id(f)].get(y, 0.0)
        else:
            for y in cost: cost[y] += c29 * prof[y] * rr[y]['gdp_bn'] / rr[2029]['gdp_bn']
        for u in U: a2x[u['tid']] = a2x.get(u['tid'], 0.0) + per_unit[u['tid']] * ig40 * prof[2040] / price40
    new = {h['hh']: net[h['hh']] + hhwin.get(h['hh'], 0.0) for h in H}
    new35 = {h['hh']: net35[h['hh']] + hhlate.get(h['hh'], 0.0) for h in H}
    d3 = q
    bud = budget(cost)
    S = [h for h in H if grp(h) and h['g5'] <= 4]; w = sum(h['weight'] for h in S)
    reach = 100 * sum(h['weight'] for h in S if anyv.get(h['hh'])) / w
    results[k] = dict(label=label, b3=b3(new), b3_late=b3(new35, grow35), a2=a2(a2x), d3=d3, f2_q4_2030=f2_q4_2030, reach_b3_group=reach,
                      cost_2030=cost[2030], cost_2035=cost[2035], cost_2040=cost[2040], cost_2056=cost[2056], deficit_2035=bud[2035]['deficit'], debt_2035=bud[2035]['debt_pct'], cum_2029_35=sum(bud[y]['deficit'] for y in range(2029,2036)), cost_window=sum(cost[y] for y in YEARS),
                      deficit_2030=bud[2030]['deficit'], deficit_2040=bud[2040]['deficit'],
                      debt_2040=bud[2040]['debt_pct'], debt_2056=bud[2056]['debt_pct'], dd_2056=bud[2056]['dd'],
                      gdp_share_2040=100 * cost[2040] / rr[2040]['gdp_bn'])
    print(k, json.dumps({kk: (round(v, 2) if isinstance(v, float) else v) for kk, v in results[k].items() if kk not in ('d3', 'label')}),
          {g: round(v) for g, v in d3.items()})
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(json.dumps(results, indent=1, default=str))
