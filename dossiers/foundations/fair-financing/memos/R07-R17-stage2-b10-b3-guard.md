# Memo R07-R17 stage 2, batch 10: the B3 guard, booked at zero

Role: the booking memo for batch 10 of [the booking plan](R07-R17-stage2-booking-plan.md): the B3 guard as Espen chose it (`DEC-2026-12-06-13`, option A through the earned income credit), sized on the booked rows. Status: **booked, December 8, 2026: the tier is in the household model at a rate of 0; no figure moves.** The contingency sizing in part 4 is a scratch run, not a booking. [`R07-R17-stage2-b10-b3-guard-pricing.py`](R07-R17-stage2-b10-b3-guard-pricing.py), beside this memo, reproduces parts 1 and 4. Written by `session_01UQzgBt7rkeNyN2cU7cDEwN` on `claude/r07-r17-stage2-b3-guard` (batches 7-9 booked, head `d8c9902c`).

## The whole federal budget first

With batches 2-9 booked, the federal government runs an overall deficit of **$1,874.2B in FY2040 (3.46% of GDP)**. Debt held by the public is **110.0% of GDP in FY2040 and 95.3% in FY2056**, under the goal of 100% (`DEC-2026-12-03-01`) and 0.3 points above the 95% aim (`DEC-2026-12-05-11`) (`python3 models/tools/goal_cost.py` on this branch). This batch moves none of it.

| Item | FY2056 debt |
| --- | ---: |
| Booked through batch 9 | 95.34% |
| The B3 guard as booked here (rate 0) | **+0.00** |
| The guard at the b3-g11 memo's 0.5% rate, if it were ever switched on (part 4) | about +0.50 |

## Plainly: the guard is decided and wired, and sized at zero

**The tier Espen chose is now in the household model, at a rate of 0.** It is sized at zero because **B3 reads 9.1% on the booked rows** (9.07% to two places), under its 10% line. That leaves **about 0.9 points of headroom.** Option A said "sized in batch 10 on the booked rows to bring B3 to 10%", and on the booked rows B3 is already there, so the size is zero. `DEC-2026-12-06-13` foresaw this ("after M1 A it may be small or zero").

**If B3 later reaches 10% or more, it has crossed a goal line, and that goes to Espen** (`DEC-2026-12-04-36`: "Crossing any goal line always comes to Espen"). Part 4 gives the rate that would then be needed. **No one turns the rate up without Espen's decision**, even though the change is one number.

## 1. B3 on the booked rows

**The goal.** B3 (`DEC-2026-12-01-06`, kept at 10% by `-16`, its line at 3% of income by `DEC-2026-12-04-08`): no more than 10% of working-age households without children in the bottom four fifths lose more than 3% of their income on the household test, on the FY2030-39 average.

**The reading.** The household tools on this branch (`models/bookings/household_distribution.py`, which `goal_cost.py` and `goals.csv` read): **9.1%, goal met**; 37.9% of the group lose something, and 16.8% lose more than 2%.

**By year.** B3 is measured on the decade average, so a single year's figure is a different reading, not the goal. Read each year on its own (every household row weighted by its own year path, the 3% line drawn on that year's income), the group's losses come late in the decade:

| FY | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B3 that year | 0.2% | 0.3% | 0.5% | 4.5% | 13.7% | 11.2% | 12.2% | 13.5% | 13.9% | 14.2% |

- On FY2035-39 alone B3 reads **13.2%**, over the line. The goal is read on FY2030-39 (`DEC-2026-12-04-07`), where the light early years pull the figure down. So the 0.9-point headroom is a property of the decade average, not of the mature years.
- **The losses start before FY2035, not at it.** The health contribution's waves (row HCUwg, before the January 2035 endpoint) reach the group in FY2033-34 and peak in FY2034, the year before the full contribution and the VAT begin. The b3-g11 memo said the losses come from FY2035; this reading moves that to FY2033.
- These year readings do not average to 9.1% (their mean is 8.4%): a household's average loss over the decade can cross 3% of its income even where most single years do not, and the reverse. Five rows added outside D3's scenario have no year path of their own and are held flat.

