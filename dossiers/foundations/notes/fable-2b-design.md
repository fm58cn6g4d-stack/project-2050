# Fable session 2b: steering to the debt goal, seeing the risks, and working with less friction (design)

Role: the design note asked for in Fable session 2b's brief (`DEC-2026-12-03-11`; `fable-review-brief.md`, "Session 2"). Status: **a design for Espen to approve, December 3, 2026, on main at `3d85d1b`. Nothing in it is built. It changes no model, input, decision, rule or board line.** Written by `session_01UQzgBu7vFUnGrzBJe8RrXA`. Every figure is read from the committed file named beside it, or computed from the booked path with the method in the appendix; none is an official score. Dollar figures are nominal billions by federal fiscal year. "Debt" is debt held by the public.

Out of scope here, by the brief: the scenario app (an Opus session drafts it; I review that draft later), the workforce model (Fable 2a), and the estimation-bias audit (its own session, `DEC-2026-12-03-09`). The December 3 decisions were recorded in PR #567, which merged after this note was written; their IDs are restored here.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8B (4.25% of GDP) in FY2040 and $3,570.2B (3.73%) in FY2056. Debt is 116.05% of GDP in FY2040, its peak, and 113.50% in FY2056 (`models/data/whole-federal-budget.csv`, `booked_plan`). The goal is under 100% by FY2056 (`DEC-2026-12-03-01`), so the plan is 13.5 points short. The general fund's margin is a separate, smaller measure and is not a surplus.

## Part 1. One page for Espen

**What I found, in four lines.**
1. **The debt goal has no instrument panel.** The goal is one number in one year, thirty years away. Nothing shows a booking's effect on it when the booking is decided, and the merge gate watches the wrong debt figure. That is how 3.3 points were added in five days without anyone choosing to.
2. **The risks are written down but measured with the wrong ruler.** The plan's risk table tests each risk against the general fund's margin, where every risk now reads "covered". Against the debt goal, the same risks are worth 5 to 23 points each. Several of the largest are in no table at all.
3. **Most of the friction comes from three mechanical causes,** not from the review itself: PRs merging side by side, generated files that change when nothing real changed, and decision PRs that carry more than decisions. All three have cheap fixes.
4. **You are asked too much, in one undifferentiated list.** About 15 of the 35 decisions recorded on December 1 and 2 changed what the plan promises or who pays. The other 20 were accounting, tool design or queue order.

**What I propose.** Each item is described in the part named.

| # | Proposal | What it gives you | Part |
| --- | --- | --- | --- |
| 1 | A **debt account**: a short table with one row for every booking that moves FY2056 debt, its offset or your OK, and a running balance | The booking rule (`DEC-2026-12-03-02`) enforced by a check, not by memory | 2.3 |
| 2 | A **"cost to the goals" line** on every booking PR and every decision-sheet option | You see the debt and household cost before you answer, in one sentence | 2.4 |
| 3 | **Checkpoints** on the way to FY2056 (FY2035, 2040, 2045, 2050), set once R07–R17 has priced the path | An offset that only arrives in the 2050s cannot pass as "paid for" | 2.5 |
| 4 | The **R07–R17 batch in two parts**: repay the 3.3 points (about $72B a year in FY2040), then the rest of the way to under 100% (about $294B a year in all) | The December drift is settled as its own item | 2.6 |
| 5 | **One risk table**, with every risk sized in FY2056 debt points and in the take-home result, each with a named backup and where that backup lands | Risks can be ranked against the goal you set; gaps in backups are visible | 3 |
| 6 | **Merge one PR at a time**, with decision records, the board and bookings in separate PRs | Your label is asked for once per PR and is not dropped | 4.2 |
| 7 | A **decision sheet with three shelves**: commitments (you decide), accounting and tool items (adopted on the recommendation unless you strike one), and information | Fewer, larger questions; each with its cost line | 4.4 |
| 8 | A shorter board, a **"rules in force" page** generated from the decision log, and status marks on superseded decisions | You and new sessions can pick up the project from two pages | 4.5 |
| 9 | Eleven small fixes | | 5 |

**What I would build first, if you approve:** proposals 1 and 2 together (one PR, about a day of one session), because every later booking and the R07–R17 batch need them. Then 5, then 6 to 8. The staged plan is in part 6.

**One thing to record.** Your message today withdrew the trust-fund cushion idea. `DEC-2026-12-03-03` in PR #567 still records the cushion as decided. The lead should add an entry that supersedes it. This design assumes your later message: the 75-year test stands, and the headline is debt held by the public with Social Security's surplus invested in Treasury bonds and lowering what the government borrows from others.

## Part 2. Debt steering

### 2.1 Where the plan stands against the goal

Read from `models/data/whole-federal-budget.csv` and `notes/debt-gap-results.md`:

