#!/usr/bin/env python3
"""Working FY2029 cash scenarios, not an adopted booking or an official score.

Use the existing child-benefit planning envelope, household tax model, health coverage
model, CBO spend-out data and fiscal debt_roll. Never silently rewrite their inputs.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
YEARS = range(2026, 2057)
BOOKED_HEALTH_PASSAGE = 2   # HLT-1E's booked path: R1 passed in February 2029 (health_booking.R1_PASSAGE_MONTH)
BOOKED_CHILD_PASSAGE = 2    # FAM-1E's booked path: memo 8 A on February 2029 passage (DEC-2026-12-01-01)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def household_anchor():
    sys.path.insert(0, str(ROOT / 'models/tools/household'))
    from budget import baseline
    from rules import afa_child_benefit
    from params import econ
    b = baseline(2029)
    units, law = b['units'], b['law']
    total = lambda f: sum(u['weight'] * f(u) for u in units) / 1e9
    return dict(current_credit_bn=total(lambda u: u['t_ctc_total']),
                current_nonrefundable_bn=total(lambda u: u['t_ctc_nonref']),
                current_refundable_bn=total(lambda u: u['t_actc']),
                survey_afa_gross_bn=total(lambda u: afa_child_benefit(u, law) + u['t_ctc_total']),
                cpi_2030_over2029=econ('cpiu', 2030) / econ('cpiu', 2029))


def health_anchor():
    h = module('fy29_health', 'models/tools/health-coverage/model.py')
    original = h.central(h.load_inputs())
    scale30 = h.growth_paths(original)[0][2030]
    growth = original['net_sub_2031'] / original['net_sub_2030']
    # Preserve the representative 2032 payer cells, but use 2029 restoration counts.
    # This is a backcast, not a rebuilt 2029 population baseline.
    def counts_at(year):
        i = dict(original)
        ph32 = (i['law_unins_2029'] + (i['law_unins_2034'] - i['law_unins_2029']) * (h.YEAR - 2029) / 5)
        ph_year = i['law_unins_2029'] + (i['law_unins_2034'] - i['law_unins_2029']) * (year - 2029) / 5
        i['law_mcd_unins_2034'] *= ph_year / ph32
        for key in ('credits_insured', 'mkt_insured'):
            count = max(0, i[key + '_2030'] + (i[key + '_2035'] - i[key + '_2030']) * (year - 2030) / 5)
            i[key + '_2030'] = i[key + '_2035'] = count
        return i
    i = counts_at(2029)
    base = h.build_base(i)
    def cost(p, inputs=i):
        return h.run(inputs, p, base)['federal']['net_change_bn'] * scale30 / growth
    existing_i = dict(i, credits_insured_2030=0, credits_insured_2035=0)
    existing = cost({'restore_credits': 1}, existing_i)
    credits = cost({'restore_credits': 1})
    with_medicaid = cost({'restore_credits': 1, 'restore_medicaid': 1})
    all_restore = cost({'restore': 1})
    # January 2030 uses 2030 counts; full annual spending, not the old half-strength year.
    full30_result = h.run(counts_at(2030), {'restore': 1}, base)
    full30 = full30_result['federal']['net_change_bn'] * scale30
    old30 = json.loads((ROOT / 'models/tools/health-coverage/results.json').read_text())['fy2030_39']['restore']['series'][0]['federal_bn']
    return dict(existing_aca_annual2029_bn=existing,
                new_aca_annual2029_bn=credits - existing,
                medicaid_annual2029_bn=with_medicaid - credits,
                marketplace_rules_annual2029_bn=all_restore - with_medicaid,
                total_mature2029_bn=all_restore,
                total_mature2030_bn=full30, old_calendar2030_bn=old30,
                restored2030_flow_millions={f['label']: f['millions'] for f in full30_result['flows']},
                growth_2030_over2029=growth)


def fiscal_year(year, month):
    return year + (month >= 10)


def add(stream, year, month, amount):
    fy = fiscal_year(year, month)
    stream[fy] = stream.get(fy, 0.0) + amount


def child_flows(anchor, net2030, passage=4, lag=0):
    """Impute gross monthly benefits from the BOOKED net envelope, then time the cash.

    Calibrate steady-state FY2030 gross minus TY2029 current-law credits to net2030.
    This is a planning-envelope cash decomposition, not the CPS's own benefit score.
    Pre-passage months retain their prorated current-law credit; no January backdating.
    """
    if not 2 <= passage <= 9 or not 0 <= lag <= 12 or passage + lag > 12:
        raise ValueError('passage must be February–September and first payment no later than December 2029')
    old = anchor['current_credit_bn']
    for value in (old, net2030, anchor['cpi_2030_over2029']):
        if not math.isfinite(value) or value <= 0:
            raise ValueError('finite positive child-credit anchors required')
    gross29 = (net2030 + old) / (.25 + .75 * anchor['cpi_2030_over2029'])
    cash, entitlement, arrears = {}, {}, 0.0
    first = passage + lag
    for month in range(passage, 13):
        amount = gross29 / 12
        add(entitlement, 2029, month, amount)
        if month < first:
            arrears += amount
        else:
            add(cash, 2029, month, amount + arrears)
            arrears = 0.0
    if arrears:
        add(cash, 2029 + (first - 1) // 12, (first - 1) % 12 + 1, arrears)
    replaced = (13 - passage) / 12
    # The booked annual net profile assumes a full credit offset. Correct it to the
    # partial TY2029 offset and actual late-2029 benefit cash in FY2030.
    steady29_cash_in30 = gross29 / 4
    delta = dict(cash)
    delta[2030] = cash.get(2030, 0) - steady29_cash_in30 + (1 - replaced) * old
    # Any 2029 payment delayed past September 2030 is an additional later cash flow.
    return dict(gross_annual2029_bn=gross29, cash=cash, entitlement=entitlement,
                displaced_credit_total_bn=replaced * old,
                displaced_nonrefundable_bn=replaced * anchor['current_nonrefundable_bn'],
                displaced_refundable_bn=replaced * anchor['current_refundable_bn'],
                delta_net_budget=delta)


def health_flows(anchor, passage=4, enrollment_months=6, scale=1.0):
    if not 2 <= passage <= 9 or enrollment_months < 1 or not math.isfinite(scale) or scale < 0:
        raise ValueError('positive enrollment duration and finite nonnegative scale required')
    cash = {}
    newcomers = sum(anchor[k] for k in ('new_aca_annual2029_bn', 'medicaid_annual2029_bn', 'marketplace_rules_annual2029_bn'))
    for month in range(passage, 13):
        uptake = min(1.0, (month - passage + 1) / enrollment_months)
        value = (anchor['existing_aca_annual2029_bn'] + newcomers * uptake) / 12 * scale
        add(cash, 2029, month, value)
    # First-year take-up is complete by January 2030 for the February–July cases.
    # Late passage is only priced with an uptake path that completes before 2030.
    if passage + enrollment_months - 1 > 12:
        raise ValueError('this scenario needs an explicit unfinished-2030 enrollment path')
    change30 = anchor['total_mature2030_bn'] * scale - anchor['old_calendar2030_bn']
    delta = dict(cash)
    delta[2030] = cash.get(2030, 0) + .75 * change30
    delta[2031] = .25 * change30
    return dict(cash_2029_cohort=cash, delta_net_budget=delta)


def child_delivery(passage=4):
    # Existing dossier anchors, nominal CY2030: ID reach2.5, records/admin1.5,
    # offset protection2, territories2; safe harbor1 is paid at filing.
    monthly_annual = (2.5 + 2 + 2) / 1.023
    admin_annual = 1.5 / 1.023
    delta = {}
    for month in range(passage, 13):
        add(delta, 2029, month, monthly_annual / 12)
        # FY2030 already has a FULL fiscal-year admin allocation, unlike the
        # monthly ID/protection/territory profiles. Add only new FY2029 admin.
        if month < 10:
            add(delta, 2029, month, admin_annual / 12)
    delta[2030] = delta.get(2030, 0) + (13 - passage) / 12 / 1.023
    return delta


def appropriations(ba, passage=4, repeat=1):
    if not 2 <= passage <= 9 or not math.isfinite(ba) or ba < 0 or repeat not in (1, 4):
        raise ValueError('nonnegative budget authority and one or four years required')
    with (ROOT / 'models/data/budget/spendout-discretionary-cbo.csv').open() as f:
        shares = [float(r['share']) for r in csv.DictReader(f) if r['group'] == 'nondefense']
    shares = [s / sum(shares) for s in shares]  # conserve the authority, remove 0.42% fit residual
    out = {}
    for year in range(2029, 2029 + repeat):
        # Only six months remain for an April appropriation; defer the unspent first-year share.
        fraction = (10 - passage) / 12 if year == 2029 else 1.0
        for lag, share in enumerate(shares):
            out[year + lag] = out.get(year + lag, 0) + ba * share * (fraction if lag == 0 else 1)
        out[year + 1] = out.get(year + 1, 0) + ba * shares[0] * (1 - fraction)
    return out


def combine(*paths):
    return {y: sum(p.get(y, 0.0) for p in paths) for y in YEARS}


def bridge(data, delta, fiscal):
    if any(not math.isfinite(v) for v in delta.values()):
        raise ValueError('finite primary-cost changes required')
    b = fiscal.read_baseline(ROOT / 'models/data/fiscal-baseline.csv')
    interest, debt = fiscal.debt_roll(b, delta)
    out = []
    for old in data['cases']['mixed']['rows']:
        y = old['year']
        if y < 2029:
            continue
        # Keep the existing net-outlay presentation. Gross tax-credit classification
        # is separately disclosed, not falsely presented as a newly reconciled CBO split.
        row = dict(year=y, gdp_bn=old['gdp_bn'], revenue_bn=old['revenue_bn'],
                   primary_outlays_bn=old['primary_outlays_bn'] + delta.get(y, 0),
                   interest_bn=old['interest_bn'] + interest[y],
                   debt_bn=old['debt_bn'] + debt[y], primary_change_bn=delta.get(y, 0),
                   interest_change_bn=interest[y], debt_change_bn=debt[y])
        row.update({f'booked_{k}_bn': old[f'{k}_bn'] for k in ('revenue', 'outlays', 'interest', 'deficit', 'debt')})
        row['baseline_deficit_bn'] = old['baseline_primary_outlays_bn'] + old['baseline_interest_bn'] - old['baseline_revenue_bn']
        row['baseline_debt_bn'] = old['baseline_debt_bn']
        row['outlays_bn'] = row['primary_outlays_bn'] + row['interest_bn']
        row['deficit_bn'] = row['outlays_bn'] - row['revenue_bn']
        for key in ('revenue', 'outlays', 'deficit', 'debt'):
            row[key + '_pct_gdp'] = row[key + '_bn'] / row['gdp_bn'] * 100
        out.append(row)
    return out


def build():
    fiscal = module('fy29_fiscal', 'models/tools/budget/engine/fiscal-model.py')
    b = fiscal.read_baseline(ROOT / 'models/data/fiscal-baseline.csv')
    _, amount, profile = next(c for c in fiscal.PR.COMPONENTS['FAM-1'] if c[0] == 'benefit')
    benefit = fiscal.row_path(b, amount, profile)[2030]
    hh, health = household_anchor(), health_anchor()
    data = json.loads((ROOT / 'models/data/recovery-budget.json').read_text())
    specs = [('february', 2, 0, 1, 0, 1), ('april', 4, 0, 1, 0, 1),
             ('july', 7, 0, 1, 0, 1), ('april_cash_delay', 4, 6, 1, 0, 1),
             ('april_health_high', 4, 0, 1.25, 0, 1),
             ('april_25ba', 4, 0, 1, 25, 1), ('april_50ba', 4, 0, 1, 50, 1),
             ('april_100ba', 4, 0, 1, 100, 1), ('april_50ba_four_years', 4, 0, 1, 50, 4)]
    # The February health path is BOOKED as HLT-1E (health_booking.early_restoration; fiscal-fy2029.csv, fiscal-years.csv), so the
    # recovery-budget base already carries it: each scenario adds only its health difference from that booked path.
    booked_health = health_flows(health, BOOKED_HEALTH_PASSAGE)['delta_net_budget']
    # The February child path (memo 8 A) is BOOKED too, as FAM-1E (DEC-2026-12-01-01; fiscal-fy2029.csv, fiscal-years.csv):
    # each scenario subtracts it, so its child benefit and delivery lines count only their difference from February.
    booked_child = combine(child_flows(hh, benefit, BOOKED_CHILD_PASSAGE)['delta_net_budget'], child_delivery(BOOKED_CHILD_PASSAGE))
    cases = {}
    for name, passage, lag, hs, ba, repeat in specs:
        c = child_flows(hh, benefit, passage, lag)
        h = health_flows(health, passage, scale=hs)
        h['delta_vs_booked'] = {y: h['delta_net_budget'].get(y, 0.0) - booked_health.get(y, 0.0)
                                for y in set(h['delta_net_budget']) | set(booked_health)}
        delivery = child_delivery(passage)
        app = appropriations(ba, passage, repeat)
        delta = combine(c['delta_net_budget'], h['delta_vs_booked'], delivery, app, {y: -v for y, v in booked_child.items()})
        cases[name] = dict(passage_month=passage, child_payment_delay_months=lag,
                           health_scale=hs, appropriation_ba_bn=ba, appropriation_years=repeat,
                           child=c, health=h, child_delivery=delivery, appropriation_outlays=app,
                           rows=bridge(data, delta, fiscal))
    return dict(status='working scenario estimates; the February health (HLT-1E) and child (FAM-1E) paths are booked',
                booked_health_passage_month=BOOKED_HEALTH_PASSAGE, booked_health_bn=booked_health,
                booked_child_passage_month=BOOKED_CHILD_PASSAGE, booked_child_bn={y: v for y, v in booked_child.items() if v},
                household=hh, health=health,
                booked_child_benefit_fy2030_bn=benefit, booked_child_benefit_decade_tn=amount, cases=cases)


def report(d):
    lines = ['# FY2029 cash: working estimates for immediate relief', '',
             'Role: first-year cash decomposition and whole-budget sensitivity. Status: **working scenarios**, not an official score or a completed FY2029 appropriations package. **Two pieces are now booked on February 2029 passage:** the health restoration (enhanced premium credits and the Medicaid repeal) as the general-fund row HLT-1E (`DEC-2026-11-30-01`; `health_booking.early_restoration`), and the child benefit with its delivery lines under memo 8 A as FAM-1E (`DEC-2026-12-01-01`; this tool\'s `child_flows` and `child_delivery`), both in `fiscal-fy2029.csv` and `fiscal-years.csv`. Every scenario below is measured against the plan with both booked, so each scenario shows only its difference from February and nothing is added twice. The appropriations envelopes below are generic scale checks on top of memo G32 D\'s booked placeholder (APP-29, `DEC-2026-12-01-04`). Tax rates are unchanged. Amounts are nominal $B; debt means debt held by the public.', '',
             '## What is being estimated', '',
             'The April comparison illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed. The ledger targets R1 for February 2029; April is a comparison month consistent with the older capacity cash estimate, not a decision to delay R1.', '',
             f'The child benefit uses the existing ${d["booked_child_benefit_decade_tn"]:.2f}T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.', '',
             f'Household model: current-law TY2029 credit ${d["household"]["current_credit_bn"]:.1f}B, including ${d["household"]["current_refundable_bn"]:.1f}B refundable and ${d["household"]["current_nonrefundable_bn"]:.1f}B nonrefundable. Its own annual AFA gross estimate is ${d["household"]["survey_afa_gross_bn"]:.1f}B; the macro planning envelope implies ${d["cases"]["april"]["child"]["gross_annual2029_bn"]:.1f}B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.', '',
             'Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old first-year amount; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a representative-cohort estimate, not a new population-level 2029 score. Its February path is the booked one: ' + ', '.join(f'FY{y} ${v:,.1f}B' for y, v in sorted((int(k), v) for k, v in d['booked_health_bn'].items())) + '. Other passage months and the high-cost case show only their difference from it.', '',
             '## Added primary cost relative to the currently booked plan', '', 'The booked plan now includes the February health and child paths, so the February row is zero and other months show only their timing difference.', '',
             '| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |',
             '| --- | ---: | ---: | ---: | ---: | ---: |']
    for name, case in d['cases'].items():
        by = {r['year']: r for r in case['rows']}
        lines.append('| ' + name + ' | ' + ' | '.join(f'{by[y]["primary_change_bn"]:,.1f}' for y in (2029, 2030, 2031)) + f' | {by[2056]["debt_pct_gdp"]:.2f} | {by[2056]["debt_change_bn"]:,.1f} |')
    lines += ['', '## April illustration, component changes', '', '| Component | FY2029 | FY2030 | FY2031 |', '| --- | ---: | ---: | ---: |']
    c = d['cases']['april']
    for label, path in [('Child benefit cash/profile correction', c['child']['delta_net_budget']), ('Child delivery/ID/protection/territories', c['child_delivery']), ('Health restoration, whole path', c['health']['delta_net_budget']), ('Health, difference from the booked February path', c['health']['delta_vs_booked'])]:
        lines.append('| ' + label + ' | ' + ' | '.join(f'{path.get(y, path.get(str(y), 0)):,.1f}' for y in (2029,2030,2031)) + ' |')
    lines += ['', '## Whole-budget April sensitivity', '',
              '**The added cost increases overall deficits and debt.** The component table shows the whole April health path for reference; only its difference from the booked February path enters these totals. No VAT re-solve is booked, no general-fund margin is described as a federal surplus, and no dedicated-fund reserve is counted as new federal revenue. The existing $5B surge advance is already in the base and is not added again.', '',
              'This bridge retains the source model’s net-outlay presentation for credits. The gross child-payment and displaced-credit figures above are separately disclosed; the table does not claim a fully reconciled CBO outlay/revenue split. GDP grows using the same path in both cases. Interest is calculated by the canonical fiscal engine’s debt_roll, including half-year interest on new flows.', '']
    lines += ['', '| FY | Current-law deficit | Booked deficit | Working deficit | Current-law debt | Booked debt | Working debt |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
    for r in c['rows']:
        if r['year'] in (2029,2030,2031,2040,2056):
            lines.append('| '+str(r['year'])+' | '+' | '.join(f'{r[k]:,.1f}' for k in ('baseline_deficit_bn','booked_deficit_bn','deficit_bn','baseline_debt_bn','booked_debt_bn','debt_bn'))+' |')
    lines += ['', 'Annual working case:', '', '| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |', '| --- | ---: | ---: | ---: | ---: | ---: |']
    for r in c['rows']:
        lines.append('| '+str(r['year'])+' | '+' | '.join(f'{r[k]:,.1f}' for k in ('revenue_bn','outlays_bn','interest_bn','deficit_bn','debt_bn'))+' |')
    lines += ['', '## Existing-program appropriations: choices, not adopted amounts', '',
              'The $25/$50/$100B alternatives are incremental FY2029 budget authority **above** the inherited full-year baseline, net of CR funding and overlaps with existing flagship/capacity money. No program allocation is selected. The $50B four-year alternative renews that nominal amount in FY2029–32; the others are one-time. Existing nondefense spend-out shares are normalized to conserve authority; April gets only the remaining half-year of the first-year share, with the rest deferred. This is a generic proxy: benefit administration and housing-assistance payments may spend faster than construction, so each program needs its own path before adoption.', '',
              'Next, allocate options among existing delivery/benefit administration, housing assistance and health-access programs, reconcile their current funding, and compare household delivery by the 2029 and 2030 elections. No broad-base tax increase or later benefit cut is assumed to pay for these scenarios.', '',
              '## Limits before adoption', '',
              '- The child gross/offset decomposition is a calibrated working assumption. Legal tax-year transition rules, newborn costs and the macro/micro discrepancy need reconciliation before a final booking.',
              '- Health enrollment/costs, including the booked February path, are a representative-cohort backcast, not claims-level cash. State payment lags, insurer advance-credit reconciliation and financing-restoration high cases are not fully modeled.',
              '- Capacity’s $5B remains as booked. MOV-29 cash, other enactment-effective items and a program-level full-year appropriation are not completed here; these totals remain partial.',
              '- Debt in 2056 moves above the previous target in these examples. Do not conceal this with an automatic tax-rate solve or call this a new adopted debt goal.',
              '- Unaffected trust-fund balance paths are not re-scored by this general-fund scenario. Do not present an apparent fund-reserve gain from borrowing as additional national resources.', '',
              'Reproduce: `python3 models/bookings/fy2029_cash.py`. Sources: committed household data/rules; fiscal-components.csv FAM-1/benefit; secure_floor_path.py components; health-coverage model/inputs; spendout-discretionary-cbo.csv; fiscal-baseline.csv and fiscal-model.py debt_roll; recovery-budget.json mixed. Generated JSON includes source hashes.', '']
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out-dir', type=Path)
    args = ap.parse_args()
    d = build()
    sources = ['models/bookings/fy2029_cash.py', 'models/data/recovery-budget.json', 'models/data/fiscal-baseline.csv',
               'models/tools/budget/engine/fiscal-model.py', 'models/tools/budget/engine/fiscal-profiles.py',
               'models/data/inputs/fiscal-components.csv', 'models/data/inputs/fiscal-years.csv', 'models/data/inputs/ledger-bills.csv',
               'models/data/inputs/fiscal-after.csv', 'models/data/inputs/fiscal-profiles.csv',
               'models/tools/health-coverage/model.py', 'models/tools/health-coverage/inputs.csv',
               'models/tools/health-coverage/results.json', 'models/tools/health-coverage/scenarios.csv',
               'dossiers/secure-floor/tools/secure_floor_path.py', 'models/bookings/secure_floor_booking.py',
               'models/data/budget/spendout-discretionary-cbo.csv',
               'models/bookings/health_booking.py', 'models/data/inputs/fiscal-fy2029.csv',
               'models/data/cbo/economic_economic_projections_fiscal_2026-02.csv']
    sources += ['models/tools/household/' + p for p in ('rules.py','plan-parameters.csv','tax.py','params.py','data.py','budget.py','snap2025.py')]
    sources += ['models/data/household/' + p for p in ('households.csv.gz','spm.csv.gz','units.csv.gz')]
    d['source_sha256'] = {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sources}
    out = args.out_dir or ROOT/'dossiers/foundations/fair-financing/notes'
    out.mkdir(parents=True, exist_ok=True)
    (out/'fy2029-cash-estimates.md').write_text(report(d))
    target = out/'fy2029-cash-estimates.json' if args.out_dir else ROOT/'models/data/fy2029-cash-estimates.json'
    target.write_text(json.dumps(d, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__':
    main()
