# Fable review, session 1: what would most change Espen's decisions

Role: the independent assessment asked for in `fable-review-brief.md` ("Session 1: assessment"). Status: analysis note, December 3, 2026, on main at `c480353`. It changes no model, input, decision or board line. Written by `session_01UQzgBxKGDLaCGWiPVmFKzx`. Every figure is read from the committed files named beside it; none is an official score. Dollar figures are nominal billions by federal fiscal year unless stated.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8B (4.25% of GDP) in FY2040 and $3,570.2B (3.73%) in FY2056. Debt held by the public is 116.05% of GDP in FY2040 and 113.50% in FY2056 (`models/data/whole-federal-budget.csv`, `booked_plan`). The general fund's incremental margin is a separate, smaller measure and is not a surplus.

## Part 1. One page for Espen

Seven findings, most decision-changing first. "Confidence" is my confidence that the finding is true as stated, not that my suggested response is the right one.

**1. The 110% debt goal is not steering the plan. It is missed, the path is flatter than decided, and nothing pulls it back.**
- Booked debt is 113.50% of GDP in FY2056, against the decided 110% (`DEC-2026-11-25-13`). It was 110.2% on November 28. Five days of bookings added 3.3 points, and one of them (the December 1 household goals) added 1.9.
- Debt peaks at 116.05% in FY2040 and falls 0.16 points a year after that, not the decided quarter point.
- The VAT rate was sized to reach the goal, then held at 2.88% while later bookings spent the room.
- The project's own central macroeconomic reading has debt rising after FY2040, to 123.7% in FY2056.
- *What it would change:* before R24.4 and R07-R17, decide whether 110% is a rule or an aim. If a rule, every booking should state its debt cost and what pays for it. If an aim, say so, and stop describing the plan as reaching it. Closing today's gap takes about 0.14% of GDP a year from FY2036 (my estimate).
- *Confidence:* high on the numbers (reproduced); medium on the size of the fix.

**2. Most of the deficit reduction is the improvement in Social Security's finances. The rest of the plan adds to borrowing in most years to FY2039.**
- In FY2040 the plan lowers the overall deficit by $1,596.6B. Of that, $895.9B (56%) is the improvement in Social Security's own finances against current law, $355.7B is the general fund, $329.3B is lower interest, and $15.7B is the other funds.
- The bridge's "other primary residual" (−$911.6B in FY2040) is almost entirely this. I traced it to the cent: nothing is counted twice.
- The general-fund line adds to borrowing in FY2029-33 and FY2035-39.
- That $895.9B is a change from current law, not a cash surplus. About $585B of it closes the shortfall Social Security runs under current law (1.08% of GDP in FY2040); the rest, roughly $310B, is a real yearly surplus that lowers borrowing for everything else (my subtraction).
- With Social Security left as under current law, FY2056 debt would be about 162% of GDP, not 113.5% (current law: 180.2%). By FY2056 the trust funds hold about $20 trillion, 21% of GDP.
- *What it would change:* how the plan is described ("the plan pays for itself" is not what the numbers say; "Social Security is made solvent and the rest roughly holds its own after 2040" is closer), and whether the debt goal should also be shown with Social Security set aside. It also raises the stakes on finding 3.
- *Confidence:* high (reproduced line by line).

**3. The two largest acts ride on a Senate rules change the project's own model gives 63%, and the VAT on a Congress it gives 46%. No booked figure reflects either.**
- Medicare for All and the Social Security act both need regular order, so both need the rules change. Together they are most of the plan's money and, by finding 2, most of its deficit reduction.
- The VAT is enacted in the 2033-34 Congress. The scenario gives 46% for Democrats holding the Senate through it.
- The fallbacks are written as text, not priced.
- *What it would change:* R03 (the delivery calendar) and the scenario app should carry two or three "what passed" cases, at least: everything; no rules change; no 2033-34 revenue. Decisions made on the all-passes case alone look firmer than they are.
- *Confidence:* high that the dependence exists; the percentages are the project's own and I did not test them.

