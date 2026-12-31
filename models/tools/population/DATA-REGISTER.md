# Data register

Role: every outside source behind `data/`, with its terms. Status: current; terms checked December 28, 2026. One source, UVA's, isn't in the repository.

| File and columns | Source | Terms |
| --- | --- | --- |
| `counties.csv`: people in 2020 and 2024 | Census Bureau county estimates, July 2024. Connecticut's planning regions are split by 2020 counts | Federal data |
| `counties.csv`: `hauer_*` (growth since 2020) | [Hauer 2019](https://www.nature.com/articles/sdata20195), read from a [housing study's copy](https://github.com/peterberr/US_county_HSM) that runs to 2060. Changes are listed below | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), not CC0: keep the credit below if you reuse these columns |
| `counties.csv`: `usfs_*` | [Wear and Prestemon 2019](https://doi.org/10.1371/journal.pone.0219242), Forest Service | Federal data |
| `counties.csv`: `epa_*` (comparison only) | [EPA ICLUS 2.1.1](https://www.epa.gov/gcx/iclus-downloads) | Federal data |
| `counties.csv`: `fema_loss_per_person` | [FEMA National Risk Index](https://www.fema.gov/about/openfema/data-sets/national-risk-index-data), December 2025, without earthquakes, tsunamis and volcanoes; dollars as published | Federal data |
| `counties.csv`: `wildfire_top_tenth` | Forest Service, [Wildfire Risk to Communities](https://wildfirerisk.org) | Federal data |
| `counties.csv`: `days_over_95f` | [Climate Mapping for Resilience and Adaptation](https://resilience.climate.gov/), 2036-2065 | Federal data |
| `counties.csv`: `gulf_atlantic_coast` | Ours: within about 25 miles of a hand-drawn shore, Texas to North Carolina | CC0 |
| `counties.csv`: `served_plan_*`, `few_plan_*`; `rail_plan_stations.csv` | An illustrative rail network (workshop sketch, version 3, December 29, 2026), from the rail session. Today's stops are from the Bureau of Transportation Statistics. Years and service levels of new lines are estimates. The columns also count today's subway and light-rail stops, which the station file doesn't list | Federal data and CC0 |
| `counties.csv`: `served_maximum_*`, `few_maximum_*` | The trip planner's maximum network, a hypothetical and not a recommendation | Project's own |
| `counties.csv`: `arrivals_per_10m`; `moves.csv` | Census survey, state-to-county moves, 2018-2022 | Federal data |
| `counties.csv`: `tribal_or_small` | Ours: 27 counties left out of steering, mostly tribal land and Alaska | CC0 |
| `states.csv`, **not in the repository** | [UVA Weldon Cooper Center, 2026](https://www.coopercenter.org/national-population-projections). Citation: University of Virginia, Weldon Cooper Center for Public Service. (2026). National and 50-State Population Projections | A citation is given but no license, and the site is under UVA's copyright. `etl/get_states.py` downloads each person's own copy; git ignores it |
| `states-source.json` | Ours: where that file is, and the fingerprint that shows a copy is the right one | CC0 |
| `people_per_home.csv` | Ours, from Census data, CBO's age projections (September 2025) and this model's county totals, so later years rest partly on UVA | CC0 |

The plan's columns have one version per decade, counting only trains running by that year. `served_` means local or at-least-hourly trains, and `few_` means only a few trains a day. The maximum network has two versions, `_50` (used for 2030 to 2050) and `_70`.

## Credit and changes: Hauer's projections

Hauer, M. E. (2019). Population projections for U.S. counties by age, sex, and race controlled to shared socioeconomic pathway. *Scientific Data* 6:190005. https://doi.org/10.1038/sdata.2019.5. Data: https://doi.org/10.17605/OSF.IO/9YNFC. Both the article and the data record are licensed CC BY 4.0.

The `hauer_*` columns use the SSP2 projection. They were changed from the original:

- The housing study (Berrill and Hertwich 2021, https://doi.org/10.5334/bc.126, an article under CC BY 4.0) added up ages, sexes and races. It then multiplied every county by one national factor per year. It also gave five Alaska counties that Hauer leaves out the growth of Haines Borough.
- We divided each year by 2020, and continued the 2050s trend to 2070.

The study's code repository has no license file of its own. We rely on Hauer's license for these numbers, because the study's changes to them were one factor a year and those five counties. All 3,142 counties were checked against the study's file on December 28, 2026. They haven't been checked against Hauer's original file, which we couldn't download.

## What the outputs carry

UVA's file sets each state's share, so `people.csv` adds up to state totals that follow UVA's. That is why `people.csv` and `grid_inputs.csv` go to the git-ignored `results/` folder, and `results.json` holds national figures only.
