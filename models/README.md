# Models

Role: the project's models, their data and checks. Status: the legacy model suite, moved here unchanged in behavior on October 28, 2026; the core models of `charter/PLAN.md` 3.4 (household, health coverage, federal budget, energy and climate, housing, immigration, transportation) are built from it in stages C–H, each with a model card, benchmarks, tests and a run log.

| Path | Holds |
| --- | --- |
| `tools/` | Model code. `tools/readme.md` explains each step; `tools/run-all.sh` rebuilds the common suite (`--write` to update outputs) |
| `schema/`, `MODEL-CARD-TEMPLATE.md`, `runlog.py`, `runs.csv`, `toolkit.csv`, `release-criteria.csv` | The toolkit's common frame (stage H step H2a): the card template, the parameter, results and validation conventions, the run log, and the register of model IDs with each release criterion (provisional until memo H1). Start at `schema/README.md`; `registry/toolkit_check.py` checks them |
| `stage-h/` | Stage H, the toolkit and front door: the audit and plan (`stage-h/1-audit.md`), the front door outline (`stage-h/2-front-door-outline.md`) and the decision memos (`stage-h/memos/`) |
| `data/` | Model data: adopted inputs in `data/inputs/` (changing them is a decision for Espen), CBO extracts, generated JSON/CSV and dashboard files |

**Legacy outputs.** Until each core model replaces its part of the suite, the suite still writes its reports where they lived before: `legacy/index/` (ledger, incidence, fiscal, funds, carbon, calendar, votes, recovery budget, consistency report) and the generated companions in `legacy/sources/` (recovery audit and inventory, education reconciliation, climate portfolio, child poverty, health, strategic review, financing screens). `.github/merge-policy.json` lists the ones the gate treats as model outputs. These are the only routine changes inside `legacy/`.

**Old paths.** Branches started before the reset can move their paths with `python3 models/tools/migrate_paths.py FILE...` (review the diff). Cited paths in pinned evidence (the public story and front door) keep their October 28 names; the builders map `index/tools/` to `models/tools/`, `index/data/` to `models/data/`, `index/public-2050/` to `public/site/` and everything else to `legacy/`.

Run every check from the repository root: `bash .github/scripts/run-checks.sh`.

**Speed.** `tools/run-all.sh` runs its steps in parallel (one per core, at most one per 3 GB of free memory), each after the steps whose files in `build/` it reads, and prints their output in the same order as before. Outside CI it also skips a long step when no code file in the repository has changed and every other file it read is unchanged since its last run (the step cache, in the gitignored `.run-all-cache/`). The options, which `run-checks.sh` passes on: `--jobs N` (`--jobs 1` runs one step at a time, in the old order), `--no-cache` (run everything; CI always does) and, for `run-all.sh` only, `--times FILE` (each step's seconds and memory). A new step that reads a file another step writes in `build/` names that step after `after` in the step list. The measurements and the reasons are in `tools/run-all-profile.md`; the runner is `tools/run_steps.py`, the cache `tools/step_cache.py`.
