# The first governing year: authority, delivery and cash

Role: implementation crosswalk for DEC-2026-11-28-02 and DEC-2026-11-28-03, and the immediate-start audit. Status: governing assumptions and benefit starts recorded; first-year cash booking incomplete. **The passage-effective health relief is booked (February 2029) as the general-fund row HLT-1E (`DEC-2026-11-30-01`); the child benefit, its delivery lines, MOV-29 and the appropriations options are not.** No new spending envelope is selected. **The existing $5B FY2029 increment is a partial booking, not the first-year agenda's cost.** The latest decisions add costs not yet in that total; no unpriced amount is zero.

## The intended sequence

| When | Legislative/action track | What it accomplishes |
| --- | --- | --- |
| FY2028 negotiations / fall 2028 | Earlier appropriations and then a CR into early 2029 | Keep agencies operating and provide limited election-related needs where necessary. Avoid a full-year FY2029 appropriation that forecloses the incoming government's choices. Do not assume unspecified pre-2029 increases already happened. |
| Early 2029 | Full-year FY2029 appropriations | Replace the CR with the incoming government's budget, including selected increases to existing programs. Count any CR cash already spent and earlier enacted appropriations against the year's total; the entire full-year amount is not an addition to the current-law baseline. |
| Early 2029, alongside appropriations | R1, using a reconciliation slot held open from 2028 | Enact the reconciliation agenda, including immediate child and enhanced premium credits and dedicated one-time investments. Reconciliation also carries recurring provisions: “one-time spending” does not make the child or premium credit a one-time program. |
| Upon passage | Household relief and existing enactment-effective restoration | Child credit and enhanced ACA credits begin; Medicaid eligibility-cut repeal already promises enactment effectiveness. Specify actual payment, enrollment and reimbursement operations. |
| Rest of FY2029 and FY2030 | Execution, FY2030 appropriations and R2 | Spend multiyear investments at feasible rates, continue recurring relief, and retain explicit later starts unless separately changed. October 1, 2029 spending is FY2030. |

**Procedure remains to verify:** identify the actual budget resolution and reconciliation instructions that make the retained 2028 slot usable in the new Congress. Prior scenario text used an FY2029-resolution formulation. Espen's words “from 2028” are recorded as the planning assumption; they do not by themselves establish whether the resolution's fiscal-year label is FY2028 or FY2029. Do not silently assume that unused instructions automatically carry across Congresses. A budget resolution is distinct from annual appropriations, and the reconciliation act remains subject to its applicable rules. Verify the route before calling the calendar legally executable; do not postpone the intended relief merely because this verification is pending.

## What starts when, and what the books cover

