# run-all.sh: profile of every step

Role: the measurements behind the parallel runner and step cache in `models/tools/run-all.sh` (`run_steps.py`, `step_cache.py`): how long each step took, how much memory it used and which files in `build/` it reads and writes. Status: measured December 9, 2026 on origin/main at `eb83e45`, before any change; refresh it when the step list changes a lot.

## How it was measured

- **Machine:** the cloud container agents run in: 4 cores, 16 GB, Python 3.13, Node 22. GitHub's `ubuntu-24.04` runner for this public repository has the same 4 cores and 16 GB.
- **Time and memory:** `bash models/tools/run-all.sh` (dry run) with `python3` and `node` wrapped to log each process's wall time and peak resident memory (its own or its largest child's), then summed by step. The whole run took **559 s** (about 9.3 minutes) on one core: the old script ran one command at a time.
- **Reads and writes:** two more runs under `strace -f`: one for every file opened, renamed or removed, one for every path checked (`stat`, `access`, failed opens). Paths are relative to `build/`, which the script empties first; the scripts `run-all.sh` copies into `build/` before the steps are left out.
- **Findings that shaped the runner:**
  - Every file in `build/` has exactly one writer, and no step reads or even checks a file before the step that writes it has run (in the old order). So the steps can run in any order that keeps each reader after its writer; the `after` lists in `run-all.sh` are exactly those edges (checked against the trace: none missing).
  - No step writes outside `build/` except into fresh temporary folders (random names), so steps do not collide when run at once.
  - Twelve checks of 15 to 80 seconds each make up about 80% of the time, and each peaks at 0.8 to 2.9 GB. Most of them rebuild the household model's 2029 baseline and its quintile keys in pure Python. On 4 cores and 16 GB, four at a time fit (the runner allows one step per 3 GB of free memory).
  - The household model's test spent most of its 61 s in two loops that summed the same household list seven times per key (`provisions.micro_shares` and the CBO-convention check's `_net_q`). One pass with the same additions in the same order gives the same figures to the bit; `run.py` dropped from 47 s to 22 s and the test from 61 s to about 31-43 s.

## The steps

Seconds and peak memory are the old serial run's. "In parallel" is one later run of the new runner with four steps at a time and no cache (each step is slower when it shares the machine). Reads and writes are files in `build/`; every step also reads the repository's code and data, which the step cache records for itself when it runs a step.

