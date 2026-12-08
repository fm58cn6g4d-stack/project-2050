#!/usr/bin/env python3
"""Scratch pricing of memo R07-R17-P4-trims (read-only on the repository; prints results; books nothing).

Role: the reproducible record behind `R07-R17-P4-trims.md`. Status: analysis, not part of the common rebuild.
It prices every trim on the menu with `models/tools/goal_cost.py --estimate` (quick estimates, not model runs), then
package P4 at three VAT ceilings: the unbooked list and the audit's central corrections, P2's top-end measures, and a
set of trims, against the 95% target (`DEC-2026-12-05-11`). It reuses the lists in `R07-R17-packages-pricing.py`.

Revision (December 5, second worker): every trim to a line a dedicated fund pays is netted for that fund's own
financing (the Fable scenario-app review's finding 2):
  * HF, the health fund. Before FY2040 the general fund pays the fund's whole shortfall (recovery-budget/model.py,
    health_fund()), so a trim reaches debt one-for-one. From FY2040 the contribution pays a fixed share s of the fund's
    cost (G26 A, G27 A; DEC-2026-11-25-30, -31; settlement.json health_fund.contribution_share), so the general fund's
    transfer falls by only (1 - s) of a trim; the fund's rule steps the rate down for the rest.
  * EF, the education fund. Through its bridge (FY2035) the general fund fills the shortfall, so one-for-one. From
    FY2036 the general fund pays a fixed 30% of outlays (edu_fund(), gf_share_mixed). If the 1.65-point rate is lowered
    so the fund's reserve is unchanged, receipts fall by 70% of the trim, less the 12.5% income-tax offset: debt gains
    30% + 70% x 12.5% = 38.75%.
  * LF, the paid-leave fund. It pays for itself under its own rate rule; a trim lowers its rate, and debt keeps only
    the 12.5% income-tax offset on the lower contribution.
  * "Hold" a fund's rate: the trim reaches debt one-for-one, and households keep paying the rate they would have
    paid without the trim (part 6 prices what that costs them).
The audit's correction C4 (the health line held to its own cap after FY2039) is a health-fund line too; the central
case nets it the same way.
Run from the repository root (the household part, 7, reads build/ledger.json after the common rebuild):
    python3 dossiers/foundations/fair-financing/memos/R07-R17-P4-trims-pricing.py [nohh]
"""
import subprocess, re, sys, json, csv, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
NOHH = 'nohh' in sys.argv
sys.argv = sys.argv[:1] + ['97', '1', 'nohh']
exec(open(HERE / 'R07-R17-packages-pricing.py').read().split("target = float")[0])
G = 54167.0                                           # FY2040 GDP, $B
# D2 (the health budget cap) is a proportional hold on the gross from FY2037, anchored at FY2036
# (models/bookings/health_booking.py 439-446), so a provider-rate trim in place by FY2036 lowers the base and the
# capped path together: about 97% of it survives D2 in FY2040 (the lead's check, December 5: -$122B of row 17's
# -$126B, -$83B of 17h's -$86B, -$166B of 17b's -$172B). Applied as a constant 0.97 before the fund netting.
D2 = 0.97
def y(start, bn): return f"yearly:{start}:{-bn/G*100:.4f}"
C = [
("1 AI-4 held out",[y(2031,17.7)]),
("2 NSC-10 held out",[y(2030,9.3)]),
("3 EDU-5 low end",[y(2030,10)]),
("4 EDU-3 community elig",[y(2032,21)]),               # from FY2032, so F2's thin FY2030 year is untouched
("5 LAB-10 run rate",[y(2030,2.5)]),
("6 CAP-7 bottom-up",[y(2033,5)]),
("7 surge to midpoint",["once:2030:-4.5","once:2031:-7.6","once:2032:-8.3","once:2033:-7.6","once:2034:-6.4","once:2035:-3.8"]),
("8 small L1 held",[y(2030,13.6)]),
("9 IDEA/TitleI old increment",[y(2033,28.6)]),
("10 teacher+para held",[y(2033,16)]),
("11 FAM-1 -5%",[y(2031,11.0)]),
("11b FAM-1 -10%",[y(2031,22.0)]),
("12 FAM-2 -10%",[y(2034,24.3)]),
("13 HLT-9 tiers -10% more",[y(2035,21)]),
("14 HLT-9 resident 30%",[y(2035,5)]),
("15 HLT-4.08 dropped",[y(2035,14)]),
("17 HLT-7 hospitals 1.10",[y(2036,126*D2)]),
("17h HLT-7 physicians 1.025",[y(2036,86*D2)]),          # half of row 17b
("17b HLT-7 physicians 1.00",[y(2036,172*D2)]),
("18 HLT-7 cost sharing 2%",[y(2031,70.6)]),
("19 HLT-10 floor -10%",[y(2035,5.4)]),
("20 leave -10%",[y(2031,19.7)]),
("21 HOU-4D half",[y(2035,10.8)]),
("22 HOU-4A 750k",[y(2031,5.6)]),
("23 HOU-4.08 2yr delay",["once:2039:-8","once:2040:-15","once:2041:-17"]),
("24 CAP-7 0.10%",[y(2032,10.8)]),
("25 CLI-9 -25%",["once:2036:-32.4"]),
("26 CLI-5H half",[y(2040,5.0)]),
("27 S19 dropped",["once:2035:-10","once:2036:-15.5","once:2037:-17","once:2038:-18.5","once:2039:-20","once:2040:-21.9"]+[f"once:{yr}:-22" for yr in range(2041,2050)]),
("28 G11.1 reversed",[y(2030,6.5)]),
("29 crop deeper",[y(2031,3)]),
("30 DHS balances 50%",["once:2031:-54"]),
("31 INC-2B 32.5%",[y(2030,8.1)]),
("32 LAB-9 half",[y(2030,3.4)]),
("33 EDU-5 phase-in",["once:2030:-19.3","once:2031:-9.8"]),
("34 MOV-31 -10%",[y(2032,2.9)]),
]
C = dict((n.split()[0], a) for n, a in C)
# P4's trims as stage 2 books them (DEC-2026-12-06-02): the general fund's "fewer things well" rows in batch 7. Their
# quick-estimate arguments leave the menu as the booked levers' do (BOOKED_LEVERS below); the booked path carries them
# from the full model, so a set that names them prices them at nothing more. Before booking, each was (FY2056 points,
# held): 1 -0.92, 2 -0.50, 3 -0.54, 5 -0.14, 24 -0.54, 7 -0.11, 8 -0.74, 32 -0.18, 34 -0.15, 33 -0.09; -3.91 together.
# The health fund's in batch 8, the rate held on its pinned path (DEC-2026-12-07-03): 17 -5.10, 17h -3.48, 13 -0.92;
# -9.51 together (-13.41 with batch 7's).
# The education fund's in batch 9, the rate held at 1.65 (DEC-2026-12-06-04): 9 -1.37, 10 -0.77, 12 -1.12; -3.25
# together (-16.67 with batches 7 and 8).
BOOKED_TRIMS = ('1', '2', '3', '5', '24', '7', '8', '32', '34', '33', '17', '17h', '13', '9', '10', '12')
C = {k: ([] if k in BOOKED_TRIMS else v) for k, v in C.items()}