## 2. Why the guard sizes to zero: from 10.18% to 9.1%

The b3-g11 memo priced the guard on P4 as a quick estimate: B3 booked at 9.65%, 9.86% with P4's surtax, **10.18% with the trims too**. It sized the guard to close that 0.18-point crossing. Since then each batch has been booked and rerun. The household-distribution note, as each batch left it, gives the path (one decimal, so each step is within ±0.05 points):

| Step | B3 after it | Move | In the b3-g11 memo's 10.18%? |
| --- | ---: | ---: | --- |
| Booked before stage 2 (the memo's starting point) | 9.6% (9.65%) | | yes |
| Batch 2, M1 A: G1 and G5 at JCT's scores; less corporate tax reaches wages | 9.0% | **−0.6** | **no** (the memo said it "should fall a little") |
| Batch 3, the audit's C7: the child benefit at the outside score | 8.9% | −0.1 | no |
| Batch 3b, the child care and long-term care delays | 8.8% | −0.1 | no |
| Batch 4, the states' payment | 8.7% | −0.1 | no |
| Batch 5, the other decided items | 8.7% | 0.0 | no |
| Batch 6, P4's top-end measures (the surtax from FY2037, a third point, G11's band and tier) | 8.8% | +0.1 | yes: the memo had +0.21 |
| Batches 7-9, P4's trims | **9.1%** | +0.3 | yes: the memo had +0.32 |

**What this shows.** The P4 steps the memo counted came in about as it priced them (+0.4 booked against +0.53). The difference is the starting point: **the corrections and decided items booked in batches 2-5 lowered B3 by about 0.9-1.0 points**, most of it M1 A, and the memo's 10.18% did not include them. Batch-by-batch attribution is an estimate at the note's one-decimal precision; the household tools were not rerun commit by commit for this memo.

## 3. The tier as booked, and how to switch it on

**What is booked** (`models/tools/household/rules.py`, `inc1_upper_tier`, parameters in `INC1_UPPER`; MOD-household 0.16.0):

