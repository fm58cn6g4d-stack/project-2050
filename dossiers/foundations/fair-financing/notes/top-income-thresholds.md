# Top-income thresholds: income above a line, from IRS data (scenario app round 3, step 8)

Role: the method, check and findings of the small model that prices a change in the line of three of the plan's top-end taxes in the scenario app: the AGI surtax (S14 and S23), C43's 45% bracket and HS3's ordinary rates on gains and dividends. Status: **working estimate, December 11, 2026** (step 8 of [`scenario-app-round3-design.md`](scenario-app-round3-design.md); `DEC-2026-12-11-17`). It books nothing and moves no booked figure: each threshold lever starts at its booked line, where it changes nothing. Code: `models/tools/budget/scenario-app/top_income.py`; table: `models/data/budget/scenario-app/top-income.csv`.

## What it answers

Espen's fifth task in the design: "start the top surtax at $2M". Before this step no model in the project could move a line above about $1M: the household model's survey data thin out far below it (design, part 1). The app now has three threshold parameters, each badged **live, estimate**:

| Lever, parameter | Booked line | Range in the app | Moves |
| --- | --- | --- | --- |
| The AGI surtax, "The surtax's line, joint" | $200,000 joint; single, head of household and separate at half ($100,000) | $200,000 to $10,000,000 | S14 and S23 (not S04's netting of surtax points: the stack cap's households are above any line the card reaches) |
| C43, "Taxable income above which the 45% rate applies" | $5,000,000 | $1,000,000 to $20,000,000 | C43 |
| HS3, "Income above which gains and dividends are taxed as ordinary income" | $1,000,000 | $400,000 to $10,000,000 | HS3 |

Lines are in 2026 dollars and kept level with prices, as the booked surtax's household key reads its lines (`fiscal_revision.SUR_THRESH`, "FY2040 incomes at today's prices").

What a change does, FY2040 (the deficit, + adds to it; the booked score's own yield kept):

| Change | Share of the base kept | FY2040 | FY2056 |
| --- | --- | --- | --- |
| Surtax line to $400,000 joint | 61% | +$110B | +$196B |
| Surtax line to $1,000,000 joint | 36% | +$182B | +$328B |
| **Surtax line to $2,000,000 joint ($1,000,000 single)** | 26% | **+$211B** | +$379B |
| Surtax line to $5,000,000 joint | 17% | +$235B | +$420B |
| C43 from $2,000,000 | 152% | −$12B | −$22B |
| C43 from $10,000,000 | 72% | +$6B | +$12B |
| HS3 from $500,000 | 117% | −$8B | −$13B |
| HS3 from $2,000,000 | 85% | +$7B | +$12B |

The surtax at a $2M joint line adds about 8.4 points to FY2056 debt on the page's arithmetic: most of the surtax's base is income between $200,000 and $2M.

## The data

Three tables of IRS Statistics of Income's Publication 1304 for tax year 2023, the latest published in full (March 2026), saved in the library as text by `library/fetch_public.py`, which now reads the legacy `.xls` workbooks the IRS publishes (a standard-library reader; checked cell for cell against LibreOffice's reading of both workbooks, 7,206 cells, no difference):

- SRC-6214, table 1.1: returns, AGI, taxable income and tax by size of AGI, with the totals accumulated from the top [EV-FIN-096, EV-FIN-097];
- SRC-6215, table 1.2: the same by filing status [EV-FIN-098]; the surtax's line differs by status, so the brief's two tables became three;
- SRC-6216, table 1.4: income by source and size of AGI, for HS3's gains and qualified dividends [EV-FIN-099].

The repository held no income-by-size data before: the household model cites IRS SOI but could not read its `.xls` files (`models/tools/household/MODEL-CARD.md`), and the health-financing notes used the Tax Foundation's restatement of tax year 2022 [EV-CAR-721]. The new tables agree with that restatement's picture: the top 1% held 22.4% of AGI in 2022; in 2023 the 799,094 returns above $1M alone held $2.54 trillion of $15.29 trillion, 16.6% [EV-FIN-096].

## The method

