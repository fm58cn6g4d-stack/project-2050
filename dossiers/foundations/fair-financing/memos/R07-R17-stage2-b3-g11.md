# Memo R07-R17 stage 2, batch 1: the B3 guard on P4, and G11's $50M-$1B tier scored

Role: decision memo for Espen on two items stage 2 owes before booking (`DEC-2026-12-05-12`, `-13`): the guard for the B3 group, designed and priced on the 3% line, and a score of the $50M-$1B tier of G11 mark-to-market. Status: **options and recommendations, December 6, 2026; nothing booked.** Every figure is a quick estimate (`models/tools/goal_cost.py --estimate`) or a scratch run of the household tools, not a model run. [`R07-R17-stage2-b3-g11-pricing.py`](R07-R17-stage2-b3-g11-pricing.py), beside this memo, reproduces part 1. Written by `session_01UQzgBu7n4hEcHcuV2PVbFW` on main at `b69d119` (batch 1 of [the booking plan](R07-R17-stage2-booking-plan.md)).

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)**. Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). P4, as Espen chose it, lands at **about 98.6% in FY2056** on the quick estimate, short of the 95% aim and accepted for now (`DEC-2026-12-06-01`). Neither item below is in that 98.6%.

| Item | FY2056 debt, quick estimate | Recommended |
| --- | ---: | --- |
| The B3 guard (1, below) | **+0.3 to +1.0 points** for the cheapest designs that bring B3 to 10% | A small worker credit from 2035, phased out at $90-130K (about +0.50 points) |
| G11's $50M-$1B tier (2) | **about −1.8 points** (−1.1 to −2.5) | Add it |
| Both | **about −1.3 points** | P4 would land near **97.3%** |

## 1. The B3 guard

**The goal.** B3 (`DEC-2026-12-01-06`; its line at 3% of income, `DEC-2026-12-04-08`): no more than 10% of working-age households without children in the bottom four fifths lose more than 3% of their income on the household test, on the FY2030-39 average.

**Where P4 leaves it.** The household tools, with P4's three surtax points from FY2037 and the trims on the household rows that carry them (both fund rates held, as decided):
- booked today: 9.65%;
- with P4's surtax: 9.86%;
- **with P4's trims too: 10.18%**, crossed by about 0.2 points. The trims that reach this group are AI-4 held out, LAB-10 at its run rate and LAB-9 halved, which the household model spreads by wages and adults (memo P4, part 4).

So the guard has to move about one household in fifty in the group. It is small, but **B3 counts households across a line, so a guard has to reach the few near that line, and any broad credit pays many others on the way.** That is why even the cheapest design costs more than the 0.2 points suggests.

**What was priced.** The levers of memo [B3-levers](B3-levers.md) (priced there on the old 2% line), re-shaped and scaled down until B3 reads at most 10% on P4, and again at 9.5% for a margin. Each one's cost grows with GDP from its first year.

