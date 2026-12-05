# Project 2050: progress board

Role: the live status of the plan (`charter/PLAN.md`, section 6): who is working, what is in motion, where each dossier stands, what comes next, known gaps and open questions for Espen. Only the lead edits it, folding in the "For the board" notes from workers' PRs (`DEC-2026-11-12-03`). Status: current. It holds no history: finished work is in Git and the PRs, decisions are in `charter/decisions.md`, and rules are in `charter/STANDARDS.md`.

Updated December 5, 2026, about 15:50 UTC, by the Claude lead `session_01UQzgBw6nLUUC84Vch71h1T`. The [strategic review register](../dossiers/foundations/fair-financing/strategy-review.md) tracks proposals R01–R24; no policy alternative in it is adopted. **Nothing owed lives only in a chat:** every open item is in "Owed" below or in the review-findings ledger (`dossiers/foundations/notes/review-findings-ledger.md`, once its PR merges).

## Standing sessions

| Role | Session | Title | Since |
| --- | --- | --- | --- |
| Lead | `session_01UQzgBw6nLUUC84Vch71h1T` | Project 2050: lead | December 5, about 03:13 UTC (handover from `session_01UQzgBtFxuPjroTM9A3Dphh`) |
| Reviewer | `session_01UQzgBtNKtpn6mZv5V184EU` | Project 2050: reviewer | December 5, about 03:23 UTC; task `trig_014AEiNW13ypTaRfYyVMFy5q` (minute 32, every three hours) |
| Strategy | none live (`session_01UQzgBuA3EdnR7Dx4kUq1un` is archived) | | |

### Lead picture: December 5, about 15:50 UTC