# ---- the funds' own financing
SET = json.loads((ROOT / 'models/data/inputs/settlement.json').read_text())
HFP = SET['health_fund']
S_HF = HFP['contribution_share']                      # 0.2828: the contribution's fixed share of the fund's cost
HF_FROM = HFP['share_from']                           # FY2040
RA = json.loads((ROOT / 'models/tools/recovery-budget/assumptions.json').read_text())
EF_GF, EF_OFF = RA['education']['gf_share_mixed'], RA['education']['tax_offset_fraction']
EF_FROM = RA['education']['bridge_last_year'] + 1     # FY2036
LF_OFF = RA['leave']['income_tax_offset_fraction']
NET = {'HF': (HF_FROM, 1 - S_HF), 'EF': (EF_FROM, EF_GF + (1 - EF_GF) * EF_OFF), 'LF': (2030, LF_OFF)}
# HF: the health fund's spending lines (settlement.json health_fund.spending: HLT-1, -2, -4, -6 to -11, S19)
FUND = {'13': 'HF', '14': 'HF', '15': 'HF', '17': 'HF', '17h': 'HF', '17b': 'HF', '18': 'HF', '19': 'HF', '27': 'HF',
        '4': 'EF', '9': 'EF', '10': 'EF', '12': 'EF', '20': 'LF'}

