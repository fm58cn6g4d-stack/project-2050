# run-all.sh: profile of every step

Role: the measurements behind the parallel runner and the step cache in `models/tools/run-all.sh` (`run_steps.py`, `step_cache.py`): how long each step takes, how much memory it uses and which files in `build/` it reads and writes. Status: measured December 9, 2026 on origin/main at `eb83e45`, before any change; refresh it when the step list changes a lot.

## How it was measured

- **Machine:** the cloud container agents run in: 4 cores, 16 GB, Python 3.13, Node 22. GitHub's `ubuntu-24.04` runner for this public repository has the same 4 cores and 16 GB.
- **Time and memory:** `bash models/tools/run-all.sh` (dry run) on a quiet machine, with `python3` and `node` wrapped to log each process's wall time and peak resident memory (its own or its largest child's), summed by step. The whole run took **390 s** on one core: the old script ran one command at a time. The full checks (`run-checks.sh`, the same rebuild plus the focused tests) took **426 s**.
- **Reads and writes:** two more runs under `strace -f`: one for every file opened, renamed or removed, one for every path checked (`stat`, `access`, failed opens). Paths are relative to `build/`, which the script empties first; the scripts that `run-all.sh` copies into `build/` before the steps are left out.
- **Findings that shaped the runner:**
  - Every file in `build/` has exactly one writer, and no step reads, or even checks for, a file before the step that writes it has run. So the steps can run in any order that keeps each reader after its writer. The `after` column below is exactly those edges; a script checked it against the trace (no edge missing; `goals` waits on the two household checks by choice, as before).
  - No step writes outside `build/` except into fresh temporary folders with random names, so steps do not collide when they run at once.
  - Twelve steps of 10 to 57 seconds each make up 83% of the time and peak at 0.8 to 2.9 GB each. Most of them rebuild the household model's 2029 baseline and its quintile keys in pure Python. On 4 cores and 16 GB four fit at once (the runner allows one step per 3 GB of free memory).
  - The household model spent much of its time in two loops that summed the same household list seven times per key (`provisions.micro_shares` and the CBO-convention check's `_net_q`). One pass that adds the same numbers in the same order gives the same figures to the bit. Back to back on a quiet machine, `run.py` went from 31 s to 23 s and `test_household.py` from 49 s to 34 s.

## The steps

"Old s" and "Peak MB" are the old serial run's. "New s" is one run of the new runner (at the PR's latest head), four steps at a time, no cache (a step is slower when it shares the machine). Reads and writes are files in `build/`; every step also reads the repository's code and data, which the step cache records for itself whenever it runs a step.