| % of GDP | FY2035 | FY2040 | FY2045 | FY2050 | FY2056 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Debt, booked plan | 111.87 | 116.05 | 115.49 | 114.21 | 113.50 |
| Debt, current law | 120.55 | 132.74 | 145.75 | 160.48 | 180.25 |
| Overall deficit, booked plan | 4.73 | 4.25 | 3.92 | 3.75 | 3.73 |

- **The gap to the goal is 13.5 points in FY2056.** Closing it takes extra deficit reduction of about **0.54% of GDP a year**, phased in over FY2032–36: about $294B in FY2040 and $519B in FY2056 (my computation, appendix). `debt-gap-results.md` part 4 gives 0.58% for the stricter "by FY2055".
- **Waiting costs more.** Starting the phase-in in FY2036 takes 0.66% of GDP; starting in FY2040 takes 0.85%.
- **The headline measure is the booked path.** It counts Social Security's surplus as lent to the Treasury, which is what the law does with it. PR #565 adds a labeled what-if beside it (129.9% in FY2056 if the funds only broke even). That what-if is useful background and should never be the number that is steered.
- **The 75-year test stands** and belongs on the same panel as a pass or fail. As booked it passes with +0.25% of taxable payroll to spare (`fable-2a-dedicated-funds.md` part 3b).
- **This is the conventional reading at CBO's interest rates.** The project's own stress tests put FY2056 debt at 136.1% if rates run a point higher from FY2035 (`debt-gap-results.md` part 5). Steering uses the conventional number, so there is one number; the risk table (part 3) carries the rest.

### 2.2 Why the goal did not steer

Four reasons, each checked in the files.

1. **No booking shows its debt cost when it is decided.** The December decision rows that cost money give dollars, not debt (`fable-review-1-findings.md` 2.2). The household goals of December 1 added 1.91 points in one PR.
2. **The gate watches other numbers.** `.github/scripts/agent_gate.py` (`headlines_at`) reports "Total debt 2056" from two places: the legacy long-term model (190.8%, not the plan of record) and the budget's summary (113.495%). The second is treated as an ordinary number that may move 1% of itself, about 1.1 points, and still count as routine. None of your current tests is on the gate's list: not the under-100% goal, not A2, B3 or F2.
3. **The goal is one year, thirty years out.** A cost now and a promise in the 2050s leave FY2056 unchanged and every year before it worse. Debt already peaks in FY2040.
4. **The plan's own rule for Congress is stricter than the project's rule for itself.** `5-budget-process.md` part 3 (G20 B, decided) sets a debt path, certifies measured results each year and leans on the lesson that the rules that worked "control what each new law does". Until today the project applied no such rule to its own bookings. `DEC-2026-12-03-02` is that rule. What follows is how to make it run.

### 2.3 The debt account

A small table the project keeps, `models/data/debt-account.csv`, and a check that makes it impossible to skip.

- **One row per PR that moves booked FY2056 debt.** Columns: PR, date, the decisions it books, the change in FY2040 deficit, the change in FY2040 debt and in FY2056 debt, the kind of change (below), the offset named, your OK by decision ID if there is no offset, and the running balance still to be offset.
- **The check.** The rebuild compares booked FY2056 debt with the opening figure plus the sum of the rows. If they differ by more than 0.01 point, the checks fail. So a PR that moves debt cannot merge without adding its row, and a row cannot be complete without an offset or your OK. This follows the standards' "checks, not memory".
- **Three kinds of row.**
  - **A booking:** a decided change to what the plan does. It names its offset in the same PR, or carries your OK (`DEC-2026-12-03-02`).
  - **A correction or re-estimate:** an error fixed, a new CBO baseline, a better estimate of something already decided. It needs no offset in its own PR, since nobody chose it, but it goes on the balance, and the balance is brought to you at each review. *This is my proposal, not yet your rule: question 1.*
  - **An offset:** a change that lowers debt, tied to the rows it pays for.
- **Small changes.** A row under 0.05 point (about $17B if it fell in one year in the early 2030s) needs no separate OK. Small rows are summed, and when the sum passes 0.25 point it comes to you as one item. *Question 2.*
- **The opening balance is the December drift,** 3.30 points, already assigned to R07–R17 by your decision:

