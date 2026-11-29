# Project 2050: financial comparison methods

Read-only analysis of remote main at `b41ab8ad114eb294cba8b1868dbf5230616c61ac`, November 28, 2026. No repository policy or adopted input was changed.

## Authority and source files

Current authority is AGENTS.md → charter/STANDARDS.md and charter/PROGRESS.md, with charter/decisions.md. The latest financing booking is stage G step 12, part 9 of dossiers/foundations/fair-financing/2-settlement.md. Earlier parts and several dossier summaries preserve superseded figures; they do not override part 9.

All numerical inputs are from the same pinned commit:

- `models/data/recovery-budget.json`: case `mixed`, annual federal budget, education, combined OASDI, HI, paid leave, and the health account. Current-law comparisons use its `baseline`.
- `legacy/sources/recovery-budget-audit.csv`: case `mixed`, signed annual changes in external receipts and primary spending. This generated legacy output is current even though its prose wrapper preserves older descriptions.
- `models/tools/household/results.json`: `provisions.group_income_mid_window` and `provisions.scenarios` → Q-G → model.
- `models/data/inputs/settlement-paths.csv`: S15 VAT and S16 rebate, both at the decided rate and dates.
- `dossiers/foundations/fair-financing/notes/booking-results.md`, `notes/debt-gap-results.md`, and `notes/health-trust-fund-results.md`: cross-checks and interpretation.
- `models/tools/budget/engine/fiscal-model.py`, `models/tools/recovery-budget/model.py`, `models/tools/household/provisions.py`, and `models/tools/household/d3.py`: accounting definitions and formulas.

The finance charts group every audit line and reconcile the category sums exactly to annual changes in the committed case. The group allocation is documented in `../analyze.py`. Signed net changes are not gross tax scores for every statute. Income/payroll tax offsets are retained. Matched dedicated receipts/uses are gross presentation proxies and have no net deficit benefit. Long-term-care state payments appear as reduced federal outlays under the model's convention, not as a new federal tax.

## Federal budget and debt

All dollar figures are nominal federal fiscal-year dollars. A billion-dollar unit is used in the data, converted to trillions for some charts. Federal spending includes interest; primary spending excludes it. Revenue plus deficit equals total outlays. The general-fund figure elsewhere in the repository is the agenda's incremental general-fund balance, not the entire federal budget or the current-law Treasury general fund.

Debt is debt held by the public. The model does not supply gross federal debt, which also includes intragovernmental holdings. Trust-fund balances are claims within government; adding the selected balances to public debt would not reconstruct gross debt because the funds shown are incomplete and overlapping accounting transitions must be reconciled.

Trust funds retain their own conventions. OASDI and leave use the fund engines' economic basis; federal-budget changes translate between SSA and CBO economics. Do not sum the fund balances as if they shared one harmonized basis. The health chart shows the new reserve, not all baseline health financing. HI is shown through 2034 because it folds into the new account in 2035. The Highway Trust Fund is supported by general-fund top-ups; no validated annual reserve-stock series is supplied in these extracts.

The integrated OASDI case includes D8, SS-5, an interaction adjustment, SS-7's expected fallback, and program administration. Its 2093 depletion result differs from the dedicated-funds report's D8-only and D8-plus-SS-5 comparisons (2072 and 2099). These are different packages, not interchangeable headline estimates. None is an SSA joint-package score or a certification of full long-run solvency. The caregiver-credit effect is not fully integrated in the fund engine.

## Household resources, earnings, and shares

The repository does not estimate the complete plan's effect on earnings by income fifth. No actual after-plan wage or national-income-share forecast can be solved from these outputs. Labor-market responses, complete employer-premium pass-through, tax-induced capital-income changes, household changes and re-ranking would require additional modeling. Do not interpret lack of a complete earnings estimate as a forecast of zero wage effects.

The supplied alternative is an illustrative resource overlay:

1. Baseline: expanded cash income, including cash transfers and employer payroll taxes, grown to the FY2034–35 midpoint as the household model does.
2. Add the Q-G FY2030–39 average annual net valued benefit. This includes taxes, cash benefits, health-cost savings, modeled compensation conversion, and some service values. It is not cash wages and is not a comprehensive change in disposable income.
3. Compute each fifth's share of baseline income as that fifth's mean divided by the sum of all five means. Compute the illustrative after share using the corresponding five augmented means. Equal 20% household weights are the simplifying quintile convention; groups stay fixed, with no re-ranking. Input means and benefits are rounded to dollars in the committed output.

Existing baseline taxes are not subtracted from baseline expanded cash income here. Therefore, even without other limitations, the overlay is not the standard after-tax income distribution. It is an index expressing net plan benefits in income-equivalent units.

The CPS extract undercovers high capital incomes. Its income shares are shares of the model's household income universe, not authoritative shares of all US national income. Q-G also omits some adopted policy changes, including the latest housing-stage-2 reduction; the transportation public case says its fuel taxes await household-model integration. The model's own documentation lists other omissions. Values must not be used to claim a complete household fairness certification.

## Mechanical financing comparisons

These are independent arithmetic illustrations, not adopted changes or fully rescored alternative plans. GDP, nominal marginal borrowing rates, behavioral responses, health rules, benefit paths, and all other revenue sources are held unchanged.

The net VAT yield is VAT receipts after the model's income/payroll offset, minus the rebate. Removing the VAT removes both receipts and the rebate. Halving it halves both at the same per-point rebate design. The early-delivery illustration adds exactly $100B of primary outlays in each FY2030, FY2031 and FY2032, with no permanent new cost.

Incremental interest follows the existing model: interest this year = marginal rate × prior extra debt + half a year's marginal interest on this year's extra primary deficit. Extra debt then accumulates this year's primary deficit and interest. The marginal rates are recovered from and verified against the committed debt recurrence; this reproduces its incremental balances before applying any sensitivity. No interest-rate relief from lower debt or growth gain from investment is assumed.

The smaller-VAT cases do not meet the adopted 110%-by-FY2056 debt goal. Some also have annual upward bumps even where the longer-run debt ratio falls. They must not be described as passing all adopted fiscal tests. A combined interest/revenue downside, household-incidence rerun, and legal and delivery review are needed before recommending adoption.

Potential first-term contribution bridges, for later full costing: FY2030 paid-leave receipts are $69.46B net of modeled tax offsets; FY2031–32 education contribution receipts total $124.86B net of offsets. Replacing these through general-fund grants preserves services, but changes the financing and potentially reserve/rate behavior. These are first-order receipt amounts, not full scored packages. The $300B early-delivery example is a budget-envelope illustration, not a claim that these bridges and any particular worker credit have already been fully designed within it.

## Validation and reproducibility

Run `python3 /workspace/analysis-2050/analyze.py` to regenerate calculations from the pinned source files. It checks annual audit sums against federal totals, revenue/outlay/deficit identities, the committed incremental-debt recurrence, and both income-share denominators. The output JSON and CSVs preserve the inputs and assumptions.

Chart configurations have been checked for parseable JSON, bound fields, finite values, unique DOM IDs, and JavaScript module syntax across all fixed control states. This does not claim browser-render inspection or a rerun of the repository's full model/test suite.
