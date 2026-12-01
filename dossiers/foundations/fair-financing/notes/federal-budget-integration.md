# Full federal budget integration and explorer

Role: the implementation brief for recommendation R24 in [the strategic register](../strategy-review.md). Status: explicitly requested future project work; requirements and acceptance criteria, not an implemented model, adopted budget or authorization to publish. Owner: the lead, which assigns bounded model/data/interface steps through the board.

## What Espen asked for

“a full integration of current appropriations and outlays along with detailed current revenue lines, integrated into a model and interactive interface where i can see how our project 2050 policies layer onto projected annual appropriations year by year and over a decade”

The result should answer: **What is the federal government already funding, what does Project 2050 add or replace, who pays, and what happens to annual deficits and debt?** It must begin with the whole budget, not the agenda's incremental general-fund margin. A primary margin already incorporated in the accounts cannot be deducted from borrowing again.

## Required views

1. **Existing federal budget:** historical actual receipts/outlays, enacted funding and CRs, and a dated current-law projection. Keep these legal/evidence statuses distinct. Future baseline appropriations are projections or statutory extrapolations, not laws already enacted.
2. **Booked Project 2050:** baseline plus all booked policy changes, with links to policy IDs, specifications, decisions, timing and model versions. Separately disclose adopted-but-unbooked and unpriced commitments; an absent cost is not zero.
3. **Working alternatives:** clearly labeled user-selected scenarios, including earlier/later starts and possible increases to existing programs. They do not become the adopted plan when someone changes a control.
4. **Annual and decade comparisons:** side-by-side baseline, policy change and resulting total for every selected fiscal year and a selectable ten-year window. Include FY2029–38 and FY2030–39 explicitly; show fiscal-year dates. Sum flows for decade totals; show beginning/end balances and changes for debt and fund stocks, never the sum of annual stock levels.

## Spending and funding coverage

- Cover discretionary appropriations, mandatory programs and net interest. Many mandatory programs use permanent authority; annual appropriations alone cannot describe total federal spending.
- Keep budget authority, obligations and cash outlays distinct, with a multiyear spend-out bridge and remaining balances where source data supports them. Track rescissions, supplemental funding, emergency designations and expiring authority. Do not infer annual outlays from the year an appropriation is enacted.
- Show baseline/CR funding already available, proposed full-year funding, incremental authority and its incremental outlays. Deduct CR cash and existing flagship/capacity allocations where appropriate; do not add a new full-year appropriation on top of the same baseline funding.
- Provide drill-down by agency, budget function and account/program where a validated crosswalk exists. Preserve original source identifiers and effective dates. Many-to-many account/program/policy links must have explicit allocations and reconcile; a program name is not a unique account identifier.
- Preserve the baseline treatment of offsetting collections and receipts, intergovernmental flows, intragovernmental transfers and trust funds. Explain apparent spending reductions from replaced programs. Consolidate internal federal transactions once; trust-fund transfers or interest are not new external tax receipts.

## Revenue coverage

Start with detailed, reconciled categories for individual income taxes, corporate income taxes, payroll/social insurance receipts, excises, estate/gift taxes, customs duties and other receipts. Drill further into reliable source detail and each policy's modeled change, rather than inventing precision below the available data.

Separate statutory effective dates, tax years, estimated payments, withholding, return settlements and fiscal-year cash. Trace income/payroll offsets and interactions across taxes, compliance, behavioral responses and policy replacements. Separate the outlay and receipt effects of refundable credits. Tax expenditures are revenue forgone against a specified benchmark, not another revenue stream to add to totals. Every line needs a source or a labeled modeling assumption, and fund restrictions must remain visible.

## Data and model contract

Use a versioned, machine-readable baseline and policy-change ledger, with units, fiscal/calendar basis, price basis, source vintage, legal status, account/revenue identifiers, policy ID, sign convention and provenance. Actuals and projections must have different flags. Missing detail or unreconciled coverage must be visible beside totals, with a quantified residual where possible; do not silently allocate it across programs.

