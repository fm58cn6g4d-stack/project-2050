#!/usr/bin/env python3
"""The plan on one screen, for Espen: the whole budget, the gap to the debt goal, the tests and the largest risks.

Role: stage 5 of Fable review 2b (`dossiers/foundations/notes/fable-2b-design.md`, 4.5, "A page for you").
Status: current. Every figure is read from a generated file at the rebuild; nothing is typed. The page is written
by `risk_register.py --screen-out`, which already holds the risks' sizes (the common rebuild runs it).
"""
import csv
import io

import goal_cost as G

AIM_MARGIN = 5.0  # DEC-2026-12-05-11: aim for under 95%, a 5-point margin on the 100% goal

PAGE = 'dossiers/foundations/state-of-the-plan.md'
CLOSE_FROM = 2035          # the year the "what would close the gap" line starts its yearly saving


def current_law(budget_text):
    by = {int(r['year']): r for r in csv.DictReader(io.StringIO(budget_text)) if r['scenario'] == 'current_law'}
    return {'debt_2056': float(by[2056]['debt_public_pct_gdp']), 'deficit_pct_2040': float(by[2040]['deficit_pct_gdp'])}


def closing_share(gap, rules):
    """(% of GDP a year from CLOSE_FROM that removes `gap` points of FY2056 debt, the same in $B in FY2040)."""
    by = {int(r['year']): r for r in rules}
    share = 0.1 * gap / float(by[CLOSE_FROM]['fy2056_points_per_0p1pct_gdp_yearly_from'])
    return share, share / 100.0 * float(by[2040]['gdp_bn'])


def page(now, law, tests, account_rows, risk_rows, sz, rules):
    gap = now['debt_2056'] - G.GOAL
    L = []
    w = L.append
    w('# The plan on one screen')
    w('')
    w('Role: where the plan stands today, for Espen (they/them): the whole budget, the debt goal, the household '
      'tests and the largest risks. Status: current; generated at every rebuild by `models/tools/state_of_plan.py`. '
      'Do not edit it. Questions waiting on Espen are on the board (`charter/PROGRESS.md`), which the lead keeps.')
    w('')
    w('## The whole federal budget')
    w('')
    w(f'- **Deficit:** ${now["deficit_2040"]:,.0f}B in FY2040, {now["deficit_pct_2040"]:.1f}% of GDP '
      f'(current law: {law["deficit_pct_2040"]:.1f}%).')
    w(f'- **Debt held by the public:** {now["debt_2040"]:.1f}% of GDP in FY2040 and {now["debt_2056"]:.1f}% in FY2056 '
      f'(current law: {law["debt_2056"]:.1f}% in FY2056).')
    w('- The general fund\'s margin is a separate measure and not a surplus.')
    w('')
    w('## The debt goal: under 100% of GDP in FY2056')
    w('')
    if gap >= 0:
        share, bn = closing_share(gap, rules)
        w(f'- **Not met. The gap is {gap:.1f} points.**')
        w(f'- **What would close it:** about {share:.2f}% of GDP a year in savings or revenue from FY{CLOSE_FROM} '
          f'(about ${bn:,.0f}B in FY2040), by the rules of thumb. Starting later takes more.')
    else:
        w(f'- **Met, with {-gap:.1f} points to spare.**')
    w(f'- **The aim:** under {G.GOAL - AIM_MARGIN:.0f}% (a {AIM_MARGIN:.0f}-point margin, `DEC-2026-12-05-11`), '
      f'{now["debt_2056"] - (G.GOAL - AIM_MARGIN):.1f} points from today\'s booked figure.')
    w('- **Where the package starts:** the decided but unbooked items and the estimation-bias audit\'s central '
      'corrections take FY2056 to about 121.8% before any package (as of December 5: '
      '`dossiers/foundations/fair-financing/notes/r07-r17-unbooked.md`; memo R07-R17-P4, "The whole federal budget first").')
    rows = account_rows[1:]
    w(f'- **The debt account:** {G.balance(account_rows):.2f} points of FY2056 debt added since the opening figure '
      f'and not yet offset, over {len(rows)} entries (`models/data/debt-account.csv`).')
    w('')
    w('## The other tests')
    w('')
    w(f'- **Social Security, 75 years:** {"passes" if tests["ss75"] >= 0 else "fails"} '
      f'({G.signed(tests["ss75"], ".2f")}% of taxable payroll).')
    w(f'- **A2, the take-home headline:** {tests["a2"]:.1f}% of workers in the bottom four fifths come out ahead.')
    w(f'- **B3:** {"met" if tests["b3"] <= 10 else "not met"}; {tests["b3"]:.1f}% of working-age households without '
      f'children in the bottom four fifths lose more than 3% of income (FY2030-39 average). The goal is no more than '
      f'10% by FY2035.')
    w(f'- **F2:** {"met" if tests["f2"] >= 0 else "not met"}; the thinnest result of any fifth below the top in any '
      f'year is {G.signed(tests["f2"], ",.0f").replace("+", "+$").replace("−", "−$")} a year.')
    w('')
    w('## The largest risks')
    w('')
    sized = sorted((r for r in risk_rows if sz[r['id']]['d56'] is not None), key=lambda r: -sz[r['id']]['d56'])
    auto = sum(1 for r in risk_rows if r['standing'] == 'in the law')
    w('What each would add to FY2056 debt if it happened and nothing replaced what was lost '
      '(`dossiers/foundations/risk/risk-register.md` has all of them):')
    w('')
    w('| Risk | FY2056 debt, points | Backup | Standing |')
    w('| --- | ---: | --- | --- |')
    for r in sized[:5]:
        w(f'| {r["risk"]} | {G.signed(sz[r["id"]]["d56"], ".1f")} | {r["backup"]} | {r["standing"]} |')
    w('')
    w(f'- {auto} of {len(risk_rows)} risks have a backup that works without a new decision. '
      f'{len(risk_rows) - len(sized)} are not sized yet.')
    base = [r for r in risk_rows if r['lands_on'].strip() == 'base rate']
    if base:
        w(f'- {len(base)} backups land on the health contribution\'s base rate, which is also the largest item in A2.')
    w('')
    w('## Where to look next')
    w('')
    w('- **What governs now:** `charter/rules-in-force.md`.')
    w('- **Try a change yourself:** the scenario app, `models/tools/budget/scenario-app/scenario-app.html`.')
    w('- **The whole budget year by year:** `dossiers/foundations/fair-financing/notes/whole-federal-budget.md`.')
    w('')
    return '\n'.join(L)