- **Whole budget, unchanged:** FY2040 overall deficit $2,303.8B (4.25% of GDP); public debt 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`DEC-2026-12-03-01`), with a 5-point margin: aim for under 95% (`DEC-2026-12-05-11`). Nothing is booked until R07-R17's package is chosen (`DEC-2026-12-04-27`). With the decided-but-unbooked list and the estimation-bias audit's central corrections, the starting point is about 121.3% in FY2056 (#605, #623).
- **Pace:** up to five Claude sessions at once until Monday, December 7 (`DEC-2026-12-04-05`); PRs merge one at a time (`DEC-2026-12-05-04`). Practice learned today: while a labeled tier-3 PR is in its final checks, routine approvals and merges wait until it lands (#615 restarted its checks three times); PRs are brought up to date only when approved and the gate asks (each update spends Codex review quota, which ran out this morning).
- **Merged December 5:** #596-#604, #606-#617, #623, #626, #628, #629 (tier 3: #601, #610, #611, #615, #626). Decisions on main through `DEC-2026-12-05-28` (Espen's December 5 page, https://claude.ai/artifact/KZXzmacp8GVffznf4hrRix).
- **Infrastructure:** the lead and several workers stopped at about 05:20 UTC in a restart (four hours lost); work since is pushed as it goes.

#### Where we are in the plan, and the route back to the stages

The plan's stages (`charter/PLAN.md` section 6): A to G are done; stage G closed November 24 (`DEC-2026-11-24-10`). Stage H ran H1-H8 before the strategic review (R01-R24) and the Fable reviews took over from November 30; that review is stage G's re-run. **The route back, confirmed by Espen (`DEC-2026-12-05-26`); the project is on step 1, with steps 2 and 3 running beside it:**
1. **Clear the merge line:** the review-fix batch, Fable 2b's indexation branch.
2. **R24:** the model-ledger contract (R24.3a), the app's full-recompute path (R24.4b) and the account-coverage measure, in progress; then R24.5 (the ledger as the model's base, `DEC-2026-12-01-22`), R24.6 (receipts by source and tax expenditures), R24.7 (review), and the scenario app v2 from the Fable review (#628).
3. **R07-R17: book the debt package.** Espen chose no package of P1-P3: no VAT at those levels, trim ambitions instead (`DEC-2026-12-05-10`). P4 and its trim menu (#627) are being revised; then a decision page; then stage 2 books the chosen set.
4. **Stage H resumes:** H10 (toolkit page), the front door on the new figures, the public "state of the plan" brief, then H11, the release, after Espen's review (`DEC-2026-11-25-19`).
5. **Stage boundary review with Espen:** the outcomes and 2050s goals refresh.
6. **Stage I** (wave two: education and transportation to L3).

#### Active sessions (all report to the lead)
- **Reviewer** `session_01UQzgBtNKtpn6mZv5V184EU` (since 03:23 UTC), task `trig_014AEiNW13ypTaRfYyVMFy5q`.
- **P4 revision worker** `session_01UQzgBtH87cW7xvomJ8s3tP` (#627, branch `claude/r07-r17-trims`): net the health, education and leave funds' financing; the rate-hold option; B3 rerun with the AI-4, LAB-9 and LAB-10 trims; the D2 result (the trims add to D2 at about 97%; an achievability risk, not a double count); an account-mapping file for every trim.
- **R24 worker** `session_01UQzgBu5Z7xQH1NzMVPVarg` (branch `claude/r24-contract-recompute`): CONTRACT.md with the mapping-file shape, the coverage measure (outlays 78.6 / 87.7 / 89.0% in FY2030 / 2035 / 2040; receipts 95.7 / 96.7 / 97.3%) and its allow-list test; the recompute path with the Fable review's eight points.
- **Review-ledger worker** `session_01UQzgBvjK1u65mSEHPw3S6s`: the small-fix PRs (#618-#622, #624, #625) through review and merge.
- **Fast-checks worker** `session_01UQzgBvScAq4MsUdvvVKAHL` (idle): item 3, parallel booking checks, after Fable 2b's indexation branch; Codex's P2 on the alert's issue lookup with the next `main-checks.yml` change.
- **Finished, nothing unpushed; Espen may archive:** the December 4 follow-ups worker (`session_01UQzgBtP1pKpv8i48Q8Ux8E`), the first R07-R17 worker (`session_01UQzgBswj3nBZHaZPFGygve`, retired past 600,000 tokens), the estimation-bias audit (`session_01UQzgBtXhwf1PW1y59Daoo1`), the Fable scenario-app review (`session_01UQzgBuxUkVz3nvwCFb8Gpb`), the Fable MOD-delivery session (`session_01UQzgBwTK82ZdaxQWFzMRvU`), the delivery worker (`session_01UQzgBtTfNCtpWujED9FBLp`).

#### Merge line
1. The review-fix batch, one at a time as the reviewer approves.
2. `claude/fable-2b-indexation`: the lead merges main, reruns the full checks and opens its PR.
3. #627, P4 (revised), then the R24 PR.

#### Waiting on Espen
- The P4 decision page, once #627 is revised and reviewed: the VAT ceiling, each trim yes or no (with its accounts), the rate-hold option, and the scenario app's five v2 questions (#628).
- Question 19's trial of a Claude Code project after this weekend: the lead recommends the small-fix stream (`DEC-2026-12-05-27`).

#### Owed (the lead's list; each item names its owner)
- **Every priced row maps to the account record** (Espen, December 5): new costings carry a `*-accounts.csv` file in the contract's shape, and coverage must not fall (R24 worker; P4 worker; every booking).
- **Decided, to be written in:** `DEC-2026-12-05-17` RSK-08's backup and `-18` the long-term care risk row in the risk register (lead); `-19` to `-24`, `-28` into their dossiers (a worker, after the package is chosen, with their costs booked in stage 2); the risk register's "part 4" → "part 3" (lead, with the next register change).
- **The F2 escalation gap** (Codex on #611; ledger RF-543): the gate compares only F2's aggregate pass flag; until goal_cost.py exports each crossing, the lead reports F2 changes to Espen by hand.
- **December 4 decisions, not yet done:** the take-home test at half pass-through (`-34`); the decision log split by month, the FY2040 table by specification level and ranges beside headlines (`-29`); the outside `legacy/` audit brief (`-29`, item 26); the 11 fixed and 213 unstated amounts (`-33`, after the indexation list).
- **Everything else** owed is in the review-findings ledger (`dossiers/foundations/notes/review-findings-ledger.md`, RF and WS rows); the ledger worker keeps it current.

#### Scheduled
- The lead's safety net (send_later), re-armed every three hours. The outgoing lead's `trig_01Kyorafm489zQGGo7Hnx9so` and the old reviewer's `trig_01AyXy5gNqCupPB8ScPQeVmi` are disabled, not deleted.
- Espen's decision pages (artifacts, db-backed): December 4, https://claude.ai/artifact/77S1MYLsFwgrLssbVd5Cvg (`DEC-2026-12-04-12` to `-45`); December 5, https://claude.ai/artifact/KZXzmacp8GVffznf4hrRix (`DEC-2026-12-05-10` to `-28`).

**Former standing sessions** (the most recent; earlier ones are in this file's Git history):
- Reviewer `session_01UQzgBtpJajrmLHgMpFooya`: PRs #584 to #601, December 4-5 (handed over at about 619,000 tokens; its task `trig_01AyXy5gNqCupPB8ScPQeVmi` is disabled; no outstanding change requests).
- Lead `session_01UQzgBtFxuPjroTM9A3Dphh`: December 4-5. It covered the #583 handoff and the reviewer handover; #584 to #595 one at a time (the delivery follow-up, small fixes, the open review note, BAAJA's sources and two-path run, the TANF memo and the democracy act in 2029, the energy demand world with Fable's review, the fast check path); Espen's decisions `DEC-2026-12-04-46` to `-51` and `DEC-2026-12-05-01`, `-02`; Fable 2b's stack prepared; the retirement of Fable 2b, the Opus worker and three finished workers. It handed over at about 575,000 tokens; #601 went to the new lead and merged December 5.
- Worker Opus `session_01UQzgBuAworov7WweEYWCGi`: December 4; #584, #588 and the energy demand world (#595, finished by the delivery worker); archived, nothing unpushed.
- Worker `session_01UQzgBtN42Xw9GyWDVnyKdq`: December 4-5; the TANF memo (#590) and the democracy act in 2029 (#592); archived.
- Worker Fable energy review `session_01UQzgBtkwBrrfhLFBRr2PFA`: December 4; reviewed MOD-energy 0.2.0 and released 0.2.1 on `claude/fable-energy-review`; archived, nothing unpushed.
- Reviewer `session_01UQzgBwHy3UhanMGa3GZNFY`: PRs #516 to #583, November 28 to December 4 (handed over at about 674,000 tokens, Espen's go-ahead; its task `trig_01My8qHrKCeXthZgXFvaUJtR` is disabled; no outstanding change requests).
- Worker Fable 2b `session_01UQzgBu7vFUnGrzBJe8RrXA` (tools and process design): December 3-4, #573 and #579 merged; retired and archived at about 768,000 tokens at Espen's request, nothing unpushed; its held branches are on the merge line above.
- Worker `session_01UQzgBuoWkMpSLs38YjKZYk` (household standard and D3/C booking): archived December 4; its three unpushed commits were for #558, closed unmerged and replaced by #559, and the FY2030 transition-help figure they touched is settled by `DEC-2026-12-02-06`.
- Lead `session_01UQzgBvJmt1jGqGGnjevmk7`: December 3–4. It covered #565–#582 (the debt account and cost-to-the-goals line #573, MOD-delivery stage 2 #575, the scenario app #574, the states' payment #576, delivery stages 3–5 #577, Fable reviews 2a and 2b, the December 4 decision rounds #578 and #581 (`DEC-2026-12-04-01` to `-45`), B3 at 3% #582), the BAAJA resources and two-path run, and this handoff (#583). It handed over at about 765,000 tokens.
- Lead `session_01UQzgBuUdwPQcHRttN1FE4N`: December 1–3. It covered the December 1 handoff (#548); R24.3 and its follow-ups (#549–#553); the household goal round and its bookings (#554, #556, #557, #559; #558 closed unmerged); the DEC rounds #555 and #560 (`DEC-2026-12-01-15` to `DEC-2026-12-02-07`); the model sync #561 and the queued bookings #562; the pause and Fable review 1 (#563, #564); Espen's December 3 reactions and decision sheet, recorded in this PR (`DEC-2026-12-03-01` to `-12`); and the start of the Opus follow-up worker and Fable session 2a. It handed over at Espen's request.
- Lead `session_01UQzgBu4jzutnnWCKAU1Hu5`: November 30–December 1. It covered R22 steps 1–4 and the bookings #529 and #543 (memo 8 A, G31 option 2+ with G11, G31.2 B, G32 D placeholder, the leave fix); R24.1 (#533) and R24.2 (#544–#546); R04–R06 (#539–#542); the household goal answers (A2, B3, C1 with a narrow C2, D3, E, F2, G); and board PRs #528, #531, #534, #537, #538 and #547. It handed over at about 715,000 tokens.
- Lead `session_01UQzgBvwWV1mQ7d8RA8Jnnp`: November 22–28 and November 30. It covered stage G batches 2–4 and steps 6–13 (G16–G30 decisions; #489–#516, including the G24 B booking in #516 and the booking principle `DEC-2026-11-28-01`); stage H steps H1–H8 and the H9 Figma branch; the reviewer handover of November 28; the handback to the Codex interim lead (#517 comment); taking the lead back on November 30 (#526, #527); and starting R22. It handed over at about 707,000 tokens.
- Interim lead `codex interim-lead-root-2026-11-28`: November 28–30, while Claude's weekly usage was exhausted. It authored #517–#524 (whole-budget-first reporting, the FY2029 timing record, distinct-Codex-session review policy, SS-1's donut closure completed in #520, the borrowing bridge, chat-analysis preservation, R24 scope, the child-benefit reconciliation); a separate Codex author wrote #525 (demographic reference layer). Interim Codex reviewers `/root/pr_review_517_518`, `/root/review_current_heads` and `/root/review_archive`. Handoff: #525 comment 7281426841.
- Reviewer `session_01UQzgBurqAxkxJQRyuMUoJS`: PRs #477–#515, November 22–28; Claude lead handoff on #517 reports its task `trig_01ATmh4cfjb68QEUEDkZqzMH` disabled.
- Reviewer `session_01UQzgBsz7AmuN929K624Sqq`: PRs #463 to #476, including stage G's milestone review (#470) and step 4b (#474, #476); November 20, about 07:39 UTC, to November 22, about 17:00 UTC (handed over at about 700,000 tokens; no outstanding change requests; its task `trig_014dea9kWXzAguJempZWBHP8` is disabled). Its open nit on #476 (G14 C's FY2037-39 saving) goes to step 7.
- Lead `session_01UQzgBwqj1BCV4KoMDXRPJ4`: November 20, about 07:36 UTC, to November 22, about 17:00 UTC. It covered the #462 handoff and the reviewer handover; stage G steps 1 to 5 and 4b (#463, #467 to #470, #474, #476); Espen's stage F boundary review and stage G batch 1 (`DEC-2026-11-20-01` to `-14`; #466, #472, #473), including no VAT and the whole-budget scan; and batch 2's page. It handed over at about 580,000 tokens.
- Reviewer `session_01UQzgBwGTm3mruV2ViUEzK3`: PRs #435 to #462, including both stage F milestone reviews, the L3 re-checks and both bookings; November 18, about 13:10 UTC, to November 20, about 07:39 UTC (handed over at about 770,000 tokens; no outstanding change requests; its task `trig_01JdRazwaPFh8D61ikwRqgxA` is disabled).
- Lead `session_01UQzgBuMcmHyeUieX6L7N5a`: November 18, about 16:22 UTC, to November 20, about 07:40 UTC. It covered the #449 handoff; Espen's standing permissions; the work and democratic renewal revisions, confirmations and close-outs (#450 to #458); both bookings (#459 work, #461 democratic renewal, with `DEC-2026-11-18-32` re-asked and confirmed); and stage F's close. It handed over at the stage boundary, at about 440,000 tokens (lineage depth 5, so Espen starts the successor).
- Lead `session_01UQzgBxMXt5wQiUQcr1VzGN`: November 18, about 13:08 to 16:15 UTC. It covered the #435 handoff, the reviewer handover, sections 9 and both milestone reviews (#436, #438 to #440), every L3 blocker fixed (#441 to #447), the 17-item decision sheet, Espen's answers and the record worker, and this handoff (#449). It handed over at about 650,000 tokens.
- Reviewer `session_01UQzgBvtSvxa73HQqukJRLS`: PRs #426 to #434, including work sections 5 to 8 and democratic renewal sections 5 to 8; November 18, about 04:12 to 13:10 UTC (handed over at about 725,000 tokens; its task `trig_01Ckm86b2mRYWMi9C3N3eHG5` is disabled; no outstanding change requests; archived).
- Lead `session_01UQzgBvpQMB7GHa31T764F5`: November 18, about 03:06 to 13:00 UTC. It covered the #421 handoff; #420 (`-97` to `-99`, Espen's label); the overnight relay through stage F sections 4 to 8 (#422, #424, #426, #428 to #433); the reviewer handover; and the morning decision sheet. It handed over at about 630,000 tokens.
- Lead `session_01UQzgBtVP3Z6H3iuntk8vWW`: November 16-18. It covered the #408 handoff; the merges of #402, #405 and #407 to #419; the gap restatement ($603B); the interactive decision sheets; and Espen's work and democratic renewal decisions (DEC-2026-11-17-01 to -96). It handed over at about 745,000 tokens.
- Reviewer `session_01UQzgBthnBUyyQThmKYgBWb`: PRs #396 to #425, including the stage F decision rounds (#418 to #420) and both section 4s (#422, #424); November 16 to 18 (handed over at about 564,000 tokens; its task `trig_01DDMhKhFdU5hL7hkgCSjqjz` is disabled; no outstanding change requests).
- Reviewer 2 `session_01UQzgBuqcWCcoNaq2Va2cNm` (overnight overflow): #402, #405 and #407, including both re-approvals after merges with main; November 16 (archived at about 20:55 UTC, about 403,000 tokens; no scheduled task; no outstanding change requests).
- Lead `session_01UQzgBuCWpLEvHgx9QKLvwh`: the overnight queue of November 16 (#393 to #407: the health booking and checkpoint memo, stage G groundwork, SS-8's treatment, CAP-7 sizes, stage E's close), the reviewer handover and reviewer 2, stage F's start (work and democratic renewal sections 1 and 2), the handoff (#408); November 15 to 16 (handed over at about 650,000 tokens).
- Reviewer `session_01UQzgBusYq7EeQarR3oDMkB`: PRs #391 to #395; November 15 to 16 (handed over at about 522,000 tokens; its task `trig_018c2d8gcek8n1ZQ4M6NTeot` is disabled; no outstanding change requests).
- Reviewer `session_01UQzgBx43B7FRquuFW8KVpN`: PRs #383 to #389; November 15 (handed over at about 566,000 tokens; its task `trig_015dayWBmo1N7JbL2ED9vQ1r` is disabled; no outstanding change requests).
- Lead `session_01UQzgBseNG9rnTV4o1vPqMq`: the handoff; the reviewer handover; the health financing fresh start (#385), its fix and the physician-rate error (#386), the cost review (#388); Espen's take-home direction and package E's approval; the household-contribution variants (`dossiers/foundations/notes/variants-2026-11-15/`); November 15 (handed over at about 590,000 tokens).
- Reviewer `session_01UQzgBvCR9T87TyoLdLaXdq`: PRs through #382; November 14 to 15 (handed over at about 572,000 tokens, lineage depth 7; its task `trig_01CDJ4kLC3BXeLKRtBxHcMit` is disabled; no outstanding change requests).
- Lead `session_01UQzgBtP7WyFvcizv9UvvFk`: the lead handoff of November 14 to 15 (#381); see the next row for its earlier work.
- Lead `session_01UQzgBtP7WyFvcizv9UvvFk`: the reviewer handover; the merge queue through #362, #372, #374 to #377 (clean power booked and paused: `DEC-2026-11-14-02`, `-03`, memo 8 D); the process rules `DEC-2026-11-14-04`, `-05` (#376); the stage-order line (#379) and the checkpoint-order decision (#380); the financing checkpoint memo started (#378); November 14.
- Lead `session_01UQzgBuP5ZGwT3KENpUcuNd`: the handoff and #335 merged; E-C2, the rebookings, M4 (energy and climate model, two sessions), clean power's milestone review, re-review on MOD-energy and booking at L3 (#359); Espen's decisions `DEC-2026-11-13-09` to `-15` and memo 8 D (#371); the one-at-a-time merge queue; the handoff (#373); November 13 to 14.
- Reviewer `session_01UQzgBxNwxtd5koUq9phZwU`: PRs #332 to #373, finishing with #362; November 13 to 14 (handed over at about 576,000 tokens; its task `trig_019mwEJpZ4HeKBduzE2dM1ae` is disabled).
- Lead `session_01UQzgBuU8feeYuYt6o6GeGK`: the overnight relay of November 13 (#320 to #334: M3 part 2 finished, M1, the stage E checkpoint memo, immigration's small items, option D), the decision document and Espen's November 13 round (#335, DEC-2026-11-13-04 to -08), two reviewer handovers, E-C2 and the rebookings started; November 13.
- Lead `session_01UQzgBwNea5uYV7BMBRB3Ha`: the secure floor and immigration bookings to L3 (#304, #310), Espen's decisions DEC-2026-11-12-16 to -19 and DEC-2026-11-13-01 to -02, the care base under option C (#313), the reviewer handover, M2 (#312), clean power E-C1 (#315, #317), M3 parts 1-2 (#318 to #321); November 12 to 13.
- Reviewer `session_01UQzgBx3GY2ubHn3v5pRWdb`: PRs #323 to #331; November 13 (handed over at about 586,000 tokens).
- Reviewer `session_01UQzgBw6mqUQnF5hz7WbpQH`: PRs #314 to #322; November 13 (handed over at about 712,000 tokens).
- Reviewer `session_01UQzgBxJre9xhzNQVtr5prW`: PRs #284 to #313; November 12 to 13.
- Lead `session_01UQzgBuYpTa4haagP5TUTko`: the charter audit (#290, #291), the board rewrite and restart plan, 0o/0p/0q recorded, secure floor S4 to its booking (#304), immigration I4 and its review, budget inputs #289 and #297; November 12.
- Lead `session_01UQzgBtrMsAhWpEyfRAzn6W`: the care booking and paid-leave ceiling merges (#265, #266), the process rules `DEC-2026-11-12-01` to `-05`, the budget model's B6 remainder (#272 to #282), question 0q; November 12.

## Espen's standing directions (verbatim, still in force)

Moved here from older board notes so they are not lost; each is also acted on in the route or the owed list above.

- Espen, November 30: "i want us to start to bend the deficit lower by FY2040 and onward, but earlier if possible. instead of adding a blunt instrument patch to make that happen now, i think it makes sense to wait until after the budget-wide annual appropriations engine/visualizer/analysis model is up and running" Now steered by the debt goal (`DEC-2026-12-03-01`) through R07-R17.
- Espen, November 30 (on R24): "building a tool to map the full federal budget and allow us to model appropriations adjustments on a fairly fine-grained level (maybe program-level?) does feel like an important need to address at some point, but a pretty complex project. we'll want to see if we can pull data from existing tools like USASpending, etc."
- Espen, December 1: "I think we need to do several structured reviews of existing dossiers and plan materials, to more comprehensively translate them into the logic and model structure in the explorer. I also think, vice versa, there are insights about our plans that can come from inspecting the account and program level spending trajectories hardwired into the explorer and connecting the dots with project 2050 objectives that maybe haven't been described in programmatic schema yet. In the future I would also like a version of the explorer as an app (maybe an artifact in Claude) that I can edit spending levels over time and plot different combinations as scenarios. Continue developing the tool's logic, integration with the rest of project 2050 workflow and materials, and its features and accuracy. Is there a worls where we should evolve the budget model into something unified with the approps account explorer model? Or at least have a workflow and level of interoperability?"
- Espen, November 30: "i'd like to conduct a refresh review of the outcomes ledger and goals for what the country and life in it is to be like by the 2050s." Timing: after the household analysis; it is the stage boundary review in the route above.
- Espen, December 1 (G11, for the debt packages): "yes, add it to the queue for item 7" A bounded option for G11 mark-to-market below billionaires (Wyden's billionaire design is about $0.65T over ten years; a stress test at a lower, unspecified threshold raised about $1.1T before any overlap haircut, `legacy/domains/domain-revenue.md`), counted after the G4 C1 stack cap, with who pays and the legal and valuation risk; it goes in R07-R17's packages.
- Espen, November 30 (the Gemini review): "i'll want to resolve each of the findings from gemini's review in time" The four findings are tracked in the review-findings ledger.
- Espen, December 1 (the explorer's history): "pre-trump levels in this case meant pre-2025".
- Espen, December 5 (reviews): "i just don't want to lose these smaller fixes and edits that these valuable reviews turn up and i worry that we are failing to take action on the in-depth reviews we keep running". Hence the review-findings ledger; small fixes may wait as local work or draft PRs while the structural work goes first.
- Espen, December 5 (the account record): "Can you make sure the costs being estimated and detailed now as part of the trim work are also harmonized with the budget account record so we continue improving the amount of the projected budget costed and covered in the scenario app and budget account model/explorer". Every priced row names its accounts; coverage is measured and must not fall.
- Espen, December 5 (the stages): "we are so far off track from the original stage-based plan in the repo ... and that's fine because this work has been important, but i do want to make sure we don't stay adrift forever". Hence the route back to the stages above.

## Where each dossier stands

| Dossier | Level | Where it stands | Next |
| --- | --- | --- | --- |
| Political scenario (`dossiers/scenario/`, stage B) | — | Done (#78 to #101). Its 2027-28 questions are open, not urgent (questions below) | None scheduled; its README's file list is out of date |
| Housing (`dossiers/home/`, flagship 3) | L2, with the provisions the review passed at L3 | Sections 1-9, memos 1-13; milestone review passed (#182, re-check #194); booked (#193); closed in stage C (`DEC-2026-11-10-14`) | Priority pieces to L4 later; deferred items under "Known gaps" |
| Transportation (`dossiers/agenda/transportation/`, wave two) | L3 | Sections 1-9; review passed (#207, #213, #214); booked (MR6 #209; timing #289); closed in stage C; `6-cost.md` refreshed (#403) | Settlement items in its README |
| Health (`dossiers/care/`, flagship 2, part A) | L3 | Sections 1-9, memos 1-5; review passed (#224 to #229); booked (#230, #237, #279) | None (README map fixed, #326) |
| Care parts B-D (`dossiers/care/`, flagship 2) | L3 (FAM-2A to 2F at L2) | Sections 1b-9bcd, memos 6-17; review passed (#260, #263); booked (#265) | None (README map fixed, #326) |
| Secure floor (`dossiers/secure-floor/`, flagship 1) | L3 (alternatives and options at L1-L2) | Sections 1-9 and memos 1-7, decided (`DEC-2026-11-12-06`, `-09`, `-13` to `-15`); review #298, fixes #301; booked (#304, which was also the L3 re-check), then D (#330) and INC-4 rescoped (#339); current costs are in the dossier and booked output | Inherited SS-1 donut closure from 2031; reconcile credit cost and distinct household key; SS-8 treatment remains bounded |
| Immigration (`dossiers/immigration/`, flagship 6) | L3 (alternatives at L2) | Sections 1-9, memos 1-7 and the first immigration model (`tools/immigration_model.py`), decided (`DEC-2026-11-12-07`, `-12`, `-17` to `-19`); milestone review #303, fixes #305 and #307; booked (#310, which was also the L3 re-check), memo 6's health factor at 0.67 (#339); I1 A was rebooked after this initial booking, so use current cost/results rather than the earlier amounts | IMM-1.23's long-term care text follows option C (the care base correction); E-Verify's funds line (#405) |
| Clean power (`dossiers/clean-power/`, flagship 4) | L3 (booked) | Sections 1-9 and memos 1-9, decided (#335; `DEC-2026-11-13-10` to `-14`; `DEC-2026-11-14-01` to `-03`); milestone review and fixes (#344, #346); re-review on MOD-energy (#349, #351, #354); booked (#359, #372); CLI-1 tail updated in #493 and PH-3 in #516 | Paused; parked technical notes below; R14 strategy review changes no commitment |
| Work (`dossiers/work/`, flagship 5) | L3 (booked) | Stage F: sections 1-9 and memos 1-10, decided (`DEC-2026-11-17-01` to `-36`, `-95`, `-96`; `DEC-2026-11-18-01` to `-10`; the November 18 confirmations `-19` to `-30`; `-31`); milestone review #439, L3 at #448; booked (#459): +$11.3B in FY2040, −$23.0B over FY2030-39 | Inherited maintenance and R02/R15; financing settlement is booked |
| Democratic renewal (`dossiers/foundations/democratic-renewal/`) | L3 (booked) | Stage F: sections 1-9 and memos 1-13, decided (`DEC-2026-11-17-40` to `-99`; `DEC-2026-11-18-11` to `-17`; the November 18 confirmations `-19` to `-30`; `-32`); milestone review #440, L3 at #457; booked (#461): +$1.6B in FY2040, +$12.1B over FY2030-39 | Inherited maintenance and R02/R15; financing settlement is booked |
| Fair financing (stage G) | Booked; stage G closed (`DEC-2026-11-24-10`) | G24 B, G30 and PH-3 booked in #516 after G29 A in #515; CLI-1 correction #493 is merged; current settlement is `2-settlement.md` part 9 | R01 reporting in #517; FY2029 timing/cash bridge in #518; then inherited SS-1 closure |
| Rural delivery note (`dossiers/foundations/rural-delivery.md`) | — | Done (#171); applied project-wide by `DEC-2026-11-09-26` | Each dossier reads it for section 5 |

## Federal budget model (`models/tools/budget/`)

- **Done:** B1 conventions and assumptions; B2 data layer; B3 provision library; B5 viewer; B6 integration; B7 Espen's counting choices (`DEC-2026-11-08-03` to `-07`, `DEC-2026-11-12-08`). The workflow is `WORKFLOW.md` (#104).
- **B4 benchmarks:** Espen answered 0r: a light research pass on historical spend-out averages, an evidence-backed placeholder in the model, and B4 closed with PS-4b reported as not fully validated (`DEC-2026-11-12-11`, #297). `MODEL-CARD.md` lists what is validated, bounded and not yet validated.
- **Current financial picture:** use the [whole federal budget](../dossiers/foundations/fair-financing/notes/whole-federal-budget.md) (`models/data/whole-federal-budget.csv`, `booked_plan`). After #562: FY2040 overall deficit $2,303.8B (4.25% of GDP), primary balance +$139.1B, public debt 116.05% of GDP in FY2040 and 113.50% in FY2056. The agenda's incremental general-fund margin is a separate measure (FY2030 −$50.9B; short in FY2035-39), never a surplus.
- Budget-model workers report to the lead.

## Known gaps

- **From #561 and #562, for the next booking PR:**
  - the restorations are rounded to $1B (−$0.14B over FY2030-39);
  - the explorer's Head Start group share also discounts the restoration row;
  - FAM-1's credit split uses two different bases;
  - TANF and SSBG are held flat after FY2040, so they understate;
  - the OUT-05 test doesn't check that lines stay within the footprint;
  - accounts 012-4085 (S09) and NEW-HHS-PLAN-STATE-PAYMENTS net negative (this predates #562);
  - the child-poverty model still charges leave and the carbon proxy in 2030 (rerunning it needs the CPS ASEC file);
  - the public story's two carbon claims are pinned to a published edition (small-fixes PR);
  - TANF work-participation rates are for Espen.
- **Immigration (from #313):** `dossiers/immigration/3-design.md`'s proposed shared-rule-3 note needs its first sentence changed (long-term care now narrows too) before it goes into `dossiers/shared-rules.md`.
- **Secure floor (from S4, #287):**
  - SS-8, the trust funds' stock investment, is booked at zero: how the budget records the purchases (outlays, financing, or returns above Treasury's rate) needs a check of CBO's and OMB's treatment; the Railroad Retirement trust is the nearest precedent.
  - INC-1 to INC-5 are now in the D3 household test (#320).
  - Nit: `tools/afa_floor.py`'s docstring should cite sec. 1(f)(6), not 1(f)(4).
- **Clean power, parked technical notes:** ranked new MOD-energy capabilities; design-test finding 6’s possible $20 compliance cap; HI-1 at 5.7% against its 5% criterion; and CLI-10.03 state-owned land authority to confirm in drafting. Keep the pause; do not silently adopt a new design.
- **Budget model:**
  - Held nits: a missing period after "HLT-3's slot" in HLT-7's ledger note (tier 3); "-0.00 points" on the dedicated-funds page.
- **Education fund / child benefit:** the old 1.4-point depletion comparison is superseded. The booked education fund uses 1.65 points plus general-fund support and has no modeled depletion in the integrated case (`notes/booking-results.md`). R1’s child benefit carries permanent costs beyond reconciliation’s first window; preserve the Byrd-rule question and do not infer an overall federal surplus from a fund result.
- **Housing, deferred** (fix step 7, #193):
  - the HOU-2D tax credits are booked as parts of HOU-1, so they show as outlays; their own revenue row is a tier-3 change;
  - `models/tools/financing-protection/packages.py`'s screen "additional housing 135 to 100" predates HOU-4D's $115 billion; it stays as a historical screen until the financing settlement rebuilds the screens (#312);
  - 11 headline figures quoted in read-only legacy files no longer match the model (`legacy/index/check-report.md`); legacy is cited, never edited.
- **Library:**
  - Reserved source blocks live in `library/reserved-blocks.csv`; a new dossier adds its row there (#312).
  - `catalog-facts.csv` dates depend on the clone's history depth, so the file is refreshed, never checked.
- **Out-of-date status lines in dossier files:** fixed by #326 except the secure floor's (after #330) and clean power's (after its memo answers).
- **Public pages:** two story claims (`q4`, `downside`) cite figures that PR #45 changed; the page stays pinned to its evidence commit until an editor rereads it. `public/site/index.html` is pinned to an older commit and is rebuilt in stage H.
- **Legacy outputs:** the legacy suite still writes reports into `legacy/index/` and `legacy/sources/` until each core model is rebuilt (`models/README.md`).

## Directions for later stages

- **Education (EDU-5):** address college students' costs, including those the dropped $500 other-dependents credit covered (`DEC-2026-11-12-09`).
- **Democratic renewal:** DEM-2's structure is that dossier's memo 3 (#412), with Espen.
- **Transportation, fuel taxes may be revisited** (`DEC-2026-11-10-14`): when transportation is next opened, or the financing settlement weighs user fees against general revenue, weigh a smaller or later fuel-tax path, more general-fund support, or the per-mile and weight-distance charges carrying more, with the cost of each.
- **Health, Medicare "Part E" as an alternative to weigh later** (Espen, November 11: "worth noting this slight alternative for consideration later"): Jacob Hacker's design as Robert Kuttner describes it (The American Prospect, October 2026), where employers either offer plans meeting Medicare's standards or pay into Medicare, indefinitely, instead of a firm 2035 endpoint.
- **Stage H (public site):** verify the outstanding Figma write permission before the pending sync; do not treat the earlier connector-off note as current evidence. Full public release still requires Espen’s review.
- **Innovation, entrepreneurship and small business growth** (Espen, November 20, about 15:30 UTC: "i want to do more to encourage innovation, entrepreneurship and small business growth for the country. One upside of this could be an expanded tax base and faster GDP growth, if it goes well. But this doesn't need to be fully scoped now"). A later agenda topic, not part of stage G: no `agenda.csv` row covers it yet, and `legacy/domains/domain-competition.md` has nothing on it. The settlement books no growth effect from it until a dossier specifies and prices it.

## Questions for Espen

0a. **Stage B's 2027-28 questions** (not urgent before the lame duck ends; `dossiers/scenario/3-framework-2027-28.md`, section 7, and `2027-28-stress-tests.md`, "Next questions"): what 2027-28 is for; when an early deal is worth locking in a design; whether a Senate rules change happens in 2027 or waits for 2029 (D2); the FY2028 defense path before summer 2027 (it sets NSC-1A's base); protecting the FY2029 reconciliation slot; a position on 2027 mid-decade redraws.

0b to 0j: answered (`DEC-2026-11-18-*` to `DEC-2026-12-02-*`); the record is in `charter/decisions.md` and this file's Git history.

0k. **From the Fable review (December 3), as each lands:** approve Fable 2a's workforce model design; approve or change the proposed outcome-target numbers; choose among the B3 lever options; later, decide Social Security's sizing from the analysis (`DEC-2026-12-03-03`) and the states' payment fallback (`-07`).

0l. Answered: the route back to the stages is confirmed (`DEC-2026-12-05-26`), with R24 as its step 2.

Optional: HUD's *2025 Annual Homelessness Assessment Report*, Part 1 (May 2026), would raise housing's 2025 homelessness figures from grade C to A.
