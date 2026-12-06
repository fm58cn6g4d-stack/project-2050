# M1 A: the corporate rows at the official scorer's method

Role: the record of R07-R17 stage 2's batch 2, which books Espen's M1 A (`DEC-2026-12-05-15`) for the two rows the estimation-bias audit sized: G1, the corporate rate, and G5's buyback half (the audit's C1 and C2). Status: **booked, December 6, 2026** (a `re-estimate` row on the debt account). Written by `session_01UQzgBu7n4hEcHcuV2PVbFW` on main at `2a830a3`. The booking plan is memo [R07-R17-stage2-booking-plan](../memos/R07-R17-stage2-booking-plan.md).

## The whole federal budget first

Before this booking: an overall deficit of $2,303.8B in FY2040 (4.25% of GDP); debt held by the public 116.0% of GDP in FY2040 and 113.5% in FY2056. **After it: $2,436.0B in FY2040 (4.50% of GDP); 118.0% in FY2040 and 118.6% in FY2056** ([whole-federal-budget.md](whole-federal-budget.md)). P4, as Espen chose it (`DEC-2026-12-06-01`), was priced on the quick estimate with C1 and C2 at +4.6 points; the full model gives **+5.12**, so P4 now reads about **99.1%** in FY2056, not 98.6%.

## What M1 A means

Espen's words: "official scorer methodology or official scores adjusted for the future and for the circumstances, since pure official scores pulled from published numbers in the past are sometimes outdated". So each row starts from the official scorer's score of the same proposal and is carried to FY2030-39 on the **official scorer's own projection of the base under current law**, not by a flat multiplier.

## G1: the corporate rate from 21% to 28%

| Step | Figure | Source |
| --- | ---: | --- |
| JCT's score of the same proposal (the President's FY2025 budget), FY2025-34 | $881B | CBO, *An Analysis of the President's 2025 Budget* (publication 60814, SRC-6213): JCT's estimate is $469B below Treasury's |
| CBO's corporate receipts, FY2025-34, January 2025 baseline (before the 2025 act) | $4,773B | CBO's published data, `ten_year_budget/annual_fy_2025-01.csv` (US-CBO/cbo-data) |
| CBO's corporate receipts, FY2030-39, February 2026 baseline (current law, the 2025 act included) | $5,533B | `build/fiscal-baseline.csv` (the budget model's own CBO baseline) |
| The base ratio | ×1.159 | |
| **G1 booked, FY2030-39** | **$1,021B** (was $1,650B: Treasury's $1,350B ×1.2) | `models/data/inputs/ledger-revenue.csv` |

**The 2025 act, checked.** The audit expected the 2025 law to narrow the corporate base, so C1 might grow. CBO's February 2026 outlook says the act lowered projected corporate receipts by $352B over 2026-35, while economic and technical revisions raised them by $389B (profits revised up about 7%). Corporate receipts stay at 1.2-1.3% of GDP. So the current-law base is about where it was, and the ratio above carries both. The Tax Foundation's July 2026 *Options for Reforming America's Tax Code 3.0* scores a 28% rate on the post-2025 baseline at $1,410B conventional over 2027-36: an independent publisher that did not find a smaller base either. It is the row's high end; JCT's unadjusted $881B is its low end.

## G5: the buyback tax to 4% and the corporate minimum to 21%

| Half | Before | After | Basis |
| --- | ---: | ---: | --- |
| Buyback tax (and its loophole changes) | Treasury's $166.0B ×1.318 = $218.8B | **$91.6B** | JCT's estimate is $87B below Treasury's (publication 60814): $79.0B, ×1.159 |
| Corporate minimum to 21% | Treasury's $137.4B ×1.318 = $181.1B | $181.1B, unchanged | No JCT gap is named for it; kept until it is scored |
| **G5 booked, FY2030-39** | **$400B** | **$273B** | |

Treasury's split is from `legacy/sources/corporate-revenue-source-check.md`.

## What moved

- **Debt** (the cost-to-the-goals line against main): FY2040 deficit +$132.2B; FY2056 debt +5.12 points (113.50% to 118.62%); FY2040 debt +1.94 points. The quick estimate gave +4.6 (C1 +3.8, C2 +0.8): the base ratio of 1.159 sits below the audit's ×1.2, and C2 here carries the buyback half at JCT's score on the plan's base.
- **The general fund.** As booked, the settlement still closes the general fund in every year from FY2040. Without G24 B's sources it would now be short through FY2056, and the step 7 package at 3.80% is about $136B short at its worst, not $35B. P4 is what closes it, not the health contribution's rate.
- **Households.** The household model spreads part of the corporate tax onto workers, so less of it means more for every fifth. D3 (FY2030-39 average): Q4 +$4,397 (was +$4,089). B3 falls from 9.6% to 9.0%. F2's thinnest year rises from +$133 to +$390.
  - For P4 this matters: B3 on P4 read 10.18% before this booking. With M1 A it should land near 9.5%, under the line, so the guard Espen is asked about (R07-R17.10, memo [R07-R17-stage2-b3-g11](../memos/R07-R17-stage2-b3-g11.md)) may not be needed. It is re-read on the booked rows in batch 10.
- **Account coverage.** G1 and G5 stay placed on corporate receipts (`m1a-official-scores-accounts.csv`). The receipts measure dips about 0.1 point because two placed lines got smaller; the only unplaced receipts are a presentation gross-up and $0.2B of Medicare premiums.
- **The scenario app** now starts P4's sets from the booked path, which carries C1 and C2, so it no longer adds them again: Espen's set reads 99.1%.

## Still owed

- **The rest of M1 A.** Other pre-2025 revenue rows with an official score below Treasury's (G3, whose score has to be taken with G9 on the 2029 baseline; H1b is above), and G10's source. The audit's "owed with them" list.
- **The corporate minimum** (G5's other half) at JCT's score, once it is found.
- **RSK-04's "pre-2025 scores 10% low"** reads on rows now partly at the official score; the register re-run with the package (`DEC-2026-12-04-30`) should drop that part for G1 and G5.