def net(items, fund, hold=False):
    """A fund line's trim as debt sees it: one-for-one before the fund's share year, then the fund's share."""
    if fund is None or hold:
        return list(items)
    y0, keep = NET[fund]
    out = []
    for it in items:
        k, yr, a = it.split(':'); yr = int(yr); a = float(a)
        if k == 'once':
            out.append('once:%d:%.5f' % (yr, a * (keep if yr >= y0 else 1)))
        elif yr >= y0:
            out.append('yearly:%d:%.6f' % (yr, a * keep))
        else:                                         # one-for-one until y0, the share after
            out += ['yearly:%d:%.6f' % (yr, a), 'yearly:%d:%.6f' % (y0, -a * (1 - keep))]
    return out

def trims(ids, hold=()):
    return sum((net(C[i], FUND.get(i), FUND.get(i) in hold) for i in ids), [])

# The audit's corrections already booked leave the starting point, since the booked path (NOW, below) carries them
# from the full model; counting them here too would add them twice. R07-R17 stage 2 extends this list as it books:
# C1 and C2 (M1 A, DEC-2026-12-05-15) in batch 2; C3, C4, C5 and C7 (re-estimates) in batch 3. The scenario app reads
# the list from here. C6 waits for the energy model's rerun (batch 5 or 5b).
BOOKED_CORRECTIONS = ('C1', 'C2', 'C3', 'C4', 'C5', 'C7')
CORRECTIONS = {k: v for k, v in CORRECTIONS.items() if k not in BOOKED_CORRECTIONS}
# The same for the unbooked list's rows as stage 2 books them (notes/r07-r17-unbooked.md): rows 1 and 2, the child care
# and long-term care delays (DEC-2026-12-04-15, -16, -50), in batch 3b; rows 5 and 6, the states keeping 10% and the
# holdout states' long-term care (DEC-2026-12-04-09, -12), in batch 4; rows 3, 4, 7-12, 15 and 16, the other decided
# items, in batch 5. Their quick-estimate arguments leave the starting
# point; the booked path carries them from the full model. The scenario app reads UNBOOKED from here.
BOOKED_UNBOOKED_ROWS = {
    1: ['once:2032:-27.8', 'once:2033:-49.6', 'once:2034:-52.8', 'once:2035:-41.6', 'once:2036:-28.5', 'once:2037:-13.3'],
    2: ['once:2035:-95.7', 'once:2036:-81.9', 'once:2037:-75.3', 'once:2038:-50.5', 'once:2039:-10.3'],
    5: ['yearly:2031:0.016', 'yearly:2032:0.010', 'yearly:2033:0.010', 'yearly:2034:0.039', 'yearly:2035:0.039',
        'yearly:2037:0.014', 'yearly:2040:0.014', 'yearly:2045:0.012', 'yearly:2050:0.009'],
    6: ['yearly:2036:0.025'],
    # batch 5, the other decided items (rows 3, 4, 7-12, 15, 16; DEC-2026-12-05-19, -20 replace rows 8's and 11's
    # placeholders; -23 and -28 were never on the list)
    3: ['yearly:2032:0.002'],
    4: ['once:2029:1.5', 'once:2030:5', 'once:2031:5', 'once:2032:5', 'once:2033:-5', 'once:2034:-5', 'once:2035:-5'],
    7: ['once:2031:3.25'],
    8: ['once:2031:-16', 'once:2032:3.9', 'once:2033:9.4', 'once:2034:9.4', 'once:2035:9.4'],
    9: ['once:2031:-0.1', 'once:2032:-0.9', 'once:2033:-1.7', 'once:2034:-1.2', 'once:2035:-0.2'],
    10: ['once:%d:0.2' % y for y in range(2031, 2039)],
    11: ['once:2030:-3', 'once:2031:-2', 'once:2033:2.5', 'once:2034:2.5'] + ['once:%d:0.15' % y for y in range(2030, 2040)],
    12: ['once:2029:0.15', 'once:2030:0.25', 'once:2031:0.3', 'once:2032:0.3', 'once:2033:0.25', 'once:2034:0.15',
         'once:2035:0.1'],
    15: ['yearly:2029:0.00083'],
    16: ['once:2029:1.25', 'once:2030:-0.35'],
}
for _row in BOOKED_UNBOOKED_ROWS.values():
    for _arg in _row:
        UNBOOKED.remove(_arg)         # each argument once; a missing one fails here rather than counting a row twice
