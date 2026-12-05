# Energy demand world: PR handoff

Role: the handoff for the pull request from `claude/energy-tx-demand`, written by the worker that built it (session_01UQzgBuAworov7WweEYWCGi) for the lead, who opens and shepherds the PR. Status: current as of 2026-12-05. Put the "Summary" section at the top of the PR description.

Decision IDs are written "DEC-2026-12-04 -46" (with a space) because this branch does not yet have main's decision register, so the registry check cannot resolve them; restore the hyphen once main is merged in.

## Summary (for the PR description)

**Whole budget first:** FY2040 deficit $2,303.8B (4.25% of GDP); debt 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100%. This PR books nothing and moves none of those numbers.

**What it contains**

- **MOD-energy 0.2.0, the demand world** (Espen, December 4: "more responsive to demand in general"). Six engine options, all off by default: `txDemand` (transmission answers queue backlog, curtailment, load growth and the standard's shadow price), `dcLoad`/`dcElast` (data centers on their own path), `icCong` (interconnection studies slow as the queue grows; BAAJA offsets part), `stCurt` (storage with solar rises with curtailment), `vreCap` (a yearly wind and solar ceiling built from sourced equipment, workforce and siting constraints, counting utility, developer, union and state action from 2026). Inputs and sources: `models/tools/energy/demand_response.csv`. Runs: `models/tools/energy/baaja_run.py`, outputs `baaja_results.json` and `.md`.
- **MOD-energy 0.2.1, Fable's review fixes** (54a4924): siting taken out of the build ceiling (engine option `siteShare`), productivity counted from 2026, data centers on LBNL's 2025 update, `gridLines` (the builder's new lines credited from their arrival), next year's peak with data centers, `curtThr` sensitivity, a check of the 2026 ceiling against EIA's measured build.
- **MOD-energy 0.2.2** (bdc0b81): the builder's spending (`gpCost`) follows `gridStart` (Codex P2 on #588). Test "builder spending".
- **MOD-delivery 0.9.1**: transmission levers in `models/tools/delivery/baaja_paths.csv`; run RUN-delivery-2026-12-04-l.
- **Notes:** `dossiers/foundations/notes/energy-demand-response.md` (design note), `fable-energy-review.md` (Fable's review), `baaja-paths.md` (findings updated), this handoff.

**Results:** the energy model's results of record are unchanged except the engine's code hash. In the BAAJA runs, the plan's 2035 clean power is 73% on both paths (range 64-79% as the build constraints move, 67-80% as data-center load moves), 95% in 2040, 80% reached in 2037. The standard's payments are about $118B over FY2030-39 (booked: $163B). Nothing is booked.

**Tier:** 2. Paths are `models/tools/energy/`, `models/tools/delivery/`, `models/runs.csv` (models, tier 1) and `dossiers/foundations/notes/` (dossiers, tier 2). No charter, `.github`, `models/data` or inputs paths.

## Decisions to cite

DEC-2026-12-04 -46 and -47 are on main (PR #589) but **no note on this branch cites them yet**; on main only `charter/decisions.md` does. Add the citations when merging main in:

- **DEC-2026-12-04 -46** (plan 70% clean power in 2035, goal 75%, the standard stays 80%): cite in `energy-demand-response.md` (results section, against the 73% central result), `baaja-paths.md` (findings on 2035 clean power) and the 0.2.x results paragraph of `models/tools/energy/CHANGELOG.md` if the reviewer wants it there.
- **DEC-2026-12-04 -47** (build ramp, early orders, early training and faster interconnection as explicit goals: about 70 GW a year in 2030, 110 in 2033, about 140 from 2035): cite in `energy-demand-response.md` (the build-ceiling section and the "orders and training one or two years early" cases) and in the `vreCap` growth rows' basis in `demand_response.csv` (`cap_equip_growth_from_2029`, `cap_work_growth_from_2030`). Check the ceiling path against those goals; the central ceiling is below 140 GW in 2035, so say so plainly rather than retuning.

## What a successor must know

1. **The branch is not merged with main since #588 and #589.** `git merge origin/main` conflicts in four files:
   - `dossiers/foundations/notes/baaja-paths.md`: take main's #588 review fixes (supersession line, lock-in wording, Path L first lines 2037, "just in time") and keep this branch's demand-world findings.
   - `models/tools/delivery/results.json`, `models/tools/energy/baaja_results.json` and `.md`: generated; resolve either way, then regenerate (`baaja_run.py` and the delivery run).
   - `models/tools/delivery/baaja_paths.csv` auto-merges; confirm Path L's `grid_start_year` is main's 2030.
   - `models/runs.csv`: after the merge, re-record the delivery run (`delivery_run.py --record --out build/delivery-recorded`) so its RUN ID follows main's latest (main has -h to -k; this branch's -l may collide with anything recorded since). Keep CRLF where files have it (`change_events_all.csv`).
   Then rerun `bash .github/scripts/run-checks.sh`.
2. **DEC-2026-12-04 -48 is not done here:** the results of record still credit the builder's new lines before they exist (about 0.8 points of 2035 clean power in a hand-set run) and the CLI-3A.02 / CLI-5H booking timing is not reconciled. That moves booking, so it is its own task.
3. **DEC-2026-12-04 -49** (MOD-delivery on the demand-world build path) goes to a fresh worker per the lead; it should start from this branch once merged.
4. Every new engine option defaults off; the tests in `models/tools/energy/test_energy.py` check that the results of record do not move. Keep that true.
5. Espen's steers that shaped the ceiling: past growth under different politics should not set it (history-based ceiling kept only as a reference case); constraints tie to named sources; utilities, unions, developers and states act from 2026, not 2029; states will pass more siting reforms (siting 93% by 2033).
