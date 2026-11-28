# FY2029 coverage: the missing first-year budget bridge

Role: the first-year coverage audit requested by Espen alongside the whole-budget review. Status: incomplete costing identified; no new funding amount or benefit start date adopted. Read with the [whole federal budget](whole-federal-budget.md) and recommendation R22 in [the strategic review register](../strategy-review.md).

## What the current figures establish

The booked `mixed` case includes the existing federal budget in FY2029, but adds only the $5B delivery advance moved from FY2030. It does not establish a fully specified first-year Democratic governing budget. Do not interpret an unpriced item as having no cost or assume unspecified new appropriations are already included.

Two separate questions need answers:

1. Which adopted provisions have FY2029 receipts or cash outlays that are missing or misaligned in the booking?
2. What additional increases to existing programs should the incoming government propose through a supplemental and the next annual appropriations acts?

Current-law baseline growth is already included. Additional choices by the new administration need explicit amounts, baselines and outlay paths; the model does not invent that budget automatically.

## Dates and authority

- **FY2029:** October 1, 2028–September 30, 2029. The new administration enters in January, partway through this year.
- **FY2030:** October 1, 2029–September 30, 2030. Spending beginning in October 2029 belongs here even though it starts in the first calendar year of the administration.
- Enactment, budget authority, obligations, federal cash outlays and household receipt dates are different. A bill enacted in 2029 can spend across both fiscal years; a multiyear appropriation available on enactment is not necessarily spent immediately in full.

## Evidence already present

- `models/data/inputs/fiscal-fy2029.csv` explicitly has a priced CAP-7S advance and unpriced FAM-1/MOV-29 rows. `models/tools/budget/MODEL-CARD.md` already labels FY2029 as only partly priced. That qualification needs to be prominent in the whole-budget presentation too.
- The FAM-1 row's old July-2029 possibility is superseded by `dossiers/secure-floor/4-specification.md`: the decided benefit starts in 2030, with monthly payments no later than July 2030. Audit the stale row; do not advance that benefit without a new decision.
- The MOV-29 row flags unresolved FY2029 increments, timing and the difference between the transportation model's own window and the ledger window. Reconcile actual receipts and cash outlays against the same baseline rather than copying a whole authorization into FY2029.
- `dossiers/foundations/democratic-renewal/4-specification.md` makes capacity appropriations available on enactment in 2029. Reconcile that authority and realistic spend-out with the booked advance; preserve the lifetime total where a change only moves timing.
- `models/tools/recovery-budget/model.py` books the FY2029 advance through `early_admin_bn`; most program profiles otherwise start in FY2030. The aggregate report faithfully shows those paths but cannot establish that every intended first-year policy is covered.

## Bounded next work

Build a first-year crosswalk for FY2029 and FY2030 with each provision or proposed program increase, its adopted or proposed status, legal effective date, budget authority, expected outlays, receipts, household delivery date and funding account. Separate:

- corrections needed to implement decisions already made;
- acceleration options that need Espen's decision;
- a proposed package of increases to existing programs, above current-law baseline amounts.

Prepare a spring-2029 supplemental and an FY2030 appropriations bridge as options, including agency staffing and realistic spend-out. Bring amounts and tradeoffs to Espen before adopting them. Reconcile funding already inside flagship/capacity lines to avoid double counting. Show any remaining unpriced items next to the annual totals and propagate booked changes through revenue, deficits, interest, debt and affected funds.

## GDP interpretation

The report divides each year's nominal spending and revenue by that same year's projected nominal GDP. GDP grows over time. The conventional comparison uses a common GDP path for current law and the plan; it does not credit the plan with additional growth. A larger federal health-financing role raises federal spending relative to GDP partly by replacing private premium and out-of-pocket payments. It is not a measure of additional national resource use by itself.
