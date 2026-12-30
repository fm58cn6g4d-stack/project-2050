# Grid simulator

An interactive model of the mainland U.S. electricity system, 2026 to 2050, under Project 2050's adopted policies. It answers one question: when a policy or an assumption changes, what happens on the grid, where, and why?

It is a planning aid. **Nothing here changes a booked figure or a result of record.** The project's energy model (`models/tools/energy`) stays the source for those; the page shows its numbers beside these.

| Folder | What is in it |
| --- | --- |
| `gridsim/` | The model: 55 zones, unit-level coal, line-by-line transmission, yearly building and running at least cost |
| `etl/` | Turns public data into the files in `data/` |
| `data/` | Processed inputs, `assumptions.csv` and `industries.csv` (every number the model assumes, tagged sourced, project or assumption), `research/` (dated, linked research tables), `results/` (test results) |
| `web/` | The page: map, policy switches, pairs, sets of assumptions, comparisons, shortages, what holds building back, sources, bills, storm weeks, design mode. Its data (`web/data/`) is made by the scripts and not committed, except the policy list |
| `tests/` | Logic tests, page-against-model test, estimate test, a test of the connection limit on 2015-2025, a test of every control on the page |

Read [`MODEL-CARD.md`](MODEL-CARD.md) for what it can and can't show, and [`DATA-REGISTER.md`](DATA-REGISTER.md) for every source.

## Run it

Raw downloads (about 20 GB) stay outside the repository. Set two paths:

```
export GRID_RAW=/path/to/raw          # downloads and results of runs
export GRID_REEDS=/path/to/ReEDS/reeds/inputs
pip install numpy pandas scipy highspy h5py geopandas pyproj shapely python-calamine
```

```
python3 etl/d1_profiles.py ; cd etl ; for f in s0_eia s1_zones s2_fleet s3_demand s5_lines ; do python3 $f.py ; done
for t in wind solar offwind ; do python3 s4_profiles.py $t ; done ; python3 s6_slices.py ; python3 s7_vre_check.py ; python3 s8_storage.py ; python3 w1_map.py ; cd ..
python3 -m gridsim.validate                                   # 2025 and the storms, about 7 minutes
python3 -m gridsim.runs base                                  # today's law, no permitting law, adopted plan
python3 -m gridsim.runs sets singles ranges variants triples pairs holdout # sets of assumptions, each policy, driver, date, strength and pair
python3 -m gridsim.export ; python3 -m gridsim.pages          # the page's data
python3 -m gridsim.pjm                                        # the Mid-Atlantic page, with a repeat of the December 2022 storm
python3 -m gridsim.extras ; python3 -m gridsim.sources        # power sources and tools added to the plan, one at a time
python3 -m gridsim.regional_bills                             # bills and Mid-Atlantic tables from the regional check
python3 tests/coal_dates.py  # closing dates for coal plants that take a loan
python3 etl/p1_people.py people.csv grid_inputs.csv ; python3 -m gridsim.people check ; python3 -m gridsim.people run ; python3 -m gridsim.people_compare   # demand that follows where people live
python3 -m gridsim.people_states people people-without-uva.csv ; python3 -m gridsim.people_states run ; python3 -m gridsim.people_states compare   # the same trend with another source for state totals. All three people files come from ../population/run.py
python3 -m gridsim.held run ; python3 -m gridsim.held compare   # the plan with supply chains held to growth they have shown before
python3 -m gridsim.reform run ; python3 -m gridsim.reform compare   # the same with connection studies made faster for good, and with fewer agreements built
python3 -m gridsim.crews run ; python3 -m gridsim.crews compare   # the same with building crews that grow every year
python3 -m gridsim.orders run ; python3 -m gridsim.orders compare   # the same with early wind turbine orders
python3 -m gridsim.drivers run ; python3 -m gridsim.drivers_decided run ; python3 -m gridsim.drivers_compare   # hiring, line workers, the permitting law and agreements built, in every combination (the Building tab). About 6 hours on four cores
python3 etl/r1_rail_lines.py ; python3 -m gridsim.rail   # power for the high-speed rail lines, and a second supply for each
python3 etl/x5_snake_hourly.py ; python3 -m gridsim.dams plan ; python3 -m gridsim.dams   # the Northwest without the four lower Snake River dams
python3 -m gridsim.dollars       # last: the page's money, from 2025 to 2026 dollars
python3 tests/yearly.py  # yearly figures for the comparison with MOD-energy
python3 tests/solar_value.py ; python3 tests/solar_value.py batteries  # what wind and solar earn beside the average price
python3 -m gridsim.compare       # beside outside studies
python3 -m gridsim.alone         # every region without its neighbors
python3 -m gridsim.regional                                   # beside the regional design in dossiers/clean-power/regional
python3 tests/test_logic.py ; python3 tests/test_web.py ; python3 tests/test_connections.py ; python3 tests/test_coal_history.py ; python3 tests/test_industry.py ; python3 tests/test_extras.py ; python3 tests/findings.py ; python3 tests/collect.py
```

Runs resume: finished ones are skipped. Each run carries a fingerprint of the code and data that made it, so changing the model makes it run again.

To see the page: `python3 -m http.server -d web 8000`.