# P4's own top-end measures, as stage 2 books them (DEC-2026-12-06-01): the surtax from FY2037 (S14), its third point
# (S23) and G11's $10-50M band (S24, with the $50M-$1B tier, DEC-2026-12-05-13, -06-14), in batch 6. Their
# quick-estimate arguments leave the starting point as the booked corrections' do; the booked path carries them from the
# full model (the tier was never in it: it lowers every package by what the full model books for it).
BOOKED_LEVERS = ('SURMOVE', 'SUR3', 'G11L')
LEVERS = {k: ([] if k in BOOKED_LEVERS else v) for k, v in LEVERS.items()}
CORR = scaled(sum(CORRECTIONS.values(), []), SCALE)
C4_NET = net(scaled(CORRECTIONS.get('C4', []), SCALE), 'HF')   # C4 is a health-fund line
CORR_NET = scaled(sum((v for k, v in CORRECTIONS.items() if k != 'C4'), []), SCALE) + C4_NET
BASE_GROSS = UNBOOKED + CORR + LEVERS['SURMOVE'] + LEVERS['SUR3'] + LEVERS['G11L']
BASE = UNBOOKED + CORR_NET + LEVERS['SURMOVE'] + LEVERS['SUR3'] + LEVERS['G11L']
def base(hold=()):
    """The starting point: C4 is a health-fund line, so it counts in full when the health rate is held (the Codex
    finding on #627 after it merged), and is netted otherwise."""
    return BASE_GROSS if 'HF' in hold else BASE
CEIL = {'2.88%': 0.0, 'about 4%': 1.12, 'about 5%': 2.12}
TARGET = 94.95                                        # "under 95%" as the memo prints it, to 0.1 point

sys.path.insert(0, str(ROOT / 'models/tools'))
import goal_cost as GC, csv, io
RULES = list(csv.DictReader(io.StringIO(GC.read(GC.RULES))))
NOW = GC.booked(GC.read(GC.BUDGET))
def run(items):
    """(FY2056 debt %, FY2040 points, the tool's own line): goal_cost.py --estimate's arithmetic, unrounded."""
    p56, p40, _ = GC.estimate(items, RULES)
    return NOW['debt_2056'] + p56, p40, GC.estimate_line(items, RULES, NOW).split('. About')[-1].strip()

def fy2040_bn(ids, fund=None):
    """FY2040 dollars of a set's yearly trims, gross ($B, saving positive)."""
    tot = 0.0
    for i in ids:
        if fund and FUND.get(i) != fund: continue
        for it in C[i]:
            k, yr, a = it.split(':')
            if k == 'yearly' and int(yr) <= 2040: tot += -float(a) / 100 * G
            if k == 'once' and int(yr) == 2040: tot += -float(a)
    return tot

FEWER = ['1', '2', '3', '5', '24', '7', '8', '10', '32', '34', '33']
PROVIDERS = ['17', '17h', '17b']                      # 17b replaces 17h
SERVICES = ['4', '9', '12', '13', '21', '15', '14', '22', '23']
CASH = ['26', '31', '11', '11b', '20']                # 11b replaces 11
ORDER = FEWER + PROVIDERS + SERVICES + CASH
NOT_RECOMMENDED = ['18', '27', '19', '25', '28', '29']    # and 30, illustrative
REPLACES = {'17b': '17h', '11b': '11'}

