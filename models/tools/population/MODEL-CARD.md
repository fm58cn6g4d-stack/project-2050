# County population model: model card

Role: the model card of `MOD-population` (proposed ID), which gives every other Project 2050 model one count of people in each U.S. county from 2024 to 2070. Status: **exploratory** (not reviewed for release). It books nothing: no budget figure or result of record comes from it. Owner: the Project 2050 lead session (Claude Code), through GitHub issues on this repository. Version: 0.1.0, see [`CHANGELOG.md`](CHANGELOG.md). Every output is analysis of the evidence, not an official score or a benefit determination.

License: the code is Apache 2.0, this card and the model's other writing are CC BY 4.0, and its parameter and data files are CC0 (see [`LICENSES.md`](../../../LICENSES.md); `DEC-2026-11-25-33`), except data from others, which keeps the terms in [`DATA-REGISTER.md`](DATA-REGISTER.md). Hauer's county projections are CC BY 4.0 and need credit. UVA's state projections have no license, so they aren't in the repository.

## What it answers

- How many people each of 3,142 counties has in 2030, 2040, 2050, 2060 and 2070 if current trends hold ("on trend").
- How that changes if some growth goes near trains ("stations") or away from high disaster losses ("danger"), with the national total held the same.
- How each of those looks with lower or higher immigration.

## What it cannot answer

- What a policy would do. The share of growth that moves is invented, so stations and danger show a direction and a size to test, not a forecast.
- Where people live inside a county, or which neighborhood is at risk. The page built on this model covers that; this package doesn't.
- Ages, incomes or race.
- Whether anyone should move. Only future growth is steered. The lower immigration case breaks this rule slightly (see Known issues).
- The eleven what-ifs on the page (insurance, factories, storms and others). They aren't in this package.
- It never produces an official score or an individual benefit determination.

## Evidence map

<!-- generated:parameters:start -->
14 inputs: 6 traced to evidence, 0 policy parameters, 0 calibrated to a benchmark, 8 labeled assumptions with a tested range.

| ID | Value | Unit | Year | Kind | Source or basis | Range |
| --- | --- | --- | --- | --- | --- | --- |
| `residents` Residents of the states and DC | 341.784857 | million people | 2025 | evidence | https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/ |  |
| `cbo_population` Used only for the growth rate; counts territories and some Americans abroad | 349 | million people | 2026 | evidence | https://www.cbo.gov/system/files/2026-01/61879-Demographic-Outlook.pdf |  |
| `cbo_population` | 357 | million people | 2035 | evidence | https://www.cbo.gov/system/files/2026-01/61879-Demographic-Outlook.pdf |  |
| `cbo_population` | 364 | million people | 2055 | evidence | https://www.cbo.gov/system/files/2026-01/61879-Demographic-Outlook.pdf |  |
| `cbo_population` Text for the range: about a 4% decline by 2070 is our judgment | 364 | million people | 2070 | assumption | CBO's total held level after 2055; CBO itself expects a slow decline | 350 to 364 |
| `growth_seen_by_2024` Taken out of each county projection's growth, since the model starts from real 2024 counts | 0.4 | share of 2020-30 growth | none | assumption | Four of the ten years had passed | 0.3 to 0.5 |
| `state_shift_after_2050` | 0.5 | share of the 2040s pace | none | assumption | UVA's state projections end in 2050; state shares keep shifting at half their 2040s pace | 0 to 1 |
| `immigration_expected` | 0 | people a year against trend | none | assumption | The trend already carries CBO's immigration |  |
| `immigration_lower` Derived from the paper's Table 1A: 342.6 million people in 2056 if net migration settles at 0.5 million a year, against 364.1 million at about 1.2 million. The gap is scaled to residents (0.982) and spread evenly over 30 years; continued at that pace to 2070 (ours) | -703800 | people a year against trend | none | evidence | https://www.brookings.edu/wp-content/uploads/2026/11/202606_Sheiner-Weil.pdf |  |
| `immigration_higher` Derived from the same table: 389.2 million people if net migration settles at 2 million a year. A change in population, not a count of immigrants | 821600 | people a year against trend | none | evidence | https://www.brookings.edu/wp-content/uploads/2026/11/202606_Sheiner-Weil.pdf |  |
| `steered_share` people.csv uses 0.25; the _full columns use 1 | 0.25 | share of growth moved | none | assumption | Invented. No study says how much growth policy could steer between counties; 1 is an upper limit and not a policy | 0.1 to 1 |
| `receiving_limit` | 0.25 | share of the county's trend population | none | assumption | Invented. Most a county can gain at full steering | 0.15 to 0.4 |
| `danger_ratio` | 1.5 | times the average FEMA loss per person | none | assumption | Invented cutoff for a county whose growth is moved away | 1.25 to 2 |
| `heat_guard_days` | 90 | days a year above 95F by midcentury | none | assumption | Invented cutoff for a county that can't receive growth | 75 to 105 |
<!-- generated:parameters:end -->

