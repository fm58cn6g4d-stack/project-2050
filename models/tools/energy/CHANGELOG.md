# Energy and climate model: changelog

Role: the version history of `MOD-energy`, newest first, under the rule in `models/schema/README.md` ("Versions"). Status: current. The model's results of record (`results.json`) carry no results header yet, so the toolkit check cannot read their version (`rc_versioned` fails, as before); this file starts the record.

## 0.2.0 (2026-12-04)

- **The demand world** (the lead's brief of December 4, at Espen's request: "more responsive to demand in general, for transmission and more"). Six engine options, each off by default, so the results of record do not move. Each has its inputs in a file, a labeled basis, a validation source and a test (`test_energy.py`). The design note is `dossiers/foundations/notes/energy-demand-response.md`.
  - `txDemand`: transmission growth answers the queue backlog, curtailment, load growth and the clean standard's shadow price, up to a ceiling that grows with the permitting law's strength, under a line-mile ceiling. Levers are in `models/tools/delivery/baaja_paths.csv`.
  - `dcLoad` and `dcElast`: data-center use follows its own path (LBNL's 2023 and 2028 figures, then assumed growth) on top of base growth without data centers (`demand_response.csv`).
  - `icCong`: interconnection studies slow as the queue grows against the grid's yearly connections, calibrated to LBNL's 2015-25 history; BAAJA's automated studies offset part of it.
  - `stCurt`: storage built with solar rises with curtailment.
  - `vreCap`: a ceiling on yearly wind and solar connections, built from named, sourced constraints: equipment supply, workforce and siting, counting utility, developer, union and state action from 2026 and the plan's from 2029 (Espen, December 4). A history-based ceiling is kept as a reference case only.
  - Two earlier options from the BAAJA paths: `permitPath`, the law's strength by year, and `gridStart`, which now moves the builder's transmission ramp as well.
- **Runs:** `baaja_run.py` runs every BAAJA case in the demand world and adds a step-by-step table and sensitivities.
- **Results:** results of record unchanged (only the engine's code hash in `results.json`). In the BAAJA runs, the plan's 2035 clean power is 69% on both paths (range 61-78% as the build constraints move; 71% and 73% with the plan's orders and training started one or two years early), against 82% with transmission alone responding and 79% with the hand-set effect. 80% arrives in 2037. The equipment and workforce ramp binds first.

## 0.1.0 (before December 4, 2026)

- The model as built in step M4 (`README.md`, `MODEL-CARD.md`), without a changelog.
