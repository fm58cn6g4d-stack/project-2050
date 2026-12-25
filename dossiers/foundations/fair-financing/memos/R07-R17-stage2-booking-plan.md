# R07-R17 stage 2: the booking plan for P4

Role: the plan for booking the chosen debt package (P4) and everything that goes with it into the models, batch by batch. Status: **plan, December 6, 2026; tier 2. Nothing is booked by this memo** and no model input or output changes. Written by `session_01UQzgBu7n4hEcHcuV2PVbFW` on main at `c1dcb72`. It follows the stage 2 steps in memo [R07-R17-packages](R07-R17-packages.md) and the checks in memo [R07-R17-P4-trims](R07-R17-P4-trims.md), part 5.

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)**. Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)), against the goal of under 100% (`DEC-2026-12-03-01`) and the aim of under 95% (`DEC-2026-12-05-11`).

Espen chose P4 at the booked 2.88% VAT, with both fund rates held. On the quick estimate it lands at **about 98.6% in FY2056** (about 111.0% in FY2040), accepted for now (`DEC-2026-12-06-01`). The P4 pricer's own functions reproduce it (`R07-R17-P4-trims-pricing.py`'s `run(base(hold) + trims(ids, hold))` with the 16 chosen rows and both funds held; 98.60%):

| Part | FY2056 points (quick estimate) | Where it is booked (batch, below) |
| --- | ---: | --- |
| Booked today | 113.5% | |
| The decided-but-unbooked list | +3.0 | 3, 4, 5 |
| The audit's central corrections, C4 in full (the health rate is held) | +4.8 | 2 (C1, C2: M1 A), 3 (C3, C4, C5, C7), 5 (C6) |
| The surtax from FY2037, not FY2040 | −1.2 | 6 |
| A third surtax point from FY2037 | −3.8 | 6 |
| G11's $10-50M band | −1.1 | 6 |
| The trims (`DEC-2026-12-06-02`), both rates held: about $366B in FY2040 | −16.7 | 7, 8, 9 |
| **P4 as chosen** | **about 98.6%** | |
| The DHS rescission (`-07`), if a balance remains | −0.16 | not booked (below) |

## 1. What gets booked, and in what order

Every batch below is one PR, from current main, started only after the one before it merges. Each batch:
- adds its rows to `models/data/debt-account.csv` and puts `python3 models/tools/goal_cost.py`'s output at the top of the PR description;
- carries a `*-accounts.csv` mapping in the R24 contract's shape (`models/tools/budget/accounts/CONTRACT.md` part 5), checked by `mapping.py check`, and shows account coverage not falling (the manifest's `coverage`; on December 5, outlays 78.6% / 87.7% / 89.0% and receipts 95.7% / 96.7% / 97.3% in FY2030 / 2035 / 2040);
- runs the full checks (`bash .github/scripts/run-checks.sh`);
- reports its full-model result against the quick estimate for the same items, and the running total against 98.6%.

Almost every batch moves FY2056 debt by 0.05 point or more, so almost every batch is **tier 3**: Espen labels it. Batches 1 and 11 are expected to be tier 2. **The three trim batches, 7-9, go in one PR** (the lead, December 6, on question 4: one label instead of three), as three commits, one per fund, so each can still be reviewed on its own; the table keeps them apart for that reason.

**Why this order.** Corrections first, so the starting point is right before anything is netted against it; then the decided costs; then the package's revenue and trims, which are the offsets. The memos that need Espen's answer (batch 1) go first, so the answers can come back while the bookings run.