| Design | First year | B3 at 10%: cost FY2040 | FY2056 debt | B3 at 9.5%: cost FY2040 | FY2056 debt |
| --- | --- | ---: | ---: | ---: | ---: |
| **Worker credit, phased out $90-130K** ($180-260K joint): a share of each worker's pay up to $20K, for working-age units with no qualifying child | **2035** | $11.3B (0.021% of GDP; 0.18 VAT point) | **+0.50** | $33.3B | +1.46 |
| The same | 2030 | $6.1B (0.011% of GDP; 0.09 VAT point) | +0.33 | $18.0B | +0.97 |
| Worker credit, phased out $75-110K, pay to $25K | 2030 | $7.6B | +0.41 | $22.0B | +1.19 |
| Worker credit, phased out $60-90K, pay to $20K (B3-levers' option 2s) | 2030 | $12.3B | +0.67 | $41.3B | +2.24 |
| The same | 2035 | $22.8B | +1.00 | $76.6B | +3.36 |
| Health contribution allowance, working-age units with no child (B3-levers' option 3, about $2,500 of AGI per adult) | 2035 | $15.2B | +0.66 | $48.3B | +2.09 |
| Worker credit, narrow: phased out $35-50K, pay to $15K | 2030 | $41.4B | +2.24 | not reached | |

**What the table shows.**
1. **The households near the line sit higher in the bottom four fifths than a low-income credit reaches.** A credit that phases out low (the narrow row) costs almost seven times as much for the same result; phasing out higher is cheaper because it reaches the few who cross. (This is read from the results, not from a tabulation of the households.)
2. **Every design is far below the fallback's trigger.** `DEC-2026-12-05-12` falls back to report-only if the guard costs more than about 2 VAT points. The cheapest designs cost about 0.1-0.2 of a VAT point.
3. **A margin is expensive.** Each half-point of B3 below 10% roughly triples the cost.
4. **Timing.** B3 is read on the FY2030-39 average. The group's losses come from FY2035, when the health contribution and the VAT start. A credit from 2030 is cheaper on debt because it pays smaller amounts in 2030-34 years when the group is not losing, and those count in the average. That meets the measure, not the purpose. **A credit from 2035 is the honest design:** it pays when the loss happens.
5. **Who gains.** D3 by fifth barely moves (Q4 about +$60-100 a year on the decade average); A2 rises a little (not re-run; the credit is cash to Q1-Q4 workers).

**Who is eligible.** Every lever here is limited to working-age units: no head or spouse 65 or older, the group B3 counts (Codex on #646 found the first run paid older workers too, overstating the cost by about 13%).

**Batch 2 moves B3 too.** M1 A (batch 2) books less corporate tax, which the household model spreads partly to wages, so D3 rises in every fifth (Q4 by about $300 a year) and B3 should fall a little. P4's crossing may shrink or close before batch 10 sizes the guard on the booked rows; the costs here are an upper guide.

**Burden** (`DEC-2026-11-09-13`). A worker credit with no qualifying child runs through the existing income tax return and W-2 records: no new application. The B3-levers memo's worker credit was designed the same way. It is refundable, so the IRS pays it to people with no tax due. The health allowance changes the base of a tax that starts in 2035, so it needs no new payment channel either, but it reaches fewer of the group per dollar.

**Options.**
- **(A, recommended) A worker credit for working-age units with no qualifying child, from 2035, phased out at $90-130K ($180-260K joint),** sized to bring B3 to 10%: about 0.5% of pay up to $20K (at most about $100 a worker a year, in 2026 dollars), about $11.3B (0.021% of GDP; 0.18 VAT point) in FY2040, about +0.50 points of FY2056 debt.
- **(B) The same from 2030:** cheaper on debt (+0.33), and B3 still reads 10%. It reads well on the measure without helping in the years of loss.
- **(C) Size it to 9.5%,** a half-point margin, for about three times the cost (+1.46 from 2035).
- **(D) Report-only** (the decision's fallback, (a)): no cost; B3 reads 10.18%, crossed, and is reported beside the debt goal.

**What would change this.** B3 is a count across a line, and the household tools' FY2030-39 average is one reading of it. P4's booked figures (batches 2-9 of the plan) will move B3 a little each way; the credit's rate is re-sized in batch 10 on the booked rows, so the cost here is a guide, not the booking.

## 2. G11's $50M-$1B tier, scored

**What is booked.** G11 is mark-to-market for billionaires, on Wyden's design: about $0.65T over FY2030-39 after the 15% overlap haircut (`legacy/domains/domain-revenue.md`, REV-G11; JCT's preliminary $557B for 2022-31). P4 adds the $10-50M band (`DEC-2026-12-05-13`), a project assumption of about −$22B in FY2040. The $50M-$1B tier is the wealth-tax filers below the billionaire line.

**What memo R07-R17-packages gave** (part 5): about −$38B in FY2040 (0.07% of GDP from FY2031; range 0.04-0.10%), from the legacy stress test's increment over booked G11. That was a scenario figure, not a score.

**An official scorer's anchor** (M1 A, `DEC-2026-12-05-15`: the official scorer's method first). No JCT or CBO score of a $50M-$1B mark-to-market exists. The nearest official estimate is Treasury's:
- **Treasury's Billionaire Minimum Income Tax** (FY2025 Green Book, SRC-1802): a 25% minimum tax on income including unrealized gains, for households worth more than $100M, phased in to $200M. **$502.7B over FY2025-34**; about $50-60B a year after its first year, $55.9B on average in FY2026-34 (Treasury's revenue table, https://home.treasury.gov/system/files/131/General-Explanations-FY2025-Table.pdf). That is about 0.15% of GDP.
- **About half of it comes from billionaires**, by the White House's own account of the first version: about 20,000 households pay, "more than half the revenue would come from households worth more than $1 billion" (Tax Policy Center's summary of the FY2023 budget, March 28, 2022, https://taxpolicycenter.org/daily-deduction/minimum-tax-super-wealthy; Americans for Tax Fairness's comparison, "50% or more").
- So the $100M-$1B part is about **0.075% of GDP**, and **about 0.063%** after G11's 15% overlap haircut (GX).
- The $50-100M part is outside Treasury's base. Adding it at about a fifth of the $100M-$1B part, by count and holdings, gives about **0.065-0.08%**.

**How far to trust it.** Treasury's estimate is executive-branch analysis from the Biden administration: checked as usual (`DEC-2026-10-30-01`). Its billionaire half has independent support: the Penn Wharton Budget Model scored Wyden's billionaires-only design at $507B for 2022-31, close to JCT's $557B (https://budgetmodel.wharton.upenn.edu/p/2021-11-08-senator-wydens-billionaires-income-tax/). The split between billionaires and the rest is the White House's figure alone, so the tier's size rests on one publisher. The design differs too: a 25% minimum tax, not full mark-to-market at G11's rates, so it is an anchor, not a score of G11's tier.

**The score: about 0.065% of GDP from FY2031 (range 0.04-0.09%), about $35B in FY2040.** About **−1.8 points of FY2056 debt** (−1.1 to −2.5), FY2040 about −0.7. The anchor lands inside the stage 1 range and a little below its 0.07% central.

**What it does not count, and the risks.**
- **Timing.** Part of the yield is earlier collection of tax that would come at sale or at death under G6 (Treasury's minimum tax is explicitly a prepayment). The steady state is the lower half of the range.
- **The stack cap** (S04) mostly does not bind in this tier (memo R07-R17-packages part 5; memo G4): a $200M holder in listed shares stays under the 100% ceiling. Where a holder's total reaches it, the wealth tax gives way.
- **Legal risk:** the realization question *Moore v. United States* (2024) left open; medium-high, as for G11, with G11's deferral-charge fallback.
- **Valuation:** low for listed assets. These filers already value their assets for the wealth tax (HS2), so the added burden is small.
- **Who pays:** the top 1% of households. Nothing reaches Q1-Q4, so B3, A2, D3's lower fifths and F2 do not move.

**Options.**
- **(A, recommended) Add the $50M-$1B tier to G11 from tax year 2030, as the band is:** about −1.8 points of FY2056 debt, labeled as anchored on Treasury's estimate, not scored.
- **(B) Wait for an official score** of a lower-threshold design (JCT), and book it then.
- **(C) Leave G11 at the band.**

## Recommendation

1. **The B3 guard: option A.** A worker credit for working-age units with no qualifying child, from 2035, phased out at $90-130K, sized in batch 10 to bring B3 to 10% on the booked rows: about +0.5 points of FY2056 debt.
2. **G11's tier: option A,** about −1.8 points. It would more than pay for the guard.
3. Together they would take P4 from about 98.6% to **about 97.3%** in FY2056.

## Questions for Espen

1. **R07-R17.10, the B3 guard.** (A) a worker credit from 2035, phased out at $90-130K (recommended, about +0.5 points); (B) the same from 2030 (+0.33); (C) sized for a 9.5% margin (+1.46); or (D) report-only?
2. **R07-R17.11, G11's $50M-$1B tier.** (A) add it from tax year 2030 (recommended, about −1.8 points); (B) wait for a JCT score; or (C) leave G11 at the band?

## How it was priced, and its limits

- **Part 1** is a scratch run of the household tools, built on the pricers beside this memo: memo R07-R17-packages' household part (B3 on the 3% line, D3, the surtax row), memo P4's mapping of trims to household rows (Espen's 16 rows, both rates held), and memo B3-levers' levers (per tax unit, 2029 dollars, with each one's year profile). It reproduces P4's 10.18%. The debt effect is `goal_cost.py --estimate`'s arithmetic on each year's cost.
- **Part 2** applies the official estimate's share of GDP to the plan's years; it does not re-score the design.
- Neither changes a booked figure. The guard, if chosen, is booked in batch 10; the tier, if chosen, with P4's top-end measures (batch 6).