Evidence still needed: any study of how much growth a station or a building rule moves between counties, which would replace `steered_share`.

## Mechanisms and their research basis

1. **National total.** Residents of the states and DC in July 2025, grown at CBO's rate. Held level after 2055.
2. **States.** Each state's share comes from UVA's Weldon Cooper Center (2026) to 2050. After that, shares keep shifting at half their 2040s pace (assumption).
3. **Counties.** Inside each state, people are spread by the average of two published county projections: Hauer (2019) and Wear and Prestemon (2019) for the Forest Service. They are averaged because the pair beat EPA's projections and "no change" in the look-back below. Growth already seen by 2024 is taken as four tenths of each source's 2020-30 growth (assumption).
4. **Steering.** Growth after 2024 leaves some counties and goes where people leaving that state already move (Census survey, 2018-2022). Counties can't take more than a set share of their size.
5. **Stations.** Growth leaves every county with no hourly train and no local rail, and goes to counties that have one. A county counts from 2030 if its trains open by 2050. The network is **an early draft and a placeholder**, not a plan.
6. **Danger.** Growth leaves counties whose FEMA losses per person are at least 1.5 times average. It goes only to counties below average that are off the coast from Texas to North Carolina, outside the top tenth for wildfire, and under 90 days a year above 95F.
7. **Immigration.** Lower and higher cases follow a Brookings paper (Sheiner and Weil, 2026): net migration settling at 0.5 million or 2 million a year, against about 1.2 million in CBO's projection. Its change in the 2056 population is spread evenly over the years, and among counties by where arrivals from abroad settle now.

## Limits

- **State totals rest on one source, and it matters more than anything else in the trend.** If state totals came from the two county projections instead of UVA, about 8.6 million people would be in a different state by 2050, more than half of all the growth from 2024 to 2050 (15.5 million). California would have several million more, and Texas and Florida about two million fewer each. UVA is newer: it has seen 2020 to 2024, and the county projections haven't. So UVA is the better choice, but state results are less certain than one number suggests.
- **The stations result depends on which lines count as hourly.** Tested on December 28, 2026, at 100%, change by 2050 in millions of people:

| Lines counted as hourly | North Carolina | South Carolina | Georgia | Virginia |
| --- | --- | --- | --- | --- |
| Draft as published | -0.92 | -1.09 | -0.79 | +0.31 |
| Adding Raleigh-Charlotte | +0.24 | -1.09 | -0.79 | +0.22 |
| Adding Charlotte-Atlanta | -0.92 | -0.62 | -0.79 | +0.27 |
| Adding Washington-Richmond | -0.92 | -1.09 | -0.79 | +0.39 |
| Adding all three, and Raleigh-Richmond | +0.13 | -0.62 | -0.79 | +0.31 |
| Adding Atlanta-Savannah as well | +0.11 | -0.62 | -0.60 | +0.30 |

- The draft treats a line as hourly at about 12 round trips a day. By that rule Washington-Richmond should count from about 2030 and doesn't yet. Two new Raleigh-Richmond towns, Wake Forest and Henderson, are missing. They don't change the people columns while that line isn't hourly.
- Georgia's result comes from Atlanta's suburbs. Gwinnett and Cobb have no rail in the draft, and no line above changes that.
- FEMA's losses are per person, so they can miss poorer places where homes are worth less. Its flood records stop in 2023, before Hurricane Helene.
- The coast rule stops at North Carolina. From Virginia to Maine, coastal counties with low FEMA losses can receive growth in the danger setting; Virginia Beach, Norfolk, Brooklyn and Boston do.
- Connecticut is missing from the moves file and borrows its neighbors' pattern. Ketchikan, Alaska has no heat figure and is treated as cool enough.
- State projections end in 2050, so 2060 and 2070 are weaker than earlier years.

