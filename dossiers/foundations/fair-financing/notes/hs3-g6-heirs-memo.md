# HS3-G6: heirs below the top fifth, a memo for Espen

Role: the decision memo on booking 3 of the December 17 bookings (the HS3-G6 joint re-estimate, `DEC-2026-12-17-04`), which the lead took back to Espen. Status: **reopened, for Espen.** Espen chose option B, a per-person floor (`DEC-2026-12-18-01`), booked together with savings (`DEC-2026-12-18-02`). Sized and measured, B cost about twice the first estimate ("The floor"). The lead put A or B back to Espen, and Espen asked for option D to be priced first ("Option D"). The branch books B; nothing changes until Espen chooses. Parts up to "The question for Espen" are the memo as it went to Espen on December 17. Their figures:
- the re-estimate itself is a full-model run on branch `claude/dec17-hs3g6`;
- the household columns are full runs of the household model (`models/bookings/household_distribution.py`, `take_home_views.py`) on that branch's inputs;
- each option's cost beside the re-estimate is `python3 models/tools/goal_cost.py --estimate` (a rule of thumb, not a model run).

The parent note is [`hs3-g6-joint.md`](hs3-g6-joint.md), parts 6 and 8.

## Why it is back

**What Espen chose.** On December 17 Espen chose to keep G6, the tax on gains at death, broad: no exemption beyond today's exclusions ("Keep it broad", `DEC-2026-12-17-04`). The memo behind it (part 6) said the effect on households was not yet measured, "though likely small". The household run has now been done.

**What the run found.** With no exemption, some heirs below the top fifth pay. On the capital-income key (a proxy: no source measures it), they pay about 15% of the tax. That pushes B3 above 10.5% in four years:

| | FY2034 | FY2037 | FY2038 | FY2039 |
| --- | ---: | ---: | ---: | ---: |
| B3 | 10.72% | 10.51% | 10.74% | 10.76% |

- **The B3 guard.** That is past the B3 guard's sizing, "10.5% at most" (`DEC-2026-12-08-05`).
- **F2.** The thinnest margin of any fifth below the top falls from +$241 to +$31 (Q4, FY2030).
- **Not booked by default.** The lead judged that booking the re-estimate while leaving that share off the books would book around a known breach. So booking 3 waits for this answer.

**The checkpoints.** The re-estimate alone takes booked debt above both checkpoints (`DEC-2026-12-05-14`):

| | Checkpoint | With the re-estimate |
| --- | ---: | ---: |
| FY2040 | 111.265% | 111.60% |
| FY2050 | 103.549% | 104.15% |

The checks fail while booked debt runs 0.05 point or more above a checkpoint. So every option below includes resetting the checkpoints to its own path, as `DEC-2026-12-16-02` did after education.

## Where each option starts

All options include the re-estimate as Espen decided it, booked on the full model:
- G6 restated to its design;
- the plan's rates on gains taxed at death on their own row;
- HS3 on gains realized in life.

That is −$12.8B of revenue in FY2040. Debt held by the public is then 111.60% of GDP in FY2040, 104.15% in FY2050 and **99.84% in FY2056**, which leaves 0.16 point of room under the goal.

The re-estimate's low end is another +1.1 points. It is named as RSK-14, with the first reserve trims as its backstop, and that applies to every option.

## The options

| | A. Keep it broad; widen the B3 guard (recommended) | B. Keep it broad above a floor that spares most heirs below the top fifth | C. Settle the spousal rule as deferral, alone |
| --- | --- | --- | --- |
| What changes | INC-1U, the B3 guard's EITC upper tier, about 12% larger: about 5.7% of pay between $70K and $100K instead of 5.09%, same phase-out, from tax year 2034 | An exemption of roughly the first $150,000-200,000 of gains per person at death. Heirs below the top fifth then pay about a quarter of what they would (3.75% of the tax instead of 15%) | Tax on gains passing to a surviving spouse waits for the second death (Treasury's design). About 40% of the tax is deferred, by about ten years |
| Cost beside the re-estimate | about $3.5B a year from FY2035 | about $9.7B in FY2040 | about $30B in FY2030, falling to about $15B in FY2040, then about 14% of the tax for good |
| **Cost to the goals** (quick estimate) | 0.00651% of GDP every year from FY2035: FY2056 debt about +0.16 point, FY2040 about +0.04 | 0.0179% of GDP every year from FY2030: FY2056 about +0.53 point, FY2040 about +0.20 | 0.079% of GDP in FY2030, falling 0.00514 point a year to 0.0277% from FY2040: FY2056 about +1.13 points, FY2040 about +0.61 |
| FY2040 debt | about 111.64% | about 111.80% | about 112.21% |
| FY2050 debt | about 104.27% | about 104.57% | about 105.05% |
| FY2056 debt | **about 99.99%**: under the goal by about 0.01 point | **about 100.37%**: misses the goal | **about 100.97%**: misses the goal |
| A2 | 81.7% (no change) | 81.7% | 81.7% |
| B3, FY2030-39 average | 7.2% | 7.1% | 7.3% |
| B3, worst year (the guard: 10.5%) | **10.48%** (FY2034); FY2037-39: 10.11, 10.43, 10.44 | **10.49%** (FY2039); FY2034: 10.38, FY2037-38: 10.25, 10.42 | **10.62%** (FY2039): **over**. FY2034 10.54, FY2038 10.60 |
| F2, thinnest | +$31 (Q4, FY2030) | +$188 (Q4, FY2030) | +$90 (Q4, FY2030) |
| Checkpoints reset to | about 111.64% (FY2040) and 104.27% (FY2050) | about 111.80% and 104.57% | about 112.21% and 105.05% |
| Burden | More filers with pay of $70-130K get the credit, so refund holds and audit exposure reach a few more of them. The tax on gains at death stays as broad as decided | Fewer estates file at all: the floor spares the small ones the basis records, the main cost of the tax. A floor is simpler to run than a test of heirs' incomes, which is not offered: the tax falls on the decedent's last return, not on the heirs | Little change for families: deferral is what couples would expect. The records must be kept until the second death |

