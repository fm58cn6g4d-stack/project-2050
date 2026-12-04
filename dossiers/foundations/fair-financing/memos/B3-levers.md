# Memo B3-levers: ways to bring working-age households without children to the B3 goal

Role: a short options memo for Espen on B3's lever, asked for on December 3 (Espen's answer 4c to the Fable review: "a short memo of B3 lever options now"). Status: **options, not a decision; nothing is booked.** Written December 3, 2026 by `session_01UQzgBv9Bv2Fd9iUHvzPcTN` on main at `1fec2a4`. Priced in a scratch run of the household tools (`B3-levers-pricing.py`, beside this memo), which reads the booked model and changes no input or output.

**The goal.** B3 (`DEC-2026-12-01-06`, kept at 10% by `-16`): by FY2035, no more than 10% of working-age households without children in the bottom four fifths (Q1-Q4) lose more than 2% of their income on the household test.

**Update, December 4: B3's line is now 3% of income** (`DEC-2026-12-04-08`; Espen: "move B3's line to 3%"). On it the booked plan reads **9.6%** on the FY2030-39 average, so the goal is met without a lever ([household-distribution.md](../notes/household-distribution.md)). The options below were priced on the 2% line and are kept as a record. Both questions at the end are answered (December 4).

- As booked, **18.1%** do on the way B3 is measured now: the FY2030-39 average ([household-distribution.md](../notes/household-distribution.md)).
- Read on **FY2035-39**, the years the goal's wording points to, **22.1%** do. The health contribution and the VAT both start in 2035, so the later years are harder for this group, not easier.

Nothing in the plan aims at the gap yet; R12 was to price it.

**Why this group loses.** In Q1-Q4 they pay the new contributions (−$5,037 a year on average, mostly the health contribution) and the VAT (−$2,275). They get fewer of the benefits aimed at children, care and old age: services +$840, against +$12,293 for families with children. Most of the losers are in the third and fourth fifths: workers too well paid for the earned income credit, who pay the health contribution's full rate.

## The whole federal budget first

As booked, the federal government runs an overall deficit of $2,154.8B in FY2030 (5.76% of GDP) and $2,303.8B in FY2040 (4.25%). Debt held by the public is 116.0% of GDP in FY2040 and **113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)).

Espen's December 3 debt goal (answer 1a, being recorded on `claude/dec-round-dec3`) is **under 100% of GDP by FY2056, with 110% as a milestone**. The booked plan is 13.5 points above that goal. Every option below adds to borrowing, so every one widens the gap unless something else pays for it. None is paid for here.

| Option | Deficit change, FY2030 | Deficit change, FY2040 | FY2029-35 total | Debt, FY2040 | Debt, FY2056 | Points above the under-100% goal, FY2056 | Cost, % of GDP (FY2040) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Booked plan | (base) | (base) | (base) | 116.0% | 113.5% | 13.5 | |
| 1. Bigger childless earned income credit | +$75.3B | +$151.8B | +$546B | 118.3% | 119.3% | 19.3 | 0.20% |
| 2. Worker credit for workers without a child | +$143.4B | +$289.2B | +$1,040B | 120.3% | 124.5% | 24.5 | 0.38% |
| 2L. The same, larger | +$240.6B | +$485.3B | +$1,745B | 123.2% | 131.9% | 31.9 | 0.64% |
| 3. Health contribution allowance for households without a child, from 2035 | none | +$143.5B | +$74B | 117.3% | 118.6% | 18.6 | 0.22% |
| 4. A smaller credit (2s) and the allowance (3) together | +$106.1B | +$357.6B | +$844B | 120.5% | 126.7% | 26.7 | 0.51% |
| 5. The two small levers already named: the wider C2 and a doubled VAT rebate | none | +$125.6B | +$45B | 117.1% | 117.4% | 17.4 | 0.20% |

Deficit changes include the interest on the added debt, rolled on the booked path's own average interest rates. Costs grow with nominal GDP from the first year. All are general-fund costs, and the general fund's margin worsens by the cost itself (a margin, not a surplus).