Reconcile the detailed lines to the same aggregate baseline used by `MOD-budget`, then reconcile the booked plan to the recovery-budget and whole-federal reports. Different OMB, Treasury and CBO vintages require an explicit bridge; combining their headline totals without one does not create a consistent budget. A baseline revision follows the existing decision route; this brief does not replace the adopted baseline.

Carry primary changes through the existing interest/debt engine, including retained stock-flow adjustments. Use each year's GDP for its GDP shares. Keep any dynamic GDP scenario distinct from the common-GDP comparison. Keep public debt and gross federal debt separately labeled; R23's intragovernmental reconciliation is required before displaying gross debt as complete. Dedicated fund reserves need their own accounting-basis notes.

## Interface and acceptance

The explorer should offer fiscal-year/range selection, annual and ten-year totals, dollars and GDP shares, and baseline/plan/change/scenario comparisons. Users should be able to drill from total revenue or spending to a line's source and policy treatment, and see a plain-language explanation of what changed. Show deficit, primary balance, net interest and debt together; keep the incremental general-fund measure secondary and explicitly labeled.

Provide downloadable CSV/JSON and a saved scenario configuration identifying the exact baseline and policy versions. Distinguish a fully recomputed scenario from an illustrative arithmetic comparison; never change charts without carrying the same selection through the underlying accounts and results. Include accessible tables and useful controls on a small screen. Do not put technical model setup into the ordinary user flow.

Acceptance requires: detailed lines reconcile to annual totals; authority/outlay timing and existing-funding adjustments reconcile; revenue/spending/deficit and deficit/debt-change identities pass; decade flows and terminal stocks are correctly aggregated; adopted/unbooked/proposed coverage is clear; saved scenarios reproduce; and exports agree with every displayed view. Exercise material start-date, tax-offset, transfer and credit cases, and inspect the rendered interface. No claim of full coverage while material accounts or revenue changes remain unpriced.

## Work sequence and existing foundations

| Step | Deliverable | Dependency / boundary |
| --- | --- | --- |
| R24.1 | Inventory current sources, account/revenue detail, vintages, legal status and missing coverage; define the crosswalk/schema | Reuse the existing toolkit before new research |
| R24.2 | Reconciled actual/enacted/projected baseline and detailed spending/revenue ledgers | Source retrieval and reconciliation first; baseline adoption only through its existing route. First build (option B, December 2026; #544): `models/tools/budget/accounts/`: account ledger FY2010–2036 with named bridges, the booked plan itemized by line, and a minimal account explorer. Receipts are at category level so far |
| R24.3 | Policy-to-account changes, authority/outlay paths and receipt interactions; annual/decade reconciliation | Use R22's FY2029 bridge as the first concrete application; do not delay already-authorized relief until a complete explorer exists. First pass (December 2026): every booked line allocated to accounts, proposed new accounts or receipt categories where a source supports it, the rest unallocated with reasons; multi-account program groups ([account-mapping-review.md](account-mapping-review.md)). Authority/outlay paths and receipt interactions remain |
| R24.4 | Interactive explorer over the reconciled model, with exports and reproducible scenarios | Reuse the toolkit/front-door design; historical chat widgets are prototypes, not the complete implementation |
| R24.5 | Separate model/interface review, coverage audit, documentation and release assessment | Existing stage-H/publication approval requirements remain in force |

Existing foundations: `models/tools/budget/MODEL-CARD.md`, `models/tools/budget/CONVENTIONS.md`, the budget data under `models/data/budget/` and `models/data/cbo/`, `models/data/fiscal-baseline.csv`, the ledger/recovery-budget engines, [whole-federal report](whole-federal-budget.md), [FY2029 crosswalk](fy2029-implementation.md), and [preserved chat widgets and methods](chat-analysis/README.md). The current CBO files already provide some spending detail and spend-out evidence; inventory their actual granularity before requesting replacement data. Consult Treasury actuals and OMB account data where gaps require them, recording source rights, definitions and vintages under existing library rules.

The immediate priority remains R22's relief costing, early-receipt timing and existing-program options. R24 expands the durable project scope beyond that first-year correction. It does not set new spending amounts, tax rates, fiscal targets or publication dates, and it creates no continuation schedule.
