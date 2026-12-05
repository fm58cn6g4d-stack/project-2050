# The estimation-bias audit

Role: the project-wide audit Espen asked for on December 3 (`DEC-2026-12-03-09`, with the inflation question of `DEC-2026-12-03-12`), run before the R07-R17 debt packages are chosen (`DEC-2026-12-05-05`). Status: analysis note, December 5, 2026, on main at `3d76905`. It books nothing and changes no model, input or generated output. Written by `session_01UQzgBtXhwf1PW1y59Daoo1`. Every debt figure marked "estimate" is `python3 models/tools/goal_cost.py --estimate`, a rule of thumb, not a model run. Dollar figures are nominal billions by federal fiscal year.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8B (4.25% of GDP) in FY2040. Debt held by the public is 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`DEC-2026-12-03-01`; `fair-financing/notes/whole-federal-budget.md`). The general fund's margin is a separate measure and is not a surplus.

## Part 1. The answer, in one page

**Yes, there is a persistent bias, and it does not run the way Espen suspected.** The plan's three kinds of numbers were built in three different ways, and each way leans in its own direction.

1. **Costs were built from the bottom up and reviewed hard, so their errors were found.** The health review alone took $612B off FY2040 gross cost. What remains is mixed: some lines sit high in their own range (paid leave, the child benefit, the capacity ceilings), and the two largest care programs sit at the bottom of the outside range (long-term care, child care). Espen's hunch is right about specific lines and wrong as a general rule.
2. **Revenue was taken from published scores at face value, and it leans high.** Rows scored by more than one office were booked at the highest one. Scores from before the 2025 tax law were moved five years forward by a multiplier. About $750B of FY2040 revenue has no official score at all and is booked at the midpoint of the project's own range. Nearly every revenue correction the project has made so far went down.
3. **Savings were booked at the full design target.** The health budget cap, the defense path and the states' payment are each booked at 100% of what the law would ask for. None has a score and two have no precedent. These are in the risk register already; the audit adds how they were sized.

