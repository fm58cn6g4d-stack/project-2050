# The model-ledger contract

Role: what the budget model (`MOD-budget`: the engine, the recovery budget's booked case and `run.py`), the account ledger (this folder) and the scenario app (`../scenario-app/`) promise each other, and the tests that hold them to it. It is option B's "contract now" (`DEC-2026-12-01-22`; the design is [`budget-model-unification.md`](../../../../dossiers/foundations/fair-financing/notes/budget-model-unification.md), option A and part 5, step R24.3a). Status: R24.3a, December 5, 2026. The tests are [`test_contract.py`](test_contract.py), run by `models/tools/run-all.sh` (step 8h3a). It changes no model figure and books nothing.

## 1. Who computes what

| Side | Computes | Never does |
| --- | --- | --- |
| Budget model (`MOD-budget`) | Deficits, interest, debt, GDP, the trust funds, the settlement and the D4 tests; the booked plan (the recovery budget's case `mixed`); a reform's full recompute (`run.py`) | Change an account without CBO's categories changing with it: since R24.5 (the ledger as the model's base) the baseline's outlay categories for FY2010-2036 are the ledger's sums, and the zero-difference gate stops the build if they leave CBO's category files (part 7) |
| Account ledger (`build_ledger.py`) | The baseline and the booked plan by account, FY2010-2036 (the plan to FY2056), reconciled to the model to the dollar (`test_ledger.py`) | Compute interest, debt or a deficit of its own; spread an unallocated plan line over accounts |
| Scenario app (`build_scenario_app.py`) | Edits to accounts, program groups and plan lines; an illustrative whole budget (the booked plan plus the edits, rolled into interest and debt by the engine's rule); exports | Write `models/data/inputs/`; call a scenario the plan; add an illustrative figure to a recomputed one |

Data flows one way into the ledger and the app: CBO's files → the adopted baseline → the engine and the recovery budget → the audit (`legacy/sources/recovery-budget-audit.csv`) and the whole budget (`models/data/whole-federal-budget.csv`) → the ledger → the app. The one way back is part 3: a scenario returns to the model as a reform, never as an input. Since R24.5 the ledger's account lines and bridges (`ledger.csv`, which does not depend on the plan) are also the baseline's base layer: `engine/fiscal-data.py` sums them into the seven outlay categories for FY2010-2036 (part 7). The ledger's bridges are measured against the data layer's own rebuild of CBO's categories (`data.adopted_baseline()`), never against the baseline file the ledger feeds, so the loop does not close on itself.

## 2. Manifest pins

The ledger's `manifest.json` records what it was built from:
- `model`: `MOD-budget`'s id and version (`run.py`'s `VERSION`);
- `inputs`: the sha256 of every file it reads, the adopted baseline (`models/data/fiscal-baseline.csv`) and the recovery audit included.

The app records the ledger's version and a hash of its own inputs (the whole budget, the audit, the plan layer, the groups, the manifest and the baseline) on the page and in every saved scenario.

**Tests:** the manifest names the current model version, and its baseline and audit hashes are those of the committed files, so a version step or a baseline or audit change without a ledger rebuild fails; the app's ledger version is the manifest's, and the page carries the app's input hash. (`test_ledger.py` already checks that every committed ledger file follows from its inputs.)

## 3. The round trip: a scenario through the full model

A scenario leaves the app as a `rows` reform with `"base": "plan"` (case `mixed`): the booked plan plus one outlay row per edit, in $B a year, FY2029-2056, and each what-if case as its receipt and outlay rows. The page's "Copy as a run.py reform" button and `../scenario-app/scenario_reform.py` produce the same reform from the same scenario; `run.py --reform` also takes the scenario as the app saves it (its store's `scenarios` document) and converts it itself:

```bash
python3 models/tools/budget/run.py --reform models/data/scenarios/NAME.json --out DIR
```

`run.py` rebuilds the engine, runs the booked plan's case, adds the rows and the interest on them by the engine's own rule (`fiscal-model.py` `debt_roll`), and writes `results.json` with the booked plan (`booked_plan`), the scenario (`reform_result`) and the change between them (`change_from_plan`). The page loads that file back ("Load the recompute"): it checks that the run is `MOD-budget`'s, on the booked plan, made on the page's current inputs (so a run that predates a later booking is refused), with the scenario's what-ifs (the skipped rate case included) and the rows it would export now, then marks the scenario recomputed with the model version and shows the model's figures beside its own, never added to them. A scenario whose edits, what-ifs or page inputs change after its recompute loses the mark.