## Validation

**Look-back.** Each source's 2020-30 growth against real growth from 2020 to 2024, relative to the nation, weighted by people. Rebuilt by `test_population.py`. This isn't on the project's validation table yet, and no tolerance was fixed in advance.

| Source | Match (1 is perfect) | Typical miss, points a year |
| --- | --- | --- |
| No change in shares | none | 0.79 |
| Hauer | 0.55 | 0.70 |
| Forest Service | 0.69 | 0.59 |
| EPA | 0.03 | 0.88 |
| Average of Hauer and Forest Service (used) | 0.67 | 0.58 |

Hauer and the Forest Service were chosen after seeing this test, so it flatters them. Four years is also a short test, and it includes the pandemic. It leaves out 38 counties that a source doesn't cover, among them all of Alaska and Hawaii.

**The same test by state.** UVA came out in 2026, so it had already seen these years. Its score shows that it starts from the right place, not that it forecasts well.

| Source | Match (1 is perfect) | Typical miss, points a year |
| --- | --- | --- |
| No change in shares | none | 0.59 |
| UVA (used) | 0.99 | 0.10 |
| Hauer | 0.74 | 0.38 |
| Forest Service | 0.74 | 0.40 |

**Reproduction.** `run.py` gives the published `people.csv` (sha256 `f6283c9d...`) and `grid_inputs.csv` (`bb85bda2...`) byte for byte.

**Ranges.** From `test_population.py --sweep`, by 2070 for trend and 2050 for steering at 100%:

| Assumption | Range | Effect |
| --- | --- | --- |
| National total in 2070 | 350 to 364 (CBO's measure) | 344 to 357 million residents |
| State shift after 2050 | 0 to 1 times | about 8 million people placed differently by 2070 |
| Growth already seen by 2024 | 0.3 to 0.5 of 2020-30 growth | about 0.6 million people placed differently by 2070 |
| Share of growth moved (invented) | 10% to 100% | stations 1.5 to 15.5 million people, danger 0.4 to 4.0 million |
| Danger cutoff | 1.25 to 2 times average | 7.5 to 1.6 million moved, against 4.0 |
| Heat guard | 75 to 105 days | changes who receives growth, not how much moves |
| Receiving limit | 15% to 40% | same |
| State totals without UVA (a different source, not a range) | county projections | 8.6 million people in a different state by 2050, 11.8 million by 2070 |

## Known issues

- `data/` comes from a session's working files. `etl/extract.py` and `etl/session/` record how, but nobody can yet rebuild it from raw downloads with one command. The state file is the exception: `etl/get_states.py` rebuilds it.
- The model stops if UVA revises or moves its file, because the numbers would no longer match. `--states counties` still runs, with different numbers.
- **With lower immigration, the tests take a little more than growth.** The amount steered is worked out once, on the expected trend, and used for all three immigration levels. In the lower case, stations leaves about 140 counties below both today's count and their own trend by 2050, by 81,000 people in all; danger does so in 37, by 28,000. By 2070 it is 207,000 and 69,000. The expected and higher cases aren't affected. The fix changes `people.csv`, which other work already uses, so it waits for the next version.
- `people_per_home.csv` is an input here; its own model isn't in the package.
- `people.csv` and `grid_inputs.csv` aren't in the repository, because their state totals follow UVA's (see `DATA-REGISTER.md`). Their fingerprints are in `results.json`.
- Hauer's numbers were checked against the housing study's copy, not against his original file.
- The project's checks run only `test_files.py`. The tests that run the model are run by hand, since they need numpy, pandas and the UVA download.
- Not reviewed by anyone outside the session that built it.

## How to run

Needs Python 3.10+, numpy and pandas, and one small download from UVA. Takes a few seconds.

```bash
python3 models/tools/population/etl/get_states.py          # once
python3 models/tools/population/run.py [--out DIR] [--record]
python3 models/tools/population/run.py --states counties   # no download; different numbers, a check only
python3 models/tools/population/test_population.py [--sweep]
python3 models/tools/population/test_files.py          # plain Python only
```

## Run log

Recorded runs are rows of `models/runs.csv` with `model_id` `MOD-population` (`RUN-population-<date>-<letter>`), written when the model runs with `--record`.