**What it moves.** The corrections I can size add up to about **+5 points of FY2056 debt** (range about +2 to +9) and about +2 points in FY2040, all as estimates. So the distance the packages must cover to reach 97% is nearer 21-22 points than the 16.5 in the draft memo (#605). The largest single item is the corporate-rate row: about +3.8 points.

**What should change.**
- Book the corrections in part 4 as re-estimate rows with the chosen package.
- Adopt one rule for which score a revenue row uses (memo M1).
- Name the items for "do fewer things well" from the list in memo M2; the lines booked at round legacy figures with no design are the first place to look, about $164B in FY2040.
- Read inflation risk as mostly a risk about health and care prices and about real interest rates, not about the general price level (part 3.6).

**Confidence.** High that the revenue lean exists and on its direction: it rests on an official comparison of the same proposals. Medium on sizes: none is a model run, and the 2025 law's effect on the bases is unscored. I did not re-derive any model.

## Part 2. How I looked

- I read the booked lines of case `mixed` (`legacy/sources/recovery-budget-audit.csv`), the ledger inputs, the cost files, the settlement, the reviews and the risk register, and traced the largest lines to their sources.
- Five read-only helpers did the tracing for health, revenue, defense with inflation and interest, the non-health cost lines, and the record of past corrections. I re-read the lines I rely on most; those are marked **verified**. Claims taken from a helper's reading are marked **helper**. My own arithmetic is marked **inferred**.
- One new outside source: CBO, *An Analysis of the President's 2025 Budget* (publication 60814, October 2024), which gives JCT's scores of the same Treasury proposals the ledger books. It is not in the library yet; adding it is owed with the corrections.
- Everything is weighed as evidence, not as a default (`DEC-2026-11-13-15`). Where the repository already holds a finding, I cite it and say what this audit adds.

## Part 3. Findings

Each finding gives its evidence, direction, size on the whole budget, where it sits and my confidence. "+" raises debt.

### 3.1 The pre-2025 revenue scores: booked at the highest scorer

**Where:** `models/data/inputs/ledger-revenue.csv`, rows G1, G3, G5, H1b, C38, G7; `fair-financing/1-audit.md` item 22; RSK-04.

**Evidence.**
- **Verified.** G1 (corporate rate to 28%) is booked at $1,650B over FY2030-39 and $201.4B in FY2040. That is Treasury's FY2025 Green Book figure, $1,350B for FY2025-34, times about 1.2 (`legacy/sources/corporate-revenue-source-check.md`).
- **Verified (new source).** JCT scored the same proposal in the same year at **$881B**, $469B lower. CBO's report says its and JCT's estimates of the proposals they scored were $1.1 trillion lower than the Administration's: $2.8T against $3.9T, 28% less. The five largest gaps were the corporate rate (−$469B), IRS funding (−$140B), the buyback tax (−$87B), the foreign-income changes (−$72B) and the pay-deduction limit (−$56B).
- **Verified.** CRFB, the Tax Foundation and the Yale Budget Lab each put the corporate rate near $1.0T, and Penn Wharton at $1.2T (CRFB, 2024, citing all four). So four independent estimators and the official scorer sit below Treasury.
- **Verified.** The repository saw this in October: the source check found "roughly $500B" between the Treasury and CBO arithmetic and said the choice was unresolved. The ledger's own note for G1 reads "Treasury; CBO $135.7B per point". The lower figure was known and the higher one was booked.
- **Not every Treasury row leans high.** H1b's source ($412B) is below JCT's $435B for the same proposal. The lean is concentrated in the corporate rows and IRS enforcement.
- **Helper.** The window multiplier itself runs a little high: ×1.2 to ×1.32 where corporate receipts grow ×1.18 between the windows (G5, G6, C18, G7).
- **Verified.** None of this yet counts the 2025 law, which narrowed the corporate base (permanent expensing, a looser interest limit) and changed the foreign-income rules. A later-year multiplier "cannot repair that legal-baseline difference" (the source check).

**Direction and size (estimates).**

| Re-estimate | FY2040, $B | FY2040 debt | FY2056 debt |
| --- | ---: | ---: | ---: |
| G1 at JCT's $881B, same ×1.2 | −70 revenue (0.13% of GDP a year from FY2030) | +1.5 | **+3.8** |
| G1 at the independent $1.0T | −52 (0.097%) | +1.1 | +2.8 |
| G5's buyback half at JCT (−$87B of $303B) | −13 (0.026%) | +0.3 | +0.8 |

G3's JCT score is also lower ($191B against Treasury's $246B), but G3 and G9 together need one score against the 2029 baseline, where the top rate is 37% for good; I leave it unsized.

**What this adds to RSK-04.** The register carries "pre-2025 scores 10% low" as a risk with no direction. For the rows above it is not a risk: the central estimate is lower, by a documented amount. That part should move from the register to the debt account.

**Confidence:** high on the evidence and direction; medium on the size, until the row is scored on current law.

### 3.2 Revenue with no score, and how revenue grows after FY2039

**Where:** the ledger; `models/data/inputs/fiscal-profiles.csv`; `models/tools/budget/assumptions.md`, ASM-PROF-REVENUE.