**Notes on the options.**
- **A** answers B3 where the guard already works. B3's breach is in working-age households without children, which INC-1U was built for. It does nothing for F2, whose thin year, FY2030, comes before INC-1U starts in tax year 2034. FY2056 debt lands about 0.01 point under the goal on the quick estimate, so the plan would have almost no room left. In practice A needs an offset for any margin against RSK-14; choosing one is Espen's call.
- **B is the same shape as part 6's variant 1b, with a smaller floor.** Variant 1b was a $250,000 floor at about −$28B. B costs about three times A, and needs an offset of at least about 0.4 point to keep the goal. The floor is sized from Gale, Hall and Sabelhaus's curve below $250,000, the least certain stretch of it (`hs3-g6-joint.md`, method).
- **C alone does not cure the breach.** B3 is still 10.62% in FY2039. It is also the most expensive option here, because the deferral delays a fast-growing tax. Combined with B, B3's worst year is 10.45% and F2 is +$203, but the cost is about +1.65 points (FY2056 about 101.5%). The spousal rule can be settled on its own merits later. It is not the answer to the heirs' breach.
- **Not offered: booking the re-estimate with the heirs' share left off the books.** That would book around a known breach.
- **Not offered: a $1M or $5M exemption.** Espen did not choose those on December 17. At $1M, FY2056 debt would be about 102.6%.

## Recommendation

**A: keep G6 broad as decided, widen the B3 guard by about 12%, and reset the checkpoints to the new path.**
- It keeps Espen's choice whole.
- It answers the breach with the tool built for it.
- It is the cheapest answer, at about +0.16 point.

Its weakness is the debt goal's margin: about 0.01 point, so an offset of Espen's choosing is needed for any room.

If Espen would rather spare small estates the filing, B is the fair alternative. It costs about +0.53 point and needs an offset of about 0.4 point or more.

## The question for Espen, in plain words

Keeping the tax on gains at death broad means some heirs outside the top fifth pay a little. That pushes one of the household goals (B3) just past the line in four years. How should the plan answer?

- **A (recommended):** keep the tax broad and widen the existing credit for working people without children by about 12%. About +0.16 point of debt; the debt goal is then met with almost no room.
- **B:** exempt roughly the first $150,000-200,000 of gains a person. About +0.53 point; the debt goal then needs an offset.
- **C:** defer the tax when a spouse inherits. This does not fix B3 and costs about +1.1 points.

Whichever is chosen, the FY2040 and FY2050 checkpoints move to its path.

## The floor (December 18, `DEC-2026-12-18-01`)

**The floor is $150,000 of gains a person at death.** It is the smallest round figure in the decided range that holds B3 at or under 10.5% in every year FY2030-39 on the full household run. G6 and G6D are booked above it in `models/bookings/hs3_g6_booking.py`.

**How it was sized.**
- **The limit.** The household run (`hs3-g6-heirs-runs.py`) moves part of the tax onto the capital-income key, where heirs below the top fifth pay 15% of it. B3's worst year is 10.49% with a quarter of the tax there (FY2039), 10.50% with 0.30 and 10.52% with 0.35. So the floor must leave about 0.30 of the tax on that key, or less.
- **What a floor leaves.** No source measures gains at death below $1M a person, and the note's power-law curve fails below about $170,000. So the note's script now reads the base in two groups (`hs3-g6-joint.md`, part 8, "December 18"):
  - the estates whose tax reaches heirs below the top fifth, 15% of the base, with gains averaging about $100,000 (judgment, range $75,000-150,000);
  - every other estate, from a curve fitted through Gale, Hall and Sabelhaus's $1M and $2.22M points.
- **At $150,000:** about 22% of the heirs' part is left, and 81% of the whole base. That puts 0.27 of the tax on the capital key, inside the limit. $175,000 would leave 0.22, and $200,000 0.17.
- **How sure.** At the range's low end ($75,000) the floor leaves 0.17. At its high end ($150,000) it leaves 0.44, and B3 would run about 10.55% in FY2039. At that end no figure in the decided range holds: $200,000 leaves 0.33 (about 10.51%), and about $250,000 would be needed. A measured distribution of small estates' gains would settle it. Until then this share stays in RSK-14 with the yield.

**What it costs: more than the December 17 quick estimate.** That estimate, about $9.7B in FY2040 and +0.53 point, priced only the heirs' share given up. A per-person floor also exempts the first $150,000 of every larger estate, about $7.7B more. On the two-group reading the floor costs **$17.2B in FY2040** (G6 −$14.6B and G6D −$2.7B, net of GX; range $14.9-20.8B). The full model's run puts that at **+0.91 point** of FY2056 debt.

