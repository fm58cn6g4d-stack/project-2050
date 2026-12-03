# Memo B3-levers: ways to bring working-age households without children to the B3 goal

Role: a short options memo for Espen on B3's lever, asked for on December 3 (Espen's answer 4c to the Fable review: "a short memo of B3 lever options now"). Status: **options, not a decision; nothing is booked.** Written December 3, 2026 by `session_01UQzgBv9Bv2Fd9iUHvzPcTN` on main at `1fec2a4`. Priced in a scratch run of the household tools (`B3-levers-pricing.py`, beside this memo), which reads the booked model and changes no input or output.

**The goal.** B3 (`DEC-2026-12-01-06`, kept at 10% by `-16`): by FY2035, no more than 10% of working-age households without children in the bottom four fifths (Q1-Q4) lose more than 2% of their income on the household test. As booked, **18.1%** do (38.1% lose something) ([household-distribution.md](../notes/household-distribution.md)). Nothing in the plan is aimed at closing the gap yet; R12 was to price it.

**Why this group loses.** In Q1-Q4 they pay the new contributions (−$5,037 a year on average, mostly the health contribution) and the VAT (−$2,275), and get fewer of the benefits aimed at children, care and old age (services +$840, against +$12,293 for families with children). The losers are mostly in the third and fourth fifths: workers too well paid for the earned income credit and paying the full health contribution rate.

## The whole federal budget first

As booked, the federal government runs an overall deficit of $2,154.8B in FY2030 (5.76% of GDP) and $2,303.8B in FY2040 (4.25%). Debt held by the public is 116.0% of GDP in FY2040 and **113.5% in FY2056**, against the debt goal Espen set on December 3 (answer 1a, being recorded on `claude/dec-round-dec3`): **under 100% of GDP by FY2056, with 110% as a milestone** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). Every option below adds to borrowing, so every one widens that gap unless something else pays for it. None is paid for here.

| Option | Deficit change, FY2030 | Deficit change, FY2040 | FY2029-35 total | Debt, FY2040 | Debt, FY2056 | Cost, % of GDP (FY2040) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Booked plan | (base) | (base) | (base) | 116.0% | 113.5% | |
| 1. Bigger childless earned income credit | +$54.3B | +$109.5B | +$394B | 117.7% | 117.7% | 0.15% |
| 2. Worker credit for workers without a child, sized to the goal | +$103.4B | +$208.5B | +$750B | 119.1% | 121.4% | 0.28% |
| 2s. The same, smaller | +$76.5B | +$154.4B | +$555B | 118.3% | 119.4% | 0.20% |
| 3. Health contribution allowance, households without a child, from 2035 | none | +$103.5B | +$53B | 117.0% | 117.2% | 0.16% |
| 4. Bridge: option 2s for FY2030-34, then option 3 | +$76.5B | +$125.3B | +$516B | 118.0% | 118.3% | 0.16% |
| 5. The two small levers already named: wider C2 and a doubled VAT rebate | none | +$104.2B | +$38B | 116.9% | 116.7% | 0.16% |