| Step | Seconds | Peak MB | In parallel (s) | Reads in build/ | Writes in build/ |
| --- | --- | --- | --- | --- | --- |
| `transportation` | 0.1 | 18 | 0.10 | — | `moving-america.json` |
| `ledger-precision` | 0.1 | 17 | 0.05 | — | — |
| `demographics` | 0.5 | 44 | 0.40 | — | — |
| `fiscal-components` | 0.1 | 23 | 0.07 | — | — |
| `ledger` | 0.1 | 17 | 0.05 | `moving-america.json` | `bills.csv`, `ledger.json` |
| `paths` | 0.0 | 13 | 0.02 | `ledger.json` | `paths.json` |
| `calendar` | 3.9 | 25 | 3.78 | `ledger.json` | `calendar-delivery-opportunities.md`, `calendar-delivery.json`, `calendar-scenario-explorer.html`, `calendar-scenarios.json`, `calendar-scenarios.md` |
| `votes` | 7.8 | 15 | 6.69 | `ledger.json`, `paths.json` | `vote-simulation.md`, `votes.json` |
| `calendar-checks` | 0.1 | 20 | 0.04 | `ledger.json` | — |
| `d3` | 0.0 | 16 | 0.03 | `ledger.json` | `incidence.json` |
| `household-tests` | 60.6 | 2,926 | 39.82 | `ledger.json` | — |
| `household-results` | 46.6 | 1,761 | 24.99 | `ledger.json` | `household/results.json`, `household/results.md` |
| `fiscal-baseline` | 0.1 | 20 | 0.07 | — | `fiscal-baseline.csv` |
| `budget-data` | 1.5 | 97 | 1.37 | — | — |
| `fiscal-model` | 0.1 | 21 | 0.11 | `../models/data/budget/treasury-maturity.csv`, `../models/data/inputs/fiscal-fy2029.csv`, `../models/data/inputs/recovery-adoption.json`, `fiscal-baseline.csv`, `ledger.json` | `fiscal-model.json`, `fiscal-model.log`, `fiscal-paths.csv` |
| `climate-integration-test` | 0.1 | 21 | 0.06 | `fiscal-model.json` | — |
| `booking-mr6` | 0.1 | 23 | 0.08 | `fiscal-model.json`, `ledger.json` | — |
| `booking-counting` | 0.1 | 23 | 0.07 | `ledger.json` | — |
| `booking-health` | 23.4 | 834 | 13.84 | `fiscal-model.json`, `ledger.json` | — |
| `booking-care` | 0.3 | 34 | 0.25 | `ledger.json` | — |
| `provisions` | 0.6 | 34 | 0.56 | `fiscal-paths.csv`, `ledger.json` | `budget-provisions.md` |
| `carbon` | 0.7 | 106 | 0.98 | `ledger.json` | `carbon-config.json`, `carbon.json`, `climate-carbon-model.md` |
| `energy` | 5.0 | 127 | 4.36 | — | `energy/results.json`, `energy/results.md` |
| `funds` | 0.4 | 24 | 0.36 | `../models/tools/transportation`, `fiscal-model.json`, `ledger.json`, `moving-america.json` | `dedicated-funds.md`, `funds.json` |
| `markdown` | 0.1 | 17 | 0.06 | `fiscal-baseline.csv`, `fiscal-model.json`, `funds.json`, `ledger.json`, `moving-america.json`, `paths.json` | `2029-trifecta-master-ledger-v2.md`, `fiscal-long-term-model.md` |
| `surge` | 0.1 | 19 | 0.10 | `../models/data/inputs/recovery-adoption.json`, `ledger.json` | `capacity-funding-model.md`, `capacity-funding.json` |
| `democratic-renewal-tools` | 3.4 | 20 | 2.98 | — | — |
| `benchmarks` | 0.2 | 31 | 0.16 | `funds.json`, `ledger.json` | `budget-benchmarks.json`, `budget-benchmarks.md`, `budget-model-card.md` |
| `budget-run-tests` | 0.9 | 32 | 0.89 | — | — |
| `budget-runs` | 0.5 | 31 | 0.44 | `fiscal-baseline.csv`, `fiscal-model.json`, `fiscal-paths.csv`, `funds.json`, `ledger.json`, `moving-america.json` | `budget-run/cbo-2024-mandatory-2/fiscal-baseline.csv`, `budget-run/cbo-2024-mandatory-2/fiscal-model.json`, `budget-run/cbo-2024-mandatory-2/fiscal-paths.csv`, `budget-run/cbo-2024-mandatory-2/funds.json`, `budget-run/cbo-2024-mandatory-2/ledger.json`, `budget-run/cbo-2024-mandatory-2/moving-america.json`, `budget-run/cbo-2024-mandatory-2/paths.csv`, `budget-run/cbo-2024-mandatory-2/results.json`, `budget-run/current-law/fiscal-baseline.csv`, `budget-run/current-law/fiscal-model.json`, `budget-run/current-law/fiscal-paths.csv`, `budget-run/current-law/funds.json`, `budget-run/current-law/ledger.json`, `budget-run/current-law/moving-america.json`, `budget-run/current-law/paths.csv`, `budget-run/current-law/results.json`, `budget-run/plan/fiscal-baseline.csv`, `budget-run/plan/fiscal-model.json`, `budget-run/plan/fiscal-paths.csv`, `budget-run/plan/funds.json`, `budget-run/plan/ledger.json`, `budget-run/plan/moving-america.json`, `budget-run/plan/paths.csv`, `budget-run/plan/plan-paths.csv`, `budget-run/plan/results.json` |
| `health-coverage` | 1.6 | 26 | 1.51 | — | `health-coverage/MODEL-CARD.md`, `health-coverage/results.json`, `health-coverage/results.md` |
| `immigration` | 0.4 | 28 | 0.34 | — | `immigration/results.json` |
| `housing` | 0.3 | 28 | 0.23 | — | `housing/results.json` |
| `delivery` | 8.2 | 52 | 7.65 | — | `delivery/results.json` |
| `baaja` | 0.4 | 77 | 0.44 | — | — |
| `dashboard` | 0.0 | 18 | 0.03 | `calendar-scenarios.json`, `ledger.json`, `paths.json` | `dashboard/bills.json`, `dashboard/calendar.json`, `dashboard/conflicts.json`, `dashboard/cuts.json`, `dashboard/paths.json`, `dashboard/revenue.json` |
| `consistency` | 0.5 | 20 | 0.50 | `../models/data/fiscal-baseline.csv`, `../models/tools/household`, `capacity-funding.json`, `fiscal-model.json`, `incidence.json`, `ledger.json`, `paths.json` | `check-report.md` |
| `fiscal-recovery` | 3.0 | 29 | 2.84 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `fiscal-recovery-inventory.csv`, `fiscal-recovery-model.json`, `fiscal-recovery-model.md` |
| `recovery-budget` | 2.9 | 56 | 3.46 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `education-component-reconciliation.csv`, `recovery-budget-audit.csv`, `recovery-budget-paths.csv`, `recovery-budget.json`, `recovery-budget.log`, `recovery-budget.md` |
| `whole-federal` | 0.4 | 30 | 0.37 | `recovery-budget.json` | `whole-federal-borrowing-bridge.csv`, `whole-federal-budget.csv`, `whole-federal-budget.md`, `whole-federal-debt-two-ways.csv` |
| `goal-cost` | 0.3 | 28 | 0.33 | `whole-federal-budget.csv` | — |
| `booking-secure-floor` | 0.1 | 28 | 0.11 | `ledger.json`, `recovery-budget.json` | — |
| `booking-b3-guard` | 21.1 | 1,296 | 15.19 | `ledger.json` | — |
| `booking-immigration` | 0.2 | 25 | 0.19 | `ledger.json` | — |
| `booking-clean-power` | 0.2 | 51 | 0.18 | `fiscal-model.json` | — |
| `booking-work` | 0.4 | 27 | 0.35 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-democratic-renewal` | 4.2 | 25 | 3.46 | `ledger.json`, `recovery-budget-audit.csv` | — |
| `booking-settlement` | 39.7 | 1,343 | 33.65 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `decided-revenue` | 0.1 | 20 | 0.06 | — | — |
| `booking-fiscal-path` | 77.5 | 1,367 | 80.69 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `rules-of-thumb` | 0.2 | 28 | 0.27 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | `debt-rules-of-thumb.csv` |
| `booking-cli1-tail` | 0.3 | 29 | 0.34 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-revision` | 47.1 | 1,346 | 47.56 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-take-home` | 46.5 | 1,921 | 45.85 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-health-trust-fund` | 34.5 | 1,326 | 27.09 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-household-reconciliation` | 22.8 | 1,402 | 16.82 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `booking-household-distribution` | 42.7 | 1,455 | 37.26 | `fiscal-model.json`, `ledger.json`, `moving-america.json` | — |
| `goals` | 0.1 | 22 | 0.05 | `recovery-budget.json`, `whole-federal-budget.csv` | `goals.csv` |
| `booking-health-financing` | 15.1 | 835 | 13.69 | `ledger.json`, `recovery-budget-paths.csv` | — |
| `story` | 0.6 | 26 | 0.60 | — | — |
| `registry` | 2.8 | 90 | 2.99 | — | — |
| `rules-in-force` | 0.1 | 20 | 0.07 | — | `rules-in-force.md` |
| `restatement-and-library` | 0.9 | 23 | 0.97 | — | — |
| `climate-integration-report` | 0.1 | 22 | 0.05 | `fiscal-model.json`, `incidence.json`, `recovery-budget.json` | `climate-ledger-integration.md` |
| `assumptions-page` | 0.0 | 15 | 0.03 | — | `budget-assumptions.md` |
| `viewer` | 0.8 | 26 | 0.86 | `fiscal-model.json` | `fiscal-viewer.html`, `viewer-snapshot.json` |
| `accounts` | 11.0 | 360 | 11.23 | `recovery-budget-audit.csv` | `account-explorer.html`, `accounts/crosswalk-unmatched.csv`, `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `accounts/reconciliation.csv` |
| `insights` | 3.4 | 336 | 3.05 | — | — |
| `scenario-app` | 3.0 | 107 | 2.59 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `recovery-budget-audit.csv`, `whole-federal-budget.csv` | `scenario-app.html` |
| `contract` | 3.6 | 103 | 3.32 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, its own `contract-*/` runs, `fiscal-baseline.csv`, `fiscal-model.json`, `fiscal-paths.csv`, `funds.json`, `ledger.json`, `moving-america.json`, `recovery-budget-audit.csv`, `scenario-app.html`, `whole-federal-budget.csv` | its own `contract-*/` runs |
| `indexation` | 0.2 | 20 | 0.16 | — | `indexation-list.csv`, `indexation-list.md` |
| `risk-register` | 0.9 | 98 | 0.95 | `accounts/ledger.csv`, `accounts/manifest.json`, `accounts/policy-layer.csv`, `debt-rules-of-thumb.csv`, `recovery-budget-audit.csv`, `recovery-budget.json`, `whole-federal-budget.csv` | `risk-register.md`, `state-of-the-plan.md` |

## What the new runner does with it

- **Critical path:** `transportation` → `ledger` → `fiscal-model` → `booking-fiscal-path` (about 80-95 s when it shares the machine). With four steps at a time the whole dry run takes about 105-120 s (was 559 s), and `run-checks.sh`, which adds its focused tests to the same pool, about 110 s (was the dry run plus about 90 s of focused tests run one after another).
- **The step cache** (outside CI) skips the twelve long checks and the household steps when nothing they read has changed; a second run with no change takes about 30 s. See `step_cache.py` for what is recorded and when it refuses to cache.