| Measured on the full model (branch `claude/dec17-hs3g6-rebased`) | The re-estimate alone | With the $150,000 floor |
| --- | ---: | ---: |
| FY2040 debt | 111.60% | **111.94%** |
| FY2050 debt | 104.15% | **104.84%** |
| FY2056 debt | 99.84% | **100.75%**: past the goal by 0.75 point |
| A2 | 81.7% | 81.7% |
| B3, FY2030-39 average | 7.0% | 7.1% |
| B3 by year (the guard: 10.5%) | 10.4% at most | FY2034 10.38, FY2037 10.25, FY2038 10.41, **FY2039 10.49**; the other years 9.25 or under |
| F2, thinnest | +$241 (Q4, FY2030) | +$192 (Q4, FY2030) |

**The checkpoints** reset to this path once the savings are booked with it (`DEC-2026-12-18-01`, `-02`).

## Savings to keep FY2056 under 100%

**What is needed.** The floor leaves FY2056 debt at 100.75%. Under 100% with about half a point of room takes about **1.25 points**. That is more than the 0.5 point `DEC-2026-12-18-02` expected, because the floor costs more than the quick estimate.

**Where they come from.** The candidates are the seven reserve trims (`DEC-2026-12-06-05`), sized in memo R07-R17-P4 (part 2, rows 14, 15, 20-23 and 31; [`../memos/R07-R17-P4-trims.md`](../memos/R07-R17-P4-trims.md)). They are the backstop the settlement's part 5 names for RSK-14 (`DEC-2026-12-08-03`). The strategy register (`strategy-review.md`) has no other priced saving. Each figure below is P4's FY2040 dollars, priced again on today's path with `goal_cost.py --estimate`. The health-fund rows are netted from FY2040: the general fund keeps 71.7% of a trim.
- **Left out:** paid leave 10% lower (row 20). In the household run it takes B3 to 10.85% in FY2034, past the guard.
- **Housing stage 3 two years later** (row 23) is one-time and small (about −0.1). It is used only to round off option 2.

**The catch.** Whatever is booked here comes out of RSK-14's own backstop. The re-estimate's low end is about +1.1 points. After any option below, debt would land about 100.4-100.6% if the low end came true, and only one or two small trims (rows 23 and 31) would be left to cover it.

| | 1. Housing and long-term care (recommended) | 2. Housing and SNAP | 3. Long-term care, down-payment awards and SNAP |
| --- | --- | --- | --- |
| What changes | Housing stage 2's cap at half its net size (row 21, from FY2035); 750,000 down-payment awards, not 1,000,000 (row 22, FY2031); the state option below the line dropped (row 15, FY2035); nursing-home residents pay up to 30% of the care part, not 20% (row 14, FY2035) | Rows 21 and 22; housing stage 3 two years later (row 23); SNAP's earned-income deduction at 32.5%, not 45% (row 31, FY2030) | Rows 15, 14, 22 and 31. Housing stage 2 stays whole |
| FY2040 dollars | about −$30B (−$35B before the health rows are netted: 10.8 + 5.6 + 14 + 5) | about −$40B in FY2039-40, then about −$25B | about −$27B (−$33B before netting: 14 + 5 + 5.6 + 8.1) |
| **`goal_cost.py --estimate`** | `yearly:2035:-0.01993 yearly:2031:-0.01033 yearly:2035:-0.02583 yearly:2040:0.00731 yearly:2035:-0.00922 yearly:2040:0.00261` | `yearly:2035:-0.01993 yearly:2031:-0.01033 once:2039:-15 once:2040:-15 yearly:2030:-0.01494` | `yearly:2035:-0.02583 yearly:2040:0.00731 yearly:2035:-0.00922 yearly:2040:0.00261 yearly:2031:-0.01033 yearly:2030:-0.01494` |
| FY2056 debt | about −1.4: **about 99.3%** | about −1.3: **about 99.5%** | about −1.4: **about 99.4%** |
| FY2040 debt | about −0.4 | about −0.5 | about −0.5 |
| Room under the goal | about 0.7 point | about 0.5 point | about 0.6 point |
| Against RSK-14's low end (+1.1) | misses by about 0.4; rows 23 and 31 (about −0.5) left in reserve | misses by about 0.6; rows 14 and 15 (about −0.7) left in reserve | misses by about 0.5; rows 21 and 23 (about −0.6) left in reserve |
| Who it touches | About 400,000 fewer extremely low-income families housed; about 225,000 fewer renter households get an award; people below the line in states that would have used the option; nursing-home residents | The same two housing groups; disabled renters wait two more years; working SNAP households | People below the line; nursing-home residents; 225,000 renter households; working SNAP households |
| Burden (guide, don't police) | No new forms, tests or checks. Fewer places and awards mean longer waits. Nursing homes collect a larger share | As 1, plus a smaller SNAP deduction for workers, with no new reporting | As 1 and 2: no new paperwork; nursing homes collect more |
| A2, B3, F2 (household run) | No change: none of the four rows moves the household model as booked (A2 81.7%, B3 10.49% at worst, F2 +$192) | A2 81.7%; B3 10.49% at worst (FY2034 10.40); **F2 +$174** | As 2: A2 81.7%; B3 10.49%; **F2 +$174** |

**Recommendation: option 1.** It reaches the most room, about 0.7 point. It leaves every household test where the floor puts it, and it keeps SNAP's deduction (row 31, the reserve's earliest saving) for RSK-14. Its weight falls on people the plan set out to help: housing stage 2 and the state option. Option 3 spares housing stage 2 but takes from working SNAP households and thins F2.