| Step | After | Old s | Peak MB | New s | Reads in build/ | Writes in build/ |
| --- | --- | --- | --- | --- | --- | --- |
| `transportation` | — | 0.1 | 17 | 0.1 | — | `moving-america.json` |
| `ledger-precision` | — | 0.1 | 18 | 0.1 | — | — |
| `demographics` | — | 0.4 | 44 | 0.4 | — | — |
| `fiscal-components` | — | 0.1 | 22 | 0.1 | — | — |
| `ledger` | transportation | 0.0 | 18 | 0.1 | `moving-america.json` | `bills.csv`, `ledger.json` |
| `paths` | ledger | 0.0 | 13 | 0.0 | `ledger.json` | `paths.json` |
| `calendar` | ledger | 3.5 | 25 | 4.0 | `ledger.json` | `calendar-delivery-opportunities.md`, `calendar-delivery.json`, `calendar-scenario-explorer.html`, `calendar-scenarios.json`, `calendar-scenarios.md` |
| `votes` | ledger, paths | 6.1 | 15 | 6.9 | `ledger.json`, `paths.json` | `vote-simulation.md`, `votes.json` |
| `calendar-checks` | ledger | 0.1 | 19 | 0.1 | `ledger.json` | — |
| `d3` | ledger | 0.0 | 15 | 0.0 | `ledger.json` | `incidence.json` |
| `household-tests` | ledger | 35.0 | 2,926 | 30.5 | `ledger.json` | — |
| `household-results` | ledger | 26.0 | 1,762 | 21.1 | `ledger.json` | `household/results.json`, `household/results.md` |
| `fiscal-baseline` | — | 0.1 | 20 | 0.1 | — | `fiscal-baseline.csv` |
| `budget-data` | — | 1.2 | 97 | 1.4 | — | — |
| `fiscal-model` | ledger, fiscal-baseline | 0.1 | 22 | 0.1 | `../models/data/budget/treasury-maturity.csv`, `../models/data/inputs/fiscal-fy2029.csv`, `../models/data/inputs/recovery-adoption.json`, `fiscal-baseline.csv`, `ledger.json` | `fiscal-model.json`, `fiscal-model.log`, `fiscal-paths.csv` |
| `climate-integration-test` | fiscal-model | 0.1 | 22 | 0.1 | `fiscal-model.json` | — |
| `booking-mr6` | ledger, fiscal-model | 0.1 | 24 | 0.1 | `fiscal-model.json`, `ledger.json` | — |
| `booking-counting` | ledger | 0.1 | 23 | 0.1 | `ledger.json` | — |
| `booking-health` | ledger, fiscal-model | 11.5 | 834 | 14.6 | `fiscal-model.json`, `ledger.json` | — |
| `booking-care` | ledger | 0.2 | 34 | 0.2 | `ledger.json` | — |
| `provisions` | ledger, fiscal-model | 0.5 | 34 | 0.7 | `fiscal-paths.csv`, `ledger.json` | `budget-provisions.md` |
| `carbon` | ledger | 0.5 | 106 | 1.0 | `ledger.json` | `carbon-config.json`, `carbon.json`, `climate-carbon-model.md` |
| `energy` | — | 3.4 | 125 | 4.7 | — | `energy/results.json`, `energy/results.md` |
| `funds` | transportation, ledger, fiscal-model | 0.3 | 22 | 0.4 | `../models/tools/transportation`, `fiscal-model.json`, `ledger.json`, `moving-america.json` | `dedicated-funds.md`, `funds.json` |
| `markdown` | transportation, ledger, paths, fiscal-baseline, fiscal-model, funds | 0.1 | 17 | 0.1 | `fiscal-baseline.csv`, `fiscal-model.json`, `funds.json`, `ledger.json`, `moving-america.json`, `paths.json` | `2029-trifecta-master-ledger-v2.md`, `fiscal-long-term-model.md` |
| `surge` | ledger | 0.1 | 19 | 0.1 | `../models/data/inputs/recovery-adoption.json`, `ledger.json` | `capacity-funding-model.md`, `capacity-funding.json` |
| `democratic-renewal-tools` | — | 2.7 | 20 | 3.1 | — | — |
| `benchmarks` | ledger, funds | 0.1 | 31 | 0.1 | `funds.json`, `ledger.json` | `budget-benchmarks.json`, `budget-benchmarks.md`, `budget-model-card.md` |
| `budget-run-tests` | — | 0.8 | 32 | 1.2 | — | — |
| `budget-runs` | transportation, ledger, fiscal-baseline, fiscal-model, funds | 0.4 | 32 | 0.5 | `fiscal-baseline.csv`, `fiscal-model.json`, `fiscal-paths.csv`, `funds.json`, `ledger.json`, `moving-america.json` | `budget-run/cbo-2024-mandatory-2/fiscal-baseline.csv`, `budget-run/cbo-2024-mandatory-2/fiscal-model.json`, `budget-run/cbo-2024-mandatory-2/fiscal-paths.csv`, `budget-run/cbo-2024-mandatory-2/funds.json`, `budget-run/cbo-2024-mandatory-2/ledger.json`, `budget-run/cbo-2024-mandatory-2/moving-america.json`, `budget-run/cbo-2024-mandatory-2/paths.csv`, `budget-run/cbo-2024-mandatory-2/results.json`, `budget-run/current-law/fiscal-baseline.csv`, `budget-run/current-law/fiscal-model.json`, `budget-run/current-law/fiscal-paths.csv`, `budget-run/current-law/funds.json`, `budget-run/current-law/ledger.json`, `budget-run/current-law/moving-america.json`, `budget-run/current-law/paths.csv`, `budget-run/current-law/results.json`, `budget-run/plan/fiscal-baseline.csv`, `budget-run/plan/fiscal-model.json`, `budget-run/plan/fiscal-paths.csv`, `budget-run/plan/funds.json`, `budget-run/plan/ledger.json`, `budget-run/plan/moving-america.json`, `budget-run/plan/paths.csv`, `budget-run/plan/plan-paths.csv`, `budget-run/plan/results.json` |
| `health-coverage` | — | 1.4 | 27 | 1.8 | — | `health-coverage/MODEL-CARD.md`, `health-coverage/results.json`, `health-coverage/results.md` |
| `immigration` | — | 0.3 | 28 | 0.3 | — | `immigration/results.json` |
| `housing` | — | 0.2 | 27 | 0.3 | — | `housing/results.json` |
| `delivery` | — | 6.8 | 52 | 7.7 | — | `delivery/results.json` |
| `baaja` | — | 0.3 | 67 | 0.4 | — | — |
| `dashboard` | ledger, paths, calendar | 0.0 | 18 | 0.1 | `calendar-scenarios.json`, `ledger.json`, `paths.json` | `dashboard/bills.json`, `dashboard/calendar.json`, `dashboard/conflicts.json`, `dashboard/cuts.json`, `dashboard/paths.json`, `dashboard/revenue.json` |
| `consistency` | ledger, paths, d3, fiscal-model, surge | 0.4 | 20 | 0.5 | `../models/data/fiscal-baseline.csv`, `../models/tools/household`, `capacity-funding.json`, `fiscal-model.json`, `incidence.json`, `ledger.json`, `paths.json` | `check-report.md` |
| `fiscal-recovery` | transportation, ledger, fiscal-model | 2.6 | 30 | 2.9 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `fiscal-recovery-inventory.csv`, `fiscal-recovery-model.json`, `fiscal-recovery-model.md` |
| `recovery-budget` | transportation, ledger, fiscal-model | 2.6 | 56 | 3.9 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `education-component-reconciliation.csv`, `recovery-budget-audit.csv`, `recovery-budget-paths.csv`, `recovery-budget.json`, `recovery-budget.log`, `recovery-budget.md` |
| `whole-federal` | recovery-budget | 0.3 | 30 | 0.6 | `recovery-budget.json` | `whole-federal-borrowing-bridge.csv`, `whole-federal-budget.csv`, `whole-federal-budget.md`, `whole-federal-debt-two-ways.csv` |
| `goal-cost` | whole-federal | 0.3 | 28 | 0.4 | `whole-federal-budget.csv` | — |
| `booking-secure-floor` | ledger, recovery-budget | 0.1 | 29 | 0.1 | `ledger.json`, `recovery-budget.json` | — |
| `booking-b3-guard` | ledger | 12.3 | 1,297 | 14.7 | `ledger.json` | — |
| `booking-immigration` | ledger | 0.2 | 26 | 0.2 | `ledger.json` | — |
| `booking-clean-power` | fiscal-model | 0.2 | 51 | 0.2 | `fiscal-model.json` | — |
| `booking-work` | transportation, ledger, fiscal-model | 0.3 | 27 | 0.4 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-democratic-renewal` | ledger, recovery-budget | 3.2 | 25 | 4.2 | `ledger.json`, `recovery-budget-audit.csv` | — |
| `booking-settlement` | transportation, ledger, fiscal-model | 25.7 | 1,344 | 31.9 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `decided-revenue` | — | 0.1 | 20 | 0.1 | — | — |
| `booking-fiscal-path` | transportation, ledger, fiscal-model | 56.9 | 1,369 | 70.8 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `rules-of-thumb` | transportation, ledger, fiscal-model | 0.2 | 28 | 0.3 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `debt-rules-of-thumb.csv` |
| `booking-cli1-tail` | transportation, ledger, fiscal-model | 0.3 | 29 | 0.4 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-revision` | transportation, ledger, fiscal-model | 36.6 | 1,346 | 44.0 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-take-home` | transportation, ledger, fiscal-model | 40.3 | 1,920 | 38.7 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-health-trust-fund` | transportation, ledger, fiscal-model | 21.5 | 1,326 | 26.2 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-household-reconciliation` | transportation, ledger, fiscal-model | 17.2 | 1,402 | 15.7 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-household-distribution` | transportation, ledger, fiscal-model | 30.3 | 1,455 | 28.2 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `goals` | recovery-budget, whole-federal, booking-household-reconciliation, booking-household-distribution | 0.1 | 22 | 0.1 | `recovery-budget.json`, `whole-federal-budget.csv` | `goals.csv` |
| `booking-health-financing` | ledger, recovery-budget | 10.6 | 835 | 13.1 | `ledger.json`, `recovery-budget-paths.csv` | — |
| `story` | — | 0.5 | 26 | 0.6 | — | — |
| `registry` | — | 2.6 | 89 | 3.0 | — | — |
| `rules-in-force` | — | 0.1 | 20 | 0.1 | — | `rules-in-force.md` |
| `restatement-and-library` | — | 0.8 | 23 | 0.9 | — | — |
| `climate-integration-report` | d3, fiscal-model, recovery-budget | 0.1 | 22 | 0.1 | `fiscal-model.json`, `incidence.json`, `recovery-budget.json` | `climate-ledger-integration.md` |
| `assumptions-page` | — | 0.0 | 15 | 0.0 | — | `budget-assumptions.md` |
| `viewer` | fiscal-model | 0.7 | 26 | 0.8 | `fiscal-model.json` | `fiscal-viewer.html`, `viewer-snapshot.json` |
| `accounts` | recovery-budget | 9.4 | 360 | 13.0 | `recovery-budget-audit.csv` | `account-explorer.html`, `accounts/crosswalk-unmatched.csv`, `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `accounts/reconciliation.csv` |
| `insights` | — | 2.7 | 337 | 3.2 | — | — |
| `scenario-app` | recovery-budget, whole-federal, accounts | 2.4 | 107 | 2.8 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `recovery-budget-audit.csv`, `whole-federal-budget.csv` | `scenario-app.html` |
| `contract` | transportation, ledger, fiscal-baseline, fiscal-model, funds, recovery-budget, whole-federal, accounts, scenario-app | 2.9 | 103 | 3.4 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, its own `contract-*/` runs, `fiscal-baseline.csv`, `fiscal-model.json`, `fiscal-paths.csv`, `funds.json`, `ledger.json`, `moving-america.json`, `recovery-budget-audit.csv`, `scenario-app.html`, `whole-federal-budget.csv` | its own `contract-*/` runs |
| `indexation` | — | 0.1 | 20 | 0.2 | — | `indexation-list.csv`, `indexation-list.md` |
| `risk-register` | recovery-budget, whole-federal, rules-of-thumb, accounts | 0.7 | 99 | 0.9 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `debt-rules-of-thumb.csv`, `recovery-budget-audit.csv`, `recovery-budget.json`, `whole-federal-budget.csv` | `risk-register.md`, `state-of-the-plan.md` |

## The result

- **Critical path:** `transportation` → `ledger` → `fiscal-model` → `booking-fiscal-path` (57 s alone, 80-95 s while sharing the machine). Four steps at a time, the dry run takes about 105-120 s (was 390 s), and `run-checks.sh`, which runs its focused tests in the same pool, about 110 s (was 426 s).
- **The step cache** (outside CI) skips the household steps and the long booking checks only when no code file anywhere in the repository has changed and every other file each step read (data, documents, files in `build/`) is byte-for-byte the same. A second run with nothing changed took 21-31 s. After an edit to model code everything reruns, by design: a wrong hit costs far more than a slow run. `step_cache.py` says what is recorded and when it refuses to cache.
- **Next, if more is wanted:** the booking checks spend most of their time in `take_home_vat.build` and `health_cost_review.unified_package`, which recompute the same household sums many times in one process. A one-pass rewrite like the household model's would shorten the critical path, but it is model code with many callers and was left alone here.
