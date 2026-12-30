#!/usr/bin/env python3
"""household_reconciliation.py: every booked line against the household test (strategic review R04).

Role: R04 asks for household incidence of the adopted provisions D3 leaves out, transportation taxes and the latest
housing change first, and for every adopted line reconciled before anyone claims the household picture is complete.
This tool reads every line of the booked plan (the budget model's case `mixed`, as its committed audit file lists it,
`legacy/sources/recovery-budget-audit.csv`, with the matched dedicated receipts unpacked) and puts each one in exactly
one class:
  * D3: carried by a row of scenario Q-G (the package the gap books), and checked: the booked FY2030-39 amount against
    the D3 rows' amount;
  * OMITTED: reaches households but has no D3 row, or a D3 row whose amount differs from the booked one; this tool
    adds an analysis row for it on a stated key (or reports it as bounded where no key fits);
  * PUBLIC: public goods, agency capacity and payments to firms or governments that D3 leaves out by convention;
  * CONVENTION: scoring conventions (income and payroll tax offsets on new excises, matched gross-ups, timing rows),
    which D3's gross incidence already reflects;
  * TIMING: outside D3's FY2030-39 window (FY2029 advances; lines that start in FY2040).
It then reports D3 on scenario Q-G as published and with the added rows, by fifth, FY2030-39 average, and the added
rows' FY2040 amounts. Status: analysis, tier 2. Books nothing; changes no adopted input (`models/data/inputs/`), so
the added rows live here, not in `incidence-rows.csv`; adopting any of them into D3 is a tier-3 change for Espen.

Writes `dossiers/foundations/fair-financing/notes/household-reconciliation.md` with `--write`;
`test_household_reconciliation.py` checks it. Run after the common rebuild:
    python3 models/bookings/household_reconciliation.py [--write]
"""
import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'models/tools'), str(ROOT / 'models/tools/financing-protection')]
AUDIT = ROOT / 'legacy/sources/recovery-budget-audit.csv'
OUT = ROOT / 'dossiers/foundations/fair-financing/notes/household-reconciliation.md'
FIFTHS = ('Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'T1')
DECADE = range(2030, 2040)

# ---------------------------------------------------------------- the classes
# D3 groups: (name, side, booked lines, Q-G rows). Booked amount = the lines' revenue (cost) or outlays (benefit) over
# FY2030-39; D3 amount = the rows' ten-year amounts. Matched receipts are ledger lines inside "Matched dedicated uses".
D3_GROUPS = [
    ('Corporate taxes (25% on workers, 75% on capital)', 'cost', ['G1', 'G5', 'G7', 'C40'], ['G1', 'G5', 'G7', 'C40']),
    ('Top-end income, estate and wealth taxes', 'cost',
     ['G3', 'G9', 'G11', 'G6', 'G6D', 'H1b', 'GX', 'G10', 'C18', 'C35', 'C38', 'C39', 'C41', 'C43', 'Settlement S01: GX narrowed: no second haircut on H1b\'s folded half'],
     ['G3', 'G9', 'G11', 'G6', 'G6D', 'H1b', 'GX', 'G10', 'C18', 'C35', 'C38', 'C39', 'C41', 'C43', 'GXg']),   # G6D: the HS3-G6 re-estimate (DEC-2026-12-17-04)
    # P4's top-end measures (DEC-2026-12-06-01, -05-13, -06-14; R07-R17 stage 2 batch 6): the surtax from FY2037, its
    # third point and G11's band and tier, each with its own D3 row (settlement_booking.py write_d3)
    ('P4\'s top-end measures: the surtax from FY2037, its third point, G11\'s band and tier', 'cost',
     ['Settlement S14: An AGI surtax of 2 points above $100K/$200K (G19 B\'s step, kept in G24 B), from FY2037',
      'Settlement S23: A third point of the AGI surtax above $100K/$200K, from FY2037',
      'Settlement S24: G11 mark-to-market extended to the $10-50M band and the $50M-$1B tier, from FY2031'],
     ['SURg', 'SUR3g', 'G11Tg']),
    ('IRS enforcement (G8)', 'cost', ['G8', 'IRS yield allowance with smaller capacity budget', 'G8P'], ['G8', 'IRSa']),
    ('Health streams and investment-income taxes', 'cost',
     ['HS1', 'HS2', 'HS3', 'HS3L', 'HS4', 'H1a', 'HI H1a and Part A HLT-6 share',
      'Settlement S04: Stack cap C1: the wealth tax capped at 100% of a 6% return with the income taxes'],
     ['HS1', 'HS2g', 'HS3', 'HS3L', 'HS4', 'H1a']),   # HS3L: the HS3-G6 re-estimate (DEC-2026-12-17-04)
    ('Social Security: SS-1 and the high-base package (taxes)', 'cost',
     ['SS actual 2031 start, high-base package and SS-7.01 fallback'], ['O1', 'O2', 'SSF']),
    ('Social Security: benefit changes (SS-3, SS-4)', 'benefit',
     ['SS actual 2031 start, high-base package and SS-7.01 fallback'], ['F5']),
    ('Paid leave contributions (FAM-3)', 'cost', ['Paid leave actual contributions and benefits'], ['P1', 'LVc']),
    ('Paid leave benefits (FAM-3)', 'benefit', ['Paid leave actual contributions and benefits'], ['F3', 'LVb']),
    ('Education fund contribution (EDU-9B; booked net of its 12.5% offset, D3 gross)', 'cost',
     ['EDU replacement, net of existing-law and old agenda'], ['EDUPg'], 1 / 0.875, 'rev'),
    ('Education fund benefits beyond the chosen rows', 'benefit', ['EDU replacement, net of existing-law and old agenda'], ['EDUB']),
    ('New indexed income contribution above $100K/$200K', 'cost', ['New indexed income contributions'], ['ICH']),
    ('Single plan: health contributions and the fold-in', 'cost',
     ['HCU', 'HEC', 'HEX', 'HCW', 'HCA', 'HCP', 'HCH', 'Settlement S02: HCA re-derived at $70B in FY2040',
      'Settlement S03: HCU\'s avoidance allowance by tier: 10% on the base rate, 20% on the surcharge',
      'Settlement S06: The health contribution\'s base rate R raised from 2.25% from 2035',
      'Settlement S18: The health contribution\'s exemption moved to 200%-300% of poverty (D3)'],
     ['HCUg', 'HCUwg', 'HEC', 'HEX', 'HCW', 'HCAg', 'HCP', 'HCH', '-HXMg']),
    ('Single plan: end of the employer exclusion (HX)', 'cost', ['HX'], ['H7x']),
    ('Single plan: what households and employers stop paying, and the credit (HLT-7)', 'benefit',
     ['HLT-7', 'Settlement S19: The worker transition credit extended to working Medicare enrollees (narrow C2)'],
     ['H7h', 'H7w', 'H7c', 'H7cm'], None, 'out'),
    ('Long-term care (HLT-9)', 'benefit', ['HLT-9'], ['H9']),
    ('Health restoration (HLT-1, HLT-1E)', 'benefit', ['HLT-1', 'HLT-1E'], ['H1']),
    ('Medicare upgrades (HLT-2), net of Part B', 'benefit', ['HLT-2'], ['H2', '-PB']),
    ('Medicaid bridge (HLT-4)', 'benefit', ['HLT-4'], ['H4']),
    ('Medicare Advantage capture (HLT-6): enrollees\' lost extras (30% of the saving)', 'cost', ['HLT-6'], ['MA'], -0.3, 'out'),
    ('Child benefit (FAM-1, FAM-1E)', 'benefit', ['FAM-1', 'FAM-1E'], ['F1']),
    # C5 (R07-R17 stage 2 batch 3; Codex on #649): S20's indexed benefits on their recipients' keys, beside the VAT gross
    ("The VAT's price step on indexed benefits (S20)", 'benefit',
     ["Settlement S20: The VAT's price step: outlays indexed to prices (Social Security, other indexed mandatory spending, the plan's CPI rows) rise once by the 2.88% rate"], ['VATPs', 'VATPi', 'VATPn', 'VATPc']),
    ('Child care and pre-K (FAM-2)', 'benefit', ['FAM-2'], ['F2']),
    ('Secure floor (INC-1 to INC-5)', 'benefit', ['INC-1', 'INC-2', 'INC-2B', 'INC-3', 'INC-4', 'INC-5'],
     ['INC1', 'INC2', 'INC2D', 'INC3', 'INC4', 'INC5']),
    # The B3 guard (DEC-2026-12-08-05; R07-R17 stage 2 batch 10): booked by fiscal year (FY2035-39 pay tax years
    # 2034-38), D3 by tax year (2034-39), so D3 runs a year ahead of the booked line (b3_guard_booking.py)
    ('INC-1\'s upper tier, the B3 guard (INC-1U)', 'benefit', ['INC-1U'], ['INC1U']),
    ('Education (EDU-1, -3, -4, -5)', 'benefit', ['EDU-1', 'EDU-3', 'EDU-4', 'EDU-5'], ['EDU', 'EDU3', 'EDU4']),
    ('Scholarship credit repealed (EDU-7)', 'cost', ['EDU-7'], ['EDU7'], -1.0, 'out'),
    ('Housing (HOU-1)', 'benefit', ['HOU-1'], ['HOU']),
    ('Clean-energy credits, household share (30% of CLI-1)', 'benefit', ['CLI-1', 'Settlement S17: PH-3: the clean-energy credits (CLI-1) held at their FY2037 level in FY2038-39'],
     ['E1h', 'PH3'], 0.3, 'out'),
    ('Work: apprenticeships, service, UI, wage insurance', 'benefit', ['LAB-8', 'LAB-9', 'LAB-11', 'LAB-18'],
     ['LAB8', 'LAB9', 'LAB11', 'LAB18']),
    ('AI and work transition support (AI-4)', 'benefit', ['AI-4'], ['E12']),
    ('Low-income energy: retrofits and bill protection (CLI-5W, CLI-5L)', 'benefit', ['CLI-5W', 'CLI-5L'], ['CLIW', 'CLIL']),
    ('Carbon, border, methane and process fees (matched)', 'cost', ['C1', 'C2', 'C3', 'C1P', 'CB1'],
     ['C1', 'C2', 'C3', 'C1P', 'CB1']),
    ('Moving America: fuel steps and per-mile charge (matched)', 'cost', ['MR1', 'MR2'], ['MR']),
    ('Moving America: truck, rail and aviation charges (matched)', 'cost', ['MR4', 'MR5'], ['MRc']),
    ('Safe Everywhere revenue title (matched)', 'cost', ['PS1'], ['PS1']),
]
# The minimum wage in D3 (DEC-2026-12-01-13): the raise kept after taxes and benefits, and who pays the gross raise
MW_ROWS = ('MW', 'MWc')
E_DEC = 'DEC-2026-12-01-09'


def fiscal_context():
    """The whole federal budget's FY2040 headline as booked (models/data/whole-federal-budget.csv, written by the common
    rebuild): (deficit $T, deficit % of GDP, public debt % of GDP). The notes quote it so it never goes stale."""
    with (ROOT / 'models/data/whole-federal-budget.csv').open(newline='') as f:
        r = next(x for x in csv.DictReader(f) if x['year'] == '2040' and x['scenario'] == 'booked_plan')
    return float(r['deficit_bn']) / 1000, float(r['deficit_pct_gdp']), float(r['debt_public_pct_gdp'])


def fiscal_line(lead='Fiscal context first: the booked plan runs'):
    t, p, debt = fiscal_context()
    return ('%s an overall federal deficit of about $%.2fT (%.2f%% of GDP) in FY2040 and public debt of %.1f%% of GDP '
            'that year ([whole federal budget](whole-federal-budget.md)).' % (lead, t, p, debt))


def added_paths(R, D):
    """Each added row's FY2030-39 path ($B a year): its booked lines' years where the audit has them, the fallback's own
    path, the leave fund's split, and flat where it has none."""
    yr = {}
    with AUDIT.open(newline='') as f:
        for r in csv.DictReader(f):
            if r['case'] == 'mixed' and int(r['year']) in DECADE:
                d = yr.setdefault(r['line'], {})
                d[int(r['year'])] = (float(r['revenue_change_bn']), float(r['primary_outlay_change_bn']))
    prof = D.profiles()
    out = {}
    for a in R['added']:
        side = a['side']
        if a['id'] == 'SSF':
            path = {y: R['fallback'][y] for y in DECADE}
        elif a['id'] in ('LVc', 'LVb'):
            rid, k = ('P1', 0) if a['id'] == 'LVc' else ('F3', 1)
            pr = prof.get(rid, prof['flat'])
            path = {y: R['leave_by_year'][y][k] - 900.0 * pr[y - 2030] for y in DECADE}
        elif a['id'] == 'AI4a':
            path = {y: a['dec'] / 200.0 * yr['AI-4'].get(y, (0, 0))[1] for y in DECADE}
        elif a['id'] == 'PH3':
            path = {y: 0.3 * yr[a['lines'][0]].get(y, (0, 0))[1] for y in DECADE}
        elif a['lines'] and all(ln in yr for ln in a['lines']):
            k = 0 if side == 'cost' else 1
            path = {y: sum(yr[ln].get(y, (0, 0))[k] for ln in a['lines']) for y in DECADE}
            if a['id'] == 'CROP':
                path = {y: -sum(yr[ln].get(y, (0, 0))[1] for ln in a['lines']) for y in DECADE}
        else:
            path = {y: a['dec'] / 10 for y in DECADE}
        out[a['id']] = path
    return out


def min_wage_rows(D):
    """The minimum wage's two D3 rows: MW, the raise kept after taxes and benefits, on its own measured key, and MWc,
    the gross raise as a cost, 75% in prices and 25% out of profits. FY2030-39 amounts on D3's household count ($T),
    their year paths ($B), and MW's key."""
    import min_wage_household as MWH
    import health_financing as HF
    X = HF.keys()[4]
    scale = D.HH / X['n29']
    E = MWH.estimate()
    kept = {y: scale * sum(e['w'] * e['gross'][y] * e['keep'] for e in E.values()) / 1e9 for y in DECADE}
    gross = {y: scale * sum(e['w'] * e['gross'][y] for e in E.values()) / 1e9 for y in DECADE}
    v = {}
    for e in E.values():
        v[e['hh']] = v.get(e['hh'], 0.0) + e['gross'][2035] * e['keep']
    H = X['B']['households']
    tot = sum(h['weight'] * v.get(h['hh'], 0.0) for h in H)
    sh = [round(100 * sum(h['weight'] * v.get(h['hh'], 0.0) for h in H if h['g5'] == q) / tot, 4) for q in range(1, 5)]
    sh.append(round(100 - sum(sh), 4))
    t1 = round(100 * sum(h['weight'] * v.get(h['hh'], 0.0) for h in H if h['top1']) / tot, 4)
    return dict(kept=kept, gross=gross, key=(sh, t1), MW=sum(kept.values()) / 1000, MWc=sum(gross.values()) / 1000)


def mw_totals():
    import min_wage_household as MWH
    return MWH.totals()


def state_tax_key(B):
    """S05's key: state income taxes paid (positive amounts), measured on the CPS households."""
    H = B['households']
    v = lambda h: max(h['state_tax'], 0.0)   # noqa: E731
    tot = sum(h['weight'] * v(h) for h in H)
    sh = [round(100 * sum(h['weight'] * v(h) for h in H if h['g5'] == q) / tot, 4) for q in range(1, 5)]
    sh.append(round(100 - sum(sh), 4))
    return sh, round(100 * sum(h['weight'] * v(h) for h in H if h['top1']) / tot, 4)


def write_d3(R):
    """The E standard (DEC-2026-12-01-09) and the minimum wage (DEC-2026-12-01-13) in D3's inputs: each added row and
    MW and MWc as rows of incidence-rows.csv in scenario Q-G, on their own FY2030-39 profiles, with the keys state_tax
    and min_wage. A tier-3 change (models/data/inputs/)."""
    import settlement_booking as SB
    INPUTS = ROOT / 'models/data/inputs'
    D = R['D']
    paths = added_paths(R, D)
    new = []
    for a in R['added']:
        p = paths[a['id']]
        lines = a['lines'] if isinstance(a['lines'], list) else [a['lines']]
        basis = ('the E standard (%s): household_reconciliation.py, the booked case\'s FY2030-39 amount%s; %s; scenario Q-G'
                 % (E_DEC, (' (' + '; '.join(x for x in lines if x) + ')') if any(lines) else '', a['note']))
        SB._put_line(INPUTS / 'incidence-rows.csv', a['id'], SB._csv_line(
            ['option', a['id'], a['label'], a['side'], '%.4f' % (a['dec'] / 1000), a['key'], '', basis]), col=1)
        top = max(abs(v) for v in p.values()) or 1.0
        lv = [p[y] / top for y in DECADE]
        if sum(lv) == 0:
            lv = [1.0] * 10
        SB._put_line(INPUTS / 'incidence-phase-in.csv', a['id'], SB._csv_line(
            [a['id'], 'norm', ''] + ['%.4g' % x for x in lv] + ['the E standard: the row\'s booked FY2030-39 path (household_reconciliation.py write_d3)']))
        new.append(a['id'])
    sh, t1 = state_tax_key(R['hh'].B)
    SB._put_line(INPUTS / 'incidence-keys.csv', 'state_tax', SB._csv_line(
        ['state_tax'] + ['%.4f' % x for x in sh] + ['%g' % t1, "S05's key under the E standard: state income taxes paid (positive amounts), measured on the 2029 CPS households (household_reconciliation.py state_tax_key())"]))
    m = min_wage_rows(D)
    SB._put_line(INPUTS / 'incidence-keys.csv', 'min_wage', SB._csv_line(
        ['min_wage'] + ['%.4f' % x for x in m['key'][0]] + ['%g' % m['key'][1], "The minimum wage's raise kept after taxes and benefits (LAB-4, DEC-2026-12-01-13), an estimate on the 2029 CPS workers with imputed hours (min_wage_household.py)"]))
    for rid, side, label, parts, path in (
            ('MW', 'benefit', 'Minimum wage (LAB-4.01, 4.02): the raise kept after taxes and benefit phase-outs, an estimate (hours imputed, held fixed)', 'min_wage', m['kept']),
            ('MWc', 'cost', 'Minimum wage (LAB-4): the gross raise, paid 75% in prices and 25% out of profits (a working assumption leaning toward prices)', 'consumption 0.75*x; capital 0.25*x', m['gross'])):
        SB._put_line(INPUTS / 'incidence-rows.csv', rid, SB._csv_line(
            ['option', rid, label, side, '%.4f' % (sum(path.values()) / 1000), parts, '',
             'DEC-2026-12-01-13: min_wage_household.py on the 2029 CPS workers, FY2030-39, D3\'s household count; an estimate, not booked in the budget; scenario Q-G']), col=1)
        top = max(path.values()) or 1.0
        SB._put_line(INPUTS / 'incidence-phase-in.csv', rid, SB._csv_line(
            [rid, 'norm', ''] + ['%.4g' % (path[y] / top) for y in DECADE] + ['LAB-4\'s steps from January 2030 on the fiscal-year blend (min_wage_household.py)']))
        new.append(rid)
    fn = INPUTS / 'scenarios.json'
    sc = json.loads(fn.read_text())
    q = next(x for x in sc['incidence'] if x['id'] == 'Q-G')
    for rid in new:
        if rid not in q['options']:
            q['options'].append(rid)
    fn.write_text(json.dumps(sc, indent=1, ensure_ascii=False) + '\n')
    return new


# Climate Dividend and transition share: their money is the matched carbon receipts' use; D3 has them as E2d and E2t.
MATCHED_USES_IN_D3 = ['E2d', 'E2t']

# OMITTED: analysis rows added here. (id, label, side, key, decade $B or None for computed, booked line(s), note)
ADDED = [
    ('SSF', 'SS-7.01 fallback: 1 point of combined payroll from 2037, phased in over ten years (memo 6 C)', 'cost',
     'wages_cap', None, None, 'Booked inside the Social Security line; no D3 row. Broad: every worker below the wage base'),
    ('LVc', 'Paid leave: contributions as booked (gross of their 12.5% income-tax offset), above D3\'s P1', 'cost',
     'wages_cap', None, 'Paid leave actual contributions and benefits',
     'D3\'s P1 is the ledger\'s $0.9T; the leave fund books more. The audit line is net of the offset; households pay '
     'the gross charge, as for EDUPg'),
    ('LVb', 'Paid leave: benefits as booked (without the fund\'s administration), above D3\'s F3', 'benefit',
     'leave_benefit', None, 'Paid leave actual contributions and benefits',
     'D3\'s F3 is the ledger\'s $0.9T; the leave fund pays more. The audit line includes administration, left out here'),
    ('HOU2', 'Housing stage 2 (HOU-4D.01), as booked', 'benefit', 'housing', None, 'housing_extra',
     'The latest housing change: no D3 row, as booked or capped'),
    ('HOU2c', 'Housing stage 2 capped, not a right (settlement S11)', 'benefit', 'housing', None,
     'Settlement S11: Housing stage 2 (HOU-4D.01) a capped program, not a right, shaped on enrollment', 'Negative: fewer awards'),
    ('LTCs', 'The states\' long-term care payment at 90% (S05): the state relief D3\'s H9 implies, returned', 'benefit',
     'state_tax', None, ['Settlement S05: The states\' long-term care payment at 90% (HLT-9.09)',
                         'Settlement S22: Holdout states: federal long-term care for residents outside Medicaid, with '
                         'no state payment (5% of the payment at 90%)'],
     'H9 is the federal net cost of HLT-9, which nets the states\' payment at 50%: the other half of their former '
     'spending was relief to state budgets. S05 returns it to the Treasury, less the 10% the states keep '
     '(DEC-2026-12-04-09) and less the holdout states\' part, S22, which is not returned (DEC-2026-12-04-12). Care does not change; state budgets '
     'lose the relief, so it is keyed on state income taxes paid (CPS, measured)'),
    ('PH3', 'Clean-energy credits held in FY2038-39 (PH-3, S17): the household 30%', 'benefit', 'hh_clean', None,
     'Settlement S17: PH-3: the clean-energy credits (CLI-1) held at their FY2037 level in FY2038-39',
     'E1h is 30% of CLI-1 before the hold'),
    ('IRSa', 'IRS enforcement as booked: the yield allowance and the hiring lag', 'cost', 'enforcement', None,
     ['IRS yield allowance with smaller capacity budget', 'G8P'], 'D3\'s G8 is the ledger\'s $0.4T before them'),
    ('AI4a', 'AI-4 as booked after the capacity trim (held out, P4 row 1; 60% kept before R07-R17 stage 2 batch 7)', 'benefit', 'workers_ai', None, None,
     'D3\'s E12 is the ledger\'s $0.2T; held out until designed (DEC-2026-12-06-02 row 1), so nothing is kept ($0.12T before batch 7)'),
    ('CES', 'Clean electricity standard\'s capped payments (C3A), passed to electricity users', 'cost', 'energy', None,
     'C3A', 'Gross; its income-tax offset (CXA) is a scoring convention'),
    ('MR3', 'Zero-emission truck excise at 4%, with the EV fee ended after FY2030 (MR3, matched; net a cut)', 'cost',
     'consumption', None, 'MR3', 'In the matched transportation receipts; no D3 row'),
    ('LKE', 'Like-kind exchanges ended (S10)', 'cost', 'capital', None,
     'Settlement S10: Like-kind exchanges ended beyond the booked $500K cap', 'Owners of real property'),
    ('CROP', 'Crop insurance reform (S09): smaller subsidies to farm operators', 'cost', 'capital', None,
     'Settlement S09: Crop insurance reform (REV-SC3)', 'Farm operators; on capital as a proxy'),
    ('FEES', 'H-1B and merger-filing fees (IF1, MF1, matched)', 'cost', 'capital', None, ['IF1', 'MF1'],
     'Paid by employers and merging firms; on capital as a proxy'),
    ('LAB10', 'Paid on-ramps (LAB-10, participation)', 'benefit', 'workers_ai', None,
     'participation (LAB-10, paid on-ramps)', 'As the budget model\'s own distribution keys it'),
    ('HLT10', 'Care wage floor in the plan\'s rates (HLT-10): pay to care workers', 'benefit', 'snap_earn', None,
     'HLT-10', 'Low-paid workers; on SNAP\'s earned-income key as a proxy for low earners'),
    ('NSC10', 'Veterans health and capacity (NSC-10)', 'benefit', 'medicare', None, 'NSC-10',
     'Veterans; on the Medicare key as an older-household proxy'),
    ('CLI11', 'Transition guarantee for workers and places (CLI-11)', 'benefit', 'workers_ai', None, ['CLI-11', 'CLI-11R1'],
     'Displaced workers; small; with its 2029 cohort from R1 (CLI-11R1, DEC-2026-12-22-06)'),
    # the December 22 climate answers (climate_r1_booking.py): the bill credit's first winter and 25C a year early
    ('CLI5H1', "The bill credit's first winter, 2029-30, in R1 (CLI-5H1)", 'benefit', 'low_income_energy', None, 'CLI-5H1',
     'FY2030 only (DEC-2026-12-22-03): SNAP, SSI, LIHEAP and FDPIR households, on the low-income energy key CLIL uses'),
    ('CLI1HC', 'The home efficiency and heat-pump credit for tax year 2029 (CLI-1HC)', 'benefit', 'hh_clean', None, 'CLI-1HC',
     'FY2030 only (DEC-2026-12-22-19): on the household clean-credit key E1h uses'),
]
# OMITTED, bounded rather than keyed: (line, note)
BOUNDED = [
    ('CLI-5', 'Thriving Economy add-ons: transmission and manufacturing credits to firms, plus LIHEAP, weatherization '
              'and water help. The household part is not split out in the ledger; if a quarter of it reaches low-income '
              'households it is about $68B over FY2030-39, about +$230 a Q1 household a year.'),
    ('SS residual', 'The booked Social Security line exceeds D3\'s O1 and O2 (and the fallback) over FY2030-39: tax on '
                    'former premiums (HX-SS) and the integrated solve\'s other parts. Not distributed here; it sits '
                    'mostly above the wage base and with former premiums.'),
    ('RST-TANF', 'TANF\'s block grant restored to its FY2024 real funding (DEC-2026-12-01-18): cash help, work supports and '
                 'case management through states, to low-income families with children. $43.6B over FY2030-39. Not '
                 'distributed here: no TANF key yet; nearly all of it reaches Q1-Q2 households.'),
    ('RST-HS', 'Head Start restored to its FY2024 real funding (DEC-2026-12-01-18): a service to low-income children, '
               '$7.5B over FY2030-39; no key.'),
    ('RST-LIHEAP', 'LIHEAP\'s block grant restored to its FY2024 real funding (DEC-2026-12-01-18): $2.7B over FY2030-39; '
                   'the low_income_energy key would carry it; left out as the other restorations are.'),
    ('RST-SSBG', 'The Social Services Block Grant restored to its FY2024 real funding (DEC-2026-12-01-18): services through '
                 'states, $3.4B over FY2030-39; no key.'),
    # The education booking (stage I step I-4): the student-aid rows reach households, but D3 has no student key yet
    ('EDU-5.02', 'Pell\'s discretionary maximum kept whole (EDU-5.02): CBO\'s February 2026 baseline shortfall, $90.3B '
                 'over FY2030-39, to Pell recipients (nearly 60% with incomes of $30,000 or less); no student key.'),
    ('EDU-5.04', 'Free community college, last-dollar (EDU-5.04, DEC-2026-12-16-03): the federal 75% of the tuition left '
                 'after grant aid, $59.8B over FY2030-39, to students at public two-year colleges whose grants do not cover '
                 'tuition and their families; no student key.'),
    ('EDU-5.05', 'The $500 credit for dependent students aged 19-23 (EDU-5.05): about $2B a year to families in the '
                 'child credit\'s income range, mostly Q3-Q5; no key for student dependents.'),
    ('EDU-5.06', 'Workforce Pell\'s looser earnings test (EDU-5.06): $4.1B over FY2030-39 to short-program students; '
                 'no student key.'),
    ('IMM-1', 'Immigration: status, the registry and legal routes. Agency and court spending; the legalized '
              'households\' gains in pay and benefits are not modeled (`results.md` section 8, Limits).'),
]
PUBLIC = ['HLT-8', 'HLT-11', 'EDU-8', 'CLI-3', 'CLI-7', 'CLI-7N', 'CLI-7K', 'CLI-7C', 'CLI-9', 'CLI-10', 'CLI-10G',
          'CLI-13A', 'CLI-13F', 'CLI-4R', 'LAB-1', 'LAB-3', 'LAB-4.09', 'LAB-5', 'AI-1', 'AI-9', 'DEM-1', 'DEM-3',
          'DEM-11', 'DEM-16', 'DEM-17', 'DEM-17.02', 'CRT-P1', 'CRT-20.01', 'CAP-7', 'CAP-8', 'CAP-7S', 'CAP-7P', 'APP-29',
          # R07-R17 stage 2 batch 5: state enforcement partners, line-worker training, permitting staff, HUD and RD capacity
          'LAB-7P', 'LAB-8L', 'CLI-14P', 'HOU-ADM',
          # the education booking (stage I step I-4): the department's transition and the evaluation set-aside
          'EDU-6', 'EDU-10.03',
          # the program stances' restores (DEC-2026-12-19-01, -03): research and civil works, public goods with no household key
          'RST-NIH', 'RST-NSF', 'RST-CORPS',
          # the Corps' expansion, option C (DEC-2026-12-20-02): permit staff and civil works, public goods with no household key
          'XP-CORPS-REG', 'XP-CORPS-BLD',
          # the consultation staff permits wait on (DEC-2026-12-21-04): federal reviewers, public goods with no household key
          'XP-ESA-CONSULT', 'XP-NMFS-PERMIT',
          # the December 22 climate answers: the R1 power credits (to builders, as CLI-9 and CLI-10) and HHS's LIHEAP office
          'CLI-1R1', 'CLI-5HA',
          'NSC-8', 'SAF-10', 'MOV-29', 'MOV-30', 'MOV-31', 'DEV-P permanent development programs',
          'Smaller capacity and AI authorizations', 'SSA OASDI capacity reclassification',
          'Settlement S08: Defense restructured, 5% below the flat-real path by FY2033',
          'Settlement S07: Defense flat in real terms from FY2037 (NSC-1A, extended after FY2039)']
CONVENTION = ['CX', 'CXP', 'CXA', 'MR6', 'IF1T', 'LAB-11T', 'LAB-18T', 'IMM-EV', 'LAB-2P', 'CLI-2O', 'SMI administration premiums',
              'Matched dedicated uses (gross presentation proxy)',
              # C5 (R07-R17 stage 2 batch 3): the VAT's 25% offset going away is a scoring convention; D3 already counts the VAT gross
              "Settlement S21: The VAT's price step: the 25% income and payroll offset S15 is net of goes away when prices rise"]
TIMING = ['2029 delivery advance from 2030 surge', 'FY2029 line: HLT-1E (fiscal-fy2029.csv)',
          # R22's tier-3 booking (DEC-2026-12-01-01 to -04): FY2029 cash outside the window, and G31P, the first-year timing of
          # taxes D3 already counts at their full-year amounts
          'FY2029 line: FAM-1E (fiscal-fy2029.csv)', 'FY2029 line: APP-29 (fiscal-fy2029.csv)',
          'FY2029 line: G31P (fiscal-fy2029.csv, receipts)', 'G31P', 'C1T', 'CLI-5H',
          # R07-R17 stage 2 batch 5: FY2029 cash outside the window
          'FY2029 line: HLT-4 (fiscal-fy2029.csv)', 'FY2029 line: DEM-11 (fiscal-fy2029.csv)',
          'FY2029 line: LAB-8L (fiscal-fy2029.csv)', 'FY2029 line: CLI-14P (fiscal-fy2029.csv)',
          # the December 22 climate answers: FY2029 cash outside the window
          'FY2029 line: LAB-8 (fiscal-fy2029.csv)',   # memo 14, choice 3 (DEC-2026-12-29-10): the first intake a year sooner
          'FY2029 line: CLI-11R1 (fiscal-fy2029.csv)', 'FY2029 line: CLI-5HA (fiscal-fy2029.csv)',
          'Settlement S12: The SALT-workaround fix (outside screen; G19 B\'s step, kept in G24 B), from FY2037',
          'Settlement S13: Limits on itemized deductions beyond C39 (G19 B\'s step, kept in G24 B), from FY2037',
          'Settlement S15: A broad VAT at 2.88% from FY2035 (two-year phase-in), net of the income and payroll offset',
          'Settlement S16: The VAT rebate, $150 an adult a point (2040 dollars), phased out over $60-80K / $120-160K of A']
# The last four are in D3 (OUTg, DEDg, VATg, VATRg) with their own FY2030-39 profiles; they are checked as a group:
G24_GROUP = ('G24 B\'s sources in the window (S12, S13, S15 gross, S16)', ['OUTg', 'DEDg', 'VATg', 'VATRg'])
MATCHED = ['C1', 'C2', 'C3', 'C1P', 'CB1', 'PS1', 'MF1', 'IF1', 'MR1', 'MR2', 'MR3', 'MR4', 'MR5']


def booked():
    """{line: dict(rev, out, rev40, out40)}: FY2030-39 sums and FY2040, case mixed, $B."""
    out = {}
    with AUDIT.open(newline='') as f:
        for r in csv.DictReader(f):
            if r['case'] != 'mixed':
                continue
            y = int(r['year'])
            d = out.setdefault(r['line'], dict(rev=0.0, out=0.0, rev40=0.0, out40=0.0))
            if y in DECADE:
                d['rev'] += float(r['revenue_change_bn'])
                d['out'] += float(r['primary_outlay_change_bn'])
            if y == 2040:
                d['rev40'] += float(r['revenue_change_bn'])
                d['out40'] += float(r['primary_outlay_change_bn'])
    return out


def matched_receipts():
    """The matched dedicated receipts by ledger ID, FY2030-39 $B (the ledger's ten-year midpoints)."""
    led = json.loads((ROOT / 'build/ledger.json').read_text())
    rev = {r['id']: r for r in led['revenue']}
    return {k: 1000 * rev[k]['mid'] for k in MATCHED}


def register_state_tax(D, B):
    """S05's key, for this analysis only: state income taxes paid (positive amounts; refundable state credits are not
    a payment), measured on the CPS households, as shares by fifth and the top 1%'s."""
    if 'state_tax' in D.K:
        return
    H = B['households']
    v = lambda h: max(h['state_tax'], 0.0)   # noqa: E731
    tot = sum(h['weight'] * v(h) for h in H)
    sh = [100 * sum(h['weight'] * v(h) for h in H if h['g5'] == q) / tot for q in range(1, 6)]
    t1 = 100 * sum(h['weight'] * v(h) for h in H if h['top1']) / tot
    D.K['state_tax'] = (sh, t1)


def leave_split(M, u, B):
    """The paid-leave audit line split as households see it, FY2030-39 $B: contributions gross of the income-tax
    offset (the line is net: receipts x (1 - offset)), and benefits without the fund's administration (the line is
    benefits plus administration), each year's split from the leave fund itself (`model.leave_fund`)."""
    A = M.A['leave']
    rows = {r['year']: r for r in M.leave_fund(u, A['cap_points'], A['take_up'])['rows']}
    gross = ben = 0.0
    yr = {}
    with AUDIT.open(newline='') as f:
        for r in csv.DictReader(f):
            if r['case'] == 'mixed' and r['line'] == 'Paid leave actual contributions and benefits':
                yr[int(r['year'])] = (float(r['revenue_change_bn']), float(r['primary_outlay_change_bn']))
    by = {}
    for y in DECADE:
        rev, out = yr.get(y, (0.0, 0.0))
        lv = rows[y]
        tot = lv['benefits'] + lv['administration']
        g, bn_ = rev / (1 - A['income_tax_offset_fraction']), out * (lv['benefits'] / tot if tot else 0.0)
        gross += g
        ben += bn_
        by[y] = (g, bn_)
    return dict(gross=gross, benefits=ben, by_year=by, admin=B['Paid leave actual contributions and benefits']['out'] - ben)


def recovery_model():
    spec = importlib.util.spec_from_file_location('rb_model', ROOT / 'models/tools/recovery-budget/model.py')
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    return M


def build():
    import packages as K
    import health_financing as HF
    import provisions as P
    hh = K.Household()
    D = hh.D
    register_state_tax(D, hh.B)
    name = next(n for n in D.SCEN if n.startswith('Q-G'))
    opts, drop = D.SCEN[name][0], (D.SCEN[name][1] if len(D.SCEN[name]) > 1 else ())
    rows = {rid: (side, amt, parts, label) for rid, label, side, amt, parts, basis in D.ROWS if rid not in drop}
    for o in opts:
        if o != 'DEC':
            side, amt, parts, label = D.OPTIONS[o]
            rows[o] = (side, amt, parts, label)
    B = booked()
    mr = matched_receipts()
    for k, v in mr.items():
        B[k] = dict(rev=v, out=0.0, rev40=None, out40=0.0)

    def line_amt(ln, side):
        d = B[ln]
        return d['rev'] if side == 'cost' else d['out']

    def row_amt(rid):
        neg = rid.startswith('-')
        if rid.lstrip('-') not in rows:       # an E row not yet in Q-G (before `--write-d3`)
            return 0.0
        side, amt, _, _ = rows[rid.lstrip('-')]
        return (-1 if neg else 1) * 1000 * amt

    M = recovery_model()
    f, b, m, u = M.load()
    leave = leave_split(M, u, B)
    # D3 groups
    groups = []
    used = set()
    for gdef in D3_GROUPS:
        name_, side, lines, rids = gdef[:4]
        factor, basis = (gdef[4], gdef[5]) if len(gdef) > 4 else (1.0, 'rev' if side == 'cost' else 'out')
        b = None if factor is None else factor * sum(B[ln][basis] for ln in lines)
        d3 = sum(row_amt(r) for r in rids)
        if name_ == 'Paid leave contributions (FAM-3)':
            b = leave['gross']
        elif name_ == 'Paid leave benefits (FAM-3)':
            b = leave['benefits']
        groups.append(dict(name=name_, side=side, booked=b, d3=d3, lines=lines, rows=rids))
        used.update(lines)
    g24 = sum(row_amt(r) for r in G24_GROUP[1])

    # added rows: decade and FY2040 amounts ($B)
    fallback = {y: M.ss_fallback(y) / 100 * u.payroll(y) for y in list(DECADE) + [2040, 2046]}
    added = []
    for aid, label, side, key, amt, lines, note in ADDED:
        lines_ = [lines] if isinstance(lines, str) else (lines or [])
        if aid == 'SSF':
            dec, y40 = sum(fallback[y] for y in DECADE), fallback[2040]
        elif aid == 'LVc':
            dec, y40 = leave['gross'] - row_amt('P1'), None
        elif aid == 'LVb':
            dec, y40 = leave['benefits'] - row_amt('F3'), None
        elif aid == 'AI4a':        # the adopted capacity trim (recovery-adoption.json; fiscal-model CAPACITY_TRIMS)
            kept = json.loads((ROOT / 'models/data/inputs/recovery-adoption.json').read_text())['spending']['ai_transition_tn'] / 0.2
            dec, y40 = (kept - 1) * B['AI-4']['out'], (kept - 1) * B['AI-4']['out40']
            lines_ = ['AI-4']
        elif aid == 'PH3':
            dec, y40 = 0.3 * B[lines_[0]]['out'], 0.3 * B[lines_[0]]['out40']
        else:
            sgn = 1.0
            # a line held to zero (R07-R17 stage 2 batch 7: NSC-10, P4 row 2) has no booked amount: its row is zero
            Z = dict(rev=0.0, out=0.0, rev40=0.0, out40=0.0)
            dec = sum((B.get(ln, Z)['rev'] if side == 'cost' else B.get(ln, Z)['out']) for ln in lines_)
            y40v = [(B.get(ln, Z)['rev40'] if side == 'cost' else B.get(ln, Z)['out40']) for ln in lines_]
            y40 = None if any(v is None for v in y40v) else sum(y40v)
            if aid in ('CROP',):          # a cut in outlays is a cost to the farm operators
                dec, y40 = -sum(B[ln]['out'] for ln in lines_), -sum(B[ln]['out40'] for ln in lines_)
        added.append(dict(id=aid, label=label, side=side, key=key, dec=dec, y40=y40, note=note, lines=lines_,
                          in_d3=aid in opts))
        if aid not in ('LVc', 'LVb', 'AI4a', 'SSF', 'PH3'):
            used.update(lines_)

    # classification of every line
    def among(ln, names):
        return any(ln == x or (len(x) > 60 and ln.startswith(x)) for x in names)

    cls = {}
    for ln in B:
        if ln in used:
            cls[ln] = 'D3' if any(ln in g['lines'] for g in groups) else 'OMITTED'
        elif among(ln, PUBLIC):
            cls[ln] = 'PUBLIC'
        elif among(ln, CONVENTION):
            cls[ln] = 'CONVENTION'
        elif among(ln, TIMING):
            cls[ln] = 'TIMING'
        elif ln in [x for x, _ in BOUNDED]:
            cls[ln] = 'OMITTED (bounded)'
        else:
            cls[ln] = None
    for g in groups:                       # lines carried by D3 that also have an added amount correction
        for ln in g['lines']:
            cls[ln] = 'D3'
    for a in added:                        # lines the E standard's rows now carry in Q-G (DEC-2026-12-01-09)
        if a['in_d3']:
            for ln in a['lines']:
                if ln in cls and cls[ln] == 'OMITTED':
                    cls[ln] = 'D3'

    # D3 by fifth, FY2030-39 average: published, and with the added rows
    base = D.run(opts, drop)[0]
    pub = {g: base[g]['net'] for g in FIFTHS}
    delta = {g: 0.0 for g in FIFTHS}
    per_row = {}
    for a in added:
        a['in_d3'] = a['id'] in opts           # carried by a Q-G row since the E standard (DEC-2026-12-01-09)
        tn = a['dec'] / 1000 * (1 if a['side'] == 'benefit' else -1)
        dist = D.dist([(a['key'], tn)])
        per_row[a['id']] = {g: D.per_hh(dist[g], g) for g in FIFTHS}
        for g in FIFTHS:
            delta[g] += 0.0 if a['in_d3'] else per_row[a['id']][g]
    # the rows E added to Q-G, by fifth (part of `pub`), and the minimum wage's rows (DEC-2026-12-01-13)
    e_rows = {g: sum(per_row[a['id']][g] for a in added if a['in_d3']) for g in FIFTHS}
    mw = {}
    for rid in MW_ROWS:
        if rid in opts:
            side, amt, parts, _ = D.OPTIONS[rid]
            dist = D.dist(parts)
            mw[rid] = {g: (1 if side == 'benefit' else -1) * D.per_hh(dist[g], g) for g in FIFTHS}
    # FY2040 amounts a household, for the added rows with an FY2040 figure
    hh2040 = HF.keys()[1]
    y40 = {}
    for a in added:
        if a['y40'] is None:
            continue
        sh = D.dist([(a['key'], 1.0)])
        sgn = 1 if a['side'] == 'benefit' else -1
        y40[a['id']] = {g: sgn * a['y40'] * 1e9 * sh[g] / (hh2040 * (0.01 if g == 'T1' else 0.2)) for g in FIFTHS}
    transport = {}
    for rid in ('MR', 'MRc'):
        dist = D.dist(rows[rid][2])
        transport[rid] = {g: -D.per_hh(dist[g], g) for g in FIFTHS}
    transport['MR3'] = per_row['MR3']
    return dict(B=B, cls=cls, groups=groups, g24=g24, added=added, pub=pub, delta=delta, per_row=per_row, y40=y40,
                e_rows=e_rows, mw=mw, D=D, opts=opts, leave=leave, hh=hh, mwt=mw_totals(),
                leave_admin=leave['admin'], leave_by_year=leave['by_year'],
                transport=transport,
                rows=rows, keys=sorted({a['key'] for a in added}), fallback=fallback)


# ---------------------------------------------------------------- the note
def money(v, plus=True):
    if v is None:
        return '—'
    s = format(round(abs(v)), ',')
    return ('+' if v >= 0 and plus else ('−' if v < 0 else '')) + '$' + s


def bn(v):
    return '—' if v is None else ('%s%s' % ('−' if v < 0 else '', format(round(abs(v), 1), ',.1f')))


def markdown(d):
    B, cls = d['B'], d['cls']
    n = {}
    for ln, c in cls.items():
        n[c] = n.get(c, 0) + 1
    L = ['# Every booked line against the household test (R04)', '',
         'Generated by `models/bookings/household_reconciliation.py --write` after the common rebuild. Role: strategic '
         'review R04, the reconciliation of every line of the booked plan to D3, the household test. Status: analysis. '
         'Since the E standard (`DEC-2026-12-01-09`: every booked household charge and benefit is counted) the rows R04 '
         'added for what D3 left out are D3 rows of scenario Q-G, written by `--write-d3` (a tier-3 input change), with the '
         'minimum wage beside them (`DEC-2026-12-01-13`); this note checks every booked line against them.', '',
         fiscal_line() + ' D3 measures who pays and who gains among households; it is not a measure of the '
         'budget\'s balance.', '',
         '**Sources.** The booked plan is the budget model\'s case `mixed`, every line of its committed audit '
         '(`legacy/sources/recovery-budget-audit.csv`), with "Matched dedicated uses" unpacked into its %d dedicated '
         'receipts (the ledger\'s ten-year amounts). D3 is scenario Q-G on the household model\'s measured keys '
         '(`models/tools/household/results.md` section 5): the 2029 CPS households (survey data aged to 2029), the '
         'model\'s FY2034-35 household count, FY2030-39 averages, nominal dollars.' % len(MATCHED), '',
         '## 1. Every line, classed', '',
         '%d booked lines: %s.' % (len(cls), ', '.join('%d %s' % (v, k) for k, v in sorted(n.items(), key=lambda x: -x[1]))), '',
         '- **D3**: a Q-G row carries it (part 2 checks the amounts).',
         '- **OMITTED**: it reaches households but D3 has no row for it, or a row at a different amount (none left '
         'keyed since the E standard; part 3 lists the rows that now carry them).',
         '- **PUBLIC**: public services and goods, agency capacity, payments to firms, states or other governments, '
         'and defense: D3 leaves these out by convention (`results.md` section 8, Limits).',
         '- **CONVENTION**: scoring conventions and presentation lines: the 24.4-25% income and payroll tax offsets on '
         'new excises and fees (D3 distributes the gross charge, which already includes them), the matched gross-up, '
         'timing rows.',
         '- **TIMING**: outside D3\'s FY2030-39 window (the FY2029 advance, and lines starting in FY2040); G24 B\'s '
         'four sources are listed here because their audit lines start inside the window only in part; D3 carries them '
         'as OUTg, DEDg, VATg and VATRg (part 2).', '',
         '| Line | Class | FY2030-39 revenue | FY2030-39 outlays | FY2040 revenue | FY2040 outlays |',
         '| --- | --- | --- | --- | --- | --- |']
    order = {'OMITTED': 0, 'OMITTED (bounded)': 1, 'D3': 2, 'TIMING': 3, 'CONVENTION': 4, 'PUBLIC': 5}
    for ln in sorted(B, key=lambda x: (order.get(cls[x], 9), x)):
        v = B[ln]
        L.append('| %s | %s | %s | %s | %s | %s |' % (ln.replace('|', '/'), cls[ln], bn(v['rev']), bn(v['out']),
                                                      bn(v['rev40']), bn(v['out40'])))
    L += ['', '## 2. Lines D3 carries: booked amount against the D3 rows (FY2030-39, $B)', '',
          '| Group | Side | Booked | D3 rows | D3 / booked | D3 rows |', '| --- | --- | --- | --- | --- | --- |']
    for g in d['groups']:
        r = g['d3'] / g['booked'] if g['booked'] else None
        flag = ' (not comparable)' if g['booked'] is None else ('' if r is None or abs(r - 1) <= 0.05 else ' **check**')
        L.append('| %s | %s | %s | %s | %s%s | %s |' % (g['name'], g['side'], bn(g['booked']), bn(g['d3']),
                                                       '—' if r is None else '%.2f' % r, flag, ', '.join(g['rows'])))
    L.append('| %s | mixed | (audit starts FY2035-40) | %s | — | %s |' % (G24_GROUP[0], bn(d['g24']), ', '.join(G24_GROUP[1])))
    L += ['', 'Where D3 / booked is off by more than 5%:', '',
          '- **Social Security taxes:** the booked line also carries tax on former premiums (HX-SS) and the integrated '
          'solve\'s other parts; D3 has O1, O2 and the SS-7.01 fallback (SSF).',
          '- **Paid leave:** D3\'s P1 and F3 are the ledger\'s $0.9T; LVc and LVb carry the rest of what the leave fund '
          'books. The booked amounts here are the contributions gross of their 12.5%% income-tax offset and the '
          'benefits without the fund\'s administration ($%.0fB over FY2030-39).' % d['leave_admin'],
          '- **IRS enforcement:** G8 is before the yield allowance and the hiring lag; IRSa carries them.',
          '- **Single plan (HLT-7):** not comparable by construction. The booked line is the plan\'s federal outlay '
          '(%s over the decade); D3 counts what households and employers stop paying and the credit. Its household '
          'record is health\'s take-home test, not this row.' % bn(B['HLT-7']['out']),
          '- **HLT-2** is booked net; D3 counts it gross with the Part B premium as a cost (H2 less PB).',
          '- **Clean-energy credits:** E1h is 30% of CLI-1 before PH-3\'s FY2038-39 hold; PH3 carries the hold.', '',
          '## 3. What D3 used to leave out, now carried under the E standard (FY2030-39)', '',
          '| E row (D3 id) | Side | FY2030-39 $B | FY2040 $B | Key | Why |', '| --- | --- | --- | --- | --- | --- |']
    for a in d['added']:
        L.append('| %s (`%s`) | %s | %s | %s | `%s` | %s |' % (a['label'], a['id'], a['side'], bn(a['dec']), bn(a['y40']), a['key'], a['note']))
    L += ['', 'Bounded, not keyed:', '']
    L += ['- **%s:** %s' % (k, t) for k, t in BOUNDED]
    mwr = d['mw']
    mwsum = {g: sum(v[g] for v in mwr.values()) for g in FIFTHS}
    before = {g: d['pub'][g] - d['e_rows'][g] - mwsum[g] for g in FIFTHS}
    L += ['', '### D3 on scenario Q-G, before and with the E rows and the minimum wage ($ a household a year, FY2030-39 average)', '',
          '| | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% |', '| --- | --- | --- | --- | --- | --- | --- |',
          '| Q-G without them | ' + ' | '.join(money(before[g]) for g in FIFTHS) + ' |',
          '| The E rows | ' + ' | '.join(money(d['e_rows'][g]) for g in FIFTHS) + ' |',
          '| The minimum wage (MW less MWc) | ' + ' | '.join(money(mwsum[g]) for g in FIFTHS) + ' |',
          '| **Q-G as booked now** | ' + ' | '.join('**%s**' % money(d['pub'][g] + d['delta'][g]) for g in FIFTHS) + ' |', '',
          '| E row, $ a household a year (FY2030-39) | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% |', '| --- | --- | --- | --- | --- | --- | --- |']
    for a in d['added']:
        L.append('| %s | ' % a['id'] + ' | '.join(money(d['per_row'][a['id']][g]) for g in FIFTHS) + ' |')
    m = d['mwt']
    L += ['', '### The minimum wage (LAB-4), an estimate (`DEC-2026-12-01-13`)', '',
          'Who gains and who pays for LAB-4.01\'s steps ($9.50 in January 2030 to $17.00 in January 2035) and LAB-4.02\'s '
          'indexing, on the 2029 CPS workers. **Method (labelled):** hourly pay is imputed for each head and spouse with '
          'wages as 2025 earnings over usual weekly hours times weeks worked (CPS ASEC HRSWK and WKSWORK, added to the '
          'extract for this purpose), read as $7.25 where the imputed rate is lower; aged with CBO\'s average wage; hours '
          'held fixed (no job loss, no spillover above the floor); states\' own floors are in the recorded pay. The raise '
          'is counted net of the 2029 income tax and earned income credit (INC-1\'s childless credit where it applies; no '
          'child-credit phase-in, which FAM-1 ends), the 7.65%% payroll tax, SNAP\'s 16.5%% reduction on earnings after '
          'INC-2.02, assisted rent at 30%% of income and the health contribution with the booked exemption. The gross '
          'raise is paid 75%% in prices and 25%% out of profits: a working assumption, not sourced, and a deliberate lean '
          'toward prices, which puts more of the cost on the lower and middle fifths than CBO does (CBO finds the losses '
          'mostly at the top, in business income, EV-WRK-450); on CBO\'s pattern the bottom four fifths would do '
          'somewhat better. It books nothing in the budget.', '',
          '| | FY2030 | FY2032 | FY2035 | FY2039 | FY2040 |', '| --- | --- | --- | --- | --- | --- |',
          '| Gross raise, $B (2029 weights) | ' + ' | '.join('%.1f' % m['gross'][y] for y in (2030, 2032, 2035, 2039, 2040)) + ' |',
          '| Kept after taxes and benefits, $B | ' + ' | '.join('%.1f' % m['kept'][y] for y in (2030, 2032, 2035, 2039, 2040)) + ' |',
          '| Share kept | ' + ' | '.join('%.0f%%' % (100 * m['kept'][y] / m['gross'][y]) for y in (2030, 2032, 2035, 2039, 2040)) + ' |',
          '| Tax units with a raise, millions | ' + ' | '.join('%.1f' % m['units_m'][y] for y in (2030, 2032, 2035, 2039, 2040)) + ' |', '',
          '| $ a household a year (FY2030-39) | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% |', '| --- | --- | --- | --- | --- | --- | --- |']
    for rid, lab in (('MW', 'MW: the raise kept'), ('MWc', 'MWc: the gross raise, in prices and profits')):
        if rid in mwr:
            L.append('| %s | ' % lab + ' | '.join(money(mwr[rid][g]) for g in FIFTHS) + ' |')
    L += ['', '**Check against `dossiers/work/7-validation.md` part 1B.** Its families keep 48-98%% of a raise to the floor '
          'at full time (more than all of it at half time, where the earned income credit still phases in), and Dube\'s '
          'average across families is about 66%% (EV-WRK-066). The estimate here keeps %.0f%% on average in FY2035: '
          'within part 1B\'s range and above Dube\'s average, because it leaves out state taxes, the VAT rebate\'s '
          'phase-out and copays, and because most workers reached are not in the earned income credit\'s phase-out. '
          'The size is uncertain: imputed hourly pay from annual earnings has reporting error that pushes rates down, '
          'which raises the estimate; the work dossier\'s own working figure for the floor\'s added wage bill, about $34B '
          'for employers under 50 in 2030-35 on a 30%% share (about $113B in all), is below this estimate\'s $%.0fB '
          'for FY2030-35.' % (100 * m['kept'][2035] / m['gross'][2035], sum(m['gross'][y] for y in range(2030, 2036))), '']
    L += ['', '### FY2040: the E rows that run past the window ($ a household, FY2040 households)', '',
          '| Added row | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- |']
    for aid, v in d['y40'].items():
        L.append('| %s | ' % aid + ' | '.join(money(v[g]) for g in FIFTHS[:5]) + ' |')
    fb, pub, rec = d['fallback'], d['pub'], {g: d['pub'][g] + d['delta'][g] for g in FIFTHS}
    tr = d['transport']
    L += ['', '### Transportation taxes in D3 ($ a household a year, FY2030-39 average; − = a cost)', '',
          '| Row | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- |']
    for rid, lab in (('MR', 'MR: fuel steps and per-mile charge (typed gasoline key)'),
                     ('MRc', 'MRc: truck, rail and aviation charges (consumption key)'), ('MR3', 'MR3 (added)')):
        L.append('| %s | ' % lab + ' | '.join(money(tr[rid][g]) for g in FIFTHS[:5]) + ' |')
    L += ['', '## 4. What it means', '',
          '- **Every fifth below the top comes out ahead over FY2030-39** with every booked line counted: Q1 %s, '
          'Q2 %s, Q3 %s, Q4 %s a household a year (without the E rows and the minimum wage: %s, %s, %s, %s).' % (
              money(rec['Q1']), money(rec['Q2']), money(rec['Q3']), money(rec['Q4']), money(before['Q1']),
              money(before['Q2']), money(before['Q3']), money(before['Q4'])),
          '- **The SS-7.01 fallback is the E row reaching the middle most broadly**, a payroll rate booked from 2037: '
          '$%.0fB over FY2030-39 and $%.0fB in FY2040 (%s a Q4 household), rising to a full point of payroll, about '
          '$%.0fB, in FY2046. D3 and the take-home test now count it.' % (
              sum(fb[y] for y in DECADE), fb[2040], money(d['y40']['SSF']['Q4']), fb[2046]),
          '- **The states\' long-term care payment (S05) is the largest E row.** Care does not change: '
          'S05 changes who pays. But D3\'s H9 is HLT-9\'s federal net cost, which nets the states\' payment at 50%%, so '
          'it implies relief to state budgets on the other half; S05 returns that to the Treasury. Keyed on state '
          'income taxes paid (the reading D3 now takes: the states raise the payment from their own taxpayers): %s a Q1 '
          'household and %s a Q4 household a year over FY2030-39 (%s and %s in FY2040). Read as a change of payer only, '
          'with no household effect at all, the row would be zero and the fifths that much higher.' % (money(d['per_row']['LTCs']['Q1']), money(d['per_row']['LTCs']['Q4']),
                                          money(d['y40']['LTCs']['Q1']), money(d['y40']['LTCs']['Q4'])),
          '- **Housing stage 2, the latest housing change, nets to %s a Q1 household a year over FY2030-39** (%s in '
          'FY2040) after the S11 cap; D3 now carries it (HOU2, HOU2c).' % (
              money(d['per_row']['HOU2']['Q1'] + d['per_row']['HOU2c']['Q1']), money(d['y40']['HOU2']['Q1'] + d['y40']['HOU2c']['Q1'])),
          '- **Transportation taxes were already carried** in D3 (MR and MRc, about %s a Q4 household a year), on the '
          'typed gasoline and consumption keys; only the zero-emission truck excise with the EV fee\'s end (MR3, net a '
          'small cut) was missing. The transportation dossier\'s "fairness test once the household model carries fuel '
          'taxes" therefore passes at the level of fifths. The CPS has no fuel spending, so the spread within a fifth '
          '(rural drivers, long commutes, people without cars) is R06\'s work.' % money(tr['MR']['Q4'] + tr['MRc']['Q4']),
          '- **The keys stay as typed where the CPS cannot measure them** (gasoline, energy, consumption, leave '
          'benefits, child care, education): `models/tools/household/keys.csv` says which.', '',
          '## 5. Assumptions (labelled)', '',
          '- The E rows use existing D3 keys, except S05 on state income taxes paid (`state_tax`, measured on the CPS); '
          'three are proxies (crop insurance and the two fees on capital, the care wage floor on SNAP\'s '
          'earned-income key, veterans health on the Medicare key).',
          '- D3\'s own H9 key puts the state-relief part on today\'s Medicaid long-term care users; LTCs takes it back '
          'on state income taxes paid, so the two rows together read S05 as a cost to the states\' taxpayers.',
          '- Amounts are the booked case\'s FY2030-39 sums; each E row has its own year profile, its booked years '
          '(`incidence-phase-in.csv`).',
          '- The SS-7.01 fallback is the budget model\'s own path (`recovery-budget/model.py` `ss_fallback`, 1 point '
          'of combined payroll from 2037 over ten years), on the capped-wage key; both halves fall on workers, as D3 '
          'treats payroll taxes.',
          '- PUBLIC and CONVENTION lines are not households\' cash; services such as transit, agency capacity and '
          'defense have value that D3 does not count, on either side.', '']
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--write-d3', action='store_true', help='write the E rows and the minimum wage into D3 (tier 3)')
    a = ap.parse_args()
    if a.write_d3:
        print('wrote D3 rows:', write_d3(build()))
        return
    md = markdown(build())
    if a.write:
        OUT.write_text(md)
        print('wrote', OUT.relative_to(ROOT))
    else:
        print(md)


if __name__ == '__main__':
    main()