**Evidence.**
- **Helper, spot-checked.** About **$753B of FY2040 revenue has no official score**: G9 ($181.9B, sized from a think tank's share figure relayed by a news article), the four health streams HS1-HS4 ($324.9B, round figures built on a campaign's numbers; CRFB scored the wealth tax at about 47% of the campaign's claim), G11 ($81.5B, a preliminary 2021 score carried forward), G8 gross ($54.8B), and C39, C43, C35, C40, C41 ($110B). With the settlement's S12-S14 it is about $1,066B. All are booked at the midpoint of the project's range except HX and C3A, which are booked at the top of theirs.
- **Verified.** Overlaps among the top-end rows are netted "by label, not by computation" (`1-audit.md` part B1): one flat 15% haircut (GX) covers four rows, and thirteen rows carry no behavioral adjustment of their own. The stack note's finding that the wage stack yields 60-64% of statutory revenue at the working elasticity, against 80-85% booked, is still unbooked (RF-010).
- **Verified.** After FY2039 each revenue row grows with CBO's matching receipts category "including bracket creep, which helps the maturity test" (ASM-PROF-REVENUE, "decided by: unrecorded"). Individual receipts grow 1.92 times from FY2040 to FY2056 and GDP 1.77 times. That is right for a change to bracket rates. It is not right for flat-rate taxes on a base that grows with the economy: the wealth tax, mark-to-market, gains at death, the investment-income rows and the household health contribution (HCU).
- **Inferred.** Those flat-rate rows are about $1,380B in FY2040. Growing them with GDP instead lowers FY2056 revenue by about $205B (0.21% of GDP), building from zero in FY2040.

**Direction and size.** Flat-rate growth: about **+1.5 points of FY2056 debt**, nothing in FY2040 (estimate; medium-low confidence, since some of these bases may truly outgrow GDP). The unscored rows: direction leans high by the pattern of 3.1 and 3.3, size unknown; each 15% is about $113B in FY2040 and +6.2 points by FY2056 (estimate).

**Confidence:** high that the rows are unscored; low on what a score would say.

### 3.3 The record: which way corrections have gone

**Where:** `1-audit.md` part D; `2-settlement.md` part 6; `health-cost-review.md`; `review-findings-ledger.md`; the budget model's changelog.

**Evidence (helper; I checked the health total and the debt account).**
- **Health's gross cost: found too high.** Six corrections down (−$1,180B in FY2040) and three up (+$329B); net −$850B of errors, −$612B with one cautious judgment (`health-cost-review.md`, the corrections table).
- **Revenue and timing: found too favorable.** H1a counted twice (+$236B to the decade gap); the VAT's yield cut from $105B to $90B a point; the exclusion revenue cut from $1,043B to $966B; the carbon rows cut; receipts booked before their legal start; the deduction limits rescored at 0.45 of their old yield for the 2025 law. One small correction went the other way (S01, $6.5B).
- **Costs left out, then added:** transportation's offset and draw, CHIP, the status-rule saving, three Social Security cash effects.
- **On the booked deficit,** eight corrections made the plan look worse and six better. In FY2040 dollars the "better" side is larger (about −$169B against +$67B), but $148B of that is two steps agents took while closing the stage G gap (the HI grant and the avoidance allowance), one of which the reviewer disputed.

**What it shows.** Not one bias but two, by kind: cost levels were first booked high, and revenue, timing and interactions were first booked favorably. The cost side has had its review. The revenue side has had an audit of arithmetic (stage G step 1) but not of the scores themselves; item 22 deferred that to "the lead-up to 2028".

**Confidence:** medium. The tally is from documents, since the clone's history is shallow, and policy changes are excluded by judgment.

### 3.4 The health cost cap, and how the health line is reached

**Where:** `models/bookings/health_booking.py`; `health-cost-review.md`; `fair-financing/8-health-trust-fund.md`; RSK-01.

**Evidence (helper; growth rates recomputed by me).**
- **The level.** HLT-7 is $3,532.1B in FY2040: plan spending of $4,251B net of replaced federal money, less administration at 4% (−$85B), drug prices 25% lower (−$114B), the cap D2 (−$249B) and the states' payment, plus transition help. National health spending comes out 8% lower in FY2040, "toward the low end" of CBO's range of −13% to +5%, near Urban's −6% and PERI's −10%.
- **Assumption by assumption it is mixed.** Cautious: other private services at 1.1-1.2 times Medicare (+$238B, the top of the range); provider-side administrative savings not counted. Favorable: induced use at 1.5% ("perhaps low"; doubling is +$117B); physicians at 1.05 times Medicare (+$172B at 1.10); Medicaid hospitals at the Medicare index on trade-association data (+$153B at 0.85). Middle: hospitals at 1.15, drugs, administration.
- **The cap (D2)** holds the plan's own gross spending to GDP growth plus one point from 2037. It is booked in full: −$249B in FY2040 and −$526B in FY2056. The project's own evidence says it has never been achieved (EV-CAR-742). The mechanism is "global hospital budgets and an update rule for fees", not yet specified. A fiscal backstop exists (G13), so a miss lands on the base rate, not on debt.
- **After FY2039 the line grows faster than its own cap.** Every component follows CBO's total net Medicare outlays: 4.78% a year over FY2040-56, which is GDP plus 1.16 points and includes Medicare's enrollment growth. The cap is GDP plus 1. `fiscal-years.csv` says so: the method "understates a GDP + 1 cap's widening saving (cautious)". **Inferred:** holding the booked line to the cap it claims lowers FY2056 gross by about 2% (about $300B gross; my estimate of the net federal share is 0.1-0.2% of GDP).
- **The financing grows slower than the cost by design.** The employer contribution grows with payroll (3.70% a year), so the general fund's transfer rises from $538B (0.99% of GDP) in FY2040 to $1,524B (1.59%) in FY2056 (`8-health-trust-fund.md`). That is a booked, visible drift, not an error.
- **An unreconciled figure:** the booking's errors-fixed gross is $7,935B in FY2040 and the review's is $7,795B. I did not find the bridge.

**Direction and size.** The level: no lean I can sign; the known ranges are roughly ±$150-250B per assumption in both directions. The cap: favorable by construction, already RSK-01 (+10.0 points if it never arrives). Growth after FY2039: cautious, about **−1.7 points of FY2056 debt** if the line is held to its own cap (estimate, medium-low confidence), and it is only coherent to book that if D2 stays booked.

**Confidence:** medium. I did not open the health-coverage model.

### 3.5 The defense cap, and how it is reached

**Where:** `2-settlement.md` part 7.3; `memos/G10-defense-path.md`; `models/tools/financing-protection/budget_scan.py`; RSK-08.

**Evidence (verified in the code and the memo).**
- **S07 (−$41.9B in FY2040, −$541.5B in FY2056) is entirely a difference between two conventions.** After FY2036, CBO's long-term outlook carries discretionary spending as a share of GDP, so the baseline's defense grows with the economy (2.27% of GDP held). The plan holds FY2036's dollars and grows them with the GDP price index, about 2.0% a year. No program is cut. The memo says so: the baseline is "a scoring convention for the long-term outlook, not a law or a plan".
- **Flat on that index is not flat in what defense buys.** Pay and health inside defense rise faster than prices; the memo cites CBO finding the department's own plans cost about 11% more than inflation over ten years. Held flat for twenty years, the booked path buys a force roughly a fifth smaller by FY2056 (inferred from that rate). It reaches 1.64% of GDP, below any year since at least 1962.
- **S08 (−$59.5B in FY2040)** is 5% off the path from FY2033. "The 5% is a working assumption, not a score. No independent estimate of this package exists" (memo G10); the range is 3-7% and there are no dollar figures for the named cuts. Its TRICARE fee piece ends in 2035 when the single plan covers everyone, and the 5% continues with nothing named to replace it.
- **Running the other way:** the rule that caps the FY2029 base at CBO's path (G10.2) would save $131-424B over the decade against a 2027-28 buildup and books nothing; savings in TRICARE and VA purchased care ($36-68B) are uncounted.

**Direction and size (estimates).** S07 as booked is a real saving against the baseline the project uses, but it is a commitment to a shrinking force, not an efficiency. If defense were instead held flat in what it buys (indexed half a point faster), about **+1.8 points of FY2056 debt**. S08 at the low end of its range (3%): about +$24B in FY2040 and **+1.2 points**. Without S07 at all: +6.2 (RSK-08).

**Confidence:** high on how the figures are built; the choice of defense level is Espen's and is decided (`DEC-2026-11-24-01`, `-02`).

### 3.6 Inflation: how costs, revenue and interest respond

**Where:** `models/tools/budget/assumptions.md` (ASM-CPI-PATH, ASM-RATE-NOFEEDBACK, ASM-PROF-REVENUE, ASM-PROF-HEALTH); `fair-financing/review-milestone.md` B-1; the indexation list (`claude/fable-2b-indexation`); RSK-07, RSK-10 to RSK-12.

**What the model does today (helper, spot-checked).** Everything is nominal on CBO's February 2026 path: prices about 2.0% (GDP index) and 2.3% (CPI), nominal growth 3.5-3.8%, average interest on the debt rising from 3.8% to 4.2%. No line responds to a different price path. The scenario app's "higher inflation, higher interest" case changes interest only.

**How each side would respond.**
- **Spending.** Almost all of the plan's spending rises with prices or faster. Of FY2040 outlays, about $660B follows the CPI (the child benefit, food and income lines), about $810B follows GDP (child care, paid leave, capacity), and about $4,060B follows health costs. A general rise in prices passes through to all three within a year or two.
- **Revenue.** Almost all of the plan's revenue is a percentage of wages, income, profits or sales, so it rises with prices too. A few thresholds are fixed in dollars and raise more under inflation (Social Security's $250,000 line; the child benefit's phase-out lines). The indexation list counts 11 amounts stated as fixed and 213 not stated; until those are settled (`DEC-2026-12-04-33`), this side cannot be sized.
- **Interest.** Debt stays above 110% of GDP, so interest is the most exposed line. But it is exposed to the *real* rate. If prices and rates rise together, nominal GDP rises as well and the debt ratio falls at first, while existing bonds are repaid in cheaper dollars; it worsens only as far as rates rise by more than inflation. A point on rates with no extra growth is +22.6 points by FY2056 (RSK-07).

**So a general price rise is close to neutral for the debt goal.** Three things are not neutral:
1. **Health and care prices rising faster than other prices.** Spending is weighted to health and care wages (about 70% of new outlays in FY2040), and revenue is weighted to payroll and income. Each tenth of a point of extra yearly health-cost growth is the same exposure as a tenth of the D2 cap missing. This is the plan's real inflation risk, and RSK-01 and RSK-10 are where it lives.
2. **Real interest rates.** The plan's r − g is +0.2 to +0.6 on debt above 110% of GDP. The model lets rates respond to nothing (ASM-RATE-NOFEEDBACK). The project's own symmetric reading with feedback puts FY2056 debt at 117.9% from feedback alone, about +4 points (`notes/dynamic-results.md`, reading A).
3. **The one-time price steps.** The VAT's price rise lifting indexed benefits was priced once (+$120B in FY2040 at the old 4.56% rate) and dropped when the VAT was declined; it did not return when the VAT was rebooked at 2.88%. **Inferred:** on the same formula it is about $101B in FY2035 and $120B in FY2040, about 0.22% of GDP. That is a gross figure. The booked VAT is already net of a 25% offset that assumes prices do *not* rise and incomes fall instead; if prices rise, that offset mostly goes away (about +$87B of revenue in FY2040). Net, the price-rise reading costs about 0.06% of GDP: about **+1.4 points of FY2056 debt** (estimate, low confidence; gross +5.2). The carbon fee has no row at all; by the same formula it is roughly $54B a year gross.

**Smaller leans.** CPI rows use 2.3% where CBO has 2.27% (cautious, tiny). Lines extended with GDP after FY2039 that are driven by prices and staff, not by the economy's size (capacity, immigration services), grow slightly too fast: about −0.2 points (estimate).

**Confidence:** medium on the reasoning; low on the VAT net figure.

### 3.7 The cost lines outside health

**Where:** the dossier cost files; `models/data/inputs/ledger-bills.csv`; `agenda/agenda.csv`.

**Evidence (helper; the child-benefit and paid-leave lines verified).**

*Booked high in their own range:*
- **Paid leave** is booked at the high take-up case, $1.4T over the decade against a central $0.9T: "the prudent basis for the fund" (`secure-floor/6-cost.md`). FY2040 benefits are about $197B against the memo's central $130B. The fund pays for itself, so debt barely moves; what moves is the contribution rate workers see and the A2 take-home test, which counts the same high benefits.
- **The child benefit** is booked at $1.85T. The dossier's own check at full take-up gives $1.45-1.5T, and the Tax Policy Center's score moved to the 2030s gives $1.6-1.7T. The file says the range "is not trimmed here" and that "a JCT or Treasury score would settle it". The $500 dependents credit it ends is a saving of $5-7B a year that is not counted. Against the outside score the booking is about $20B a year high: about **−1.5 points of FY2056 debt** (estimate, low confidence: the dossier gives reasons for the higher figure).
- **Capacity** is booked at Espen's October 26 ceilings: CAP-7 $279.2B against $249.5B allocated bottom-up, and the surge $98B against a review midpoint of $59.8B. The difference is a named contingency of up to $78.5B.
- **Housing** assumes 90% of vouchers lease up, which the file calls the cautious, cost-raising case; national programs run 84% and the emergency vouchers reached 67%.
- **LAB-10** is $14.0B in FY2040 where its memo says $11-12B.

*Booked low in their own range:*
- **Long-term care** (HLT-9, $444B in FY2040) sits inside the CBO-based range and below Urban's; at Urban's best guess it is about **+$330B in FY2040**, which is about +14 points of FY2056 debt (estimate). It is the largest cost exposure not on the risk register. Earlier errors here ran low: $215B became $380B.
- **Child care and pre-K** "sits at the bottom of" a CBO-scaled $150-200B.
- **Clean-energy credits** (CLI-1) are booked at $0.76T where the project's own energy model counts $0.90-1.04T; the file says the gap is "disclosed, not booked". About **+0.5 points** (estimate), since the credits end by FY2047.

*Booked at round figures with no design:*
- Lines at specification level L1 (a direction only) total **$163.7B in FY2040 and $1,297B over the decade**: Title I and IDEA (EDU-1, $44.0B), higher education (EDU-5, $36.2B), universal school meals (EDU-3, $30.5B), "AI and work" (AI-4, $29.5B gross, about $17.7B after the October trim), veterans' capacity (NSC-10, $9.3B) and smaller ones. Their sources read "unscored", "session estimate" or a round number, and every education money row is unscored (`legacy/domains/domain-education.md`). Meals and higher education are at full scale in their first year. `charter/PLAN.md` says "a direction can be approved as a direction; its cost is not booked as if it were a specified program". These are.
- Lines at L2 add $276.6B in FY2040, most of it housing, capacity and clean power, which do have designs.

**Direction.** Mixed. The lean Espen suspected is real for paid leave, the child benefit, capacity and the L1 placeholders, and it is offset, and possibly outweighed, by long-term care and child care sitting low.

**The take-home test's generous counting** (`fable-2b-design.md` part 3.4). The budget cost and the household benefit use the same assumptions, so they are consistent: both count full take-up of the child benefit (the 2021 credit reached about nine in ten families) and paid leave at the high case (40-47% of new mothers and 4-12% of fathers claim in state programs). The minimum wage is counted with no job loss. So A2's 81.6% leans high for the same reason these two costs lean high, and trimming the costs would trim A2 with them.

**Confidence:** medium; these are the files' own ranges, not new estimates.

### 3.8 Smaller items

- **The customs baseline.** The baseline counts $441B of customs duties in FY2040 after the adjustment for the tariffs the Supreme Court ended (ASM-ADJ-T1). If a later government repeals more, the baseline's debt rises and the plan's with it; `3-budget-scan.md` already notes it. Not sized.
- **Precision.** `fair-financing/4-fiscal-path.md` still quotes 147% and 209% for the dynamic reading where the generated results say 123.7% and 208.5%.
- **The dynamic reading.** The project's central reading with behavior and feedback puts FY2056 debt at 123.7%, ten points above the booked figure, and by rule no goal may rely on it. That rule is sound, but it means the booked path is the favorable end of the project's own central view.

## Part 4. Proposed corrections (re-estimates)

Each would be a `re-estimate` row on the debt account, booked with the chosen package or in its own PR. None is a new commitment. All sizes are estimates until the model runs.

| # | Correction | Basis | FY2040 debt | FY2056 debt | Confidence |
| --- | --- | --- | ---: | ---: | --- |
| C1 | G1 to JCT's score ($881B × 1.2, about $1,060B over FY2030-39) | 3.1 | +1.5 | **+3.8** (+2.8 at the independent $1.0T) | High direction, medium size |
| C2 | G5's buyback half to JCT's score | 3.1 | +0.3 | +0.8 | Medium |
| C3 | Flat-rate revenue rows grow with GDP after FY2039, not with bracket creep | 3.2 | 0 | +1.5 | Medium-low |
| C4 | The health line grows at its own cap (GDP + 1) after FY2039 while D2 is booked | 3.4 | 0 | −1.7 | Medium-low |
| C5 | The VAT's price step, net of the offset it replaces | 3.6 | +0.4 | +1.4 | Low |
| C6 | CLI-1 to the energy model's count | 3.7 | +0.5 | +0.5 | Medium; lands with the demand-responsive model |
| C7 | The child benefit to the outside score moved to the 2030s, with the ended credit counted | 3.7 | −0.6 | −1.5 | Low; needs the secure-floor dossier's view |
| | **Together** | | **about +2** | **about +5 (range +2 to +9)** | |

**Owed with them, not sized:** one score of G3 and G9 together on the 2029 baseline; the corporate rows against the 2025 law; G10's source (the ledger's 0.01% rate against a CBO option that is far larger at 0.1%); the bridge between the two health gross figures; publication 60814 into the library.