| PR | What it booked | FY2056 debt after | Change |
| --- | --- | ---: | ---: |
| Before | SS-1 completed (#520) | 110.2 | |
| #529 | Early health relief (HLT-1E) | 110.83 | +0.63 |
| #543 | R22: effective dates, FY2029 appropriations, child benefit's first year | 111.12 | +0.29 |
| #554 | Household goals (the D3 exemption, the narrow C2 credit and others) | 113.03 | +1.91 |
| #559 | Carbon fee and leave contributions from 2031 | 113.09 | +0.06 |
| #562 | Head Start, LIHEAP, TANF and SSBG restored | 113.50 | +0.41 |
| | **Balance to offset** | | **+3.30** |

  From #543 on, each figure is read from that commit's copy of `whole-federal-budget.csv`. The 110.2 and 110.83 are from `charter/PROGRESS.md`; this clone's history is too shallow to re-read them.

### 2.4 The "cost to the goals" line

One sentence, the same shape everywhere, written by a script and never by hand.

**On a booking PR** (proposed tool: `models/tools/goal_cost.py`, comparing the PR with main):

> **Cost to the goals** (against main `3d85d1b`): FY2040 deficit +$11.6B (4.23% → 4.25% of GDP). FY2056 debt +0.41 points (113.09% → 113.50%); gap to under 100%: 13.5 points. Debt account: 2.89 → 3.30 points to offset. **Offset: none named; needs Espen's OK.** 75-year test: passes. Household tests: A2 81.6% (no change), B3 18.1% (no change), F2 thinnest +$133 (no change).

That example is #562 as it would have read. The line goes at the top of the PR description under "The whole federal budget first", and the gate's comment repeats it.

**On a decision sheet,** before anything is built, an option cannot be run through the full model. For that the tool gives a quick estimate from a table of rules of thumb, computed from the booked path (appendix):

| A cost of… | …adds this to FY2056 debt |
| --- | ---: |
| $100B once, in FY2030 | 0.30 points |
| $100B once, in FY2035 | 0.25 points |
| $100B once, in FY2040 | 0.20 points |
| 0.1% of GDP every year from FY2030 (about $37B then, $54B in FY2040) | 2.9 points |
| 0.1% of GDP every year from FY2035 | 2.4 points |
| 0.1% of GDP every year from FY2040 | 1.8 points |

- An earlier dollar costs more because it carries interest for longer.
- The table reproduces the B3 lever memo's own figures: its option 2 costs 0.38% of GDP and the memo gives 124.5%, eleven points up; 0.38 × 2.9 = 11.0 (`fair-financing/memos/B3-levers.md`, PR #565).
- A sheet option would then read: "**Option 2.** Cost to the goals: about +11 points of FY2056 debt (quick estimate); B3 18.1% → 10.0%." The estimate is marked as such and replaced by the modeled line when the option is booked.
- **This makes one trade visible that is easy to miss.** Meeting B3 with the worker credit costs 11 to 18 points of debt. That is as much as the whole distance to the debt goal. The two goals together need about 1% of GDP a year, not half a percent.

### 2.5 Checkpoints, and what counts as an offset

- **An offset counts if FY2056 debt is no higher and the FY2040 peak is no higher.** If it meets the first and not the second, the line says so ("offset arrives after FY2040; peak +0.2 points") and it needs your OK like an unoffset cost.
- **An offset names its source's risk.** An offset from a revenue row the settlement lists as uncertain (the wage stack, scores made before the 2025 tax law) is flagged with that row's risk ID from part 3. It still counts; you see what it rests on.
- **Checkpoints.** Once R07–R17 has priced the path to under 100%, the path's FY2035, 2040, 2045 and 2050 values become checkpoints on the panel, and the cost line reports the nearest one as well as FY2056. Until then the peak test above stands in. Setting checkpoints is a recommendation for the R07–R17 batch; it does not change `DEC-2026-12-03-01`.
- **Where the debt goal sits beside the plan's own rule.** G20 B's path for Congress was drawn for 110%. When R07–R17 prices the new path, `5-budget-process.md` part 3.1's target needs the same update, so the project's bookkeeping and the law it proposes steer to one line.

### 2.6 Offsetting the 3.3 points through R07–R17

- **The size.** Taking FY2056 debt from 113.50% back to 110.2% needs about **0.13% of GDP a year**, phased in over FY2032–36: about $72B in FY2040 and $127B in FY2056. Fable 1 estimated 0.14% and $77B; the figures agree.
- **Two parts, decided separately.** Part A repays the drift: 3.3 points, about $72B a year. Part B is the rest of the way: a further 10.2 points, about $222B a year more in FY2040. Part A is the debt account's opening balance going to zero. Part B is the path that the checkpoints then hold.
- **Every option in the batch carries the cost line with its sign reversed,** and the household results beside it, because most offsets land on households. `debt-gap-results.md` part 6 already shows that frontier: if the health contribution carried the whole under-100% path, the base rate would be about 5.2% and the old take-home reading would fall to about 54%.
- **Where the candidates come from** (all already on the register or the board; none is new): R07 (VAT size and timing), R11 (fuel taxes), R16 and R20 (the tax stack and contingencies), the mark-to-market option below billionaires (board item 13), and the cost principle of `DEC-2026-12-03-09`: do fewer things well. The estimation-bias audit may also find costs booked too high, which would be re-estimate rows that lower the balance.
- **Order of work.** The debt account and cost line come first. The estimation-bias audit should finish before the batch is put to you, since it can move the balance in either direction. R07–R17 then prices options against a settled balance.

### 2.7 A risk in the recorded decisions, flagged and not changed

`DEC-2026-12-03-02` asks each booking to name its offset, or to show its debt cost and get your explicit OK. As written, an OK settles the booking and nothing afterward tracks it, which is how the first 3.3 points arrived. The debt account's balance closes that gap without changing the decision: an OK'd cost stays on the balance until an offset pays it. If you would rather an OK cleared the cost for good, say so and the balance will only hold re-estimates. *Question 3.*

## Part 3. The whole-plan risk table

### 3.1 What exists, and what is wrong with it

- **No risk register exists.** A sweep of the repository found no file with risk rows. The nearest things are two generated tables (`fair-financing/notes/booking-results.md`, lines 45–65) and the hand-written `2-settlement.md` part 5, whose figures are from stage G step 7 and are out of date.
- **Each dossier has a "what would change our minds" file** (section 8), nine in all. They are good and similar, but their columns differ, none gives a risk an ID, and dollar sizes sit in prose.
- **The generated table uses the general fund as its ruler.** Since the VAT was booked, every row in it reads "+0.00 points": the general fund still closes if health's budget cap misses, if the wealth tax is struck, if yields fall short. Against the debt goal the same events are large (table below). The ruler changed on December 3 and the table did not.
- **Risks missing from every financing table:** the states' payment, employers passing on only part of their health savings, a VAT that is never enacted, higher interest rates and inflation, and worker shortages. The first is larger than any risk that has a backstop (`fable-review-1-findings.md` finding 5).
- **Backups mostly land in one place.** The decided backstop (G13) covers two risks, and both end at the health contribution's base rate (`2-settlement.md` part 7.1). So does the written fallback for a failed VAT (about 4.5%; memo G23). The base rate is also the largest single thing workers see in the take-home test. Three backups draw on the same room, and the room is A2.

### 3.2 The design

**One register, `dossiers/foundations/risk/risks.csv`, and one page generated from it.** A row per risk:

| Column | What it holds |
| --- | --- |
| ID | `RSK-01` and so on; the same ID is written beside the risk in its dossier's section 8 |
| Risk | One plain sentence |
| Kind | Legal · revenue yield · cost · delivery and workers · prices and interest · behavior · politics (what-if only, `DEC-2026-12-03-05`) |
| What rests on it | Provision IDs, and which tests (the debt goal, A2, B3, F2, the 75-year test) |
| Size on the whole budget | FY2040 deficit, $B; FY2056 debt, points; computed by the same tool as the cost line |
| Size for households | Change in A2 and B3 where the risk or its backup reaches them |
| Fails together with | Other rows that share its cause |
| Early sign | The measured fact that shows it happening, and who publishes it |
| Backup plan | What the plan does, and its standing: **in the law** (automatic) · **decided** (not automatic) · **named only** · **none** |
| Where the backup lands | The base rate, the general fund, a later start, a smaller program, the reserve |
| Scenario-app case | The what-if case with the same inputs, so the table and the app cannot disagree |
| Home | The file and section that holds the evidence |

- **The dossier stays the home of each risk's evidence.** The register holds the ID, the sizes and the pointer. A check fails if an ID appears in a dossier and not in the register, or the reverse.
- **Sizes are generated.** The debt and deficit columns come from running the risk's inputs through the booked path, so they move with each booking and cannot go stale the way part 5 of the settlement did.
- **Two views of the same rows.** By size against the debt goal; and by where the backup lands, which shows how much is leaning on the base rate, the general fund and the reserve at once.
- **Joint cases are rows too.** "Fails together with" groups are summed and listed, since the pairs matter more than the singles.
- **What it does not do.** It gives no probabilities. The project has no basis for them outside the scenario's election models, and a made-up likelihood would look more exact than it is. Rows are ranked by size and by whether a backup exists.

### 3.3 A first draft of the main rows

Sizes are from the files named. Where a size is marked *F1*, it is Fable 1's roll-forward (`fable-review-1-findings.md` 2.1), which I did not redo. The build would regenerate all of them on one method.

| Risk | FY2040, $B | FY2056 debt | Backup today | Standing | Lands on |
| --- | ---: | ---: | --- | --- | --- |
| Health's budget cap (D2) misses | +243.4 | about +9 points (*F1*) | Base rate steps up, to about +1.1 points | In the law (G13) | Base rate, so A2 |
| Wealth tax struck (HS2) | +104.0 | not yet sized | Deferral charge, surcharge, then base rate (+0.46) | In the law (G13) | Base rate |
| States' payment struck | 771 (475 health, 296 long-term care) | 151.0% in FY2056 if the general fund carried it all | "Hold harmless"; conditions on other money | Named only | **See the re-check** (`states-payment-recheck.md`; `DEC-2026-12-03-07`) |
| Revenue yields fall short together (wage stack and pre-2025 scores) | +248.2 | about +13 points (*F1*) | None | None | — |
| Employers pass on half their health savings | about −370 of revenue | not yet sized | None | None | General fund, Social Security and A2 at once |
| VAT not enacted (S15, S16: 186 net in FY2040) | +186 | not yet sized | Base rate to about 4.5% (memo G23) | Named only | Base rate |
| Interest rates one point higher from FY2035 | — | +22.6 points | Rate-shock watch: a projection, then a plan to Congress | In the proposed law (`5-budget-process.md` 3.5) | A later Congress |
| Defense grows with the economy after FY2036 | +41.9 | about +6 points (*F1*) | None; review points in memo G10 | None | General fund |
| Too few care, health and construction workers in 2029–36 | not sized | not sized | Later starts | Not yet written | **Fable 2a's model** |
| Prices rise faster than CBO assumes | not sized | not sized | See 3.5 | Not yet written | See 3.5 |

- **Reading it.** Two of ten rows have a backup that works without a new decision. Three of the four named backups end at the base rate.
- **The states' payment row is a pointer.** The Opus re-check (`dossiers/foundations/notes/states-payment-recheck.md`, merged after this note was written) owns its size, the legal reading and the fallback, and the row above now carries its figures: about $771B in FY2040, not the $614B this note first took from `fable-review-1-findings.md`. This design only asks that its result fill the columns above, so it slots in. One thing found in passing: the health specification still says the states pay "half" (HLT-7.17), while the booking is 100% (`states-2026-11-20.md`).
- **Politics.** By `DEC-2026-12-03-05` the Senate rules change is assumed, and a failed VAT is a what-if. The VAT row above is that what-if, sized; no rules-change row is proposed.

### 3.4 What A2 rests on (the dependency map, `DEC-2026-12-03-06`)

A2 reads 81.6% of workers in the bottom four fifths ahead in FY2040, by an average of $6,499 a year. The all-workers reading beside it is 57.2% (`fair-financing/notes/take-home-views.md`). Its ten items, with what each rests on:

| Item | Average, $ a year | Decided by | Rests on the assumption that… | If it fails | Also holds up |
| --- | ---: | --- | --- | --- | --- |
| Health costs no longer paid, less the contribution | +3,308 | Health financing; base rate 3.80% | the base rate stays 3.80% | Each backstop step raises it; with both G13 triggers, 5.4% | The health fund |
| Employer side: former premiums become pay | +2,098 | A2 itself, `DEC-2026-12-01-05` | employers pass on all of it | At half, the nearest published view falls from 82.2% to 79.6% | About $358B of FY2040 revenue (HX less HEX); $100B a year to Social Security |
| Child benefit, less today's credits | +911 | Secure floor | every eligible family claims it | Lower for families who do not claim | Child poverty target |
| Transition credit | +714 | Health financing | — | — | — |
| Minimum wage | +481 | `DEC-2026-12-01-13` | no jobs are lost | Smaller, or negative for some | — |
| Paid leave, less contributions | +229 | `DEC-2026-12-01-12` | an average value counts for every worker | Most workers get nothing in a given year | — |
| Narrow C2 credit | +98 | `DEC-2026-12-01-07` | — | — | B3 |
| Carbon dividend, less the fee | −104 | `DEC-2026-12-01-14` | the dividend is the decided amount | — | F2 |
| Social Security fallback rate (SS-7.01) | −298 | `DEC-2026-12-01-09` | it fires as booked | Later firing raises A2 | The 75-year test |
| VAT less rebate, and top-end taxes | −937 | G24 B | the VAT is 2.88% | A larger VAT lowers A2 | The debt goal |

- **The employer side is the one to watch.** It is about a third of the gain, it has no backup, and the same assumption holds up revenue and Social Security (`models/data/inputs/ledger-revenue.csv`, row HX). There is no published figure for A2 itself at half pass-through; the 79.6% is the neighboring view. The build should produce that figure and put all three effects in one row group, moving together.
- **The base rate links A2 to the backups.** Every backup in 3.3 that lands on the base rate is also a cut in the first item. The table's "lands on" column makes that visible; today nothing does.
- **Three items rest on generous counting** rather than on a risk: full take-up, no job loss, and an average value of leave. They belong in the map as stated assumptions with a range, and the estimation-bias audit is the place to test them.

### 3.5 Inflation (`DEC-2026-12-03-12`)

**What the files say today.** No model in the project has an inflation or wage-pressure term. The budget model assumes interest rates do not respond to the plan's borrowing (`models/tools/budget/assumptions.md`, ASM-RATE-NOFEEDBACK). The one priced effect is the rate shock: a point more from FY2035 adds about 4 points to FY2040 debt and 23 by FY2056. One effect was priced once and then dropped: the VAT's price rise lifting indexed benefits (`fair-financing/review-milestone.md`, B-1; `notes/settlement-results.md` line 333). The VAT is booked again at 2.88% and that row has not come back.

**Four rows for the table,** each with the backup I propose. The sizes wait on the sessions that own them.

| Row | The risk | Sized by | Proposed backup | Lands on |
| --- | --- | --- | --- | --- |
| Interest | Rates above CBO's path raise interest on debt already over 100% of GDP | `debt-gap-results.md` part 5 (done) | The rate-shock watch already in the proposed law; in the project's own books, a higher checkpoint margin while rates run above the path | The debt account |
| Plan-made pressure | The plan's demand for workers and goods pushes up wages and prices in 2029–36 | Fable 2a's model, its price-pressure layer | A **deferral list**: starts that can slip a year with the least harm, ranked ahead of time | Later starts |
| Fixed-dollar promises | Benefits, thresholds and fixed appropriations not tied to prices lose value, or tax thresholds reach more people than intended | A one-time **indexation list**: every booked dollar amount and whether it is indexed (small fix 9) | Index what should be indexed; state the rest | Households or revenue, row by row |
| One-time price steps | The VAT and the carbon fee raise the price level when they start, which raises indexed benefits | Restore the dropped price-rise row; the estimation-bias audit covers how costs and revenue respond | Book the effect; stagger the two start dates if 2a shows a crowded year | The general fund |

- **Fit with the other sessions.** Fable 2a shows where and when pressure builds. The scenario app carries the higher-inflation, higher-interest case. The estimation-bias audit checks how costs, revenue and interest respond. This table holds the rows, the backups and where they land, and nothing else.
- **A caution on direction.** Surprise inflation also raises nominal GDP and revenue, which lowers the debt ratio for a while, before higher rates reach the debt as it rolls over. The table should show both, year by year, and not a single sign.

## Part 4. Process

### 4.1 What today showed

**PR #567, a record of twelve decisions and a handoff, has taken seven commits, two main-merges, four reviews and two labels so far, and is still open** (GitHub's event list for the PR). The chain, step by step:

1. Four of the twelve decisions mention revenue or a tax in their headline. A guard test (`models/bookings/test_decided_revenue.py`) requires any such decision to have a row in `models/data/inputs/decided-revenue.csv`, even a row that says "not a source". Thirty of that file's 53 rows say exactly that.
2. That file sits in the adopted-inputs folder. Four generated files print a fingerprint of every file in that folder, so all four changed, with no figure moving.
3. Three of the four are the budget model's results files. The toolkit rule says a changed results file needs a version bump, a changelog entry, a register update and a run-log row (`models/schema/README.md`, "Versions"). That was missed, the reviewer approved, and the automatic check then failed.
4. Meanwhile #568 and #569 merged, so #567 fell behind main twice and was updated twice.
5. The push in step 2 came after your label, so the label was dropped and you were asked again.

**The same pattern over the last three days** (22 PRs, #548 to #570, from GitHub's records): seven needed at least one main-merge; three lost your label and needed it again (#555, #562, #567); the four PRs that rebuilt the models (#558, #559, #561, #562) each touched 83 to 88 files, nearly all generated. On #558 a relayed go-ahead did not clear a worker's permission check (`DEC-2026-12-02-07`).

**What a PR costs in time.** The full checks took 10 minutes on this machine. They run up to three times per push: the author, the reviewer and GitHub. A PR with five pushes spends about two and a half hours of machine time on checks alone, most of it re-proving files nobody changed.

### 4.2 What keeps breaking, and the fix for each

| What breaks | Cause | Fix |
| --- | --- | --- |
| PRs fall behind main; approvals and labels need redoing | PRs merge side by side. The one-at-a-time queue was decided on November 14 (`DEC-2026-11-14-04`) and is in the sessions skill, but nothing holds anyone to it | **Merge strictly one at a time,** as you asked today. The lead keeps a numbered merge order at the top of the board. A worker requests review when ready, then does not push or merge main until the lead gives it the slot. At its slot it updates once, the checks run once, and it merges |
| Your label is dropped | New content pushed after the label | **Ask for the label last:** only when the head is final, current with main, approved, and the automatic checks are green. The lead's ask says "checks green at `<head>`". The rule exists (`STANDARDS.md`, "Merge categories") except for the last condition |
| A record of decisions drags in model files | Decision rows live in a model input folder | **Move the "not a source" rows out of the inputs folder** to a file no model reads. A decision round then touches `charter/decisions.md` and nothing else |
| Files change when no figure changed | Results files print fingerprints of files the model never reads | **Print fingerprints only for files the model opens.** Until then, treat a fingerprint-only change as needing no version bump (a change to the toolkit rule; tier 3) |
| The version bump is missed | Four hand edits in four files | **One command** that does all four, and the reviewer's pass states "version rule checked" when a results file changed |
| Reviewer approves, then the check fails | Review ran ahead of the automatic checks | **The reviewer waits for green** before posting an approval on any PR that touches generated files |
| One PR, three purposes | #567 holds decisions, the board, a handoff and an input row | **Three separate PRs:** the decision record (tier 3, one file); the board and handoff (tier 1); any booking (tier 3, with its cost line). Only the first and third need you |
| A relayed OK is refused | A worker cannot verify the lead speaks for you | Keep `DEC-2026-12-02-07`. It will be needed less often once pushes after approval are rare |

### 4.3 Lead, reviewer and workers: what to keep and what is ceremony

**Keep.**
- **An independent review of every number.** It catches real errors. On #565, Codex found every option's cost understated by about 28%. On #567 the reviewer traced the failing check to its cause in one pass.
- **Your label on commitments,** and the rule that no agent can apply it.
- **Standalone briefs,** the `done` message, and one PR per step.
- **The whole-budget-first rule.** Fable 1 found it working, and so do I.

**Ceremony, or heavier than its purpose.**
- **Your label on a record of your own words.** You answer the sheet, then label the PR that copies your answers. The label is still the right safeguard, since it stops anyone putting words in your mouth. But with the record alone in its PR, it becomes one tap that nothing can undo. No rule change is needed.
- **The board as a history book.** It says it "holds no history" and then lists 30 former sessions and keeps two earlier "lead picture" blocks and an old handoff note. A new session reads all of it. Its "Open PRs" line is out of date.
- **A lead handover roughly every 12 hours.** The board lists 17 former leads and 13 former reviewers since November 12, most handing over near 600,000 to 700,000 tokens. The cause is a lead that holds everything in its own head. A shorter board, and a lead that hands reading to helpers instead of doing it, would stretch each lead's life. I have not measured how far.
- **The gate's headline list.** It reports figures nobody steers by and leaves out the ones you do (2.2).

**What a session costs, and how to learn what a PR costs.** Each session's own record carries its running usage and cost (the `usage` block that `get_session` returns). Read on December 3 at about 19:20 UTC, the standing reviewer's record showed about $343 since November 28, at 747,000 tokens of context and close to the point where older context is compacted; the new lead's showed about $18 after two hours. I did not total the workers, so I have no cost per PR. A cheap way to get it: each worker adds one line to its PR description, "Session cost at done", read from its own record. After a week the cost per kind of PR is known and this section can be redone on facts.

### 4.4 A lighter decision process for Espen

**What the log shows.** 394 decisions in five weeks; 96 on November 17, 28 on December 1. By my reading of the 35 recorded on December 1 and 2, about 15 changed what the plan promises, costs or who pays; about 10 were accounting or measurement conventions; 4 were scenario-app design; and 6 routed work or set process. All 35 came to you in the same form and carry the same weight in the log.

**The proposal: one sheet, three shelves.**

1. **Commitments: you decide.** Anything that changes what the plan promises, who pays, or a goal. At most about five a sheet, largest first by its cost line. Each has a recommendation, two to four options, the cost-to-goals line per option, and one line on what stays open if you do not answer.
2. **Consent items: adopted as recommended unless you strike one.** Accounting conventions, labels, presentation, tool behavior. One line each, with the recommendation and "no cost to the goals" confirmed by the tool. You answer "OK to all" or name the ones to pull up to shelf 1. Each still gets its entry in the log, marked as a consent item.
3. **For information: nothing asked.** Agent decisions taken under the standards ("Agents decide: project elements in service of those goals"), listed so you can object. The settlement already does this well in its part 6.

- **What moves an item to shelf 1 automatically:** any cost above the small-change line in 2.3, any movement in A2, B3, F2 or the 75-year test, any new or removed program, anything touching a recorded decision.
- **One answer per sheet.** The lead waits for the whole sheet, records it in one decision-only PR, and asks for the label once.
- **What this does not change.** Per-item approval stays: each shelf-1 item is still decided on its own (`STANDARDS.md`, "Decision memos"). Shelf 2 is the new part, and it is yours to refuse. *Question 4.*

### 4.5 Making the board, the decisions and the dossiers easier to pick up

- **The board, in two parts.** `charter/PROGRESS.md` keeps what is true now: the standing sessions, the merge order, what is in motion, the next five steps, and the questions waiting on you. Target: under 150 lines. Former sessions and old lead pictures leave the file; Git keeps them, as the file's own first paragraph says. Known gaps move to the README of the dossier they belong to, with a one-line index on the board.
- **A page for you.** You do not read the board, and it is not written for you. A generated one-screen page would be: the whole-budget headline; the gap to the debt goal and the debt account's balance; A2, B3, F2 and the 75-year test; what is waiting on you, numbered; what merged since you last looked; what is next. The daily digest workflow (`.github/workflows/daily-digest.yml`) already gathers part of this.
- **The decision log.** It is one table of 343,000 characters. No session can read it whole; each searches it and hopes. Three changes:
  1. **A status column:** in force, superseded by, or withdrawn. Today the 110% goal, the cushion and many earlier choices sit in the table with nothing to say they were replaced.
  2. **A generated "rules in force" page:** two pages, by topic, of the decisions that currently govern (the goals, the tests, the booking and reporting rules, the roles), each with its ID. This is what a new session reads first.
  3. **One file per month,** with `decisions.md` as the index. The guard test that parses the log needs a matching change.
- **Dossiers.** The recurring fault is hand-typed figures going stale (R02 on the register; the settlement's part 5 and part 9; the care specifications' 50%). The fix is the standards' own rule, "one home per fact", applied to numbers: the rebuild writes a small file of headline figures, summaries cite them by name, and the document check that already finds 11 stale figures in legacy files (`legacy/index/check-report.md`) is pointed at the board and the dossier READMEs too.

## Part 5. Small fixes worth doing

Each is under an hour unless noted. None changes a figure.

1. **Supersede `DEC-2026-12-03-03`** with your withdrawal of the cushion idea (the lead's next decision round).
2. **Put the goals on the gate's headline list** and take the legacy 190.8% off it: FY2056 debt of record, with any move sent to you; A2, B3, F2; the 75-year test. Tier 3, since it edits `.github/`.
3. **Move the "not a source" rows** out of `models/data/inputs/decided-revenue.csv`.
4. **The checks fail in a fresh session's clone.** `models/registry/test_toolkit_check.py` treats "commit not in this clone" warnings as a failure when history is shallow, and the script stops there, before the last checks. Every new session meets this. Either the test tolerates the warnings or the brief tells sessions to fetch full history first.
5. **Update `2-settlement.md` part 5** to point at the generated table, and mark its step-7 figures as historical. Part 9's headline (114.5% and 110.2%) is also behind the generated note (116.0% and 113.5%).
6. **Correct the health specification's "half"** (HLT-7.17) for the states' payment to match its 100% booking. HLT-9.09's 50% for long-term care is right as written: S05 books the other 50% separately (the reviewer's correction on #572).
7. **Produce A2 at half pass-through,** one number, in `take-home-views.md`.
8. **Refresh the stale status labels** in `models/data/inputs/funds-ss-provisions.csv` (Fable 1's item; still open).
9. **The indexation list:** every booked dollar amount and whether it rises with prices (half a day).
10. **Trim the board** as in 4.5 (the lead).
11. **B3's figure in the log:** `DEC-2026-12-01-06` and `-16` say 18.3%; the model says 18.1% (found by PR #565).

## Part 6. Staged build plan, after approval

Each stage is one PR, merged in its slot. Every model change keeps the toolkit's version, changelog and run-log rules and leads with the whole budget.

| Stage | What | Tier | Depends on |
| --- | --- | --- | --- |
| 1 | The debt account, its check, and `goal_cost.py` with the rules-of-thumb table; the cost line added to the PR and decision-sheet templates | 3 (a new check; `STANDARDS.md` gains two lines) | Questions 1 to 3 |
| 2 | Small fixes 2 to 4 (gate headlines, the register rows, the shallow-clone check) | 3 | — |
| 3 | The risk register and its generated page, with the rows of 3.3 regenerated on one method, A2's map and the four inflation rows | 2 | Stage 1's tool; the states' re-check for its row; Fable 2a for two rows (left as pointers until then) |
| 4 | The decision sheet's three shelves; the "rules in force" page and status column | 3 | Question 4 |
| 5 | The board trim, your one-screen page, the remaining small fixes | 1 to 2 | — |
| Later | Review of the Opus scenario-app draft, in its own pass | — | The draft |

Stages 1 and 2 are the ones every other session is waiting on. Stage 3's table and the scenario app share case definitions, so the app's draft should take its what-if inputs from the register once stage 3 exists.

## Part 7. What I did not look at

- The scenario app, the explorer and the account ledger (out of scope until the Opus draft).
- The workforce model's design beyond its outline, and the delivery-capacity model in PR #570.
- The states' payment on its merits; the re-check owns it.
- Whether any risk's size is right. I restated sizes from the files, and Fable 1's roll-forward where marked. The estimation-bias audit tests them.
- Codex's and Gemini's side of the process; I read only Claude sessions' PRs and the gate.
- Usage per PR. I read two sessions' cost records and did not total the workers (4.3).
- I ran the existing checks and the booked path's own simulation, read-only. I changed no file but this one.

## Appendix. How the new figures were computed

All use `simulate` in `models/bookings/fiscal_path.py` on the booked path (`Booked()`), after a dry-run rebuild. It rolls an extra cost or saving forward at the model's own marginal interest rate, half a year's interest on each year's flow, with no change in GDP or rates: the same conventional method as `debt-gap-results.md`.

- **A one-time cost** of $100B in year Y: `simulate(bk, {Y: -100})`, then the change in FY2056 debt over GDP.
- **A permanent cost** of 0.1% of GDP from year S: the same with 0.1% of each year's GDP from S on.
- **The share that reaches a target:** the constant share of GDP, phased in over five years from FY2032 (the tool's own shape; nothing in FY2029–31), found by bisection so that FY2056 debt meets the target. Under 100%: 0.543%. Back to 110.2%: 0.133%. With the phase-in from FY2036: 0.662% and 0.162%. From FY2040: 0.846% and 0.207%.
- **Checks on the method:** it returns the booked path exactly with no change (111.87, 116.05, 114.21, 113.50), and it matches the B3 memo's modeled option 2 to the first decimal.
- **GitHub figures** (commits, labels, reviews per PR) are from the pull request, event and comment lists for #548 to #570, read December 3 at about 19:30 UTC.