def steps(order=ORDER):
    """The menu in the memo's order, each step's cumulative set."""
    cur, out = [], []
    for i in order:
        if i in REPLACES: cur = [j for j in cur if j != REPLACES[i]]
        cur = cur + [i]
        out.append((i, list(cur)))
    return out

def solve(step, hold=(), order=ORDER):
    """The shortest prefix of the menu that lands under 95%; else the whole menu."""
    vat_items = vat(step) if step else []
    last = None
    for i, ids in steps(order):
        d56, d40, _ = run(base(hold) + vat_items + trims(ids, hold))
        last = (i, ids, d56, d40)
        if d56 < TARGET:
            return True, last
    return False, last

def vat_to_target(base_items):
    lo, hi = 0.0, 6.0
    for _ in range(14):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if run(base_items + vat(m))[0] >= TARGET else (lo, m)
    return hi

if __name__ == '__main__':
    print('== the funds: HF share s = %.4f from FY%d (debt keeps %.4f); EF from FY%d keeps %.4f; LF keeps %.3f'
          % (S_HF, HF_FROM, NET['HF'][1], EF_FROM, NET['EF'][1], LF_OFF))
    print('== each trim alone: gross (the rate held) | netted (central)')
    for k in C:
        g, n = run(C[k]), run(net(C[k], FUND.get(k)))
        print('%-4s %-3s | held (gross): FY2040 %+.2f, FY2056 %+.2f | netted: FY2040 %+.2f, FY2056 %+.2f | FY2040 $%.1fB'
              % (k, FUND.get(k, 'GF'), g[1], g[0] - NOW['debt_2056'], n[1], n[0] - NOW['debt_2056'], fy2040_bn([k])))
    print('== the starting point: C4 gross vs netted |', run(UNBOOKED + CORR)[0], run(UNBOOKED + CORR_NET)[0])
    print('== P4 before trims, by VAT ceiling (central: C4 netted; in brackets, C4 gross)')
    for lab, st in CEIL.items():
        v = vat(st) if st else []
        print('VAT %-8s | %s [gross C4 %.1f%%]' % (lab, run(BASE + v)[2], run(BASE_GROSS + v)[0]))
    print('== the original recommended sets, netted (and, in brackets, gross with C4 gross: the first draft)')
    OLD = {'2.88%': (0.0, FEWER + ['17', '17b', '4', '9', '12']),
           'about 4%': (1.12, FEWER + ['17', '17h', '4', '9', '12', '13']),
           'about 5%': (2.12, FEWER + ['17', '4', '9', '12', '13', '21'])}
    for lab, (st, ids) in OLD.items():
        v = vat(st) if st else []
        hf_only = BASE_GROSS + v + sum((net(C[i], FUND.get(i)) if FUND.get(i) == 'HF' else C[i] for i in ids), [])
        print('%-9s | all netted %.1f%% | HF only netted, C4 gross %.1f%% | gross %.1f%%'
              % (lab, run(BASE + v + trims(ids))[0], run(hf_only)[0], run(BASE_GROSS + v + sum((C[i] for i in ids), []))[0]))
    print('== the menu in order, cumulative, at each ceiling (central: netted)')
    for lab, st in CEIL.items():
        v = vat(st) if st else []
        row = []
        for i, ids in steps():
            row.append('%s:%.1f' % (i, run(BASE + v + trims(ids))[0]))
        print(lab, ' '.join(row))
    NOCASH = [i for i in ORDER if i not in CASH]
    VARIANTS = {'central (every fund netted)': (ORDER, ()),
                'physicians at 1.025 at most (17b left out)': ([i for i in ORDER if i != '17b'], ()),
                'no physician trim (17h, 17b left out)': ([i for i in ORDER if i not in ('17h', '17b')], ()),
                'the health rate held, no cash benefit cut': (NOCASH, ('HF',)),
                'the health and education rates held, no cash benefit cut': (NOCASH, ('HF', 'EF')),
                'the health rate held, physicians at 1.025 at most, no cash benefit cut': ([i for i in NOCASH if i != '17b'], ('HF',)),
                'no provider-rate trim (if they overlap D2)': ([i for i in ORDER if i not in PROVIDERS], ()),
                'no provider-rate trim, the health and education rates held': ([i for i in ORDER if i not in PROVIDERS], ('HF', 'EF'))}
    SOLVED, ALL = {}, {}
    for vlab, (order, vhold) in VARIANTS.items():
        print('== the three ceilings re-solved: %s' % vlab)
        for lab, st in CEIL.items():
            v = vat(st) if st else []
            ok, (last, ids, d56, d40) = solve(st, hold=vhold, order=order)
            if order is ORDER: SOLVED[lab] = (st, ids)
            ALL[(vlab, lab)] = (ok, st, ids, vhold)
            print('%-9s | %s at step %s | FY2056 %.2f%%, FY2040 %+.1f points | trims in FY2040 $%.0fB (HF $%.0fB, EF $%.0fB) | %s'
                  % (lab, 'reaches 95%' if ok else 'SHORT', last, d56, d40, fy2040_bn(ids), fy2040_bn(ids, 'HF'), fy2040_bn(ids, 'EF'), ' '.join(ids)))
            print('          | %s' % run(base(vhold) + v + trims(ids, vhold))[2])
            if not ok:
                full = base(vhold) + v + trims(ids, vhold)
                dv = vat_to_target(full)
                print('          | added VAT step to 95%%: +%.2f points (VAT about %.2f%%) | %s' % (dv, 2.88 + st + dv, run(full + vat(dv))[2]))
                for r in NOT_RECOMMENDED + ['30']:
                    print('          | + row %-3s (not recommended): %.2f%%' % (r, run(full + trims([r]))[0]))
                for hold in (('HF',), ('EF',), ('HF', 'EF')):
                    if set(hold) <= set(vhold): continue
                    print('          | hold %-6s: %.2f%%' % ('+'.join(hold), run(base(hold) + v + trims(ids, hold))[0]))
    print('== the rate holds on each solved set: FY2056 debt and the rate a hold keeps up in FY2040')
    PP_HF = 4 * 56.0                                  # $B a point of the health contribution in FY2040, net (packages.py)
    PP_EF = RA['education']['payroll_per_point_2030_bn'] * (1 + RA['education']['payroll_growth']) ** 10
    for lab, (st, ids) in SOLVED.items():
        v = vat(st) if st else []
        hf, ef = fy2040_bn(ids, 'HF'), fy2040_bn(ids, 'EF')
        dR = S_HF * hf / PP_HF                        # the contribution's lower rate under the rule, FY2040
        dE = (1 - EF_GF) * ef / PP_EF                 # the education rate cut that keeps the fund's reserve as booked
        print('%-9s | netted %.1f%% | hold HF %.1f%% (keeps R %.2f points higher, $%.0fB) | hold EF %.1f%% (keeps EF %.2f points higher, $%.0fB) | both %.1f%%'
              % (lab, run(BASE + v + trims(ids))[0], run(base(('HF',)) + v + trims(ids, ('HF',)))[0], dR, S_HF * hf,
                 run(base(('EF',)) + v + trims(ids, ('EF',)))[0], dE, (1 - EF_GF) * ef, run(base(('HF', 'EF')) + v + trims(ids, ('HF', 'EF')))[0]))
    # The ledger's FY2040 dollars for each line the companion file R07-R17-P4-trims-accounts.csv cites
    # (models/data/budget/accounts/policy-layer.csv, $ millions)
    led = collections.defaultdict(float)
    for r in csv.DictReader(open(ROOT / 'models/data/budget/accounts/policy-layer.csv')):
        led[r['policy_id']] += float(r['FY2040'] or 0) / 1000
    print('== the ledger, FY2040 $B:', ', '.join('%s %.1f' % (k, led[k]) for k in (
        'AI-4', 'NSC-10', 'EDU-5', 'EDU-3', 'EDU-1', 'LINE-PARTICIPATION-LAB-10-PAID-ON-RAMPS', 'CAP-7', 'CAP-7S', 'SAF-10',
        'AI-1', 'NSC-8', 'AI-9', 'EDU-8', 'LAB-9', 'MOV-31', 'CLI-9', 'HLT-7', 'FAM-1', 'FAM-2', 'HLT-9', 'HLT-10',
        'LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE', 'LINE-HOUSING-EXTRA', 'SETTLEMENT-S11', 'HOU-1', 'CLI-5H',
        'SETTLEMENT-S19', 'SETTLEMENT-S09', 'INC-2B', 'G11', 'LINE-EDU-REPLACEMENT-NET-OF-EXISTING-LAW-AND-',
        'LINE-SMALLER-CAPACITY-AND-AI-AUTHORIZATIONS')))
    if NOHH:
        sys.exit(0)

    # ---- part 7: the households. As memo R07-R17-packages did for P2: the VAT step and the surtax on the household
    # model's rows (B3 and D3: FY2030-39 averages) and on the take-home view (A2: FY2040, Q1-Q4 workers). The trims'
    # own effects on families are read from the D3 rows in the memo, not modeled. New here: what a fund's rate does.
    #  * The health contribution: under the rule (netted) it steps down from FY2041, so nothing moves in FY2030-39 (B3,
    #    D3) or in FY2040 (A2's year). A2 is shown at the rate the rule reaches, R - dR: what holding R forgoes.
    #  * The education contribution: netted, its rate falls by dE from FY2036, inside the D3 decade. Its row (EDUPg)
    #    shrinks by dE / 1.65 times the FY2036-39 share of the decade's contribution. A2 does not count it.
    src = open(HERE / 'R07-R17-packages-pricing.py').read()
    part2 = src[src.index('# ---- part 2: the household tests'):src.index('for name, dv, sur, a2kw')]
    exec(part2)
    sys.path.insert(0, str(ROOT / 'models/tools/recovery-budget'))
    E = RA['education']
    def ph(yr):                                       # the contribution's phase-in, January steps (edu_fund())
        p = lambda t: min(1.0, max(0.0, (t - E['phase_start'] + 1) / E['phase_years']))
        return .75 * p(yr) + .25 * p(yr - 1) if E.get('steps_start_january') else p(yr)
    pay = {yr: ph(yr) * (1 + E['payroll_growth']) ** (yr - 2030) for yr in range(2030, 2040)}
    late = sum(pay[yr] for yr in range(2036, 2040)) / sum(pay.values())
    # The trims on the household rows (the Codex finding on #627: AI-4, LAB-9 and LAB-10 are spread by wages and adults,
    # so they reach the B3 group). Each trim's FY2030-39 dollars (its yearly share of GDP on goal_cost's GDP path, or
    # its one-time dollars) come off the household row that carries the line; a row held out entirely is zeroed.
    # Providers' prices (17, 17h, 17b) and lines with no household row (8, 24, 7, 34, 26) move no row.
    GDP = {int(r['year']): float(r['gdp_bn']) for r in RULES}
    def decade_tn(i):
        t = 0.0
        for it in C[i]:
            k, yr, a = it.split(':'); yr = int(yr); a = float(a)
            if k == 'once':
                t += -a if yr <= 2039 else 0
            else:
                t += sum(-a / 100 * GDP[x] for x in range(max(yr, 2030), 2040))
        return t / 1000
    HHROW = {'3': 'EDU', '33': 'EDU', '5': 'LAB10', '4': 'EDU3', '12': 'F2', '13': 'H9', '14': 'H9',
             '15': 'H9', '21': 'HOU2', '22': 'HOU', '23': 'HOU', '31': 'INC2D', '11': 'F1', '11b': 'F1'}
    EDUB_EDU = ('9', '10')                                   # the fund's top-ups and staff grants: EDUB's education part
    ZERO = {'1': ('E12', 'AI4a'), '2': ('NSC10',)}            # held out entirely
    HALF = {'32': 'LAB9'}                                    # the service year halved
    def row_tn(rid): return sum(float(t) for _, t in rows[rid]['parts'])
    SHORT = []
    def trim_rows(ids):
        """(row scales, replaced rows). Rows 9 and 10 come off EDUB's education part only (incidence-rows.csv: EDUB
        carries the Title I and IDEA top-ups, the teacher floor and PARA beside a child-care part). Row 20 comes off
        paid leave's benefits (F3 and LVb together) and, as the leave fund's rule passes it back through the rate,
        off its contributions (P1 and LVc, gross), less the 12.5% income-tax offset households then pay."""
        cut = collections.defaultdict(float); ch = {}; extra = {}
        for i in ids:
            if i in ZERO:
                for rid in ZERO[i]: ch[rid] = 0.0
            elif i in HALF:
                ch[HALF[i]] = 0.5
            elif i in HHROW:
                cut[HHROW[i]] += decade_tn(i)
        for rid, t in cut.items():
            ch[rid] = max(0.0, 1 - t / row_tn(rid))
        e = sum(decade_tn(i) for i in ids if i in EDUB_EDU)
        if e:
            parts = [(k, v) for k, v in rows['EDUB']['parts']]
            ed = sum(float(v) for k, v in parts if k == 'education')
            if e > ed: SHORT.append('EDUB education part %.3fT < rows 9+10 %.3fT: clamped at zero' % (ed, e))
            f = max(0.0, 1 - e / ed)
            extra['EDUB'] = dict(rows['EDUB'], parts=[(k, float(v) * (f if k == 'education' else 1)) for k, v in parts])
        if '20' in ids:
            t = decade_tn('20')
            ch['F3'] = ch['LVb'] = 1 - t / (row_tn('F3') + row_tn('LVb'))
            ch['P1'] = ch['LVc'] = 1 - t * (1 - LF_OFF) / (row_tn('P1') + row_tn('LVc'))
        return ch, extra
    import collections
    print('== households (EF: FY2036-39 carry %.0f%% of the decade\'s education contribution)' % (100 * late))
    print('ceiling | case | B3 without the trims / with them | D3 Q1..Q5 with the trims ($ a year, FY2030-39) | A2 (FY2040) | A2 at the rule\'s lower R | rows scaled')
    for lab, st in CEIL.items():
        for vlab in ('central (every fund netted)', 'the health rate held, no cash benefit cut',
                     'the health and education rates held, no cash benefit cut'):
            ok, _, ids, vhold = ALL[(vlab, lab)]
            f = (VAT0 + st) / VAT0
            dR = 0.0 if 'HF' in vhold else S_HF * fy2040_bn(ids, 'HF') / PP_HF
            dE = 0.0 if 'EF' in vhold else (1 - EF_GF) * fy2040_bn(ids, 'EF') / PP_EF
            ch = {'VATg': f, 'VATRg': f}
            if dE: ch['EDUPg'] = 1 - dE / 1.65 * late
            net0 = scaled(ch, sx(3))
            tr, ex = trim_rows(ids)
            netv = scaled(dict(ch, **tr), dict(sx(3), **ex))
            a2 = a2_with(vat=VAT0 + st, top=top0 + 95)
            a2r = a2_with(R=R0 - dR, vat=VAT0 + st, top=top0 + 95) if dR else a2
            print('%-8s | %-58s | %.2f%% / %.2f%% | %s | %.1f%% | %.1f%% (R lower by %.2f; EF by %.2f) | %s'
                  % (lab, vlab, b3(net0), b3(netv), ' '.join('%+d' % v for v in fifths(netv).values()), a2[0], a2r[0], dR, dE,
                     ' '.join('%s:%.2f' % kv for kv in sorted(tr.items())) + (' EDUB-education' if ex else '')))
    print('booked:', res['booked'])
    for m in sorted(set(SHORT)): print('note:', m)