## The household tests

| Option | B3, FY2030-39 average (as measured now; goal 10%) | B3, FY2035-39 | Lose at all (FY2030-39) | Reached in the B3 group | D3, FY2030-39 average, $ a household a year: Q1 / Q2 / Q3 / Q4 / Q5 | F2: Q4 in FY2030 (the booked plan's thinnest year) | A2 (FY2040, Q1-Q4 workers ahead) |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Booked plan | **18.1%** | **22.1%** | 38.1% | | | +$133 | 81.6% |
| 1. Bigger childless credit | 17.4% | 21.3% | 35.0% | 42% | +362 / +1,231 / +691 / +380 / +173 | +$461 | 82.5% |
| 2. Worker credit | **10.0%** | 13.2% | 20.8% | 89% | +324 / +1,201 / +1,871 / +1,740 / +442 | +$1,638 | 87.9% |
| 2L. Worker credit, larger | **7.1%** | **9.4%** | 13.6% | 94% | +445 / +1,799 / +2,930 / +3,155 / +1,065 | +$2,861 | 90.5% |
| 3. Health allowance from 2035 | 14.5% | 17.2% | 33.9% | 82% | +11 / +277 / +477 / +466 / +459 | +$133 | 84.7% |
| 4. Credit 2s and allowance | 11.6% | 13.8% | 23.8% | 95% | +306 / +1,270 / +1,920 / +1,580 / +727 | +$1,097 | 87.6% |
| 5. Wider C2 and doubled VAT rebate | 17.3% | 21.1% | 36.3% | 79% | +295 / +408 / +411 / +222 / +75 | +$133 | 83.7% |

- D3's columns are the change from the booked plan.
- F2 stays met under every option, because each only adds to households.
- "Reached" is the share of the B3 group's households that receive anything from the option in FY2030-39.
- The FY2035-39 reading reweights every booked row by its own year path and draws the 2% line on FY2036-37 income. It reproduces the published fifth averages for those years exactly.

## The options

1. **A bigger childless earned income credit.** INC-1.01 already makes the 2021 credit permanent ($1,502 in 2021 dollars). This option doubles it to about $3,000, holds it to $25,000 of income and phases it out by about $45,000 (2021 dollars). It is the familiar tool and runs through the IRS's existing credit. But it reaches the wrong people for B3: most losers earn too much for it. B3 moves less than a point. **Not a B3 lever.**

2. **A worker credit for workers without a qualifying child.**
   - **Design:** a refundable credit of 7.65% of each earner's pay up to $25,000 (at most $1,913 each), phased out between $70,000 and $100,000 of income ($140,000-$200,000 joint), in 2026 dollars, from 2030. In effect it refunds the worker's payroll tax on the first $25,000, through withholding or the return.
   - **Result:** it meets 10% on the decade average, but not in FY2035-39 (13.2%).
   - **2L, the larger version** (10% of pay up to $30,000, phased out over $75,000-$120,000): **the only option that meets 10% on both readings.** It costs 0.64% of GDP and adds 18 points to FY2056 debt, more than the whole 13.5-point gap to the debt goal.
   - **2s, the smaller version** (pay to $20,000, phased out over $60,000-$90,000): 13.1% and 16.4%, for about a quarter less than option 2.
   - **Burden:** it uses pay the IRS already sees on W-2s. Its phase-out adds about 6 cents a dollar (option 2) over $70,000-$100,000. That is above the 200%-of-poverty band that INC-5.02's 65-cent rule protects.

3. **A health contribution allowance for households without a child.** The first $15,000 of each adult's income is not charged by the health contribution's base rate. It applies only where no qualifying child is in the tax unit, from the contribution's January 2035 start.
   - It aims at the charge that makes this group lose, and at about half option 2's cost it closes about half as much (17.2% in FY2035-39).
   - Burden: one subtraction on a charge already computed from the return.
   - **It lowers the health fund's own receipts.** It is priced here as if the general fund made that up. If the fund's rate rule (G27 A) made it up instead, the rate would rise about half a point (about $56B a quarter point in FY2040), and other payers would carry it.
   - The same allowance for every household costs about half as much again ($178.8B in FY2040) and moves B3 no further.

4. **The smaller credit and the allowance together.** The credit covers FY2030-34, when nothing else reaches this group. In the mature years the two add up. It reaches more of the group than any other option (95%) but reads 13.8% in FY2035-39, still short.
   - A bridge (2s until 2035, then the allowance alone) costs the same as option 3 from FY2035. In the mature years it reads as option 3 does.

5. **The two small levers already on the list:**
   - the wider C2, the worker transition credit for individual-market workers (`DEC-2026-12-01-07` chose the narrow one);
   - the VAT rebate doubled to $300 an adult a point, with G30's phase-out tested on FY2040 income and adult dependents counted, as the booked rebate does it.

   Together they move B3 by about a point or less. Each may be worth its own case, but **neither is a B3 lever.**

**What it costs per point.** In the mature years (FY2040 cost against the FY2035-39 reading), options 2, 2L and 3 all cost about $23-27B a year for each point of B3 closed. Options 1 and 5 cost $100-140B. On the decade's total the allowance looks cheaper (about $140B a point, against $210-260B for the credits), but only because it is charged for half the window. No option is a bargain. Closing 12 points in the mature years costs about 0.65% of GDP a year.

## Recommendation

1. **Settle how B3 is read first.** On FY2035-39 the gap is 12 points, not 8, and that is the reading the goal's wording ("by FY2035") points to.
2. **Weigh B3 against the debt goal, not on its own.** B3 at 10% costs 0.4-0.65% of GDP a year, which would use up all of the 13.5 points the plan is above the under-100% goal in FY2056. Only option 2L meets B3 on both readings, and nothing in the plan pays for it.
3. **If a lever is to be worked up now,** option 4 (the smaller credit with the allowance) covers every year at a middle cost. Option 3 alone is the cheapest way to make a real dent. Neither reaches 10%.

Nothing should be booked until its cost to the under-100% goal has a named offset. Recorded decisions stand: whether 10% is still the right level, given the cost, is Espen's call.

## How it was priced

- **Method.** Each option is an amount for each tax unit on the household model's 2029 survey units. It is added to the booked household changes that [household-distribution.md](../notes/household-distribution.md) uses, on the same 2% line.
- **Checks.** The booked B3 (18.1%) and A2 (81.6%) are reproduced exactly before any option is added. Costs total each tax unit's amount at its own survey weight; the same formula gives $15.4B for the booked childless credit (INC-1.01) in 2029 terms, against the secure floor's $14.9-15.2B in FY2031-32 (`dossiers/secure-floor/6-cost.md`).
- **Indexing.** Credit amounts are set in 2026 or 2021 dollars, indexed to prices to 2029, and then grow with income per household. Against price indexing, this slightly overstates the later years.
- **Year paths.** Options 3 and 5 follow their rows' own year paths: the health contribution's (`HCUg`) and the VAT rebate's (`VATRg`). The wider C2 follows the worker transition credit's booked path, scaled by the two groups' credit bases, with its after-window years: in full through calendar 2044, down a fifth a year over 2045-48, and none from FY2050.
- **Limits.** The pricing is static and on survey households, as the household tests are: no change in work or take-up, and full take-up of every credit.
- No option changes any adopted input or booked figure.

## Questions for Espen

1. Should B3 be read on FY2035-39 (22.1% today), as its wording says, or on the FY2030-39 average (18.1%), as it is now measured? **Answered: the FY2030-39 average** (`DEC-2026-12-04-07`; Espen: "8 stays as today (over fy30-39)").
2. Given that 10% costs 0.4-0.65% of GDP a year against the under-100% debt goal, should B3 stay at 10%? **Answered: the goal stays 10% and the line moves to 3% of income** (`DEC-2026-12-04-08`); on it the booked plan reads 9.6%, so no lever is needed.
3. Which option, if any, should be worked up for booking: 2, 2L, 3 or 4?
4. Should the choice wait for the R07-R17 batch, so that its offset is chosen with it?
