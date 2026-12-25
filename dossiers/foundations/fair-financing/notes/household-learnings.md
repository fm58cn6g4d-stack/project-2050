# What the household analysis teaches, and the goals Espen set on December 1 (R04-R06)

Role: the short read-out of strategic review R04-R06 for Espen. It covers who gains and who pays under the plan as booked, and in what form, and records how Espen answered the goal options (A-G) on December 1. Status: current. The answers are `DEC-2026-12-01-05` to `-14` in `charter/decisions.md`; D3, the narrow C2 credit and paid leave by calendar year are booked, A2 and E change how the tests are read, and G is a goal with no lever booked; B3 is read on a 3% line since `DEC-2026-12-04-08`, where it is 9.6% (`models/data/goals.csv`). F2 is met since its levers were booked on December 2 (`DEC-2026-12-02-05`). Written by the R04-R06 worker (`session_01UQzgBtvnmtF8FGKkRV6Qgu`), December 1, 2026; updated for the December 1 answers by `session_01UQzgBuoWkMpSLs38YjKZYk`.

**Fiscal context first.** The booked plan runs an overall federal deficit of about $2.30T (4.25% of GDP) in FY2040, with public debt at 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`DEC-2026-12-03-01`; [whole federal budget](whole-federal-budget.md), which holds the current figures); the December 1 bookings add about $61B to that year's deficit, and F2's levers (December 2) $22B over FY2029-35, including CLI-5's FY2030 transition help from the general fund (`DEC-2026-12-02-06`). The agenda's general-fund margin is not a surplus.

**Where the numbers come from.** Three generated notes:
- [take-home-views.md](take-home-views.md): workers in FY2040, the take-home test with its A2 headline, the narrow C2 credit and the 200-250% Medicaid group;
- [household-reconciliation.md](household-reconciliation.md): every booked line checked against the household test, D3, and the minimum wage's estimate;
- [household-distribution.md](household-distribution.md): fifths, kinds of household, years, income shocks and the December 1 goal checks.

All three rest on survey households (CPS 2026) projected forward, not tax records. The analysis is static: it assumes no change in behaviour.

## What Espen decided on December 1, and where it stands

| Option | Decision | What it does now |
| --- | --- | --- |
| A | **A2** (`DEC-2026-12-01-05`) | The take-home headline is Q1-Q4 workers with the employer side and the plan's cash items: **81.7% ahead** in FY2040. The old all-workers reading (57.5%) stays as a secondary line. |
| B | **B3, as a goal** (`-06`) | Proposed threshold: no more than 10% of working-age households without children in Q1-Q4 lose more than 2% of income by FY2035. Today 18.1% do. R12 (earlier help for childless workers) prices it; later dossiers are expected to close part of the gap. **Since December 4 the line is 3% of income** (`DEC-2026-12-04-08`: "move B3's line to 3%"): on it 9.0% lose more (9.6% before M1 A), so the 10% goal is met on the FY2030-39 average. |
| C | **C1 with a narrow C2, booked** (`-07`) | The transition credit extends to working Medicare enrollees: $10.0B in FY2035, $21.9B in FY2040, none in FY2030. Their A2 average moves from −$278 to +$1,380. |
| D | **D3, booked** (`-08`) | No health contribution to 200% of poverty, the full rate from 300%: $26.7B in FY2040. Of the 200-250% Medicaid/CHIP workers, 75.8% are ahead on the booked test (26.7% before). |
| E | **Yes, a standard** (`-09`) | D3 and the take-home test count every booked charge and benefit. D3 now carries the SS-7.01 fallback, paid leave as booked, housing stage 2 and the states' long-term care payment, with the other lines R04 found. |
| F | **F2, a goal** (`-10`), **met** (`DEC-2026-12-02-05`) | Every fifth below the top ahead in every year from FY2030. Espen chose two of the three levers on December 2 ("go with 2 and 3 together for A3/F2"): the carbon fee and paid-leave contributions both start January 2031. Q4 in FY2030 goes from −$570 to +$390, the thinnest year (+$133 before M1 A). Priced in [f2-levers.md](f2-levers.md). |
| G | **Yes** (`-11`) | Goals by kind of household feed the outcomes refresh (board item 8). |

Two other December 1 answers are booked with these: paid leave's benefit ramp by calendar year (`-12`) and the minimum wage in the household tests, as an estimate (`-13`). The Climate Dividend in D3 is now the decided CLI-2 amount, $0.97T over FY2030-39 (`-14`).

