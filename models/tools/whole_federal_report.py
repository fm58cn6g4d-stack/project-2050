#!/usr/bin/env python3
"""Report the whole federal budget from the booked recovery output; never rescore it.

Role: reporting layer for the strategic review's R01. Status: working, reporting only.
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


def markdown(data, rows, source_hash):
    by = {(r['year'], r['scenario']): r for r in rows}
    a, b = by[2040, 'booked_plan'], by[2040, 'current_law']
    margin = -next(r['agenda_gf_primary_bn'] for r in data['cases']['mixed']['rows'] if r['year']==2040)
    overall = 'deficit' if a['deficit_bn'] >= 0 else 'surplus'
    baseline_overall = 'deficit' if b['deficit_bn'] >= 0 else 'surplus'
    delta = a['deficit_bn'] - b['deficit_bn']
    comparison = ('The overall balance is unchanged.' if abs(delta) < 1e-6 else
                  f'The plan {"reduces" if delta < 0 else "increases"} the annual deficit by ${abs(delta)/1000:.2f} trillion.')
    L = ['# The whole federal budget: current law and Project 2050', '',
         'Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked '
         '`mixed` case, without changing any model input or result. Project arithmetic on exploratory models, '
         'not an official score. Dollar tables use nominal $B by federal fiscal year.', '',
         f'**FY2040: the federal government runs an overall {overall} of ${abs(a["deficit_bn"])/1000:.2f} trillion '
         f'({abs(a["deficit_pct_gdp"]):.2f}% of GDP), compared with an overall {baseline_overall} of ${abs(b["deficit_bn"])/1000:.2f} trillion under current law.** '
         + comparison + ' The primary balance below excludes interest; the overall deficit includes it.', '',
         '**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).', '',
         '| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |',
         '| --- | ---: | ---: | ---: |']
    for k, label in zip(METRICS, HEADERS):
        L.append('| '+label+' | '+' | '.join(f'{by[2040,s][k+"_bn"]:,.1f}' for s in ('current_law','booked_plan','plan_minus_current_law'))+' |')
    L += ['', '## Scope and reading the signs', '',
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
          '`models/data/whole-federal-budget.csv` from `models/data/recovery-budget.json`. '
          'The common rebuild generates it from the newly rebuilt JSON and checks both outputs for drift. '
          'No fiscal assumption is selected by the reporting command.', '',
          f'Input SHA-256: `{source_hash}`. The source hash identifies the exact model output; '
          'a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.', '']
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', type=Path, default=ROOT/'models/data/recovery-budget.json')
    ap.add_argument('--out-dir', type=Path, help='Write both outputs here instead of their canonical paths')
    args = ap.parse_args()
    raw = args.input.read_bytes()
    data = json.loads(raw)
    rows = build_rows(data)
    md = args.out_dir/'whole-federal-budget.md' if args.out_dir else ROOT/'dossiers/foundations/fair-financing/notes/whole-federal-budget.md'
    csv_path = args.out_dir/'whole-federal-budget.csv' if args.out_dir else ROOT/'models/data/whole-federal-budget.csv'
    for p in (md, csv_path): p.parent.mkdir(parents=True, exist_ok=True)
    md.write_text(markdown(data, rows, hashlib.sha256(raw).hexdigest()), encoding='utf-8')
    with csv_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)


if __name__ == '__main__':
    main()
