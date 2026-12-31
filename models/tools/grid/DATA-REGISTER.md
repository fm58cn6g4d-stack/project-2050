# Data register

Every source, with its date, license and what was done to it. "Raw" files stay outside the repository; only the processed files listed are committed. All were read between December 22 and 26, 2026.

| Source | Vintage | License | Used for | Processed into |
| --- | --- | --- | --- | --- |
| EIA Form 860M, generator list | November 2026 | U.S. public domain | Every plant: size, type, place, status, planned dates | `coal_units.csv`, `plants_map.csv`, `planned.csv`, `noncontig.csv` |
| EIA Form 860 | 2025 final | U.S. public domain | Owners, scrubbers, minimum running levels | `coal_units.csv`; two rows of `assumptions.csv` |
| EIA Form 923 | 2024, 2025 | U.S. public domain | Output, fuel use, fuel cost, storage losses. 2024 only corrects wind and solar; 2025 is the test year | `gen2025_*.csv`, `fuel2025_*.csv`, `vre_ratio.csv`, `vre_ratio_us.csv` |
| EIA Form 930 | 2021, 2022, 2025 | U.S. public domain | Hourly demand and trade | `zone_energy.csv`; hourly files raw |
| EIA Form 861M | 2025 | U.S. public domain | Yearly sales by state | `zone_energy.csv` |
| EIA Form 923, earlier years; EIA wholesale power prices (ICE hubs); EIA-860M retirements | 2014-2023; 2014-2025; November 2026 | U.S. public domain, except the hub prices, which EIA republishes from the Intercontinental Exchange (only results are committed) | Testing the coal closing rule against 2016-2025 | `results/coal_history.json` |
| [EPA 2023 power sector modeling documentation](https://www.epa.gov/power-sector-modeling/documentation-2023-reference-case), tables 5-18 and 5-22 | April 2024 | U.S. public domain | What it costs to switch a coal unit to gas, with a pipeline to each plant | `gas_switch.csv`; rows of `assumptions.csv` |
| [LBNL Queued Up, 2026 edition](https://emp.lbl.gov/publications/queued-2026-edition-characteristics) | June 2026, data through 2025 | Public report; facts cited | Connection agreements signed by region and year, projects waiting, and the share built. Yearly signings are read from a chart, to about 1 GW | `research/connection_agreements.csv` |
| What connection reform does: [FERC Commissioner Rosner on the Plains process](https://www.ferc.gov/news-events/news/commissioner-rosners-concurrence-southwest-power-pool-inc) (March 2026); [Advanced Energy United's review, in Utility Dive](https://www.utilitydive.com/news/generator-interconnection-reform-ferc-spp-miso-pjm/823613/) (June 2026); [PJM's count of agreements](https://www.pjm.com/-/media/DotCom/committees-groups/state-commissions/isac/2026/20260608/20260608-item-01---planning-update.pdf) (March 31, 2026; read as a search excerpt) | 2026 | Public pages; facts cited | Backs the reform test's range and its warnings; no figure enters the main runs | `gridsim/reform.py` |
| EIA Form 861M, sales and revenue; small-scale solar | 2025 | U.S. public domain | Average price customers pay, and rooftop solar, by state | `retail_rooftop.csv` (`etl/x3_retail_rooftop.py`) |
| Supply chain evidence: factory costs and lead times, the 45X credit, imports, learning rates, jobs and training, past turbine prices, data center siting, connection costs of projects that quit | Mostly 2015 to 2026; each row dated | Public reports and papers; facts cited with a link and a short quote. About a third were read only as search excerpts, and the note says so | How fast each supply chain grows and shrinks | `research/industry_drivers.csv`, `industries.csv` |
| [SEIA and Wood Mackenzie, Solar Market Insight Q4 2026](https://seia.org/research-resources/solar-market-insight-report-q4-2026/) | December 8, 2026 | Public summary; facts cited | Projects that locked in today's credits; a forecast to set beside today's law | `assumptions.csv`, `results/outside.json` |
| EIA natural gas prices | Monthly, through 2026 | U.S. public domain | What power plants paid for gas by state and month | raw `ngp.pkl` |
| EIA Annual Energy Outlook 2026, as packaged in ReEDS | 2026 | U.S. public domain | Future gas prices (baseline, high oil and gas supply, low supply) | read directly |
| ReEDS, National Laboratory of the Rockies (formerly NREL) | GitHub main, December 2026 | BSD 3-clause | Zones, transfer limits, line costs, outage rates by temperature, state clean power laws, technology costs (ATB 2024) | `zones.csv`, `links.csv`, `county_zone.csv` |
| ReEDS wind, solar, demand and temperature profiles (Zenodo 18462671, 18826700, 18827074, 22771083) | 2016 to 2023 weather | CC BY 4.0 | Hour-by-hour weather, demand shapes, site quality | `vre_bins_*.csv`, `slices.json` |
| NERC Interregional Transfer Capability Study, Table ES.1 | November 2024 | Public report; facts only | The 35 GW transfer minimum by region pair | `nerc_minimum.csv` |
| NYISO Summer 2026 study | 2026 | Public report; facts only | Limits into and out of Long Island and New York City | `limit_overrides.csv` |
| HIFLD transmission lines (ArcGIS copy) | 2024 copy | Public domain | Map drawing and distance to the nearest line. Never used for how much a line can carry | `web/data/map.json` |
| NATCARB saline formations (ArcGIS copy) | Atlas V | Public domain | Which plants are within 100 miles of rock that can store CO2 | `storage_geology.json`, `storage_zones.json`, `coal_storage_miles.csv` |
| Project 2050's population model, [`models/tools/population`](../population/DATA-REGISTER.md), `people.csv` (sha256 `f6283c9d`) and `grid_inputs.csv` (`bb85bda2`) | December 2026 | Project file; estimated from public data. State totals follow projections by UVA's Weldon Cooper Center (2026), and county shares partly follow Hauer (2019, CC BY 4.0) | People by county to 2050, added up to zones | `people_zone.csv`; `people_zone_without_uva.csv` uses no UVA data |
| [BLS consumer prices, CPI-U, all items, not seasonally adjusted](https://fred.stlouisfed.org/data/CPIAUCNS.txt) | December 10, 2026 | Public domain | Turns the page's money from 2025 to 2026 dollars | `cpi_monthly.csv` |
| [FHWA Highway Statistics 2024, table VM-2](https://www.fhwa.dot.gov/policyinformation/statistics/2024/vm2.cfm) | October 17, 2025 | Public domain | Miles driven by state, to place car charging | `vehicle_miles_2024.csv` |
| EIA Form 861M, 2025 sales by sector | 2026 | Public domain | Homes, businesses and industry by state | `sector_sales_2025.csv` |
| U.S. Census county boundaries (us-atlas) | 2017 | Public domain; ISC for the package | Map | `web/data/map.json` |
| Sargent & Lundy for EIA, unit cost study | May 2018 | U.S. government report | Yearly cost of keeping a coal unit | `assumptions.csv` |
| Lazard; Berkeley Lab; EPRI; DOE; FERC | 2024 to 2026 | Public reports; facts only | Gas plant costs, queues, connection costs, turbine supply | `assumptions.csv`, `research/` |
| Sabin Center, local restrictions on renewables | 2026 | Public report; counts only | Share of counties closed to wind and solar | `research/siting_restrictions_by_state.csv` |
| 2026 permitting law, P.L. 119-155, signed text, as read in `dossiers/clean-power/regional/` [SRC-4622] | December 3, 2026 | U.S. public domain | Which regions its connection queue covers, and its dates | `gridsim/policy.py`, `sim.py` |
| Regional design, `dossiers/clean-power/regional/results.md` | December 23, 2026 | The project's own | Region-by-region comparison; the 35 GW layout and rules Espen chose | `regional_draft.csv`, `ties_alternative.csv` |
| EIA Form 860M, plants opened by year | 2005 to 2025 | U.S. public domain | How fast regions have connected plants | `assumptions.csv`, `results/connections.json` |
| [PJM 2026 ELCC and reserve requirement study](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf), table 5 | October 30, 2026 | Public report; facts only | PJM's requirement, forecast peak and expected supply, 2027 to 2036 | `pjm_requirement.csv` |
| [PJM ratings for the 2029/30 auction](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf) and [preliminary ratings to 2042](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/preliminary-elcc-class-ratings-for-period-dy28-dy42-elcc.pdf) | 2026 | Public reports; facts only | The share of each kind of plant that counts | `pjm_accreditation.csv` |
| [PJM load forecast](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf) | January 2026 | Public report; facts only | The "demand as PJM forecasts" test | `gridsim/world.py`, `adequacy.py` |
| PJM auction reports for [2027/28](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf) and [2028/29](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) | 2025 and 2026 | Public reports; facts only | What auctions already held cleared at, 2026 to 2028 | `assumptions.csv` |
| PJM 2029/30 auction, and [POWER's report on it](https://www.powermag.com/blog/pjm-capacity-shortfall-surges-to-16-3-gw-in-third-consecutive-auction-to-miss-reliability-target/) | December 22 and 23, 2026 | Facts only | The 16.3 GW gap, and prices with and without the cap | `assumptions.csv` |
| [PJM report on Winter Storm Elliott](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf) | July 17, 2023 | Public report; facts only | Gas and coal failures and imports in the storm repeat | `gridsim/pjm.py` |
| Project files: `models/tools/energy`, `models/tools/delivery`, `models/data/inputs/carbon-parameters.csv`, `charter/decisions.md`, `dossiers/clean-power/` | main at `e109e7d` | The project's own | Policy dates and strengths, vehicle and heat pump demand, agency staffing, crews and equipment, the comparison figures | `national_model.csv` (made by `etl/n1_national.py` from that commit, in a copy of the engine with one added line that returns electricity use by cars, trucks, heat pumps and factory heat, which it works out but doesn't return), `gridsim/policy.py` |
| National energy model, `MOD-energy` 0.5.0 (#798, merged December 28, 2026) | `7cfc52f`, December 26, 2026 | The project's own | Comparison figures only. The runs still use `national_model.csv` for car, truck and heat pump demand; none of the three moved by more than 4.8 TWh in any year | `national_model_current.csv` (same script and added line, from `7cfc52f`) |
| National Conference of State Legislatures, [state limits on new reactors](https://www.ncsl.org/research/environment-and-natural-resources/states-restrictions-on-new-nuclear-power-facility.aspx) | April 2026 | Public page; facts only | Which zones can get new reactors | `nuclear_sites.csv` |
| Tests of other layouts of the 35 GW (`DEC-2026-12-23-03`) | December 24, 2026 | The project's own; the splits are this model's assumption | The "20 GW from the Midwest" and "Texas says no" tests | `ties_midwest20.csv`, `ties_notexas.csv` |
| Regional check, `dossiers/clean-power/regional/bills.md` | December 23, 2026 | The project's own | Home electric bills by region and cleaner supply in the Mid-Atlantic, shown as that check's results | page data, by `gridsim/regional_bills.py` |
| U.S. Army Corps of Engineers, [Dataquery](https://www.nwd-wc.usace.army.mil/dd/common/dataquery/www/), hourly power at four dams | 2001 to 2026 | U.S. public domain | What the lower Snake River dams make, by month and in cold spells | `snake_dams.csv` (`etl/x5_snake_hourly.py`) |
| EIA [state electricity data](https://www.eia.gov/electricity/data/state/) (monthly) and [EIA-930](https://www.eia.gov/electricity/gridmonitor/) (hourly) | January 2024 | U.S. public domain | Northwest hydropower and imports in a dry, cold January | `snake_dams.csv` |
| E3: [lower Snake River dams study for Bonneville](https://www.ethree.com/wp-content/uploads/2022/07/e3-bpa-lower-snake-river-dams-power-replacement-study.pdf), July 2022, and [Northwest resource adequacy study](https://www.ethree.com/wp-content/uploads/2026/04/E3-NW-RA-Final-Report_040826.pdf), April 2026 | 2022 and 2026 | Public reports; facts only | The dams' dependable power, firm imports, and a dry week's hydropower | `gridsim/dams.py` |
| [EIA Form 860M archive](https://www.eia.gov/electricity/data/eia860m/), November lists of 2021 to 2024 beside November 2026 | 2021 to 2026 | U.S. public domain | How much of what is listed as planned opens one and two years later | `list_record.csv` (`etl/x4_list_record.py`) |
| Edison Electric Institute, transmission investment: 2019 and 2020 Financial Reviews and January 2026 chart; Berkeley Lab, Retail Electricity Price Trends, July 2026 | 2014 to 2024 | Public reports; facts only | How much grid work goes with new plants, for the line-worker limit | `gridsim/drivers.py`, `tests/grid_work.py` |
| An illustrative rail network (workshop sketch, version 3 draft; the rail session, December 29, 2026) | A draft | The project's own; estimated. Not yet in the repository | Lines, opening years, trains a day and stations for the power estimate | `rail_lines.csv`, `rail_stations.csv` |
| California High-Speed Rail Authority statewide alignment, and a Las Vegas route along Interstate 15 (both ArcGIS) | Read December 29, 2026 | Public maps | Where the rail lines run; elsewhere straight lines between stations | raw, by `etl/r1_rail_lines.py` |
| HIFLD transmission lines, as served by Esri | August 2025 | Public domain | The nearest lines to each rail supply point. The map doesn't show spare room | raw, by `etl/r1_rail_lines.py` |
| U.S. Forest Service, Wildfire Hazard Potential | 2023 | U.S. public domain | Which feeds cross high fire hazard, and so are priced as buried | `results/rail.json` |
| Federal Railroad Administration reviews of Dallas-Houston and Las Vegas high-speed rail; Siemens' energy report to California's Air Resources Board, 2023 | 2020 to 2023 | Public reports; facts only | Power used for each train-mile, and the busiest hour | `gridsim/rail.py` |
| Unit cost guides, 2025: Southern California Edison, PG&E, San Diego Gas & Electric; MISO transmission cost guide, MTEP26 | 2025 and 2026 | Public reports; facts only | Cost of a mile of line and of a connection station | `gridsim/rail.py` |
| ReEDS hydropower and pumped storage supply curves; Oak Ridge conduit hydropower assessment, 2022 | See `etl/x1_new_hydro.py` | Public | The hydro test on the Sources page | `new_hydro.csv` |

## The research tables

Each row in `data/research/` has its own link and date. Coordinates of planned lines are approximate. Two tables lean on trackers and press reports more than on primary filings: `offshore_wind_status.csv` and `data_centers_by_state.csv`.

| File | What it holds |
| --- | --- |
| `doe_202c_units.csv` | Plants under federal orders to stay open, with first and latest orders |
| `transmission_projects.csv` | 66 named lines, with stage, dates and size |
| `nuclear_events.csv` | Restarts, uprates, new reactors and closures |
| `offshore_wind_status.csv` | Each project, December 2026 |
| `data_centers_by_state.csv` | Demand now, and 2030 range |
| `industry_drivers.csv` | 234 rows on supply chains; rows with no value say what couldn't be found |
| `queues_by_region.csv`, `gas_turbine_supply.csv`, `curtailment_2025.csv`, `siting_restrictions_by_state.csv`, `state_clean_laws_changes.csv` | Connection waits, turbine output, wasted power, local bans, state law changes |

## Could not be used

- ReEDS's site-by-site connection costs, stored outside its public copy. Replaced by distance to the nearest line and a cost per mile (an assumption).
- Map layers that ask for a login. They were left alone.
- Nothing else that was needed. The first version lacked the permitting law's signed text; version 0.2 follows it as the project's regional design read it.
