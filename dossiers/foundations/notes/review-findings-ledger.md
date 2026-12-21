# Review findings ledger, and the workstreams

Role: one list of every finding the project's reviews have raised, with its status and where it is handled, so that no review finding is lost (Espen, December 5: "i just don't want to lose these smaller fixes and edits that these valuable reviews turn up"). Status: written against main at `2af20d1` (after #601) and updated against main at `8e500a1` (December 6), December 5, 2026. Written by the review-ledger worker `session_01UQzgBvjK1u65mSEHPw3S6s`. It decides nothing, books nothing and changes no figure. Later sessions update a row's status and "where handled" when they close it, and add rows for new reviews with the next free ID.

## Summary

| Status | Rows |
| --- | ---: |
| done | 457 |
| owed, small | 17 |
| owed, needs a booking | 20 |
| owed, needs Espen | 6 |
| owed, work item | 37 |
| deferred on purpose | 20 |
| rejected | 6 |
| **Total** | **563** |

**The statuses.**
- **done**: fixed, checked in the current file on main (not taken on a PR's word); the row cites the PR or commit.
- **owed, small**: a text or number fix that books nothing. Most are in this pass's draft PRs (named in the row); the rest sit in files this pass could not edit (`models/`, `charter/`, a branch in the merge line) and name their owner.
- **owed, needs a booking**: fixing it would move a booked figure; it goes to the R07-R17 debt packages (`DEC-2026-12-04-27`) or the next booking PR.
- **owed, needs Espen**: a real fork, stated in one line in the row.
- **owed, work item**: owed, but neither a text fix, a booking nor a fork, whether scheduled or not: work in flight on an unmerged branch, research, a register entry, a spot-check against originals, a model export or a level change the lead must confirm. Added to the six statuses the brief named, so that such items are not counted as small fixes.
- **deferred on purpose**: a decision or a board line defers it (cited).
- **rejected**: someone with standing turned it down, for a reason the row gives.

**Sources and method.** Every finding in: the Fable notes (review 1 and the lead's sealed views, 2a, 2b with its small-fixes list, the open review, the energy review); the Gemini outside review, the account-mapping review and the FY2029 coverage review in `fair-financing/notes/`; the twelve milestone reviews (every `review-milestone*.md`, `review-m4.md`, `review-part-b-evidence.md`); reviewer and Codex comments on PRs #516 to #602 (issue and inline comments, read through the REST API; a finding a later commit on the same PR fixed is left out); and the board's "Owed", "Known gaps" and "Next, in order" sections and the older notes under "In motion", which #603 moves here. The milestone reviews scored 25 items as a pass or asked no fix; those are not findings and are left out. A board item that is also a PR finding is listed once, under the PR.

### Owed items, by the dossier or file they touch

**Plan-wide and process (the Fable reviews)** (14)
- RF-010, needs a booking: Rebuild the tax-stack table (`notes/stack-2026-11-16.md`) on current law (S14, the 3.80% base rate)
- RF-011, work item: A decision sheet should give each item's effect on the debt goal and the household tests, and separate accounting from commitments
- RF-012, work item: Whether unused reconciliation instructions carry across Congresses, and the agency surge's Byrd status, are unverified
- RF-015, needs a booking: The general fund is short in FY2035-39 with no booked fix
- RF-026, work item: One-at-a-time merges, the three-shelf decision sheet, a shorter board and a rules-in-force page
- RF-028, needs Espen: Record each session's cost at "done" to learn the cost per kind of PR
- RF-033, small: `2-settlement.md` part 5 should point at the generated risk table; part 9's 114.5% and 110.2% are behind the whole-budget note
- RF-035, small: Produce A2 at half pass-through, one number, in `take-home-views.md`
- RF-037, work item: The indexation list: every booked dollar amount and whether it rises with prices
- RF-040, small: The decision log needs a status column, a rules-in-force page and one file per month
- RF-041, work item: Point the stale-figure check at the board and the dossier READMEs; summaries cite generated headline figures
- RF-045, work item: Split the decision log; move former sessions off the board; a reading budget with a check
- RF-046, work item: `models/toolkit.csv` keeps each model's history in its notes column, against "canonical files carry no history"
- RF-047, work item: A table of booked FY2040 dollars by specification level (L1/L2/L3)

**Clean power and the energy model** (6)
- RF-052, needs a booking: The results of record credit the public builder's lines from 2029-32, about a point of 2035 clean power and part of the $163B of standard payments
- RF-053, needs a booking: The base engine adds about 100 GW of batteries in 2026 (about 20 GW is being built), raising costs and prices from the first year
- RF-054, work item: Berkeley Lab's June 2026 data-center report is not in the library or the clean-power register
- RF-055, work item: The "+10-35% throughput" figures have no source; needed before an interconnection lever
- RF-056, work item: The energy model's results of record carry no version header
- RF-086, work item: Inherited small fixes: stale clean-power, financing, housing and care summaries; the immigration contribution-rate and income-share issue; agenda…

**Fair financing** (9)
- RF-067, work item: Verify the budget resolution and reconciliation instructions that make the 2028 slot usable, and the cross-Congress procedure
- RF-068, needs a booking: MOV-29's FY2029 cash and CAP-7S's FY2029 outlays are unpriced
- RF-069, needs a booking: The accounts do not show the single plan gross (Medicare falling, the plan's account carrying the gross)
- RF-070, needs a booking: INC-1, INC-4 and HLT-1's premium credits are not split on CBO's convention
- RF-071, needs a booking: Nonrefundable credits booked as outlays should be lower receipts
- RF-072, needs a booking: Unpriced or unbooked: MOV-29 and CAP-7S FY2029 cash, the employer transitional contribution (HLT-7.18), SS-8, the caregiver credit, CLI-7C's…
- RF-073, work item: The models compute but do not save the matched gross-up, the education fund's grants by program, Moving America's packages and HLT-7's status-rule…
- RF-076, work item: AI-4 on the trade-adjustment account, the asylum-and-courts half split and HLT-2's upgrades on Part B are agency assumptions
- RF-560, needs a booking: The stack cap does not net the 2 surtax points G24 B booked from FY2040: about $15B in FY2040, about $26B by FY2056 (+0.4-0.5 points of FY2056 debt)

**The board and the decision log (the lead's)** (14)
- RF-080, small: Fable 2b's small fix 10 (board trim) and the "value → missing" note
- RF-081, needs a booking: R07-R17 as 2-3 debt packages carrying the decided but unbooked costs
- RF-082, needs Espen: Return to long-term care timing with Espen
- RF-083, work item: The decision log split by month, the L1/L2/L3 table, ranges beside headlines, the public brief
- RF-084, needs a booking: Price existing-program FY2029 appropriations options after the CR, net of baseline and CR cash
- RF-087, work item: R03, the 2029-32 delivery calendar
- RF-089, work item: R23, the gross-debt reconciliation
- RF-090, needs a booking: Bend the deficit lower by FY2040; a bounded option for G11 mark-to-market below billionaires
- RF-094, needs a booking: The corporate fiscal-year filers' share is unpriced
- RF-096, work item: The child-poverty model still charges leave and the carbon proxy in 2030
- RF-100, needs a booking: SS-8's stock investment is booked at zero; its budget treatment needs CBO's and OMB's convention checked
- RF-450, small: The R24 quote of Espen's November 30 note could not be verified word for word; the lead should check it against the source
- RF-495, work item: Accounts `012-4085-0-3-351` (S09) and `NEW-HHS-PLAN-STATE-PAYMENTS` net negative in the account ledger (predates #562)
- RF-510, small: `-08`'s shares at 3% (9.6%) and 5% (1.5%) are not reproducible from the repository yet

**Library** (1)
- RF-095, work item: CBO, JCT and Treasury first-year sources are not catalogued in `library/`

**Work** (3)
- RF-164, work item: 2031 date rests on an unevidenced $20-40M-a-state systems grant; offer phased alternative
- RF-179, work item: Spot-check EV-WRK-168, 189, 350, 396, 407, 409, 029, 032, 435, 450 against originals
- RF-200, work item: Work's agenda rows were never moved to L3 although the board says "L3 at #448" and the README says the re-check passed

**Housing (`dossiers/home/`)** (5)
- RF-205, small: HUD/FHA model output graded A
- RF-208, work item: Untagged material judgments
- RF-214, small: Tribal trust land: USDA channel unresearched, "before L3 for HOU-14.02"
- RF-227, needs Espen: Search help: fund the proven core first until research lands
- RF-231, needs Espen: Tight-market test: lease-up alone would be simpler

**Care** (3)
- RF-306, work item: Evidence: Netherlands 2015 reform
- RF-309, work item: Evidence: count of self-directed participants who hire relatives
- RF-310, work item: Evidence: independent check of Cash and Counseling caregiver findings

**Democratic renewal** (1)
- RF-415, work item: Democratic renewal's agenda rows never moved to L3 though the board says "L3 at #457"

**Secure floor** (4)
- RF-418, needs Espen: No cash-flow path; which fund (OASI or DI) the new revenue is credited to
- RF-423, work item: Count of children with no identification number
- RF-431, work item: Spot-check EV-SEC-600 to 673 against originals
- RF-433, small: Board still lists the fixed afa_floor docstring nit

**Models** (13)
- RF-445, small: The climate ledger text says the mixed case "retains only narrow GF headroom" while the table shows a large negative gap; the generator's template…
- RF-448, work item: The Census birth file was compared against a pinned mirror only; the byte-for-byte check against the file Census serves is still outstanding
- RF-455, small: HLT-1E's "$98.4B / $19.9B" (FY2030-31) is the input shape; the whole budget books $98.15B / $19.86B after scaling to the rounded $0.118T ledger…
- RF-467, needs a booking: The rebate and surtax base in the employer views is `agi`, leaving out the converted premium (consistent with the booked test)
- RF-472, small: "Retirees (65+, no pay)" tests `wages <= 0` only; a 65+ household with self-employment income but no wages is counted as a retiree (the reviewer said…
- RF-492, small: `fam1_outlay_share()` measures the new benefit and today's credit on different bases; author promised a docstring line and an alternative-basis test
- RF-493, needs a booking: RST-TANF and RST-SSBG grow with the CPI after FY2040 against flat baselines, so the long run understates them
- RF-497, work item: The explorer applies PRG-HEAD-START's 0.83 account share to the Head Start restoration, so the Head Start view shows about $0.54B of the $0.65B
- RF-499, small: The new not-a-source rows are out of order (-03, -09, -05, -12)
- RF-503, work item: The growth ceilings decide every status; their cited history should become evidence entries before stage 2 relies on it
- RF-511, small: Step 8c2b writes `goals.csv` before the household notes are rebuilt (8c4a, 8c5b), so a regeneration pass can leave it one run behind
- RF-541, small: The struck-through paid-leave words in `secure-floor/5-delivery.md` work around the delivery model's source-line test
- RF-543, small: F2's escalation cannot see a second fifth or year going from ahead to behind once F2 already fails: the gate compares only the aggregate pass flag,…

**Plan-wide** (9)
- RF-463, needs a booking: HUD's voucher BA includes advance appropriations and renewals; if +10% is booked, check the advance part doesn't shift spend-out into FY2030
- RF-496, needs a booking: Restorations lose precision: the ledger keeps each bill to $1B, so RST-HS books $7.0B not $7.45B, LIHEAP $3.0B not $2.69B, SSBG $3.0B not $3.44B;…
- RF-533, small: `size_source` for RSK-02 and RSK-04 cites the settlement's own gap as "part 4"; it is part 3 (`2-settlement.md:120`)
- RF-536, work item: `dossiers/foundations/delivery-capacity/` has no evidence register; the research notes are the only record of the ceilings' sources
- RF-539, needs Espen: `dossiers/foundations/delivery-capacity/irs-2030-launches.md` row 5 says the dividend's merge into the child benefit's monthly file already moved to…
- RF-540, needs a booking: The care visa's estimate holds flat from FY2038 while the text says it rises after FY2040, so its +0.2 point of FY2056 debt is low, not central
- RF-547, small: Clean heat: how the standard's "share of sales" is measured is not written down
- RF-548, work item: Evidence entries still needed: Washington's paid leave claims mix; HUD's and Rural Development's FY2025-26 administrative accounts (HUD's…
- RF-554, work item: The EF 38.75% netting is approximate under the booked `mixed_reserve_corridor` case

### Fix PRs from this pass (each started from main; all thirteen have merged)

- Sessions skill: `claude/review-fixes-sessions-skill`, #607 (RF-080, RF-523, RF-526), merged
- Fable notes: `claude/review-fixes-foundations-notes`, #608 (RF-498, RF-517, RF-518), merged
- Immigration and shared rule 3: `claude/review-fixes-immigration`, #612 (RF-099, RF-143, RF-157, RF-158), merged
- Clean power: `claude/review-fixes-clean-power`, #616 (RF-078), merged
- Fair-financing notes: `claude/review-fixes-fair-financing-notes`, #613 (RF-075, RF-451, RF-452, RF-477), merged
- Agenda register: `claude/review-fixes-agenda`, #617 (RF-199, RF-522), merged
- Democratic renewal: `claude/review-fixes-democratic-renewal`, #614 (RF-414, RF-515), merged
- Transportation: `claude/review-fixes-transportation`, #618 (RF-122), merged
- Housing: `claude/review-fixes-housing`, #619 (RF-202, RF-206, RF-210, RF-230), merged
- Work: `claude/review-fixes-work`, #620 (RF-172), merged
- Library (the TANF memo's sources): `claude/review-fixes-library`, #621 (RF-079), merged
- Library (CBO publication 60814): `claude/review-fixes-library-cbo`, #624 (RF-544), merged
- Clean power (the provisions build): `claude/review-fixes-clean-power-provisions`, #625 (RF-535), merged

## Part 1. The findings

### Fable review 1: `dossiers/foundations/notes/fable-review-1-findings.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-001 | Part 1, finding 1; part 3 item 2; part 4 Q1 | The debt goal does not steer bookings: 3.3 points of FY2056 debt added in five days, no rule tracks them | design question | done | `DEC-2026-12-03-01`, `-02`; debt account and cost-to-the-goals line, #573 (`models/data/debt-account.csv`, `models/tools/goal_cost.py`) |
| RF-002 | Finding 2; part 4 Q2; part 5 item 4 | Most of the deficit reduction is Social Security's improvement; show debt with it set aside | design question | done | `DEC-2026-12-03-04`; `DEC-2026-12-04-01`, `-02` (the two-way and break-even views in `notes/whole-federal-budget.md`) |
| RF-003 | Finding 3; part 4 Q4; part 5 item 2 | The largest acts ride on the Senate rules change (63%) and the VAT on a Congress rated 46%; price "what passed" cases | design question | rejected | Espen, `DEC-2026-12-03-05`: the rules change is assumed and political feasibility is set aside in this phase |
| RF-004 | Finding 4; part 3 item 1; part 4 Q3 | A2 replaced Espen's first take-home test; show both readings and say which one the 85-90% goal uses | design question | done | `DEC-2026-12-03-06`: A2 stays the headline, the all-workers reading beside it (`notes/take-home-views.md`) |
| RF-005 | Finding 5; part 3 item 3; part 4 Q5 | The states' payment (about $614B in FY2040) rests on an untested instrument, with no risk row and no fallback | defect | done | `DEC-2026-12-03-07`; `DEC-2026-12-04-09` (the opt-in election, #580; `notes/states-payment-recheck.md`); its residual risk is RSK-03 in the risk register (#602) |
| RF-006 | Finding 6; part 5 item 5 | Nobody has checked the workers and real resources for 2029-36 | defect | done | `DEC-2026-12-03-10`, `DEC-2026-12-04-03`; MOD-delivery (#575, #577, #597, #598) |
| RF-007 | Finding 7; part 4 Q6 | The outcomes have no numeric targets; B3 has no lever | design question | done | `DEC-2026-12-03-08`, `DEC-2026-12-04-07` (targets in `charter/outcomes.md`); B3 on a 3% line, `DEC-2026-12-04-08` (#582) |
| RF-008 | Part 5 item 3 | One risk table for the whole plan, generated from the dossiers | design question | done | #602 (the risk register, merged December 5), `DEC-2026-12-04-30` |
| RF-009 | Part 2.7; part 5 item 7 | `models/data/inputs/funds-ss-provisions.csv` labels SS-2 to SS-4 "proposal" and SS-5 "option", though decided | nit | done | Done on main (`claude/fable-2b-process` merged): SS-2 to SS-5 read "decided" in `models/data/inputs/funds-ss-provisions.csv` |
| RF-010 | Part 5 item 7 | Rebuild the tax-stack table (`notes/stack-2026-11-16.md`) on current law (S14, the 3.80% base rate) | nit | owed, needs a booking | The stack is repriced in the R07-R17 packages (`DEC-2026-12-04-27`); the estimation-bias audit (`DEC-2026-12-03-09`) |
| RF-011 | Part 5 item 6 | A decision sheet should give each item's effect on the debt goal and the household tests, and separate accounting from commitments | design question | owed, work item | Decided (`DEC-2026-12-04-06`, `-14`); in flight: the sheet's shelves on `claude/fable-2b-stage5` stage 4, inside `claude/fable-2b-indexation` (merge line) |
| RF-012 | Part 2.3 (helper) | Whether unused reconciliation instructions carry across Congresses, and the agency surge's Byrd status, are unverified | design question | owed, work item | `notes/fy2029-implementation.md` line 15 ("Procedure remains to verify"); no slot on the board |

### The lead's sealed views: `dossiers/foundations/notes/fable-review-lead-views.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-013 | Item 1; "reopen first" | Debt drift with no rule; show the cumulative cost to Espen | design question | done | As Fable 1 finding 1 (`DEC-2026-12-03-02`, #573) |
| RF-014 | Item 2 | No cross-check that dossiers do not claim the same tax base, state money or workers twice | defect | done | Fable 1 part 6: state money counted once; workers shared across initiatives in MOD-delivery (`DEC-2026-12-03-10`); the top-end base goes with the stack rebuild above |
| RF-015 | Item 3 | The general fund is short in FY2035-39 with no booked fix | design question | owed, needs a booking | `DEC-2026-12-01-17` sends it to R07-R17 (`DEC-2026-12-04-27`) |
| RF-016 | Item 5 | The process is heavy | design question | done | Fable 2b (`DEC-2026-12-04-06`, `-14`); the fast check path (#591); one-at-a-time merges (`DEC-2026-12-05-04`) |
| RF-017 | Item 7 | How many headline figures rest on legacy estimates, some from before the 2025 tax law, is unmeasured | design question | done | The estimation-bias audit, #623 (`dossiers/foundations/notes/estimation-bias-audit.md`); its choices M1-M4 go to Espen (RF rows below) |

### Fable 2a: `fable-2a-workforce-design.md` and `fable-2a-dedicated-funds.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-018 | Workforce design, decisions 1-5 | Build MOD-delivery: twelve worker groups, ceilings, demand by initiative, an even split when initiatives compete | design question | done | `DEC-2026-12-04-03`; built in #575 and #577 |
| RF-019 | Workforce design, "running alongside" | The outcome targets should include paid care jobs filled against the number needed | nit | done | `DEC-2026-12-04-07` (targets in `charter/outcomes.md`) |
| RF-020 | Dedicated funds, part 1 items 1-5; Q1, Q2, Q4 | Social Security raises more than it needs from FY2040; size it to a 125% cushion; plan the debt goal's general-revenue need at 0.95% of GDP | design question | rejected | Espen withdrew the cushion: `DEC-2026-12-04-01` (the 75-year test stays); `DEC-2026-12-04-04` (re-calculate the need after the other feedback) |
| RF-021 | Dedicated funds, item 6; Q3 | The health fund's reserve: full 125%, own sources only, or the small standing reserve | design question | done | `DEC-2026-12-04-04` (c, the small standing reserve) |
| RF-022 | Dedicated funds, Q5 | The carbon fee's unused transition money: general fund, a larger dividend or a lower fee | design question | done | `DEC-2026-12-04-04` (5), `DEC-2026-12-04-13` (general fund for now) |
| RF-023 | Dedicated funds, item 4 | The SS-7.01 fallback payroll point on all workers is counted in neither D3 nor the take-home test | defect | done | `DEC-2026-12-01-09` (E: every booked charge counted); `notes/take-home-views.md` line 35 carries it (−$298); `DEC-2026-12-04-10` keeps the full point |

### Fable 2b design: `dossiers/foundations/notes/fable-2b-design.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-024 | Part 1, proposals 1-4; part 2 | Debt account, cost-to-the-goals line, checkpoints, R07-R17 in two parts | design question | done | `DEC-2026-12-04-06`; #573; R07-R17 packages (`DEC-2026-12-04-27`) |
| RF-025 | Part 1, proposal 5; part 3 | One risk table sized in FY2056 debt points, with A2's dependency map and inflation rows | design question | done | #602 (merged December 5); `DEC-2026-12-04-30` |
| RF-026 | Part 1, proposals 6-8; part 4 | One-at-a-time merges, the three-shelf decision sheet, a shorter board and a rules-in-force page | design question | owed, work item | One-at-a-time merges done (`DEC-2026-12-04-05`, `DEC-2026-12-05-04`) and the board trimmed (#603); in flight: rules in force and the shelves on `claude/fable-2b-process` and `-stage5` (merge line) |
| RF-027 | Part 2.7; Q3 | An OK'd cost settles a booking and nothing tracks it afterward | design question | done | `DEC-2026-12-04-06` (OK'd costs stay on the debt account's balance) |
| RF-028 | Part 4.3 | Record each session's cost at "done" to learn the cost per kind of PR | nit | owed, needs Espen | Not decided or scheduled. Fork: add a "Session cost at done" line to every PR, or not |
| RF-029 | Small fix 1 | Supersede `DEC-2026-12-03-03` (the cushion) | defect | done | `DEC-2026-12-04-01` |
| RF-030 | Small fix 2 | Put the goals on the gate's headline list; take the legacy 190.8% off | defect | done | #579 (8d26bb9) |
| RF-031 | Small fix 3 | Move the "not a source" rows out of `models/data/inputs/decided-revenue.csv` | nit | done | #579 (a40513e; `models/bookings/decided-revenue-not-a-source.csv`) |
| RF-032 | Small fix 4 | The toolkit check fails in a shallow clone | defect | done | #579 (29aa235) |
| RF-033 | Small fix 5 | `2-settlement.md` part 5 should point at the generated risk table; part 9's 114.5% and 110.2% are behind the whole-budget note | nit | owed, small | In flight: `claude/fable-2b-stage5` (a1c3290, "the settlement's stale parts point at the generated pages"), inside `claude/fable-2b-indexation`, merge line item 3 |
| RF-034 | Small fix 6 | HLT-7.17's "half" for the states' payment does not match its 100% booking | defect | done | #580 rewrote HLT-7.17 as the opt-in election at 90% (`DEC-2026-12-04-09`) |
| RF-035 | Small fix 7 | Produce A2 at half pass-through, one number, in `take-home-views.md` | nit | owed, small | `DEC-2026-12-04-34`: run after B3 merged (#582); a run of `models/bookings/take_home_views.py`, which writes the note; on the lead's owed list (#603) |
| RF-036 | Small fix 8 | Refresh the status labels in `funds-ss-provisions.csv` | nit | done | Done with RF-009: the status labels in `funds-ss-provisions.csv` read "decided" |
| RF-037 | Small fix 9 | The indexation list: every booked dollar amount and whether it rises with prices | defect | owed, work item | In flight: `claude/fable-2b-indexation` (merge line); settling the amounts follows (`DEC-2026-12-04-33`) |
| RF-038 | Small fix 10; part 4.5 | Trim the board to what is true now | nit | done | #603 (the board, December 5) moves the history out and carries older notes into this ledger |
| RF-039 | Small fix 11 | `DEC-2026-12-01-06` and `-16` give B3 as 18.3%; the model says 18.1% | nit | done | Done on main: `charter/rules-in-force.md` notes the entry's 18.3% at the 2% line was 18.1% on the model (PR #565) |
| RF-040 | Part 4.5 | The decision log needs a status column, a rules-in-force page and one file per month | design question | owed, small | The status column (`charter/decision-status.csv`) and the rules-in-force page are on main; the one-file-a-month split is still owed (`DEC-2026-12-04-29`) |
| RF-041 | Part 4.5 | Point the stale-figure check at the board and the dossier READMEs; summaries cite generated headline figures | design question | owed, work item | Not scheduled; `DEC-2026-12-04-29` covers ranges and rounding only |

### Fable open review: `dossiers/foundations/notes/fable-open-review.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-042 | Item 1 | Close the debt gap before booking anything else, as 2-3 packages, with a margin | design question | done | `DEC-2026-12-04-27`; R07-R17 stage 1 is running |
| RF-043 | Item 2 | Outside review of the three load-bearing numbers; send booking PRs to a second vendor | design question | deferred on purpose | `DEC-2026-12-04-28`: packets held for later at Espen's word |
| RF-044 | Item 3 | Ranges beside headlines; round in text; a margin on the debt goal | design question | deferred on purpose | `DEC-2026-12-04-29` (after the risk register merges); the margin is set with R07-R17 (`-27`) |
| RF-045 | Item 4 | Split the decision log; move former sessions off the board; a reading budget with a check | design question | owed, work item | `DEC-2026-12-04-29` (log split and size budget, after Fable 2b's stack); board trimmed in #603 |
| RF-046 | Item 4 | `models/toolkit.csv` keeps each model's history in its notes column, against "canonical files carry no history" | nit | owed, work item | Not scheduled; moving the notes into each model's changelog touches `models/` |
| RF-047 | Item 5 | A table of booked FY2040 dollars by specification level (L1/L2/L3) | design question | owed, work item | `DEC-2026-12-04-29` item 23, after Fable 2b's stack (#603 owed list) |
| RF-048 | Item 6 | A plain "state of the plan" brief | design question | deferred on purpose | Stage H after R07-R17 (#603 route, step 3); Espen's one-screen page on `claude/fable-2b-stage5` |
| RF-049 | Item 7 | A fast check path for PRs that touch no model | defect | done | #591 |
| RF-050 | Item 8 | Finish leaving `legacy/` | design question | deferred on purpose | `DEC-2026-12-04-29` item 26 ("Later"; a brief for an outside audit by Codex or Gemini, on the #603 owed list) |

### Fable energy review: `dossiers/foundations/notes/fable-energy-review.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-051 | Part 2, items 1-5 | Siting counted twice; productivity only from 2030; old data-center path; the builder's lines credited early; next year's peak | defect | done | MOD-energy 0.2.1 (54a4924), merged with the demand world in #595 |
| RF-052 | Part 2, "found in the results of record" | The results of record credit the public builder's lines from 2029-32, about a point of 2035 clean power and part of the $163B of standard payments | defect | owed, needs a booking | `DEC-2026-12-04-48`; booked with R07-R17 (`DEC-2026-12-04-27`) |
| RF-053 | Part 2, "found in the results of record" | The base engine adds about 100 GW of batteries in 2026 (about 20 GW is being built), raising costs and prices from the first year | defect | owed, needs a booking | Fix "when the engine is next rebuilt"; it moves the results of record the clean-power booking reads |
| RF-054 | Part 2, item 3 | Berkeley Lab's June 2026 data-center report is not in the library or the clean-power register | nit | owed, work item | A catalog entry and an evidence row (part "For the board", next) |
| RF-055 | Part 3, "regional interconnection reforms" | The "+10-35% throughput" figures have no source; needed before an interconnection lever | defect | owed, work item | Faster interconnection is a plan goal (`DEC-2026-12-04-47`); the sourcing is not scheduled |
| RF-056 | Part 3, "the versioning gap" | The energy model's results of record carry no version header | nit | owed, work item | `models/tools/energy/` (the model's next version) |
| RF-057 | Part 3, question 1; "Next" | Run the delivery model on the demand world's build path | defect | done | `DEC-2026-12-04-49`; #597, #598 |
| RF-058 | "Next" | Recount the 2026 build from EIA's December inventory (late February 2027) | nit | deferred on purpose | Dated: the test "build ceiling: 2026's ceiling…" in `models/tools/energy/test_energy.py` |
| RF-059 | Part 5; questions 1-3 | Plan on 73% with a 75% goal; the build ramp, early orders, training and interconnection as goals; fix the early line credit | design question | done | `DEC-2026-12-04-46`, `-47`, `-48` |

### Gemini outside review: `fair-financing/notes/outside-review-gemini-2026-11-30/`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-060 | README, finding 1 | The take-home VAT scales by GDP growth (1.70×), not income growth (1.41×) | defect | rejected | The lead checked it December 1: not a defect (1.70× is GDP from 2026, 1.41× GDP per household from 2029); two smaller count errors it led to were fixed (`notes/take-home-views.md` part 1) |
| RF-061 | README, finding 2 | Report Q1-Q4 beside all workers, with pass-through and transfer views | defect | done | `notes/take-home-views.md` parts 2-3 (#539-#542); A2, `DEC-2026-12-01-05` |
| RF-062 | README, finding 3 | The 200-250% FPL Medicaid/CHIP cliff (78.6% to 27.8% of Medicaid workers ahead) | defect | done | D3, `DEC-2026-12-01-08`; booked as settlement item S18 |
| RF-063 | README, finding 4 | Public-case framing: don't rely only on quintile averages | nit | deferred on purpose | Stage H (H8; #603 route, step 3) |
| RF-064 | Board, November 30 (reviewer nit) | The README's "of workers ahead" should read "of Medicaid workers ahead" | nit | done | README line 10 reads "of Medicaid workers ahead" |

### FY2029 coverage review: `fair-financing/notes/fy2029-coverage-review.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-065 | "What the current figures establish" | FY2029 books only the $5B advance; the first-year budget is incomplete and must say so where the whole budget is shown | defect | done | `notes/whole-federal-budget.md` line 9 ("First-year coverage is incomplete"); R22 bookings #529, #530, #532, #543 |
| RF-066 | "Bounded next work" | A first-year crosswalk: corrections, acceleration options, existing-program increases | defect | done | R22 (#524, #529, #532; memo G32, `DEC-2026-12-01-04`, booked as a placeholder) |
| RF-067 | "Bounded next work" | Verify the budget resolution and reconciliation instructions that make the 2028 slot usable, and the cross-Congress procedure | design question | owed, work item | Same item as Fable 1 part 2.3 above; `notes/fy2029-implementation.md` line 15 |
| RF-068 | "Evidence already present" | MOV-29's FY2029 cash and CAP-7S's FY2029 outlays are unpriced | defect | owed, needs a booking | `models/data/inputs/fiscal-fy2029.csv`; account mapping gap 3 |

### Account-mapping review: `fair-financing/notes/account-mapping-review.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-069 | Gap 1; question 1 | The accounts do not show the single plan gross (Medicare falling, the plan's account carrying the gross) | design question | owed, needs a booking | Decided as display only (`DEC-2026-12-01-25`), once the health booking exports the replaced amounts by account |
| RF-070 | Gap 2; question 2 | INC-1, INC-4 and HLT-1's premium credits are not split on CBO's convention | nit | owed, needs a booking | `DEC-2026-12-02-03` (FAM-1 and CLI-1 split in #562; the rest at their next booking) |
| RF-071 | Question 3 | Nonrefundable credits booked as outlays should be lower receipts | nit | owed, needs a booking | `DEC-2026-12-02-04`: at each one's next booking (HOU-2D and EDU-7 done in #562; LAB-5, AI-9 and the worker transition credit remain) |
| RF-072 | Gap 3 | Unpriced or unbooked: MOV-29 and CAP-7S FY2029 cash, the employer transitional contribution (HLT-7.18), SS-8, the caregiver credit, CLI-7C's contingent liability, HLT-1.03's provider taxes | defect | owed, needs a booking | R07-R17's unbooked list (`DEC-2026-12-04-27`) |
| RF-073 | Gap 4 | The models compute but do not save the matched gross-up, the education fund's grants by program, Moving America's packages and HLT-7's status-rule parts; saving them would place about $300B a year | nit | owed, work item | Model exports, no new judgment; not scheduled |
| RF-074 | Gap 5 | Multi-agency lines with no split (HLT-4's safety-net items, IMM-1's eligibility table, NSC-10, CLI-5, CLI-11, LAB-1, CAP-8 and others) | nit | deferred on purpose | Each owning dossier's next cost revision (the note's own rule; R24.3c sourced each reason) |
| RF-075 | Gap 7; question 4 | Paid leave's agency is an assumption | nit | done | `DEC-2026-12-01-26` (SSA); the note's two stale "assumption" mentions and its answered questions: draft #613, `claude/review-fixes-fair-financing-notes` |
| RF-076 | Gap 7 | AI-4 on the trade-adjustment account, the asylum-and-courts half split and HLT-2's upgrades on Part B are agency assumptions | nit | owed, work item | Confirm at each dossier's next edit; not scheduled |

### The board: `charter/PROGRESS.md` on main at 2af20d1 ("Owed", "Known gaps", "Next, in order" and the older notes under "In motion")

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-077 | Owed, item 1 | The next decision round: the line-worker goal and the merge-order rule | design question | done | `DEC-2026-12-05-03`, `-04` (#601) |
| RF-078 | Owed, item 4 | `dossiers/clean-power/6-cost.md` lines 43 and 167 describe the carbon fee's start before A3 (January 2031, `DEC-2026-12-02-05`) | nit | done | Done in #616, `claude/review-fixes-clean-power` |
| RF-079 | Owed, item 5 | A library source block for the TANF memo's sources (`dossiers/work/memos/tanf-participation-rates.md`) | nit | done | Done in #621, `claude/review-fixes-library` |
| RF-080 | Owed, item 6 | Fable 2b's small fix 10 (board trim) and the "value → missing" note | nit | owed, small | Board trim: #603; the note: draft #607, `claude/review-fixes-sessions-skill` |
| RF-081 | Next, in order (handoff), item 1 | R07-R17 as 2-3 debt packages carrying the decided but unbooked costs | design question | owed, needs a booking | `DEC-2026-12-04-27`; R07-R17 stage 1 worker (`session_01UQzgBswj3nBZHaZPFGygve`) |
| RF-082 | Next, in order (handoff), item 2 | Return to long-term care timing with Espen | design question | owed, needs Espen | `DEC-2026-12-04-50`, after everything else open |
| RF-083 | Next, in order (handoff), item 3 | The decision log split by month, the L1/L2/L3 table, ranges beside headlines, the public brief | design question | owed, work item | `DEC-2026-12-04-29`; #603 owed list |
| RF-084 | Next, in order, item 7 (R22) | Price existing-program FY2029 appropriations options after the CR, net of baseline and CR cash | defect | owed, needs a booking | G32 D is a placeholder "to be revisited with the R24 engine" (`DEC-2026-12-01-04`) |
| RF-085 | Next, in order, item 8 | Inherited small fixes: re-read the front-door claims and re-pin (`build_day.py --pin`), wire the day/docs tests | defect | deferred on purpose | Stage H, the front door rebuilt on the new figures (#603 route, step 3) |
| RF-086 | Next, in order, item 8 | Inherited small fixes: stale clean-power, financing, housing and care summaries; the immigration contribution-rate and income-share issue; agenda statuses; dynamic double-counting notes | nit | owed, work item | Too vague to fix as written; each needs a re-read against current files. Clean power's agenda levels: see the milestone rows below |
| RF-087 | Next, in order, item 9 | R03, the 2029-32 delivery calendar | design question | owed, work item | MOD-delivery's calendar (`fable-2a-workforce-design.md` stage 5) covers part; R03 itself is not on #603's route |
| RF-088 | Next, in order, item 10 | The 110.83% vs 110% gap and the Medicaid/CHIP cliff for R07-R17 | design question | done | Cliff: D3 (`DEC-2026-12-01-08`); the goal is now under 100% (`DEC-2026-12-03-01`), carried by R07-R17 |
| RF-089 | Next, in order, item 11 | R23, the gross-debt reconciliation | design question | owed, work item | Open; not on #603's route |
| RF-090 | Next, in order, item 13 | Bend the deficit lower by FY2040; a bounded option for G11 mark-to-market below billionaires | design question | owed, needs a booking | R07-R17 (`DEC-2026-12-04-27`) |
| RF-091 | Next, in order, item 14 | Refresh the outcomes ledger and the 2050s goals | design question | deferred on purpose | The stage-boundary review after R07-R17 and stage H (#603 route, step 4) |
| RF-092 | In motion, lead picture December 2 | Queued bookings: HLT-4's residency slots, LAB-1's category, restorations, OUT-05's lines, paid leave's label, the credit splits, a TANF memo | defect | done | #562 (`DEC-2026-12-01-18`, `-19`, `-27`, `-28`; `DEC-2026-12-02-01`, `-03`, `-04`); TANF memo #590 |
| RF-093 | In motion, handoff November 30 (R22) | The FY2031-32 paid-leave ramp: fiscal or calendar year | design question | done | `DEC-2026-12-01-12` (calendar year) |
| RF-094 | In motion, handoff November 30 (R22) | The corporate fiscal-year filers' share is unpriced | defect | owed, needs a booking | `notes/fy2029-receipt-timing.md`; R07-R17's unbooked list |
| RF-095 | In motion, handoff November 30 (R22) | CBO, JCT and Treasury first-year sources are not catalogued in `library/` | nit | owed, work item | Not scheduled |
| RF-096 | Known gaps (#561, #562) | The child-poverty model still charges leave and the carbon proxy in 2030 | defect | owed, work item | A rerun needs the CPS ASEC file |
| RF-097 | Known gaps (#561, #562) | The public story's two carbon claims are pinned to a published edition | nit | deferred on purpose | Stage H (the front door rebuilt; #603 route, step 3) |
| RF-098 | Known gaps (#561, #562) | TANF work-participation rates are for Espen | design question | done | `DEC-2026-12-04-51`, `DEC-2026-12-05-02` (option C) |
| RF-099 | Known gaps, immigration (#313) | The proposed shared-rule-3 note needs its first sentence changed (long-term care narrows too) | nit | done | Done in #612, `claude/review-fixes-immigration`: `dossiers/shared-rules.md` rule 3 and `dossiers/immigration/3-design.md` |
| RF-100 | Known gaps, secure floor (S4, #287) | SS-8's stock investment is booked at zero; its budget treatment needs CBO's and OMB's convention checked | design question | owed, needs a booking | Account mapping gap 3; R07-R17's unbooked list |
| RF-101 | Known gaps, secure floor | `tools/afa_floor.py`'s docstring should cite sec. 1(f)(6), not 1(f)(4) | nit | done | `dossiers/secure-floor/tools/afa_floor.py` line 28 cites 1(f)(6) |
| RF-102 | Known gaps, clean power | Parked technical notes: MOD-energy capabilities, a possible $20 compliance cap, HI-1 at 5.7%, CLI-10.03's state land authority | nit | deferred on purpose | The clean-power pause (`DEC-2026-11-16-04`: "booked, paused at L3, to reopen later") |
| RF-103 | Known gaps, budget model | A missing period after "HLT-3's slot" in HLT-7's ledger note | nit | deferred on purpose | `fair-financing/1-audit.md` item 23: "Cosmetic. Leave open." (`models/data/inputs/ledger-bills.csv`, tier 3) |
| RF-104 | Known gaps, budget model | "-0.00 points" on the dedicated-funds page | nit | deferred on purpose | `fair-financing/1-audit.md` item 23: "Cosmetic. Leave open." |
| RF-105 | Known gaps, housing (#193) | HOU-2D's credits booked as parts of HOU-1; the 135-to-100 screen; 11 legacy headline figures | nit | deferred on purpose | Housing fix step 7 (#193) defers each; the screen until the settlement rebuilds the screens (#312) |
| RF-106 | Known gaps, status lines | The secure floor's status line (after #330) and clean power's (after its memo answers) are out of date | nit | done | Both READMEs now carry them (#330, #339; `DEC-2026-11-13-06`, `-07`) |
| RF-107 | Known gaps, public pages | Two story claims (`q4`, `downside`) cite figures PR #45 changed; `public/site/index.html` pinned to an older commit | nit | deferred on purpose | Stage H (#603 route, step 3) |

### Milestone review: `dossiers/agenda/transportation/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-108 | line 56, F-1 | 25% offset (MR6) not in plan-wide totals though section 6 says it is | defect (blocker) | done | #208 (section 6, template); #209 booked MR6 on the general fund at JCT's 24.4% (README:3; `6-cost.md:72`); #213 |
| RF-109 | line 77, F-2 | Share of plan-wide margin not stated as a share | nit | done | #208, #213 (`6-cost.md` fiscal-rule table) |
| RF-110 | line 83, W-1 | Transit check compares tier with fare loss only; should be "Partly" | defect | done | #211; `7-validation.md:15` now "**Partly.**" with both comparisons |
| RF-111 | line 90, W-2 | "Hasn't gone up since 1993" tagged to entries that do not say it | nit | done | #210; new CRS entry `evidence.json:2195` |
| RF-112 | line 94, W-3 | Operating tier's NTD figures untagged | nit | done | #211 (commit names W-3) |
| RF-113 | line 105, M-1 | Paratransit riders missing from reach | defect | done | #211; `7-validation.md:47`; MOV-31.40 reports paratransit trips |
| RF-114 | line 111, M-2 | Tribal provisions absent from reach | nit | done | #211; `7-validation.md:48` |
| RF-115 | line 113, M-3 (and L-1, :157) | Intrastate heavy trucks file no IFTA return | defect | done | #211; `5-delivery.md:40`; `4-specification.md:206` |
| RF-116 | line 130, O-2 (= E-4, :197) | Fairness test "is run" stated as done | nit | done | #210 |
| RF-117 | line 134, O-4 | 2028 transfer has no range or scoring note | defect | done | #211; `6-cost.md:21`, `:34`, `:126` (up to about $131B, scores at little or nothing) |
| RF-118 | line 143, A-1 | Flat annual fee as clean-vehicle charge fallback | design question | done | #211; `8-change-our-minds.md:14` |
| RF-119 | line 162, C-1 | README status line contradicts itself; care source range | nit | done | #211, `3ec39a84`; README:3, :27 |
| RF-120 | line 164, C-2 | Section 3 reads as a batch to send | nit | done | #211; "Decided" lines at `3-design.md:93`, `:103`, `:114` |
| RF-121 | line 166, C-3 | Stale "FY2029-31 or FY2030-34" cross-reference at `4-specification.md:268` | nit | done | #211 removed it from section 4 |
| RF-122 | line 166, C-3 (residue) | Same stale sentence survives in `provisions.json` (MOV-31.90's parameters) | nit | done | Done in #618, `claude/review-fixes-transportation` Evidence: `provisions.json:2242` |
| RF-123 | line 168, C-4 | Memo 4's 0.223% is the all-in peak | nit | done | #211; `memos/4-transit-operating-help.md:45` ("all-in ... against 0.208% all-in") |
| RF-124 | line 170, C-5 | Standalone privacy bill with no provision | nit | done | #211 (commit names C-5) |
| RF-125 | line 181, E-1 | General-fund draw stated without offset | defect (blocker) | done | #210, #213 |
| RF-126 | line 186, E-2 | Household cost stops at 2036; "37 cents" | defect (blocker) | done | #210; `7-validation.md:38`; `9-public-case.md:32`, `:58`, `:98` (EV-MOV-229) |
| RF-127 | line 192, E-3 | "Most of the money goes to roads" | defect (blocker) | done | #210; phrase gone from `9-public-case.md` |
| RF-128 | line 199, E-5 | Source table incomplete | nit | done | #210; `9-public-case.md:97-98` |
| RF-129 | line 201, E-6 | 1993 claim (= W-2) | nit | done | #210 |

### Milestone review: `dossiers/immigration/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-130 | line 100, B-1 | No protection from removal between signature and filing | defect (blocker) | done | #305; IMM-1.10 (`4-specification.md:63`, `:209`) |
| RF-131 | line 113, M-1 | Inadmissibility grounds, reinstatement and final orders not waived | defect (blocker) | done | #305 (IMM-1.08 on S. 744's list; EV-IMM-647 to 659); #310 re-check |
| RF-132 | line 129, M-2 | People removed or driven out in 2025-28 | design question | done | Espen: route from abroad, IMM-1.15 (#307; `DEC-2026-11-12-17` to `-19`) |
| RF-133 | line 131, M-3 | Detained filers, asylum election, territories, border tribes | nit | done | #305; `4-specification.md:63`, `:210`, `:211` |
| RF-134 | line 139, O-1 | Health coverage at $3,000-5,000 a person has no basis | defect | done | Superseded by Espen's memo 6 amendment (#305); priced on care's path, two-thirds factor (#339); `6-cost.md:51`, `:166` |
| RF-135 | line 145, O-2 | Case management at 100,000 unlabeled | nit | done | #305; `6-cost.md:53` (150,000), `:170` (100,000-250,000) |
| RF-136 | line 152, O-3 | Children's counsel counts only new cases | defect | done | #305; `6-cost.md:54` |
| RF-137 | line 158, O-4 | USCIS's six-month target not funded through the backlog | defect | done | #305; `6-cost.md:55` |
| RF-138 | line 164, A-1 | Term-limited judge increment | design question | done | #305; `6-cost.md:56` (alternative, about $5.5B saving) |
| RF-139 | line 181, F-1 | E-Verify revenue folded into a spending row | nit | done | #305; booked apart (IMM-EV), #310 |
| RF-140 | line 186, F-2 | CRT-5 re-score must drop counsel too | nit | done | #305; `6-cost.md:93-94`, `:157` |
| RF-141 | line 198, F-3 | Coverage counted once; booking condition | nit | done | #305, #310; `6-cost.md:101` ("confirmed at the milestone review") |
| RF-142 | line 205, F-4 (bullets 1-6) | Stale prose figures; IMM range; `7512852` | nit | done | #305; none of the stale strings remain in `6-cost.md` |
| RF-143 | line 212, F-4 (last bullet) | E-Verify start-date sensitivity is not a tool run: run it or label it judgment | nit | done | Done in #612, `claude/review-fixes-immigration` Evidence: `6-cost.md:173` unchanged since `becdd1de` (before the review); no start-date sensitivity in `models/tools/immigration/` |
| RF-144 | line 216, W-1 | Three judgment lines need an independent check | nit | done | In-file "Resolved" (`:223`); #328 (EV-IMM-660 to 663) |
| RF-145 | line 227, W-3 | Spot-check EV-IMM-608, 610-621 | nit | done | In-file "Resolved" (`:229`); #328 |
| RF-146 | line 248, L-1 | Work-history test lacks records-first rule | defect | done | #305; burden row `4-specification.md:246` |
| RF-147 | line 250, L-2 | Registered status renews every five years | design question | done | #305; `4-specification.md:248` (no renewal, valid to ten years) |
| RF-148 | line 252, L-3 | Absence rule and five-year wait missing from burden table | nit | done | #305; `4-specification.md:247`, `:249` |
| RF-149 | line 258, L-4 | Condition (e)'s benchmark; GAO audit reads as a gate | nit | done | #305 |
| RF-150 | line 266, E-1 | Debate-year arrivals can register | defect | done | Espen kept the cutoff (#307); sections 7-9 say so (#305) |
| RF-151 | line 272, E-2 | Social Security's E-Verify loss omitted | nit | done | In-file "Resolved" (`:274`) |
| RF-152 | line 276, E-3 | "could", GAO 99% scope, "or an emergency", detention, judges | nit | done | #305; `9-public-case.md:31`, `:37`, `:38`, `:57`, `:86` |
| RF-153 | line 285, C-1 | IMM-2.08 and IMM-4.03 name their cutoffs | defect | done | #305 |
| RF-154 | line 289, C-2 | Stale "at least a year" E-Verify text; IMM-1.01 status string | nit | done | #305; `3-design.md:58`, `4-specification.md:136` marked amended; IMM-1.01 status cites `-12` |
| RF-155 | line 290, C-3 | Court plan expected to shift | nit | done | #305 (sections 7-8) |
| RF-156 | line 291, C-4 (memo 4, timeline order, child-ID line) | Other stale lines | nit | done | #305; `memos/4-asylum-courts.md:57` annotated |
| RF-157 | line 296, C-4 (residue a) | IMM-3.08's garbled parenthesis fixed in sections 4 and 7 but not in `provisions.json` | nit | done | Done in #612, `claude/review-fixes-immigration` Evidence: `provisions.json:1396` |
| RF-158 | line 294, C-4 (residue b) | "Pending Espen" for the $6B reserve left without the point 9 note | nit | done | Done in #612, `claude/review-fixes-immigration` Evidence: `README.md:18`; `legacy-research.md:34` (README:111 is annotated; `1-problem.md:325` is annotated) |
| RF-159 | line 297, C-5 | Broken `supports` paths; 22 uncited entries | nit | done | In-file "Resolved" (`:299`) |
| RF-160 | line 300, C-6 | Immigration test outside CI | nit | done | `.github/scripts/run-checks.sh:115` (added in #310, `6105a567`) |
| RF-161 | line 301, C-7 | Section status lines | nit | done | #305; README:3 |

### Milestone review: `dossiers/work/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-162 | line 54, O-1 | UI benefit line not derived from LAB-11.01 | defect (blocker) | done | #441 (about $42B a year, range $25-66B); Espen A, `DEC-2026-11-18-23` |
| RF-163 | line 60, O-2 | Wage insurance figure vs its derivation; discharges | defect | done | #441 (`6-cost.md:70`) |
| RF-164 | line 66, O-3 | 2031 date rests on an unevidenced $20-40M-a-state systems grant; offer phased alternative | design question | owed, work item | The phased fallback is now decided (`DEC-2026-12-04-18`: the eight changes spread over 2031-33; `-43`: the conformity grant paid first); the systems grant's size still has no register entry. Evidence: Not in any fix PR. `5-delivery.md:67` unchanged ("judgment: 53 jurisdictions at about $20-40 million each"); no modernization cost in the register Fix: `dossiers/work/5-delivery.md:67`: after "Without it, the 2031 date rests on systems many states cannot change in 18 months." add " No state's modernization cost is in the register yet (milestone review O-3), so the grant's size is unconfirmed; if it falls short, the fallback is to phase: the benefit standards in 2031, wage insurance and the new hours and occupation fields later." Then a register entry for one or two state UI modernization costs |
| RF-165 | line 68, O-4 | TAA's 11% used as a take-up benchmark | nit | done | #441 |
| RF-166 | line 70, O-5 | AmeriCorps grantees' match | defect | done | #441 (45 CFR 2521.60; LAB-9.01 working choice) |
| RF-167 | line 72, O-6 | Credit size on unsourced wage-cost inputs | — | done | Went to Espen as W7; `DEC-2026-11-18-22` |
| RF-168 | line 76, M-1 | Puerto Rico's floor unanalyzed | defect (blocker) | done | #443 (`tools/territory_bite.py`); Espen `DEC-2026-11-18-24` |
| RF-169 | line 81, M-2 | 12-quarter tenure test | defect | done | #445 (LAB-18.01) |
| RF-170 | line 83, M-3 | Farmworkers and domestic workers outside the labor act | design question | done | `DEC-2026-11-18-10` then `-25` (memo 11 C), `-31` |
| RF-171 | line 87, M-5 | LAB-11.10's authorities as statute text; register entry | nit | done | #445; #446 (EV-WRK-713) |
| RF-172 | line 91, A-1 | Apprenticeship pays for the 55% who would start anyway: state the trade-off in one line | nit | done | Done in #620, `claude/review-fixes-work` Evidence: Not in any fix PR; `6-cost.md:74` states the 55% but not the trade-off |
| RF-173 | line 95, A-3 | Phase the 75% in | design question | done | Priced in #441 (`--ui-options`); Espen chose A, `DEC-2026-11-18-23` |
| RF-174 | line 99, W-1 | Circular corroboration EV-WRK-051/063 | defect | done | #446 |
| RF-175 | line 101, W-2 | County bite claims | nit | done | #443 |
| RF-176 | line 103, W-3 | Single uncorroborated studies stated as fact | nit | done | #446, #448 |
| RF-177 | line 105, W-4 | 600,000 target's basis | nit | done | #446 |
| RF-178 | line 107, W-5 (bullets 1-6) | Smaller evidence items | nit | done | #446 |
| RF-179 | line 114, W-5 (last bullet) | Spot-check EV-WRK-168, 189, 350, 396, 407, 409, 029, 032, 435, 450 against originals | nit | owed, work item | A spot-check of ten entries against their originals, some licensed. Evidence: #446 only listed it as evidence still needed: `7-validation.md:262` Fix: Check those ten rows against their originals, record each entry's `checked` date and context, then delete the bullet at `dossiers/work/7-validation.md:262` |
| RF-180 | line 116, W-6 | LAB-4B misdescribed | nit | done | #446 (memo 1 status line) |
| RF-181 | line 118, W-7 | Legacy items dropped without reason | nit | done | #446 (`restatement-log.md`; the 18-26 age band flagged as a question at `restatement-log.md:13`, `:44`) |
| RF-182 | line 126, L-1 | Credit's burden understated | nit | done | #445 |
| RF-183 | line 128, L-2 | WIOA share is a quota | nit | done | #445 |
| RF-184 | line 130, L-3 | IG certification on the service gate | nit | done | #445 (dropped) |
| RF-185 | line 138, F-2 | LAB-5.01 make-whole clause | defect | done | #445 |
| RF-186 | line 140, F-3 | Arithmetic and rounding | nit | done | #441 |
| RF-187 | line 142, F-4 | Section 4 quotes old totals | nit | done | #441 |
| RF-188 | line 144, F-5 | Money questions | — | done | `DEC-2026-11-18-22`, `-23` |
| RF-189 | line 150, E-1 | Single parent's range | nit | done | #448 (`ce82a080`) |
| RF-190 | line 152, E-2 | Conditions dropped in section 9 | nit | done | #448 |
| RF-191 | line 161, E-3 | Source table and counts | nit | done | #448 |
| RF-192 | line 163, E-4 | "Five steps" | nit | done | #448 |
| RF-193 | line 167, C-1 | 14(c) renewal bar contradicts the phase-out | defect (blocker) | done | #445 |
| RF-194 | line 169, C-2 | Five vs six steps | nit | done | #445, #446, #448 |
| RF-195 | line 171, C-3 | LAB-5.01 status | nit | done | #445, #446 |
| RF-196 | line 173, C-4 | Commission's slower step | nit | done | #445 |
| RF-197 | line 175, C-5 | Service "by 2034" in dossier files | nit | done | #446 (`3-design.md`, memo 9, section 8) |
| RF-198 | line 177, C-6 (dossier items) | LAB-3B, README counts, "proposed LAB-11", points 9/12, PR refs | nit | done | #446, #448; `memos/README.md:13` now "(legacy option; no agenda row yet)" |
| RF-199 | line 183, C-6 (agenda notes, "for the lead") | LAB-9 note still "by 2034"; LAB-18 note silent on 18.03/18.08; no LAB-3B row; COM-4, AI-4 notes empty | nit | done | Done in #617, `claude/review-fixes-agenda` (LAB-9, LAB-18, COM-4, AI-4; the LAB-3B row is left absent, as the memo index says "no agenda row yet"). Evidence: `agenda/agenda.csv:394` (LAB-9 "memo 9 C at about 200,000 positions by 2034"), `:407` (LAB-18), `:128` (COM-4, empty note), `:9` (AI-4, empty note); no `LAB-3B` row. #446 handed these to the lead; not applied |
| RF-200 | (noticed beside C-6; not a review finding) | Work's agenda rows were never moved to L3 although the board says "L3 at #448" and the README says the re-check passed | nit | owed, work item | The lead confirms which rows passed the L3 re-check before they move (the same holds for democratic renewal and clean power). Evidence: `agenda/agenda.csv`: work rows are 18 L2 decided, 10 L2 alternative, 3 L1 option; `charter/PROGRESS.md:186`; work README:3 Fix: Move the decided work rows that passed the re-check (LAB-1 to LAB-13, LAB-15, LAB-16, LAB-18 and their decided options) from L2 to L3 with a note "milestone review #439, L3 re-check #448/#453", as care's #229 and #263 did. **Unsure**: confirm with the lead which rows passed |

### Milestone review: `dossiers/home/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-201 | line 44, W-1 (= E-5, :311) | Section 9 states judgment figures as fact | defect (blocker) | done | #189 ("on our estimate" with ranges) |
| RF-202 | line 59, W-2 | Emergency fund's $3,500 a household untested against the 2021 program's about $8,700 | defect | done | Done in #619, `claude/review-fixes-housing` (`6-cost.md`, `7-validation.md`; the public case already says "if households need more each, it reaches fewer"). Evidence: Not in any fix PR. `6-cost.md:159` still "$5 billion serves roughly 1.4 million households a year" with no comparison; EV-HOU-150 holds the 5.35 million (`evidence.json:4285`, `:4295`) |
| RF-203 | line 65, W-3 | OMB Section 502 rate untagged | nit | done | #191 (EV-HOU-820; CBO cross-check noted as not done) |
| RF-204 | line 70, W-4 (letters, USICH) | Grades that don't match the evidence | nit | done | #191 (EV-HOU-779, 780, 344 to C) |
| RF-205 | line 73, W-4 (EV-HOU-552, 679) | HUD/FHA model output graded A | nit | owed, small | Not drafted: the regrade is a judgment (EV-HOU-552 is mostly data; splitting the entry may fit better). Evidence: #191: "Also left alone: EV-HOU-552 and -679". Still `"grade": "A"` Fix: `dossiers/home/evidence.json:14936` (EV-HOU-552) and `:12661` (EV-HOU-679): `"grade": "A"` → `"grade": "C"`, and add to each context: "Model output of the second Trump administration's FHA actuarial review (analysis, not data); no independent check yet." **Unsure** for 552: its statement is mostly data (loan counts); the review objects to the 4.42% stress-test result. Splitting the entry is the alternative |
| RF-206 | line 76, W-5 | Section 7's voucher-cost "holds" compares section 6 with its own source | nit | done | Done in #619, `claude/review-fixes-housing` (labels the comparison; bringing CBO forward on a rent index needs an index entry). Evidence: `7-validation.md:14` unchanged since `1960d1ca` (before the review); the table row at `:33` calls CBO's figure "superseded" without bringing it forward |
| RF-207 | line 81, W-6 | Two messages say more than their sources | nit | done | #189 |
| RF-208 | line 85, W-7 (D/E entries for lease-up 90%, take-up 85%, spend-out rates, $200B FHA loans) | Untagged material judgments | nit | owed, work item | Four grade-D register entries for the dossier's own inputs. Evidence: #191 added EV-HOU-821, 822 only and said the rest "needs the lead"; #312 found the checker does accept D entries with a catalog anchor, and the board then dropped the item (`e8a6c115`). No entries for these four inputs exist (`evidence.json` D/E entries: 821, 822 only) Fix: Add grade D entries anchored in SRC-0022 (the legacy housing domain file) or `6-cost.md`'s own table for: lease-up 90% (`6-cost.md:34`), take-up 85%, the spend-out rates, and the about $200B a year of FHA purchase loans (`6-cost.md` FHA row); cite them where `6-cost.md` uses each. **Unsure** whether the catalog can anchor the dossier's own table |
| RF-209 | line 93, W-7 ("2% paid twice") | GAO figure cited to EV-HOU-150 | nit | done | Sentence no longer in `6-cost.md` |
| RF-210 | line 93, W-7 (0.2-0.5 vs 0.3-0.7 million) | Net new homes from the capital: two ranges | nit | done | Done in #619, `claude/review-fixes-housing` (`7-validation.md` follows section 4's 0.3-0.7 million). Evidence: `7-validation.md:91` "perhaps 0.2-0.5 million"; `4-specification.md:485` "about 0.3-0.7 million, toward the low end" |
| RF-211 | line 104, M-1 | People leaving prison or jail; screening | defect | done | #186 (HOU-4.03, HOU-4.01); Espen `DEC-2026-11-10-04` |
| RF-212 | line 109, M-2 | Foster youth | defect | done | #186 |
| RF-213 | line 114, M-3 | Single adults and older renters | design question | done | Espen `DEC-2026-11-10-03` (section 7 question 7) |
| RF-214 | line 119, M-4 | Tribal trust land: USDA channel unresearched, "before L3 for HOU-14.02" | defect | owed, small | A board line under "Housing, deferred" (the lead's; see "For the board"); the research is a later housing step. Evidence: `4-specification.md:946` still "not yet researched"; HOU-14 is L3 (`agenda.csv`); not on the board's "Housing, deferred" list (`PROGRESS.md:218-221`) Fix: `charter/PROGRESS.md`, under "Housing, deferred" (after `:221`), add: "- HOU-14.02 on tribal trust land: Section 502 and USDA's Native American relending pilot are not yet researched (`dossiers/home/4-specification.md:946`; milestone review M-4)." The research itself is a later housing step |
| RF-215 | line 124, M-5 | Immigrant eligibility for owner and buyer programs | defect | done | #186; #191 (HOU-12.01 working assumption) |
| RF-216 | line 129, M-6 | Disabled owners covered; older disabled renters | — | done | Owners: pass. Older renters: Espen `DEC-2026-11-10-03` item 3 (stage 3 at every age, #185) |
| RF-217 | line 135, O-1 | Stage 2's count with stage 1 uncapped | defect (blocker) | done | #185 |
| RF-218 | line 141, O-2 | 90% lease-up vs 67% | — | done | No design fix asked; the public range fixed under E-2 (#189) |
| RF-219 | line 147, O-3 | FY2041 pass fragile | defect (blocker) | done | #185 (named risks), #189 |
| RF-220 | line 157, O-4 | Down payment help average | defect | done | #185; cap per `DEC-2026-11-10-03` |
| RF-221 | line 165, O-5 | Staffing and build pace | defect | done | #185 (section 5 part 2.10; slower capital reading) |
| RF-222 | line 174, O-6 | Budget model hasn't run the plan | defect (blocker) | done | In-file "Done" (`:177`); #193 |
| RF-223 | line 179, O-7 | Price watch has no number; FHA cut permanent | design question | done | FHA cut to 2039: `DEC-2026-11-10-03`. Price trigger: `8-change-our-minds.md:182` gives "by more than the help's average amount as a share of price" (present since `d1ca40b1`, before the review, which cited only section 4). **Unsure** whether the review wanted a harder number |
| RF-224 | line 187, A-1 | Rural credit boost duplicates state power | design question | done | Espen option a, `DEC-2026-11-10-03` |
| RF-225 | line 193, A-2 | Flat cap on down payment help | design question | done | `DEC-2026-11-10-03` ($25,000/$30,000, FHA limit) |
| RF-226 | line 197, A-3 | Time-limit the FHA cut | design question | done | `DEC-2026-11-10-03` (through 2039) |
| RF-227 | line 201, A-4 | Search help: fund the proven core first until research lands | design question | owed, needs Espen | Not decided anywhere; HOU-4.07 stays L2 with design research owed (`4-specification.md:211`; `6-cost.md:40`, "pending the design research") Fix: Fork: fund search help in full at about $2,000 an award now, or fund only the evidence-backed core (pre-inspection, deposits and fees, Seattle/King County counseling) until the design research lands |
| RF-228 | line 224, L-1 | Post-award checks: what happens on failure | defect | done | #186 (HOU-4D.01 item 8) |
| RF-229 | line 229, L-2 | State shares as quotas | design question | done | `DEC-2026-11-10-03` item 1 |
| RF-230 | line 231, L-3 | Landlord loans' rent term: section 8 should watch take-up, and drop to no pass-through if loans go unused | nit | done | Done in #619, `claude/review-fixes-housing` (`8-change-our-minds.md`). Evidence: `8-change-our-minds.md:190-200` watches landlord-loan rents (`:197`) but not take-up |
| RF-231 | line 236, L-4 | Tight-market test: lease-up alone would be simpler | design question | owed, needs Espen | May not be worth asking: the review called the two-measure test "acceptable". Evidence: Not addressed; review called it "acceptable". **Unsure** this needs Espen at all Fix: Fork: keep HOU-4.04's two measures (vacancy ≤4% for two years, or lease-up under 50% in 180 days), or use the lease-up test alone, which works in nonmetro counties too |
| RF-232 | line 244, C-1 | Section 3 doesn't record decisions | nit | done | #184 |
| RF-233 | line 250, C-2 | More open items than the board names | defect | done | #184-#189; `DEC-2026-11-10-03` to `-06` |
| RF-234 | line 256, C-3 | Stale README headlines | nit | done | #184, #194 |
| RF-235 | line 262, C-4 | Stale figures in sections 4-8 | nit | done | #184 |
| RF-236 | line 275, C-5 | "Proposed" for decided items | nit | done | #184 |
| RF-237 | line 288, C-6 | `road-funding.md:37`; HOU-10 note; 79 vs 90 | nit | done | #184, #185; `6-cost.md:11` explains the two FY2040 figures |
| RF-238 | line 298, E-1 | Gap not "mostly" three items | defect (blocker) | done | #189 |
| RF-239 | line 303, E-2 | 2.7 million alone | defect (blocker) | done | #189 |
| RF-240 | line 307, E-3 | FY2041 pass without conditions | defect (blocker) | done | #189 |
| RF-241 | line 309, E-4 | $0.77 vs $0.78 trillion | nit | done | #189 |
| RF-242 | line 313, E-6 | OECD allowance comparison | nit | done | #189 |
| RF-243 | line 322, -353 For Espen 1-5 | Questions | design question | done | `DEC-2026-11-10-03` to `-06` |

### Milestone review: `dossiers/care/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-244 | line 68, F-1 | States' payment: three mechanisms, legal obstacle | defect (blocker) | done | #226 (one mechanism, clawback model; EV-CAR-351 to 355) |
| RF-245 | line 86, F-2 | Fiscal years counted as calendar years | defect | done | #226, #227 |
| RF-246 | line 96, F-3 | Exclusion revenue assumes full pass-through | nit | done | #226 (labeled CBO convention; half pass-through row) |
| RF-247 | line 109, F-4 | Booking proposal points 1-5 | defect | done | #226 (items 3, 5), #230 (items 1, 2, 4) |
| RF-248 | line 123, M-1 | Territories | defect (blocker) | done | #226 (HLT-7.28) |
| RF-249 | line 132, M-2 | Duals, state employers, multiemployer, retirees, incarcerated | nit | done | #226 ("Where particular groups fall") |
| RF-250 | line 143, O-1 | Wave 1 readiness report's date; second fallback | defect | done | #227 (nine months after enactment), #228 |
| RF-251 | line 155, O-2 | Hospital revenue | — | done | Bounded; the two notes done in #228 (Medicare patients in the hospital answer) |
| RF-252 | line 162, A-1 | Medicare at 60 in burden table | nit | done | #227 |
| RF-253 | line 163, A-2 | CBO disability-wait estimate | nit | done | #227 (EV-CAR-370) |
| RF-254 | line 167, W-1 | EV-CAR-340, 342 checked | — | done | Pass; caveat dropped in #227 |
| RF-255 | line 169, W-2 | NFIB and commerce power unregistered | nit | done | #226, #227 (EV-CAR-351, 352, 363, 364) |
| RF-256 | line 177, W-3 | Check EV-CAR-338, 343, 344 | nit | done | #227 |
| RF-257 | line 179, W-4 | Scope of ending Hyde | design question | done | #227; Helms decided `DEC-2026-11-11-01`; RTS-2 at L3 |
| RF-258 | line 190, E-1 | Size of new taxes missing | defect (blocker) | done | #228 |
| RF-259 | line 199, E-2 | Smaller section 9 points | nit | done | #228 |
| RF-260 | line 222, C-1 | Section 3 not up to date | nit | done | #227 |
| RF-261 | line 231, C-2 | README stale | nit | done | #227 |
| RF-262 | line 235, C-3 | Memo record | nit | done | #227 (`memos/README.md`) |
| RF-263 | line 239, C-4 | Provision labels | nit | done | #226, #227 |
| RF-264 | line 242, C-5 | EV-CAR-334 uncited | nit | done | #227 |
| RF-265 | line 243, C-6 | $569 vs $570B | nit | done | #226 |
| RF-266 | line 244, C-7 | HLT-7.15 decided | nit | done | #225, #226 |

### Milestone review: `dossiers/care/review-milestone-bcd.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-267 | line 83, B-1 | Asset test on room and board against memo 8 C | defect (blocker) | done | #261; priced $14B / $3.5B, booked #265 |
| RF-268 | line 102, F-1 | Three obligations on one offset instrument | defect | done | #261 (offset base named, joint-failure row about $650B, "supersedes" HLT-7.17's clause) |
| RF-269 | line 116, F-2 | Dependent care credit's fall not counted | nit | done | #261; secure floor INC-4.01 net of both guarantees (`secure-floor/4-specification.md:70`) |
| RF-270 | line 118, F-3 | Booking list additions | defect | done | #265 (room and board, M-1, M-2 booked; joint risk note; key `ltc_universal`) |
| RF-271 | line 131, M-1 | Territories | defect (blocker) | done | #261 |
| RF-272 | line 142, M-2 | School-age CCDF children | defect (blocker) | done | #261 (FAM-2.04; EV-CAR-700) |
| RF-273 | line 152, M-3 | Veterans, foster care, home health, custody | nit | done | #261 |
| RF-274 | line 160, O-1 | Child care readiness count | nit | done | #262 |
| RF-275 | line 167, O-2 | Mixed-payer providers | nit | done | #261 |
| RF-276 | line 177, A-1 | B-1's cost in the record | nit | done | #261 |
| RF-277 | line 178, A-2 | Pre-K early-adopter line | nit | done | #261 |
| RF-278 | line 182, W-1 | EV-CAR-447 corroboration | nit | done | #262 (EV-CAR-703) |
| RF-279 | line 194, E-1 | Spend-down promise | defect (blocker) | done | #261 |
| RF-280 | line 196, E-2 | Smaller section 9 points | nit | done | #262 |
| RF-281 | line 213, -215 Design lens | Copay's marginal rate; second test; B-1 | nit | done | #262 |
| RF-282 | line 219, C-1 | Memo status lines | nit | done | #262 |
| RF-283 | line 220, C-2 | `decisions` arrays | nit | done | #261 |
| RF-284 | line 221, C-3 | Pre-K share wording | nit | done | #261 |
| RF-285 | line 222, C-4 | Two $4,243B figures | nit | done | #261 |
| RF-286 | line 223, C-5 | Calendar figures labeled fiscal | nit | done | #262 (dossier), #263 (board) |
| RF-287 | line 224, C-6 | Declining states on two bases | nit | done | #261 |
| RF-288 | line 225, C-7 | README agenda list | nit | done | #262 |
| RF-289 | line 226, C-8 | HLT-7.17 "superseded" | nit | done | #261 |
| RF-290 | line 228, -236 Seams | Secure floor and education seams | nit | done | Secure floor side: `secure-floor/3-design.md:190`, `4-specification.md:70`, `review-milestone.md:135`, `:200` |

### Milestone review: `dossiers/care/review-part-b-evidence.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-291 | line 114, Error 1 | Memo 8: "Germany works the same way" | defect | done | In-file `:5`; #244 |
| RF-292 | line 115, Error 2 | Memo 7 threshold source; "today's users keep eligibility"; House bill line | defect | done | In-file `:5`; #244 (hold-harmless) |
| RF-293 | line 119, Error 3 | Memo 6 B's cost low against Urban | defect | done | In-file `:5`; #244 (repriced about $400B in 2035, range $250-750B) |
| RF-294 | line 120, Error 4 | "44 states pay" | nit | done | In-file `:5`; #244 |
| RF-295 | line 121, Error 5 | WA Cares vote unsourced | nit | done | #244 (EV-CAR-459) |
| RF-296 | line 122, Error 6 | Tenancy supports as S. 1506's list | nit | done | #244 |
| RF-297 | line 123, Error 7 | PACE "it works" | nit | done | #244 |
| RF-298 | line 217, Memo 6 | Re-price with Urban as high check | defect | done | #244 (with CBO 2020, EV-CAR-452, 453) |
| RF-299 | line 218, Memo 7 part 1 | Hold-harmless | defect | done | #244; decided `DEC-2026-11-11-02` |
| RF-300 | line 219, Memo 8 C | Replace the German comparison | nit | done | #244 (EV-CAR-457, 458) |
| RF-301 | line 220, Memo 9 | Offer A-lighter | design question | done | #244 (option E recommended); decided `DEC-2026-11-11-02` |
| RF-302 | line 221, Point 1 | Bridge condition on access-rule measures | design question | done | #244 |
| RF-303 | line 222, Point 4 | Bipartisan $10,000/$20,000 limits | design question | done | #244 |
| RF-304 | line 225 | Evidence: CBO Dec 2020 | nit | done | EV-CAR-452, 453 |
| RF-305 | line 226 | Evidence: Japan 2005 | nit | done | EV-CAR-457, 458 |
| RF-306 | line 227 | Evidence: Netherlands 2015 reform | nit | owed, work item | A register entry from a primary or OECD source. Evidence: No Netherlands 2015 entry in `dossiers/care/evidence.json` Fix: Add one register entry for the Netherlands' 2015 long-term care reform from a primary or OECD source, cited in `2b-what-works-home-care.md`'s international rows. Books nothing |
| RF-307 | line 228 | Evidence: WA Cares 2024 vote | nit | done | EV-CAR-459 |
| RF-308 | line 229 | Evidence: OIG personal-care fraud | nit | done | EV-CAR-463 |
| RF-309 | line 230 | Evidence: count of self-directed participants who hire relatives | nit | owed, work item | A national count, or a note that none exists. Evidence: Only EV-CAR-488 (Cash and Counseling states, which predates the audit); no national count Fix: Add a national count (for example from a self-direction survey) to the register, or record in `2b-what-works-home-care.md`'s "Evidence still needed" that none exists. Books nothing |
| RF-310 | line 231 | Evidence: independent check of Cash and Counseling caregiver findings | nit | owed, work item | A non-evaluator source, or mark EV-CAR-487 single-source. Evidence: EV-CAR-487 still rests on the evaluators alone Fix: Add one non-evaluator source corroborating EV-CAR-487, or mark it single-source in its context. Books nothing |
| RF-311 | line 243 | Evidence still needed: Urban option 1 tables at full detail | nit | done | #244 rebuilt memo 6's cost on Urban and CBO benchmarks; **unsure** whether full tables were read |
| RF-312 | line 233 | -239 Claims to soften (6) | nit | done | In-file `:5`; #244 |
| RF-313 | line 191, -210 §5 Proposed name | Rename part B | nit | done | #244 (part B files, README, memo index); `charter/PLAN.md:48`, `1-problem.md:62`, HLT-9's agenda title now use it |

### Milestone review: `dossiers/clean-power/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-314 | line 70, B-1 | First dividend has no rail on the date; collection | defect (blocker) | done | #346 (EIP machinery, six-month rule, quarterly estimates); dates later moved by `DEC-2026-12-02-05`, `DEC-2026-12-04-32` (`9f0356df`) |
| RF-315 | line 85, B-2 | Money and terms on different bills | defect (blocker) | done | #346 |
| RF-316 | line 100, B-3 | Contractors' records; WARN threshold | nit | done | #346 |
| RF-317 | line 106, O-1 | 100%-by-2040 payments uncounted, no destination | defect (blocker) | done | #346; re-reviewed #349-#351; destination later changed by Espen (`DEC-2026-11-13-14`, then `DEC-2026-11-14-02`: general-fund receipts, #372) |
| RF-318 | line 127, O-2 | Automatic LIHEAP: pot or entitlement; FY2031 | nit | done | #346 (fixed pot, prorated; FY2031; labeled) |
| RF-319 | line 140, O-3 | Gas fleet wind-down | nit | done | #346 |
| RF-320 | line 142, O-4 (and L-1, :249) | Clean-heat schedule | design question | done | #346 (separate schedules, emergency rule) |
| RF-321 | line 148, O-5 | Receipts above the threshold | nit | done | #346 |
| RF-322 | line 152, M-1 | FDPIR; tribal tax base; front doors | defect | done | #346; Espen `DEC-2026-11-13-11` |
| RF-323 | line 157, M-2 | Non-contiguous plants; regional note | nit | done | #346 |
| RF-324 | line 173, A-1 | Dividend via EIP machinery | design question | done | #346 |
| RF-325 | line 175, A-2 | DOE Transmission Facilitation Program | design question | done | Part 3; Espen `DEC-2026-11-13-10` |
| RF-326 | line 200, F-1 | Plan-wide gap out of date; hard-coded | nit | done | #346; `tools/clean_power_path.py:185` reads it |
| RF-327 | line 210, F-2 | Transition share $33B | nit | done | #346 |
| RF-328 | line 212, F-3 | Items not counted | nit | done | #346 |
| RF-329 | line 218, F-4 | Booking additions | defect | done | #359, #372 |
| RF-330 | line 227, W-1 | Unlabeled tool inputs | nit | done | #346 |
| RF-331 | line 232, W-2 | Uncited entries | nit | done | #346 (19 removed) |
| RF-332 | line 234, W-3 | "Often cost less" | nit | done | `9-public-case.md:31` |
| RF-333 | line 250, L-2 | Burden rows | nit | done | #346 |
| RF-334 | line 257, E-1 | Claims to correct | defect | done | #346 |
| RF-335 | line 262, E-2 | Traces that miss | nit | done | #346 |
| RF-336 | line 285, C-1 | Section 3 subtotals | nit | done | #346 |
| RF-337 | line 286, C-2 | Tool comment $9.7B | nit | done | #346 |
| RF-338 | line 287, C-3 | Memo 1 status line | nit | done | #346 |
| RF-339 | line 288, C-4 | CLI-13 parent note | nit | done | #346; `agenda.csv` CLI-13 note |
| RF-340 | line 289, C-5 | Status lines | nit | done | #346 |
| RF-341 | line 302, -337 Part 3 / For Espen 1 | Builder of last resort | design question | done | `DEC-2026-11-13-10`; CLI-10.03 (#346), eminent domain `DEC-2026-11-14-03` |
| RF-342 | line 343, For Espen 2 | Tribal governments in the guarantee | design question | done | `DEC-2026-11-13-11` |

### Milestone review: `dossiers/clean-power/review-m4.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-343 | line 61, R-1 | Standard's payments settled on the model | defect | done | In-file "Fixed" (`:69`); #349, #351; booked with offset #359 |
| RF-344 | line 71, R-2 | Retail price left out the payments | defect | done | In-file; model fix #350 |
| RF-345 | line 79, R-3 | Transition share after FY2039 | design question | done | `DEC-2026-11-13-13`; #354 |
| RF-346 | line 88, R-4 | Builders' borrowing as time-limited capital | nit | done | In-file (`:95`); #359 |
| RF-347 | line 97, R-5 | Dividend a little smaller | nit | done | In-file (`:101`) |
| RF-348 | line 104, R-6 | Credits' cost risk smaller | nit | done | In-file (`:108`) |
| RF-349 | line 110, R-7 | Emissions 41% | nit | done | In-file (`:115`) |
| RF-350 | line 117, R-8 | Household fifths | nit | done | In-file (`:121`) |
| RF-351 | line 123, R-9 | Coal closures early; guarantee repriced | nit | done | In-file (`:128`) |
| RF-352 | line 135, -151 Booking items 1-7 | What the booking must use | defect | done | #359 (`98775e9d`), #372 |

### Milestone review: `dossiers/foundations/fair-financing/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-353 | line 45, B-1 | VAT price effect assumed for households, ignored for the budget | defect (blocker) | done | #469 (CBO convention; price-rise risk row) |
| RF-354 | line 72, B-2 | VAT yield on a base the plan shrinks | defect (blocker) | done | #469 (about $90B a point) |
| RF-355 | line 95, B-3 | Take-home test with the VAT | defect (blocker) | done | #469 (`take_home_vat.py`; G2 → C) |
| RF-356 | line 124, B-4 | FY2033 start | defect (blocker) | done | In-file addendum `:336`; #469 |
| RF-357 | line 146, B-5 | State table | defect (blocker) | done | #469 (`notes/states-2026-11-20.md`) |
| RF-358 | line 178, F-1 | HI grant correction: basis and moved obligation | nit | done | Partly in-file (`:338`); rest in #469 |
| RF-359 | line 199, F-2 | Joint downside; backstop VAT | defect | done | #469 |
| RF-360 | line 215, F-3 | Avoidance allowance range | nit | done | #469; `2-settlement.md:200` |
| RF-361 | line 233, F-4 | G1 B's prices | nit | done | #469 |
| RF-362 | line 248, F-5 | $300 credit framing | nit | done | #469; then `DEC-2026-11-20-05` |
| RF-363 | line 265, F-6 | Targeted VAT credit; G3 C priced | design question | done | #469 (G3 C); not chosen, `DEC-2026-11-20-07` |
| RF-364 | line 276, F-7 | Legal footing of trustee-certified steps | nit | done | #469 |
| RF-365 | line 284, F-8 | One reserve, two jobs | nit | done | #469; then `DEC-2026-11-20-10` |
| RF-366 | line 294, N-1 | Step names collide with memo names | nit | done | #469 |
| RF-367 | line 295, N-2 | Allocation's failure falls on the rest of the plan | nit | done | #469 description item 1 |
| RF-368 | line 297, N-4 | Input-file hash test | nit | done | `test_packages.py:90` |
| RF-369 | line 298, N-5 | FY2039 Q4 reading | nit | done | In-file `:337` |
| RF-370 | line 299, N-6 | Household count for FY2040 VAT figures | nit | done | #469 ("N-5 to N-9") |
| RF-371 | line 300, N-7 | CBO vintage | nit | done | #469 |
| RF-372 | line 301, N-8 | Before FY2040 | nit | done | #469 |
| RF-373 | line 302, N-9 | $689B vs $466B states' payment | nit | done | #469; **unsure**, not re-traced |

### Milestone review: `dossiers/foundations/democratic-renewal/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-374 | line 119, L-1 | DEM-12.01 has no stated power | defect (blocker) | done | #444 (DEM-12.01 to 12.03; EV-DEM-371 to 381); `DEC-2026-11-18-17`, `-26` |
| RF-375 | line 131, L-2 | Two forums; courts' load unsized | defect (blocker) | done | #447 |
| RF-376 | line 137, L-3 | Electors table; DEM-1.08 records-and-evidence | defect | done | #444 |
| RF-377 | line 141, L-4 | Callais and Title II | defect | done | #451 |
| RF-378 | line 145, L-5 | Term limits overstatement; 28 U.S.C. 1 | nit | done | #451, #457 |
| RF-379 | line 147, L-6 | Stock ban penalty for non-members | defect | done | #451 |
| RF-380 | line 149, L-7 | Bankruptcy structure | defect | done | #451 |
| RF-381 | line 151, L-8 | Coordination presumption; INT-6.01 sanction | defect | done | #451; `DEC-2026-11-18-30` |
| RF-382 | line 155, L-9 | Statehood court risk | nit | done | #451 |
| RF-383 | line 159, F-1 (and E-1, :216) | D4 on two bases; revenue side | defect | done | #442; `DEC-2026-11-18-14` |
| RF-384 | line 165, F-2 | Two loose phrases | nit | done | #457 (74%, 0.26%) |
| RF-385 | line 167, F-3 | CAP-12 in two rows | nit | done | #457 |
| RF-386 | line 171, M-1 | Naturalized citizens and the check order | defect | done | #457 |
| RF-387 | line 173, M-2 | No fixed address | defect | done | #457 |
| RF-388 | line 175, M-3 | Section 203; disability | defect | done | #457 |
| RF-389 | line 177, M-4 | UOCAVA | nit | done | #457 |
| RF-390 | line 179, M-5 | Who the stock ban leaves out | design question | done | `DEC-2026-11-18-16`, `-27` |
| RF-391 | line 183, O-1 | Voter card cost; SSA photo sites | nit | done | #457 |
| RF-392 | line 185, O-2 | 180-day tier and 2030 | nit | done | `DEC-2026-11-18-28`; `5-delivery.md:226`, `:238` |
| RF-393 | line 187, O-3 | = L-2 | — | done | #447 |
| RF-394 | line 191, A-1 | SAVE | design question | done | #457; `5-delivery.md:22` |
| RF-395 | line 193, A-2 | Two contingencies | — | done | Stage G, `DEC-2026-11-20-14` |
| RF-396 | line 195, A-3 | Three-judge rule scope | design question | done | #447 (working choice) |
| RF-397 | line 199, D-1 | Release rule's one-year wait | defect | done | #457 |
| RF-398 | line 201, D-2 | One data feed | nit | done | #457 |
| RF-399 | line 203, D-3 | Burden table widened | nit | done | #447, #457 |
| RF-400 | line 207, W-1 | Unanimous consent; "the eight" | nit | done | #457 |
| RF-401 | line 209, W-2 | Legal claims unregistered | nit | done | #444, #451 |
| RF-402 | line 211, W-3 | Derived figures | nit | done | #457 |
| RF-403 | line 217, -222 E-2 to E-7 | Section 9 points | nit | done | #457 |
| RF-404 | line 232, G-1 | Legal cautions dropped | defect | done | #451 |
| RF-405 | line 237, G-2 | Baseline maintenance; finite surge; House chamber | defect | done | #457; the surge's last obligation date went to Espen |
| RF-406 | line 242, G-3 | Changed design choices unexplained | nit | done | #447 (venue), #457 |
| RF-407 | line 248, G-4 | Smaller items dropped | nit | done | #457 |
| RF-408 | line 252, C-1 | Stale status text | nit | done | #457 |
| RF-409 | line 254, C-2 | Section 3's tense | nit | done | #457 |
| RF-410 | line 256, C-3 | Board items | nit | done | #457 (answered, not edited) |
| RF-411 | line 258, C-4 | D5 wording | nit | done | #457 |
| RF-412 | line 260, C-5 | Figures differ by place | nit | done | #457 |
| RF-413 | line 262, C-6 (rows, pace claim, tests, tool) | Tool and table slips | nit | done | #442 (rows, FY2035, tests); tool's IMM-1 FY2040 fixed in #461 (`models/bookings/democratic_renewal_cost.py:93`, −0.83); `6-cost.md:150` |
| RF-414 | line 262, C-6 (residue) | IMM-1 split's FY2040 still "−$0.9 billion" in sections 3 and 4 | nit | done | Done in #614, `claude/review-fixes-democratic-renewal` Evidence: `4-specification.md:266`, `:500`, `:580`; `3-design.md:90`. `DEC-2026-11-20-01` itself says "about $0.8 billion" |
| RF-415 | (noticed; not a review finding) | Democratic renewal's agenda rows never moved to L3 though the board says "L3 at #457" | nit | owed, work item | As work's: the lead confirms the rows first. Evidence: `agenda/agenda.csv`: 79 L2 decided, 21 L2 alternative, none L3; `charter/PROGRESS.md:187` Fix: Move the decided rows that passed the re-check from L2 to L3 with a note "milestone review #440, L3 re-check #457". **Unsure**: confirm the row list with the lead |

### Milestone review: `dossiers/secure-floor/review-milestone.md`

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-416 | line 69, B-1 | Child benefit not protected from offsets | defect (blocker) | done | #301; booked #304 ($22B) |
| RF-417 | line 79, O-1 (and E-1, :179) | SS-8 can't reach +0.5-1.0 | defect (blocker) | done | #301; `DEC-2026-11-12-13`, `-16`; #304 |
| RF-418 | line 90, O-2 | No cash-flow path; which fund (OASI or DI) the new revenue is credited to | defect | owed, needs Espen | Fork: credit the new revenue to OASI and DI in the current-law ratio of their payroll rates (a working choice), or reallocate DI to OASI. Evidence: Not in #301 or #304. `6-cost.md:75` now labels it ("not yet shown on a year-by-year fund path; the booking step's"), but the booking's fund run is combined OASDI; SS-1.01, 2.01, 5.01 (`4-specification.md:105-107`) don't say which fund Fix: In `dossiers/secure-floor/4-specification.md:105`, `:106` and `:107`, add to each row's parameters: "Credited to OASI and DI in the current-law ratio of their payroll rates (working choice; milestone review O-2)." Then show OASI's 2031-34 balance in `6-cost.md` part 4 from the funds model (output only, no booking change). **Unsure**: a DI-to-OASI reallocation may be the better choice, which would be Espen's |
| RF-419 | line 92, O-3 | Leave fund's thin margin | nit | done | #301; moot after the 0.10 step (#304) |
| RF-420 | line 96, M-1 | Territories | defect (blocker) | done | #301; SSI extension `DEC-2026-11-12-15` (INC-3.03); booked #304 |
| RF-421 | line 106, M-2 | Tribal nations | nit | done | #301 |
| RF-422 | line 108, M-3 (and L-3, :173) | Survivors of abuse under the payee rule | defect | done | #301; `4-specification.md:140` |
| RF-423 | line 110, M-4 | Count of children with no identification number | nit | owed, work item | A count from SSA or IRS data, with a register entry. Evidence: #301: "No source in the register gives it". `7-validation.md:62` names the group with no count Fix: Find a count (SSA enumeration-at-birth coverage, or Treasury/IRS ITIN-dependent data) and add it to `dossiers/secure-floor/7-validation.md:62` after "Children without any number", with a register entry; if none exists, add it to section 1's "Evidence still needed". Books nothing |
| RF-424 | line 116, A-1 | Faster leave step-up | design question | done | `DEC-2026-11-12-14`; #304 |
| RF-425 | line 127, F-1 | Plan-wide gap base | nit | done | #301 |
| RF-426 | line 129, F-2 | Social Security booking: one-point fallback; SS-1 note | defect | done | #304 |
| RF-427 | line 129, F-2 (SS-8 purchases' treatment) | How the budget records SS-8's stock purchases | design question | deferred on purpose | Booked at zero (#304); board Known gaps `charter/PROGRESS.md:211` |
| RF-428 | line 131, F-3 | Items not counted | nit | done | #301, #304 |
| RF-429 | line 137, F-4 | Booking additions | defect | done | #304 |
| RF-430 | line 145, W-1 | D-grade load-bearing entries | nit | done | Addressed through O-1 and A-1 |
| RF-431 | line 152, W-2 | Spot-check EV-SEC-600 to 673 against originals | nit | owed, work item | Spot-check EV-SEC-600 to 673; some originals are licensed. Evidence: #301: "Most of the originals are licensed. Left for a later pass." Six entries in the block still say search/extract in their context Fix: Check EV-SEC-600 to 673 (EV-SEC-610's flattened table row first) against originals where reachable; record each `checked` date; mark the rest "read through search extract, not checked" in context. Books nothing |
| RF-432 | line 154, W-3 | Tool's archive fetch and hash | nit | done | #301 |
| RF-433 | line 154, W-3 (board nit) | Board still lists the fixed afa_floor docstring nit | nit | owed, small | A board line to delete (the lead's; see "For the board"). Evidence: `tools/afa_floor.py:28` already cites sec. 1(f)(6); `charter/PROGRESS.md:213` still lists it Fix: Delete `charter/PROGRESS.md:213` (" - Nit: `tools/afa_floor.py`'s docstring should cite sec. 1(f)(6), not 1(f)(4).") |
| RF-434 | line 169, L-1 | INC-5.02's rule vs INC-1.01's phase-out | nit | done | #301 |
| RF-435 | line 171, L-2 | Burden-table rows | nit | done | #301 |
| RF-436 | line 181, E-2 | Job restoration's vehicle | nit | done | #301; `9-public-case.md:71` |
| RF-437 | line 183, E-3 | Smaller points | nit | done | #301 |
| RF-438 | line 190, C-1 | Memo 6's double count | nit | done | #301 |
| RF-439 | line 191, C-2 | "$340 a child" | nit | done | `8-change-our-minds.md:10` |
| RF-440 | line 192, C-3 | Loan trigger figure | nit | done | #304 ("any Treasury loan") |
| RF-441 | line 193, C-4 | FAM-3.04 label | nit | done | #301 |
| RF-442 | line 194, C-5 | Cost objection's 1.3% | nit | done | #301 |
| RF-443 | line 195, C-6 | Status lines | nit | done | #301 |
| RF-444 | line 260, -263 Checks-run leftovers | `3-design.md:229`; README:110 "Codex"; EV-SEC-212 wording | nit | done | "Proposed notes, for Espen" gone; README:110 says Claude; `9-public-case.md:36` "little or no effect" |

### Reviewer and Codex comments on PRs #516 to #602

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-445 | #516, [7234846232](https://github.com/fm58cn6g4d-stack/project-2050/pull/516#issuecomment-7234846232) (R1) | The climate ledger text says the mixed case "retains only narrow GF headroom" while the table shows a large negative gap; the generator's template wording ignores the size | nit | owed, small | Outside this pass (`models/`): a template fix and a regeneration. Evidence: Still on main: `legacy/sources/climate-ledger-integration.md:17` reads "narrow GF headroom" beside −0.6567% of GDP (line 11); the text comes from `models/tools/climate-integration-report.py:10` Fix: `models/tools/climate-integration-report.py:10`: `"retains only narrow GF headroom,"` → `f"retains general-fund headroom of {-rs['max_mature_agenda_gf_gap_gdp']:.2f}% of GDP at maturity,"`, then regenerate (text only, no figure) |
| RF-446 | #516, [7234846232](https://github.com/fm58cn6g4d-stack/project-2050/pull/516#issuecomment-7234846232) (R1) | `test_decided_revenue.py`'s keyword guard misses decisions worded as deductions, credits or exclusions | nit | done | dc32b934, merged with #520: `models/bookings/test_decided_revenue.py:31` KEYWORDS now includes `deductions?\|credits?\|exclusions?` |
| RF-447 | #516, [7234846232](https://github.com/fm58cn6g4d-stack/project-2050/pull/516#issuecomment-7234846232) (R1) | The front door's claims were re-pointed but not re-pinned; `--pin` needs a follow-up after merge | nit | deferred on purpose | Stage H, the front door rebuilt on the new figures (#603 route, step 3). Evidence: Still pinned at `bb5add3e`: `models/tools/public-product/day/day.json:3`, `anchors.lock.json:2`; on the board as `charter/PROGRESS.md:165` (Next, item 8, "Inherited small fixes") |
| RF-448 | #525, [7280722781](https://github.com/fm58cn6g4d-stack/project-2050/pull/525#issuecomment-7280722781) (Codex `/root/review_demographic_pr`) | The Census birth file was compared against a pinned mirror only; the byte-for-byte check against the file Census serves is still outstanding | nit | owed, work item | `models/tools/demographics/NEWBORN.md:11`: "A byte-for-byte comparison with the file served by Census remains outstanding" Fix: Fetch the Census file, compare its SHA-256 with the recorded mirror hash, and replace that sentence with the result |
| RF-449 | #527, [7282627310](https://github.com/fm58cn6g4d-stack/project-2050/pull/527#issuecomment-7282627310) (R1) | Gemini README: "78.6% to 27.8% of workers ahead" should say Medicaid workers | nit | done | #528 (20287356): `notes/outside-review-gemini-2026-11-30/README.md:10` now says "of Medicaid workers ahead" |
| RF-450 | #527, [7282627310](https://github.com/fm58cn6g4d-stack/project-2050/pull/527#issuecomment-7282627310) (R1) | The R24 quote of Espen's November 30 note could not be verified word for word; the lead should check it against the source | nit | owed, small | The lead's: check the quote against its November 30 transcript, or mark it a paraphrase (the board text moves into this ledger with #603). Evidence: No later comment or commit records a check; the quote stands at `charter/PROGRESS.md:166` (Next, item 11) Fix: Check the quote against the lead's November 30 transcript; if it is not there, mark it as the lead's paraphrase |
| RF-451 | #527, [r4741044108](https://github.com/fm58cn6g4d-stack/project-2050/pull/527#discussion_r4741044108) (Codex P2) | `build_take_home_explorer.py` imports and writes through hard-coded `/Users/espenswanson/...` paths, so the README's promise that it rebuilds the explorer fails on any other machine | defect | done | Done in #613, `claude/review-fixes-fair-financing-notes` (a README caveat; Gemini's script is preserved evidence). Evidence: Unchanged: `notes/outside-review-gemini-2026-11-30/build_take_home_explorer.py:5,10`; the README still promises a rebuild (`README.md:5`). The file is preserved outside evidence, so a README caveat fits better than editing Gemini's script |
| RF-452 | #527, [r4741044123](https://github.com/fm58cn6g4d-stack/project-2050/pull/527#discussion_r4741044123) (Codex P2) | The explorer clamps FAM-1's signed child-benefit change at zero, hiding about 4,010 units that lose the other-dependents credit, so its child-benefit view overstates resources | defect | done | Done in #613, `claude/review-fixes-fair-financing-notes` (same README caveat). Evidence: Unchanged: `build_take_home_explorer.py:130` `chd_29 = max(0.0, afa_child_benefit(...))`. The project's own views (`models/bookings/take_home_views.py`) don't use this column |
| RF-453 | #528, #531, [7283303455](https://github.com/fm58cn6g4d-stack/project-2050/pull/528#issuecomment-7283303455), [7293925941](https://github.com/fm58cn6g4d-stack/project-2050/pull/531#issuecomment-7293925941) (R1) | Board's "Open PRs: none at main …" line was stale when written | nit | done | Board rewritten; #534's review confirms the line was current; no such line on main's `charter/PROGRESS.md` |
| RF-454 | #529, [7288563749](https://github.com/fm58cn6g4d-stack/project-2050/pull/529#issuecomment-7288563749) (R1) | The recovery-budget FY2029 hook silently drops a `priced` row with an unknown `treatment` | nit | rejected | Author's reply [7288576049](https://github.com/fm58cn6g4d-stack/project-2050/pull/529#issuecomment-7288576049): `read_fy2029()` already raises on any other status or treatment; confirmed at `models/tools/budget/engine/fiscal-model.py:190` (`raise ValueError("fiscal-fy2029.csv: bad status or treatment …")`); approval stood |
| RF-455 | #529, #531, [7288563749](https://github.com/fm58cn6g4d-stack/project-2050/pull/529#issuecomment-7288563749), [7293925941](https://github.com/fm58cn6g4d-stack/project-2050/pull/531#issuecomment-7293925941) (R1) | HLT-1E's "$98.4B / $19.9B" (FY2030-31) is the input shape; the whole budget books $98.15B / $19.86B after scaling to the rounded $0.118T ledger total. Author promised a note "in the next R22 PR's text" | nit | owed, small | Outside this pass (`models/bookings/fy2029_cash.py`, then regenerate). Evidence: Not done: `notes/fy2029-cash-estimates.md:13` still says "Its February path is the booked one: FY2029 $75.5B, FY2030 $98.4B, FY2031 $19.9B"; generated from `models/bookings/fy2029_cash.py:261` Fix: `models/bookings/fy2029_cash.py:261`: `'Its February path is the booked one: '` → `'Its February path is the booked input shape (the budget model scales it to the ledger\'s rounded $0.118T, so FY2030-31 book $98.15B and $19.86B): '`, then regenerate the note (text only) |
| RF-456 | #532, [r4746761663](https://github.com/fm58cn6g4d-stack/project-2050/pull/532#discussion_r4746761663) (Codex P2) | Delaying HS2 must delay S04's $27.6B stack cap too; central shortfall overstated | defect | done | #535: `notes/fy2029-receipt-timing.md:34-35` (S04 moves with HS2; $446.3B, 112.18%) |
| RF-457 | #532, [7294628638](https://github.com/fm58cn6g4d-stack/project-2050/pull/532#issuecomment-7294628638) (R1) | A tax-year-2030 lag on H1a also lowers HI's receipts and balance; say whether the fund rule or the reserve sees it when priced | nit | done | #535: `notes/fy2029-receipt-timing.md:97-99` |
| RF-458 | #533, [7294443284](https://github.com/fm58cn6g4d-stack/project-2050/pull/533#issuecomment-7294443284) (R1) | Option B "reconciles exactly to the adopted baseline" needs "after the bridges" | nit | done | #545 (review [7299786897](https://github.com/fm58cn6g4d-stack/project-2050/pull/545#issuecomment-7299786897)) |
| RF-459 | #533, [7294443284](https://github.com/fm58cn6g4d-stack/project-2050/pull/533#issuecomment-7294443284) (R1) | Account counts (about 1,700 / 1,539 / 1,658) are not explained | nit | done | #545: `notes/federal-budget-sources.md:82-85` |
| RF-460 | #533, [r4746673480](https://github.com/fm58cn6g4d-stack/project-2050/pull/533#discussion_r4746673480) (Codex P2) | `(tin, disc/mand)` repeats 99 times; the ledger key needs CBO's category | defect | done | #545/#544: `notes/federal-budget-sources.md:94` (keys on all four) |
| RF-461 | #535, [7296131356](https://github.com/fm58cn6g4d-stack/project-2050/pull/535#issuecomment-7296131356) (R1) | Three nits: "political, not legal" retroactivity line too strong; FTT 12/9 scaling caveat; G31.2 and paid-leave figures by hand, not in the script | nit | done | #536 for the first two (review [7296341631](https://github.com/fm58cn6g4d-stack/project-2050/pull/536#issuecomment-7296341631)); the third is superseded by #543's booking, which computes both in the model (`models/tools/budget/CHANGELOG.md:65-66`) |
| RF-462 | #535, [r4747356183](https://github.com/fm58cn6g4d-stack/project-2050/pull/535#discussion_r4747356183) (Codex P2) | G31.2's bridge extension costs about $2.1B, not $13.5B, under `edu_fund()`'s formula | defect | done | #536 (72b2dae); G31.2 now has options A/B/C |
| RF-463 | #536, [7296341631](https://github.com/fm58cn6g4d-stack/project-2050/pull/536#issuecomment-7296341631) (R1) | HUD's voucher BA includes advance appropriations and renewals; if +10% is booked, check the advance part doesn't shift spend-out into FY2030 | nit | owed, needs a booking | APP-29 (memo G32 D) was booked in #543 with the generic `FAST` spend-out; no check on main (`notes/fy2029-appropriations.md` has no mention of advance appropriations); correcting the profile would move APP-29's FY2029-32 split |
| RF-464 | #536, [r4747497284](https://github.com/fm58cn6g4d-stack/project-2050/pull/536#discussion_r4747497284) (Codex P2) | Head Start keeps its own grant (FAM-2.07); option D wrongly says the flagship absorbs it | defect | done | #543: `memos/G32-fy2029-appropriations.md:33`; `notes/fy2029-appropriations.md:47` |
| RF-465 | #537, [7296472106](https://github.com/fm58cn6g4d-stack/project-2050/pull/537#issuecomment-7296472106) (R1) | Board's #533 nit text should add the correction that CBO's raw account file is committed | nit | done | Superseded: #545 closed those nits and the board entry is gone |
| RF-466 | #539, [7297601702](https://github.com/fm58cn6g4d-stack/project-2050/pull/539#issuecomment-7297601702) (R1) | `test_quoted_figures` doesn't pin the 82.0% FAM-1 figure | nit | done | Moot: no FAM-1 Q1-Q4 figure is quoted in `2-settlement.md` or the Gemini README any more; the test pins the figures that are quoted (`models/bookings/test_take_home_views.py:58-69`) |
| RF-467 | #539, [7297601702](https://github.com/fm58cn6g4d-stack/project-2050/pull/539#issuecomment-7297601702) (R1) | The rebate and surtax base in the employer views is `agi`, leaving out the converted premium (consistent with the booked test) | design question | owed, needs a booking | Unchanged (`models/bookings/take_home_views.py` uses `r['agi']`); changing the base would move the A2 goal figure in `models/data/goals.csv` |
| RF-468 | #539, [r4747959340](https://github.com/fm58cn6g4d-stack/project-2050/pull/539#discussion_r4747959340) (Codex P2) | Copays not recomputed when an employer-side pay change crosses 200% of poverty | defect | done | #542: `models/bookings/take_home_views.py:109-110` |
| RF-469 | #540, [7297986484](https://github.com/fm58cn6g4d-stack/project-2050/pull/540#issuecomment-7297986484), [r4748083786](https://github.com/fm58cn6g4d-stack/project-2050/pull/540#discussion_r4748083786) (R1 and Codex P2) | `HS2` name clash; S05 on H9's benefit key (should be a state-tax key / a change of payer) | nit, defect | done | #541: `HOU2`/`HOU2c` and the `state_tax` key (`models/bookings/household_reconciliation.py:249-256, 353-363`) |
| RF-470 | #540, [r4748083793](https://github.com/fm58cn6g4d-stack/project-2050/pull/540#discussion_r4748083793), [r4748083802](https://github.com/fm58cn6g4d-stack/project-2050/pull/540#discussion_r4748083802) (Codex P2) | Paid-leave contributions net of the 12.5% offset; leave benefits include administration | defect | done | #541: `leave_split()`, `household_reconciliation.py:242-248, 366-382` |
| RF-471 | #541, [7298483266](https://github.com/fm58cn6g4d-stack/project-2050/pull/541#issuecomment-7298483266) (R1) | `register_state_tax` mutates the shared `D.K` in-process | nit | done | Documented and judged harmless: R2 on #599 ([7430682368](https://github.com/fm58cn6g4d-stack/project-2050/pull/599#issuecomment-7430682368)); #600 added the comment in `packages.py`; guard at `household_reconciliation.py:356` |
| RF-472 | #541, [7298483266](https://github.com/fm58cn6g4d-stack/project-2050/pull/541#issuecomment-7298483266) (R1) | "Retirees (65+, no pay)" tests `wages <= 0` only; a 65+ household with self-employment income but no wages is counted as a retiree (the reviewer said "neither group", but the two tests are complementary on wages, so it lands in Retirees) | nit | owed, small | Outside this pass (`models/bookings/household_distribution.py`, labels only). Evidence: Unchanged: `models/bookings/household_distribution.py:242-243` Fix: `models/bookings/household_distribution.py:242`: `'Retirees (65+, no pay)'` → `'Retirees (65+, no wages)'` (and line 243 `'Older households with pay (65+, working)'` → `'Older households with wages (65+)'`), then regenerate `household-distribution.md` (labels only) |
| RF-473 | #541, [7298483266](https://github.com/fm58cn6g4d-stack/project-2050/pull/541#issuecomment-7298483266) (R1) | Keep the "moves the goalposts" sentence on options A.2/A.3 prominent for Espen | nit | done | Moot: Espen chose A2 (`DEC-2026-12-01-05`), recorded in `notes/household-learnings.md:18` |
| RF-474 | #541, [r4748321522](https://github.com/fm58cn6g4d-stack/project-2050/pull/541#discussion_r4748321522) (Codex P2) | SNAP increments counted as disposable cash | defect | done | #542 (INC2, INC2D moved to services) |
| RF-475 | #543, [7299807622](https://github.com/fm58cn6g4d-stack/project-2050/pull/543#issuecomment-7299807622) (R1) | Notes for Espen: the memo Espen decided on had the old Head Start wording; account 075-1536 funds more than Head Start, so +10% applies to the whole account | nit | done | Espen approved #543; the account is labelled "children and families services, mainly Head Start" (`notes/fy2029-appropriations.md:24`) |
| RF-476 | #544, [r4749242340](https://github.com/fm58cn6g4d-stack/project-2050/pull/544#discussion_r4749242340) (Codex P1) | CBO receipt pseudo-accounts merge on their 8-character prefix (EPA fees with Medicare Part D) | defect | done | #546 (c01ccc1), `test_receipt_pseudo_accounts_keep_their_own_key` |
| RF-477 | #547, [7300189194](https://github.com/fm58cn6g4d-stack/project-2050/pull/547#issuecomment-7300189194) (R1) | The household-learnings note's fiscal-context line is stale (flagged for the next edit) | nit | done | Done in #613, `claude/review-fixes-fair-financing-notes`. Evidence: It was refreshed after December 2 but is stale again since #562: `notes/household-learnings.md:5` says $2.29T (4.23%) and 115.9%; `models/data/whole-federal-budget.csv` booked_plan FY2040: $2,303.8B, 4.25%, 116.05% |
| RF-478 | #550, [7303396113](https://github.com/fm58cn6g4d-stack/project-2050/pull/550#issuecomment-7303396113) (R1) | The category test compares against a policy's set of categories, not per `(policy, component)` | nit | done | #552: `models/tools/budget/accounts/test_ledger.py:385-396` |
| RF-479 | #552, [7304115767](https://github.com/fm58cn6g4d-stack/project-2050/pull/552#issuecomment-7304115767) (R1) | Say NIH reads right at bureau level, not per institute | nit | done | #552: `notes/account-trajectory-insights.md:279` |
| RF-480 | #553, [7304628941](https://github.com/fm58cn6g4d-stack/project-2050/pull/553#issuecomment-7304628941) (R1) | D9 is tagged CLI-5C in the source but booked in CLI-7K; add a word | nit | done | `models/data/budget/accounts/policy-accounts.csv:156` names "(CLI-7A, CLI-5C)" |
| RF-481 | #554, [7306197725](https://github.com/fm58cn6g4d-stack/project-2050/pull/554#issuecomment-7306197725) (R1) | Minimum wage "who pays" 75/25 split unsourced and against CBO's pattern | nit | done | #556: `models/bookings/min_wage_household.py:25-28` |
| RF-482 | #554, [r4752021752](https://github.com/fm58cn6g4d-stack/project-2050/pull/554#discussion_r4752021752), [r4752021761](https://github.com/fm58cn6g4d-stack/project-2050/pull/554#discussion_r4752021761) (Codex P2) | Zero floor applied after blending quarterly floors; 2029-dollar AGI against 2026-dollar thresholds | defect | done | #556 (author's replies "Fixed in #556") |
| RF-483 | #555, [7328484188](https://github.com/fm58cn6g4d-stack/project-2050/pull/555#issuecomment-7328484188) (R1) | `DEC-2026-12-01-15` adds "FY2019 … secondary comparison", which Espen did not say | nit | done | #560: `charter/decisions.md:369` now says "(a display convention, not part of the decision)" |
| RF-484 | #555, [7328484188](https://github.com/fm58cn6g4d-stack/project-2050/pull/555#issuecomment-7328484188) (R1) | Board header lost the register link and the session id's backticks | nit | done | `charter/PROGRESS.md:5` |
| RF-485 | #555, [7332037487](https://github.com/fm58cn6g4d-stack/project-2050/pull/555#issuecomment-7332037487) (R1) | `-12-02-01` to `-04` adopt "the lead's recommendation" with no pointer to where it was given | nit | done | #560: `charter/decisions.md:383-386` carry the recommendation's content and pointers |
| RF-486 | #556, [7329003913](https://github.com/fm58cn6g4d-stack/project-2050/pull/556#issuecomment-7329003913) (R1) | `wage_index(y)` scales the worker's rate for both calendar years | nit | rejected | The reviewer: "Leave it unless the estimate is refined" (same comment) |
| RF-487 | #557, [7332622915](https://github.com/fm58cn6g4d-stack/project-2050/pull/557#issuecomment-7332622915) (R1) | CX add-back entered as spending; 0.244 duplicated from `excise-offset.csv` | nit | done | Moot: `f2_levers.py` retired when the levers were booked (#559, f3b44341); not on main |
| RF-488 | #557, [r4763909981](https://github.com/fm58cn6g4d-stack/project-2050/pull/557#discussion_r4763909981) (Codex P2) | Lever 2 keeps the O5 process account's FY2030 financing (CXP, CLI-2O) | defect | done | #559: `models/tools/budget/engine/climate-integration.py:25-31` starts the fee-linked O5 flows with `c1_first_year` |
| RF-489 | #558, [7338347002](https://github.com/fm58cn6g4d-stack/project-2050/pull/558#issuecomment-7338347002), [r4766186441](https://github.com/fm58cn6g4d-stack/project-2050/pull/558#discussion_r4766186441) (R1 and Codex P2) | DEC row reads as if transition payments start in 2031; FY2030's lost transition financing spread over later years; carbon and energy models still on a 2030 price | nit, defect | done | #558 closed; #559 books the FY2030 loss and clarifies `-05`; #561 moves the carbon and energy models to 2031 |
| RF-490 | #559, [7351749213](https://github.com/fm58cn6g4d-stack/project-2050/pull/559#issuecomment-7351749213) (R1) | Footnote `6-cost.md`'s $7.3B FY2030 CLI-5 figure; test that CLI-5's general-fund residual stays positive | nit | done | #562: `dossiers/clean-power/6-cost.md:38`; `models/bookings/test_fiscal_clean_power.py:120` |
| RF-491 | #561, [7362031741](https://github.com/fm58cn6g4d-stack/project-2050/pull/561#issuecomment-7362031741) (R1) | Test that the pinned export's FY2030 O5 fee fields are zero | nit | done | #562: `test_climate_integration.py:20` `test_pinned_export_has_no_fy2030_fee` |
| RF-492 | #562, [7364177687](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#issuecomment-7364177687) (R1) | `fam1_outlay_share()` measures the new benefit and today's credit on different bases; author promised a docstring line and an alternative-basis test | nit | owed, small | Outside this pass (`models/bookings/credit_splits.py` docstring; the test can follow). Evidence: Not done: `models/bookings/credit_splits.py:47`; listed in `charter/PROGRESS.md` Known gaps ("FAM-1's credit split uses two different bases") Fix: `models/bookings/credit_splits.py:47`: append to the docstring: "The new benefit's outlay part is measured above tax before credits (it is fully refundable); today's is the actual ACTC (`t_actc`), after the refundable cap and the earnings phase-in, so the two parts are on different bases (review of #562)." The alternative-basis test can follow |
| RF-493 | #562, [7364177687](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#issuecomment-7364177687) (R1) | RST-TANF and RST-SSBG grow with the CPI after FY2040 against flat baselines, so the long run understates them | nit | owed, needs a booking | Documented at `models/bookings/restorations.py:27-28`; Known gaps ("held flat after FY2040"); a fix moves the booked FY2040+ paths |
| RF-494 | #562, [7364177687](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#issuecomment-7364177687) (R1) | The OUT-05 test checks footprint ⊆ lines but not lines ⊆ footprint | nit | rejected | Author's reply [7364185674](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#issuecomment-7364185674): the lines include accounts the footprint leaves out on purpose, and the test checks what `DEC-2026-12-01-19` asks. The board's Known gaps still lists it and could drop it |
| RF-495 | #562, [7364443018](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#issuecomment-7364443018) (R1) | Accounts `012-4085-0-3-351` (S09) and `NEW-HHS-PLAN-STATE-PAYMENTS` net negative in the account ledger (predates #562) | defect | owed, work item | Presentation only; the cause is not yet known. Evidence: Listed in `charter/PROGRESS.md` Known gaps; allocation rows are in `models/data/budget/accounts/policy-accounts.csv` (presentation only, no booked total moves) Fix: Investigate the two accounts' allocation rows; re-allocate or label the negative as a saving |
| RF-496 | #562, [r4778672743](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#discussion_r4778672743) (Codex P2) | Restorations lose precision: the ledger keeps each bill to $1B, so RST-HS books $7.0B not $7.45B, LIHEAP $3.0B not $2.69B, SSBG $3.0B not $3.44B; `perm` fitted on the unrounded path | defect | owed, needs a booking | Still: `legacy/sources/recovery-budget-audit.csv` (mixed) sums FY2030-39 to 7.0 / 3.0 / 44.0 / 3.0; author deferred it "to the next booking PR"; Known gaps; bookings frozen until R07-R17 (`DEC-2026-12-04-27`) |
| RF-497 | #562, [r4778672754](https://github.com/fm58cn6g4d-stack/project-2050/pull/562#discussion_r4778672754) (Codex P2) | The explorer applies PRG-HEAD-START's 0.83 account share to the Head Start restoration, so the Head Start view shows about $0.54B of the $0.65B | defect | owed, work item | `models/data/budget/accounts/`; no total moves. Evidence: Unchanged: `policy-accounts.csv:436` puts RST-HS on 075-1536 at share 1; `groups.csv` applies 0.83 to the account; Known gaps Fix: Give RST-HS a dedicated account part (or a plan-change share rule) in `models/data/budget/accounts/` and rebuild the explorer; no total moves |
| RF-498 | #563, [7366214575](https://github.com/fm58cn6g4d-stack/project-2050/pull/563#issuecomment-7366214575) (R1) | The Fable facts page is hand-written data; say it is not refreshed after the review | nit | done | Done in #608, `claude/review-fixes-foundations-notes`. Evidence: `dossiers/foundations/notes/fable-review-facts.md:3` says "a snapshot … read current figures from the files" but not that it is frozen |
| RF-499 | #567, [7386648863](https://github.com/fm58cn6g4d-stack/project-2050/pull/567#issuecomment-7386648863) (R1) | The new not-a-source rows are out of order (-03, -09, -05, -12) | nit | owed, small | Outside this pass (`models/bookings/`). Evidence: Still out of order after #579 moved them: `models/bookings/decided-revenue-not-a-source.csv:32-35` Fix: `models/bookings/decided-revenue-not-a-source.csv`: swap lines 33 (`DEC-2026-12-03-09,…`) and 34 (`DEC-2026-12-03-05,…`) so the rows run -03, -05, -09, -12 |
| RF-500 | #568, [7387012011](https://github.com/fm58cn6g4d-stack/project-2050/pull/568#issuecomment-7387012011) (R1) | Reconcile the funds note's $19,278B SS reserve with #564's $20,237B (dollar bases) | nit | done | #569 (review [7387662418](https://github.com/fm58cn6g4d-stack/project-2050/pull/569#issuecomment-7387662418)) |
| RF-501 | #569, [7387662418](https://github.com/fm58cn6g4d-stack/project-2050/pull/569#issuecomment-7387662418) (R1) | Three figures not in the script's output; "just above a year's cost" is wrong for the own-rule row | nit | done | #585 (review [7425732704](https://github.com/fm58cn6g4d-stack/project-2050/pull/585#issuecomment-7425732704)) |
| RF-502 | #570, [7387874463](https://github.com/fm58cn6g4d-stack/project-2050/pull/570#issuecomment-7387874463), [r4789379669](https://github.com/fm58cn6g4d-stack/project-2050/pull/570#discussion_r4789379669), [r4789379691](https://github.com/fm58cn6g4d-stack/project-2050/pull/570#discussion_r4789379691) (R1 and Codex P2) | Physician bases, "even split" label, ramp sensitivity line; ceiling compounded on baseline; first-staffed year used for delivery | nit, defect | done | #575 (0.2.0), review [7403178299](https://github.com/fm58cn6g4d-stack/project-2050/pull/575#issuecomment-7403178299); `models/tools/delivery/MODEL-CARD.md:200` ("The yearly shares are the model's own") |
| RF-503 | #570, [7387874463](https://github.com/fm58cn6g4d-stack/project-2050/pull/570#issuecomment-7387874463) (R1) | The growth ceilings decide every status; their cited history should become evidence entries before stage 2 relies on it | nit | owed, work item | Not done: `models/tools/delivery/MODEL-CARD.md:161` ("not yet entries in an evidence register … still to do") and `:249` ("Tracked for stage 2"; stage 2 merged in #575) Fix: Add register entries for the ceilings' BLS/AAMC/NRMP/NCSBN series under `dossiers/foundations/delivery-capacity/`, save the series under `library/`, and cite the IDs in the parameter rows |
| RF-504 | #571, [7389461392](https://github.com/fm58cn6g4d-stack/project-2050/pull/571#issuecomment-7389461392) (R1) | *Texas v. Leavitt*'s reporter citation and the MOE statute sections are "to confirm at L4"; keep them out of decision text until confirmed | nit | deferred on purpose | Deferred to the care dossier's L4 legal review: `dossiers/foundations/notes/states-payment-recheck.md:183` (no DEC row) |
| RF-505 | #571, [7389461392](https://github.com/fm58cn6g4d-stack/project-2050/pull/571#issuecomment-7389461392) (R1) | Carry the corrected $771B into `-07` and the risk table | nit | done | `DEC-2026-12-04-09` (#578, `charter/decisions.md:410`); `fable-2b-design.md:175` |
| RF-506 | #571, [r4793620395](https://github.com/fm58cn6g4d-stack/project-2050/pull/571#discussion_r4793620395) (Codex P2) | The smaller-plan fallback is 10.5% of gross cost, not 18% of the net line | defect | done | #576: `states-payment-recheck.md:11, 150` |
| RF-507 | #572, [7389578263](https://github.com/fm58cn6g4d-stack/project-2050/pull/572#issuecomment-7389578263) (R1) | Risk row still says $614B; small fix 6 would change HLT-9.09 to 100% and double-count S05 | nit | done | #573: `fable-2b-design.md:175, 303` |
| RF-508 | #575, [7403178299](https://github.com/fm58cn6g4d-stack/project-2050/pull/575#issuecomment-7403178299), [r4790959596](https://github.com/fm58cn6g4d-stack/project-2050/pull/575#discussion_r4790959596) (R1 and Codex P2) | `care_pool()` start years hard-coded; battery undercount not in the card; "by year" is a peak; replacement batteries left out of storage demand | nit, defect | done | #577: `delivery_model.py:386`; `MODEL-CARD.md:175, 187` |
| RF-509 | #577, [7405066214](https://github.com/fm58cn6g4d-stack/project-2050/pull/577#issuecomment-7405066214) (R1) | Five points: agency hiring test on a shrunken base, BM-DEL-18 not independent, demand weights err toward flagging, delays 4-6 not in results, change-load recommendations as judgments | nit | done | #584 (reviews [7425052070](https://github.com/fm58cn6g4d-stack/project-2050/pull/584#issuecomment-7425052070), [7425441042](https://github.com/fm58cn6g4d-stack/project-2050/pull/584#issuecomment-7425441042)); `results.json` `required_pts_by_delay` runs 0-6 |
| RF-510 | #578, [7417598138](https://github.com/fm58cn6g4d-stack/project-2050/pull/578#issuecomment-7417598138) (R1) | `-08`'s shares at 3% (9.6%) and 5% (1.5%) are not reproducible from the repository yet | nit | owed, small | `charter/decisions.md` (tier 3): the lead's next decision round, or print the 5% line in `household-distribution.md`. Evidence: #582 reproduces 9.6%; 1.5% at 5% still appears only in `charter/decisions.md:409` with no committed output behind it Fix: `charter/decisions.md:409` (tier 3, in the next decision round): "(at 2%: 18.1%; at 5%: 1.5%)" → "(at 2%: 18.1%; at 5%: about 1.5%, the lead's run, not a committed output)", or print the 5% line in `household-distribution.md` |
| RF-511 | #579, [7409184227](https://github.com/fm58cn6g4d-stack/project-2050/pull/579#issuecomment-7409184227) (R1) | Step 8c2b writes `goals.csv` before the household notes are rebuilt (8c4a, 8c5b), so a regeneration pass can leave it one run behind | nit | owed, small | Outside this pass (`models/tools/run-all.sh`). Evidence: Unchanged: `models/tools/run-all.sh:114-115` (8c2b) runs before lines 118 and 122 Fix: `models/tools/run-all.sh`: move lines 114-115 after line 122, and have `goal_cost.py --goals-out` read the build copies of `take-home-views.md` and `household-distribution.md` (as `--budget`/`--recovery` already do) |
| RF-512 | #582, [7423209698](https://github.com/fm58cn6g4d-stack/project-2050/pull/582#issuecomment-7423209698) (R1) | B3 row still says "priced through R12" | nit | done | #585: `notes/household-distribution.md:11` |
| RF-513 | #582, [7423209698](https://github.com/fm58cn6g4d-stack/project-2050/pull/582#issuecomment-7423209698) (R1) | `goals.csv` leaves `passes` empty for B3, now a pass/fail goal | nit | done | Done on main: `models/data/goals.csv` row b3 reads "yes" under `passes` |
| RF-514 | #583, [7424990291](https://github.com/fm58cn6g4d-stack/project-2050/pull/583#issuecomment-7424990291) (R1) | Board header still stamped December 4; an owed item already half done by the PR | nit | done | Board rewritten (#585, #594, #596); `charter/PROGRESS.md:5` stamped December 5 |
| RF-515 | #585, [7425732704](https://github.com/fm58cn6g4d-stack/project-2050/pull/585#issuecomment-7425732704) (R2) | `democratic-renewal/5-delivery.md:143` cites `clean-power/5-delivery.md:69`, which no longer carries the child benefit's start | nit | done | Done in #614, `claude/review-fixes-democratic-renewal`. Evidence: The cited row is now `dossiers/clean-power/5-delivery.md:65` ("On enactment in 2029 \| The child benefit's first monthly payments"); line 69 is "By summer 2030 \| R3 enacted" |
| RF-516 | #585, [7425732704](https://github.com/fm58cn6g4d-stack/project-2050/pull/585#issuecomment-7425732704) (R2) | Older "In motion" entries still name the former reviewer | nit | deferred on purpose | `charter/PROGRESS.md:99` ("earlier handoff notes, kept until a board clean-up"); board trim is Fable 2b's small fix 10 in the board's "Owed" list |
| RF-517 | #586, [7425784843](https://github.com/fm58cn6g4d-stack/project-2050/pull/586#issuecomment-7425784843) (R2) | "six of them added 3.25 points" counts five bookings and one re-estimate (#561) | nit | done | Done in #608, `claude/review-fixes-foundations-notes`. Evidence: `dossiers/foundations/notes/fable-open-review.md:22` |
| RF-518 | #586, [7425784843](https://github.com/fm58cn6g4d-stack/project-2050/pull/586#issuecomment-7425784843) (R2) | Counts are as of before #578 and #581 (394 decisions, 46,000-character board); add an "as of" pointer | nit | done | Done in #608, `claude/review-fixes-foundations-notes`. Evidence: `fable-open-review.md:3` has no "as of" |
| RF-519 | #588, [r4807047152](https://github.com/fm58cn6g4d-stack/project-2050/pull/588#discussion_r4807047152) (Codex P2) | `gridStart` moved only curtailment; the builder's transmission ramp and spending did not follow it | defect | done | #595 (0.2.2): `models/tools/energy/engine/cfd-model.js:485, 573-574` |
| RF-520 | #590, [7427224453](https://github.com/fm58cn6g4d-stack/project-2050/pull/590#issuecomment-7427224453) (R2) | Status lines need updating once Espen's choice lands | nit | done | #604 (the December 4 follow-ups) rewrote both: the memo's status says Espen confirmed both changes (`DEC-2026-12-05-02`). |
| RF-521 | #591, [7428030571](https://github.com/fm58cn6g4d-stack/project-2050/pull/591#issuecomment-7428030571) (R2) | A red `main-checks` run notifies no one; add a check to the lead's safety-net check-in | nit | done | Done on main (`claude/main-checks-alert` merged): `.github/workflows/main-checks.yml` opens a "Main checks failing" issue when main's full checks fail |
| RF-522 | #592, [7428325115](https://github.com/fm58cn6g4d-stack/project-2050/pull/592#issuecomment-7428325115) (R2) | DEM-1F's name in `agenda.csv` still says "by spring 2030" (already on the board's "Owed" list) | nit | done | Done in #617, `claude/review-fixes-agenda`. Evidence: `agenda/agenda.csv:177` |
| RF-523 | #592, [7428456911](https://github.com/fm58cn6g4d-stack/project-2050/pull/592#issuecomment-7428456911) (lead (on the board's "Owed" list)) | Never re-run a PR's checks for an old head after its branch is updated: the concurrency group cancels the current head's run | nit | done | Done in #607, `claude/review-fixes-sessions-skill`. Evidence: `.github/workflows/pr-checks.yml:14-16` (`cancel-in-progress: true`); not written in `.claude/skills/sessions/SKILL.md` or `charter/STANDARDS.md`; on `charter/PROGRESS.md` "Owed" |
| RF-524 | #593, [7428407597](https://github.com/fm58cn6g4d-stack/project-2050/pull/593#issuecomment-7428407597) (R2) | `-05-01` cites a note that is only on a branch | nit | done | #597 merged `dossiers/foundations/notes/delivery-demand-world.md` |
| RF-525 | #594, [7428723241](https://github.com/fm58cn6g4d-stack/project-2050/pull/594#issuecomment-7428723241) (R2) | Board's active-sessions line names an archived worker; header date stale | nit | done | #596 rewrote the board (`charter/PROGRESS.md:5, 15-35`) |
| RF-526 | #595, [PR](https://github.com/fm58cn6g4d-stack/project-2050/pull/595) (lead (on the board's "Owed" list)) | The gate reads `Agent-Author: <agent> <session id>` only when nothing follows the ID on that line; the brief's "Finish" step should say so | nit | done | Done in #607, `claude/review-fixes-sessions-skill`. Evidence: Gate regex `.github/scripts/agent_gate.py:302` requires end of line after the ID; `.claude/skills/sessions/SKILL.md:62` doesn't say so |
| RF-527 | #595, [7429403416](https://github.com/fm58cn6g4d-stack/project-2050/pull/595#issuecomment-7429403416), [r4808010546](https://github.com/fm58cn6g4d-stack/project-2050/pull/595#discussion_r4808010546) (R2 and Codex P2) | The demand-world row gives the builder "about 0.1" while every cell reads 73.2%; load-growth pressure counts coal-replacement generation | nit, defect | done | #597 (MOD-energy 0.2.3: `cfd-model.js:468, 492`; `baaja-paths.md:143, 151` re-tabled) |
| RF-528 | #596, [7430090825](https://github.com/fm58cn6g4d-stack/project-2050/pull/596#issuecomment-7430090825) (R2) | "Merged December 4-5 … #583 to #595 (fourteen)" is thirteen PRs | nit | done | Done in the board update of December 6: the line is gone; merged PRs are now listed as "#596 to #640" |
| RF-529 | #596, [7430090825](https://github.com/fm58cn6g4d-stack/project-2050/pull/596#issuecomment-7430090825) (R2) | Merge line misses `claude/delivery-linecap-first-year` | nit | done | #598 merged it |
| RF-530 | #596, [7430090825](https://github.com/fm58cn6g4d-stack/project-2050/pull/596#issuecomment-7430090825) (R2) | "Either clears the 70% plan figure" overstates reading B (69.6%) | nit | done | Moot: Espen chose A (`DEC-2026-12-05-03`, #601). The board's "Waiting on Espen" entry (`charter/PROGRESS.md:37`) is now answered and can go at the next board edit |
| RF-531 | #597, [r4808391019](https://github.com/fm58cn6g4d-stack/project-2050/pull/597#discussion_r4808391019) (Codex P2) | The 2030 line cap ignores `build_first_year_share` | defect | done | #598 (MOD-delivery 0.11.0) |
| RF-532 | #599, [7430682368](https://github.com/fm58cn6g4d-stack/project-2050/pull/599#issuecomment-7430682368), [r4808607470](https://github.com/fm58cn6g4d-stack/project-2050/pull/599#discussion_r4808607470) (R2 and Codex P2) | `packages.py` comment omits `register_state_tax`; `take_home_vat.py` docstring says committed inputs only; the cache ignores the requested rates | nit, defect | done | #600: cache removed, `take_home_vat.py` back to its pre-#599 copy (docstring gone), `packages.py` comment updated, regression test `TakeHomeRates` |
| RF-533 | #602 (open), [7432073737](https://github.com/fm58cn6g4d-stack/project-2050/pull/602#issuecomment-7432073737) (R3) | `size_source` for RSK-02 and RSK-04 cites the settlement's own gap as "part 4"; it is part 3 (`2-settlement.md:120`) | nit | owed, small | #602 merged with it: `dossiers/foundations/risk/risks.csv` lines 3 and 5 on main still say part 4 (the risk files are the lead's). Evidence: PR branch head cc6535f: `dossiers/foundations/risk/risks.csv:3, 5` Fix: `dossiers/foundations/risk/risks.csv:3` and `:5` (on #602's branch): "(−6.0, −26.4, −205.4, part 4)" → "(−6.0, −26.4, −205.4, part 3)" |
| RF-534 | #602 (open), [r4808937431](https://github.com/fm58cn6g4d-stack/project-2050/pull/602#discussion_r4808937431) (Codex P2) | The register sizes app-backed risks from the committed budget, not the rebuilt one `--budget` supplies (RSK-07's interest shock ignores a changed debt stock) | defect | done | Done in #631: `run-all.sh` passes `--budget "$BUILD/whole-federal-budget.csv"` to both `build_scenario_app.py` and `risk_register.py`. |

### Later additions (December 5, from the lead and MOD-delivery's author)

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-535 | The lead, December 5 (#604's notes) | `dossiers/clean-power/tools/build_provisions.py` fails on main with `KeyError: 'CLI-4R.01'` (its `VEHICLE` table has no row for memo 8 D's retrofit credit) | defect | done | Done in #625: an `OVERRIDE` table gives CLI-4R.01 and CLI-14.03 their decisions and cost sources, and the build runs on main |
| RF-536 | MOD-delivery's author (`session_01UQzgBwTK82ZdaxQWFzMRvU`) | `dossiers/foundations/delivery-capacity/` has no evidence register; the research notes are the only record of the ceilings' sources | defect | owed, work item | With RF-503 (the ceilings' history as register entries) |
| RF-537 | MOD-delivery's author | The hiring calendar and the change-load thresholds have no independent test against history | design question | deferred on purpose | Stated as known limits in `models/tools/delivery/MODEL-CARD.md`; not tasks |
| RF-538 | MOD-delivery's December 4 sweep (17 items) | The sweep's findings, among them the immigration courts clearing the backlog by FY2036 | design question | done | `DEC-2026-12-04-15` to `-26` and `-32`; the courts' FY2036 date is marked at risk (`DEC-2026-12-04-25`) |
| RF-539 | #604, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/604#issuecomment-7432469959) (reviewer) | `dossiers/foundations/delivery-capacity/irs-2030-launches.md` row 5 says the dividend's merge into the child benefit's monthly file already moved to January 2031 under `DEC-2026-12-02-05`, which names the fee and the dividend but not the file merge; Espen's item 8 answer ("the dividend merger moves only if required") left it open | design question | owed, needs Espen | Fork: the file merge follows the fee to January 2031 (the note's reading), or stays in 2030 as Espen's answer implies; the lead says so when #604 merges |
| RF-540 | #604, same review | The care visa's estimate holds flat from FY2038 while the text says it rises after FY2040, so its +0.2 point of FY2056 debt is low, not central | nit | owed, needs a booking | Priced with the R07-R17 packages (the visa at 75,000, `DEC-2026-12-04-16`) |
| RF-541 | #604, same review | The struck-through paid-leave words in `secure-floor/5-delivery.md` work around the delivery model's source-line test | nit | owed, small | Remove them when `models/tools/delivery/` `change_events.csv` is next updated |
| RF-542 | #603 (the lead's note) | The board's question 0l omits the R24 step | nit | done | Done: the board's route back lists R24 as step 2 (board update of December 6) |
| RF-543 | #611, [Codex P2](https://github.com/fm58cn6g4d-stack/project-2050/pull/611#discussion_r4809282808) | F2's escalation cannot see a second fifth or year going from ahead to behind once F2 already fails: the gate compares only the aggregate pass flag, and the threshold is null | defect | owed, small | A model-and-gate change (tier 3): `models/tools/goal_cost.py` exports each crossing and the gate compares them; owed for the next gate PR. Until then the lead reports F2 changes to Espen by hand |
| RF-544 | The estimation-bias audit (#623), via the lead | CBO publication 60814, "An Analysis of the President's 2025 Budget" (October 2024), which the audit's G1 correction rests on, is not in the library | nit | done | Done in #624: SRC-6213, `library/text/cbo-60814-analysis-presidents-2025-budget.txt` (Table 1's figures are not in the saved text; see the #624 row below) |
| RF-545 | The estimation-bias audit (#623), part 5 | Memos M1-M4: which score a revenue row uses; what "do fewer things well" is made of; how the defense path is described and backed; long-term care's cost exposure | design question | done | Decided December 5 from the Open Decisions page: M1 A (`DEC-2026-12-05-15`), M2 A (`-16`: the L1 list goes to Espen item by item on its own sheet; #627 drew its trims from it), M3 A (`-17`), M4 A (`-18`) |
| RF-546 | The estimation-bias audit (#623), M4 | Long-term care is costed low against the two outside models | defect | done | Done on `claude/risk-dec5-and-nits`: RSK-13 in `risks.csv` (anchors 2035; 2040=$330B; +14.5 points of FY2056 debt), the enrollment trigger, and a G20 B ladder step as its backup (standing: named only) |
| RF-547 | #606, "Open points found while drafting" (via the lead) | Clean heat: how the standard's "share of sales" is measured is not written down | defect | owed, small | Section 4 of the clean heat dossier settles it after Espen answers memo 10 |
| RF-548 | #606, same list | Evidence entries still needed: Washington's paid leave claims mix; HUD's and Rural Development's FY2025-26 administrative accounts (HUD's justification is an upload under the HUD rule); AHRI shipment data and the BLS heating-technician count; CMS's 2024 rule tables 25-26 as an EV-CAR entry; USCIS's contracted share of intake and biometrics | defect | owed, work item | The owning dossiers' evidence registers; HUD's justification waits on Espen's upload |
| RF-549 | #606, same list | Memo 8's A2 asks SSA and the IRS to lend intake capacity in 2030-31; the loan is not sized against the IRS note (`irs-2030-launches.md`) or the paid-leave roll-out | design question | done | Overtaken by `DEC-2026-12-05-28` (memo 8, part a, A1-A4): A2 is decided, and the loan is sized after the IRS and paid-leave launches |

### Later additions (December 5, after #622: reviews of #624, #627, #630 and #632)

| ID | Source | Finding | Size | Status | Where handled |
| --- | --- | --- | --- | --- | --- |
| RF-550 | #627, [Codex P2](https://github.com/fm58cn6g4d-stack/project-2050/pull/627#discussion_r4811595884) | The P4 trim memo left the worker-facing trims off their B3 household rows | defect | done | Fixed in #627 before it merged |
| RF-551 | #627, [Codex P2](https://github.com/fm58cn6g4d-stack/project-2050/pull/627#discussion_r4811928112) | `R07-R17-P4-trims-pricing.py` does not apply the health-rate hold to C4 in full (about +0.48 point; on the 2.88% hold route, row 22 reaches about 94.8%, which may overturn the memo's "needs an extra VAT step") | defect | done | Done in #634 (merged): the three Codex fixes to `R07-R17-P4-trims-pricing.py` (C4 under the health hold, EDUB, paid leave) |
| RF-552 | #627, [Codex P2](https://github.com/fm58cn6g4d-stack/project-2050/pull/627#discussion_r4811928117) | The same script deducts the IDEA and Title I top-ups from EDU, not EDUB, which skews D3 | defect | done | Done in #634 (merged): the three Codex fixes to `R07-R17-P4-trims-pricing.py` (C4 under the health hold, EDUB, paid leave) |
| RF-553 | #627, [Codex P2](https://github.com/fm58cn6g4d-stack/project-2050/pull/627#discussion_r4811977054) | Row 20 cuts paid leave without the matching cut to the P1 and LVc contributions, so the B3 and D3 household losses are overstated | defect | done | Done in #634 (merged): the three Codex fixes to `R07-R17-P4-trims-pricing.py` (C4 under the health hold, EDUB, paid leave) |
| RF-554 | #627, [re-review](https://github.com/fm58cn6g4d-stack/project-2050/pull/627#issuecomment-7440817880) (reviewer, non-blocking) | The EF 38.75% netting is approximate under the booked `mixed_reserve_corridor` case | nit | owed, work item | Check it with R07-R17.8's reserve reconciliation |
| RF-555 | #632, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/632#issuecomment-7441195851) (reviewer) | The one-screen page states the goal as "under 100%" and does not show the 95% aim (`DEC-2026-12-05-11`, a gap of 18.5 points) or point to the decided-but-unbooked items and the audit's corrections (about 121.3%) | nit | done | Done on `claude/risk-dec5-and-nits`: the one-screen page shows the 95% aim and its gap, and points to the about-121.8% starting point |
| RF-556 | #632, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/632#issuecomment-7441195851) (reviewer) | The indexation classifier misses "inflation-adjusted", "rising with prices", "in FYxxxx dollars" and "held in nominal terms" (none is in today's provisions) | nit | done | Done on `claude/risk-dec5-and-nits`: "inflation-adjusted", "rising with" and "nominal terms" added. "In FYxxxx dollars" is left out on purpose: in the provisions it describes cost estimates (LAB-9.06), not indexing. Each amount now reads its own words first (the reviewer's "$50 not indexed, $70 indexed from 2031" case) |
| RF-557 | #632, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/632#issuecomment-7441342397) (reviewer) | Thresholds of $1 million and up written in full now count as totals (HLT-4.04's $1,000,000 home-equity limit and three MOV project-size thresholds), though RSK-11 is about thresholds | defect | done | Done on `claude/risk-dec5-and-nits`: threshold words ("above", "exceeding", "... of", "or more", "home equity"; the weaker "over", "under", "more than" and the like only for amounts written in full) keep thresholds with per-person amounts at any size; 9 amounts move, HLT-4.04 and MOV-31 among them |
| RF-558 | #630, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/630#issuecomment-7440827770) (reviewer) | The board's merged list ("#596-#604, #606-#617") leaves out #605, which has merged | nit | done | Done in the board update of December 6: "#596 to #640, every one" |
| RF-559 | #624, [review](https://github.com/fm58cn6g4d-stack/project-2050/pull/624#issuecomment-7441725489) (reviewer) | Table 1's figures did not come through in the saved CBO 60814 text (#624): only the "$469B lower" passage is there, so the audit's $881B cannot be read from the saved text alone | nit | done | Done here: SRC-6213's catalog row says the tables came through as titles and notes only and points to CBO's supplemental data (www.cbo.gov/publication/60438#data) |
| RF-560 | #658, review of `f857b58` (reviewer, `session_01UQzgBxMAogj6KWADAb1GRs`) | The stack cap (S04, batch 6) nets P4's added surtax points against the wealth tax (about $7.5B a point in FY2040) but not the 2 points G24 B already booked from FY2040: about $15B in FY2040, rising to about $26B by FY2056, about +0.4-0.5 points of FY2056 debt booked as revenue the cap would take back | defect | owed, needs a booking | Recorded in memo `R07-R17-stage2-close` (owed list) on #658; not booked |
| RF-561 | #738, review (reviewer `session_01UQzgBtdmKhRavHEwVMhnry`) | CLI-14P may pay again for about 300 Corps permit staff (the rise from about 1,000 to about 1,300, on the way back to about 1,430) that CBO's baseline (account 096-3126) already funds: about $0.05-0.06B a year. RST-CORPS's pro-rata share on the same account, about $0.05B a year, needs the same check | defect | owed, work item | Check at CLI-14P's next resizing, when it is split by agency |
| RF-562 | #740, "For the board" (worker `session_01UQzgBtzuZe4BaSvu4zUqVG`) | CLI-14P's source covers every reviewing agency, NOAA Fisheries included, and CAP-7's NOAA share restores NOAA's 2025 staff losses: the two may both pay for NOAA Fisheries' rehiring (#740 assumes both do, so it adds nothing on top) | design question | owed, work item | With RF-561, at CLI-14P's split by agency |
| RF-563 | #736, review (reviewer, optional nit) | `corps-review.md`'s body said the FY2032 tranche goes ahead "if counts show staff are binding", against question 2's "unless the counts show staff are not" | nit | done | Done in the December 21 board PR: the body now matches question 2 (`DEC-2026-12-21-03`) |

## Part 2. Workstreams and recommendations

Role: every workstream and recommendation the project adopted or proposed from about November 28 to December 5, with its real status and next step, so that none is dropped (Espen, December 5: "what happened to the scenario app? what happened to updates to the budget model? or the related account explorer? ... we have generated a ton of great ideas in the last week but we're not focused and we're not keeping track well"). Same statuses as part 1. Sources: the strategic review register (R01-R24), R24's build plan, the account-trajectory insights note, the chat-analysis recommendations (its README points to R01-R21 of the register, so they are the register rows), the Fable notes, the B3 lever memo, the proposed outcome targets, and reviews that were planned but never run.

| Status | Rows |
| --- | ---: |
| done | 57 |
| owed, work item | 31 |
| owed, small | 28 |
| deferred on purpose | 18 |
| owed, needs a booking | 15 |
| owed, needs Espen | 10 |
| rejected | 3 |
| **Total** | **162** |

**The workstreams that most need picking up, ranked** (the review-ledger worker's judgment):
1. **R24.3a, the interoperability contract** (WS rows for R24): never built, and the scenario app's full recompute (R24.4b), the ledger as the model's base (R24.5, option B, `DEC-2026-12-01-22`) and receipts by source (R24.6) all wait on it. This is most of the answer to "what happened to the scenario app, the budget model and the explorer". One Most capable session.
2. **The estimation-bias audit's four choices** (#623, `estimation-bias-audit.md` part 5, memos M1-M4: which score a revenue row uses, the "do fewer things well" list, the defense path, long-term care's exposure): the audit ran on December 5; its memos go to Espen with the R07-R17 packages.
3. **Item 7's candidates** (`DEC-2026-12-01-21`: price each beside G11): the R07-R17 draft (#605) prices only G11. Three may already be booked (gains at death in G6, carried interest in C38, like-kind exchanges in S10) and need confirming and closing; the rest need pricing in the packages.
4. **Measuring the six outcome targets** (`DEC-2026-12-04-07`): only emissions and B3 are measured; child poverty in 2035 and the renters' share have nothing behind them, and the draft packages report none.
5. **The scenario app's loose ends:** confirm it is published as an artifact (R24.4c; no link is recorded), and the Fable critique of the Opus draft that Fable 2b planned never ran.
6. **Ranges beside the headlines** (`DEC-2026-12-04-29`): it waited on the risk register, which merged December 5; schedulable now. RSK-09 to RSK-12 are still unsized.
7. Lower: R23 (gross debt), R10 (who pays twice in 2031-35), R14's housing reach against need, and the agenda L3 moves for work, democratic renewal and clean power.

### The strategic review register: `fair-financing/strategy-review.md` (R01-R24)

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-001 | R01 | The whole federal budget each year: current law, booked plan, difference | done | #517, #521 (`notes/whole-federal-budget.md`, `models/data/whole-federal-budget.csv`); the two-way and break-even debt views (`DEC-2026-12-03-04`, `DEC-2026-12-04-02`) | — |
| WS-002 | R02 | Reconcile stale financing, housing and care summaries | owed, work item | Partly done (#326, the board and the settlement opening); the settlement's stale parts point at generated pages on `claude/fable-2b-stage5` (merge line) | A pass over each dossier README and summary against the generated figures after R07-R17 books, since the figures will move again |
| WS-003 | R03 | The 2029-32 legislative and household-delivery sequence | owed, work item | MOD-delivery's findings and calendar cover delivery capacity (#577, #597, #598; `DEC-2026-12-04-15` to `-26`); the legislative branches are not drawn, and the Senate rules change is assumed (`DEC-2026-12-03-05`) | One calendar note joining MOD-delivery's dates with the bills' enactment dates, after R07-R17 sets which revenue passes when |
| WS-004 | R04 | Household incidence for omitted adopted provisions | done | #540 | — |
| WS-005 | R05 | Earnings, cash and resources by fifth | done | #539, #541, #542 (`notes/take-home-views.md`, `notes/household-distribution.md`) | — |
| WS-006 | R06 | Winners and losers by kind of household and year | done | #541 (`notes/household-learnings.md`) | — |
| WS-007 | R07 | A smaller or later VAT, lower health contributions, debt endpoints | owed, needs a booking | R07-R17 stage 1 is running (`DEC-2026-12-04-27`; worker `session_01UQzgBswj3nBZHaZPFGygve`) | Espen chooses among the 2-3 packages; stage 2 books the chosen one |
| WS-008 | R08 | Temporary leave and education contribution bridges | owed, needs a booking | Inside R07-R17's packages | As R07 |
| WS-009 | R09 | The first health wave and the later move of insured children | owed, needs a booking | Inside R07-R17's packages; not priced yet | As R07 |
| WS-010 | R10 | Health continuity and overlapping premiums and contributions | owed, work item | Not started; no note traces transition cohorts | A tracing note on who pays twice in 2031-35, before the health wave dates are relied on |
| WS-011 | R11 | Later household fuel taxes with a repair and transit bridge | owed, needs a booking | Inside R07-R17; `DEC-2026-11-10-14` keeps fuel taxes open | As R07 |
| WS-012 | R12 | A faster wage floor and earlier help for childless workers | owed, needs a booking | The minimum wage is booked (#554, #556); B3's childless workers are met on the 3% line (#582); the faster path is not priced | Price as an R07-R17 option if B3 or F2 needs it |
| WS-013 | R13 | Combined health, child-care, home-care and agency capacity | done | MOD-delivery (#570, #575, #577, #584, #597, #598); `DEC-2026-12-04-15` to `-26` | — |
| WS-014 | R14 | Housing and clean-power supply, unmet need, emissions and affordability | owed, work item | Clean power: the demand world and BAAJA (#587, #588, #595, `DEC-2026-12-04-46`, `-47`); housing's unmet need against funded reach is not redone | A housing reach-against-need table on current bookings |
| WS-015 | R15 | Early democratic and labor institutions; competition, innovation and small business | owed, work item | Espen's innovation direction (November 20) is "a later agenda topic" on the board; no dossier | Scope with Espen at the stage-boundary review (#603 route, step 4) |
| WS-016 | R16 | No-later-VAT, legal and health-cost contingencies | done | The risk register (#602, RSK-01 to RSK-12, with backups) | Backups stay proposals until sized (`DEC-2026-12-04-30`); R07-R17 sizes the margin |
| WS-017 | R17 | The VAT rebate's response to income shocks and household size | owed, needs a booking | Not priced; inside R07-R17's scope | As R07 |
| WS-018 | R18 | A compact decision batch and the Monday handoff | done | Superseded by the decision pages and the three-shelf sheet (`DEC-2026-12-04-06`, `-14`) | — |
| WS-019 | R19 | Practitioner and affected-person scrutiny before public release | deferred on purpose | `DEC-2026-12-04-28` (outside-review packets held at Espen's word); H11 needs Espen's review (`DEC-2026-11-25-19`) | — |
| WS-020 | R20 | A joint tax-stack, avoidance, legal and administrative review | done | The estimation-bias audit, #623 (`DEC-2026-12-03-09`); the stack table itself is still pre-S14 (RF-010) | Espen answers the audit's memos M1-M4 with the R07-R17 packages |
| WS-021 | R21 | A few measurable first-term outcomes | done | `DEC-2026-12-03-08`, `DEC-2026-12-04-07` (`charter/outcomes.md`) | Measuring them: see the outcome-target rows below |
| WS-022 | R22 | The FY2029/FY2030 governing-budget bridge | owed, needs a booking | Steps 1-4 done and booked (#529, #530, #532, #535, #536, #543); open: G32 D is a placeholder "to be revisited with the R24 engine" (`DEC-2026-12-01-04`), the corporate fiscal-year filers (RF-094), MOV-29 and CAP-7S FY2029 cash (RF-068), the cross-Congress procedure (RF-067) | Revisit G32 with the app's recompute path (R24.4b); the rest in R07-R17's unbooked list |
| WS-023 | R23 | Gross debt beside debt held by the public | owed, work item | Not started | One reconciliation of intragovernmental holdings (the trust funds are now the main driver) |
| WS-024 | R24 | The full-federal account model and explorer | owed, work item | R24.1-R24.4b done (#631 merged R24.3a and R24.4b); R24.4c, 5, 6 and 7 owed (rows below) | R24.5 next: its first job is to route the Social Security, Medicare and plan-line edits through the funds model and the recovery budget's case |

### R24's build plan: `fair-financing/notes/budget-model-unification.md` part 5

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-025 | R24.1 | Source inventory and scope options | done | #533; Espen chose B leading to C | — |
| WS-026 | R24.2 | The account-level ledger, history from FY2010, the explorer | done | #544, #545, #546 (`models/tools/budget/accounts/`) | — |
| WS-027 | R24.3a | The interoperability contract (`CONTRACT.md`) and its tests: manifest pins, a `rows` reform's round trip, decade sums | done | Done in #631: `models/tools/budget/accounts/CONTRACT.md` and `test_contract.py` on main | None |
| WS-028 | R24.3b | The OMB-to-CBO crosswalk, program groups, outcome ids | done | #552 | — |
| WS-029 | R24.3c | Allocations for the next tranche of plan lines | done | #553 (89.1% of FY2040 plan outlays placed) | The rest needs model exports (RF-073) |
| WS-030 | R24.4a | The scenario app, first version | done | #574 (`models/tools/budget/scenario-app/`; `notes/scenario-app-v1.md`); design answers `DEC-2026-12-01-23`, `-24`, `DEC-2026-12-02-02`, `DEC-2026-12-04-11` | Fable 2b's planned critique of the draft never ran (see the reviews below) |
| WS-031 | R24.4b | The full-recompute path: `run.py` reads an app scenario and the app shows the results | done | Done in #631: the scenario app's recompute path | None |
| WS-032 | R24.4c | Publish the app as a private Claude artifact | owed, small | No artifact link for the app is recorded in the repository (the note says "republished to the same artifact" after each rebuild) | Confirm with the lead whether it was published; if not, publish and record the link in the app's README |
| WS-033 | R24.5 | The baseline computed from the account ledger (option B's "ledger as base later") | owed, work item | Decided (`DEC-2026-12-01-22`); not started | Unblocked by #631. First job: route the Social Security, Medicare and plan-line edits through the funds model and the recovery budget's case; 2-3 Most capable sessions |
| WS-034 | R24.6 | Receipts by source and a tax-expenditure layer; item 7's tax candidates priced | owed, needs a booking | Data layer built (R24.6: `models/data/budget/receipts/`, the lines add up exactly to the five categories; JCT's tax expenditures beside them, never in totals); item 7's tax candidates priced or closed (WS-054 to WS-057); the scenario app's editing by tax source is R24.6's second PR. Pricing item 7 in the packages stays with R07-R17 | The app PR; then the packages |
| WS-035 | R24.7 | Review, coverage audit and release assessment | owed, work item | Not started | After the steps above |
| WS-036 | `DEC-2026-12-01-25` | The explorer shows the single plan gross | owed, needs a booking | Waits on the health booking exporting the replaced amounts by account (RF-069) | With the next health booking |
| WS-037 | Board, R24 (Espen, November 30) | Account- and program-level funding over time, including before FY2025 | done | #544, #546 (history from FY2010; USASpending from FY2017) | — |

### `dossiers/foundations/fair-financing/notes/account-trajectory-insights.md`

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-038 | Insights, Questions for Espen, Q1 | Stance for WIC, LIHEAP, Head Start, TANF, child care entitlement, SSBG | done | `DEC-2026-12-01-18` (B: restore FY2024 real); booked #562 as RST-HS, RST-LIHEAP, RST-TANF, RST-SSBG (`models/bookings/restorations.py`); WIC has nothing to restore; CCE is folded into FAM-2.04 | — |
| WS-039 | Insights, Q2 | OUT-05's disaster and flood half: own lines or baseline? | done | `DEC-2026-12-01-19` (own lines); `groups.csv` lines and `test_ledger.py` check, #562. Gap still open: the OUT-05 test doesn't check that lines stay within the footprint (board, Known gaps) | — |
| WS-040 | Insights, Q3 | New outcomes for science/public health and for the US role abroad | done | OUT-13 and OUT-14 added as drafted (`DEC-2026-12-11-01`, `-02`) | — |
| WS-041 | Insights, Q4 | Which item 7 candidates to price beside G11 | done | `DEC-2026-12-01-21` ("all of the above"); pricing is tracked in rows C1-C9 | — |
| WS-042 | Insights, Q5 | TANF once FAM-1 starts: keep, cut or redirect | done | `DEC-2026-12-02-01` (keep and refocus); RST-TANF booked #562; option C `DEC-2026-12-04-51`, `-12-05-02` (#589, #590). Dossier write-in is in flight in #604 | — |
| WS-043 | Insights, Schema 1 | `outcome_id` column on `policy-accounts.csv` | owed, small | Not done: the header is `policy_id,kind,component,years,account_line,share,basis`; only `groups.csv` has `outcome_id` (#552) | Add the column and its test in an R24.3c follow-up |
| WS-044 | Insights, Schema 2 | "Existing program stance" row type for every outcome program the plan doesn't replace | owed, work item | Decided: option A (`DEC-2026-12-11-07`). The row type is built (#716): `models/data/budget/accounts/program-stances.csv` and `models/tools/budget/accounts/stances.py`, which prices each stance from the ledger; the six Q1 programs carry their decided stances (five restores, the child care entitlement folded into FAM-2); FEMA DRF, Corps, CDC, NIH, NSF, CPB, USF and EOIR are rows marked unstated | Bring the eight stances to Espen on one sheet in stage I, each with its cost (`stances.py --options`). On budget authority, restoring CDC and EOIR to FY2024 costs nothing (their authority stays above FY2024 in real terms while outlays fall) |
| WS-045 | Insights, Schema 3 | Program groups for the footprints and named programs | done | R24.3b, #552 (`groups.csv`, `PRG-FOOTPRINT-*`) | — |
| WS-046 | Insights, Schema 4 | Tax expenditure layer beside receipts, never in totals | owed, work item | R24.6 in `budget-model-unification.md` part 5; board route step 2 lists it as still to do, with no worker named | Scope R24.6 after R24.3a/R24.4b; it also prices C6-C9 |
| WS-047 | Insights, Schema 5a | OMB-to-CBO account crosswalk | done | R24.3b, #552 (`crosswalk.csv`, `crosswalk-unmatched.csv`) | — |
| WS-048 | Insights, Schema 5b | Crosswalk follow-ons: NIH institute mix by year; Medicare receipts line by line | owed, small | `account-mapping-review.md`: "NIH's institute mix by year was not added: no public source is in the repository"; `PRG-MEDICARE` still carries Medicare whole | Fetch NIH's appropriations history by institute into `library/`, then re-split |
| WS-049 | Insights, §6 cand. C1 | Farm commodity payments (CCC), e.g. cap or means-test | owed, work item | In the `-12-01-21` list; not priced in #605. Tension: Espen declined reversing the 2025 farm increases (`DEC-2026-11-24-03`: "delicately … lead with populism") | Price a populist-framed cap in R07-R17 stage 2 or R24.6 |
| WS-050 | Insights, §6 cand. C2 | Deeper crop insurance reform beyond S09 | deferred on purpose | Not in Espen's `-12-01-21` list; S09 booked (`DEC-2026-11-24-04`) | Revisit only if the packages fall short |
| WS-051 | Insights, §6 cand. C3 | Unobligated FY2025 Homeland Security balances (about $108B of outlays in FY2029-35) | owed, work item | In the `-12-01-21` list (unobligated only); not priced in #605; only IMM-3.07's wall money is booked (at zero) | Estimate the mid-2029 unobligated share; price in stage 2 |
| WS-052 | Insights, §6 cand. C4 | FY2025 defense "Reconciliation" balances | owed, needs Espen | Not in the `-12-01-21` list and never put to Espen; S07/S08 start FY2036 | Fork: price unobligated defense balances like C3, or drop (about $37B in FY2029-35) |
| WS-053 | Insights, §6 cand. C5 | Discretionary defense, whole category (listed for scale) | done | S07/S08 booked (`DEC-2026-11-24-01`, `2-settlement.md`) | — |
| WS-054 | Insights, §6 cand. C6 | Stepped-up basis at death | done | `models/data/budget/receipts/item7-tax-candidates.csv` (R24.6): G6 books $91.6B in FY2040; what lies beyond it (the exemption) is at most $41.6B, an upper bound from JCT's tax expenditure; closed, no booking proposed | — |
| WS-055 | Insights, §6 cand. C7 | Preferential rate on carried interest | done | `models/data/budget/receipts/item7-tax-candidates.csv` (R24.6): booked inside C38 (and HS3 above $1M); JCT has no separate item; closed | — |
| WS-056 | Insights, §6 cand. C8 | Like-kind exchanges beyond S10 | done | `models/data/budget/receipts/item7-tax-candidates.csv` (R24.6): what is left is the deferral kept under the $500K cap (at most $12.2B in FY2040), kept by design (G12.2); closed | — |
| WS-057 | Insights, §6 cand. C9 | Pass-through deduction (199A) | done | `models/data/budget/receipts/item7-tax-candidates.csv` (R24.6): G9 reverses the 2025 law's permanent 199A above $450K; below it, $49.6B in FY2040 (low $42.2B; JCT's distribution), priced, not recommended (`DEC-2026-11-15-03`) | Only if the packages fall short |
| WS-058 | Insights, §5 later work L1 | Check CHIP's halving after FY2029 (CBO convention?) before citing | owed, small | No check found on main | Check CBO's CHIP funding convention; note it in §5 |
| WS-059 | Insights, §5 later work L2 | Allocate FAM-1's replacement of the credits so OUT-01's net shows by account | done | `DEC-2026-12-02-03`; FAM-1 split in `policy-accounts.csv` (#562, fad6689c) | — |
| WS-060 | Insights, §4 later work L3 | Tie state UI administration and DOL training to their accounts | done | #550 (R24.3): LAB-8 → 016-0174; LAB-11/LAB-18 → 016-0179/016-8042 | — |

### Fable notes

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-061 | fable-review-1-findings P5.1 | "Cost to the goals" line on every booking and in the scenario app | done | #573 (`models/tools/goal_cost.py`, `models/data/debt-account.csv`; STANDARDS line 135); #574 app line |  |
| WS-062 | fable-review-1-findings P5.2 | What-if cases: VAT fails, half pass-through, states' payment struck, D2 misses (+ inflation, DEC-12-03-12) | done | #574; `scenario-app-v1.md` item 5 |  |
| WS-063 | fable-review-1-findings P5.2 | "What passed" cases: rules change fails; no 2033-34 revenue | rejected | Espen, DEC-12-03-05: rules change assumed; feasibility set aside this phase (VAT-fails case kept) |  |
| WS-064 | fable-review-1-findings P5.2 | Half pass-through moving revenue, Social Security and take-home together | owed, small | App case moves revenue only (~$127B); RSK-05 names all three; A2 at half not run (DEC-12-04-34; #603 owed list) | Run `take_home_views.py` at half pass-through; carry SS's part into RSK-05/app case |
| WS-065 | fable-review-1-findings P5.3 | One whole-plan risk table | done | #602 (`dossiers/foundations/risk/`, RSK-01-12); DEC-12-04-30 |  |
| WS-066 | fable-review-1-findings P5.4 | Debt path two ways (trust funds set aside) | done | DEC-12-03-04, DEC-12-04-02; `whole-federal-budget.md` "What if the trust funds only broke even" |  |
| WS-067 | fable-review-1-findings P5.5 | Real-resource calendar for R03 | done | MOD-delivery #570/#575/#577; `delivery-capacity/findings.md` part 2 (generated). R03's sequence itself still "Queued" in `strategy-review.md` |  |
| WS-068 | fable-review-1-findings P5.6 | Decision sheet with debt/household effect; split accounting from commitments | owed, small | In flight: process branch (`charter/decision-sheet.md`, three shelves; DEC-12-04-06, -14, -36) | Merge line item 2 (Espen's label) |
| WS-069 | fable-review-1-findings P5.7 | Refresh SS-2..SS-5 labels in `funds-ss-provisions.csv` | owed, small | In flight: process branch f00e404 (MOD-budget 0.16.3) | Merge with process branch |
| WS-070 | fable-review-1-findings P5.7 | Rebuild the tax-stack table on current law | owed, needs a booking | `stack-2026-11-16.md` not rebuilt; stack repriced in R07-R17 (#605 draft) | Rebuild the table in R07-R17 stage 2 |
| WS-071 | fable-2b-design line 5 | Fable 2b reviews the Opus scenario-app draft later | owed, work item | Never ran (see D2) | See D2 |
| WS-072 | fable-2b-design P1/P2, stage 1 | Debt account; cost line on PRs and sheet options | done | #573; STANDARDS lines 132-136 |  |
| WS-073 | fable-2b-design P3, 2.5 | Checkpoints (FY2035/40/45/50) on the panel | owed, needs Espen | In flight: #605 Q R07-R17.5 (FY2040, FY2050 only) | Espen answers #605 Q5; add to debt account in stage 2 |
| WS-074 | fable-2b-design 2.5 | `5-budget-process.md` 3.1 target (G20 B path drawn for 110%) moved to the new line | owed, needs a booking | Not changed; #605 Q5 proposes it | Update with the chosen package |
| WS-075 | fable-2b-design P4, 2.6 | R07-R17 in two parts: repay 3.3 points, then the rest | owed, needs Espen | Reshaped by DEC-12-04-27 into 2-3 complete packages; #605 draft | Espen picks a package; debt account balance goes to zero at booking |
| WS-076 | fable-2b-design P5, stage 3 | Risk table in FY2056 points, A2 map, four inflation rows | done | #602 (`risks.csv`, `a2-dependencies.csv`) |  |
| WS-077 | fable-2b-design 3.5 | Size RSK-09 to RSK-12 (workers, price pressure, fixed dollars, VAT/carbon price step; restore dropped VAT price-rise row) | owed, work item | `risk-register.md`: four rows "not sized" | Size RSK-09/10 from MOD-delivery; RSK-11 after indexation list; RSK-12 with the bias audit |
| WS-078 | fable-2b-design 3.5 | Deferral list (RSK-10's backup) | owed, work item | Named only; no list exists | Rank deferrable starts from `delivery-capacity/findings.md` |
| WS-079 | fable-2b-design 3.3 / DEC-12-04-30 | Re-run RSK-02 (wealth tax) and RSK-04 (joint yield) on current bookings | owed, needs a booking | Still stage G step 7 figures; #605: stage 2's first step | R07-R17 stage 2 |
| WS-080 | fable-2b-design stage 3 (Codex on #602) | Register and app read the committed, not rebuilt, budget | done | Done in #631 (RF-534): `run-all.sh` passes `--budget "$BUILD/whole-federal-budget.csv"` to both the app builder and `risk_register.py` | None |
| WS-081 | fable-2b-design P6, 4.2 | Merge strictly one at a time | done | DEC-12-04-05, DEC-12-05-04; sessions skill line 162 |  |
| WS-082 | fable-2b-design 4.2 | Ask for the label last, "checks green at `<head>`" | owed, small | Not in STANDARDS or sessions skill (`ready` needs approved + current only) | Add the green-checks condition to the lead's label ask |
| WS-083 | fable-2b-design 4.2 | Reviewer waits for green on generated-file PRs; states "version rule checked" | owed, small | Not in the reviewer brief | One line in the sessions skill's reviewer section |
| WS-084 | fable-2b-design 4.2 | One command for the four-file version bump | owed, work item | No helper on main | Small models tool; tier 2 |
| WS-085 | fable-2b-design 4.2 | Fingerprint only files a model opens | owed, work item | `models/schema/README.md` unchanged | Change result headers, or a toolkit-rule exemption (tier 3) |
| WS-086 | fable-2b-design 4.2, small fix 3 | "Not a source" rows out of the inputs folder | done | #579 (`models/bookings/decided-revenue-not-a-source.csv`) |  |
| WS-087 | fable-2b-design P7/P8, stage 4 | Three shelves; rules-in-force page; decision-status column | owed, small | In flight: process branch (`charter/rules-in-force.*`, `decision-status.csv`) | Merge line item 2; add rows through DEC-12-05-04 |
| WS-088 | fable-2b-design P8, stage 5 | Espen's one-screen page | owed, small | In flight: stage5 branch a1c3290 (`state-of-the-plan.md`), inside indexation branch | Merge line item 3 |
| WS-089 | fable-2b-design 4.5, small fix 10 | Trim the board | done | #603 (but see open-review item 4) |  |
| WS-090 | fable-2b-design 4.3 | "Session cost at done" line per PR | owed, needs Espen | Not decided or scheduled | Fork: add the line to every PR, or not |
| WS-091 | fable-2b-design 4.5 | Decision log one file per month | owed, work item | DEC-12-04-29 item 22, after the 2b stack | Split after process branch merges; teach the ID checker |
| WS-092 | fable-2b-design 4.5 | Headline-figures file; stale-figure check on board and READMEs | owed, work item | Not scheduled | Scope with the ranges work (DEC-12-04-29) |
| WS-093 | fable-2b-design small fixes 1-4, 6 | Supersede cushion; gate goals; register rows; shallow clone; HLT-7.17 half | done | DEC-12-04-01; #579; #580 |  |
| WS-094 | fable-2b-design small fix 5 | Settlement part 5/part 9 point at generated pages | owed, small | In flight: stage5 branch a1c3290 | Merge line item 3 |
| WS-095 | fable-2b-design small fix 7 | A2 at half pass-through | owed, small | Same as P5.2 row above (DEC-12-04-34) | Same |
| WS-096 | fable-2b-design small fixes 8, 11 | SS labels; B3 18.3% vs 18.1% in log | owed, small | In flight: process branch f00e404 | Merge line item 2 |
| WS-097 | fable-2b-design small fix 9 | Indexation list | owed, small | In flight: indexation branch (`dossiers/foundations/risk/indexation-list.*`) | Merge line item 3 |
| WS-098 | fable-2b-design small fix 9 / DEC-12-04-33 | Settle 11 fixed, then 213 unstated amounts | owed, work item | #603 owed list; waits on the list | Dossier by dossier after the list merges; check growth before marking |
| WS-099 | fable-open-review 1 | Close the debt gap first, as 2-3 packages | owed, needs Espen | DEC-12-04-27; in flight #605 draft (P1-P3) | Espen chooses; stage 2 books |
| WS-100 | fable-open-review 2 | Outside-review packets for three numbers | deferred on purpose | See D3 | See D3 |
| WS-101 | fable-open-review 2 | Second-vendor review of booking PRs | done | DEC-12-04-28 item 20 (practice); Codex on #573, #574, #602 |  |
| WS-102 | fable-open-review 3 | Ranges beside headlines; round in text | owed, work item | DEC-12-04-29 item 21: "after the risk register merges"; #602 merged Dec 5, so unblocked | Schedule now |
| WS-103 | fable-open-review 3 | Margin on the debt goal | owed, needs Espen | In flight: #605 Q2 (3 points recommended) | Espen answers |
| WS-104 | fable-open-review 4 | Former sessions off the board entirely | owed, small | `PROGRESS.md` lines 64-104 still list ~40 former sessions | Next board PR moves them to Git history |
| WS-105 | fable-open-review 4 | Split the log; 15,000-word reading budget with a check | owed, work item | DEC-12-04-29 item 22 | After process branch |
| WS-106 | fable-open-review 4 | `toolkit.csv` notes into model changelogs | owed, work item | Not scheduled | Fold into the version-bump helper work |
| WS-107 | fable-open-review 5 | Booked FY2040 dollars by spec level (L1-L3) | owed, work item | DEC-12-04-29 item 23, after the 2b stack | Generated table, in step with ledger and app |
| WS-108 | fable-open-review 6 | Plain "state of the plan" brief | deferred on purpose | DEC-12-04-27 (follows R07-R17); route step 4 | After the package is booked |
| WS-109 | fable-open-review 7 | Fast check path | done | #591 |  |
| WS-110 | fable-open-review 8 | Finish leaving `legacy/` | deferred on purpose | DEC-12-04-29 item 26 "Later" | Draft the audit brief (D4) |
| WS-111 | fable-2a-workforce-design stages 1-5 | MOD-delivery: supply, demand, institutions, limits, economy, prices, findings, R03 calendar | done | #570, #575, #577, #584, #597, #598; `delivery-capacity/findings.md` |  |
| WS-112 | fable-2a-workforce-design "what comes out" 3 | Recommended plan changes, decided Dec 4-5 (DEC-12-04-15 to -26, -37 to -45, -50; DEC-12-05-01, -03) | owed, needs a booking | Each says "not booked; needs a budget rerun"; in flight #604 (dossier text), #606 (options), #605 unbooked list | Book with the chosen R07-R17 package |
| WS-113 | fable-review-brief Session 1 | Assessment | done | #564 |  |
| WS-114 | fable-review-brief Session 2 | Design, then staged build | owed, small | Designs #566, #572; stages 1-3 #573, #579, #602; stages 4-5 in flight (rows above) | Merge line items 2-3 |
| WS-115 | fable-review-brief lead prep | Facts page, sealed views, board fixes | done | #563 (facts page "frozen" note in flight, #608) |  |
| WS-116 | fable-review-brief / DEC-12-03-11 | Estimation-bias audit as its own Fable session | done | #623 (`dossiers/foundations/notes/estimation-bias-audit.md`) | Espen answers memos M1-M4 with the #605 packages |
| WS-117 | fable-energy-review Next 1 | Run MOD-delivery on the demand world | done | DEC-12-04-49; #597, #598; DEC-12-05-01, -03 |  |
| WS-118 | fable-energy-review Next 2 | Berkeley Lab's June 2026 data-center update into library and register | owed, small | Library has only the Dec 2024 report (SRC-4406, SRC-4409) | Catalog entry + EV-CLP row |
| WS-119 | fable-energy-review Next 3 | Source the interconnection-reform figures, then a lever | owed, work item | `energy-demand-response.md:126` unsourced; DEC-12-04-47 makes interconnection a goal | Find sources; then design the lever |
| WS-120 | fable-energy-review Next 4 | Recount the 2026 build from EIA's December inventory | deferred on purpose | Dated: ~late Feb 2027; test in `test_energy.py` | Board/scheduled reminder for March 2027 |
| WS-121 | fable-energy-review flagged | Builder's lines credited early in results of record | deferred on purpose | DEC-12-04-48: fixed when the demand world replaces them | With that replacement |
| WS-122 | fable-energy-review flagged | ~100 GW of batteries added in 2026 | owed, work item | MOD-energy MODEL-CARD known limit | Fix at next engine rebuild |
| WS-123 | fable-energy-review part 3 | Demand world becomes the results of record ($163B → ~$118B) | owed, needs a booking | Prereqs: delivery run done; library entry owed | After the library entry, in R07-R17 or a clean-power booking |
| WS-124 | fable-energy-review part 3 | Version header on the results of record | owed, small | No header yet | Next MOD-energy version |

### B3 levers memo (`fair-financing/memos/B3-levers.md`)

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-125 | B3-levers, chosen | Move B3's line to 3% (9.6%, goal met) | done | DEC-12-04-08; #582 (`household_distribution.py`; `goals.csv` b3 9.6) |  |
| WS-126 | B3-levers option 1 | Bigger childless EITC | rejected | Memo: "Not a B3 lever" (most losers earn too much); not chosen |  |
| WS-127 | B3-levers option 2 | Worker credit for workers without a child (10.0%) | deferred on purpose | DEC-12-04-08: no lever needed at 3% | Re-price as a B3 guard if Espen picks fork 3(b) in #605 |
| WS-128 | B3-levers option 2L | Larger worker credit (meets both readings; 0.64% of GDP) | deferred on purpose | DEC-12-04-08 | Same |
| WS-129 | B3-levers option 2s | Smaller worker credit | deferred on purpose | DEC-12-04-08 | Same |
| WS-130 | B3-levers option 3 | Health-contribution allowance for households without a child, from 2035 | deferred on purpose | DEC-12-04-08 | Same |
| WS-131 | B3-levers option 4 / rec 3 | 2s + allowance (memo's lean if a lever is worked up) | deferred on purpose | DEC-12-04-08 | Same; #605 "leans (b), priced in stage 2" |
| WS-132 | B3-levers option 5 | Wider C2 + doubled VAT rebate | rejected | Memo: not a B3 lever; narrow C2 kept (DEC-12-01-07) |  |
| WS-133 | B3-levers rec 1 / Q1 | Settle the reading window first | done | DEC-12-04-07: FY2030-39 average |  |
| WS-134 | B3-levers rec 2 / Q4 | Weigh B3 against the debt goal; choose with R07-R17 | owed, needs Espen | In flight #605: every package crosses B3 (P1 20.1%, P2 14.9%, P3 13.8%); fork 3 (accept / guard / change line) | Espen answers #605 fork 3 |
| WS-135 | B3-levers follow-ups | `goals.csv` pass cell blank; log's 18.3%; gate thresholds (DEC-12-04-36) | owed, small | In flight: process branch 094ff550, f00e404 | Merge line item 2 |
| WS-136 | B3-levers "why" | FY2035-39 reading never re-run on the 3% line (22.1% was on 2%) | owed, small | `household-distribution.md` gives FY2030-39 only; #605 notes P3 "flattered" by the window | Report the FY2035-39 figure beside the headline for #605 |

### Proposed outcome targets (`charter/outcome-targets-proposed.md`)

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-137 | Targets 1 (OUT-01-T1) | Child SPM poverty ≤8% in 2035 (milestone 10% by 2031) | done | #716: `models/tools/household/poverty-2035.md`, MOD-household on 2035's households: 8.8% of children with every piece the model applies (9.8% if the child benefit reaches only today's filers), against 14.2% under current law; misses 8% by 0.8 point before housing's vouchers and the other pieces it lists; its child care and single-plan steps are upper bounds | A review trigger, not a gate (`DEC-2026-12-04-07`): for the board. The 2031 milestone is not run |
| WS-138 | Targets 2 (OUT-03-T1) | Uninsured ≤2% in 2036 (milestone 5% by 2032) | done | #716: MOD-health-coverage 0.4.0 tracks it (`results.md`, "The uninsured share, tracked"; 2032 terms): endpoint 1.0% (0.0-3.0%), staged path 3.9% in 2032; with states holding 10-50% of Medicaid enrollees out of the opt-in, 1.2-1.9% (3.2-3.9% at the range's top) |  |
| WS-139 | Targets 3 (OUT-04-T1) | 40% of very low-income renters assisted in 2040 (35% in 2036) | done | #716: MOD-housing 0.2.0 `pool_share`: with the pool growing at 0.37% a year (halfway between flat and household growth), 34.5% in 2036 and 39.3% in 2040, both just short; flat, 36.2% and 41.8%; growing with households, 32.9% and 36.9%. Stage 2 capped at 810,000 in this output | A review trigger, not a gate: for the board. `reach` still prints stage 2 uncapped (the model's owner) |
| WS-140 | Targets 4 (OUT-05-T1) | Emissions goals with the plan's path (29/43/67%) as review floor | done | Adopted. Measured: `models/tools/energy/results.md`, rebuilt by `run-all.sh` |  |
| WS-141 | Targets 5 (OUT-11-T1) | B3 ≤10% (3% line, FY2030-39) | done | Adopted. Tracked: `goals.csv` b3 9.6; gate watches it |  |
| WS-142 | Targets 6 (OUT-03-T2) | Care jobs: 80% of 2.8M filled by 2040, all by 2045 | done | #716: MOD-delivery 0.17.0 `outcome_care_jobs`: central 66% in 2036, 90% in 2038, all in 2040 (met); stress, against an 8.8M need, 23% in 2040 and 39% in 2045. The 2040 and 2045 readings are the same on today's dates |  |
| WS-143 | Targets 6 milestone | Child-care workers ≥2.1M by 2033 | owed, needs Espen | Proposed, not carried into `outcomes.md`; DEC-12-04-15 moved the child-care date to 2037-38 | Fork: drop the milestone, or restate it for 2037-38 |
| WS-144 | "How used" 1 | Bookings and R07-R17 options report their effect on the six | owed, small | #605 reports B3, D3, A2, F2 only; `goal_cost.py` has no outcome lines | Add the six (or "no model yet") to #605 stage 2 |
| WS-145 | "How used" 3 | Missing models named as a board step | owed, work item | Not on the board's owed list | Add child poverty 2035 and renter share to the WS list |
| WS-146 | ID table | Target IDs join PLAN section 4's ID table | owed, small | `charter/PLAN.md` section 4 lists `OUT-01` only | Add `OUT-xx-Tn` row |
| WS-147 | Note on sources | Release dates and occupation codes checked before first read | owed, small | `outcomes.md` line 41 | Check agency pages; add library entries |

### Planned reviews

| ID | Source | Workstream | Status | Where handled | Next step |
| --- | --- | --- | --- | --- | --- |
| WS-148 | DEC-12-03-09, -11 | Estimation-bias audit (its own Fable session; defense and health caps, $4.9T pre-2025 scores, inflation response) | done | #623 (`dossiers/foundations/notes/estimation-bias-audit.md`) | Espen answers memos M1-M4 with the #605 packages |
| WS-149 | fable-2b-design line 5, part 6 "Later"; DEC-12-03-11 | Fable critique of the Opus scenario-app draft (#574) | owed, work item | Never ran: #574 has only the standing reviewer and Codex; Fable 2b archived; open questions in `scenario-app-v1.md` "For Fable 2b's critique" | Brief a Fable session before R24.4b starts |
| WS-150 | DEC-12-03-11 | Fable critiques other Opus drafts (B3 memo, targets, #605 packages) | owed, needs Espen | None critiqued by Fable; only the app was named | Fork: Fable critique of #605 before Espen chooses, or not |
| WS-151 | DEC-12-04-28 item 19 | Outside-review packets: health cost/financing, pass-through, states' payment | deferred on purpose | Decision says prepare them for Espen to keep; #603 owed list: "wait for later at Espen's word". None exist | Confirm the timing with Espen; then one session per packet |
| WS-152 | DEC-12-04-28 item 20 | Second-vendor review of money-booking PRs | done | Practice, not a gate rule; Codex on #573, #574, #597, #602 |  |
| WS-153 | DEC-12-04-29 item 26 | Brief for an independent `legacy/` audit | owed, small | On #603 owed list; no brief on main or branches | Draft the brief (incorporated / addressed / rejected / ignored / not yet) |
| WS-154 | DEC-12-04-29 item 26 | The `legacy/` audit itself (Codex or Gemini) | deferred on purpose | "Later"; Espen runs it outside the process | Espen hands the brief over |
| WS-155 | DEC-12-04-30 | RSK-02 and RSK-04 re-runs | owed, needs a booking | See A | R07-R17 stage 2 |
| WS-156 | `budget-model-unification.md` part 5 | R24.7: review, coverage audit and release assessment | owed, work item | Board route step 2 lists it; R24.3a-R24.6 come first | After R24.6 |
| WS-157 | Espen, Nov 30; route step 5 | Stage boundary review: outcomes and 2050s goals refresh | deferred on purpose | #603 route step 5 | After R07-R17 and stage H |
| WS-158 | DEC-11-25-19; route step 4 | Espen's review before any full public release (H11) | deferred on purpose | #603 route step 4 | After the front door is rebuilt |
| WS-159 | Espen, Nov 30 (Gemini) | Resolve each Gemini finding "in time" | owed, small | In flight: review ledger #609 | Merge #609; work its rows |
| WS-160 | fable-2a-workforce-design part 4 | History checks on MOD-delivery | done | #577 (`findings.md` "How far to trust it") |  |
| WS-161 | DEC-11-24-14, -17 | Fiscal path review and strategy memo | done | `fair-financing/4-fiscal-path.md`, `6-strategy-memo.md` |  |
| WS-162 | fable-energy-review Next 4 | 2026 build recount (Feb 2027) | deferred on purpose | See A | See A |
