# C43 and HS3: are they under-booked against IRS data?

Role: the check the board asked for (Next, in order, item 3; #695's "For the board"). It tests whether C43, a 45% bracket above $5M, and HS3, gains and dividends taxed as ordinary income above $1M, are booked too low against IRS data. Status: **working estimate, December 17, 2026. It books nothing.** Figures: [`c43-hs3-check.py`](c43-hs3-check.py), built on the IRS top-income model (`models/tools/budget/scenario-app/top_income.py`, [`top-income-thresholds.md`](top-income-thresholds.md)).

## The answer in brief

- **Neither row is under-booked.** #695's figures, about $59B for C43 and $255B for HS3 in FY2040, came from IRS data with a textbook response alone. Put the same IRS base through the published scores of the closest real proposals, and both fall a long way:
  - **C43: booked about right.** It is worth about $10-32B in FY2040, against $22.6B booked.
  - **HS3: booked at or above the top of its range.** It is worth about −$10B to $40B, central about $25-30B, against $45.0B booked.
- **Not counted in #695: the plan's own stack.** HS3 raises the rate on gains above $1M from about 52.8% to 71.4% once Social Security's investment-income tax (SS-2), H1b and the contributions are counted. Near that rate, the evidence says a higher rate on gains brings in little or nothing more (stack note, part 3.2).
- **Recommendation:**
  - Leave both bookings alone for now.
  - Name HS3's downside as a yield risk.
  - Give the HS3-and-G6 pair to the estimation-bias audit (`DEC-2026-12-03-09`): Treasury's score of that package is about a third of what the two rows book together (part 4).
  - Correct the scenario app's two cards, which now tell users the rows look under-booked (part 6).

## 1. What the two rows are and how they were booked

| Row | What | Booked FY2040 / FY2056 | Where the figure came from | Decision |
| --- | --- | --- | --- | --- |
| **C43** | A 45% bracket on taxable income above $5M, 4.4 points over the plan's 40.6% top rate (G3's 39.6% plus C18's point) | $22.6B / $43.3B | REV-SC1, the Talarico scenario's $0.18T over ten years (range 0.10-0.25). The ledger says it is a "scenario figure, not a score" (`models/data/inputs/ledger-cuts.csv` C43; `ledger-revenue.csv` SC1; `legacy/domains/domain-revenue.md`). It grows with top incomes (`fiscal-profiles.csv`) | Espen, October 21, adopted to close D4-B's FY2040 test. The settlement gives $12.3B of it to health (`2-settlement.md`, part 1) |
| **HS3** | Gains and qualified dividends taxed at ordinary rates above $1M of income, 18.6 points (40.6% against 20% plus C18's 2) | $45.0B / $79.5B | A project estimate, $45B ($20-70B), "net of G6, C18 and G9" (`health-cost-review.md` 2.2). Its path is in `fiscal-years.csv`, fitted so FY2040 is $45.0B | `DEC-2026-11-15-17` (health stream c); from January 1, 2029 (`DEC-2026-12-01-02`) |

Neither row has an official score, and neither is in GX's 15% overlap haircut, which covers G11, G6, G9 and H1b. The estimation-bias audit already lists both among the booked revenue with no score (`../../notes/estimation-bias-audit.md`).

## 2. Why the IRS figures in #695 overstate

#695 put IRS income above each line (SRC-6214 to SRC-6216, tax year 2023; EV-FIN-096 to -099) through the elasticity of taxable income (e 0.12-0.40), starting from current law's rates. Three things are missing.

1. **No real score was used to check it.** For the AGI surtax above $100K/$200K, the same method reproduces CBO's published score within 3%. Above $5M it does not. Two JCT scores of surtaxes on very high incomes keep only **39-43% of the model's static revenue**. The elasticity alone keeps about 75-90%. The gap is the response at the very top, where most income is capital gains that people can time:

   | Score | Proposal | FY2031 score | The model's static, same base and year | Yield |
   | --- | --- | --- | --- | --- |
   | JCX-42-21 (SRC-6602), item 6 | 3% on MAGI above $5M | $16.6B | $42.2B | 39% |
   | JCX-46-21 (SRC-6600), Part 2 item 3 | 5% on AGI above $10M, 3% more above $25M | $30.4B | $70.1B | 43% |

2. **Gains need a realization response, not the elasticity of taxable income.** The model is good on wages. The realization response to a rate on gains is larger, and it is the central disagreement in the literature (stack note, part 3.2: about −0.2 to −1.0). With the literature's elasticities alone, HS3 runs from **$115B to $263B** on current law's rates. On the plan's stacked rates it runs from **−$157B to +$194B**. That spread is too wide to settle anything, so the check calibrates to the one official-style score of the same policy:

   | Score | Proposal | FY2033 | The model's static, same base and year | Yield |
   | --- | --- | --- | --- | --- |
   | Treasury, FY2025 Green Book (SRC-6601; proposal text SRC-1802, pp. 79-80) | Gains and qualified dividends at ordinary rates above $1M of taxable income (44.6% top, against 23.8%), **plus gifts and deaths treated as realizations** | $33.8B | $255.1B | 13.2% |

   Treasury's is Biden-era executive-branch analysis, checked as usual (`DEC-2026-10-30-01`). An independent publisher that scored the policy without realization at death found it loses revenue: Penn Wharton Budget Model, 2021, cited here and not yet in the register. That finding points the same way. FY2034's $41.9B is not used, because it includes the first deemed realization of trusts held 90 years.

3. **The starting rate is the plan's, not current law's.** HS3 is stacked on rows that already tax the same gains: G9, C18, H1b, SS-2's 12.4%, the indexed income contributions and the health contribution (stack note, parts 2.1-2.2). Measured from the plan without HS3, it moves gains above $1M from about 52.8% to 71.4%. C43 moves wages above $5M from about 68.3% to 72.7%. Each booked row is otherwise scored on its own, from current law, so both conventions are shown below. The stacked one is HS3's true addition to the plan.

## 3. The rebuilt estimates (FY2040, $B)

**C43** (booked $22.6B). Calibrated to JCT:

| Elasticity e | On its own, from 40.8% | Stacked, from 68.3% | Stacked, from 71.4% |
| --- | --- | --- | --- |
| 0.12 | 28-32 | 22-25 | 21-23 |
| 0.25 (working) | 28-31 | 14-15 | 10-11 |
| 0.40 | 27-30 | 2 | −4 to −5 |

The range is **about $10-32B**: stacked at the working elasticity up to the row on its own. Booked $22.6B sits inside it.

**HS3** (booked $45.0B). Calibrated to Treasury:

| Realization elasticity | On its own, from 27% (H1b's 5% investment-income tax included) | Stacked, from 52.8% |
| --- | --- | --- |
| 0.20 (CRS's long-run bound) | 40 | 30 |
| 0.35 | 40 | 20 |
| 0.50 (the top of Agersnap and Zidar's long-run range) | 39 | 9 |
| 0.70 (Dowd and McClelland, current law) | 38 | −10 |

The range is **about −$10B to $40B**, central about $25-30B. HS3's own column is an upper bound, because Treasury's yield includes realization at death, which the plan books separately as G6. Booked $45.0B is at or above the top of the range.

## 4. Overlaps netted, and what still double counts

- **G6, gains at death.** HS3 is "net of G6": its base here is gains realized in life (SOI), which G6 does not tax. But G6 changes HS3's response. With deferral to death no longer free, the realization response is smaller; that is why the check uses Treasury's package, which has both. The calibration therefore credits HS3 with G6's help, and so it is generous to HS3.
- **The pair, HS3 and G6, may be over-booked together.**
  - Treasury's package is roughly HS3 plus G6 in one score. On the model's base it comes to about **$40B in FY2040**.
  - The plan books **$136.6B** for the two ($45.0B + $91.6B; about $123B after GX's 15% on G6).
  - G6's design may differ from Treasury's: Treasury exempts $5M a person and excludes much more, and G6's exemption is not stated (REV-G6, "scaled (CBO)").
  - The gap is too large to put down to design alone. This is the audit's question, not this check's. It is the opposite of #695's finding.
- **G11 and its tiers (S24: the $10-50M band and the $50M-$1B tier, from FY2031).**
  - Mark-to-market replaces covered households' realized gains with yearly accrued gains. G11 is scored at the gains rate of its own score.
  - The stack note (part 2.3) reads HS3's ordinary rates as applying to the deemed gains too. That would be revenue no row books, and at accrual it would not suffer the realization response.
  - It is not counted here. It rests on the same realization question *Moore* (2024) left open, and for billionaires the stack cap (S04, C1) nets each added point of income tax on their return against the wealth tax (about $7.5B a point in FY2040).
  - Neither C43 nor HS3 is double counted with G11: G11's booked figure does not include their points.
- **C38, carried interest as ordinary income.** C38 already taxes carried interest as ordinary income, so HS3 adds nothing on it. Treasury scores the item at $6.6B over ten years (SRC-6601), under $1B a year, which is too small to change a figure here.
- **C43 and HS3 with each other.** C43's base includes gains above $5M, since HS3 makes them ordinary. Each row takes only its own points (C43 4.4, HS3 18.6), so nothing is counted twice. But C43 on those gains carries the gains response, which the JCT calibration already prices: both JCT bases include gains.
- **The stack cap (S04).** For billionaires the cap nets added income-tax points against HS2. C43 reaches their realized income, a few percent of its base, so about 3-10% of C43 nets away. That is inside the range above.

## 5. Conclusions, and the decision each would change

| Row | Booked FY2040 | Range | Verdict |
| --- | --- | --- | --- |
| C43 | $22.6B | $10-32B (on its own about $29B; stacked about $14B) | **Booked about right.** It sits between the two conventions |
| HS3 | $45.0B | −$10B to $40B (central about $25-30B) | **Not under-booked; somewhat over-booked** at the scorers' yields |

What each would move (`python3 models/tools/goal_cost.py --estimate`; quick estimates, not model runs; booked FY2056 debt is 99.1% of GDP):

| If rebooked to | FY2040 change | FY2040 debt | FY2056 debt |
| --- | --- | --- | --- |
| C43 at about $29B on its own (+$6.6B, 0.0122% of GDP a year from FY2030) | revenue +$6.6B | about −0.1 point | about −0.4 point (to about 98.7%) |
| HS3 at about $25B (−$20B, 0.0369% of GDP) | revenue −$20B | about +0.4 point | about +1.1 points (to about 100.2%): **crosses the 100% goal** |
| HS3 at about $32B (−$13B, 0.0247% of GDP) | revenue −$13B | about +0.3 point | about +0.7 point (to about 99.8%) |
| For scale: #695's figures booked (C43 $59B, HS3 $255B; +$246B, 0.455% of GDP) | revenue +$246B | about −5.2 points | about −13.4 points |

**What decision a different answer would change** (`DEC-2026-11-10-07`):
- **C43:** none now. Either convention moves FY2056 debt by less than half a point, and its label (a scenario figure, not a score) already carries the uncertainty. Leave it open; a JCT score of the plan would settle it.
- **HS3:** the debt goal. HS3 alone could take FY2056 debt over 100% if it yields what the scorers' evidence suggests. A stacked yield near zero, at a realization elasticity of 0.5 or more, would take FY2056 debt to about 101.6%. This is a working-assumption question with a named range, not a defect to fix in a routine PR.
  - **Recommended:** keep HS3 booked at $45B for now, and add it to the yield risks with no backstop, with this range (`2-settlement.md`, part 5; the risk register).
  - Let the estimation-bias audit take up HS3 and G6 together.
  - Any re-estimate downward is a booking that crosses a goal line, so it goes to Espen with its offset, through the lead.
- **Rate design, a point for Espen only if stage G's caps return:** at the plan's stacked rate on gains (71.4%), the evidence puts HS3 at or past the revenue peak. What HS3 buys at the top is fairness of treatment between wages and gains, more than revenue.

## 6. Follow-ups (not done here)

1. **The scenario app's cards.** `top_income.py`'s check reports C43 and HS3 as "booked below the range", and the C43-BRACKET and HS3-GAINS cards' "How it is priced" says they look under-booked. A later app step should calibrate the check to the JCT and Treasury scores, as this note does, or drop the claim. This PR leaves model code alone.
2. **Register the sources' figures as evidence entries** when the audit uses them: SRC-6600, -6601 and -6602 are in the library; Penn Wharton's 2021 analysis, Agersnap and Zidar (2021) and CRS R48562 are cited, not registered.
3. **A joint score** of HS3, G6, G11's tiers, SS-2 and HS2 remains the evidence that would settle this (stack note, part 3.4; REV-G11's stress test).

## Method and limits

- **The base:** `top_income.py` as built in #695. Its tax-year-2023 shape is held, incomes grow with nominal GDP, and lines are indexed to CPI-U. The JCT lines are unindexed, as drafted; Treasury's is indexed from 2024. Tax year 2023 had small gains next to 2021-22. A larger base raises the static figure, but the calibrated yields scale with it.
- **The calibration** carries each score's yield per dollar of the model's static base to the row's own line and rate. It divides out the elasticity response at the score's starting rate and applies it at the row's (`retained()`, stack note part 3.1). That holds the scorer's other responses (timing, shifting, avoidance) at the same share. It also absorbs the baseline difference between the scorer's projection and this model's. JCT's 2021 baseline came after a large gains year, so its yield against this base may be overstated, which would make C43's range high, not low.
- **JCT's starting rate** is taken as 37% on a blend of ordinary income (43.4% with the bill's 39.6% and 3.8%) and gains (28.8%). Treasury's is 23.8% to 44.6%.
- **One year of scores, carried forward to FY2040,** for proposals that differ in detail from C43 and HS3. Ranges here are judgment, not confidence intervals.
- **Households:** not estimated. Both rows fall on the top 1%. Neither changes A2, B3 or F2 materially (the incidence keys: `above450k`, `inv400k`).
