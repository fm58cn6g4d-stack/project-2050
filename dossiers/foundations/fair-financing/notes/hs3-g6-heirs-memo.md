# HS3-G6: heirs below the top fifth, a memo for Espen

Role: the decision memo on booking 3 of the December 17 bookings (the HS3-G6 joint re-estimate, `DEC-2026-12-17-04`), which the lead took back to Espen. Status: **for Espen; not decided.** Nothing here is booked. The figures:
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