## What we learned

1. **The plan does what D3 asks, on average and for most households.** With every booked line and the minimum wage counted, every fifth below the top comes out ahead over FY2030-39: Q1 +$14,921, Q2 +$12,768, Q3 +$10,544 and Q4 +$4,433 a household a year (Q1 +$14,852, Q2 +$12,668, Q3 +$10,406 and Q4 +$4,265 before option C, Espen, December 24, 2026: with BAAJA in every case and the clean standard charged on sales, its payments passed into power prices fall from $167 billion to $15 billion over the ten years, and households' share of the clean-energy credits rises with BAAJA's added building; Q1 +$14,855, Q2 +$12,673, Q3 +$10,413 and Q4 +$4,273 before the energy model's two fixes, MOD-energy 0.3.0: the clean standard's payments, passed into power prices, are booked $10 billion higher over the ten years; Q1 +$14,841, Q2 +$12,677, Q3 +$10,430 and Q4 +$4,269 before the December 22 climate answers, `climate_r1_booking.py`: the bill credit's first winter and 25C a year early; Q1 +$14,836, Q2 +$12,668, Q3 +$10,419 and Q4 +$4,310 before the fuel-tax steps moved to January 1, `DEC-2026-12-17-03`, which leaves a little more fuel tax unpaid each year; Q1 +$14,714, Q2 +$12,536, Q3 +$10,307 and Q4 +$4,224 before the education booking, stage I step I-4: the education fund's larger IDEA, Title I and staff money reaches households through the fund's benefits; Q1 +$15,348, Q2 +$13,235, Q3 +$10,867 and Q4 +$4,470 before R07-R17 stage 2 batches 5-10: the other decided items, among them paid leave staged in 2031 and care's and housing's later launches; P4's top-end measures, the surtax from FY2037 with its third point reaching Q4's upper incomes in FY2037-39; P4's trims, fewer services and benefits and lower provider prices; and the B3 guard, INC-1's upper tier for workers without children with pay of $70-100K; Q1 +$15,346, Q2 +$13,219, Q3 +$10,821 and Q4 +$4,371 before R07-R17 stage 2 batch 4: the states keep 10% of their long-term care payment, so less state relief is returned). In Q1-Q4, 86.1% of households come out ahead, and 4.7% lose more than 2% of their income (85.8% and 5.0% before option C).

2. **Two lenses tell different stories, and both are true.**
   - The take-home test's old reading counts only visible health costs and the new taxes: 57.5% of all workers are ahead in FY2040.
   - The A2 reading adds the employer side (employer premiums become pay, and the employer contribution comes out of pay) and the plan's cash items: 81.7% of Q1-Q4 workers are ahead.
   - The household test counts every benefit as well (child care, services). On that test, most households are well ahead.

3. **Working-age households without children are the group most likely to come out behind.**
   - In Q1-Q4, 36.0% of them lose and 12.2% lose more than 2% of income; 6.7% lose more than 3%, B3's line since `DEC-2026-12-04-08` (36.8%, 13.2% and 7.0% before option C; 36.7% lose before the energy model's two fixes, MOD-energy 0.3.0; 36.8% before the December 22 climate answers; 36.8% and 13.2% before the fuel-tax steps moved to January 1, `DEC-2026-12-17-03`; 37.9%, 16.8% and 9.1% before the B3 guard, option B, in R07-R17 stage 2 batch 10, which holds B3 to 10.5% or under in every year FY2030-39; 37.0%, 15.7% and 8.8% before batches 7-9, P4's trims; 36.9%, 15.6% and 8.7% before batch 6, the surtax from FY2037; 36.7% and 15.4% before batch 5; 8.8% before the states kept 10% of their long-term care payment in R07-R17 stage 2 batch 4; 8.9% before the child care and long-term care delays in R07-R17 stage 2 batch 3b; 9.0% before the audit's corrections in R07-R17 stage 2 batch 3; 9.6% before M1 A booked less corporate tax, `DEC-2026-12-05-15`).
   - For families with children the figures are 2.4% and 0.6%; for retirees, 2.7% and 1.1%.
   - The reason: these households pay the contributions and the VAT but get few of the benefits aimed at children, care and old age. B3's goal is set on this group.

4. **Some workers lose on the employer side by design.**
   - Workers on the individual market face the employer contribution on their pay but have no employer premium to convert. On the take-home test, individual-market workers ahead fall from 88% to 65% once the employer side is counted. Counting the whole household, they still come out ahead on average.
   - Working Medicare enrollees were in the same position (−$278 on A2). The narrow C2 credit fixes their average; the wider C2 for the individual market was not chosen.