**Not corrections:** D2, the defense path and the states' payment are decided designs with known risks. They stay in the risk register.

## Part 5. Choices for Espen

Each is decided on its own. Cost lines are quick estimates.

### Forks at a glance

| # | Question | Options | Recommended |
| --- | --- | --- | --- |
| M1 | Which score a revenue row uses | A official scorer first; B A plus a 15% haircut on unscored rows; C as now | **A** |
| M2 | "Do fewer things well": what the envelope is made of | A the named list below; B hold all L1 lines out until designed; C no envelope | **A** |
| M3 | How the defense path is described and backed | A keep, restate, add a backup; B index to what defense buys; C as now | **A** |
| M4 | Long-term care's cost exposure | A add a risk row and a review trigger; B book the midpoint of the two outside models; C as now | **A** |

### M1. Which score a revenue row uses

- **A (recommended). The official scorer first.** Where JCT or CBO has scored the same proposal, book that; where only Treasury or an advocate has, say so in the row; an unscored row stays at its midpoint but counts toward the margin on the debt goal. Cost to the goals: C1 and C2 above, about +4.6 points of FY2056 debt. *For:* JCT's score is what a 2029 bill will be held to, and the standards already ask for an independent publisher behind any analysis. *Against:* it widens the gap the packages must close by about a quarter.
- **B. A, plus a 15% haircut on every unscored row** (the same rate as GX) until it is scored. Cost: about +6.2 points more (0.21% of GDP). *For:* it matches the direction every correction has gone. *Against:* 15% is a guess, and it would be booked as if it were knowledge.
- **C. As now.** Cost: none booked; the lean stays in the headline.
- **What it changes for the packages:** under A the argument for the 5-point margin in #605 is stronger than for 3, because the unscored $753B sits behind it.