| Batch | Branch | What | Model and files | Debt account row | Tier |
| --- | --- | --- | --- | --- | --- |
| 1 | `claude/r07-r17-stage2-b3-g11` | **Two scorings for Espen** (no booking): the B3 guard designed and priced on the 3% line (`DEC-2026-12-05-12`); G11's $50M-$1B tier scored (`-13`) | Memo under `memos/`; scratch runs of the household tools (as `B3-levers-pricing.py`) and of the G11 band's pricing | none | 2 |
| 2 | `claude/r07-r17-stage2-m1a` | **M1 A: the official scorers' method** (`-15`): C1 (G1 at JCT's score, re-scored to current law including the 2025 law) and C2 (G5's buyback half at JCT's score). Catalogue CBO publication 60814. Rebuild the tax-stack table on current law (RF-010) | `models/data/inputs/ledger-revenue.csv` (G1, G5), the library; `notes/stack-2026-11-16.md` | re-estimate | 3 |
| 3 | `claude/r07-r17-stage2-corrections` | **The audit's other corrections:** C3 (flat-rate revenue grows with GDP after FY2039), C4 (the health line at its own cap, GDP + 1, after FY2039 while D2 is booked), C5 (the VAT's price step, net of the offset it replaces), C7 (the child benefit at the outside score). Plus the long-term care and child care delays (unbooked rows 1, 2), which change the same lines | Budget engine's growth rule after FY2039 (`models/tools/budget/engine/`); `health_booking.py`; `fiscal-years.csv` FAM-2 and the long-term care rows; `secure_floor_booking.py` (FAM-1) | re-estimate (C3-C7); booking (rows 1, 2: savings) | 3 |
| 4 | `claude/r07-r17-stage2-states` | **The states' payment:** the states keep 10% (unbooked row 5, `DEC-2026-12-04-09`) and the holdout states' long-term care (row 6, central case, `-12`) | `models/data/inputs/settlement-paths.csv` and S05 in `settlement.json` (`settlement_booking.py --write`) | booking, with Espen's OK (`DEC-2026-12-04-09`, `-12`) | 3 |
| 5 | `claude/r07-r17-stage2-decided` | **The other decided items, and their dossiers:** unbooked rows 3, 4, 7-12, 15, 16, 19; and `DEC-2026-12-05-19` to `-24` and `-28` written into their dossiers with their costs (below). The clean-heat step (`-22`), C6 and the builder's lines (row 13, RF-052) **only if** the energy model's results of record can be re-run in this batch; otherwise they get their own batch, 5b. *Since:* C6 and the builder's lines were **deferred**, not booked, under `DEC-2026-12-04-48` (stage 2 close memo, part 7; `DEC-2026-12-22-11` (d)) | `fiscal-years.csv`, `fiscal-profiles.csv`, `ledger-bills.csv`; the immigration, care, work, home and clean-power `6-cost.md` files; `models/tools/energy/assumptions.csv` (`heat_std_share`) for 5b | booking, with Espen's OK by each decision's ID | 3 |
| 6 | `claude/r07-r17-stage2-top-end` | **P4's top-end measures:** the AGI surtax from FY2037 (S14 moves from FY2040), a third surtax point from FY2037, G11's $10-50M band (with its realization risk, *Moore* 2024, named). RSK-02 and RSK-04 re-run on the new stack (`DEC-2026-12-04-30`) | `settlement.json` items S14 (and a new item for the third point), `fiscal-years.csv` G11 and HS2 (the stack cap, S04, nets them); `fiscal_revision.py`; `incidence-rows.csv`; `dossiers/foundations/risk/` | offset | 3 |
| 7 | `claude/r07-r17-stage2-trims` (one PR with 8 and 9) | **Trims I, general fund:** rows 1, 2, 3, 5, 24, 7, 8, 32, 34, 33 ("fewer things well"); F2 tested by year (row 33) | `ledger-bills.csv`, `fiscal-profiles.csv`, `fiscal-years.csv` (CAP-7S, LAB-9, MOV-31), `capacity-funding.csv`; the household rows (E12, AI4a, NSC10, LAB9, EDU) | offset | 3 |
| 8 | (in batch 7's PR) | **Trims II, health fund:** hospitals at 1.10 (row 17), physicians at **1.025** (row 17h), long-term care tiers 10% lower (row 13); the health rate held (`DEC-2026-12-06-03`) | `health_cost_review.py` (`PLAN_HOSPITAL`, `PLAN_FEE`), `dossiers/care/tools/health_path.py`, `health_booking.py`, `care_booking.py`; `settlement.json` `health_fund` and the rate path (`settlement_booking.py --write`) | offset | 3 |
| 9 | (in batch 7's PR) | **Trims III, education fund:** IDEA and Title I at the original increase (row 9), the new staffing grants held (row 10), child care and pre-K 10% leaner (row 12); the education rate held at 1.65 (`-04`); the fund's reserve reconciled | `models/data/inputs/education-adoption.json`, `recovery-budget/model.py` `edu_fund()`, `fiscal-components.csv` (FAM-2) | offset | 3 |
| 10 | `claude/r07-r17-stage2-guard` | **The B3 guard as Espen chooses it** in batch 1 (or the report-only fallback, `DEC-2026-12-05-12` (a), if it costs more than about 2 VAT points) | depends on the design; the household rows | booking, naming batch 6-9's offsets | 3 |
| 11 | `claude/r07-r17-stage2-close` | **Close-out:** the checkpoints on the debt account at the package's booked FY2040 and FY2050 values, and G20 B's path for Congress moved to them (`-14`); the contingent ladder steps named for each sized risk without a backup (`-11`); the final reconciliation against 98.6%; the board's figures | `goal_cost.py` (checkpoint check), `debt-account.csv`, `2-settlement.md`, `memos/G20-debt-path-rule.md`, `dossiers/foundations/risk/risks.csv` | none, or approval | 2 |

If Espen's answer on the guard (batch 1) is not in when batch 9 merges, batch 11 runs before 10, and 10 follows when the answer comes.

### The decided items `-19` to `-24` and `-28` (batch 5)

| Decision | What | Cost | How it is booked |
| --- | --- | --- | --- |
| `DEC-2026-12-05-19` | Paid leave from January 2031, staged (secure-floor memo 9, C) | about −$34B, −0.1 point | Replaces the unbooked list's placeholder ramp (row 8): the leave ramp in `funds-parameters.csv` (`leave_ramp`), which is an adopted input, so the PR is tier 3 anyway |
| `-20` | HUD and Rural Development administration, about $0.3B a year, FY2030-34 | about +$1.5B | `fiscal-years.csv` row; replaces unbooked row 11's $0.15B a year |
| `-21` | The filing window opens to all on October 1, 2030 | none | Recorded in `dossiers/immigration/6-cost.md`; no booking |
| `-22` | Clean heat at 45% of sales in 2032, 60% in 2034 | not estimated; needs the energy model | `heat_std_share` path in `models/tools/energy/assumptions.csv`, with a MOD-energy rerun (batch 5 or 5b) |
| `-23` | An early-educator visa stream, 25,000 a year | small; priced with IMM-2.09's care visa (unbooked rows 3, 4; RF-540) | A cost line in `dossiers/immigration/6-cost.md` and its row |
| `-24` | Nursing-home aides about 23,000 | inside HLT-11's priced line | Recorded in `dossiers/care/`; no new cost |
| `-28` | USCIS's load shared four ways (A1-A4) | about $2B once net (A1-A3) plus $0.5-1B over FY2030-33 (A4) | `fiscal-years.csv` row FY2030-33, mapped to USCIS's and the partner agencies' accounts |

### Not booked, and why

- **The DHS rescission (`-07`)** counts only if a balance remains when R1 is enacted. Nobody knows that balance today, so it is recorded in the settlement as contingent and labeled uncertain, and kept out of the booked figures, as the decision says.
- **The reserve rows (`-05`)** and the rows Espen left as decided (`-06`) are not booked.
- **The G11 $50M-$1B tier** is scored in batch 1, not booked, until Espen decides it.
- **Ledger rows that need a booking but sit outside this package.** They stay owed in the review-findings ledger, each for the reason given:
  - RF-053 (the base engine's 2026 batteries): a fix to the energy engine itself, at its next rebuild;
  - RF-084 (FY2029 appropriations options) and RF-068 (FY2029 cash for MOV-29 and CAP-7S): wait for the R24 engine (`DEC-2026-12-01-04`);
  - RF-467 (the A2 base leaves out the converted premium): changing it moves the A2 goal, a design question for Espen;
  - RF-069 (display of the single plan gross): display only (`DEC-2026-12-01-25`).
- **Ledger rows folded into the batches:** RF-010 (batch 2), RF-052 (5 or 5b; *since:* deferred under `DEC-2026-12-04-48`), RF-090 (6), RF-493 and RF-496 (the restorations' precision and their growth after FY2040, in batch 3, since that batch touches the same booking path), RF-540 (5), RF-081 and RF-015 (the whole plan; RF-015's FY2035-39 general-fund gap is reported in batch 11). RF-070 and RF-071 (credits split on CBO's convention) are done for each credit the batches touch: AI-9 is held out in batch 7, so its split is moot; LAB-5, INC-1, INC-4, HLT-1 and the worker transition credit are not touched and stay owed. RF-072, RF-094 and RF-100 (unpriced items: HLT-7.18, SS-8, the caregiver credit, CLI-7C, HLT-1.03, the corporate fiscal-year filers) stay owed; none is on the decided-but-unbooked list.

## 2. How each part 5 check is settled

| # | Check (memo P4, part 5) | How it is settled | Batch |
| --- | --- | --- | --- |
| 1 | D2 and the provider-rate trims: additive, about 97% survives | Booked by changing the rates themselves (`PLAN_HOSPITAL` 1.10, `PLAN_FEE` 1.025), so D2's hold runs on the lower gross. D2 is a proportional hold (`health_booking.py` 255-258: the revised gross times `cor["hold"]`), so the hold fraction must not move and D2's dollar saving falls by about 3% of each trim. The PR shows the hold fraction before and after, and reconciles the standalone trims (−$126B, −$86B in FY2040) less the lower D2 saving to the memo's net −$122B and −$83B (Codex on #644). RSK-01's note gains the achievability risk | 8 |
| 2 | **The health share's derivation** must follow `DEC-2026-12-06-03` (hold), not the code's default | `settlement_booking.rate_rule()` re-derives the share as FY2040's yield at 3.80% over the trimmed spending. That re-founds the share, as the decision says. The booking then **pins the rate path to its booked values** (FY2041-56 in `settlement.json`), so the hold holds whatever the rule would do on the trimmed fund. The PR prints both: the booked path and the path the rule would choose on the trimmed fund, and the fund's reserve against its 15-25% band on the booked path. A test checks that the path equals the booked one. If the reserve leaves the band, that is reported, not corrected (question 1 below; the lead's working answer: the booked path governs) | 8 |
| 3 | The rule's quarter-point steps | Settled by check 2: with the path held, the steps do not apply to the trims | 8 |
| 4 | **The education fund's reserve, and the netting under `mixed_reserve_corridor`** | The booked case is `mixed` (`settlement_booking.booked_case()`), not the corridor case. In `mixed`, the general fund pays 30% of outlays from FY2036 and the 1.65 rate is fixed, so a trim lowers the general fund's grant by only 30%; the other 70% adds to the fund's reserve. Booked debt counts the dedicated funds' surpluses as invested in Treasury bonds, lowering what the Treasury borrows from the public (`models/tools/whole_federal_report.py`), so the whole trim should still reach debt, as the hold intends. The PR shows the debt effect with the hold, by year, and sets the booked fund's reserve (about 6.7 years of outlays) against memo G7 and `DEC-2026-11-20-11`'s thin reserve, and reports the corridor case beside it. If the booking shows the trims reaching debt at only 30%, that is about +2.0 points against the quick estimate (100.6% netting the education rows at 30% from FY2036; the reviewer's check on #644), and the stop rule applies (part 3) | 9 |
| 5 | **F2 by year:** the FY2030 trims against Q4's +$133 | The household tools are re-run by year on the booked rows with batch 7's trims. If Q4 falls behind in FY2030, row 33 moves to FY2031 (question 2; the lead's working answer until Espen replies), and the PR says so | 7 |
| 6 | Overlap with the adopted capacity trim | Rows 1 (AI-4) and 24 (CAP-7) are booked against the ledger lines after the adopted "smaller capacity and AI authorizations" trim (−$35.3B), so AI-4's $17.7B is the 60% it keeps, and nothing is cut twice. The PR shows the line before and after | 7 |
| 7 | Static, constant-share pricing | Settled by booking: each trim changes its own line, which grows on its own path, not as a share of GDP. The PR reports the gap | 7-9 |
| 8 | The account record | Each batch's `*-accounts.csv`, starting from `R07-R17-P4-trims-accounts.csv`; meals are not trimmed (`-06`), so the child-nutrition placement question goes away; the unallocated lines (NSC-10, row 8's others, MOV-31, row 10) are mapped where the ledger can place them, and the rest are listed | every batch |
| — | The B3 guard (`DEC-2026-12-05-12`) | Designed and priced on the 3% line in batch 1, starting from memo [B3-levers](B3-levers.md) (priced on the old 2% line). P4 reads B3 at about 10.18%, so the guard has to move only about 0.2 points: it should be small. Booked in batch 10 once Espen chooses | 1, 10 |
| — | The current-law C1 | Batch 2 re-scores G1 on the official scorers' method carried to current law, including the 2025 law's permanent expensing and looser interest limit. Until then P4 carries C1 at +3.8 (JCT × 1.2). The 2025 law narrows the base, so C1 may grow | 2 |

## 3. What the full model should show for FY2056

**Expected: within about a point of 98.6%, most likely between about 97.5% and 100%.** The quick estimate rolls each change forward at the model's marginal interest rate, with no change in GDP, and holds each trim at a constant share of GDP. Where earlier bookings were checked, it came close: the states' payment at 90% was +3.7 points on both (the unbooked list, row 5). The known reasons the full model will differ:

| Driver | Direction | Rough size |
| --- | --- | --- |
| The health and care trims grow with their own lines (faster than GDP), not as a constant share | lower | about −0.5 to −1 |
| C1 re-scored to current law (the 2025 law narrows the corporate base) | higher | 0 to about +1 |
| The surtax points against the stack cap (S04) and avoidance (S03), which the quick estimate does not apply | higher | 0 to about +0.8 |
| The education trims under `mixed`, only if the fund's reserve turns out not to lower borrowing (part 2, check 4; not expected) | higher | 0, or up to about +2.0 |
| The B3 guard's cost (not in the 98.6%) | higher | about +0.1 to +0.3 |
| `-28` (USCIS) and the small decided rows | higher | under +0.1 |
| `-19` (paid leave staged) | lower | about −0.1 |
| The clean-heat step (`-22`), C6 and the builder's lines | unknown | the energy model's rerun decides |

**The stop rule.** After each batch the PR reports the running full-model figure against the quick estimate for the same items. If the running total lands more than about a point from where the quick estimate puts it, I stop and report to the lead before booking further, as the brief says.

## 4. Questions for Espen

None blocks the first batches. Two are conditional: they come up only if a check finds the problem.

1. **(Only if check 2 finds it.) The health rate's path.** `DEC-2026-12-06-03` says both "held on its booked path" and "the fixed share re-founded on the trimmed cost". If the fund's rule, run on the re-founded share, would step the rate differently from the booked path, the two readings part. This plan books the booked path, as the decision's first words say, and reports the reserve. Is that right, or should the rule run on the re-founded share?
2. **(Only if check 5 finds it.) Row 33 and F2.** If the EDU-5 phase-in's FY2030 saving puts Q4 behind in FY2030: move row 33 to FY2031 (about the same saving, one year later), or drop it (about +0.1 point)?
3. **The B3 guard and the G11 tier.** These come to Espen as decision items from batch 1, with options, a recommendation and the cost to the goals.
4. **The cadence of tier-3 PRs: settled by the lead** (December 6). The three trim batches go in one PR, so seven tier-3 PRs need Espen's label, one at a time (`DEC-2026-12-05-04`).

The lead has put questions 1 and 2 to Espen. Until they answer, the batches follow the lead's working answers: (1) the booked path governs, which is what "hold" meant; (2) row 33 moves to FY2031 rather than being dropped.

## For the board

- **Done:** the stage 2 booking plan (this memo): eleven batches (nine PRs: the three trim batches share one) in order, with each part 5 check's settlement and the expected FY2056 result (within about a point of 98.6%).
- **Next:** batch 1, the B3 guard and G11 tier scorings (tier 2, memos only), then batch 2, M1 A (tier 3).
- **Open questions for Espen:** part 4, questions 1 and 2, both conditional and both with the lead in the meantime; question 4 is settled (the trim batches in one PR).
