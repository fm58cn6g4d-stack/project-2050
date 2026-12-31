# Project 2050: progress board

Role: the live status of the plan (`charter/PLAN.md`, section 6): who is working, what is in motion, where each dossier stands, what comes next, known gaps and open questions for Espen. Only the lead edits it, folding in the "For the board" notes from workers' PRs (`DEC-2026-11-12-03`). Status: current. It holds no history: finished work is in Git and the PRs, decisions are in `charter/decisions.md`, and rules are in `charter/STANDARDS.md`.

Updated December 31, 2026, about 21:00 UTC, by the Claude lead `session_01UQzgBwJyKKjKdz9K4nUxvY` (lead picture below; handoff #834). The [strategic review register](../dossiers/foundations/fair-financing/strategy-review.md) tracks proposals R01–R24; no policy alternative in it is adopted. **Nothing owed lives only in a chat:** every open item is in "Owed" below or in the review-findings ledger (`dossiers/foundations/notes/review-findings-ledger.md`).

## Standing sessions

| Role | Session | Title | Since |
| --- | --- | --- | --- |
| Lead | `session_01UQzgBwJyKKjKdz9K4nUxvY` (started by the outgoing lead; Most capable) | Project 2050: lead | December 30, about 00:45 UTC (handover from `session_01UQzgBvzM8taekrbjU8t462`, this PR) |
| Reviewer | `session_01UQzgBwtrGajpaBzi8E4uS7` | Project 2050: reviewer | December 26, about 03:31 UTC (handover from `session_01UQzgBuPoDymqdvAZZ3MDQ9` at about 620,000 tokens); task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ` (minute 32, every three hours) |
| Strategy | none live (`session_01UQzgBuA3EdnR7Dx4kUq1un` is archived) | | |

### Lead picture: December 31, about 21:00 UTC

**Where we are:** stage I (wave two), the climate step's clean-up, with Espen's model work. Merged since the handoff below: #834, #831 (on Espen's label: `DEC-2026-12-29-12`), #832 (county population model 0.3.0), #833, #836, #838 and #840 (regional grid notes, bills and memo 14's corrected figures), #839 (memo 15) and #835 (grid simulator: hiring, line workers, permitting, rail power and the Northwest without four dams). Booked, unchanged: **FY2056 debt 102.628%**, FY2040 112.959%, FY2050 106.425%.

**Espen's workshop handover (December 31):** the workshop's rail and transit plans are sketches, not official plans; what they teach about law, strategy and goals can come in, each through the usual process. Asked "Should I go ahead with 1 to 3?", Espen answered "Do batches 1 to 3", then "but queue the rest for us to go through, too".

- **Batch 1, #837** (tier 3, the lead's): the 65% high-speed rail share, and the sketches direction in place of the earlier rail-vision entry. Needs a fresh review, then Espen's label.
- **Batch 2,** the lead's wording and fact fixes (branch `claude/workshop-sketch-labels`): sketch labels in the grid and population models, the BAAJA note, the Social Security wording and the highway extension (signed December 12, Public Law 119-163).
- **Batch 3,** the rail bill-text PR (tier 3, worker `session_01UQzgBx6Jr4mpxJbwyR1Nnt`): early work, wildlife conditions, the hourly-train measure without targets, and the missing federal shares as choices. Espen reviews the wording before the label.
- **The queue:** everything else, in six rounds, is in [`dossiers/foundations/notes/workshop-queue-2026-12-31.md`](../dossiers/foundations/notes/workshop-queue-2026-12-31.md). Nothing in it is adopted.
- **No decision entry for the Snake River dams:** removal is a workshop scenario the simulator tested.
- **Merge order:** #837 first once labeled; the wording PR and this one as they are approved; the rail bill-text PR last.
- **Active sessions:** the lead; the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7` (compacted December 30; about 439,000 tokens December 31, 11:45 UTC); the worker above. Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`.
- **Waiting on Espen:** #837's label once re-reviewed; the queue's rounds; memo 15's three corrections (#839, asked in the regional grid session); whether the grid simulator's main runs should use steady workforce growth.

**Owed:** as in the December 29 21:45 list below, less item 1 (done, #829), plus:
- the next MOD-energy version takes up `line_worker_grid_bn` (proposed $15B, from $30B; range $10-30B) with the solar and wind value changes; Espen decides at that booking (the regional grid session);
- the next specification update corrects CLI-10.04's last sentence, stale since #833.

### Lead handoff: December 30, about 00:45 UTC

The outgoing lead `session_01UQzgBvzM8taekrbjU8t462` hands over at about 540,000 tokens. The new lead, `session_01UQzgBwJyKKjKdz9K4nUxvY`, takes this note and the December 29 21:45 picture below as its picture.

**Where we are:** stage I (wave two), the climate step's clean-up, with Espen's model work. Merged since 21:45: #827 (memo 14), #828 (`DEC-2026-12-29-11`: the line-worker goal stays at 70,000), #829 (on Espen's label, 23:22 UTC: MOD-energy 0.8.0 booked, a booking with no offset) and #830 (the permitting memo). Booked: **FY2056 debt 102.628%**, FY2040 112.959%, FY2050 106.425%. Wind and solar are about 74, 112 and 135 GW in 2030, 2033 and 2035 (goals 70, 110 and 140). The scenario app is still at `1798506566-e1f1` and needs #816's, #824's and #829's figures.

- **Open PRs and the merge queue, in order:**
  1. #831 (tier 3, the outgoing lead's): its DEC entry, number 12 of December 29 (Espen's "Accept and labeled 829": 102.63% accepted until the next rightsizing, checkpoints 112.959/106.425; the debt rule now reads about 102.63%). It is approved and current, and waits on Espen's label, which was asked at about 00:09 UTC. The new lead takes it over.
  2. #832 (tier 2, worker `session_01UQzgBx6Jr4mpxJbwyR1Nnt`): county population model 0.3.0 with the rail plan's stations. It is reviewed with no defect, and the reviewer posts its verdict after #831. When it merges, the worker tells the grid simulator session to reload `expected_stations_*`.
  3. #833 (tier 2, the regional grid session): the regional grid design redone on the plan as booked. It needs review.
  4. Next, not yet open: the lead's decisions PR, with entries 13 and 14 of December 29. Entry 13: high-speed rail grants (div. D sec. 303) pay up to 65% (was 50%), and all federal grants together up to 80%, amending `DEC-2026-11-10-08`. Espen's words came from the rail session, as relayed in the rail brief's `decisions.md` (branch `claude/intake-rail-pop-dec29`, never merged). The worker drafted the entry text in its message to the outgoing lead. Entry 14: the rail session owns the rail vision ("You own the rail vision."). The 65% share moves no booked figure, since the budget books rail by appropriation.
  5. Then the worker's rail bill-text PR (tier 3), built on entry 13. Under Espen's delegation the outgoing lead chose option (ii): edit 1; a sec. 302 phrase so its shares govern notwithstanding 24911(f)(2); the FY2032-34 $60.11B split in proportion to authorization (Amtrak $29.42B, 24911 $17.91B, 22907 and 22909 $6.39B each); and a sec. 110(a) clause sending rail receipts first to the renewal programs no top-up reaches, put to Espen as an explicit question. Edits 2 to 5 are not prepared, because the repo shows no gap. Its "For the board" lists the plan's conflicts with the repo.
- **Active sessions:**
  - the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7` (task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`). It was at about 760,000 tokens near 00:00, close to compaction at 784,000. Plan its handover per the sessions skill.
  - the worker `session_01UQzgBx6Jr4mpxJbwyR1Nnt` (rail and population 0.3.0 intake; report-back to the lead).
  - Espen's own sessions, which coordinate merges with the lead: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (near its 400,000 window) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`. The grid simulator has an open question for Espen, for a later version: should its main runs use steady workforce growth?
- **Scheduled:** the outgoing lead's last safety net is a one-shot into the outgoing session, about 03:40 UTC December 30. The new lead arms its own and disables that one. The reviewer's task is `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. The safety net's prompt: list open PRs and what each waits on; `get_session` on active sessions; scenario store full-run requests (artifact `WeraJcj2PJZSpvWSz3qgva`, collection `scenarios`, db_list as_file and filter locally; run `models/tools/budget/scenario-app/full_run.py` on any `full_run.status` "requested"); re-arm about three hours out; the bedtime rule; never delete a task.
- **Espen's delegation** (December 28, verbatim): "Proceed with everything"; "Take the lead on answering all worker session questions and approvals". Labels and checkpoint resets stay Espen's.
- **Waiting on Espen:** #831's label; later, the rail bill-text PR's label and its sec. 110(a) question.
- **Notes for the new lead:**
  - The reviewer checks DEC quotes and questions verbatim against transcripts: quote the ask exactly as it appeared.
  - `charter/rules-in-force.md` is at 1,200 words. Each new status row needs a trim that keeps each rule's meaning.
  - FY2056 debt is at the edge of the rule in force, so any new net cost needs an offset or Espen's explicit OK.
  - Espen also wants the same process for the transit bill's vision (Division C) later; the rail brief's 110 metro lines are the starting point.

**Owed:** as in the 21:45 list below, with item 1 done by #829.

### Lead picture: December 29, about 21:45 UTC

**Where we are:** merged since 08:00: #817 and #819 (memo 12), #818 (`DEC-2026-12-29-02`, `-03`), #820 and #825 (grid simulator tests: supply chains held to past growth, early turbine orders, crews and faster connection studies), #821 (`-04` to `-06`: memo 12 as recommended, and the solar fix), #822 (memo 13), #823 (county population model 0.2.0), #824 (on Espen's label, 20:21 UTC: MOD-energy 0.7.0 booked as a re-estimate) and #826 (`-07` to `-10`: #824's checkpoints, and memo 14's line-worker goal, model limit and FY2029 apprenticeships, now about $1.0B). Booked: **FY2056 debt 102.562%**, FY2040 112.921%, FY2050 106.362% (the checkpoints, `-07`). That is just inside the debt rule in force (about 102.6%, `DEC-2026-12-25-01`), with almost no room left. Wind and solar: about 71, 108 and 138 GW in 2030, 2033 and 2035 as booked (goals 70, 110 and 140). The line-worker goal stays at 70,000 (`-11`, this PR), which gives about 134 GW in 2035 once the line-worker limit is booked.

- **Open PRs:** this one (tier 3: `DEC-2026-12-29-11` and the board). #827 (memo 14) merged after this picture was written.
- **Next:** the MOD-energy 0.8.0 booking (regional grid session, tier 3): the line-worker limit, building crews from 2029, and the training and apprenticeship rows (`-08` to `-10`). Memo 14 (#827) estimates about 74, 111 and 134 GW in 2030, 2033 and 2035 and about +0.07 point of FY2056 debt; the regional session's draft run on `claude/mod-energy-080` gives about 74, 112 and 135 GW. The PR will give the final figures. It opens from main after #827.
- **Active sessions:** the lead `session_01UQzgBvzM8taekrbjU8t462` (about 450,000 tokens: hand over before 600,000); the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7`. Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (near its 400,000-token window) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
- **Open question from the grid simulator, for Espen when a later simulator version comes:** should its main runs use steady workforce growth, as the energy model does?
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. Fired, never deleted: `trig_01UJhnLwgfJLcMZiickPWvzG`, `trig_01CX9VmxY88z7cZJy49cT9RL`, `trig_01GAvyAkqivNsjdcjM32AoCX`, `trig_01Awhc4otcXDWvnpCLK9vXwU`, `trig_01H8cNgjAgmuCkjUF31vLe1V`.
- **Waiting on Espen:** this PR's label.

**Owed, in order** (replaces the 08:00 list below):
1. **The MOD-energy 0.8.0 booking** (above), with its checkpoint question.
2. **The scenario app** on #816's, #824's and 0.8.0's figures (read the live page first; only the data block changes).
3. **The next rightsizing:** FY2056 debt is at the edge of the rule in force; any new net cost needs its offset.
4. **#816's permitting risk** (faster permitting propping up solar's value), now to be checked on 0.7.0 and later.
5. The 08:00 list's items 4 and 5: R3's revenue and out-years, R2's timing for paid leave and child care, Florida's supply, the brief's pin, the farm bill.

### Lead picture: December 29, about 08:00 UTC

**Where we are:** merged since the handoff below: #815 (the handoff), #810 (the model comparison's battery correction and the solar-value check), #814 (the simulator cites the population model; the Florida check without UVA, 11 GW short) #816 (on Espen's label, 07:48 UTC: MOD-energy 0.6.0 booked as a re-estimate) and #817 (memo 12, closing the wind and solar gap: two choices for Espen, books nothing). Booked: **FY2056 debt 102.379%**, FY2040 112.779%, FY2050 106.183% (the checkpoints, `DEC-2026-12-29-02`, this PR). The wind and solar goals stay (`DEC-2026-12-29-03`); the model now reaches about 63, 96 and 111 GW in 2030, 2033 and 2035 against 70, 110 and 140. The scenario app is still at `1798506566-e1f1`: it needs #816's figures.

- **Open PRs:** this one (tier 3: `DEC-2026-12-29-02` and `-03`, and the board).
- **Active sessions:** the lead `session_01UQzgBvzM8taekrbjU8t462`; the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7`. Espen's own, both idle with nothing open: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours; latest `trig_01UJhnLwgfJLcMZiickPWvzG`, 09:31 UTC); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. Disabled or fired, never deleted: `trig_014hmEp4szGSskS7YjoqwNs4`, `trig_01G9p5hTDi69LPWp6PFMtALd`.
- **Waiting on Espen:** this PR's label.

**Owed, in order** (replaces the 02:30 list below):
1. **The scenario app** on #816's figures (read the live page first; only the data block changes).
2. **What would close the wind and solar gap** to the goals (`DEC-2026-12-29-03`).
3. **The permitting assumption** (#816's open risk): faster permitting props up what solar earns in MOD-energy, with no direct evidence; without it FY2056 debt is about 0.4 point lower.
4. **R3's revenue and out-years**, **R2's timing for paid leave and child care**, and **Florida's supply** (now 11 GW short without UVA, #814): items 1 to 3 of the 02:30 list.
5. The 02:30 list's items 6 to 8: the brief's pin, the farm bill, the next rightsizing.

### Lead handoff: December 29, about 03:30 UTC

The outgoing lead `session_01UQzgBwzPPdjmr5QwDf72tj` hands over at about 530,000 tokens. The new lead, `session_01UQzgBvzM8taekrbjU8t462`, takes this note and the 02:30 picture below as its picture.

**Where we are:** stage I (wave two), the climate step's clean-up, with Espen's model work (`DEC-2026-12-25-03` to `-05`). Merged since 02:30: #812 (on Espen's label, 03:26 UTC: `DEC-2026-12-29-01`, the checkpoints at 112.915% and 106.302%, and `goal_cost.py`'s `CHECKPOINTS` with them) and #813 (the county population model, MOD-population 0.1.0, exploratory: it closes the owed item on the population model's code). Booked: **FY2056 debt 102.502%**. The scenario app is at `1798506566-e1f1`.

- **Open PRs and the merge queue, in order:**
  1. #810 (tier 2, regional grid session): the model comparison's battery correction. Changes were requested at `8f560cd`, because Codex found the solar-value check left out the engine's permitting factor. The fix is committed locally, and the author was told at 03:26 to push it.
  2. #814 (tier 2, grid simulator session, with Espen's OK): it cites `models/tools/population`, drops the Southeast result as a finding, and adds the Florida check without UVA (11 GW short against 14).
  3. Next, not yet open: MOD-energy 0.6.0's booking (regional grid session, tier 3). Solar pays for the batteries it builds with; a first run puts FY2056 debt at about 102.35%. It goes from main after #810 and #814, with a debt-account row, `goal_cost.py`'s output at the top, a checkpoint question for Espen, and `CHECKPOINTS` in `goal_cost.py`.
- **Active sessions:**
  - the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7` (task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`). It holds new approvals while a tier-3 PR waits on Espen's label, and now checks `goal_cost.py`'s `CHECKPOINTS` on checkpoint resets.
  - Espen's own sessions, which coordinate merges with the lead: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
  - Finished, for Espen to archive: the worker `session_01UQzgBuPPfQcW4CNhc2LtV2` (#804, #807; nothing left in flight).
- **Scheduled:** the outgoing lead's last safety net `trig_014hmEp4szGSskS7YjoqwNs4` (one-shot, December 29 at 04:00 UTC, into the outgoing session). The new lead arms its own and disables that one. The reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. The safety net's prompt: list open PRs and what each waits on; `get_session` on active sessions; scenario store full-run requests (artifact `WeraJcj2PJZSpvWSz3qgva`, collection `scenarios`; run `models/tools/budget/scenario-app/full_run.py` on any `full_run.status` "requested"); re-arm about three hours out; the bedtime rule; never delete a task.
- **Espen's delegation** (December 28, verbatim): "Proceed with everything"; "Take the lead on answering all worker session questions and approvals". The lead answers workers' questions and records each as "lead's call under Espen's delegation". Labels and checkpoint resets stay Espen's.
- **Waiting on Espen:** nothing now. Next comes the label on MOD-energy 0.6.0's booking, with its checkpoint question.
- **Notes for the new lead:**
  - Watch for tier-2 PRs merging under a labeled tier-3 PR. Tell the reviewer to hold before asking for a label, not after.
  - `update-branch` carries approvals over a merge of main. The reviewer confirms it.
  - A merge that touches generated site files can leave a tier-3 PR conflicted ("dirty"); its author must merge main.
  - The rules-in-force page sits at its 1,200-word limit; every new status row needs a trim that keeps each rule's meaning.
  - After each booking, update the scenario app: read the live page first, and only the data block should differ.

**Owed:** as in the 02:30 list below, item 4 done by #813.

### Lead picture: December 29, about 02:30 UTC

**Where we are:** merged since the 10:00 picture below: #801 (grid simulator 0.6.0), #806 (memo 11's final simulator figures), #803 (on Espen's label, 01:08 UTC: `CLI-11` rebooked on memo 11 B, FY2056 debt 102.502%), #807 (on Espen's label, 02:15 UTC: climate rows split across acts, CLI-3A to FLOOR, CLI-10 to R3, the year-by-year Byrd readout; no booked figure moves), #808 (grid simulator 0.6.1: demand that follows the population model, a separate run) and #809 (the energy model compared with the simulator). Booked: **FY2056 debt 102.502%**, FY2040 112.915%, FY2050 106.302% (the checkpoints, `DEC-2026-12-29-01`, this PR). The scenario app is at version `1798506566-e1f1` (after #798 and #803).

- **Correction to the 10:00 picture:** #803's checkpoint reset was Espen's, not a lead's call. Espen, December 29 about 01:08 UTC: "Labeled and yes" (`DEC-2026-12-29-01`). Checkpoint resets stay Espen's.
- **The lead's calls under Espen's delegation, since 10:00:** R2's date is stated the same way everywhere: planned for summer 2029, the ledger's target the bookings use, while the calendar model's central runs finish it about October 2029 to January 2030 (replacing the earlier call of summer 2029 alone; #807). The labor start of January 1, 2031 is a disclosed risk: on the central runs it is January 1, 2032.
- **What the models now show** (exploratory, MOD-grid 0.6.1; #809's comparison): plan 48.2 / 74.2 / 89.8 / 92.7% clean power in 2030 / 2035 / 2040 / 2050 (today's law 57.4% in 2035); coal open in 2035 81 GW; memo 11 B cuts closings at the end of 2039 from 64 to 26 GW at about the same cost and CO2. MOD-energy 0.5.0 gives 71% (2035) and 94% (2040). The clean standard's payments point to the lower half of the booked range; no booking change. The gap after 2040 likely comes from how much value batteries give back to solar, a MOD-energy assumption (the regional session is looking for evidence).
- **Open PRs:** this one (tier 3: `DEC-2026-12-29-01` and the board).
- **Active sessions:** the lead (about 500,000 tokens: hand over before 600,000); the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7`; the worker `session_01UQzgBuPPfQcW4CNhc2LtV2` (its steps done: #804, #807). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours; latest `trig_014hmEp4szGSskS7YjoqwNs4`, 04:00 UTC); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. Fired, never deleted: `trig_01GkjQcnfr6MxPqUTcAKUJbz`, `trig_01KQjmLhKij7FDbgdfxDmwyE`, `trig_01AXwnbaogtqP1u9b3us7fYB`, `trig_01BigVDe6AQcpGyy1wNns8Tg`, `trig_0168QCzsJzqRiRTR9BnmDKQK`, `trig_017eksCCwdWHthU8fVymBs3Z` and those below.
- **Waiting on Espen:** this PR's label.

**Owed, in order** (replaces the 10:00 list below):
1. **R3's revenue and out-years** before R3 is drafted: no revenue row; +$431B over FY2041-50 (AI-4 $362B, CLI-5 $69B); it fails the year-by-year Byrd test, mostly on AI-4 (#807).
2. **R2's timing for paid leave and child care**: check their exposure to R2 finishing about October 2029 to January 2030, as for labor (#807).
3. **Florida's supply** (#808): if demand follows the population model, Florida uses 19% more power in 2050 and is 14 GW short in December 2022 storm weather. A reliability question for the grid plans.
4. **The population model's code**: it is a claude.ai page, with only its output committed. Before any result of record or the simulator's standard run uses it, its code or a reproducible export comes into `models/` (the reviewer, #808).
5. **Batteries' value to solar after 2040** (#809): the regional session's evidence search.
6. **The brief's pin** (`10954d2`), then December 23's items 4 to 8 (#717's card text is already done, per `models/tools/budget/scenario-app/README.md`).
7. **The farm bill:** S09 and the checkpoints when CBO scores H.R. 11270.
8. **The next rightsizing** brings FY2056 debt back under 100%.

### Lead picture: December 28, about 10:00 UTC

**Where we are:** as at 02:45 below, plus these merges: #799 (the board), #800 (memo 11 revised), #802 (on Espen's label, 04:28 UTC: `DEC-2026-12-25-03` to `-05`, the December 25 model directions; `DEC-2026-12-28-01` to `-03`, #798's checkpoints, the 70 GW goal, and memo 11 B with version 2; `CLI-11.07` amended) and #804 (the worker's climate clean-up leftovers and the farm bill's checks, tier 2, books nothing). Booked, unchanged since #798: FY2056 debt 102.507%.

- **Espen's delegation** (lead session, December 28, verbatim): about 04:28 UTC, "Proceed with everything"; about 04:30 UTC, "Take the lead on answering all worker session questions and approvals". The lead answers workers' questions and makes the working calls, each recorded as "lead's call under Espen's delegation". Labels (`espen-approved`) still need Espen. The lead's calls so far:
  - who sets `CLI-11.07`'s closing dates: Treasury, oldest plants first, as the text already says (Espen, asked "Keep Treasury setting the closing dates, or let owners pick them?": "You pick");
  - the labor money (LAB-11, LAB-18, LAB-8, LAB-5, LAB-4.09, LAB-9) stays on R2 as booked; the spec's vehicle renamed (#804);
  - R2 is dated summer 2029, as the ledger and the bookings have it; clean power's vehicle table is restated to match in the climate-splits PR;
  - #803's checkpoints reset to 112.915% (FY2040) and 106.30% (FY2050), if it merges.
- **Open PRs:**
  - #803 (tier 3, the `CLI-11` rebooking, regional grid session): `CLI-11` $11.8B over FY2030-39 (was $13.6B), $1.7B in FY2040, $1.3B in FY2041; FY2056 debt 102.502%; a re-estimate; working assumption half of the late utility plants take a dated loan (none $11.1B, all $12.5B). Approved at `4e8f5fc` (carried over a merge of main), Codex clean, CI green, current; waits only on Espen's label.
  - #801 (tier 2, grid simulator 0.6.0, grid simulator session): not ready. The rerun finished; Codex's three newer findings are being fixed (one changes results from 2037: old gas plants that still earn their upkeep closed too soon), the engine is being reviewed separately, and the plan run now carries memo 11 B with loan take-up decided by each utility. Coal owners now follow the odds fitted to past closings by default; early notice is a variation (first results: 74.6% clean in 2035, coal open in 2035 89 GW).
  - Held locally: the worker's `claude/climate-splits` (tier 3, `models/data/inputs/ledger-bills.csv`, no cost to the goals: climate rows split across acts, CLI-3A to FLOOR, CLI-10 to R3, a year-by-year Byrd readout), after #803.
- **Found, owed before R3 is drafted** (the worker, #804): R3 has no revenue row in the model, and its spending adds $431B over FY2041-50 (AI-4 $362B, CLI-5 $69B). On the year-by-year out-year test, R1 passes every year (thinnest FY2039, -$16.9B net) and R2 passes (FY2040, -$166B). R3's offsets, sunsets or a revenue assignment need checking.
- **Farm bill:** CBO has not scored H.R. 11270 (December 28), so S09 and the checkpoints wait. Sec. 12632(b)'s rescission of the IRA's NRCS balances doesn't move `CLI-13A`'s booking (#804).
- **Active sessions:** the lead; the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7`; the worker `session_01UQzgBuPPfQcW4CNhc2LtV2` (climate leftovers, report-back the lead). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`.
- **Scheduled:** the lead's safety net (latest `trig_01GkjQcnfr6MxPqUTcAKUJbz` fired 09:52 UTC; re-armed every three hours); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. Fired, never deleted: `trig_01NGcJSEdFQ8u1B8EdGQwat7`, `trig_012ey9KDcZm3cz2U75ptdr1h` and those below.
- **Waiting on Espen:** #803's label.

**Owed, in order** (replaces the 02:45 list below):
1. **#803**, then the worker's climate-splits PR (tier 3).
2. **#801**, when the simulator session says it's ready.
3. **The scenario app** after #798's and #803's bookings.
4. **R3's revenue and out-years** (above), before R3 is drafted.
5. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8 (#717's C43 and HS3 card text and `top_income.py`'s check first).
6. **The farm bill:** S09 and the checkpoints when CBO scores H.R. 11270.
7. **The next rightsizing** brings FY2056 debt back under 100%.

### Lead picture: December 28, about 02:45 UTC

**Where we are:** #798 (MOD-energy 0.5.0 and its booking, tier 3, author the regional grid session) merged at 02:32:31 UTC on Espen's label (merge `a4c3842`). Owners and builders now decide on cost and the expected carbon price, and no one acts before the plan could be law. Booked: **FY2056 debt 102.507%** (from 102.589%; range about 101.8-102.6%), FY2040 112.919%, FY2050 about 106.31%. Left out and named in #798: `CLI-11`'s timing (goes with memo 11) and `REV-C1` (the dossier's path, about 3% above the model). #798 also names the two benchmarks it fails (BL-1, BL-2).

- **Espen's answers to #798's questions** (lead session, December 28 about 02:32 UTC, verbatim): "Labeled", then "Yes and keep". The lead's reading: the checkpoints reset to 112.92% (FY2040) and 106.31% (FY2050) (under `DEC-2026-12-05-14`), and the 2030 wind and solar goal stays 70 GW (`DEC-2026-12-04-47`; the model reaches about 62.5 GW, so the goal needs early equipment orders). Record both as `DEC-` entries in Espen's own words in the tier-3 PR for memo 11's round.
- **Open PRs:** this one (tier 1, the board).
- **Memo 11** (regional grid session, local commits): its PR now opens from main. Its figures on 0.5.0, by loan version (no loans / switchers don't qualify / coal equipment only, recommended / gas ends 2045 / gas ends 2040): GW switching to gas 22 / 23 / 32 / 29 / 24; closing in the final year 101 / 86 / 77 / 80 / 85 GW; loans none / $43B / $47B / $46B / $43B; federal cost none / $0.24B / $0.26B / $0.25B / $0.24B. Option B (closing dates 2033-39 for loan takers, no yearly cap): FY2040 job losses about 19,300 with no dates, 14,000 if half of utilities pick one, 8,700 if all do. Its questions go to Espen after the PR opens.
- **MOD-grid 0.6.0** (grid simulator session, `claude/grid-simulator`, pushed, checks pass, no PR; exploratory, books nothing; it asks Espen before opening and writes to the lead first). Under the plan: 75% clean power in 2035 (was 66%), 90% in 2040, 93% in 2050; coal open in 2035 51 GW (was 95); today's law 57% in 2035. Eased limits, 2035 clean share against 74.7%: building limits doubled 78.4%, connection limits doubled 76.4%, both 85.7%. The faster coal closings come from one rule, owners giving notice early once a scheduled carbon price promises losses, which has no record behind it; with only the odds fitted to 2015-2025 closings, 96 GW is open in 2035 (MOD-energy 99) and 67 GW closes in the final year (MOD-energy 77). On those odds, option B's dates cut the final year from 67 to 26 GW with little change in cost, prices or CO2; planned supply held in every region except a repeat of the December 2022 storm in the Mid-Atlantic, short in every run and up to about 3 GW deeper with dates. If owners do act early, the rush is in 2031 (54 GW), which dates from 2033 don't touch. The lead asked the simulator to mark the early-notice rule exploratory and show both 2035 results. Clean standard payments over the 2030s: the simulator's central $12B (2025 dollars) against #798's $42B (each year's dollars); ranges $2-212B and $20.5-205B.
- **Active sessions:** the lead; the reviewer `session_01UQzgBwtrGajpaBzi8E4uS7` (about 190,000 of 1,000,000). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (about 196,000 of 400,000) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 403,000 of 1,000,000). No workers. Finished, for Espen to archive: as listed in the handoff below.
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours; latest `trig_01NGcJSEdFQ8u1B8EdGQwat7`, 03:50 UTC); the reviewer's task `trig_0124Xp2dSP1Fw3oPkYwvpNQJ`. Disabled or fired, never deleted: `trig_017ZQjwaJrXxB1TqbZ9g6QoV` (former reviewer), the lead's earlier one-shots (`trig_01W5mjppQbSqor7ijBHeVrrw`, `trig_01A3vu7yxqdPEGe7X3wnieKv`, `trig_016b9FYWruvh2TjsHjq9cBDU`, `trig_01FQ9qscaA6HDBQnaKacshcf`, `trig_018npbYVctrvD1Hd3dAwH9gS`, `trig_01WgEaLK9HEqNCcx3e9ypN1j`, `trig_011QU4kyeyfQvc4rz1fJR3T9`, `trig_01KUMR14ThLmj1vzidStwzuv`, `trig_01AWN2B8d1Vk7CsxmsSkkwre`, `trig_018coKR6GY8XacnfG4gni7W8`, `trig_01FzpbsWkdvgmHEVjnJhQQ7H`, `trig_01Y9yWoyibUMHbrRsXRFZVUA`, `trig_01BADRx8zzRVRgQkoYPPubKg`, `trig_01NQD2mbpgGfp38gGkhNXLQm`, `trig_01XB1SjCd1p7mM4zcTy9H8A9`, `trig_014xiUoKnEPLD8JypE5CMe7x`, `trig_016aMfhp9CCVgkpWjn5fkSDa`), `trig_01Tcdx4Tb6fNhmJHmje2CnTy` and those listed below.
- **Waiting on Espen:** memo 11's questions once its PR is open; in the simulator's session, when to open the 0.6.0 PR.

**Owed, in order** (replaces the December 25 handoff's list below):
1. **Memo 11's PR and Espen's answers**, then one tier-3 PR recording, in Espen's own words, those answers, the #798 answers above, and Espen's December 25 directions on realism, on simulating each component from its drivers, and on the roles of MOD-grid and MOD-energy; then `CLI-11`'s rebooking after the choice.
2. **MOD-grid 0.6.0's PR**, when Espen says so.
3. **The scenario app** after #798's booking (read the live version first; only the data block changes).
4. **#769's leftovers** (as listed under December 24, 05:20).
5. **The farm bill's small items**, as item 5 of the December 24, 21:10 handoff.
6. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8.
7. **The next rightsizing** brings FY2056 debt back under 100%.

### Lead picture: December 25, about 21:45 UTC

**Where we are:** as in the handoff below. #794 (the handoff) merged at 21:30 UTC. Booked figures unchanged: FY2056 debt 102.589%.

- **Open PRs:** #793 (regional grid session, tier 2; waits on Codex's findings at `257aafb` and the reviewer); this one (tier 1, the board).
- **Merge queue:** #793, then MOD-energy 0.5.0 (regional grid session; if it moves results of record, one tier-3 PR with its booking, debt-account row, goal_cost line and Espen's label, like #784), then MOD-grid 0.6.0 (grid simulator session, started December 25 about 21:27 UTC under Espen's "fix the issues" go-ahead: owners and builders look ahead at the carbon price, upkeep tapers before a known closing date, the data center turn-down equation left open in #790, two dead settings removed, full rerun; books nothing; it asks Espen before opening a PR), then memo 11's revision.
- **Espen on gas-switching plants** (lead session, December 25 about 21:33 UTC, verbatim): "i remain skeptical that the government should subsidize inefficient conversions from coal to gas plants when the plants will still be making money off the new gas generation, but i'm open to it if you show me the reasoning." Not a decision. Both grid sessions were asked to make the switch to gas an owner's decision on cost in MOD-energy 0.5.0 and MOD-grid 0.6.0, to report how many GW switch with and without `CLI-11.07` eligibility, and to give memo 11's revision three versions of its point 1 (switchers don't qualify; qualify for the coal equipment they shut; qualify only with a date to stop burning gas or a run limit, the outgoing lead's middle path).
- **Active sessions:** the lead `session_01UQzgBwzPPdjmr5QwDf72tj`; the reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9` (about 443,000 tokens). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (about 360,000 of a 400,000 window: it may need a fresh session for MOD-energy 0.5.0, with Espen's OK) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 487,000 of 1,000,000). No workers.
- **Scheduled:** the lead's safety net `trig_01W5mjppQbSqor7ijBHeVrrw` (one-shot, December 26, 00:29 UTC, re-armed every three hours); the reviewer's task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`. Disabled, never deleted: `trig_01Tcdx4Tb6fNhmJHmje2CnTy` (outgoing lead's last safety net) and those below.
- **Espen leaning on memo 11's point 1** (lead session, December 25 about 21:50 UTC, verbatim): "i think i'm ok with the proposal to let the converted plants qualify then. i don't know if we need to complicate things further with a switching plant needing a date to stop burning gas or limits on how much it runs (as a condition of the loan. i'm ok with gas end dates and limits as separate policy tools) since the carbon price and clean electricity standard still apply to the gas plants ... but i appreciate you asking the grid sessions to model options, which is exactly why we have these models/simulations, and i want the decision to be informed by those results". A leaning, not yet a decision: the revised memo puts the three versions with the new runs, and Espen decides then. Working MOD-energy 0.5.0 runs (not final; they change as fixes land, latest from the regional session at about 21:51 UTC, after EPA's plant-by-plant pipeline costs replaced an assumed $60/kW): with the loans reaching switching plants, about 48 GW of coal switches to gas and 71 GW is left for the 2040 deadline; with loans only for plants that shut, 39 GW and 82 GW; with no loans, 39 GW and 90 GW; emissions nearly the same in all three. Rough debt effect if booked: about −0.10 point in FY2056 (corrected by the regional session at about 23:13 UTC: not from carbon price revenue, which the budget takes from the dossier's path rather than the model, but from the standard's payments and their offset, about −0.054, and lower clean energy credits, about −0.049; an estimate until the pipeline run; tier 3). The booking leaves two items out and names them in its PR: `CLI-11`'s cost still assumes early coal closures (goes with memo 11), and `REV-C1` stays on the dossier's path, about 3% above the model. Wind and solar connected in 2030 fall to 62.8 GW against the 70 GW goal (`DEC-2026-12-04-47`), 10.3% under the delivery test's 10%, because builders no longer act before 2029; whether to keep 70 as a goal that needs early equipment orders or restate it goes to Espen in the booking PR. The regional session holds the booking PR until MOD-grid 0.6.0's results are in, so it books once. The work is on `claude/mod-energy-050` (no PR; Espen allowed the second branch in that session).
- **Espen on realism in the models** (lead session, December 25 about 21:38 UTC, verbatim): "in general, i want realistic simulations and models, based on current information and law, but that "realism" shouldn't mean "approximate realism by constraining ambitions or possibilities" when it comes to modeling future policy changes proposed in project 2050 plans". The lead's reading, sent to both grid sessions: calibrate behavior under current law (before 2029) to observed records; under the plan, no caps taken from history (such as #793's 14.9 GW record year); keep a limit only where evidence shows a real constraint, labeled with its source and with a sensitivity run that eases it. #793's recommendation to cap closures at the record year is being amended before it merges.
- **Waiting on Espen:** memo 11's three questions, held until the new runs are in.

- **MOD-grid 0.6.0 is later** (grid simulator session, December 25 about 23:11 UTC): its full batch was stopped so that factory output, crews, firm-power ramps, grid-connection signings, line building, technology costs, rooftop solar, demand and current-law coal closing respond to their drivers, each a setting someone can change (Espen's 23:08 direction). MOD-energy 0.5.0 need not wait for it.

Owed: as in the handoff below, plus: record Espen's December 25 directions on realism, on simulating each component from its drivers, and on the roles of MOD-grid and MOD-energy as `DEC-` entries in their own words, in the tier-3 PR for memo 11's round of answers.

### Lead handoff: December 25, about 21:35 UTC

The outgoing lead `session_01UQzgBxEPmNq4Ejm5XtCp9G` hands over at about 525,000 tokens. The new lead, `session_01UQzgBwzPPdjmr5QwDf72tj`, takes this note as its picture.

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`), now with a round of model fixes Espen asked for. Booked: **FY2056 debt 102.589%**, FY2040 113.001%, FY2050 106.385% (#784). The debt rule in force accepts about 102.6% until the next rightsizing, plus AI items (`DEC-2026-12-25-01`). The scenario app is at version `1798172207-f2e7` (after #784).

- **Open PRs:** #793 (the regional grid session's further comparison of MOD-energy and MOD-grid, `dossiers/clean-power/regional/`, tier 2, books nothing; author `session_01UQzgBv5h5KpyDPdK7Ljbza`). It finds that MOD-energy's owners react to the carbon price from 2026, before the plan could be law, closing 105 GW of coal in 2026-29 against a record 14.9 GW a year. Reacting from 2029 with closures capped at that record gives 2030 greenhouse gases 24.2% below 2005 (not 28.3%), the standard's payments $37B over FY2030-39 (not $15B), and FY2056 debt about -0.04 point. Also this PR.
- **The model fixes Espen asked for** (regional grid session, December 25, verified there by that session; check its transcript before quoting): "Ok please fix the issues wherever they appear in the models/simulators/engines so we have more accurate projections, and then reassess the policy plans. I want to make sure we're able to simulate power plant owner behavior and utility and other actors' decisionmaking in response to the other factors (like cost, carbon price, etc) that are changing in the simulation. And then the energy model the budget books from should basically encode the assumptions we are most confident in, I think. But sort this out how you see fit". The regional session's plan, which the outgoing lead accepted: (1) #793 merges; (2) MOD-energy 0.5.0, owners and builders deciding on cost and expected price once the plan is law, in its own PR with before-and-after results; if results of record move booked rows, the booking goes with it as one tier-3 PR through the full pipeline with a debt-account row and Espen's label, like #784; (3) the grid simulator session puts the same rules in MOD-grid; (4) then the policy reassessment, memo 11 included. It is a go-ahead for model work, not for a policy change or booking.
- **Memo 11** (`dossiers/clean-power/memos/11-coal-closing-dates.md`, #791): Espen's direction to the lead, December 25 about 21:12 UTC: "The goal is for coal to close asap but keep workers and communities whole and to keep power supply stable by surging renewables. I don't want artificial restrictions on how much coal can close per year (maximum). I do think avoiding a bunch closing in the final year makes sense, and probably makes sense for the business perspective of the coal owners, too, who will be looking for ways to keep making money." Not a pick. The lead proposed revising B without its yearly slots (any fixed closing date through 2038, better loan terms for earlier dates), possibly with C's falling per-owner cap (a minimum pace, not a maximum), and asked three questions still open: revise memo 11 that way (and pair with C?); let gas-switching plants qualify for `CLI-11.07`'s refinancing loans for the coal equipment they shut (recommended yes); keep the CLI-11 row's growth after FY2040 for later gas plant and refinery closures (recommended keep). The regional session holds the revision until MOD-energy 0.5.0's runs are in. When Espen answers, record a DEC entry in their own words in a tier-3 PR.
- **Active sessions:** the reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9` (task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`). Espen's own, coordinating merges with the lead: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (400,000-token window, compacted on December 25) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 400,000 of 1,000,000). Both message the lead before each push. Finished, for Espen to archive: the decision worker `session_01UQzgBvUDfVmyeF7F5Ta7Bz` (#787), the option C worker `session_01UQzgBtGdqUkyBaSXdJwsoF` (#784), the former reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`, the former lead `session_01UQzgBumnotfzTNdzBWwfpa`, and those listed in the December 24 handoffs.
- **Scheduled:** the lead's safety net, a one-shot every three hours: the outgoing lead's last is `trig_01Tcdx4Tb6fNhmJHmje2CnTy` (December 26, 00:18 UTC), which the outgoing lead disables once the new lead confirms; the new lead arms its own. The reviewer's task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`. Disabled or fired, never deleted: `trig_01WTGYupqqRyMqB44iqtGVqB` (former reviewer), `trig_01PtjyVVZxfPCq5Tz5RmhPeA`, `trig_01ABLeoTfnMAQxzdkBpck6SM`, `trig_01JRqEPFRFgMDKoyxz8iDJPh`, `trig_014SdwPCpdNkUrModA59UbGc`, `trig_01E6EccZd1xXUxMBsUvdKUEy`, `trig_01DyM6fcL6jHA515H5Ug9Enb`, `trig_0173czbe337jw5kSbojrPKik`, `trig_01C5qtSFK6VrQSJgY494whHj`, and those listed in earlier handoffs.
- **Waiting on Espen:** memo 11's three questions (above); any label on the MOD-energy 0.5.0 booking when it comes.
- **Session cap:** three Claude sessions working at once, not counting Espen's own.

**Owed, in order** (replaces the 09:15 list below):
1. **The model fixes** in the regional session's order above; the lead runs the merge queue and makes sure a booking that moves results of record goes as one tier-3 PR.
2. **Memo 11's answers and revision**, after the new runs.
3. **#769's leftovers** (as listed under December 24, 05:20).
4. **The farm bill's small items**, as item 5 of the December 24, 21:10 handoff.
5. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app (read the live version first; a subagent can diff the 1.5 MB page so only the data block changes).
6. **The next rightsizing** brings FY2056 debt back under 100%.

**Notes for the new lead:** the `gh` search API is the way to watch for labels in a background loop; `update-branch` keeps approvals and labels when main moves; RF-052 can likely close at the ledger's next update; the rules-in-force page is at its 1,200-word limit, so the next status row needs a trim first.

### Lead picture: December 25, about 09:15 UTC

**Where we are:** as at 06:50 below. Merged since: #789 (the board), #790 (the grid simulator's follow-up, MOD-grid 0.5.1: Codex's five #783 findings answered, the comparison with MOD-energy 0.4.0, the new regional bills table) and #791 (memo 11, `dossiers/clean-power/memos/11-coal-closing-dates.md`: options for spreading coal closures over the 2030s; books nothing). The grid work Espen asked for on December 24 is merged. Booked, unchanged: FY2056 debt 102.589%. The debt rule in force reads about 102.6% until the next rightsizing, plus AI items (`DEC-2026-12-25-01`).

- **Open PRs:** this one (tier 1, the board).
- **Waiting on Espen (memo 11, put to them in the regional grid session and the lead session on December 25):**
  1. the option: A as decided, **B recommended** (closing dates spread over 2033-39 as the condition for `CLI-11.07`'s refinancing loans; about $0.14B, up to $0.85B, inside the $0.25B booked; about 0.0 point of FY2056 debt), C (B plus a falling cap on each owner) or D (B plus closing payments to private owners, $2-8B);
  2. whether plants that switch to gas qualify, for the coal equipment they shut (recommended yes);
  3. whether to keep the CLI-11 row's growth after FY2040, labeled for later refinery and gas plant closures (recommended keep; removing it is about -0.02 point).
  When Espen answers, the lead records it as a DEC entry in Espen's own words in a tier-3 PR (amending `CLI-11.07` if B, C or D).
- **Active sessions:** the lead (about 460,000 tokens: hand over before 600,000); the reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9`. Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev`. Finished, for Espen to archive: as listed at 06:50.
- **Scheduled:** the lead's safety net (one-shot, re-armed every three hours); the reviewer's task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`. Disabled or fired, never deleted: `trig_014SdwPCpdNkUrModA59UbGc` and those listed below.

**Owed, in order** (replaces the 06:50 list below):
1. **Memo 11's answers** (above), when Espen gives them.
2. **#769's leftovers** (as listed under December 24, 05:20).
3. **The farm bill's small items**, as item 5 of the 21:10 handoff.
4. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app.
5. **The next rightsizing** brings FY2056 debt back under 100%.

### Lead picture: December 25, about 06:50 UTC

**Where we are:** as at 04:30 below. Merged since: #785 (the board), #786 (the regional comparison of MOD-energy 0.4.0 with MOD-grid 0.5.0, the regional bills on 0.4.0, and a CLI-11 what-if on the simulator's coal closure dates; books nothing), #788 (its Codex fix) and #787 (on Espen's label, 06:45 UTC: `DEC-2026-12-25-01` records Espen's "1 and yes" to #784, and the debt rule in force now reads about 102.6% until the next rightsizing; `DEC-2026-12-25-02` makes `DEC-2026-12-22-11`'s record fixes (a) to (e), with (e) overtaken by `DEC-2026-12-24-05`). Booked, unchanged: FY2056 debt 102.589%.

- **Open PRs:** this one (tier 1, the board).
- **Merge queue:** the grid simulator's follow-up (`claude/grid-simulator`, Codex's #783 fixes and the MOD-energy 0.4.0 comparison), waiting on Espen's go-ahead in that session; then a small PR copying the new regional bills table onto the simulator's page.
- **For the next climate booking:** the booked CLI-11 row keeps growing with GDP after FY2040 (about $16B over FY2041-56; $23.5B over FY2030-50 against $15.5B for the booked closures), though the booked closures end in 2040 (#788). Decide whether that tail is meant to cover later closures. On the simulator's later closure dates, 33-65% of covered workers lose their jobs in 2038-40, against 7% as booked (#786): CLI-11's help may need to scale up in the late 2030s.
- **For the ledger's next update:** RF-052 can likely close (#784 met `DEC-2026-12-04-48`'s trigger), including that decision's second half on financing against outcome timelines.
- **Rules-in-force page:** at its 1,200-word limit since #787; the next status row needs a trim first.
- **Active sessions:** the lead; the reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9`. Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 395,000 tokens). Finished, for Espen to archive: the decision worker `session_01UQzgBvUDfVmyeF7F5Ta7Bz` (#787), the option C worker `session_01UQzgBtGdqUkyBaSXdJwsoF` (#784), the former lead `session_01UQzgBumnotfzTNdzBWwfpa`, the former reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`, and those listed in the 21:10 handoff below.
- **Scheduled:** the lead's safety net `trig_014SdwPCpdNkUrModA59UbGc` (one-shot, 09:09 UTC, re-armed every three hours); the reviewer's task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`. Disabled or fired, never deleted: `trig_01JRqEPFRFgMDKoyxz8iDJPh` and those listed below.
- **Waiting on Espen:** the go-ahead for the simulator's follow-up PR, in that session.

**Owed, in order** (replaces the 04:30 list below):
1. **The grid tools:** the simulator's follow-up, then the bills table on its page.
2. **#769's leftovers** (as listed under December 24, 05:20), now that `DEC-2026-12-22-11`'s record fixes are done.
3. **The farm bill's small items**, as item 5 of the 21:10 handoff.
4. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app.
5. **The next rightsizing** brings FY2056 debt back under 100%, and settles the CLI-11 tail question above.

### Lead picture: December 25, about 04:30 UTC

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`), with the grid work Espen asked to proceed semi-autonomously across sessions (December 24, about 22:13 UTC). Merged since the 22:10 picture: #782 (the board), #783 (the grid simulator, MOD-grid 0.5.0, tier 2: an exploratory planning aid that books nothing) and #784 (option C, on Espen's label at 04:15 UTC: `DEC-2026-12-24-05`; BAAJA in every case, the clean standard charged on sales, C3A and CXA following MOD-energy 0.4.0 after FY2040, CLI-1's window re-estimated by a labeled working assumption, +$128.1B). Booked: **FY2056 debt 102.589%**, FY2040 113.001%, FY2050 106.385% (one re-estimate row, #784). Espen's answers to #784's questions, lead session, December 25, just before the label: "1 and yes": offset option 1 (no offset now; the 1.6-point overshoot comes back at the next rightsizing) and the checkpoints reset to 113.001 and 106.385 (under `DEC-2026-12-05-14`). The scenario app was updated after #784 (version `1798172207-f2e7`).

- **Open PRs:** this one (tier 1, the board).
- **Merge queue:** the grid simulator's follow-up (Codex's five P2 findings on #783 fixed on `claude/grid-simulator` at `47c0b63`; the MOD-energy 0.4.0 comparison; a bills table), then the regional comparison note (`585e3828` on `claude/admiring-davinci-8h74jv`, `dossiers/clean-power/regional/` only), then a CLI-11 what-if on the simulator's coal dates (books nothing). Both grid sessions message the lead before each push.
- **For the next rightsizing:** the overshoot (2.6 points over the 100% goal). Offset options as #784 listed them: the six reserve trims (about -1.9), a further quarter point of the AGI surtax from FY2037 (about -0.9; B3's yearly path is now 10.0% in FY2039, so check room under the guard on the household model), or both (about -2.8). The grid simulator sits near MOD-energy's slow case (clean share 66% / 87% in 2035 / 2040; about $95B of standard payments in calendar 2031-39), so the booked central case may overstate debt: slow building means more payments and fewer credits.
- **Active sessions:** the lead; the reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9` (about 260,000 tokens). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (about 198,000) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 310,000). Finished, for Espen to archive: the option C worker `session_01UQzgBtGdqUkyBaSXdJwsoF` (#784), the former lead `session_01UQzgBumnotfzTNdzBWwfpa` and the former reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`, as well as those listed in the 21:10 handoff below.
- **Scheduled:** the lead's safety net `trig_01JRqEPFRFgMDKoyxz8iDJPh` (one-shot, December 25 at 06:07 UTC, re-armed every three hours); the reviewer's task `trig_017ZQjwaJrXxB1TqbZ9g6QoV`. Disabled or fired, never deleted: `trig_01WTGYupqqRyMqB44iqtGVqB` (the former reviewer's), `trig_01PtjyVVZxfPCq5Tz5RmhPeA`, `trig_01ABLeoTfnMAQxzdkBpck6SM`, and those listed in the handoff below.
- **Waiting on Espen:** nothing.
- **Session cap:** three Claude sessions working at once, not counting Espen's own.

**Owed, in order** (replaces the 22:10 list below):
1. **The grid tools** in the merge-queue order above.
2. **The climate clean-up's end:** the lead's record fixes for `DEC-2026-12-22-11` (a) to (e) in a decision PR, then #769's leftovers (as listed under December 24, 05:20).
3. **The farm bill's small items**, as item 5 of the 21:10 handoff.
4. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app.
5. **The next rightsizing** brings FY2056 debt back under 100% (above).

### Lead picture: December 24, about 22:10 UTC

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`). Steps 1-4 are merged; what's left is in "Owed" below. Merged since the 05:20 picture: #770 (the farm bill's baseline update, kept by `DEC-2026-12-24-03`), #778 (the energy model fix's follow-up), #779 (`DEC-2026-12-24-02`, the farm bill as partial progress), #781 (this lead's handoff) and #780 (on Espen's label, December 24 at 22:04 UTC: `-03`, and `-04`, which makes any change to the current-law baseline tier 3 in `.github/merge-policy.json` and `charter/STANDARDS.md`). Booked, unchanged: **FY2056 debt 100.945%**, FY2040 112.356%, FY2050 105.146%. The scenario app is at version `1798094503-032c` (after #770).

- **Open PRs:** this one (tier 2, the board).
- **Merge queue:** the grid simulator (tier 1 planning aid that books nothing; it touches none of `-04`'s baseline files), then the regional comparison note under `dossiers/clean-power/regional/`, then any BAAJA booking (tier 3). Both grid sessions message the lead before each push.
- **Active sessions:** the lead; the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9` (about 489,000 tokens at 21:00 UTC: hand it over before 600,000). Espen's own: the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` (about 264,000 of a 400,000 window) and the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (about 136,000; a full rerun in progress). The former lead `session_01UQzgBumnotfzTNdzBWwfpa` has stepped back.
- **The BAAJA basis for C3A, revised figures** (the regional grid session, about 21:02 UTC, replacing the 18:40 figures in the handoff below; what-ifs at `b64306d`, not the full pipeline, not checked by the lead). Two errors in the booked C3A line weigh more than BAAJA: after FY2040 the line grows with GDP while MOD-energy has the payments falling, and MOD-energy charges the standard on generation where CLI-3A.01 says a share of sales (the simulator's 2025 sales-to-demand ratio, 0.921, is unchecked). FY2056 debt: both fixes without BAAJA 102.16%; with BAAJA, CLI-1's FY2030-39 cost tied to the model, CLI-4R, CLI-1R1 and the carbon price lines 102.48% (FY2040 112.94%, FY2050 106.29%; build ceiling low / high 101.85% / 102.68%). C3A over FY2030-39: $167.0B booked, about $15B with the fixes and BAAJA at the central pace, $172B at the low pace. The session has asked Espen whether to prepare one budget change with both fixes, BAAJA and the updated credit costs, each effect shown separately, with offset options. Fix 2 needs a MOD-energy change (version and changelog).
- **Scheduled:** the lead's safety net `trig_01PtjyVVZxfPCq5Tz5RmhPeA` (one-shot, December 25 at 00:03 UTC, re-armed every three hours); the reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Disabled or fired, never deleted: those listed in the handoff below.
- **Waiting on Espen:** the BAAJA basis (in the regional grid session).
- **Session cap:** three Claude sessions working at once, not counting Espen's own.

**Owed, in order** (replaces the 21:10 handoff list below):
1. **The BAAJA basis for C3A and the two C3A errors** (above), when Espen answers: one booking PR through the full pipeline with a debt-account row and named offsets, tier 3.
2. **The grid tools** in the merge-queue order above, as their sessions ask.
3. **The climate clean-up's end:** the lead's record fixes for `DEC-2026-12-22-11` (a) to (e) in a decision PR, then #769's leftovers (as listed under December 24, 05:20).
4. **The farm bill's small items**, as item 5 of the 21:10 handoff.
5. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app.

### Lead handoff: December 24, about 21:10 UTC

The outgoing lead `session_01UQzgBumnotfzTNdzBWwfpa` hands over at about 520,000 tokens. The new lead, `session_01UQzgBxEPmNq4Ejm5XtCp9G`, takes this note as its picture. Former lead `session_01UQzgBumnotfzTNdzBWwfpa`, December 24: it covered #771, #772 and #776 (SNAP option (b), `DEC-2026-12-24-01`), #769, #773 to #775 (grid follow-ups), #774 and #778 (the energy model fix), #770 (the farm bill), #777, #779 (`-02`), #780 (`-03`, `-04`), and the scenario app's updates after #774 and #770.

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`). Steps 1-4 are merged; what's left is in "Owed". Booked: **FY2056 debt 100.945%**, FY2040 112.356%, FY2050 105.146%. #770 added the farm bill's delay of SNAP's state share to the baseline (+0.036 point, a re-estimate). It merged as tier 2 under the rules then in force; Espen confirmed it (`-03`). The scenario app (https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva) was last updated after #770 (version `1798094503-032c`).

- **Open PRs:**
  - #780 (tier 3, the outgoing lead's PR; its author is gone, so the new lead takes it over): Espen's two answers of 18:10 UTC (keep #770; the current-law baseline needs Espen's label), as decisions -03 and -04. New tier-3 rules in `.github/merge-policy.json` cover `models/data/budget/post-february.csv`, `models/data/budget/cbo-*.csv` and `models/data/fiscal-baseline.csv`, which is taken out of `generated_outputs`. It is approved at `2091857`, Codex is clean and CI is green. It waits only on Espen's label (asked at about 18:36 UTC). If main moves after the label, update its branch at once.
- **Active sessions:** the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`. Espen's own, not ours to drive but coordinating merges with the lead (Espen, December 24):
  - the regional grid session `session_01UQzgBv5h5KpyDPdK7Ljbza` ("Project 2050 U.S. grid transition");
  - the grid simulator `session_01UQzgBt22G3bVFU8Xsrtpev` (branch `claude/grid-simulator`, 232 files under `models/tools/grid`). It opens no PR unless Espen asks.
  Espen asked those two to combine their tools to the repository's standards. The interactive pages can stay in Claude. The lead's answer (December 24, about 18:27 UTC):
  - the simulator goes in as a planning aid that books nothing, tier 1, with a MOD- ID in `models/toolkit.csv`, a model card and tests, and no generated run files;
  - merge order: #780, the simulator, a comparison note under `dossiers/clean-power/regional/`, then any BAAJA booking (tier 3);
  - they message the lead before each push.
- **Finished, for Espen to archive:** the farm bill worker `session_01UQzgBw8uLP1qCW5sjRHjG6`, the SNAP worker `session_01UQzgBugJehf2ao35rvrA1f`, the step 4 worker `session_01UQzgBuLiS6shUim92KoZoC` and the grid follow-ups worker `session_01UQzgBwgqU4H1PmLWMEEFvD`.
- **The BAAJA basis for C3A** (owed item 2 below). Espen approved a test run, not a booking. The regional grid session ran it as a what-if at `b64306d`, outside the booking pipeline, and is putting the choice to Espen in its own session. FY2040 / FY2050 / FY2056 debt changes:
  - C3A and CXA alone: +0.14 / +0.49 / +0.71;
  - every energy-model line: +0.11 / +0.38 / +0.59, about 101.54% in FY2056 (range 100.5 to 101.9).
  It found two issues outside today's rules:
  - C3A after FY2040 is carried forward with GDP, while the model has it falling: +0.41 point on today's basis;
  - CLI-1 in FY2030-39 is not tied to the model, and with BAAJA it costs 17% more: about +0.33.
  Any booking needs the full pipeline, a debt-account row and Espen's label.
- **Scheduled:** the lead's safety net, a one-shot every three hours. The outgoing lead's last one fired at 20:59 UTC and was not re-armed; the new lead arms its own. Also the reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Disabled or fired, never deleted: `trig_011ivNrA2251GZ3RPD73iZDM`, `trig_01RVPEbtBT4jJMnuSFqCXn4M`, `trig_01CjVSBvCXhKhB9FpfDEdy2M`, `trig_01W2HULvtpTzpSPzGv9Gh5Nu`, `trig_0114Fj4PpZ2wSe86DArDtpZN`, `trig_01RYdc2wZQ7PJEbi3KdbKWoi`, `trig_01CubiJzN2PohfGW3gLtKvo5`, `trig_011hMdwbbZW2GwY9LoouMRGY`.
- **Waiting on Espen:** #780's label; the BAAJA basis (in the regional grid session).
- **Session cap:** three Claude sessions working at once, not counting Espen's own. The grid simulator came from Espen's desktop session, so it counts as Espen's.

**Owed, in order** (replaces the December 24, 05:20 list below):
1. **#780,** then a board PR folding in this note's merges (#770, #778, #779, #780).
2. **The BAAJA basis for C3A** (above), when Espen answers in the regional grid session: a booking PR through the full pipeline, tier 3.
3. **The grid tools** in the order above, as their sessions ask.
4. **The climate clean-up's end:** the lead's record fixes for `DEC-2026-12-22-11` (a) to (e) in a decision PR, then #769's leftovers (as listed under December 24, 05:20).
5. **The farm bill's small items** (#770's description; agents' calls, for information): INC-2.01 kept as decided; checkpoints left unless CBO's score moves the figures; S09's crop-insurance base rechecked when CBO scores H.R. 11270; CLI-13 checked against its sec. 12632(b) rescission of IRA sec. 21002(a).
6. **The brief's pin** (`10954d2`), then December 23's items 2 and 4 to 8. After each booking, update the scenario app from the rebuilt `models/tools/budget/scenario-app/scenario-app.html`. Read the live version first: the server wraps the page, and only its data block should differ.

### Lead picture: December 24, about 05:20 UTC

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`). Step 4 merged (#769, on Espen's label). The energy model fix merged (#774, on Espen's label, from Espen's own session `session_01UQzgBv5h5KpyDPdK7Ljbza`). It counts the credits once, counts 59 GW of existing plants (RF-053 closed) and rebooks C3A to $167.0B. Espen chose SNAP option (b) (`DEC-2026-12-24-01`, #772), and #776 wrote it into CLI-5H.01. Also merged: #771 (this lead's handoff), #773 and #775 (the grid follow-ups: delivery 0.29.0 events for CLI-6A.04 and CLI-10.04, and EV-CLP-760 to -785). Booked: **FY2056 debt 100.91%** (was 100.94%). The scenario app was updated after #774 (version `1798089383-0dc8`).

- **Merge order:** #770 (the farm bill, tier 3) is rebuilding on main at MOD-budget 0.36.0 and delivery 0.31.0. FY2056 debt is about +0.04 point, 100.91% to about 100.95%, to be confirmed by the rebuild. The reviewer's request for changes on `5b9f28f` is for merge reasons only. Espen's session may open a routine PR (site figures 87%, 42% and about $410 with a re-pin; regional bills and the Mid-Atlantic supply notes). Whichever lands second merges main.
- **Active sessions:** the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9` (about 320,000 tokens); the farm bill worker `session_01UQzgBw8uLP1qCW5sjRHjG6` (about 490,000; report-back the lead). Finished, for Espen to archive: the SNAP worker `session_01UQzgBugJehf2ao35rvrA1f`, the step 4 worker `session_01UQzgBuLiS6shUim92KoZoC` and the grid follow-ups worker `session_01UQzgBwgqU4H1PmLWMEEFvD`. The former lead `session_01UQzgBt7p1foZdUrZ5ksnYp` is quiet.
- **Scheduled:** the lead's safety net `trig_01RVPEbtBT4jJMnuSFqCXn4M` (05:52 UTC, re-armed every three hours); the reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Disabled or fired, never deleted: `trig_011ivNrA2251GZ3RPD73iZDM` and the outgoing lead's `trig_01Sz9cj1LyDpNnrb6edxxM6i`.
- **Waiting on Espen:** #770's label, once it is approved and current.
- **To record as a decision** when #770 comes to Espen: Espen's framing of the farm bill (December 23, quoted in the handoff below).

**Owed, in order** (replaces the December 24 handoff list below):
1. **#770 (the farm bill),** then a decision PR recording Espen's framing.
2. **The BAAJA basis for the clean standard's payments (C3A),** a question for Espen (#774's "For the board"). On the corrected model with BAAJA, the payments are $98B over FY2030-39 and $18B in FY2040. Booked: $167B and $42B, from the results of record, which leave BAAJA out. Moving the booking lowers receipts, so it needs its own run and Espen's decision.
3. **The climate clean-up's end:** the lead's record fixes for `DEC-2026-12-22-11` (a) to (e) in a decision PR. Then #769's leftovers:
   - CLI-5's vehicle split, which needs the `climate` scoring method to support splits;
   - the LAB-18, CLI-7, CLI-10 and CLI-3A rail mismatches, which no December 22 answer decides;
   - R1's Byrd out-years ($136B more after FY2039 was added);
   - #764's CLI-9.02 phasing and CLI-1A.01 stacking;
   - SRC-4632's "ROWE from January 2028".
4. **#774's follow-ups** (Espen's session): the site's 87%, 42% and about $410 with a re-pin.
5. **The brief's pin** (`10954d2`): 8 fiscal claims; "aim-for-now" is stale.
6. As December 23's items 2, 4, 5, 6, 7 and 8 below. After each booking, update the scenario app.

### Lead handoff: December 24, about 00:00 UTC

The outgoing lead `session_01UQzgBt7p1foZdUrZ5ksnYp` hands over at about 570,000 tokens. The new lead, `session_01UQzgBumnotfzTNdzBWwfpa`, takes this note as its picture (the first successor started, `session_01UQzgBvamoNJw826QvF9Rhc`, failed to start and is archived). Former lead `session_01UQzgBt7p1foZdUrZ5ksnYp`: December 21-23; it covered the Corps follow-ups, the December 22 decisions (#749, #752), the climate bookings (#753), the household-explorer fixes (#754-#756), the climate clean-up steps 1-4 (#758, #761-#764, #768, #769), the regional grid decisions (#760), the SNAP allowance check (#765, #766) and the farm bill's start.

**Where we are:** stage I (wave two), the climate step's clean-up (`DEC-2026-12-22-12`). Steps 1-3 merged December 23 (#758, #761, #762, #763, #764); the regional grid design and its decisions merged (#757, #760: `DEC-2026-12-23-01` to `-05`; #768 wrote them into the clean power files). Step 4 (#769) waits on Espen's label. Booked: FY2056 debt 100.94%; checkpoints 112.34% (FY2040), 105.13% (FY2050); unchanged since #753.

- **Open PRs:**
  - #769 (tier 3; clean-up step 4, ledger rails and `votes-bills.csv`; author `session_01UQzgBuLiS6shUim92KoZoC`): approved at `bd21afb`, Codex clean, CI green; waits only on Espen's label. A merge queue hold was put on other pushes for it; if main moves, merge main into it right after the label.
  - #770 (2026 farm bill, H.R. 11270; author `session_01UQzgBw8uLP1qCW5sjRHjG6`): draft while its rebuild and debt-account row finish. It changes adopted inputs, so expect tier 3 and Espen's label.
  - Coming: the MOD-energy fix (Espen's own session `session_01UQzgBv5h5KpyDPdK7Ljbza`: the retail credit double count, program money in `retailNetCredits`, and the 59 GW capacity gap behind RF-053, with #768's follow-ups 3 and 4 if they fit). Tier 3; moves C3A ($157B to $167B FY2030-39) and other lines. Grid follow-ups (`claude/grid-followups`, `session_01UQzgBwgqU4H1PmLWMEEFvD`: delivery 0.29.0 events for CLI-6A.04 and CLI-10.04, 26 evidence entries for #757's sources) are held locally until #769 merges.
- **Active sessions:** the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9` (about 130,000 tokens); the farm bill worker `session_01UQzgBw8uLP1qCW5sjRHjG6`; the SNAP allowance worker `session_01UQzgBugJehf2ao35rvrA1f` (#765, #766 merged; holding its repricing until #770 merges); clean-up step 4 worker `session_01UQzgBuLiS6shUim92KoZoC` (#769); clean-up step 2 worker `session_01UQzgBwgqU4H1PmLWMEEFvD` (grid follow-ups). Espen's own sessions run alongside and are not ours to drive: the regional grid design (`session_01UQzgBv5h5KpyDPdK7Ljbza`) and two competing grid build-out simulators (Espen, December 23: "you can kind of let those proceed in the background"). All report to the lead.
- **Waiting on Espen:** #769's label; the SNAP choice (below); later #770's and the MOD-energy fix's labels.
- **The SNAP question (#765, #766):** the automatic bill credit is a LIHEAP payment made on the household's behalf, so under the restored rule it gives every SNAP household it reaches the heating-and-cooling utility allowance: about 3.6 million households, about $86 a month, about $3.8B a year ($1.5-6.9B), about +0.3 point of FY2056 debt (provisional until #770). Options: (b) the act says the credit doesn't count, no cost (recommended); (c) elderly or disabled only, about $1.9B a year; (a) let it count. Asked of Espen; no answer yet.
- **To record as a decision** when #770 comes to Espen: Espen's framing, December 23, about 21:15 UTC, lead session: "the recently passed farm bill is a compromise between Dems and GOP in the final weeks of Trump's republican trifecta, and it softens some of the harmful cuts the GOP enacted in the OBBBA but Dems will need to go further to reverse them and correct food and safety net policy when they have opportunity to do so while in divided govt 2027-28, and if in their own trifecta come 2029. Treat the updates from the farm bill as partial progress toward the world project 2050 imagines." The farm bill worker has it as its standing instruction.
- **Scheduled:** the lead's safety net, a one-shot every three hours (the outgoing lead's last one fires December 24 at about 02:45 UTC into the outgoing session; the new lead re-arms its own and the outgoing one is disabled). The reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Never delete a task.
- **Session cap:** three Claude sessions working at once, not counting Espen's own.

**Owed, in order:**
1. **The climate clean-up's end:** #769; the lead's record fixes for `DEC-2026-12-22-11` (a) to (e) in a decision PR; #768's and #769's leftovers (CLI-5's vehicle split; CLI-7, CLI-10 and CLI-3A rails; R1's Byrd out-years; #764's CLI-9.02 phasing and CLI-1A.01 stacking; SRC-4632's "ROWE from January 2028").
2. **The farm bill (#770), then the SNAP repricing and Espen's choice.**
3. **The MOD-energy fix** (Espen's session), one tier-3 PR at a time with #770.
4. **The brief's pin** (`10954d2`): 8 fiscal claims; "aim-for-now" is stale (booked 100.94% is past the 100% goal on `DEC-2026-12-20-02`, `-22-01`, `-22-15`).
5. As December 23's items 2, 4, 5, 6, 7 and 8 below (#717's scenario-app step; CLI-14P; the L4 pieces, with low-income fares; the AI bookings; Corps dates; republish the scenario app after each booking).

### Lead picture: December 23, about 08:40 UTC

**Where we are:** stage I (wave two), the climate step. Every Espen answer is recorded (`DEC-2026-12-22-01` to `-22`: #749 and #752, merged December 22 on Espen's labels), and the climate answers are booked (#753, merged December 23 at about 04:14 UTC on Espen's label, which also confirmed the checkpoint reset). The clean-up has begun in `-12`'s order: step 1, the clean power public case and site, is a draft (#758) for Espen's read. Separately, seven fixes found by Espen's household-explorer session merged (#754, #755, #756): the SNAP standard deduction for households of four or more, and stale dates for paid leave, the housing right, long-term care, pre-K, the health exemption band and the per-mile charges.

- **Booked now:** FY2056 debt 100.94% (#753, +0.071); checkpoints reset to 112.34% (FY2040) and 105.13% (FY2050). The 75-year test passes. The scenario app was republished after #753 (version `1798003883-792d`).
- **Active sessions:** the lead; the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9` (about 383,000 tokens at last check); the clean-up step 1 worker `session_01UQzgBucUiq1pDJiBD4Donb` (Most capable, report-back the lead), waiting for Espen's read of #758. Archived December 23: the climate worker (`session_01UQzgBtRCYFBqe734skm7Zw`, #748, #751, #753) and the fixes worker (`session_01UQzgBvZFmzfNc69xGR7oYB`, #754 to #756).
- **Open PRs:** #758 (tier 2, draft: clean-up step 1, the public case and site; Espen reads it first, then the reviewer); #757 (tier 2, draft: a regional design for the grid, from Espen's own session `session_01UQzgBv5h5KpyDPdK7Ljbza`, with five asks for Espen; the lead does not drive it). Merged December 22-23: #752, #753, #754, #755, #756.
- **Scheduled:** the lead's safety net, a one-shot re-armed about every three hours (the current one is named in the lead's latest check); the reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Disabled or fired, never deleted: the safety nets before it (`trig_015Jaaci5vcyvLy935t1V6fq`, `trig_018R1zayDJGSzywxzbzsD2gV`, `trig_01QhLhMwQMFMJ7GbT2Q9xzL9`, `trig_01Pj5YYwTPWoy8ifj6R6CeEN`, `trig_01H9gfiMep2XcGzSFeySo8kr`, `trig_019dCuyLTYVPFEQ6QjHptjqE`, `trig_01VQ7K2nTF4cmz8RvTvFBi2e`, `trig_01PGPKj7aYspFeGDzXzRWjc7`, `trig_013kFEDEJD9HG98gk6xR5cVz`, `trig_01MxWwwyynaeRyA7BbXMHCQY`) and those listed under December 22 and 21.
- **Waiting on Espen:** a read of #758's public case; #757's five asks (Espen's own session).
- **Session cap:** three.

**Owed, in order** (replaces the December 22 list below):
1. **The climate clean-up** (`DEC-2026-12-22-12`): step 1, the public case and site (#758, with Espen); then the clean power specification and a rebuilt `provisions.json` carrying `-03` to `-07` and `-16` to `-22` (the dates #758 cut from the site come back here); then transportation, the secure floor and fair financing; last the ledger rails, `votes-bills.csv` and the record fixes in `-11`. #753's notes: the specification's Weatherization "250,000" is a wording fix (CLI-5W pays for 500,000 more homes a year); the $1.73 trillion climate total needs a recount.
2. **#717's scenario-app step:** fix the C43 and HS3 cards' "under-booked" text and `top_income.py`'s check.
3. **The front-door pin:** the public site's front-door pin has drift in six cited files since `b8daf5733318`; a person re-pins it.
4. **CLI-14P's split by agency** settles RF-561 and RF-562. It can ride the climate clean-up.
5. **The L4 priority pieces** for education and transportation: a short list for Espen. Transportation's includes low-income transit fares (`DEC-2026-12-22-22`) and ports and inland waterways at current law (`DEC-2026-12-21-07`).
6. **The AI dossier's bookings** (AI-10 at FY2024, `DEC-2026-12-19-01`) may go past about 100.9% (`DEC-2026-12-22-01`).
7. **Corps follow-ups on dates, not now:** as item 7 of December 21.
8. **After each booking**, republish the scenario app (https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva). Read the live version first.

### Lead picture: December 22, about 06:10 UTC

**Where we are:** stage I (wave two). The Corps work is done, and so are owed items 1 and 2 of December 21 (#742, #743, #745, and #744, merged December 22 at 01:36 UTC on Espen's label). The climate step has started (`DEC-2026-12-22-02`). Espen answered its ten recommendations the same night, and confirmed the methane fee's terms (`DEC-2026-12-22-03` to `-13`, #749, merged December 22 on Espen's label); they may be booked past about 100.9% (`-15`). Its aim is to audit the climate plans broadly and to speed the policies that reach residents directly: bill credits, LIHEAP and the like (`-14`). At about 06:00 UTC Espen took all seven of the resident-delivery audit's recommended answers (`-16` to `-22`, this PR): the IRA home rebates restored by executive action, HHS's LIHEAP office rebuilt in FY2029, Weatherization heat pumps and 25C moved to R1, 25D and the vehicle credits kept in R2, an NFIP bridge, and low-income fares left for L4; about +0.014 point. When the AI dossier's items are booked, FY2056 debt may pass the about 100.9% accepted, until the next rightsizing (`DEC-2026-12-22-01`).

- **Booked now:** unchanged since #740: FY2056 debt 100.87%; checkpoints 112.268% (FY2040) and 105.050% (FY2050).
- **Active sessions:** the lead; the reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`; the climate worker `session_01UQzgBtRCYFBqe734skm7Zw` (Most capable, report-back the lead). Its first PR lands the six climate notes from `claude/climate-bills-analysis` (`0e4a753`), refreshed against main, and prices `DEC-2026-12-22-05` (45Y and 48E in R1; in practice wind and solar, since storage, nuclear and geothermal kept them) on the energy model: about $13B, +0.04 point. Its second PR, #751 (merged December 22), holds the broad audit and the list of resident-facing provisions, with numbered questions for Espen. Espen's own "Project 2050 climate policy analysis" session (`session_01UQzgBt2tbuQNVWrXeVfNgW`) wrote the notes and has handed them over. At Espen's request (December 22), the lead archived the finished sessions: #742's worker, the four Corps workers, the former reviewer, the former lead and the small-items worker.
- **Open PRs:** this one (tier 3: the decision log, `DEC-2026-12-22-16` to `-22`). Merged December 22: #748 (the climate notes and the R1 power-credit price), #749 (decisions `-01` to `-15`), #751 (the climate audit and faster help for residents; it replaced #750).
- **Scheduled:** the lead's safety net, a one-shot re-armed about every three hours (`trig_013kFEDEJD9HG98gk6xR5cVz`, 08:22 UTC); the reviewer's task `trig_01WTGYupqqRyMqB44iqtGVqB`. Disabled or fired, never deleted: the safety nets before it (`trig_01MxWwwyynaeRyA7BbXMHCQY`, `trig_01QyFsqiGJMZfvMUKzaVtQW6`, `trig_01BWnrRtfgKWFTP97AQmbVgp`, `trig_01RqetRTZUyhMpXcVjC8tr2j`, `trig_01CMrGLeKQbJbuyqMfaiUApw`, `trig_01WULK3izyhoSxDWMhutmNft`, `trig_01KTjBgJ8cqNVzcdsrZ9qfCD`), `trig_01J52eeN8EAT9NzFh9SB7Pxh`, `trig_014rRWgLtSMYoGbA8qWkqSHP` and those listed under December 21.
- **Waiting on Espen:** this PR's label.
- **Session cap:** three.

**Owed, in order** (replaces the December 21 list below):
1. **The climate step** (`DEC-2026-12-22-02` to `-22`): the notes, the R1 power-credit price, the broad audit and Espen's answers are done; next, booking `-03` to `-07`, `-17` and `-19` (with the checks in `-16` and `-18`), and the clean-up in `-12`'s order, the public case first, shown to Espen before it goes up.
2. **#717's scenario-app step:** fix the C43 and HS3 cards' "under-booked" text and `top_income.py`'s check.
3. **The front-door pin:** the public site's front-door pin has drift in six cited files since `b8daf5733318`; a person re-pins it (#744's worker).
4. **CLI-14P's split by agency** settles RF-561 and RF-562. It can ride the climate clean-up.
5. **The L4 priority pieces** for education and transportation: a short list for Espen. Transportation's L4 pieces state ports and inland waterways at current law (`DEC-2026-12-21-07`).
6. **The AI dossier's bookings** (AI-10 at FY2024, `DEC-2026-12-19-01`) may go past about 100.9% (`DEC-2026-12-22-01`).
7. **Corps follow-ups on dates, not now:** as item 7 of December 21.
8. **After each booking**, republish the scenario app (https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva). Read the live version first.

- **Espen** is on Pacific time until about January 9: the bedtime rule applies from 12:30 am PT (08:30 to 15:00 UTC).

### Lead picture: December 21, about 06:10 UTC

**Where we are:** stage I (wave two). Owed item 1 of December 20 is done, and the Corps work Espen asked for on December 20 with it:
- **#734** booked the NIH, NSF and Corps restores to FY2024 (`DEC-2026-12-19-01`, `-03`); **#735** priced options for the Corps' expansion.
- **#737** recorded Espen's December 20 answers (`DEC-2026-12-20-01` to `-03`): checkpoints on #734's path; the Corps grows by option C; a review of the Corps.
- **#736**, the review of the Corps (`dossiers/foundations/notes/corps-review.md`): the binding limits are staff, execution (about $45B unspent) and sponsors' shares; BAAJA does most of what law can; WRDA 2026 passed Congress December 19.
- **#739** recorded Espen's December 21 answers to the review's questions (`DEC-2026-12-21-01` to `-09`).
- **#738** booked option C (Regulatory Program +50%, about 650 staff over FY2030-32; construction +$3.0B a year in FY2024 dollars).
- **#740** booked `DEC-2026-12-21-04`: BAAJA sec. 1307's $150M a year for ESA consultation (about 75% FWS, 25% NOAA Fisheries) from FY2030, carried past FY2031, and $50M a year (FY2024 dollars) for NOAA Fisheries' other permit work (options $15M, $50M, $80M; `dossiers/foundations/notes/consultation-booking.md`).
- **Booked now:** **FY2056 debt 100.87%** (accepted up to about 100.9%, `DEC-2026-12-20-02`); checkpoints 112.268% (FY2040) and 105.050% (FY2050) (`DEC-2026-12-21-01`); #740's path sits 0.005 and 0.010 point above them, reported only.
- **The scenario app** was republished after #738 (version 29) and after #740 (version 30). Only its data block changed.

**Owed, in order:**
1. **#717's scenario-app step:** fix the C43 and HS3 cards' "under-booked" text and `top_income.py`'s check. #730 changed the HS3 lever to move HS3 and HS3L together.
2. **Small items:**
   - restore "with the supporting levers" to `DEC-2026-12-04-23`'s status note, if the rules page (1,198 of 1,200 words) allows;
   - the rules page's goal line doesn't say FY2056 over 100% is accepted for now (`DEC-2026-12-18-02`, `-19-03`, `-20-02`);
   - transportation memo 7's wording note (line 155);
   - `models/tools/household/MODEL-CARD.md`'s version;
   - a risk-register line for emergency disaster money outside the baseline (FEMA);
   - the stale `day.html` preview the full checks report;
   - catalogue #740's budget documents in `library/` with `fetch_public.py` (light tier).
3. **When AI-10 is booked:** public broadcasting's +0.04 takes FY2056 to about 100.91%, just above the about 100.9% accepted. Ask Espen then: accept up to about 100.95%, or name an offset.
4. **CLI-14P's split by agency** settles RF-561 (a possible double count of Corps permit staff in CBO's baseline) and RF-562 (CLI-14P and CAP-7 may both pay for NOAA Fisheries' rehiring).
5. **The L4 priority pieces** for education and transportation: a short list for Espen. Transportation's L4 pieces also state ports and inland waterways at current law (`DEC-2026-12-21-07`).
6. **The climate policy review and a rearrangement of the schedule**, at the next natural stopping point (Espen, December 17 and 18). The Corps work's end is a candidate: ask Espen. Start from branch `claude/climate-bills-analysis` (`508b4d7`; four notes; the first two need Role/Status lines in a PR).
7. **Corps follow-ups on dates, not now:** option C's FY2032 permit tranche waits on a first-year reading of district counts and the NAPA workforce study (`DEC-2026-12-21-03`); the faster-permit measure is a review trigger (`-08`); general permits at the 2031 reissuance (`-06`).
8. **After each booking**, republish the scenario app (https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva). Read the live version first; for a data-only rebuild, diff the page outside its data block.

- **Espen** is on Pacific time until about January 9: the bedtime rule applies from 12:30 am PT.
- **Lesson from #730 and #739:** ask Espen for a label only after the reviewer approves the current head, Codex's review of that head is finished with nothing open, and CI is green. After one tier-3 PR merges, the next one falls behind main: its author merges main once (the label and approval carry when the diff is unchanged).

### Lead picture: December 17, about 06:35 UTC

**Where we are:** stage I (wave two).
- **Education is booked and at L3.** #710 booked it (FY2056 debt 99.07%). #715, the L3 close-out (I-5), merged at 06:12 UTC: 22 EDU rows are at L3, the L3 re-check passed and no booked figure moved.
- **The transportation fuel-tax revisit** (I-6, memo 7) merged as #714.
- **Espen answered the three open memos at about 06:25 UTC: "Yes to all three"** (`DEC-2026-12-17-01` to `-03`, this PR):
  - education memo 7 B: the evaluation set-aside is a fixed $300M a year, about −0.02 point;
  - education memo 8 A: an automatic way out of default below 150% of poverty, inside the booked $10B;
  - transportation memo 7 A: the fuel-tax steps are kept, dated January 1, about +0.04 point.
- **The C43/HS3 check** (#717) and **the HS3-G6 joint re-estimate** (#719) merged. C43 is booked about right. The HS3-G6 gap is mostly design: G6 was priced with no exemption. **Espen answered at about 07:20 UTC: "Keep it broad"** (`DEC-2026-12-17-04`, this PR). The re-estimate books about −$12.8B in FY2040, taking FY2056 debt to about 99.8% (range 98.0-100.8%). It comes after a household run for heirs below the top fifth, and the low end is carried as a named yield risk.
- Owed from #717: HS3's yield risk in the settlement's part 5 and the risk register; a scenario-app step to fix the C43 and HS3 cards' "under-booked" text and `top_income.py`'s check. Owed from #718's review: restore "with the supporting levers" to `DEC-2026-12-04-23`'s status note if the word count allows.
- **Two follow-ups book these** after this PR merges: EDU-10.03's fixed amount, and the January 1 dates in the transportation model and MR1's note. Both are small, the two netting to about +0.02 point; each counts toward the 0.25-point sum of small bookings.
- **Worker, report-back the lead:**
  - the outcomes follow-ups (board Next item 2): `session_01UQzgBuPy9Fv3sdPfCmg8ob`, started 06:13 UTC;
- **Next when the cap allows:** the two follow-ups above, then a proposed short list of education and transportation priority pieces for L4, for Espen.

### Lead picture: December 14, about 19:15 UTC

**Where we are:** stage I (wave two). The lead handover (#706) merged at 16:29 UTC; the new lead is `session_01UQzgBuuJFwmaGUSck2crmW`. Step I-2, education sections 4-9, merged as #707 at 18:52 UTC (31 provisions, EDU rows at L2, nothing booked): the decided rows add about +2.9 points of FY2056 debt (96.6% → about 99.5%), using about 2.9 of the 3.4 points of room; memo 2 B is about $10.5B a year (+0.6), not the memo's +0.3, because about 1.9 million full-time teachers qualify. Espen answered I-2's five questions at about 19:00 UTC, "All five as you suggested" (`DEC-2026-12-14-10` to `-14`, this PR): memo 2 B keeps its size; no Pell living allowance for now; no new price condition on Pell; the 180-day right to sue kept; no sizing or phasing taken. The reviewer was handed over at about 18:51 UTC (the old one had reached about 553,000 tokens). Next: the education L2 milestone review, then booking with Espen's OK by decision ID (FY2040 debt rises about 1.0 point, above the checkpoint).

**From #707's "For the board"** (owners at their next PR): fair financing's `2-settlement.md` part 9 education-fund sentence is stale ($46B against about $412B booked in FY2040; no hidden cost); seams for health (the single plan pays for IEP health services), care (early-learning offices move October 1, 2034), work (WIOA title I, Job Corps and Apprenticeship move October 1, 2031) and democratic renewal (CAP-10 is written in education; its `4-specification.md:420` says nothing is specified; the organic act rides CAP-8); four risks proposed for the whole-plan register (`dossiers/agenda/education/8-change-our-minds.md`); the outcomes record has no education outcome. A checker change for the lead: `models/registry/check.py`'s legacy-marks rule keeps EDU-1B, EDU-4B, EDU-4C (paraprofessional half) and EDU-4D at `decided` although Espen's answers replaced them, so the site's adopted count includes them; allow `alternative` where a `DEC-` entry replaces a legacy choice.

### Lead picture: December 14, about 15:00 UTC

**Where we are:** stage I (wave two), step I-1 merged (#701). #698 (the research preview, kept internal, `DEC-2026-12-12-03`) merged December 14 at 13:23 UTC; #702 (Espen's December 12 decisions and the December 13 handoff) merged at 14:50 UTC. Espen answered the education decision sheet on December 14 (14:51-14:56 UTC); the answers are recorded as `DEC-2026-12-14-01` to `-08` (#704, merged 16:02 UTC) and `-09` (memo 1 A, 2 B, 3 B with free community college and (b), 4 C, 5 A, 6 C; points 1-6, 9, 11, 12 yes, 7 no with an ESEA rewrite in the first term; 8 Workforce Pell kept with a looser earnings test, 10 yes with existing 529 rules left alone, `-09`). Quick estimate of the answers together: about +2.5 points of FY2056 debt (96.6% → about 99.2%), memo 4 C's transition cost not included. Step I-2, education sections 4-9, started December 14 at 16:11 UTC with a fresh Most capable worker, `session_01UQzgBwCnFD3gq7XphhuE7m`. No booked figure moved since #658.

**From #701's "For the board"** (for a later check, not yet questions for Espen): the education fund's booked reserve (about $412B in FY2040, $2.8T by FY2056) against `2-settlement.md` part 9's $46B; the P4 hold's FY2033 Title I dip and FY2032 staffing-grant stop (memos 1 and 2 fix them on any answer); the Pell shortfall (point 9). One reviewer nit on #701 (memo 4, line 15, a run-on sentence) waits for the dossier's next touch.

### The booked budget, the route back and recent history (still current December 14)

**Whole budget, as booked on main (after #658):** FY2056 debt held by the public **96.64% of GDP**, FY2040 110.38%, FY2050 101.71%. The goal, under 100% (`DEC-2026-12-03-01`), passes with 3.4 points of room; the 95% aim (`DEC-2026-12-05-11`) is missed by 1.6 points. B3 is 7.0% on the FY2030-39 average and 10.5% at most in any year (`DEC-2026-12-08-02`, `-05`); A2 81.7%; F2 passes (thinnest +$181); Social Security's 75-year test passes (+0.24% of payroll, #654). The checkpoints are 110.377% (FY2040) and 101.710% (FY2050) (`DEC-2026-12-08-06`), and G20 B's path follows the booked line down to 96.64% in FY2056 (`DEC-2026-12-08-04`).

**Where we are in the plan.** On the route back (`DEC-2026-12-05-26`), whose last step is stage I: 1. the merge line is clear; 2. R24 through scenario app v2 is merged, and R24.5 and R24.6 too (#668-#670); **3. stage 2, booking P4: done** (#646, #647, #649, #654, #655, #658; the close memo is `dossiers/foundations/fair-financing/memos/R07-R17-stage2-close.md`); **4. stage H: H10 and the "state of the plan" brief merged December 9** (#661, #662, #663, #664); H11: Espen reviewed the site and brief (`DEC-2026-12-12-01`); the research-preview preparation (#698) merged December 14 as an internal preview, with GitHub Pages left off (`DEC-2026-12-12-02`, `-03`); a full release waits; **5. the outcomes refresh: done** (#666; Espen's answers `DEC-2026-12-11-01` to `-11`, #680); scenario app round 3 done (#685-#695, #697, #699); **6. stage I (wave two): started December 12** with no stage-boundary review (`DEC-2026-12-12-04`); education booked and at L3 (#701, #707, #710, #715); the December 17 bookings done (#723, #730, HS3-G6 on option D); the stage I stance sheet answered (#731, December 19); the restores and the Corps' expansion booked (#734, #738, #740, December 20-21). Next: the owed list in the December 21 lead picture.

**Stage 2 closed, December 8-9.** #655 (batch 3b, the care delays) merged December 8 at 17:19 UTC; #657 recorded Espen's December 8 decisions (`DEC-2026-12-08-01` to `-06`); #658 (batches 4-11 in one PR, `DEC-2026-12-09-03`) merged December 9 at 03:01 UTC. The scenario app was republished after each (version 11 now).

**December 9, after stage 2.** #660 (the speed-up, `DEC-2026-12-09-03`) merged at 12:08 UTC: the full checks take about 2 minutes instead of 7, with no output changed. Stage H resumed: #661 (H10, the site built from H8's content and H9's direction C: the day through three families, the toolkit page, the evidence page, 24 original pictures, every figure read from model outputs, the October edition retired) merged at about 12:35; #662 (two wording fixes) at 12:44; #663 (the plain "state of the plan" brief, `public/site/plan.html`, built from model outputs, closes RF-048) and #664 (the day page's surtax and "largest" fixes) after. Nothing is published; private review copies are under "Espen's pages".

**December 9, afternoon and evening.** #665 (board) merged. #666, the outcomes refresh (`dossiers/foundations/notes/outcomes-refresh-2026-12.md`): no target missed on its central figure; uninsured, renters and care jobs at risk; child poverty in 2035 can't be scored yet (WS-137); 11 questions for Espen on https://claude.ai/artifact/4Cndx4xoqg3kscM5hu3AFK. #667 reframed the public money scene and brief per Espen (`DEC-2026-12-09-04`). R24.5 (#668: the baseline's FY2010-2036 outlay categories from the account ledger behind a zero-difference gate, MOD-budget 0.27.0) and R24.6 (#669: receipts by source, the tax-expenditure layer beside the totals, item 7's tax candidates; #670: scenario app v3 edits receipts by tax source) merged; no booked figure moved. The scenario app was republished (version 12). #671 recorded `DEC-2026-12-09-04` to `-07` (public framing; the site's pictures, look and opening sentence settled for now; Espen's chat wording is direction, not text to match; keep improving the scenario app). Scenario app rounds 1-2 merged (#672-#677: plainer start, compare with current law, tax rates in points, trust funds that move with payroll-tax and benefit edits, fund-paid lines in full, the budget by category, named tax lines, phone fixes, budget authority for program groups, labeled response ranges never in totals); no booked figure moved; Espen's app republished (version 15).

**December 10-11.** #678 (lead handoff) merged December 10 at 00:35 UTC; the new lead `session_01UQzgBwGp6VBQKSNVz8X3f7` took over. The outcomes sheet became a fill-in page at Espen's request. The reviewer was handed over on December 11 at about 03:35 UTC (the old one had grown to about 562,000 tokens on empty passes). Main unchanged; main checks green. #679 (lead handoff) merged at 06:39 UTC; the new lead `session_01UQzgBwyMduHyy4DTtv4xbZ` took over. Espen answered the outcomes sheet at 15:38 UTC: A on all eight questions, no consent item struck, "Both A and B" on the income-shock goal, and "Work toward each of these in time" on the items shown for information (`DEC-2026-12-11-01` to `-11`); on the scenario app: fine as it is, and the next round starts from an analysis and an ideal design (`DEC-2026-12-11-12`). #680 recorded them and merged at 21:57 UTC; Espen's app was republished (version 16). #681 (scenario app round 3 design) merged at 22:04 UTC and its one-line mockup fix #683 at 22:10. Espen answered the design's five questions "all five questions as recommended" (`DEC-2026-12-11-13` to `-17`); #682 recorded them and merged at 22:12. Phase 2 step 1 (the lever registry) started: worker `session_01UQzgBv18V4aZgmDWHohySN`. #684 (lead handoff) merged at 22:15 UTC; the new lead `session_01UQzgBtFWsCBdhgKuVQ3JJH` took over. Round 3 phase 2: step 1, the lever registry (25 levers, 177 parameters, `models/data/budget/scenario-app/levers.csv`), merged as #685 (22:26) with its first-year fix #686 (22:33); step 3, one search across everything, #687 (22:45, app 0.6.0); step 4, defense and VA by appropriation title, #688 (22:53, 0.6.1; HHS left out, its names don't sort cleanly); step 2, the lever card, #689 (23:01, 0.6.2). No booked figure moved. Espen's app republished after each (version 19). The reviewer was handed over at about 22:50 UTC (the old one had reached about 530,000 tokens).

**Next, in order:**
1. Stage I: education booked (#710) and at L3 (#715); the fuel-tax revisit answered (`DEC-2026-12-17-03`). Next: the booking worker's PR for `DEC-2026-12-17-01`, `-03` and `-04` (running); then the priority pieces at L4 for education and transportation, short list for Espen. #709's items for other owners (work: LAB-9's award follows Pell; care: one payer for early-educator trainees; health: the single plan's cost base and school IEP services; democratic renewal: education's share of CAP-7 and CAP-10's text; immigration: EDU-5.04 and eligible noncitizens) wait for each dossier's next PR. Fold in transportation memo 7's wording note (line 155, "costs nothing a year from FY2047 on") at the dossier's next touch.
2. The outcomes follow-ups: done in #716 and #720, except the child-poverty pricing (`DEC-2026-12-17-05`).
3. C43 and HS3: checked (#717, #719); the HS3-G6 re-estimate is in the booking worker's PR (`DEC-2026-12-17-04`).

**Active sessions (cap 3 at once, sessions skill):** the lead `session_01UQzgBvBGvsiTJwUkew1cDj`; the reviewer `session_01UQzgBw8HPNLd6U5kHeahxU`; worker `session_01UQzgBx5dusewUS5PLduFer` (December 17 bookings), report-back the lead. Done, for Espen to archive: the outcomes worker `session_01UQzgBuPy9Fv3sdPfCmg8ob` (#716, #720), the former lead `session_01UQzgBxM8KSDcqki3AqdpJS` (#718 merged), the former reviewer `session_01UQzgBvFEZSK2J6zhQ536Sf`, `session_01UQzgBw2Pfetyv2egJYThoY` (C43/HS3, #717), `session_01UQzgBwKGBKBwsWnQw7FpNJ` (HS3-G6, #719), `session_01UQzgBxLDG6UujEUDoVfWMd` (I-5, #715), `session_01UQzgBw1uuDUM4M2zSha7Uq` (I-6, #714), `session_01UQzgBvS3h8XXJKjzPMAYt5` (I-3, #709), `session_01UQzgBwCnFD3gq7XphhuE7m` (step I-2, #707), `session_01UQzgBtLyHg7nFR9HJ71EZY` (step I-1), `session_01UQzgBvyiwBgWpJypZce5w3` (H11), the former reviewers `session_01UQzgBurCDkViT25bcWZGoc` and `session_01UQzgBsfeQYyy34faevjrrU`, and the former leads `session_01UQzgBuuJFwmaGUSck2crmW`, `session_01UQzgBvtXPs1JHPMAMPsZjd` and `session_01UQzgBx3FXuPrgNCVuBmse3`. Finished Project 2050 sessions are archived at Espen's request (December 9), except "Project 2050: queued bookings (Dec 1-2 decisions)", which Espen asked to leave; Espen also asked that non-Project-2050 sessions (including the Ramseyer ones) be left alone.

**Merge line:** this PR (routine, the board and the lead handoff); #723 (tier 3, the booking worker's). #720, #721 and #722 merged at 15:25, 15:31 and 15:34 UTC.

**Scheduled:** the lead's safety net (one-shot, re-armed about every three hours; it includes the scenario app's "ask for a full run" job, `DEC-2026-12-11-16`); the reviewer's task `trig_014rRWgLtSMYoGbA8qWkqSHP`. Disabled, not deleted: `trig_011S6L5FfXg9gLpHcM5AJ47u`, the former reviewers' `trig_01QPS1FJ9zVjRnkgoH34n3xg`, `trig_01YMmagwvEsTGjNHsYonPLz2`, `trig_01C6ZnbHm4nA3rNteufevsMm`, `trig_01TTAEFyfR2WfMdD1HntqSLN`, `trig_01EwbhdmFRfjoX4pQM2X9K61`, `trig_01Trweia16EDtfWrZxPPvBXu`, `trig_01QT3Rya6NdogJtn8yh9xoER`, `trig_01Cv1SsBqBHM2GB14WkBxvCa`, `trig_01EVwmErxjdoEciDcUyogBNx`, `trig_01WgbahuYMpDyErBZ35M4NGo` and `trig_014AEiNW13ypTaRfYyVMFy5q`, and the former leads' `trig_0142Bs1AGXuAHZSzTSUCFohr`, `trig_01QMTFqb9gZwEEJJbvMozfvy`, `trig_016KwRyHbD71wRdHXBPbzN8H` (fired), `trig_014SM3MCYq9iV1qGRaSiPDLz`, `trig_01LBiowguxBJ1g2YC4Kx95kD`, `trig_01TyVpdj32NzThHbyq7daLmB`, `trig_01X8mUiSD6pAQZzYoG8mv4vu` and its one-shot successors (fired), `trig_011vNJMBu3uoMPMx19FS1cch`, `trig_01RdayKyfr5Wo5bfJqoFRN3H` (fired), `trig_01XoxX4PTWRxAPY26Y9pW7wT`, `trig_0146UxcNKz12GPwu59H2BDoA`, `trig_01KYhCKjQpYCECKP6SyrfEXp`, `trig_017uaK8GbFArdSdJiPdvVeU6`, `trig_01KBipAneq1ZPMHEQpGwsToL` and `trig_01G7BKCG7o6VuSAkxKj5yTVi`.

**Waiting on Espen:** nothing until the booking worker's PR is ready for a label.

**Owed (each with its owner):**
- Stale text the #658 review found (the next PR that touches each file): `dossiers/foundations/democratic-renewal/6-cost.md` lines 8, 38, 199-213 and 233 (pre-trim CAP-7/7S sizes); `dossiers/immigration/6-cost.md` lines 165, 173 and 197 (86.1/16.9); the close memo's line 145, which credits the 75-year transfer to #655 instead of #654.
- From the stage 2 close memo's owed list:
  - CAP-7's agency allocation needs a re-cut: $31.0B booked in FY2040 against the specification's $32.5B;
  - RF-560: the stack cap does not net G24 B's two surtax points (about +0.4-0.5 point of FY2056 debt);
  - RF-015: FY2036 is still short in the general fund ($66.6B on main);
  - C6 and row 13's builder half wait for the demand-responsive energy model (`DEC-2026-12-04-48`);
  - G20 B's path after FY2056 has no target;
  - RF-070/071, RF-072, RF-094 and RF-100.
- Stale lines found in stage H's reread (owners at their next PR): `dossiers/immigration/6-cost.md` line 44; `care/4bcd-specification.md` FAM-2.02 and `care/4-specification.md` HLT-7.17; `clean-power/4-specification.md` REV-C1A.01; `democratic-renewal/7-validation.md` and its `6-cost.md` line 214; `care/6bcd-cost.md` part 3; fair financing's `2-settlement.md` surtax timing (FY2037 with the third point, P4; the day page then gives the rate again); `agenda/agenda.csv` lists fair financing's adopted revenue items at L1, behind the settlement's G memos.
- From R24.5/R24.6 (#668-#670): route payroll-tax edits and the app's "needs the full model" lines through the trust funds; read the health contribution's locks from `settlement.json`; the zero-difference gate sums by category, so equal and opposite moves within one category pass unseen. Item 7's C9 (199A below $450K) is at most $49.6B in FY2040 and not recommended.
- The stage 2 close memo's line 142 gives FY2036's B3 as 9.2%, where memo b10 has 9.3% (the static sizing); check against the booked run and fix one or the other.
- Optional: a one-pass rewrite of the booking checks' shared sums (`take_home_vat.build`, `health_cost_review.unified_package`) could bring the full checks to about 1 minute (#660's author).
- `dossiers/agenda/education/3-design.md` point 8 cites sec. 84001 (the Direct Loan test) as Workforce Pell's earnings test; Workforce Pell's own test is sec. 83002's value-added earnings standard (the #705 review). Owner: the step I-2 worker.
- Every priced row maps to the account record (`DEC-2026-12-06-17`): every booking.
- The F2 escalation gap (RF-543): the lead reports F2 changes to Espen by hand until `goal_cost.py` exports each crossing.
- December 4 items:
  - the take-home test at half pass-through (`-34`);
  - the decision log split by month, the FY2040 table by specification level, and ranges beside headlines (`-29`);
  - the `legacy/` audit brief;
  - the 9 fixed and 136 unstated amounts (`-33`).
- From round 3 (#689): the education fund's rate card is static, with no fund rule applied (no registry row says how the rule answers a rate change); the child benefit's two amounts show "not modeled yet" until step 7's household-model run gives their per-child figures (lead's call, no unsourced weight).
- Everything else is in the review-findings ledger.

**Espen's pages:**
- December 5 decisions: https://claude.ai/artifact/KZXzmacp8GVffznf4hrRix
- P4: https://claude.ai/artifact/7wXMpJYa2hHyo5Jf5sbHfu
- B3 guard sketch: https://claude.ai/artifact/GCZaXjxLXQGLs5KfQ1ZH5u
- The scenario app: https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva
- The site, private review copy (H10): https://claude.ai/artifact/H2UimF76kxBXwU9nEC4rPQ
- The "state of the plan" brief, private review copy: https://claude.ai/artifact/TjFNrynFx7n1Vbxi3YRbWo

The page artifacts are owned by Espen's account; a new lead can republish them.

**Lessons from December 7-9:**
- Check `merged: true` before telling Espen a PR is waiting.
- A tier-3 PR with an approval merges the moment Espen labels it. Hold pushes and labels in the order "answers, push, review, label".
- Stacking many small tier-3 PRs costs about 1.5-2 hours each in rebuilds, reviews and labels; for a run of dependent batches, one PR reviewed commit by commit (#658) is faster.
- Run the full rebuild once, at the top of a stack, not on each intermediate branch.
- A decision entry written from a quick sizing should say so; book the full model's figures in a correction entry once they exist (`DEC-2026-12-09-01`).
- `charter/rules-in-force.md` has a 1,200-word limit; keep decision-status notes short.

**Former standing sessions** (the most recent; earlier ones are in this file's Git history):
- Lead `session_01UQzgBvzM8taekrbjU8t462`: December 29-30. It covered #815 to #831: MOD-energy 0.6.0, 0.7.0 and 0.8.0 booked (#816, #824, #829), memos 12 to 14 and their decisions (`DEC-2026-12-29-02` to `-12`), the grid simulator tests (#820, #825), county population 0.2.0 (#823), and the rail and population 0.3.0 intake. It handed over at about 540,000 tokens.
- Lead `session_01UQzgBwzPPdjmr5QwDf72tj`: December 25-29. It covered #794 to #812: MOD-energy 0.5.0's booking (#798), memo 11 and its decisions (#800, #802, #806; `DEC-2026-12-25-03` to `-05`, `-28-01` to `-03`), the `CLI-11` rebooking (#803, `-29-01`), the climate leftovers worker (#804, #807), the grid simulator 0.6.0 and 0.6.1 (#801, #808, #811, #813), the model comparison (#809), the reviewer handover, and the scenario app's update. It handed over at about 530,000 tokens.
- Reviewer `session_01UQzgBuPoDymqdvAZZ3MDQ9`: December 24-26, PRs #784 to #798 (handed over December 26 at about 03:31 UTC, at about 620,000 tokens); its task `trig_017ZQjwaJrXxB1TqbZ9g6QoV` is disabled, not deleted. No change requests left open.
- Lead `session_01UQzgBxEPmNq4Ejm5XtCp9G`: December 24-25. It covered #780 to #792 (option C, `DEC-2026-12-24-05`; Espen's answers, `DEC-2026-12-25-01`, `-02`; the grid simulator #783 and #790; the regional notes #786, #788 and memo 11, #791) and the reviewer handover. It handed over at about 525,000 tokens.
- Reviewer `session_01UQzgBx2n1nDrKJjmRwkBP9`: December 21-24, PRs to #782; its task `trig_01WTGYupqqRyMqB44iqtGVqB` is disabled, not deleted. No change requests left open.
- Lead `session_01UQzgBumnotfzTNdzBWwfpa`: December 24. It covered #769 to #780 (see the December 24, 21:10 UTC handoff) and two scenario-app updates. It handed over at about 520,000 tokens.
- Lead `session_01UQzgBt7p1foZdUrZ5ksnYp`: December 21-23. It covered the Corps follow-ups, the December 22 decisions (#749, #752), the climate bookings (#753), the household-explorer fixes (#754-#756), the climate clean-up steps 1-4 (#758, #761-#764, #768, #769), the regional grid decisions (#760), the SNAP allowance check (#765, #766), the farm bill's start and this handoff (#771). It handed over at about 570,000 tokens.
- Reviewer `session_01UQzgBtdmKhRavHEwVMhnry`: PRs #733 to #745, December 20-21 (handed over December 21 at about 08:08 UTC, at about 488,000 tokens; its task `trig_014rRWgLtSMYoGbA8qWkqSHP` is disabled; no outstanding change requests).
- Lead `session_01UQzgBvPdaQ1gBeqdmtAVs9`: December 20-21. It covered the #733 handover; the NIH, NSF and Corps restores and the Corps options (#734, #735); Espen's December 20 and 21 answers (#737, #739); the Corps review (#736); option C (#738); ESA consultation and NOAA Fisheries permitting (#740); the board (#741); the C43 and HS3 cards (#742); the small items (#743, #745, #744 open); one reviewer start; the scenario app's republishes (versions 29 to 31).
- Reviewer `session_01UQzgBti9WCsQEkPhaz6rAw`: PRs #726 to #732, December 18-20 (handed over December 20 at about 17:04 UTC, at about 505,000 tokens; its task `trig_01SE3dGbRNnVoZFuBBd1d6ua` is disabled; no outstanding change requests).
- Lead `session_01UQzgBsomZan4bpceaL1ydR`: December 18-20. It covered the #728 handover; Espen's choice of option D with its two pay-fors (#725); booking 3 (#730: two workers, one handoff on context, seven Codex pricing fixes); the scenario app's republish (version 28); Espen's December 19 answers on the stance sheet and child poverty (#731); and this handoff. It handed over at about 420,000 tokens.
- Lead `session_01UQzgBta1MuLAsZHnFegYKR`: December 17-18. It covered the #724 handover; #723's merge (EDU-10.03 and the fuel-tax dates) and its label; splitting HS3-G6 out for Espen on the B3 breach; Espen's December 18 answers and option D (#725, on hold); two worker handovers on context (the booking worker at about 761,000 tokens); one reviewer handover; the stance-sheet worker's start; the scenario app's version 27; board PR #726 and this handoff. It handed over at about 513,000 tokens.
- Reviewer `session_01UQzgBw8HPNLd6U5kHeahxU`: PRs #721 to #725, December 17-18 (handed over December 18 at about 16:53 UTC, at about 503,000 tokens; its task `trig_011S6L5FfXg9gLpHcM5AJ47u` is disabled; no outstanding change requests).
- Lead `session_01UQzgBvBGvsiTJwUkew1cDj`: December 17. It covered the #718 handover; Espen's labels on #718, #720 and #721; Espen's outcome answers (#721, `DEC-2026-12-17-05` to `-07`); one reviewer handover; the booking worker's start (#723); the climate analysis saved for discussion; board PRs #722 and this handoff. It handed over at about 460,000 tokens.
- Reviewer `session_01UQzgBvFEZSK2J6zhQ536Sf`: PRs #713 to #720, December 16-17 (handed over December 17 at about 08:33 UTC, at about 689,000 tokens; its task `trig_01QPS1FJ9zVjRnkgoH34n3xg` is disabled; no outstanding change requests).
- Lead `session_01UQzgBxM8KSDcqki3AqdpJS`: December 16-17. It covered the #711 handover; Espen's answers (#712, #718); the education booking, close-out and memos (#710, #715); the fuel-tax revisit (#714); the C43/HS3 check and the HS3-G6 re-estimate (#717, #719); the outcomes follow-ups (#716); one reviewer handover; and its handoff (#718). It handed over at about 612,000 tokens.
- Reviewer `session_01UQzgBurCDkViT25bcWZGoc`: PRs #708 to #712, December 14-16 (handed over December 16 at about 10:49 UTC, at about 498,000 tokens; its task `trig_01YMmagwvEsTGjNHsYonPLz2` is disabled; no outstanding change requests).
- Lead `session_01UQzgBuuJFwmaGUSck2crmW`: December 14-16. It covered the #706 handover, Espen's I-2 answers (#708), one reviewer handover, steps I-2 to I-4 (#707, #709, draft #710), and this handoff. It handed over at about 455,000 tokens.
- Reviewer `session_01UQzgBsfeQYyy34faevjrrU`: PRs #703 to #707, December 13-14 (handed over December 14 at about 18:51 UTC, at about 553,000 tokens; its task `trig_01C6ZnbHm4nA3rNteufevsMm` is disabled; no outstanding change requests).
- Lead `session_01UQzgBvtXPs1JHPMAMPsZjd`: December 14. It covered the #702 handover, #698 and #702's merges, the board and `public/README.md` fix (#703), Espen's education answers (#704, #705), the start of step I-2, and this handoff. It handed over at about 293,000 tokens of a 400,000 window.
- Lead `session_01UQzgBx3FXuPrgNCVuBmse3`: December 12-14. It covered the #700 handoff, Espen's December 12 answers (#702: the research preview kept internal, stage I started), the start of stage I (step I-1, #701, and Espen's education decision sheet), #698, one reviewer handover, and its handoff (#702). It handed over December 14 at about 13:25 UTC, at about 624,000 tokens; its safety net `trig_01XoxX4PTWRxAPY26Y9pW7wT` is disabled.
- Reviewer `session_01UQzgBwQzDuU188TZdsQwkb`: PRs #696 to #702, December 12-13 (handed over December 13 at about 16:20 UTC, at about 566,000 tokens; its task `trig_01TTAEFyfR2WfMdD1HntqSLN` is disabled; no outstanding change requests).
- Lead `session_01UQzgBtFWsCBdhgKuVQ3JJH`: December 11-12. It covered the #684 handoff, scenario app round 3 phase 2 (steps 1-8: #685-#695, #697, #699), two reviewer handovers, Espen's H11 review and the research-preview preparation (#696, #698), and its handoff (#700). It handed over at about 570,000 tokens.
- Reviewer `session_01UQzgBuHePYW527AEHoPPeQ`: PRs #688 to #699, December 11-12 (handed over December 12 at about 13:15 UTC, at about 589,000 tokens; its task `trig_01EwbhdmFRfjoX4pQM2X9K61` is disabled; no outstanding change requests).
- Reviewer `session_01UQzgBwqNudwKivK4PoUM3X`: PRs #679 to #688, December 11 (handed over at about 22:50 UTC, at about 530,000 tokens; its task `trig_01Trweia16EDtfWrZxPPvBXu` is disabled; no outstanding change requests).
- Lead `session_01UQzgBwyMduHyy4DTtv4xbZ`: December 11. It covered the #679 handoff, the outcomes refresh decisions (#680, `DEC-2026-12-11-01` to `-12`), scenario app round 3's design (#681, #683) and its decisions (#682, `-13` to `-17`), the start of phase 2 step 1, and this handoff. It handed over at about 480,000 tokens.
- Lead `session_01UQzgBwGp6VBQKSNVz8X3f7`: December 10-11. It covered the #678 handoff, the outcomes sheet made fill-in at Espen's request, the reviewer handover of December 11 and its handoff (#679); no PRs merged in its time besides #678. It handed over at about 525,000 tokens.
- Reviewer `session_01UQzgBsinRjMFuAxfZ35fK1`: PR #678, December 9-11 (handed over December 11 at about 03:35 UTC, at about 562,000 tokens; its task `trig_01QT3Rya6NdogJtn8yh9xoER` is disabled; no outstanding change requests).
- Lead `session_01UQzgBshiSAzZZfvtH3WeaC`: December 7-10. It covered stage 2's close (#654, #655, #657, #658), the speed-up (#660), stage H's build (H10, the brief and the public framing, #661-#664, #667), the outcomes refresh (#666), R24.5 and R24.6 (#668-#670), scenario app rounds 1-2 (#672-#677), the decision PRs #657, #659, #665, #671 and this handoff, two reviewer handovers, and archiving finished sessions at Espen's request. It handed over at about 525,000 tokens.
- Reviewer `session_01UQzgBwsWQ5JYhVbkEkgPBT`: PRs #661 to #677, December 9 (handed over at about 21:30 UTC, at about 658,000 tokens; its task `trig_01Cv1SsBqBHM2GB14WkBxvCa` is disabled; no outstanding change requests).
- Reviewer `session_01UQzgBxMAogj6KWADAb1GRs`: PRs #657 to #660, December 8-9 (handed over December 9 at about 09:30 UTC, at about 634,000 tokens; its task `trig_01EVwmErxjdoEciDcUyogBNx` is disabled; no outstanding change requests).
- Reviewer `session_01UQzgBuG5d4DcHLfXQUY9Ca`: PRs #653 to #655 and the December 7-8 reviews, December 7-8 (handed over December 8 at about 07:30 UTC, at about 547,000 tokens; its task `trig_01WgbahuYMpDyErBZ35M4NGo` is disabled; no outstanding change requests).
- Reviewer `session_01UQzgBtNKtpn6mZv5V184EU`: PRs #602 to #652, December 5-7 (handed over at about 471,000 tokens; its task `trig_014AEiNW13ypTaRfYyVMFy5q` is disabled; no outstanding change requests).
- Lead `session_01UQzgBw6nLUUC84Vch71h1T`: December 5-7. It covered:
  - the merge line #596 to #649;
  - the review-findings ledger and the small-fix batch;
  - Fable 2b's last stages (#632, #633);
  - R24.3a/4b and scenario app v2 (#631, #635, #640);
  - Espen's December 5 page, the P4 page and P4's decisions (`DEC-2026-12-05-10` to `-28`, `DEC-2026-12-06-01` to `-17`);
  - stage 2 batches 1-3.
  It handed over at about 817,000 tokens.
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

- Espen, December 25 (grid simulator session, about 23:08 UTC, verified in its record): "Please treat each component of the energy future as a variable to simulate based on factors that affect it, not benchmark rates set from judgment or past performance and never touched again; for wind factories and whatnot, I imagine that's demand for wind, available buildable land, government incentive availability and amount, etc etc. please go back through your simulation architecture and improve throughout, communicating with the other Claude code sessions as you go"
- Espen, December 25 (grid simulator session, about 23:10 UTC, verified in its record): "In my mind, the purpose of the grid simulator is to simulate different sets of assumptions and see what outcomes we get, while the "energy model" is to use a baseline of assumptions we've decided are reasonably well supported to give reasonably confident ranges to use in booking project 2050 plans" (The lead's reading: MOD-grid explores; MOD-energy is the booking baseline and reports ranges; a MOD-grid result changes a booked figure only through MOD-energy.)
- Espen, December 25 (models): "in general, i want realistic simulations and models, based on current information and law, but that "realism" shouldn't mean "approximate realism by constraining ambitions or possibilities" when it comes to modeling future policy changes proposed in project 2050 plans" (The lead's reading: it applies to every model; current law is calibrated to the record, and the plan's policies are not held to historical rates without evidence of a real constraint.)
- Espen, November 30: "i want us to start to bend the deficit lower by FY2040 and onward, but earlier if possible. instead of adding a blunt instrument patch to make that happen now, i think it makes sense to wait until after the budget-wide annual appropriations engine/visualizer/analysis model is up and running" Now steered by the debt goal (`DEC-2026-12-03-01`) through R07-R17.
- Espen, November 30 (on R24): "building a tool to map the full federal budget and allow us to model appropriations adjustments on a fairly fine-grained level (maybe program-level?) does feel like an important need to address at some point, but a pretty complex project. we'll want to see if we can pull data from existing tools like USASpending, etc."
- Espen, December 1: "I think we need to do several structured reviews of existing dossiers and plan materials, to more comprehensively translate them into the logic and model structure in the explorer. I also think, vice versa, there are insights about our plans that can come from inspecting the account and program level spending trajectories hardwired into the explorer and connecting the dots with project 2050 objectives that maybe haven't been described in programmatic schema yet. In the future I would also like a version of the explorer as an app (maybe an artifact in Claude) that I can edit spending levels over time and plot different combinations as scenarios. Continue developing the tool's logic, integration with the rest of project 2050 workflow and materials, and its features and accuracy. Is there a worls where we should evolve the budget model into something unified with the approps account explorer model? Or at least have a workflow and level of interoperability?"
- Espen, November 30: "i'd like to conduct a refresh review of the outcomes ledger and goals for what the country and life in it is to be like by the 2050s." Timing: after the household analysis; it is the stage boundary review in the route above.
- Espen, December 1 (G11, for the debt packages): "yes, add it to the queue for item 7" A bounded option for G11 mark-to-market below billionaires (Wyden's billionaire design is about $0.65T over ten years; a stress test at a lower, unspecified threshold raised about $1.1T before any overlap haircut, `legacy/domains/domain-revenue.md`), counted after the G4 C1 stack cap, with who pays and the legal and valuation risk; it goes in R07-R17's packages.
- Espen, November 30 (the Gemini review): "i'll want to resolve each of the findings from gemini's review in time" The four findings are tracked in the review-findings ledger.
- Espen, December 16 (time zone): "I am now in wa state for the next three and a half weeks so my time zone is PT". Until about January 9, the bedtime rule (`charter/STANDARDS.md`, "Working with Espen") applies at 12:30 am Pacific: tell Espen to go to bed if they message about Project 2050 between 08:30 and 15:00 UTC.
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
- **Public pages:** the October edition, with its stale `q4` and `downside` claims, was retired in H10 (#661); the site's and the brief's `--check` builders are not yet in the checks (H11).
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

0m. Answered: stage H's site questions (`DEC-2026-12-09-04`, `-05`).

0n. Answered: the outcomes refresh (`DEC-2026-12-11-01` to `-11`), the scenario app's next round (`DEC-2026-12-11-12`) and its design questions (`-13` to `-17`).

0o. Answered: H11's review and the research preview (`DEC-2026-12-12-01` to `-03`: kept internal, Pages off) and stage I's start (`-04`).

0p. Answered: #716's three outcome questions (`DEC-2026-12-17-05` to `-07`).

0q. **Climate policy review and schedule rearrangement** (Espen, December 17): discuss Espen's separate climate analysis at the next natural stopping point in the stages; see the lead picture's owed item 7.

0r. **The workshop queue** (Espen, December 31: "queue the rest for us to go through, too"): six rounds in `dossiers/foundations/notes/workshop-queue-2026-12-31.md`, rounds 1 and 2 first.

Optional: HUD's *2025 Annual Homelessness Assessment Report*, Part 1 (May 2026), would raise housing's 2025 homelessness figures from grade C to A.
