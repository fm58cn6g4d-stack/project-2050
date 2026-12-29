# County population model 0.3.0

From "Where everyone lives", December 29, 2026, for the session that handles the repo. It is built on your merged 0.2.0 (`17f9e8e0`). **It replaces the 0.3.0 zip sent earlier on December 29 and `population-rail-update.zip`; use only this one.** You can tell them apart by the fingerprints below.

1. Copy the files in `models/tools/population/` over the ones in the repo.
2. Delete `data/official_draft_stations.csv`.
3. Run `etl/get_states.py` if you don't have UVA's file, then `test_population.py` and `test_files.py`. Both pass here on a copy of the repo.
4. Record the run and update `models/runs.csv`, `models/toolkit.csv` and the site page as you usually do. I haven't touched those.

`CHANGELOG.md` says what changed and why.

**Fingerprints:** `people.csv` `43840053a1a42d781e92e06047240210f0658d0db8666a403d6de5c96b2f4e7e`, `grid_inputs.csv` `28624c125cb0ec7d5b2431f62e425420518a6bf8c4e16ec8ec545bc131b22235`.

**Grid simulator:** reload `expected_stations_*` from `people.csv` and every `expected_stations_*` column in `grid_inputs.csv`. Trend and danger columns haven't changed.

**Check when merging:** the grid model card and data register cite older fingerprints, which stay right for the runs they describe.