| Part of the design (`DEC-2026-12-06-13`) | As booked |
| --- | --- |
| Who | Working-age tax units (no head or spouse 65 or older) with no qualifying child (the earned income credit's own test: under 19, or a student under 24) |
| From | Tax year 2035 (`first_tax_year`), when the health contribution and the VAT start; carried by the row's year profile, as the model's other 2035 items are |
| Amount | **`rate` = 0.0** (booked) of each worker's pay, head and spouse each, up to **$20,000** (`pay_cap`) |
| Phase-out | Straight line from **$90,000 to $130,000** of AGI (`po_start`, `po_end`), **$180,000-260,000 joint** |
| Indexing | 2026 dollars, indexed as the earned income credit's amounts are (chained CPI-U, sec. 32(j), $10 steps): in the model's 2029 terms $21,420, $96,430 and $139,290 |
| Channel | Refundable, claimed on the earned income credit's line and Schedule EIC, with W-2 matching; no new form |
| Relation to INC-1.01 | A separate tier beside the 2021 childless credit's phase-in. It does not change `inc1_childless_eitc` (memo B3-levers: a bigger childless credit misses the losers, who earn too much) |

**Proof that it moves nothing.** At rate 0 the rule returns 0 for every unit, and no incidence key, row or budget line reads it. The household results rerun at 0.16.0 differ from 0.15.0 only in the header (version and code hash), and `run-all.sh --write` changed no generated figure. A test (`test_household.py`, `test_inc1_upper_tier`) checks the booked rate is 0 and checks the tier's shape at 0.5%: the pay cap per worker, the joint phase-out, the age and child tests.

**What switching it on takes.**
1. **Espen's decision first** (`DEC-2026-12-04-36`), with the rate from part 4.
2. Set `INC1_UPPER["rate"]` in `rules.py`. In the household model that is one number.
3. For B3 and the budget to see it, the same PR adds what the tier cannot carry at zero (a key on an all-zero base would divide by zero, and a zero row would change D3's row count): a key in `keys.csv` (`rule:inc1_upper_tier`), a row in `incidence-rows.csv` with a profile from FY2035 in `incidence-phase-in.csv`, and the budget line for its cost with its debt-account row. A tier paid on the tax-year-2035 return reaches households in early 2036; part 4 counts it from FY2035, as the b3-g11 memo did, which slightly overstates its FY2035 cost.

## 4. If B3 crosses: the contingency rate and its cost

Not booked; for the decision if it ever comes. The tier is switched on in the scratch run through the model's own rule, from FY2035, and its cost grows with GDP. It reaches **95% of the B3 group's households** in Q1-Q4.

**The tier at a few rates, on the booked rows:**

| Rate (most a worker gets, 2026 $) | B3 | Cost FY2035 | Cost FY2040 | % of GDP (VAT points) | Debt FY2040 | Debt FY2056 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 (booked) | 9.07% | | | | | |
| 0.25% ($50) | 8.94% | $4.7B | $5.7B | 0.011% (0.09) | +0.06 | +0.25 |
| **0.5% ($100), the memo's** | **8.85%** | $9.5B | **$11.4B** | 0.021% (0.18) | +0.13 | **+0.50** |
| 1% ($200) | 8.65% | $19.0B | $22.8B | 0.042% (0.35) | +0.26 | +1.00 |
| 2% ($400) | 8.28% | $37.9B | $45.6B | 0.084% (0.71) | +0.52 | +2.00 |

The 0.5% row reproduces the b3-g11 memo's $11.3B and +0.50 points.

**Near the line, each 0.1 point of B3 costs about $5.1B in FY2040 (0.0095% of GDP) and about +0.23 points of FY2056 debt.** The effect thins as the rate rises: the first 0.25% of rate buys 0.13 points of B3, while the step from 1% to 2% buys 0.37 points, about 0.09 per 0.25%.

**The rate needed if B3 crossed.** Nobody knows today what would push B3 over, so as a stand-in every loss in the group is scaled up until B3 reads just over the line, then the tier's rate is found that brings it back to 10%:

| If B3 read | Rate back to 10% | Most a worker gets (2026 $) | Cost FY2040 | Debt FY2040 | Debt FY2056 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10.1% | 0.24% | $48 | $5.5B (0.010% of GDP) | +0.06 | +0.24 |
| 10.2% | 0.50% | $100 | $11.4B (0.021%) | +0.13 | +0.50 |
| 10.5% | 1.13% | $225 | $25.7B (0.047%) | +0.29 | +1.13 |

All are far below the fallback's trigger of about 2 VAT points (`DEC-2026-12-05-12` (a)). A real crossing would come from particular rows, not from every loss at once, so the rate it needs could differ from these.

## 5. The margin, and what could use it up

The 0.9-point headroom is not large against what has moved B3 so far: M1 A alone moved it 0.6 points, and the trims 0.3.

**Batch 11 books nothing new** (the booking plan: its debt-account row is "none, or approval"). Its reconciliation can still move B3 a little either way. As far as can be told from the plan, these are the movements that touch the household rows:
- **The health contribution's rate path.** Booking plan question 1 (`DEC-2026-12-06-03`): the plan books the held path; if Espen chose the rule run on the re-founded share instead, the contribution's household row (HCUg) would change. **That row carries most of the group's losses: B3 reaches 10% if HCUg is about 11% larger** ($5.16T over FY2030-39 booked).
- **The trims' household rows.** Batches 7-9 mapped each trim to a household row (AI-4 held out, LAB-10 at its run rate, LAB-9 halved). If the final reconciliation against 98.6% changes a trim's size, its row moves too; the trims together moved B3 +0.3.
- **The board's figures and the snapshot ledger** follow the final booked ledger; with no new booking they should not move B3.
- Outside batch 11: **the VAT.** B3 reaches 10% if the VAT row is about 32% larger, roughly the booked 2.88% rate rising to 3.8%.

RF-015's FY2035-39 general-fund gap is reported in batch 11, not booked, so it does not move B3.

## 6. What this route costs: EITC-level compliance review for middle-income filers

`DEC-2026-12-06-13` asks this memo to state it. Running the guard through the earned income credit uses machinery that exists (`DEC-2026-11-13-08`): the same return line, Schedule EIC, W-2 matching and no new form. It also brings that machinery's review to filers it has never reached.

**The earned income credit's record.** Treasury estimates that **27.3% of EITC payments in FY2024 were improper, $15.9B of $58.4B**, after 32.0% in FY2022 and 34.3% in FY2023 (Treasury, Agency Financial Report FY2024, https://home.treasury.gov/system/files/266/Treasury-FY-2024-AFR-111524.pdf). The Treasury Inspector General for Tax Administration restates the figures and notes that the rate "has been consistently above 22 percent despite the IRS's efforts" (TIGTA, OIG-25-027, June 2025, https://oig.treasury.gov/system/files/2025-06/OIG-25-027-%28Web-copy%2C-508%29.pdf). The estimate is Biden-era executive-branch analysis, checked as usual (`DEC-2026-10-30-01`), and the independent inspector general supports it. An "improper" payment includes claims that could not be documented, not only overpayments.

**What the tier would bring to middle-income filers:**
- **Review at the credit's line.** A tier claimed on the earned income credit's line falls inside the IRS's EITC screens. Those screens include the pre-refund hold: the PATH Act of 2015 requires the IRS to hold refunds on returns claiming the credit until mid-February. Under the tier, filers up to $130,000 ($260,000 joint) would see their whole refund held for a credit of at most about $100 at the memo's rate.
- **Audit exposure.** EITC claims are among the IRS's most-examined, mostly by correspondence audit of low-income filers. The tier would add millions of returns in the third and fourth fifths to that pool (it reaches 95% of the B3 group).
- **What limits it.** The tier has no qualifying-child test. That test is the credit's main documentation problem, and the tier does not inherit it: its amount rests on pay the IRS already sees on W-2s, and on AGI. The risk that remains is self-employment earnings, which no W-2 confirms, and the phase-out band, where misreported AGI moves the amount.
- **The design lens** (`DEC-2026-11-09-13`: guide, don't police; accept imperfect targeting, correct through monitoring). A small credit that draws the EITC's policing is a poor trade under that lens. If the tier is ever switched on, it should be paired with an instruction that it does not trigger the PATH Act hold or EITC-specific examination on its own, or else be counted on W-2 wages only. Either is a design choice for that later decision. Neither is booked here.

## What would change this

- **B3 crossing 10%** for any reason (part 5's movements, a later booking, a new survey year): the tier is ready, the rate is in part 4, and the decision goes to Espen (`DEC-2026-12-04-36`).
- **Reading B3 on FY2035-39** instead of the decade average (13.2% today, `DEC-2026-12-04-07` settled it on FY2030-39). On that reading the guard would be needed now: about 3.2 points to close, well past the rates in part 4.
- **Sampling.** B3 counts survey households across a line; no sampling interval is computed for it, and 0.9 points may be within the survey's noise for this group.
- **Timing.** Counting the tier from FY2036 (when tax-year-2035 refunds are paid) instead of FY2035 would lower its debt cost and weaken its effect on the decade average.

## How it was measured, and its limits

- **Part 1** reads B3 exactly as `household_distribution.py` does, on this branch after `run-all.sh --write` (9.068%). The by-year readings reweight each row by its own year path, as `B3-levers-pricing.py` read FY2035-39.
- **Part 2** reads the B3 line of `notes/household-distribution.md` at each batch's commit (one decimal).
- **Part 4** switches the booked rule on in a scratch run (2029 units at full effect, from FY2035, cost grown with GDP). The debt effects are `goal_cost.py --estimate`'s arithmetic on each year's cost (a quick estimate, not a model run). Static, at full take-up.
- No adopted input or booked figure changes. The debt account carries batch 10's row at 0.00 (`#9910`, a placeholder for the PR number).