**The question for Espen, in plain words.** The $150,000 floor costs more than first estimated, because every larger estate also keeps its first $150,000 tax-free. It takes debt in 2056 to about 100.75%, just over the goal, so about 1.25 points of savings are needed. The only savings on file are the seven trims kept in reserve, the same ones meant to cover the risk that the tax raises less than expected. Which savings should go in?
- **1 (recommended):** halve housing stage 2's cap, give 750,000 down-payment awards instead of 1,000,000, drop the state option for people below the line, and let nursing-home residents pay up to 30% of the care part. Debt about 99.3%.
- **2:** the two housing trims, housing stage 3 two years later, and a smaller SNAP deduction for working households. Debt about 99.5%.
- **3:** the two long-term care trims, fewer down-payment awards and the smaller SNAP deduction, leaving housing stage 2 whole. Debt about 99.4%.

Whichever is chosen, the FY2040 and FY2050 checkpoints move to the booked path. The plan would then have little left in reserve if the tax on gains raises as little as its low end.

## Option D: spare small estates, spouses and the family home

Espen asked, before choosing between A and B, for a design that spares small estates, surviving spouses and the family home, "and above all, make it make sense and work simply" (December 18, about 14:30 UTC, through the lead). This section prices it on the merged base, piece by piece and whole. The figures come from [`hs3-g6-option-d.py`](hs3-g6-option-d.py) (pricing) and from scratch runs of the full model and the household model off the branch, which are not committed. Booked: nothing.

**In plain words.** D has three pieces:
- **Small estates pay nothing.** The first $150,000 of gains is free, and the free amount shrinks as gains rise, so estates with more than $450,000 of gains get none.
- **A surviving spouse owes nothing until the second death.** The spouse takes over the original cost basis, as Canada and Treasury's 2022 design do.
- **The family home is spared up to $500,000 of gain a person,** $1M for a couple.

Each piece makes sense on its own. Together they cost about 1.6 points of 2056 debt. The spouse rule is two-thirds of that, so the plan could pay for D only by using nearly every trim it keeps in reserve. **D without the spouse rule** costs less than B, holds the household goals, and needs about the same savings as B.

**1. A floor that phases out.**
- **The rule.** The exemption is $150,000 for gains up to $150,000. Above that it falls by 50 cents for each dollar of gains, so it is gone at $450,000.
- **The rate in the band.** On gains between $150,000 and $450,000, each added dollar raises the taxed amount by $1.50. The tax at death on gains below $1M is about 27% (23.8% plus C18's 2 points and H1b's 1.2), so the rate in the band is about **40%**. Dollar for dollar would be simpler to state, but the rate in a band from $150,000 to $300,000 would be about 54%. For that the half rate costs only about $1.2B a year more, so it is the one used here.
- **Why it is cheaper than B.** B gives every estate its first $150,000 free, the largest included. D gives the larger estates nothing. On the two-group reading the floor costs **$7.9B in FY2040** (B: $17.3B). The tail curve puts every larger estate above about $560,000, so this is the low side: estates in the band that are not heirs' estates are not counted.
- **B3.** With deferral and the home rule, $150,000 holds B3 (10.49% at worst, FY2039). $100,000 does not (10.56%). Without deferral the floor must be $200,000, phasing out at the same half rate to $600,000: B3 10.48% at worst and F2 +$195, at $9.4B.

**2. A surviving spouse defers.** Gains passing to a spouse are not taxed at the first death. The spouse keeps the original basis, and the gains are taxed at the second death.
- **What it costs on its own: about +1.0 to +1.1 points of FY2056 debt.** This confirms option C's figure.
  - About 40% of the tax passes to a spouse (judgment, 30-50%), and the survivor lives about ten more years on average.
  - In the first years almost none of it comes back, because nothing was deferred before FY2030. The plan collects 64% of the tax in FY2030, 82% by FY2039 and about 88% in the long run.
  - The loss is mostly delay of a tax that grows 4.4% a year: about $16B in FY2040, and about 12% of the tax for good.
- **What it buys.** No valuation and no tax at the first death, so a widow or widower never sells the house to pay. It also lowers the tax in FY2030-39, which is why the floor can be $150,000 rather than $200,000.

**3. The family home.** Today's exclusion, $250,000 of home gain a person ($500,000 a couple), was set in 1997 and never indexed. D replaces it at death with a full exemption for a principal residence up to a cap.
- **The judgment behind it.** Home gains above today's exclusion are taken as about 8% of the tax's base (range 4-12%), spread so that half of that excess is above $500,000 of gain. Grade D: no source on file measures it. Treasury's 2022 design keeps $250,000 a person, portable.

| Home rule at death | Cost in FY2040 | FY2056 debt (quick estimate) |
| --- | ---: | ---: |
| Today's exclusion, $250,000 a person | 0 | 0 |
| **Up to $500,000 of gain a person, portable ($1M a couple)** | **$4.3B** | **about +0.2** |
| Up to $1M a person | $6.4B | about +0.3 |
| Up to $2M a person | $7.5B | about +0.4 |
| No cap | $8.6B | about +0.5 |

- **Who it helps.** Modest homeowners are already spared: a home gain under $250,000 a person owes nothing today. Every dollar of a wider rule goes to homes with larger gains, mostly long-held homes in high-cost places. The first step, to $500,000, mostly reaches families who bought decades ago in places like the Bay Area or Boston. Steps above $1M mostly reach high-value homes.
- **The recommendation is $500,000 a person.** It restores the 1997 exclusion's value in today's dollars and leaves high-value homes taxed. B3 and F2 do not move, because the household run puts these gains in the top fifth.