### M2. What "do fewer things well" is made of

The draft package P2 carries an envelope of 0.1% of GDP a year (about $54B in FY2040, −2.5 points) with no items. Candidates, from the files' own alternatives:

| Item | Change | FY2040, $B | What is lost |
| --- | --- | ---: | --- |
| EDU-3 school meals | Community eligibility in place of universal (EDU-3B, declined in the legacy work) | about −21 | "Free meals for every child" |
| AI-4 | Held out until an AI and work dossier designs it; LAB-18 already covers wage insurance | about −18 | A placeholder, not a program |
| EDU-5 higher education | The repayment design at the low end of its $0.10-0.30T range | about −10 | Depends on the design |
| NSC-10 | Held out until designed | about −9 | Not known; no alternatives on file |
| CAP-7 and the surge | Sized to the bottom-up allocation, not the ceiling | about −5 (−$73B over the decade) | The contingency for a high-case rebuild |
| LAB-10 | At its memo's run rate | about −2.5 | Nothing designed |

- **A (recommended). Build the envelope from this list,** about $65B in FY2040, more than the envelope needs, so Espen can strike items. Cost to the goals: about −3.5 points of FY2056 debt for the whole list (estimate). The education items need checking against the education fund's own rows before booking.
- **B. Hold every L1 line out until a dossier designs it,** as the plan's own rule says. About −$164B in FY2040 and −8.8 points (estimate) while held. *Against:* it would make the headline look better than the commitments Espen means to keep; education is wave two and will come back with a cost.
- **C. No envelope.** The VAT step in P2 rises about 0.9 point.

