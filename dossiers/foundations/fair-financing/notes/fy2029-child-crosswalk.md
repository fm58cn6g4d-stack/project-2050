# FY2029 child benefit: the component crosswalk

Role: R22 step 2. It crosswalks the child benefit's first-year cash, component by component, for R1's February 2029 passage. It builds on the [reconciliation of the two cost bases](fy2029-child-reconciliation.md) (#524) and the [demographic layer](../../../../models/tools/demographics/NEWBORN.md) (#525) and does not rebuild either. Status: **diagnostic; its option A is booked as FAM-1E** (`DEC-2026-12-01-01`). The $1.85T FY2030–39 planning envelope stays the budget assumption. The one open choice, how the first tax year handles the months before passage, is Espen's: [memo 8](../../../secure-floor/memos/8-first-tax-year.md). Nominal $B; "debt" means debt held by the public.

## The whole federal budget first

The booked plan now includes the passage-effective health relief (HLT-1E, #529). The child benefit's 2029 start is not booked. The working February case ([cash estimates](fy2029-cash-estimates.md)) adds it under memo 8's option A. That adds to the overall deficit; it is not paid for, and the VAT stays 2.88%:

| | FY2029 | FY2030 | FY2056 debt, % of GDP |
| --- | ---: | ---: | ---: |
| Booked plan: overall federal deficit | 2,180.5 | 2,028.5 | 110.83 |
| With the child benefit's February 2029 start (option A) | 2,385.8 | 2,050.2 | 111.50 |
| Added primary spending | 201.4 | 13.5 | |

FY2031 and later change only through interest. The 110% goal is missed by more. No tax is retuned to hide it.

## What one year of the benefit is made of

The cash bridge infers the gross benefit from the booked envelope: **$294.312B a year at 2029 prices** (#524's calibration). That figure splits into what the household rule measures, what the demographic layer measures, and a residual nobody has yet measured. The residual is a named planning allowance, not a saving or a shortfall.

| Part of the $294.3B annual gross | $B | Source | Status |
| --- | ---: | --- | --- |
| Ordinary monthly benefit for the children the CPS represents | 250.892 | Household rule (`afa_child_benefit` + existing credit) | Measured, before newborn months |
| Newborn first-month increment ($2,244 a birth) | 8.195 | Census resident births, calendar 2029, full exposure (#525) | Measured scale, maximum before phase-outs |
| **Residual planning allowance** | **35.225** | Envelope less the two lines above | **Unmeasured.** It stands for reach beyond the CPS (automatic enrollment, the child's own ID), survey under-coverage and the envelope's rounding. Kept explicit |

Two cautions on the residual:
- It is not a reach estimate. Memo 2's 2–4 million added children at $10–20B a year sits inside it as an existing judgment, not a measured partition (#524, "Reach, populations and offsets").
- The newborn line is a maximum. Phase-outs and registration lags lower it, and anything they remove goes back into the residual, not into a saving.

## Lines outside the core envelope

The cash bridge prices these separately (`child_delivery`). They are already in the working February case above, at **$5.2B in FY2029 and $2.5B in FY2030**, and are not in the $294.3B.

| Line (calendar-2030 anchor, nominal) | $B a year | First-year treatment | Overlap to check before booking |
| --- | ---: | --- | --- |
| Child's own ID reach (FAM-1.04) | 2.5 | Monthly from passage | May overlap the residual's reach; count each child-month once |
| Offset and garnishment protection | 2.0 | Monthly from passage | Accrues to particular families; no overlap with the ordinary benefit |
| Territories (Puerto Rico direct; mirror-code territories reimbursed) | 2.0 | Monthly from passage | The CPS excludes the territories, so this is not in the $250.9B; the envelope may or may not include it |
| Records and administration (IRS, SSA) | 1.5 | FY2029 only is new; FY2030 already has a full year | None |
| Safe harbor (FAM-1.06) | 1.0 | At filing, FY2030 | Depends on 2029 advance reconciliation (memo 8) |

## The existing credit the benefit replaces

The 2029 law's credit is **$132.403B for tax year 2029**: $23.991B refundable (an outlay) and $108.412B nonrefundable (a revenue loss). It already combines the child and other-dependent credits, so the separate $5–7B other-dependent saving is not an extra offset (#524).

| How TY2029's old credit is treated | Credit displaced | Refundable / nonrefundable | Booked year |
| --- | ---: | ---: | --- |
| Memo 8 A: prorated, January keeps the old credit | 121.369 (11/12) | 21.991 / 99.378 | FY2030, at filing |
| Memo 8 B: the whole year replaced | 132.403 | 23.991 / 108.412 | FY2030, at filing |
| Memo 8 C: none displaced in 2029 | 0 | 0 / 0 | n/a |

The models keep a net-outlay presentation for the credit. A CBO-style split puts the part of the new benefit that offsets income-tax liability in revenue, and the rest in outlays. Report the split beside the net figures; do not substitute it for them.

## February 2029 cash, by fiscal year (option A)

| Flow | FY2029 | FY2030 | Note |
| --- | ---: | ---: | --- |
| Gross monthly benefit, February–September 2029 | 196.208 | | 8 months × $24.526B |
| January's old credit not displaced (1/12 of TY2029) | | 11.034 | The booked net profile assumed a full-year offset |
| Delivery lines above | 5.213 | 2.485 | |
| **Added to the booked plan (primary spending)** | **201.4** | **13.5** | With interest, the deficit rises by 205.3 and 21.7: the whole-budget table |
| *Memo: gross monthly benefit, October–December 2029* | | *73.578* | *Not added: the booked FY2030 profile already carries it* |
| Of which newborn increment, February registration (#525) | 4.780 | 8.364 | Inside the gross; not added again |

## What is left before a booking

1. **Espen's answer on memo 8.** Option A, B or C sets the FY2029–30 path above.
2. **Payment operations.** The first payment run and any catch-up move cash between months, not the entitlement (the cash estimates' `april_cash_delay` case).
3. **A booking PR** like #529's. Same pattern: FY2029 in `fiscal-fy2029.csv` (FAM-1 priced), the FY2030 carryover in FAM-1's shape, both fiscal engines, the household snapshot and the whole-budget report. Whether FAM-1's 2029 cash needs its own row, as HLT-1E did, depends on whether FAM-1's components already absorb it. Check `fiscal-components.csv` first.

## Reproduce

From the repository root; it reads committed outputs only:

```python
import json
d = json.load(open('models/data/fy2029-cash-estimates.json'))
hh, f = d['household'], d['cases']['february']
gross = f['child']['gross_annual2029_bn']
newborn = 3652067 * 2244 / 1e9                   # NEWBORN.md: calendar-2029 births x the 2029 increment
print(dict(gross=gross, household=hh['survey_afa_gross_bn'], newborn=newborn,
           residual=gross - hh['survey_afa_gross_bn'] - newborn,
           displaced=f['child']['displaced_credit_total_bn'],
           displaced_refundable=f['child']['displaced_refundable_bn'],
           displaced_nonrefundable=f['child']['displaced_nonrefundable_bn'],
           delta=f['child']['delta_net_budget'], delivery=f['child_delivery']))
```

The whole-budget rows come from `fy2029_cash.bridge()` on `models/data/recovery-budget.json`, as [memo 8](../../../secure-floor/memos/8-first-tax-year.md) shows for each option.