| Provision | Governing start / authority | Current cash booking | Work required |
| --- | --- | --- | --- |
| FAM-1 expanded monthly child credit | Immediately on R1 passage in 2029 (DEC-2026-11-28-03); same design, eligibility and indexing | Existing benefit/delivery path begins in 2030; FY2029 input is explicitly unpriced | Add 2029 monthly entitlement and actual payments; distinguish gross payments from displaced current-law credit/refunds. Price new ID coverage, safe harbor, records-based reach, offset protection, territories and first-year administration without counting them twice. Reconcile October–December 2029 cash and filing-season 2030 effects. Do not take one-half of a net annual credit estimate and call it a cash score. |
| HLT-1.04 enhanced ACA premium credits (and the verification-rule repeal) | Immediately on R1 passage in 2029; continues to the single-plan wave in January 2031 | **Booked (R22, February passage):** existing enrollees' credits change in the passage month; new enrollment reaches full take-up over six months; calendar 2030 at full strength. With HLT-1.01, booked as HLT-1E on the general fund (`DEC-2026-11-30-01`): $75.5B in FY2029 (`fiscal-fy2029.csv`), and about $98B in FY2030 and $20B in FY2031 above HLT-1's unchanged $64.4B / $21.5B base (`fiscal-years.csv`). `health_booking.early_restoration()` derives it. HLT-1 stays a health-fund line and HLT-7 still nets only it, so nothing is counted twice and the fund's reserve, FY2035 close and rate path do not move | Representative-cohort backcast of the coverage model, not claims-level cash: in-year advance-credit updates, insurer reconciliation and tax-return reconciliation are not modeled separately. April is a comparison only (`fy2029-cash-estimates.md`) |
| HLT-1.01 Medicaid eligibility-cut repeal | Already effective on enactment (`dossiers/care/4-specification.md`) | **Booked with HLT-1.04 above** (the coverage model's Medicaid restoration, about $74B a year at 2029 counts, ramping over six months from February 2029) | State eligibility systems, re-enrollment of people who lost coverage and state draw timing are not modeled separately. Historical identification of affected people is not blanket retroactive claims payment |
| CAP-7S agency surge / enabling delivery | Full multiyear authority available on R1 enactment in FY2029 | $5B cash shifted from FY2030; lifetime unchanged. Bottom-up reviewed-agency estimate about $1.7B (range $0.5–4.5B) assumes April enactment | Reconcile enactment date, hiring/procurement and spend-out. The surge envelope is not all cash on signature; the $5B is already counted. Separate sustained CAP-7, whose working cash starts FY2030. |
| MOV-29 transportation | Package-one obligations intended from FY2029 | FY2029 increments explicitly unpriced; some FY2029 obligation shares appear in FY2030 fiscal rows | Crosswalk the transportation FY2029–38 window, ledger FY2030–39 window, incremental receipts and actual outlays. Obligations are not cash. Fuel steps explicitly start October 1, 2029 (FY2030), not on signature. |
| Day-one executive delivery measures | January 20 under existing executive authority: Schedule Policy/Career rescission, OMB delivery unit, guidance and nominations | Capacity arrangements carry staffing; no separate new universal-benefit appropriation | Preserve immediate actions and identify which operational steps require funded staff or statutory authority. Do not invent another capacity line for costs already included. |
| New increases to existing programs in FY2029 appropriations | Incoming government's full-year appropriation after the CR | No complete above-baseline package is specified or priced | Prepare program-by-program choices and spend-out. Reconcile flagship/capacity money, existing BA and CR cash before claiming an increment. No total can be inferred from current-law growth. |

Sources: `models/data/inputs/fiscal-fy2029.csv`; `models/data/inputs/capacity-funding.csv`; `models/data/inputs/fiscal-years.csv`; `models/bookings/health_booking.py` (`booking`, `hlt1`); care and secure-floor specifications/delivery files; `dossiers/agenda/transportation/4-specification.md`, parts 1–2; `dossiers/foundations/democratic-renewal/5-delivery.md`, first-year timeline. Figures describe the existing booking, not the cost of the newly directed timing.

## R1 does not imply every benefit starts on signature

The following starts remain explicit in the current specifications. Advancing them is an option for the next strategy batch, not an accounting correction:

- SNAP restoration and its larger earned-income deduction: October 1, 2029 / FY2030.
- SSI asset/exclusion changes: January 2030; territories January 2031.
- Childless EITC and refundable dependent care credit: tax year 2030; normal refunds in 2031.
- Medicare Advantage payment changes: payment year 2030 at half strength, 2031 in full.
- Transportation fuel increases: October 1, 2029; EV per-mile charge October 1, 2030.
- Paid leave: R2, contributions January 2030 and benefits 2031.

First examine earlier SNAP restoration and the childless credit as additional visible-relief options; their delivery and cost effects differ. Do not delay the two passage-effective credits while preparing that comparison, and do not count these options as decided.

## How to complete the booking

1. Verify R1's parliamentary route and use explicit passage-month sensitivities. A convenient April working month in older capacity estimates is not a new decided deadline. Identify whether any tax-year mechanics require a choice about pre-passage months; do not presume January retroactivity.
2. Produce gross BA, obligations, outlays and receipt changes by provision, account and fiscal year for 2029 and 2030. Separate refundable outlays, revenue losses and tax-return timing. Test administrative delay explicitly while preserving the effective date.
3. For existing-program increases, show inherited baseline, enacted CR/earlier funding, full-year proposed BA, incremental BA and resulting cash. Prioritize benefit administration and delivery capacity, housing assistance, health access and other existing services in options for Espen; no appropriation amount or program ranking becomes a commitment through this note.
4. Carry priced changes through the fiscal engine **and** recovery-budget model. The latter currently hard-codes the $5B surge advance; updating `fiscal-fy2029.csv` alone does not update its plan case. Add FY2030 carryover only once, refresh all affected fund/household accounts, interest and debt, and the whole-budget report. Preserve D3/D4 and flag changed fiscal results; do not automatically retune taxes to conceal the cost.
5. Compare the complete FY2029–38 R1 window and the existing FY2030–39 plan window. Show both; neither silently substitutes for the other. Keep an explicit unresolved-items box beside annual totals until all material omissions are priced.

## Progress and handoff

- Recorded Espen's two decisions verbatim in the decision log and corrected the child/ACA specification dates and child delivery timeline.
- Found a separate pre-existing Medicaid enactment promise missing from FY2029 cash; identified capacity and transportation timing work and the later-start R1 items.
- Updated the adopted-input proposal's unpriced register to include HLT-1 and the new FAM-1 authority. This exposes omissions; it **does not add the missing costs** to numeric outputs.
- [Working cash estimates](fy2029-cash-estimates.md) now decompose monthly child payments and later displaced credits, isolate health restoration and its phase-in, and compare passage/payment timing plus optional incremental appropriations envelopes. The canonical fiscal debt engine carries the estimates through annual deficits, interest and public debt. These are unbooked sensitivities; the child macro/micro calibration, newborn assumption, health backcast, legal transition and program-level appropriation allocations still need reconciliation before adoption.
- R22 step 2: [the child benefit's component crosswalk](fy2029-child-crosswalk.md) (diagnostic; the $1.85T envelope kept with a named $35.2B-a-year residual allowance) and [memo 8, the first tax year](../../../secure-floor/memos/8-first-tax-year.md), open for Espen. The child benefit's 2029 cash is booked only after that answer.
- R22's first booking: enhanced premium credits and the Medicaid repeal on February 2029 passage, as the general-fund row HLT-1E (`DEC-2026-11-30-01`), through both fiscal engines, the household model's ledger snapshot and the whole-budget report. The cash tool's scenarios now measure against it.
- Next: resolve those booking assumptions and allocate the existing-program appropriations options, then integrate adopted paths and household results. The old model totals must not be described as the completed cost of these decisions.