5. **The Medicaid 200-250% of poverty cliff was real cash, and D3 removes most of it.**
   - Most of these units are there because of a child (47% have a child on Medicaid); 85% have an adult on Medicaid, mostly through income timing, disability, parent coverage, pregnancy or reporting noise.
   - Almost none of the cliff came from the test not valuing coverage: the units with an uninsured member were already ahead. The losers were fully covered by Medicaid or CHIP today, at almost no cost.

6. **The minimum wage helps the bottom two fifths most, and its cost falls mostly on the top.** As an estimate on imputed hours, the floor's raise is about $76B in FY2035, of which workers keep about 76% after taxes and benefit phase-outs. In D3 it adds +$419 a Q1 household and costs a Q5 household −$811 a year over FY2030-39, with prices (75%, a working assumption leaning toward prices) and profits paying the gross raise.

7. **The early years are the thin ones.** Q4 was behind in FY2030 (−$570), the first year: contributions started before the benefits they pay for. With the carbon fee and paid-leave contributions from January 2031 (`DEC-2026-12-02-05`), every fifth below the top is ahead in every year FY2030-39; the thinnest is Q4 in FY2030 (+$258), +$240 before option C (BAAJA in every case: households pay less of the clean standard's payments and get more of the credits, more of them late in the decade), +$202 before the December 22 climate answers (the bill credit's first winter, `DEC-2026-12-22-03`, adds to it), +$237 before the fuel-tax steps moved to January 1 (`DEC-2026-12-17-03`), +$181 before the education booking (stage I step I-4), +$316 before R07-R17 stage 2 batches 7-9 (P4's trims, among them AI-4, NSC-10 and the small L1 lines held from FY2030), +$296 before R07-R17 stage 2 batch 5, +$390 before the child benefit was booked at the outside score in R07-R17 stage 2 batch 3 and +$133 before M1 A (`DEC-2026-12-05-15`); then Q4 in FY2031 (+$269, +$279 before option C; +$234 before the education booking; +$405 before batches 7-9; +$636 before batch 5 staged paid leave's first year) and FY2032 (+$542; +$726 before the education booking, which replaces the FY2030-32 staffing grants with the smaller supplement from 2030-31; +$927 before batch 5), when the leave fund's rule steps its rate up a year sooner.

8. **How a figure is framed changes how it reads.** Q4's disposable cash falls, because the new health contribution is a tax while the premiums it replaces are not income. Its spendable cash, after health costs and the plan's new consumption taxes, rises, before any services are counted. A public case built on one measure will be read as the other.

9. **The plan handles income shocks better than today's system, if collection keeps pace.**
   - Coverage does not depend on the job, and the child benefit has no earnings test.
   - The health contribution and copays fall with the year's income. A couple with two children whose income falls from $110,000 to $60,000 pays about $6,200 less in those charges that year.
   - That relief arrives when income falls only if withholding tracks the year. R17 decides this.

10. **What the December 1 bookings cost.** D3 adds $33.4B to the FY2040 deficit with interest, the narrow C2 credit $26.0B, and leave by calendar year $1.4B (it lowers benefits by $37B over FY2031-33, but the leave fund's rule then steps its contribution rate later, so receipts fall $76B over FY2031-35). The general fund is now short in every year FY2035-39 and still closes from FY2040; public debt is 115.8% of GDP in FY2040 and 113.0% in FY2056 (115.9% and 113.1% with F2's levers, booked December 2: the deficit rises $47.8B in FY2030 and $14.9B over FY2029-35) (115.2% and 111.1% before).

## Options still open (not booked)

- **B3's lever.** On the 3% line (`DEC-2026-12-04-08`) the booked plan meets the 10% goal (8.9%; 9.0% before batch 3, 9.6% before M1 A), so no lever is needed on the FY2030-39 average. R12, earlier help for childless workers, was sized on the old 2% line; its options are in [memo B3-levers](../memos/B3-levers.md).
- **F2's levers: decided.** Espen chose the carbon fee and leave contributions from January 2031 (December 2, `DEC-2026-12-02-05`), now booked; the pricing of all three is kept in [f2-levers.md](f2-levers.md).
- **D3's fine-tuning.** Espen may return to the exemption's parameters (Espen, December 1: "we will maybe return to fine tune this later").
- **The wider C2** (the individual market): not chosen; it can be priced alongside R12.