**4. Simplicity: who files and what records** (estimates, from the note's two-group curve on Gale, Hall and Sabelhaus's 2021 data; the death count is CDC's 3.07 million in 2024).
- **No floor (A):** about 490,000 estates a year hold gains outside the home, and every one of them files the schedule of gains on the last return.
- **A $150,000 floor (B and D):** about 200,000 file. At $200,000, about 165,000.
- **With spousal deferral:** about 40% of the estates that would file at a first death file nothing until the second death.
- **Records.** Brokers have reported cost basis for stock bought since 2011 and for funds since 2012. The rest (older lots, real estate other than the home, a business) needs records. Treasury's design allows safe harbors where records are missing.
- **The home.** A $500,000 cap means only homes whose gain may pass $500,000 a person need a basis record, about half as many as at $250,000 on the judgment above.
- **No piece adds a test of the heirs.** Each reads only the decedent's own last return.

**D side by side** (full model where marked; the rest quick estimates on the measured runs):

| | A + row 21 | B + savings option 1 | **D as asked** | **D without the spouse rule** |
| --- | --- | --- | --- | --- |
| The rule | No floor; INC-1U about 12% wider | $150,000 flat floor | $150,000 phasing out at 50 cents to $450,000; spouse defers; home up to $500,000 a person | $200,000 phasing out at 50 cents to $600,000; home up to $500,000 a person |
| Cost in FY2040 (beside the re-estimate) | about $3.5B (INC-1U) | $17.3B | about $28B (floor $7.9B, home $4.3B, deferral about $16B) | $13.9B (floor $9.4B, home $4.3B) |
| FY2040 debt | 111.64% (full model) | 111.94% (full model) | **112.27%** (full model, the dollar-for-dollar run) | about 111.9% |
| FY2050 debt | 104.26% (full model) | 104.84% (full model) | **105.37%** (full model) | about 104.8% |
| FY2056 debt before savings | 99.99% (full model) | 100.75% (full model) | **101.41%** (full model); about 101.5% at the half rate | about 100.6% |
| Savings to reach about 99.5% | row 21 (−0.5): about 99.5% | option 1 (−1.4): about 99.3% | **all six priced reserve trims** (rows 14, 15, 21, 22, 23, 31; −1.9): about 99.5%. The four in option 1 (−1.4) leave it at about 100.0% | rows 21, 15 and 14 (−1.1): about 99.5% |
| A2 | 81.7% | 81.7% | 81.7% | 81.7% |
| B3, worst year (the guard: 10.5%) | 10.49% (FY2034) | 10.49% (FY2039) | 10.49% (FY2039) | 10.48% (FY2039) |
| F2, thinnest | +$31 (Q4, FY2030) | +$192 | +$184 | +$195 |
| Estates filing a year (estimate) | about 490,000 | about 200,000 | about 200,000, none at a first death to a spouse | about 165,000 |
| Reserve left for RSK-14 (low end +1.1) | about 1.5 points | about 0.5 | about 0 | about 0.8 (rows 22, 23, 31) |

The household figures for D come from the household model on D's own full-model build, with the heirs' share and deferral's year shape as the memo's runs set them. The A and B rows are this memo's earlier runs. Rows 21, 15 and 14 are the reserve trims in "Savings to keep FY2056 under 100%".

**Recommendation: D without the spouse rule, with rows 21, 15 and 14.**
- It spares small estates and the family home, the two things Espen named, and B3 and F2 hold.
- It costs less than B ($13.9B against $17.3B), and fewer estates file.
- It keeps about 0.8 point of reserve for RSK-14.
- The spouse rule is the costliest piece, about 1 point by itself. It would use up the whole reserve, leaving nothing if the tax raises as little as its low end.

If Espen wants spouses spared too, the cheaper route is to let a surviving spouse pay the tax on the home and other hard-to-sell assets over time, as Treasury's 15-year plan does. That is not priced here; with interest charged, its debt cost would be small.

**The question for Espen, in plain words.** Spare small estates and the family home, with the tax shrinking to nothing for large estates, and leave spouses under today's rule? That costs about 0.8 point of 2056 debt, paid for by halving housing stage 2's cap, dropping the state option for people below the line, and raising nursing-home residents' share to 30%. Or add the spouse rule too, which costs about a point more and uses every trim kept in reserve?

## D as current law would shape it, and what pays for it (December 18, evening)

Espen chose D with the spouse rule, "conformed to current practice and reasonable evolution of it", and asked whether the pay-fors are worth doing (about 18:50 UTC, through the lead). Nothing here is booked.

### 1. D against current law

| Piece | What current law does | What D does | Cost effect |
| --- | --- | --- | --- |
| Spouse | The marital deduction is unlimited for a U.S.-citizen spouse (IRC §2056). Today both deaths also step basis up (§1014) | No tax at the first death. The survivor keeps the original basis and the gains are taxed at the second death (Treasury's FY2022 design) | As priced: about +1.0 point |
| Trusts for a spouse | A QTIP trust qualifies for the deduction (§2056(b)(7)) | Qualifies for deferral the same way | Inside the 30-50% spouse-share range; no change |
| A spouse who is not a citizen | No deduction unless the property goes to a qualified domestic trust (§2056(d), §2056A) | The same: deferral only through such a trust | A little cheaper (a small share); not repriced |
| Unused floor | Today the unused estate-tax exemption passes to the survivor, but only by election on a timely estate return (§2010(c)(4)-(5); a late election allowed up to five years) | **Reasonable evolution:** the unused floor and home cap pass to the survivor automatically, with no return, since nothing is filed at the first death | **+$2.1B in FY2040, about +0.1 point** (on the spouse share, at the second death) |
| Home | $250,000 a person of home gain excluded on a sale; a surviving spouse keeps $500,000 for two years (§121(b)(4)) | $500,000 a person at death: $250,000 from 1997 carried to today's prices, then indexed; portable, so $1M a couple | As priced: $4.3B, about +0.2 |
| Community property | Both halves step up at the first death (§1014(b)(6)) | Carryover basis at the first death in every state, so couples are treated alike | No cost change (no tax at the first death either way) |
| Phase-out | No counterpart | Kept at 50 cents a dollar, about 40% in the band | As priced |

**D, repriced:** about **101.6% of GDP in FY2056** before pay-fors. That is the full-model run (101.41%), plus the half-rate phase-out (+0.06) and automatic portability (+0.1). Reaching about 99.5% takes about 2.1 points.

### 2. The pay-for candidates, tested

**What limits the choice: B3.** D leaves B3 at 10.49% in its worst year, against the guard's 10.5%, so anything that takes income from working households below the top fifth breaks it. The household run on D's own build tested each lever that reaches them:
- **The corporate rate,** +1 point: B3 10.62%; F2 falls to +$135. Corporate tax falls partly on wages. At +0.5 point, B3 is 10.55%.
- **The VAT,** +0.1 point: B3 10.66%.
- **The surtax,** +0.25 point: B3 10.50%, exactly at the line, with F2 unmoved. At +0.5 point, B3 is 10.54%.
- **None of the reserve trims moves B3.** Row 31 thins F2 by about $18.

Every line below is `goal_cost.py --estimate`. FY2040 dollars are divided by FY2040 GDP ($54.2T).

| Candidate | FY2056 points | Who it touches | What it changes (decision) | Burden | B3 / F2 | `--estimate` |
| --- | ---: | --- | --- | --- | --- | --- |
| **(b) Estate tax rate 45% to 50%** | about −0.25 (rough: $4-8B; no lever on file) | Estates above $3.5M, the top 0.2% (the `estate` key) | E1, the estate tax at 2009 parameters (REV-E1, option C35) | None new: the same return | none / none | `yearly:2030:-0.00922` (at $5B) |
| **(b) Surtax +0.25 point** above $100K/$200K of AGI | about −0.9 | Filers above the line, about a quarter of returns (estimate); $50 on $120,000 of AGI | G24 B's surtax, 3 points from FY2037 (`DEC-2026-11-25-14`, `DEC-2026-12-06-01`) | None new: one rate on the same return | **10.50%**, at the line / none | `yearly:2037:-0.04036` |
| (b) Corporate rate +1 point (28% to 29%) | about −1.0 | Shareholders and, partly, workers | G1, the 28% rate | None new | **10.62%: breaks B3** / +$135 | `yearly:2030:-0.03282` |
| (b) VAT +0.1 point | about −0.2 | Everyone who buys | G24 B's VAT, held at 2.88% (`DEC-2026-12-06-01`) | None new | **10.66%: breaks B3** / none | `yearly:2035:-0.0098` |
| (a) Row 21: housing stage 2's cap at half | about −0.5 | About 400,000 fewer extremely low-income families housed | `DEC-2026-11-24-09` (S11) | Longer waits | none / none | `yearly:2035:-0.01993` |
| (a) Row 15: the state option below the line dropped | about −0.5 | People below the line in states that would use it (count not on file) | `DEC-2026-11-11-04` | Fewer served | none / none | `yearly:2035:-0.02583 yearly:2040:0.00731` |
| (a) Row 22: 750,000 down-payment awards, not 1,000,000 | about −0.3 | About 225,000 renter households | `DEC-2026-11-09`/`-10` series | Longer waits | none / none | `yearly:2031:-0.01033` |
| (a) Row 14: nursing-home residents pay up to 30% of the care part, not 20% | about −0.2 | Nursing-home residents | `DEC-2026-11-11-04` | Homes collect more | none / none | `yearly:2035:-0.00922 yearly:2040:0.00261` |
| (a) Row 31: SNAP's earned-income deduction at 32.5%, not 45% | about −0.4 | Working SNAP households | `DEC-2026-11-13-03` | None new | none / −$18 | `yearly:2030:-0.01494` |
| (a) Row 23: housing stage 3 two years later | about −0.1 (one-time) | Disabled renters | `DEC-2026-11-10-03` | A wait | none / none | `once:2039:-15 once:2040:-15` |
| (c) Home cap back to today's $250,000 | about −0.2 | Long-held homes with gains of $250,000-500,000 a person | Undoes D's home piece | More basis records | none / none | `yearly:2030:-0.00812` |
| (c) Dollar-for-dollar phase-out | about −0.06 | Estates with $150,000-300,000 of gains | D's phase-out rate | A rate of about 54% in the band | none / none | `yearly:2030:-0.00203` |
| (c) Interest on long deferrals | not priced | Surviving spouses | D's spouse piece | **Dropped.** Under carryover basis no tax is computed at the first death, so there is nothing to charge interest on without valuing every estate then, the burden deferral avoids | — | — |
| (d) A smaller margin | each 0.1 point is about $2B a year | Nobody now; it is room against RSK-14 | The aim of about 99.5% (`DEC-2026-12-18-02`: under 100%) | None | none | — |

The six reserve trims were checked against their source memo ([`../memos/R07-R17-P4-trims.md`](../memos/R07-R17-P4-trims.md), part 2) and priced again on today's path. The netted health-fund rows (15, 14) are as in "Savings to keep FY2056 under 100%".

### 3. Ranked, least harmful first

1. **The estate tax rate, 45% to 50%.** It falls on the same top estates as D's tax and on no one else, so B3 and F2 do not move. The figure is rough until it is scored.
2. **The surtax, +0.25 point.** A small step on a tax the plan already has: about $50 a year on $120,000 of AGI. It holds B3, but exactly at the line, so B3 would have no room.
3. **A smaller margin, about 99.8% instead of 99.5%.** This is safe only if the reserve trims stay unused, because they are RSK-14's backstop.
4. **Row 22, fewer down-payment awards.** It slows a new program rather than cutting a service people have.
5. **Row 21, half of housing stage 2's cap.** It is real harm: about 400,000 fewer of the poorest families housed.
6. **Row 15, the state option dropped.** People below the line lose coverage, and the number is not on file.
7. **Rows 14, 31 and 23.** Row 31 reaches F2.
- **Not recommended:** the corporate rate and the VAT, because each breaks B3. Lowering the home cap or going dollar for dollar would undo what Espen asked for, for little money.

### 4. Recommendation

**First choice, about 99.65% in FY2056:** the surtax +0.25 point, the estate tax at 50%, row 22 and row 21. About −1.9 points.
- It uses only two of the six trims, and leaves rows 15, 14, 31 and 23 (about −1.2) in reserve for RSK-14.
- The cost: B3 sits exactly at 10.50%, and about 400,000 fewer families are housed.

**Second choice, about 99.85%, with no tax increase on households:** the estate tax at 50%, plus rows 21, 15, 22 and 14. About −1.7 points.
- B3 keeps D's 10.49%.
- It takes four trims, leaving rows 31 and 23 (about −0.5) for RSK-14, and a margin of about 0.15 point.

**Why not the six trims alone:** about 99.65%, but nothing left in reserve, and two of the trims reach people the plan set out to help.

**In plain words for Espen.** D with the spouse rule, shaped as the law already treats spouses and homes, costs about two points of 2056 debt. The cheapest way to pay that adds:
- a quarter point to the surtax on incomes over $100,000 ($200,000 for couples);
- five points on the estate tax for estates over $3.5M;
- 750,000 down-payment awards instead of a million;
- half of housing stage 2's growth.

This keeps most of the reserve for the risk that the tax raises less than hoped. The other way avoids any tax rise on incomes but cuts more: the estate tax step, plus four of the reserve trims. Raising the corporate tax or the VAT would push the plan's goal for working people without children past its line, so neither is offered.

## How the figures were made

- **Base.** The re-estimate's levels are the full model's on main after #723 (bookings 1 and 2). The household runs were made on the same inputs before #723's last review fix, which moved MR1 by $2.4B and Q4's average by $2; no B3 or F2 reading changes at the memo's precision.
- **Household runs.** Each run patches the death-gains rows' D3 key on the branch and restores it afterwards:
  - G6 and the rates-at-death row G6D carry `death_gains (1-k)*x; capital k*x`, where k = 1 is the central heirs' share (15% below the top fifth) and k = 0.25 is option B;
  - INC1U's amount is scaled by 1.12 for option A;
  - for option C, the heirs' window total is scaled by the deferral's average and shaped by year (0.60 in FY2030 to 0.83 in FY2039).
  - The script is [`hs3-g6-heirs-runs.py`](hs3-g6-heirs-runs.py) (run from the repository root with a case as JSON, for example `'{"k": 0.25}'`); each run is `household_distribution.build()` and `take_home_views`.
  - A2 counts workers' take-home pay, which the tax on gains at death does not reach, so it does not move. The scenario app's quicker A2 estimate gave 81.4% at k = 1.
- **Cost to the goals.** `goal_cost.py --estimate` with each option's yearly cost as a share of FY2040 GDP ($54.2T), added to the re-estimate's full-model levels.
  - FY2050 is not part of the estimate's output. It is scaled at the re-estimate's own ratio of its FY2050 to FY2056 effect (0.80), so it is rougher.
  - Option A prices INC-1U's FY2040 cost, $29.4B, times 0.12, from FY2035.
  - Option B prices the heirs' share given up, 15% × 75% of the death-gains tax that reaches them ($86.2B in FY2040).
  - Option C prices a 40% deferral share (judgment, range 30-50%), collected about ten years later, on the death-gains tax of $107B in FY2040.
- **What would change the answer:**
  - a measured share of the tax paid by heirs below the top fifth, which no source gives at zero exemption (part 2, item 9);
  - a JCT score of the broad design, which would replace the re-estimate's own range.

## Handoff (December 18, for the next session)

This section is a work note for the next session on this branch, not part of the memo for Espen. The lead handed the step on when the session that wrote it reached its context limit. `DEC-2026-12-18-01` and `-02` were not yet in `charter/decisions.md` on main when this was written. Read them there before acting: the next steps below follow the lead's description of them.

**Done on the merged base** (branch `claude/dec17-hs3g6-rebased`, from main after #723):
- **Booking 3 rebased.** It sits on main in `models/bookings/hs3_g6_booking.py` (`--write`, `--check`).
- **Inputs.** It writes G6 restated, plus the new rows G6D and HS3L. The new rows go into the ledger, provisions, profiles, `fiscal-years.csv`, `policy-accounts.csv`, D3 (both `option` rows in Q-G) and the household, inventory and reconciliation lists.
- **Delivery spending sort.** G6D and HS3L have rows in `models/tools/delivery/spending_sort.csv`. Without them the delivery model fails with `KeyError ('G6D', 'revenue')`.
- **Measured on the full model.** FY2056 debt 99.09% → 99.84% (+0.750); FY2040 111.28% → 111.60%; FY2050 → 104.15%.
- **Debt account.** It has the re-estimate row, as `#725` (a guess at the next PR number; check it when the PR opens).
- **Pinned figures updated** for the booking: democratic renewal's gap and shares, `test_fiscal_path`/`revision` (99.8), the scenario app, the brief, ledger rounding (22.25), health financing (DEC17 by year), and the household reconciliation's Q4.
- **Risk register.** RSK-14 is in `risks.csv`.
- **Settlement.** Part 5 of `2-settlement.md` covers HS3's yield risk.
- **Memo figures** are refreshed to the merged base.

**Update 2 (December 18, evening):** option D is priced (memo section and `hs3-g6-option-d.py`); its full-model runs were scratch commits, not on the branch. To book D, `hs3_g6_booking.py` needs a design switch (floor, phase-out rate, home cap, deferral as G6/G6D year shapes in `fiscal-years.csv` with perm f(2040)/f(2039)); the provisions engine then needs those shapes too (its path tests fail without them).

**Update (December 18, session_01UQzgBx8S5vzJpTouZgWsxL):** the floor is sized ($150,000), booked in `hs3_g6_booking.py` (G6, G6D and their D3 parts) and measured; the memo's "The floor" and "Savings" sections went to the lead. Still to do after Espen picks a savings option: book it, reset `CHECKPOINTS`, fix the debt-account rows (the #725 row's figures and PR number), then items 1 and 4 below. The rebuild loop is scripted in the session's scratchpad, not the repository: rerun it from the list below.

**What is left:**
1. **The rebuild has not passed.** It stops at `goal-cost`, because `test_goal_cost.py`'s Checkpoints test fails while booked debt runs 0.05 point or more above a checkpoint. FY2040 is 111.60% against 111.265%; FY2050 is 104.15% against 103.549%. That is expected until the checkpoints are reset, which belongs in the booking PR. In `models/tools/goal_cost.py` the line is `CHECKPOINTS`; cite the decision.
2. **Size `DEC-2026-12-18-01`'s floor** with the run script below, which reads B3 by year and F2.
   - The memo's option B (k = 0.25, heirs below the top fifth paying a quarter of their share) held B3 to 10.49%. It cost about $9.7B in FY2040 (`yearly:2030:0.0179`).
   - Translate the floor into the share kept (`hs3-g6-joint.py`'s `kept()`) and the revenue lost. Rebook G6 and G6D on that floor in `hs3_g6_booking.py`, using `J.joint(exemption_m, case)`.
3. **2-4 savings options of about 0.5 point** (`DEC-2026-12-18-02`). Give each its `goal_cost.py --estimate` line.
4. **One booking PR,** with the re-estimate, the floor and the checkpoint reset. Then the full checks.

**Commands and scripts:**
- `python3 dossiers/foundations/fair-financing/notes/hs3-g6-heirs-runs.py '{"k": 0.25}'`. Run it from the repository root, after a rebuild (it needs `build/`).
  - `k` is the share of G6 and G6D's tax moved to the capital key (k = 1: heirs below the top fifth pay 15%).
  - `inc` scales INC1U; `defer` is a list of FY2030-39 factors.
  - It patches `incidence-rows.csv` and `incidence-phase-in.csv`, then restores them. Each run takes about 3-4 minutes. Don't run two at once.
- **The rebuild loop.**
  - Run `bash models/tools/run-all.sh --write --jobs 1`.
  - On a failure, copy the build outputs that exist into place (the `OUT=(` list in `run-all.sh`).
  - Then regenerate the notes:
    - `settlement_booking.py --report`, with the last newline stripped;
    - `--write` on `take_home_views`, `health_trust_fund`, `fiscal_path`, `fiscal_dynamic`, `fiscal_frontier`, `cli1_tail`, `fiscal_revision`, `household_reconciliation` and `household_distribution`;
    - `delivery/demand_world.py`, `delivery_run.py` and `findings_tables.py`;
    - `recovery-budget/model.py --output-dir build`, then `whole_federal_report.py`;
    - `accounts/build_ledger.py --audit build/recovery-budget-audit.csv`;
    - `provisions_report.py`, `goal_cost.py --goals-out`, `build_scenario_app.py`, `energy/baaja_run.py`;
    - `household/run.py --update-snapshot`.
  - Then rebuild again. Commit before each rebuild, because the contract test reads `git status` on the inputs.
- **Before the PR:**
  - regenerate `fy2029_cash.py`, `build_day.py` and `build_site.py`;
  - bump the changed models' versions and changelogs, record runs with `--record`, and set `assessed_version` in `models/toolkit.csv`.
  - Then run `bash .github/scripts/run-checks.sh`.

**Traps:**
- **Change-event line numbers.** `models/tools/delivery/change_events.csv` (and `dossiers/foundations/delivery-capacity/research/data/change_events_all.csv`) cite dossier lines by number. Inserting lines into `2-settlement.md` moves them, and the delivery test fails. Shift the references.
- **The G6D key.** G6D sits on `death_gains`, as G6 does. Moving either to `capital` (the heirs' share) is the booking decision, and it moves B3 by year.
- **The checkpoint test** above.
- **Concurrent rebuilds.** Never run two rebuild loops at once in one worktree. They corrupt `build/`.
- **Hash-pinned outputs.** Any change to `moving_america.py` changes source hashes in the energy and budget results.
- **The climate adoption hash.** The climate pricing export is hash-pinned in `climate-adoption.json`. Reconcile its rows if the carbon model moves (see #723).
