# Scenario app (R24.4a)

Role: the scenario app's source and build: a single page where Espen edits federal spending by program group, account or plan line, switches on what-if cases, and compares scenarios on the whole federal budget. Status: **first version, an Opus draft** (R24.4a, December 3, 2026) for Fable 2b's critique (`DEC-2026-12-03-11`). It changes no adopted input, baseline or booked figure, and books nothing. What it does and approximates is in [`scenario-app-v1.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-v1.md).

## Files

| File | What it is |
| --- | --- |
| `build_scenario_app.py` | Writes `scenario-app.html` from the template and the committed ledger, whole-budget report, plan audit and fiscal engine. `--check` fails if the page is stale; `--print` lists the what-if cases' effects |
| `scenario-template.html` | The page's template (no figures). Its `CORE` script block holds all the arithmetic, so the tests run it under Node |
| `scenario-app.html` | The generated page. Never edit it by hand. Published as a private Claude artifact (link in the note) |
| `test_scenario_app.py` | The checks: no edits equal the booked whole budget; the what-if cases reproduce their sources (151.0% and 136.1% in FY2056); the debt rule matches PR #573's rule of thumb; a group edit is stored by account, spread by baseline and the same in both views; shares below 1 count dollars once; edits hold their FY2036 share of GDP; the page is current |

## Decisions it follows

- `DEC-2026-12-01-23`: edit by account and by program group from one shared state, program groups by default; every edit stored by account; a group edit spread over its accounts in proportion to their baseline.
- `DEC-2026-12-01-24`: after FY2036 an edited line holds its FY2036 share of GDP, labeled.
- `DEC-2026-12-02-02`: scenarios stored in the app itself (the artifact's `db` store, collection `scenarios`; owner and editors write), with "copy as structured text".
- `DEC-2026-12-03-01`, `-02`: totals lead with the whole budget and debt against under 100% of GDP by FY2056, with a "cost to the goals" line in FY2056 debt points.
- `DEC-2026-12-03-05`, `-12`: the five what-if cases, labeled as what-ifs, not bookings.

## Commands

```bash
python3 models/tools/budget/scenario-app/build_scenario_app.py          # rebuild the page after the ledger changes
python3 models/tools/budget/scenario-app/test_scenario_app.py           # the checks (needs Node.js)
```

After a rebuild, republish the page to the same artifact so its link and saved scenarios stay.