1. **Pareto inside each bracket.** For each filing status and each of the table's 18 brackets, a Pareto density whose shape is fitted so the bracket's returns and AGI are matched exactly; the top bracket ($10M or more) is a Pareto tail. Summed over statuses, the brackets give table 1.1's own totals above $1M, $5M and $10M to the return and to the dollar (tested). Income above any line is exact at every bracket line and smooth between them.
2. **Grown to each budget year** with nominal GDP from the baseline (`models/data/fiscal-baseline.csv`), the distribution's shape held; lines move with CBO's CPI-U (February 2026, then 2.3% a year). So income above a fixed real line grows faster than GDP.
3. **The base each line taxes.** The surtax: AGI above the line, by status. C43: taxable income above the line (each bracket's taxable income per dollar of AGI); all of it ordinary in the plan, since HS3 already taxes gains above $1M as ordinary income. HS3: the gains and qualified dividends in the part of AGI above the line, stacked on top as the law stacks them; short-term gains are inside Schedule D's figure and not split out.
4. **Pricing a change against the booked path.** The card multiplies the line's booked path by the base at the new line over the base at the booked line, year by year: the booking's own yield per dollar of base is kept, so the level stays the booked one and only the line moves.
5. **People's response, a labeled range never in the totals,** on the stack note's rule (`../../notes/stack-2026-11-16.md`, part 3.1 and its method): income above a line moves with the net-of-tax rate at the elasticity of taxable income e, and the share of the statutory change kept is (t₁z − t₀)/(t₁ − t₀), z = ((1 − t₁)/(1 − t₀))^e; e is the working 0.25 in the range 0.12-0.40 (Gruber and Saez's 0.57 for the top, [EV-CAR-720], lies above it). Only the returns between the old and new lines respond, since their top rate changes; those above both lose or gain the slice between the lines with no change at the margin. The card shows the FY2040 change the band's response would give at the plan's combined rates (68.3% on wages, stack note part 1.2; 52.8% on gains above $1M before HS3: part 2.3's 71.4% less HS3's 18.6 points).

## The check against the booked lines

> **Superseded in part:** #717 ([`c43-hs3-check.md`](c43-hs3-check.md)) found C43 and HS3 are not under-booked: the textbook-response figures below overstate. The cards and `top_income.py --check` now compare the booking with #717's calibrated ranges (C43 $10-32B, inside; HS3 -$10B to $40B, booked above the top).

At the booked lines, FY2040, the model's revenue (rate × base × the share kept after people's response, measured from the rate each score started at) against the booked revenue:

| Line | Booked | Static (rate × base) | The model, e 0.12 / 0.25 / 0.40 | Booked against e 0.25 | Verdict |
| --- | --- | --- | --- | --- | --- |
| Surtax, 3 points above $100K/$200K (S14 + S23) | $285.0B | $362.9B | $330.0B / $294.5B / $253.8B | **−3%** | **Reproduces**: inside the range |
| C43, 4.4 points above $5M | $22.6B | $73.5B | $66.6B / $59.1B / $50.5B | **−62%** | Does not: booked is below the range |
| HS3, 18.6 points on gains above $1M | $45.0B | $305.9B | $281.0B / $255.1B / $226.3B | **−82%** | Does not: booked is below the range |

- **The stated tolerance:** a booked figure reproduces when it lies inside the model's range at e 0.12-0.40, measured from current law's 40.8% top rate (37% and the 3.8% Medicare or net investment income tax; gains and dividends from 25.8%, with C18's 2 points), the rate the scores started from. `top_income.py --check` holds the surtax to it, because its booked figure is a published score (CBO's option 46, less the plan's 15% allowance), and reports the other two.
- **The surtax reproduces within 3%.** Its booking keeps 79% of the static figure, the 80-85% the stack note says the booked rows assume.
- **C43 and HS3 do not reproduce, and the gap is in their booked figures, not the base.** C43's $22.6B is the Talarico scenario's figure (REV-SC1, "scenario figures, not scores", $0.18T over ten years, range 0.10-0.25, `legacy/domains/domain-revenue.md`); the IRS data put 4.4 points on taxable income above $5M at about $59B in FY2040 after response. HS3's $45B ($20-70B) is a project estimate (`../../health-cost-review.md`: "realizations respond strongly"); gains respond far more than wages (stack note part 3.2: realization elasticities of about 0.2-1.0), and G11's mark-to-market and G6's tax at death take part of the same gains first, which this model does not net. Both bookings look conservative against the IRS data; neither is changed here.
- **The cards say so.** Each of the two cards' "How it is priced" carries the gap, read from this check (C43: about $59B against the booked $22.6B, −62%; HS3: about $255B against $45.0B, −82%), and says its changes are uncertain by it (tested, so it follows the check). HS3's adds that a **lower line likely raises more than the card shows**: if the booking keeps only 15% because G11 and G6 reach the same gains first, that overlap sits at the very top, and base added below $1M would keep more. The same holds, more weakly, for C43. HS3's response range uses the taxable-income elasticity (0.12-0.40), which can understate gains' realization response (stack note part 3.2: about 0.2-1.0); the card says that too.
- **Using the model for C43 and HS3 anyway.** A threshold lever uses the model's *shape* (how much of the base sits above one line against another), which the data give exactly at every bracket line, not its *level*: the level stays the booked one. So the gap above does not enter the card's figure; the card states the booked yield it keeps (31% for C43, 15% for HS3) and the range at the plan's rates beside it.

## Limits

- One year of data (tax year 2023), its shape held to FY2056. Top incomes, and gains above all, swing with markets: 2021 and 2022 had far larger gains than 2023.
- Every income grows with GDP; the top's share has risen faster than GDP in most decades since 1980, which would make the base above a high line grow faster still.
- Filing status only for the surtax; C43 and HS3 have one line for every return, as their booked descriptions do.
- No interaction with the plan's other top-end rows (G3, G9, C18, G6, G11, H1b) beyond the rates in the response's t₀.

## Open questions for Espen

1. **C43 and HS3 look under-booked against IRS data** (C43 about $59B in FY2040 at the working elasticity against $22.6B booked; HS3 about $255B static-with-response against $45B, though gains' larger response and G11's overlap would cut that a lot). Should a later step re-estimate them? A re-estimate is a booking, outside this step; it would lower FY2056 debt.
2. **The surtax's line moves as one** (joint, with the others at half). Separate single and joint lines are possible if wanted.
