# FY2029 coverage: the missing first-year budget bridge

Role: the first-year coverage audit requested by Espen alongside the whole-budget review. Status: incomplete costing identified; Espen has now directed immediate 2029 child/ACA credits and the first-year budget sequence, recorded in [decision PR #518](https://github.com/fm58cn6g4d-stack/project-2050/pull/518). No new funding amount is selected. Read with the [whole federal budget](whole-federal-budget.md) and recommendation R22 in [the strategic review register](../strategy-review.md).

## What the current figures establish

The booked `mixed` case includes the existing federal budget in FY2029, but adds only the $5B delivery advance moved from FY2030. It does not establish a fully specified first-year Democratic governing budget. Do not interpret an unpriced item as having no cost or assume unspecified new appropriations are already included.

Two separate questions need answers:

1. Which adopted provisions have FY2029 receipts or cash outlays that are missing or misaligned in the booking?
2. What additional increases to existing programs should the incoming government put in its full-year FY2029 appropriations after the fall-2028 CR, and then FY2030 appropriations?

Current-law baseline growth is already included. Additional choices by the new administration need explicit amounts, baselines and outlay paths; the model does not invent that budget automatically.

## Dates and authority

- **FY2029:** October 1, 2028–September 30, 2029. The new administration enters in January, partway through this year.
- **FY2030:** October 1, 2029–September 30, 2030. Spending beginning in October 2029 belongs here even though it starts in the first calendar year of the administration.
- Enactment, budget authority, obligations, federal cash outlays and household receipt dates are different. A bill enacted in 2029 can spend across both fiscal years; a multiyear appropriation available on enactment is not necessarily spent immediately in full.

## Evidence already present

- `models/data/inputs/fiscal-fy2029.csv` explicitly has a priced CAP-7S advance and unpriced FAM-1/MOV-29 rows. `models/tools/budget/MODEL-CARD.md` already labels FY2029 as only partly priced. That qualification needs to be prominent in the whole-budget presentation too.
- Espen's latest instruction supersedes the specification's 2030 child-benefit start: FAM-1 and enhanced ACA premium credits begin immediately upon R1 passage in 2029. Decision PR #518 records the words, corrects the specifications/delivery tables and adds HLT-1 to the unpriced register. Neither the old July-2029 candidate nor the former July-2030 deadline sets the new date. Missing cash and FY2030 carryover still need pricing.
- Care's HLT-1.01 already makes Medicaid eligibility-cut repeal enactment-effective. Its missing 2029 cash is a separate correction. Do not accelerate the full bundled 2030 HLT-1 cost without component costing.
- The MOV-29 row flags unresolved FY2029 increments, timing and the difference between the transportation model's own window and the ledger window. Reconcile actual receipts and cash outlays against the same baseline rather than copying a whole authorization into FY2029.
- `dossiers/foundations/democratic-renewal/4-specification.md` makes capacity appropriations available on enactment in 2029. Reconcile that authority and realistic spend-out with the booked advance; preserve the lifetime total where a change only moves timing.
- `models/tools/recovery-budget/model.py` books the FY2029 advance through `early_admin_bn`; most program profiles otherwise start in FY2030. The aggregate report faithfully shows those paths but cannot establish that every intended first-year policy is covered.

## Bounded next work

Build a first-year crosswalk for FY2029 and FY2030 with each provision or proposed program increase, its adopted or proposed status, legal effective date, budget authority, expected outlays, receipts, household delivery date and funding account. Separate:

- corrections needed to implement decisions already made;
- acceleration options that need Espen's decision;
- a proposed package of increases to existing programs, above current-law baseline amounts.

Use the directed sequence: retain the reconciliation slot from 2028 for early-2029 R1, operate under a fall-2028 CR, then enact full-year FY2029 appropriations with existing-program plus-ups alongside R1 dedicated one-time spending. Verify the resolution/instructions and cross-Congress procedure. Include agency staffing and realistic spend-out; do not add the whole full-year appropriation to baseline or count CR cash twice. Bring amounts and tradeoffs to Espen before adopting them. Reconcile funding already inside flagship/capacity lines to avoid double counting. Show any remaining unpriced items next to the annual totals and propagate booked changes through revenue, deficits, interest, debt and affected funds.

## GDP interpretation

The report divides each year's nominal spending and revenue by that same year's projected nominal GDP. GDP grows over time. The conventional comparison uses a common GDP path for current law and the plan; it does not credit the plan with additional growth. A larger federal health-financing role raises federal spending relative to GDP partly by replacing private premium and out-of-pocket payments. It is not a measure of additional national resource use by itself.

The immediate-start audit also identifies CAP-7S enactment availability and MOV-29 FY2029 obligations, which are distinct from cash. SNAP (October 1, 2029), SSI (January 2030), childless EITC (tax year 2030) and other explicit later starts remain separate acceleration options. The detailed crosswalk is in decision PR #518.