Deficit changes include the interest on the added debt (rolled on the booked path's own average rates). Costs grow with nominal GDP from the first year. All of them are general-fund costs; the general fund's margin worsens by the cost itself (a margin, not a surplus).

## The household tests

| Option | B3: lose over 2% (goal 10%) | Lose at all | Reached in the B3 group | D3, FY2030-39 average, $ a household a year: Q1 / Q2 / Q3 / Q4 / Q5 | F2: Q4 in FY2030 (the booked plan's thinnest year) | A2 (FY2040, Q1-Q4 workers ahead) |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| Booked plan | **18.1%** | 38.1% | | | +$133 | 81.6% |
| 1. Bigger childless credit | 17.4% | 35.0% | 42% | +362 / +1,231 / +691 / +380 / +173 | +$461 | 82.5% |
| 2. Worker credit, sized | **10.0%** | 20.8% | 89% | +324 / +1,201 / +1,871 / +1,740 / +442 | +$1,638 | 87.9% |
| 2s. Worker credit, smaller | 13.1% | 25.9% | 86% | +295 / +993 / +1,443 / +1,115 / +268 | +$1,097 | 86.0% |
| 3. Health allowance from 2035 | 14.5% | 33.9% | 82% | +11 / +277 / +477 / +466 / +459 | +$133 | 84.7% |
| 4. Bridge | 12.8% | 28.4% | 95% | +147 / +734 / +1,141 / +979 / +583 | +$1,097 | 84.7% |
| 5. Wider C2 and doubled VAT rebate | 17.0% | 36.0% | 84% | +289 / +431 / +481 / +292 / +94 | +$133 | 84.0% |

D3's columns are the change from the booked plan. F2 stays met under every option: each only adds to households. "Reached" is the share of the B3 group's households that receive anything from the option in FY2030-39.

## The options

1. **A bigger childless earned income credit.** INC-1.01 already makes the 2021 credit permanent ($1,502 in 2021 dollars). This doubles it to about $3,000, holds it to $25,000 of income and phases it out by about $45,000 (2021 dollars). It is the familiar tool and runs through the IRS's existing credit, but it reaches the wrong people for B3. Most losers earn too much for it, so B3 moves only to 17.4%. **Not enough alone.**

2. **A worker credit for workers without a qualifying child.** A refundable credit of 7.65% of each earner's pay up to $25,000 (at most $1,913 each), phased out between $70,000 and $100,000 of income ($140,000-$200,000 joint), in 2026 dollars, from 2030. It is in effect a refund of the worker's payroll tax on the first $25,000, paid through withholding or the return. **It is the only single option that reaches 10%,** and it does so on the decade's average. It is also the most expensive: 0.28% of GDP, adding about 8 points to FY2056 debt. The smaller version (2s: pay to $20,000, phased out $60,000-$90,000) reaches 13.1% for about a quarter less.
   - Burden: it uses earnings the IRS already sees on W-2s. Its phase-out adds about 6 cents a dollar over $70,000-$100,000, above the 200%-of-poverty band that INC-5.02's 65-cent rule protects.

3. **A health contribution allowance for households without a child.** The first $15,000 of each adult's income is not charged by the health contribution's base rate. It applies only where no qualifying child is in the tax unit, from the contribution's January 2035 start.
   - **It is the cheapest per point of B3:** about $100B over FY2030-39 for each point, against about $150-180B for options 2 and 2s. It aims at the charge that makes this group lose.
   - On B3's current reading it reaches only 14.5%, because it starts halfway through the FY2030-39 window that B3 is averaged over (see the question below).
   - Burden: one subtraction on a charge already computed from the return.
   - **One caution: it lowers the health fund's own receipts.** It is priced here as if the general fund made that up. If the fund's rate rule (G27 A) is left to make it up instead, the rate would rise about 0.4 points (about $56B a quarter point in FY2040), and other payers would carry it.
   - The same allowance for every household (option 3 for all) costs about half as much again ($128.9B in FY2040) and moves B3 no further (14.5%).

4. **A bridge: option 2s while the contribution is not yet charged, then option 3.** It covers the early years with the credit and the mature years with the allowance. It reaches more of the group than any other option (95%) and costs the same as option 3 from FY2035. B3 reads 12.8% on the decade average.

5. **The two small levers already on the list.**
   - The wider C2: the worker transition credit for individual-market workers (`DEC-2026-12-01-07` chose the narrow one).
   - The VAT rebate doubled to $300 an adult a point, with G30's same phase-out.

   Together they move B3 to 17.0%. Each is worth its own case (the wider C2 for individual-market workers, the rebate for the VAT's effect on the bottom fifths), but **neither is a B3 lever.**

## A question to settle first: when is B3 read?

The goal says "by FY2035". The household test reads it on the **FY2030-39 average** against FY2034-35 incomes, the D3 window, as the Fable review also noted. Two consequences:
- The health contribution and the VAT start in 2035, so half the window carries neither the charges that make this group lose nor any 2035 remedy. A lever that starts with the charge (option 3) is counted at about half its weight.
- Read on FY2035-39, or on FY2035 itself, option 3 would close more of the gap than the 14.5% shown here. The tool cannot yet read B3 one year at a time for each household, so I have not measured how much more.

**My recommendation.** First decide how B3 is read. If it is read from FY2035, start with option 3, the cheapest lever aimed at the cause, and have the household tool report B3 by year to see whether it reaches 10%. If B3 must be met on the decade average, option 2 is the only single option that does it, at 0.28% of GDP that the debt goal does not have room for. In either case, nothing should be booked until its cost to the under-100% goal has a named offset.

## How it was priced

- Each option is an amount for each tax unit on the household model's 2029 survey units. It is added to the booked household changes that [household-distribution.md](../notes/household-distribution.md) uses, on the same FY2030-39 average and the same 2% line. The booked B3 (18.1%) and A2 (81.6%) are reproduced exactly before any option is added.
- Credit amounts are set in 2026 or 2021 dollars and indexed to prices to 2029, then grow with income per household. This slightly overstates later years against price indexing.
- Options 3 and 5 follow their rows' own year paths: the health contribution's (`HCUg`) and the VAT rebate's (`VATRg`). Option 5's wider C2 follows the worker transition credit's booked path, scaled by the two groups' credit bases, and ends after 2048 as the credit does.
- The pricing is static and on survey households, as the household tests are: no change in work or take-up, full take-up of every credit. The CPS under-covers the top, which matters little here.
- No option changes any adopted input or booked figure.

## Questions for Espen

1. Should B3 be read from FY2035 (as its wording says), or on the FY2030-39 average (as it is now measured)?
2. Which option, if any, should be worked up for booking: 1, 2, 2s, 3, 4 or 5?
3. Whatever is chosen adds to borrowing. Should it wait for the R07-R17 batch, so that its offset is chosen with it?