### M3. The defense path

- **A (recommended). Keep the decided path; describe it as it is; give RSK-08 a backup.** The description: "defense's dollars keep pace with prices after FY2036; what they buy shrinks about 1% a year". No cost.
- **B. Index the cap to what defense buys** (pay and health costs). Cost: about +1.8 points of FY2056 debt.
- **C. As now.**

### M4. Long-term care

- **A (recommended). Add a risk row** ("long-term care use runs at Urban's estimate": +$330B in FY2040, about +14 points) with a review trigger on enrollment in the first two years, and name its backup. No cost now.
- **B. Book the midpoint** of the CBO-based and Urban figures: about +$165B in FY2040, about +7 points.
- **C. As now.**

## Part 6. The pattern, and one rule that would hold it

The project checks a number in proportion to how it was made. A cost built in a model gets rebuilt and reviewed. A revenue row copied from a publication gets its arithmetic checked and its source trusted. A saving written into a design gets booked because the design says so. The result is a plan whose spending is roughly honest and whose financing is the optimistic end of what its own sources support.

A rule that would hold this, for the rules-in-force page if Espen agrees: **every booked row over $20B in FY2040 states its range and where in the range it is booked, and a row booked above the middle, or with no outside score, says so in the whole-budget report.** The table of FY2040 dollars by specification level (RF-047) is the same idea for designs; this audit's count is $164B at L1 and $277B at L2 of $5,497B in new primary spending.

## Part 7. What I did not look at

- Any model's internals. I read inputs, outputs, cards and cost files.
- Social Security's line beyond its source (SSA's 2026 scores, current). It is the largest part of the deficit reduction and I did not test how SSA's scores behave inside the wage stack.
- The household model, beyond the three counting assumptions in 3.7.
- The direction of CBO's own forecast errors on interest rates or receipts; the repository holds nothing on it and I did not research it.
- Housing, immigration, work, transportation and democratic renewal beyond their largest lines.
- Whether any design is the right policy.
- The helpers' line references were spot-checked, not all re-read; a booking PR should re-read the ones it uses.
