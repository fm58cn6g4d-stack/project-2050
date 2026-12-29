# County population model

People in every U.S. county from 2024 to 2070, on trend and under two growth settings, at three immigration levels. It books nothing.

| File | What it is |
| --- | --- |
| `run.py` | The model. Writes `people.csv`, `grid_inputs.csv` and `results.json` to `results/` |
| `results.json` | National figures from the current version, with the project's results header |
| `test_population.py` | Checks the outputs against the published files, the totals and the look-backs, and shows what changes without UVA's file; `--sweep` runs the ranges |
| `test_files.py` | Input checks that need only plain Python, for the project's own checks |
| `parameters.csv` | The numbers the model assumes, sourced or labeled an assumption, on the project's schema. The coast, wildfire and tribal-land choices are built into `data/counties.csv` |
| `data/` | Inputs, one row per county or state. `states.csv` isn't here: `etl/get_states.py` downloads it |
| `etl/get_states.py` | Downloads UVA's state projections, which we can't pass on. Run it once |
| `etl/extract.py`, `etl/session/` | How the rest of `data/` was made. A record, not a one-command rebuild |
| `MODEL-CARD.md`, `DATA-REGISTER.md`, `CHANGELOG.md` | What it can and can't show, its sources, its versions |
