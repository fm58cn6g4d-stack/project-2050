#!/usr/bin/env python3
"""Report the whole federal budget from the booked recovery output; never rescore it.

Role: reporting layer for the strategic review's R01, with a what-if beside the booked debt path (Social Security and
the health fund each only breaking even: how much their surpluses lower public debt). Status: working, reporting only.
Positive deficit means borrowing; positive primary balance means a pre-interest surplus.
The agenda's incremental general-fund margin is a separate reconciliation.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
METRICS = ('revenue', 'primary_spending', 'primary_balance', 'interest',
           'total_spending', 'deficit', 'debt_public')
HEADERS = ('Revenue', 'Primary spending', 'Primary balance (+ surplus)', 'Net interest',
           'Total spending', 'Deficit (+ borrowing)', 'Public debt')


def close(a, b, label):
    if not math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-6):
        raise ValueError(f'{label}: {a} != {b}')


def checked(values, label):
    if any(not isinstance(v, (int, float)) or not math.isfinite(v) for v in values.values()):
        raise ValueError(f'{label}: missing, nonnumeric or nonfinite budget value')
    if values['gdp'] <= 0:
        raise ValueError(f'{label}: GDP must be positive')
    close(values['total_spending'], values['primary_spending'] + values['interest'], label+' spending')
    close(values['deficit'], values['total_spending'] - values['revenue'], label+' deficit')
    close(values['primary_balance'], values['revenue'] - values['primary_spending'], label+' primary balance')
    return values


def build_rows(data):
    """One current-law, plan and signed change row for every FY2029–2056."""
    rows = []
    raw = data['cases']['mixed']['rows']
    by = {r['year']: r for r in raw}
    if len(by) != len(raw):
        raise ValueError('duplicate fiscal year in booked case')
    for year in range(2029, 2057):
        r = by[year]
        b = data['baseline'][str(year)]
        close(r['gdp_bn'], b['gdp'], f'FY{year} common GDP denominator')
        baseline = checked(dict(gdp=b['gdp'], revenue=b['rev'],
            primary_spending=b['out']-b['interest'], primary_balance=b['rev']-b['out']+b['interest'],
            interest=b['interest'], total_spending=b['out'], deficit=b['base_deficit'],
            debt_public=b['base_debt']), f'FY{year} current law')
        plan = checked(dict(gdp=r['gdp_bn'], revenue=r['revenue_bn'],
            primary_spending=r['primary_outlays_bn'], primary_balance=r['revenue_bn']-r['primary_outlays_bn'],
            interest=r['interest_bn'], total_spending=r['outlays_bn'], deficit=r['deficit_bn'],
            debt_public=r['debt_bn']), f'FY{year} plan')
        close(plan['revenue']-baseline['revenue'], r['revenue_change_bn'], f'FY{year} revenue change')
        close(plan['primary_spending']-baseline['primary_spending'], r['primary_outlay_change_bn'], f'FY{year} primary spending change')
        change = dict(gdp=plan['gdp'], **{k: plan[k]-baseline[k] for k in METRICS})
        checked(change, f'FY{year} change')
        for scenario, v in [('current_law', baseline), ('booked_plan', plan), ('plan_minus_current_law', change)]:
            row = dict(year=year, scenario=scenario, gdp_bn=v['gdp'])
            row.update({k+'_bn': v[k] for k in METRICS})
            row.update({k+'_pct_gdp': 100*v[k]/v['gdp'] for k in METRICS})
            rows.append(row)
    return rows


def borrowing_bridge(data, rows=None):
    """Reconcile the primary margin once to the deficit and public-debt change.

    Other primary effects are an explicitly labeled reconciliation residual,
    not a new independent estimate of each fund's cash balance.
    """
    rows = build_rows(data) if rows is None else rows
    by = {(r['year'], r['scenario']): r for r in rows}
    raw = {r['year']: r for r in data['cases']['mixed']['rows']}
    bridge = []
    for year in range(2029, 2057):
        b, p = by[year, 'current_law'], by[year, 'booked_plan']
        r = raw[year]
        primary_change = p['primary_spending_bn'] - b['primary_spending_bn'] - p['revenue_bn'] + b['revenue_bn']
        close(primary_change, r['program_primary_bn'], f'FY{year} primary-change source')
        gf = r['agenda_gf_primary_bn']
        other = primary_change - gf
        interest_change = p['interest_bn'] - b['interest_bn']
        reconciled = b['deficit_bn'] + gf + other + interest_change
        close(reconciled, p['deficit_bn'], f'FY{year} borrowing bridge (margin counted once)')
        close(p['interest_bn'] - p['primary_balance_bn'], reconciled, f'FY{year} interest less primary balance')
        previous_baseline = data['baseline'][str(year-1)]['base_debt']
        stock_flow = b['debt_public_bn'] - previous_baseline - b['deficit_bn']
        debt_change = p['debt_public_bn'] - raw[year-1]['debt_bn']
        close(debt_change, reconciled + stock_flow, f'FY{year} public debt stock-flow bridge')
        bridge.append(dict(year=year, current_law_deficit_bn=b['deficit_bn'],
            gf_primary_change_bn=gf, other_primary_residual_bn=other,
            interest_change_bn=interest_change, plan_deficit_bn=reconciled,
            plan_primary_balance_bn=p['primary_balance_bn'], plan_interest_bn=p['interest_bn'],
            baseline_stock_flow_adjustment_bn=stock_flow, plan_public_debt_change_bn=debt_change))
    return bridge


FUND_LABELS = {'social_security': 'Social Security (OASDI)', 'health_fund': 'Health fund'}
TWO_WAYS_YEARS = (2029, 2030, 2031, 2035, 2040, 2045, 2050, 2056)


def fund_balances(data):
    """Each dedicated fund's own yearly balance before interest, $B, positive = surplus.

    Read from the booked output, not rescored. Social Security: the plan's income rate
    less its cost rate times taxable payroll, which is backed out of the fund's own
    trust fund ratio (reserve at the start of the year over the year's cost) and put on
    the plan's economy with the row's macro translation. The health fund: the yearly
    change in its reserve, which is its sources less its spending plus the general
    fund's transfer; and, as a second reading (`health_fund_own`), its own sources less its
    spending, without the general fund's transfer, from its first year. Interest credited
    to a fund is a transfer inside the government and is left out.
    """
    m = data['cases']['mixed']
    ss = {r['year']: r for r in m['ss']['rows']}
    rows = {r['year']: r for r in m['rows']}
    out, started = {}, False
    for year in range(2029, 2057):
        s, start = ss[year], ss[year-1]['reserve']
        if start <= 0 or s['tfr'] <= 0 or s['cost'] <= 0:
            raise ValueError(f'FY{year} Social Security: payroll cannot be backed out of a nonpositive reserve or cost')
        payroll = start / (s['tfr']/100 * s['cost']/100)          # the fund model's own units
        native = (s['income'] - s['cost'])/100 * payroll
        implied_rate = (s['reserve'] - start - native) / (start + native/2)
        if not 0 <= implied_rate < 0.1:
            raise ValueError(f'FY{year} Social Security: reserve path does not reconcile (implied interest {implied_rate:.3f})')
        r = rows[year]
        hf_change = r['health_fund_reserve_bn'] - rows[year-1].get('health_fund_reserve_bn', 0.0)
        if r['health_fund_reserve_bn']:   # before the fund's first year its lines are not kept as a reserve
            close(hf_change, r['health_fund_sources_bn'] - r['health_fund_spending_bn'] + r['health_fund_gf_transfer_bn'],
                  f'FY{year} health fund reserve change')
        started = started or bool(r['health_fund_reserve_bn'])
        own = r['health_fund_sources_bn'] - r['health_fund_spending_bn'] if started else 0.0
        out[year] = dict(social_security=native * r['macro_translation'], health_fund=hf_change, health_fund_own=own)
    return out


def debt_two_ways(data):
    """Public debt as booked, and as it would be if each dedicated fund only broke even.

    "Breaks even" sets aside what each fund adds to its own reserve from the plan's
    surpluses, so that money does not lower borrowing for everything else. A fund's
    later shortfall first uses up its own set-aside; shortfalls with nothing set aside
    (Social Security's FY2029-30 draw on the reserve it holds under current law) stay as
    booked. The extra debt carries the booked path's own average interest rate. The health
    fund is read two ways: its reserve's growth (the general fund's transfer included, the
    `funds_break_even_*` columns) and its own surpluses only (`own_surpluses_*`). Report
    only: no booked figure moves.
    """
    raw = {r['year']: r for r in data['cases']['mixed']['rows']}
    balances = fund_balances(data)

    def roll(hf_key):
        stock = {'social_security': 0.0, 'health_fund': 0.0}
        extra, res = 0.0, {}
        for year in range(2029, 2057):
            r, prev = raw[year], raw[year-1]
            rate = r['interest_bn'] / prev['debt_bn']
            set_aside = {}
            for k, src in (('social_security', 'social_security'), ('health_fund', hf_key)):
                new = max(0.0, stock[k] + balances[year][src])
                set_aside[k], stock[k] = new - stock[k], new
            extra_interest = extra * rate
            flow = sum(set_aside.values())
            extra += extra_interest + flow
            res[year] = dict(set_aside=dict(set_aside), stock=dict(stock), extra=extra, extra_interest=extra_interest,
                             deficit=r['deficit_bn'] + flow + extra_interest, debt=r['debt_bn'] + extra)
        return res

    main, own = roll('health_fund'), roll('health_fund_own')
    out = []
    for year in range(2029, 2057):
        r, a, o = raw[year], main[year], own[year]
        row = dict(year=year, gdp_bn=r['gdp_bn'],
                   booked_deficit_bn=r['deficit_bn'], booked_debt_public_bn=r['debt_bn'],
                   booked_debt_pct_gdp=100*r['debt_bn']/r['gdp_bn'])
        for k in FUND_LABELS:
            row[k+'_balance_bn'] = balances[year][k]
            row[k+'_set_aside_bn'] = a['set_aside'][k]
            row[k+'_set_aside_stock_bn'] = a['stock'][k]
        row.update(extra_interest_bn=a['extra_interest'], extra_debt_bn=a['extra'],
                   funds_break_even_deficit_bn=a['deficit'], funds_break_even_deficit_pct_gdp=100*a['deficit']/r['gdp_bn'],
                   funds_break_even_debt_bn=a['debt'], funds_break_even_debt_pct_gdp=100*a['debt']/r['gdp_bn'],
                   health_fund_own_balance_bn=balances[year]['health_fund_own'],
                   health_fund_own_set_aside_stock_bn=o['stock']['health_fund'],
                   own_surpluses_debt_bn=o['debt'], own_surpluses_debt_pct_gdp=100*o['debt']/r['gdp_bn'])
        out.append(row)
    return out


def two_ways_markdown(two):
    by = {r['year']: r for r in two}
    a, z = by[2040], by[2056]
    L = ['## What if the trust funds only broke even: how much their surpluses lower public debt', '',
         f'**The plan’s debt path is the booked one: {a["booked_debt_pct_gdp"]:.1f}% of GDP in FY2040 and '
         f'{z["booked_debt_pct_gdp"]:.1f}% in FY2056.** It counts Social Security’s and the health fund’s surpluses as '
         'invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.', '',
         'This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses '
         'lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be '
         f'{a["funds_break_even_debt_pct_gdp"]:.1f}% of GDP in FY2040 and {z["funds_break_even_debt_pct_gdp"]:.1f}% in FY2056. '
         'The difference is the part of the debt path the trust funds’ surpluses carry.', '',
         'The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; '
         'counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is '
         f'{a["own_surpluses_debt_pct_gdp"]:.1f}% of GDP in FY2040 and {z["own_surpluses_debt_pct_gdp"]:.1f}% in FY2056. '
         'Both readings are in the table and the CSV.', '',
         '- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. '
         'Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.',
         '- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). '
         'A later draw first uses up what it set aside earlier.',
         '- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).',
         '- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. '
         'This is a reporting view: no booked figure moves.', '',
         '| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |',
         '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for y in TWO_WAYS_YEARS:
        r = by[y]
        L.append(f'| {y} | {r["booked_debt_pct_gdp"]:.1f} | {r["social_security_balance_bn"]:,.1f} | {r["health_fund_balance_bn"]:,.1f} | '
                 f'{r["social_security_set_aside_stock_bn"]+r["health_fund_set_aside_stock_bn"]:,.1f} | {r["extra_debt_bn"]:,.1f} | '
                 f'{r["funds_break_even_debt_pct_gdp"]:.1f} | {r["funds_break_even_deficit_pct_gdp"]:.2f} | {r["own_surpluses_debt_pct_gdp"]:.1f} |')
    L += ['', 'A positive balance is a surplus. Every year is in `models/data/whole-federal-debt-two-ways.csv`.', '']
    return L


def markdown(data, rows, source_hash):
    by = {(r['year'], r['scenario']): r for r in rows}
    a, b = by[2040, 'booked_plan'], by[2040, 'current_law']
    margin = -next(r['agenda_gf_primary_bn'] for r in data['cases']['mixed']['rows'] if r['year']==2040)
    overall = 'deficit' if a['deficit_bn'] >= 0 else 'surplus'
    baseline_overall = 'deficit' if b['deficit_bn'] >= 0 else 'surplus'
    delta = a['deficit_bn'] - b['deficit_bn']
    two = {r['year']: r for r in debt_two_ways(data)}
    two40, two56 = two[2040], two[2056]
    comparison = ('The overall balance is unchanged.' if abs(delta) < 1e-6 else
                  f'The plan {"reduces" if delta < 0 else "increases"} the annual deficit by ${abs(delta)/1000:.2f} trillion.')
    L = ['# The whole federal budget: current law and Project 2050', '',
         'Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked '
         '`mixed` case, without changing any model input or result. Project arithmetic on exploratory models, '
         'not an official score. Dollar tables use nominal $B by federal fiscal year.', '',
         f'**FY2040: the federal government runs an overall {overall} of ${abs(a["deficit_bn"])/1000:.2f} trillion '
         f'({abs(a["deficit_pct_gdp"]):.2f}% of GDP), compared with an overall {baseline_overall} of ${abs(b["deficit_bn"])/1000:.2f} trillion under current law.** '
         + comparison + ' The primary balance below excludes interest; the overall deficit includes it.', '',
         f'Debt held by the public is {a["debt_public_pct_gdp"]:.1f}% of GDP in FY2040 and {by[2056, "booked_plan"]["debt_public_pct_gdp"]:.1f}% in FY2056, '
         'counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. '
         f'A what-if below shows what those surpluses carry: without them, {two40["funds_break_even_debt_pct_gdp"]:.1f}% and {two56["funds_break_even_debt_pct_gdp"]:.1f}%.', '',
         '**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).', '',
         '| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |',
         '| --- | ---: | ---: | ---: |']
    for k, label in zip(METRICS, HEADERS):
        L.append('| '+label+' | '+' | '.join(f'{by[2040,s][k+"_bn"]:,.1f}' for s in ('current_law','booked_plan','plan_minus_current_law'))+' |')
    bridge = borrowing_bridge(data, rows)
    fy40 = next(r for r in bridge if r['year']==2040)
    L += ['', '## How the primary balance reduces borrowing', '',
          '**A primary surplus reduces the annual deficit once.** The whole-government identity is '
          'net interest minus the primary balance = the overall deficit. A negative primary balance is a primary '
          'deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the '
          'plan’s primary change; subtracting that margin again would double-count the saving.', '',
          f'In FY2040: ${a["interest_bn"]:,.1f}B net interest − (${a["primary_balance_bn"]:,.1f}B primary balance) '
          f'= ${a["deficit_bn"]:,.1f}B overall deficit.', '',
          '| FY2040 bridge from current law, nominal $B | Amount |', '| --- | ---: |']
    for key, label in [('current_law_deficit_bn','Current-law overall deficit'),
                       ('gf_primary_change_bn','Add the agenda’s general-fund primary change'),
                       ('other_primary_residual_bn','Add other primary effects and account reallocations (residual)'),
                       ('interest_change_bn','Add the change in net interest'),
                       ('plan_deficit_bn','Equals the plan’s overall deficit')]:
        L.append(f'| {label} | {fy40[key]:,.1f} |')
    L += ['', 'Negative changes reduce borrowing; positive changes increase it. The other-primary row is the '
          'difference between the unified primary change and the incremental general-fund change; it does not '
          'independently rescore individual funds or treat transfers as new resources.', '',
          'The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. '
          'Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO '
          '(for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals '
          'the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.', '',
          '| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |',
          '| --- | ---: | ---: | ---: | ---: | ---: |']
    for r in bridge:
        L.append('| '+str(r['year'])+' | '+' | '.join(f'{r[k]:,.1f}' for k in
                 ('current_law_deficit_bn','gf_primary_change_bn','other_primary_residual_bn','interest_change_bn','plan_deficit_bn'))+' |')
    L += [''] + two_ways_markdown(list(two.values()))
    L += ['## Scope and reading the signs', '',
          '- The first two cases are the **entire federal budget**, including existing programs, trust-fund cash flows and net interest. Internal transfers are not new external resources.',
          '- **Deficit:** spending including interest minus revenue. Positive means borrowing; negative means an overall surplus. A negative change means a smaller deficit, not necessarily a surplus.',
          '- **Primary balance:** revenue minus non-interest spending. Positive means a primary surplus. This can coexist with an overall deficit.',
          '- **Debt:** debt held by the public, not gross federal debt. Trust-fund reserves are separate accounts; do not add selected reserves to public debt to invent a gross-debt total.',
          '- Dollar figures are nominal, not constant purchasing power. GDP shares use the same denominator for both cases; the change rows are percentage-point changes.',
          '- These are conventional model paths, not official CBO/JCT/SSA scores. They retain the recovery model’s gross-flow approximations, current-law adjustments and fund-economic translations.', '',
          '## Every year, nominal $B', '',
          '| FY | Case | '+' | '.join(HEADERS)+' |',
          '| --- | --- |'+' ---: |'*len(METRICS)]
    labels = {'current_law':'Current law','booked_plan':'Booked plan','plan_minus_current_law':'Change'}
    for r in rows:
        L.append(f'| {r["year"]} | {labels[r["scenario"]]} | '+' | '.join(f'{r[k+"_bn"]:,.1f}' for k in METRICS)+' |')
    L += ['', '## Every year, percent of GDP (change rows: percentage points)', '',
          '| FY | Case | '+' | '.join(HEADERS)+' |',
          '| --- | --- |'+' ---: |'*len(METRICS)]
    for r in rows:
        L.append(f'| {r["year"]} | {labels[r["scenario"]]} | '+' | '.join(f'{r[k+"_pct_gdp"]:.2f}' for k in METRICS)+' |')
    L += ['', '## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)', '',
          f'The FY2040 incremental general-fund margin is **${margin:,.1f}B** (positive here means a margin). '
          f'The whole federal budget has the **${abs(a["deficit_bn"]):,.1f}B overall {overall}** shown above. '
          'The incremental margin measures the agenda’s general-fund effect against current law; it excludes the '
          'remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, '
          'transfers and reserves also need their own account labels.', '',
          'Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. '
          'Read the [settlement account detail](booking-results.md) after this whole-budget view.', '',
          '## Reproduce and audit', '',
          '`python3 models/tools/whole_federal_report.py` generates this report and '
          '`models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` '
          'from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. '
          'No fiscal assumption is selected by the reporting command.', '',
          f'Input SHA-256: `{source_hash}`. The source hash identifies the exact model output; '
          'a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.', '']
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', type=Path, default=ROOT/'models/data/recovery-budget.json')
    ap.add_argument('--out-dir', type=Path, help='Write the report and both CSVs here instead of their canonical paths')
    args = ap.parse_args()
    raw = args.input.read_bytes()
    data = json.loads(raw)
    rows = build_rows(data)
    md = args.out_dir/'whole-federal-budget.md' if args.out_dir else ROOT/'dossiers/foundations/fair-financing/notes/whole-federal-budget.md'
    csv_path = args.out_dir/'whole-federal-budget.csv' if args.out_dir else ROOT/'models/data/whole-federal-budget.csv'
    bridge_path = args.out_dir/'whole-federal-borrowing-bridge.csv' if args.out_dir else ROOT/'models/data/whole-federal-borrowing-bridge.csv'
    two_path = args.out_dir/'whole-federal-debt-two-ways.csv' if args.out_dir else ROOT/'models/data/whole-federal-debt-two-ways.csv'
    for p in (md, csv_path, bridge_path, two_path): p.parent.mkdir(parents=True, exist_ok=True)
    md.write_text(markdown(data, rows, hashlib.sha256(raw).hexdigest()), encoding='utf-8')
    with csv_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    bridge = borrowing_bridge(data, rows)
    with bridge_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(bridge[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(bridge)
    two = debt_two_ways(data)
    with two_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(two[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(two)


if __name__ == '__main__':
    main()