What a recompute is, and is not:
- **Exact to the model's rule.** For edits to spending, the recompute and the page agree to rounding, because the page applies the same rule to the same booked path. The recompute's value is that the model ran it, from the committed inputs, with its version and hashes in the header: only recomputed figures go into a memo.
- **Not yet the trust funds or the settlement's responses.** The rows are general-fund changes to the booked plan. An edit to Social Security or Medicare spending moves the unified deficit and debt but not those funds' balances or the dedicated-fund rules (`DEC-2026-12-03-03`), and the settlement's lines are fixed paths that do not respond to a gap. Routing such edits through the funds model was planned as R24.5's first job; R24.5 built the base layer first, and the routing is the next step (part 6).
- **Not the rate what-if.** That case adds interest directly, which a reform cannot carry; the reform lists it under `not_recomputed`, and the page says so beside the recomputed figures.
- **Flagged where it cannot fix the scenario** (Fable's review of the app, `dossiers/foundations/notes/fable-scenario-app-review.md`, the points for the recompute worker). The reform's `scenario.flags`, shown beside the recomputed figures, names: a plan-line edit, which scales the line's outlays only and leaves its receipts booked (finding 2); an edit and a what-if case on the same booked line (S15, S16, S05, HLT-7, HLT-9), counted twice; an edit to an account the national health plan replaces, which counts a cut twice after the switch; an edit to Social Security or Medicare spending, which moves unified debt but not the trust fund; and a scenario made on other inputs, whose changes were measured on another baseline (flagged, not refused, so an old scenario can still be read).
- **Never a booking.** The reform is analysis. A scenario becomes a commitment only through a decision memo, a `DEC-` entry and a tier-3 booking PR that adds rows to the adopted inputs.

**Tests**, on three fixed reference scenarios made with the page's own code (a program-group edit; a plan-line edit with a restore rule; an account edit with the VAT and rate what-ifs):
- the page and `scenario_reform.py` export the same rows, to $1,000;
- `run.py`'s booked plan is the whole budget the app starts from, every year FY2029-2056;
- the recompute changes outlays and receipts by exactly the rows;
- **the reference tolerance:** the page's illustrative interest is within **$0.01B** of the engine's in every year, and its FY2056 debt within **0.005 points of GDP** (the gap is rounding: the page stores $1,000s and rates to six places);
- the rate case is listed as not recomputed and has no row; the page and `scenario_reform.py` give the same flags, and a plan-line edit, a double count and a scenario made on other inputs are flagged;
- the page accepts each run's results for its scenario and refuses them for a changed scenario, another model, a run on other inputs or a toggled rate what-if;
- a recompute leaves `models/data/inputs/` untouched.

## 4. Decade sums

Ten-year totals are sums of their years, wherever they appear. **Tests:** `results.json`'s FY2030-2039 deficit, for the booked plan and the scenario, is the sum of `paths.csv`'s years; the page's FY2030-2039 deficit is within **$0.05B** of the engine's. (`test_ledger.py`'s `test_decade_flows_add` holds the ledger's own decade totals to its years.)

## 5. Coverage: every priced row on the account record

Espen, December 5: costs estimated now (the P4 trim menu, the R07-R17 packages) must be "harmonized with the account record ... so we continue improving the amount of the projected budget costed and covered in the scenario app and budget account model/explorer". So:

1. **Every priced row names its accounts, shares, program group and outcome.**
   - *A booked row* is placed in `models/data/budget/accounts/policy-accounts.csv` (an account line, a proposed new account or a receipt category, with a share and a basis; or `UNALLOCATED` with the reason), and each of its accounts belongs to a program group in `groups.csv`, which carries the `outcome_id`.
   - *A proposed row* (priced in a memo, not booked) carries a **mapping file beside its memo**, named `*-accounts.csv`, with `policy-accounts.csv`'s seven columns plus `group_id` and `outcome_id`: `policy_id,kind,component,years,account_line,share,basis,group_id,outcome_id`. `mapping.py check FILE` says whether it is sound: every account exists (in the ledger or `new-accounts.csv`); shares are in (0, 1] and add to at most 1, with an `UNALLOCATED` line and its reason for any rest; every placed line has a group and an outcome from `charter/outcomes.md`; a receipt goes on one of the baseline's five receipt categories.
   - *Promotion, when the row is booked:* the tier-3 booking PR appends the file's first seven columns to `policy-accounts.csv` under the booked line's `policy_id`, adds each account to its group in `groups.csv` where it is not yet a member (`mapping.py promote FILE` prints both), and removes the companion file or marks it booked. The ledger rebuild then places the row's money, and this part's tests hold it there.
2. **A coverage measure.** The rebuild reports the share of the booked plan placed by account (each policy-layer piece at its absolute value, placed against all) in FY2030, FY2035 and FY2040, for outlays and receipts. It is written into `manifest.json` (`coverage`), printed by `run-all.sh` (step 8h), and shown in the explorer's status line and the app's footer, so each booking can show coverage going up, not down. On December 5: outlays 78.6% / 87.7% / 89.0%, receipts 95.7% / 96.7% / 97.3%.
3. **No booked line without an account, except a short named list.** A booked line with no piece placed on any account in any year FY2026-2056 fails the test unless `models/data/budget/accounts/unplaced-lines.csv` names it, with its class: a presentation gross-up, a topline rule, a placeholder that names no programs, a multi-agency line with no sourced split, a tax credit whose split is unsourced, or a net effect across programs (29 lines on December 5; each one's full reason is its `UNALLOCATED` row). A listed line that has since been placed also fails, so the list only shrinks.

**Tests:** the manifest's coverage is the policy layer's; the explorer and the app carry it; the unplaced lines are exactly the list; every mapping file in `dossiers/` passes `mapping.py check`; the checker catches a missing group, an unknown outcome, account or receipt category, and shares that leave a rest without a reason.

## 6. Open items

- **The trust funds and the settlement's responses (R24.5's first job).** A recompute's rows are general-fund changes to the booked plan: it does not move Social Security's or Medicare's trust-fund balances or their tests, and the settlement's lines do not respond to a gap (part 3). The page says so beside every recomputed figure. Routing edits to Social Security, Medicare and the plan's own funded lines through the funds model and the recovery budget's case, with a line's receipts scaled alongside its outlays, was planned as R24.5's first job (the lead, December 5, on #631); it is the next step after R24.5's base layer, which needs the recovery budget's funds to take a reform.

## 7. When the contract moves

- A `MOD-budget` version step, a baseline vintage change or a change to the booked plan: rebuild with `bash models/tools/run-all.sh --write`, which rebuilds the ledger, the page and the pins together, and republish the app to the same artifact.
- A change to the page's arithmetic (`scenario-template.html`'s `CORE` block): change `scenario_reform.py` to match; the round-trip test fails until they agree.
- A change to this contract: say so in the PR and in `../CHANGELOG.md`; the tests change with it.
- A change to CBO's or OMB's files, the crosswalk or the data layer's FY2026 actuals: rerun `build_ledger.py` and commit its files before the rebuild, or the zero-difference gate stops the baseline (part 7).

## 7. The ledger as the baseline's base layer (R24.5)

`DEC-2026-12-01-22`, option B. For FY2010-2036 the baseline's seven outlay categories are the sums of `ledger.csv`'s outlay lines (accounts and bridges, by `mod_category`), computed in `engine/fiscal-data.py` (`from_ledger()`); receipts stay at CBO's five categories, and the years before FY2010 and after FY2036 are CBO's category and long-term files as before. Interest on added debt, debt, GDP, the trust funds and the D4 tests stay in the aggregate engine.

**The zero-difference gate.** `fiscal-data.py` stops the build if any outlay category in any year FY2010-2036 differs from CBO's category files by more than $0.5 million (half the baseline's written precision). **Tests** (`engine/test_ledger_baseline.py`, run-all step 5c): the identity holds to the $1,000 the bridges are written to; the baseline written from the ledger and from the category files alone (`--no-ledger`) agree cell for cell; the committed baseline is the ledger build; the gate stops a line moved by $1 million; and the engine's results (current law, the scenarios, the program's interest and debt, the D4 tests) agree to rounding on the two baselines. Every booked-plan and goal tool reads that baseline file and the engine's output, and run-all.sh compares what they write with the committed files. At the switch, nothing moved: the baseline file is byte for byte the same.

**What it means for a change.** An account line that moves without CBO's categories moving with it now fails the build instead of passing silently. A new CBO vintage moves the accounts and the categories together; choosing it stays Espen's decision. `run.py` hashes `ledger.csv` among its inputs, so a ledger change is a `MOD-budget` version event.