**4. The take-home headline was changed to a reading that nearly passes. On the test as Espen first wrote it, 57.2% of workers come out ahead.**
- November 15, Espen: "it needs to cost less in money that they perceive to come out of their pocket", with a goal of 85-90% of workers.
- December 1 (A2) moved the headline to the bottom four fifths only, and added the employer's former premiums as pay, the child benefit, an average value of paid leave, the minimum wage and the dividend. It reads 81.6%.
- On the original reading: all workers 57.2%, bottom four fifths 70.4%, fourth fifth 50.4%. Workers with employer coverage, two thirds of all workers: 48.5%.
- One assumption, that employers turn former premiums into pay, now holds up three things at once: about $358B of FY2040 revenue, $100B a year into Social Security, and about a third of the A2 gain.
- *What it would change:* keep both readings side by side in every report, and decide which one the 85-90% goal belongs to. If it is the original, the plan is about 30 points short and the health contribution's design, not its reporting, is the question.
- *Confidence:* high on the figures; the choice of test is Espen's.

**5. The states are booked to pay about $614B in FY2040 through a legal instrument no court has ruled on, and the financing risk table leaves it out.**
- $466B for health and $148.1B for long-term care, 1.13% of GDP, collected by offset against "any federal payment to the state" (`fair-financing/notes/states-2026-11-20.md`; HLT-9.09 in `dossiers/care/4bcd-specification.md`), which goes beyond the Medicare Part D precedent it rests on.
- The care dossier says so plainly ("One instrument, one risk"). The settlement's risk table and its backstop cover the health budget and the wealth tax only.
- This is larger than either risk that has a backstop ($243.4B and $104.0B in FY2040).
- *What it would change:* add it to the risk table with a priced fallback, and reconsider G1 A (long-term care at 100%), which raised the exposure.
- *Confidence:* high that it is unbacked; I have no view on how a court would rule.

**6. Nobody has checked whether the country has the workers, or the room in the economy, to do all of it in 2029-36.**
- Care alone needs about 2.8 million more paid care workers. The dossier says pay "cannot double it in five years". The care and construction visas start at 50,000 a year each.
- Housing, clean power and transportation draw on the same construction trades. None gives a worker number; housing's validation says "assumes no shortage".
- Federal primary spending rises about 10 points of GDP by FY2036. A good part replaces private health spending, but no file tests the rest for inflation or wage pressure.
- *What it would change:* R03 should be a real-resource calendar (workers and agency staff by year, summed across dossiers) before it is a date calendar. Expect it to push some start dates later, which helps the early deficits and hurts the early household results.
- *Confidence:* high that the check is missing; medium on how binding the limits are.

**7. The general fund's later margin rests on defense falling to 1.6% of GDP and health growth held to a rate never achieved. The goals people would feel have no numbers at all.**
- In FY2056, $623.3B of the general fund's $991.5B margin is the two defense lines. Defense goes from 2.61% of GDP (FY2029) to 1.62%.
- If the health budget misses and revenue yields come in at the project's own "joint yield" case, FY2056 debt is about 135% of GDP; with defense growing with the economy as well, about 141% (my arithmetic on the booked lines).
- Meanwhile the fiscal and household tests are numeric and tracked weekly; `charter/outcomes.md` has no targets. The one outcome-like goal with a number, B3, is missed by nearly double (18.1% against 10%) with no lever.
- *What it would change:* the outcomes refresh should set a small number of testable targets before the R07-R17 batch, so the batch trades money against outcomes and not only against other money. A starter list is in part 4.
- *Confidence:* high on the figures; medium on the stress arithmetic.

**What is strong.** The accounting is honest and reproducible: I rebuilt the FY2040 change, the residual and the whole debt path from line items and matched the committed files exactly. Risks are mostly written down somewhere; the weakness is that they are spread across dossiers and not brought to one table. The reporting rule (whole budget first) is working.

## Part 2. The evidence

Each claim is marked **verified** (I ran it or read it at the path given) or **inferred** (my arithmetic or judgment on verified figures). Two read-only helpers did the household and delivery reading; I re-read the lines I rely on, and those are marked verified. Claims I took from them without re-reading are marked "helper".

### 2.1 The FY2040 bridge, reproduced

- **Verified (ran).** Summing the 132 FY2040 lines of case `mixed` in `legacy/sources/recovery-budget-audit.csv` gives a revenue change of $6,764.5B and a primary spending change of $5,497.1B, a primary change of −$1,267.3B. These match `models/data/whole-federal-budget.csv` and `dossiers/foundations/fair-financing/notes/whole-federal-budget.md`.
- **Verified (ran).** The bridge's "other primary residual" equals the dedicated funds' own balances, as `models/tools/recovery-budget/model.py` (the `fund_primary` line and the health-fund block after it) defines them. By fund, $B:

| FY | Residual | Social Security | HX's Social Security part | HI | Paid leave | Education | Health fund | Unexplained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | −181.8 | 0.9 | 0.0 | −68.8 | 3.0 | 0.0 | −116.9 | 0.0 |
| 2031 | −744.7 | −534.3 | −5.0 | −80.5 | −18.5 | 0.0 | −106.5 | 0.0 |
| 2035 | −667.1 | −605.1 | −72.3 | −25.5 | −9.4 | 0.0 | 45.1 | 0.0 |
| 2040 | −911.6 | −795.6 | −100.3 | 0.5 | −11.2 | −5.0 | 0.0 | 0.0 |
| 2056 | −1,952.2 | −1,571.5 | −248.0 | 0.9 | −19.4 | −48.3 | −65.9 | 0.0 |

- **Verified.** FY2040: 795.6 + 100.3 = 895.9; 895.9 / 1,596.6 = 56%. 895.9 + 355.7 + 329.3 + 15.7 = 1,596.6.
- **Verified.** These fund figures are changes from current law (`model.py` sums each provision's change in income and cost), not the funds' cash balances. `notes/debt-gap-results.md` part 2 gives Social Security's current-law cash shortfall as 1.08% of GDP in FY2040; on GDP of 54,167 that is about $585B. `recovery-budget.json` shows the fund's FY2040 income at 18.03% and cost at 16.43% of taxable payroll.
- **Inferred.** 895.9 − 585 leaves a cash surplus of roughly $310B in FY2040. The "current law" row in the table below removes the whole improvement, not only that surplus.
- **Verified.** No money is counted twice between the health fund, the other funds and the general fund in this identity: unified totals are a plain sum of lines, and the fund split only relabels them. The comment in `model.py` on HX ("Adding HX-SS to ss_paths would double consolidated revenue") is honored: HX's Social Security part moves between accounts and adds nothing to the unified total.
- **Verified.** The general-fund column of `models/data/whole-federal-borrowing-bridge.csv` is positive (adds to borrowing) in FY2029-33 and FY2035-39, and negative in FY2034 and from FY2040.
- **Verified.** Social Security's reserve is $20,237B in FY2056 (`models/data/recovery-budget.json`, `cases.mixed.ss.rows`); GDP that year is $95,690B, so 21%.
- **Verified (ran).** Rolling the booked primary changes forward with the model's own interest rates (backed out of the booked interest and debt) reproduces the debt path exactly: 111.9, 116.0, 115.5, 114.2, 113.5 for FY2035, 2040, 2045, 2050, 2056.
- **Inferred**, same roll with one thing changed each time (% of GDP):

| Case | FY2040 | FY2050 | FY2056 |
| --- | ---: | ---: | ---: |
| Booked | 116.0 | 114.2 | 113.5 |
| Social Security as under current law (its line and HX's part removed) | 131.6 | 149.6 | 162.1 |
| Defense grows with GDP after FY2036 (no S07) | 116.2 | 117.1 | 119.7 |
| The health budget (D2) misses: +$243.4B in FY2040, grown with GDP | 117.2 | 120.1 | 122.4 |
| The settlement's joint yield risk: +$248.2B in FY2040, grown with GDP, from FY2031 | 120.8 | 123.9 | 126.4 |
| D2 misses and joint yield | 121.9 | 129.8 | 135.3 |
| Those two and defense with GDP | 122.1 | 132.8 | 141.5 |

  The $243.4B and $248.2B are the settlement's own risk rows (`2-settlement.md` part 5). Growing them with GDP is my simplification.
- **Partly verified.** A full dry-run rebuild (`bash models/tools/run-all.sh`, no `--write`) was still running when this note was written. Every step it had reached, through the settlement booking check, printed OK. Its drift result is in the PR description.

### 2.2 The debt goal

- **Verified.** FY2056 debt by commit, from `git log -- models/data/whole-federal-budget.csv`: 110.83 (November 30), 111.12 (R22 booking), 113.03 (household goals, December 1), 113.09 (the 2031 carbon and leave start), 113.50 (#562). `2-settlement.md` part 9 gives 110.2 before those.
- **Verified.** `DEC-2026-11-28-01` records that G24 B "takes the plan's debt to its decided 110% of GDP by FY2056". The December decision rows that cost money (`DEC-2026-12-01-07`, `-08`) give dollar costs but no debt effect; `DEC-2026-12-02-05` gives the debt figures without naming the goal.
- **Verified.** `notes/dynamic-results.md` part 1: central reading A, 118.8 (FY2040) to 123.7 (FY2056); pessimistic 167.2. Part 4: productivity 0.3 points lower, 140.4. `notes/debt-gap-results.md` part 3: at r − g of +1.5, 148.2.
- **Inferred.** `debt-gap-results.md` part 4 shows 0.58% of GDP from FY2036 lowers FY2056 debt from 113.5 to 99.2, about 24.7 points per 1% of GDP. Closing 3.5 points therefore takes about 0.14% of GDP, roughly $77B in FY2040 terms.
- **Verified.** `5-budget-process.md` part 1 already notes that after FY2056, "as the Social Security reserve is drawn down, that reading will need revisiting".

### 2.3 Enactment

- **Verified.** `dossiers/care/4-specification.md` (bill table): Medicare for All goes by "Regular order under the Senate rules reform the plan assumes", and explains why it is not in reconciliation.
- **Verified.** `dossiers/secure-floor/4-specification.md` (bill table): the Social Security act needs "60 votes, or the Senate rules reform the plan assumes (D2)".
- **Verified.** `dossiers/scenario/senate-model-2028.md`: the rules change "has the votes in 63% of runs, with a range of 14-87%".
- **Verified.** `dossiers/scenario/2030-2034-control.md`: Democrats hold 50 or more Senate seats "**46%** through the 2033-34 Congress". `DEC-2026-11-25-16`: the VAT is enacted in that Congress.
- **Helper.** `models/data/inputs/capacity-funding.csv`: the agency surge's Byrd status is "pending"; `notes/fy2029-implementation.md`: whether unused reconciliation instructions carry across Congresses is unverified.

### 2.4 The take-home test

- **Verified.** `DEC-2026-11-15-02` and `-10` (Espen's words and the 85-90% goal); `DEC-2026-12-01-05` (A2).
- **Verified.** `notes/take-home-views.md`: A2 headline 81.6%; all workers on the booked test 57.2%, average −$1,938 a year; Q1-Q4 on the booked test 70.4%; Q4 50.4% booked and 61.1% on A2; employer-coverage workers (66.5% of workers) 48.5% booked; individual-market workers 88.4% falling to 64.7% once the employer side is counted. The A2 item table: employer side +$2,098 of the +$6,499 average.
- **Verified.** Same note: with half of employers' savings passed on, Q1-Q4 on the employer-side view goes from 82.2% to 79.6%, and Q4 from 63.6% to 59.0%.
- **Verified.** `models/data/inputs/ledger-revenue.csv`, row HX: booked on "CBO's full pass-through convention"; "Low: half of the employer-paid share passed into pay ... about $370B less in FY2040". FY2040 audit lines: HX 965.8, HEX −607.7, net 358.1. HX's Social Security part: $100.3B.
- **Inferred.** These three effects would fail together, since they are one assumption. No file shows them moving together.
- **Helper.** A2 counts paid leave as an average for every worker, full take-up of the child benefit, and a minimum-wage estimate with no job loss (`take-home-views.md`; `models/bookings/take_home_views.py`).
- **Verified.** `notes/household-distribution.md`: working-age households without children in Q1-Q4: 38.1% lose, 18.1% lose more than 2%; families with children 2.4% and 0.6%. F2 is met by $133 a household in FY2030. `models/tools/household/MODEL-CARD.md`: "Year-by-year paths are shapes ... not scored annual paths".
- **Verified.** `notes/f2-levers.md`: B3 is measured on the FY2030-39 average, though the goal says "by FY2035" and the VAT starts in FY2035 and the surtax in FY2040.

### 2.5 The states' payments

- **Verified.** `dossiers/foundations/health-cost-review.md` (the sources list): states 466 in FY2040. `2-settlement.md` part 2, S05: −148.1 in FY2040, −312.6 in FY2056. Sum 614.1; over GDP of 54,167, 1.13%.
- **Verified.** `dossiers/care/8bcd-change-our-minds.md`: "One instrument, one risk"; the Part D model "has never been decided on the merits". `dossiers/care/review-milestone-bcd.md`: from 2035 the offset must reach federal payments outside Medicaid, which "departs from the clawback".
- **Verified.** `2-settlement.md` part 5 (risk table) and part 7.1 (backstop): no row for the states' payments.
- **Verified.** `notes/states-2026-11-20.md`: "no state pays more than it pays today" holds only in the base year; 30 states' long-term care costs grew more than a point a year slower than the national index the payment follows.

### 2.6 Real resources

- **Verified.** `dossiers/care/1d-problem-workforce.md`: "about 2.8 million more paid care recruits at maturity", range 0.9-8.8 million. `dossiers/care/3d-design-workforce.md`: "Pay raises supply but cannot double it in five years."
- **Verified.** `dossiers/home/7-validation.md`: "Construction workforce | Not checked here; capital arithmetic (1.4) assumes no shortage".
- **Verified.** `dossiers/foundations/democratic-renewal/5-delivery.md`: "The pace is the constraint, not the money."
- **Verified.** `fable-review-facts.md` section 5 lists real-resource delivery as not reviewed by any session.
- **Verified.** `dossiers/immigration/4-specification.md`: the care and construction routes are "Up to 50,000 a year each at the start (working)".
- **Helper.** 170,000 nurses and 50,000 physicians for the single plan (`1d-problem-workforce.md`); no inflation, wage or capacity term in the dynamic layer (`notes/dynamic-preregistration.md`); the IRS is relied on by six flagships and state Medicaid agencies by three (`democratic-renewal/capacity-needs-inventory.md`).
- **Verified.** `whole-federal-budget.md`: primary spending change +9.38 points of GDP in FY2035 and +10.33 in FY2036; revenue 17.9% of GDP in FY2029, 30.4% in FY2040, 32.3% in FY2056.

### 2.7 Defense, the stack and the evidence under the revenue

- **Verified.** FY2056 audit lines: S07 −541.5, S08 −81.8; general-fund primary −991.5. Baseline defense (`models/data/fiscal-baseline.csv`, `out_disc_defense`): 938.4 in FY2029 (2.61% of GDP), 2,176.9 in FY2056 (2.27%); less the two lines, 1,553.6 (1.62%).
- **Verified.** `dossiers/foundations/notes/stack-2026-11-16.md`: combined top federal rate on wages 68.3% (72.7% above $5M) in FY2040; the charge on capital passes 100% of a 6% return above $50M, now capped at 100% (S04). At the project's working elasticity the top tier yields 60-64% of its statutory revenue, where the booked rows assume 80-85%.
- **Inferred.** Since that note, the 2-point surtax (S14) and a 3.80% base rate have replaced the old broad 2 points, so the FY2040 wage stack is now about 70-71%, before state taxes and the VAT. I did not rebuild the stack table.
- **Verified.** `1-audit.md` part A: "About $4.9T of the decade's booked general-fund revenue rests on pre-2025-law scores". `fair-financing/evidence.json`: 95 entries, 46 at grade C.
- **Verified, minor.** `models/data/inputs/funds-ss-provisions.csv` still labels SS-2 to SS-4 "proposal" and SS-5 "option", though `dossiers/secure-floor/4-specification.md` records them as decided. A stale label, not a booking error.

## Part 3. Decisions I would reopen first

Recorded decisions stand; these are flags.

1. **A2, the take-home headline (`DEC-2026-12-01-05`).** It replaced the test Espen wrote with one that depends on employers passing savings into pay, and it was decided in a batch of options answered in one message. I would put the original reading and A2 to Espen side by side, with the half-pass-through column, and ask which one the 85-90% goal is measured on.
2. **How the debt goal works (`DEC-2026-11-25-13`, with `DEC-2026-11-28-01` holding the VAT at 2.88%).** Not the 110% itself. The open point is whether later bookings may spend it without a matching step, and whether it is also read with Social Security set aside.
3. **G1 A, the states' long-term care payment at 100% (`DEC-2026-11-20-05`).** It added $148B a year to an instrument the care dossier already called untested, to close a general-fund gap. It should be re-decided with the legal risk priced and a fallback named.

## Part 4. Questions for Espen

1. Is 110% by FY2056 a rule each booking must respect, or an aim reported honestly when missed?
2. When you set the debt goal, did you have in mind that more than half the improvement would be Social Security's (closing its shortfall, then running a surplus of roughly $310B a year by FY2040)? Would you want the goal also shown with Social Security set aside?
3. Which take-home reading is the 85-90% goal: money workers see leave their pocket (57.2% of all workers today), or A2 (81.6% of the bottom four fifths)?
4. Do you want the plan's figures shown for the case where the Senate rules change fails, and for the case where the 2033-34 Congress does not enact the later revenue?
5. If a court strikes the states' payment, who pays the $614B: the health contribution, the general fund, or a smaller plan?
6. Would you set a few numeric outcome targets now? A starter set, each already measurable from files the project holds or names: child poverty under the Supplemental Poverty Measure in 2035; the uninsured rate in 2036; the share of eligible renters assisted in 2040; net emissions in 2035 and 2050; the share of working-age households without children who lose more than 2% (B3, already set); paid care jobs filled against the 2.8 million needed.

## Part 5. Priorities for session 2, ranked

1. **A standing "cost to the goals" line on every booking and in the scenario app:** the change in FY2040 deficit, FY2056 debt, and the gap to 110%, cumulative since the goal was set. This is the cheapest fix for finding 1 and belongs in R24.4's design.
2. **Scenario cases for enactment and for the paired risks** in the scenario app: rules change fails; no 2033-34 revenue; pass-through at half (moving revenue, Social Security and take-home together); states' payment struck; D2 misses.
3. **One risk table for the whole plan,** generated from the dossiers' "what would change our minds" sections, so a risk written in one dossier cannot be missing from the settlement.
4. **Show the debt path two ways** in the whole-budget report: as now, and with the trust funds left as under current law.
5. **A real-resource calendar for R03:** workers and agency staff by year, summed across dossiers, before dates.
6. **Process weight.** I did not study it, but the decision log shows 28 decisions recorded on December 1 alone. A decision sheet should say, for each item, its effect on the debt goal and the household tests, and separate "accounting" from "commitment" items.
7. Small: refresh the stale status labels in `funds-ss-provisions.csv`; rebuild the stack table on current law.

## Part 6. Where I differ from the lead

Read after my own list was written (`fable-review-lead-views.md`).

- **We agree** on the debt drift (the lead's first point and my first), on outcomes without targets, on B3, and on reopening how the debt goal works.
- **The lead suspected an overlap in state money and did not find one. I looked for double counting and did not find it either.** What I found in its place is larger: the state money is counted once, but it rests on one untested instrument with no fallback (finding 5).
- **The lead does not mention that the deficit reduction is mostly Social Security's improvement** (finding 2), or that the two largest acts and the VAT depend on votes the scenario itself rates at 63% and 46% (finding 3). I rank both above everything on the lead's list except the debt drift.
- **The lead would reopen no program decision. I would reopen A2,** which is a measurement decision with program consequences: it makes a design that misses Espen's first test look close to passing.
- **The lead lists the FY2035-39 general-fund shortfall as a risk.** I would not rank it: it is a small part of a whole-budget deficit above 4% of GDP in every year, and the general-fund measure is the less informative one.
- **On legacy dependence** the lead is right and I can add only one number: $4.9T of the decade's revenue rests on scores made before the 2025 tax law.
- **On process weight** I have no independent view; session 2 should take it.

## Part 7. What I did not look at

- Any dossier's design on its merits. I did not ask whether single payer, the child benefit, the carbon fee or the immigration design is the right policy.
- The household, health-coverage, energy, housing, immigration and child-poverty models' internals. I read their outputs and one model card.
- Carbon-fee money beyond checking that the fee, dividend, transition share and tax offset each appear once in the FY2035 and FY2040 audit lines. I found no double count and did not trace every line.
- The top-end base beyond the stack note; I did not re-estimate any revenue row or test the elasticity.
- The legal questions themselves (the wealth tax, the states' payment, the Byrd rule). I report what the files say.
- The scenario's Senate and House models; I quote their results.
- The public site, stage H, democratic renewal, work, immigration and transportation beyond what the delivery reading touched.
- FY2029 first-year coverage beyond noting that the whole-budget report itself says it is incomplete.
- The process, tiers, merge gate and tools: session 2's subject.
- I did not run `--write` or change any file other than this note.
