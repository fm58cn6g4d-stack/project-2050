# Model card: grid simulator

**Purpose.** Show Espen how the plan's power policies work, together and apart, on a realistic U.S. grid from 2026 to 2050. **Not for** booking money, replacing the project's energy model, engineering a real line, or predicting any one plant's fate.

## How it works

1. **Places.** 55 zones: ReEDS's published 54-zone set, with Virginia split so Northern Virginia's data centers are visible, and New York City moved out of upstate. Why this set: it is the finest that keeps the transfer limits as published and still solves in minutes. Congestion inside a zone isn't seen.
2. **Time.** Each year is eight real days, weighted to a full year, plus four two-day stress events: Winter Storm Uri, Winter Storm Elliott, the least windy and sunny winter pair of days from 2016 to 2023, and each grid's summer peak. Three-hour steps. Years run one by one to 2035, then 2037, 2040, 2043, 2046, 2050.
3. **Each year, in order.** Plants and lines already under way open. The model then builds and runs the system at least cost for that year, within the limits below. It doesn't see the future, except that gas plant owners count the announced rise in the carbon price. Then each coal owner decides, and new lines start.
4. **Coal, unit by unit.** An owner closes a unit after two years of losses bigger than it will bear: none for merchants, $30 a kilowatt for investor-owned utilities, $40 for public power, $10 with the plan's refinancing. No unit closes by choice while federal hold orders last (to January 2029), or where the region would run short. Newer units may switch to gas or add carbon capture if that pays.
5. **Lines, one by one.** 66 announced lines, plus new ones the model starts where the price gap pays for them. Each goes through planning, cost sharing, permits, equipment, construction and switch-on. The 2026 permitting law shortens stages and makes fewer lines stall, as far as agency staff allow (the project's own staffing arithmetic).
6. **Enough plants, PJM's way.** In the Mid-Atlantic, each kind of plant counts at the share PJM gives it (75% for large gas plants, 57% for four-hour batteries, 7% for solar in 2029), and the total must cover PJM's requirement. A shortage is allowed at the auction's price: $338 a megawatt-day in 2029, $594 after. That payment goes to every plant there, including coal, and old gas units stay open while it is above about $190. No other region has this rule.
7. **Shared limits.** Crews, transformers and switchgear, gas turbines, and the wind industry are national. Grid connections are regional; a closed plant's connection can be reused.
8. **Policies.** 19 switches in `gridsim/policy.py`, each with its decision or provision number. With all plan policies off, the settings are exactly today's law.
9. **The clean electricity standard.** Tradable, with a $40 buy-out. Capture below 90% earns nothing.
10. **Solver.** HiGHS, open source. Linear programs of about 60,000 variables a year, solved to a corner solution, each run starting from its parent's solution so that small differences between runs mean something. The page's design mode solves a smaller version in the browser with the same solver; `tests/test_web.py` checks they agree.

## Sources and tools held out of the main runs

`gridsim/extras.py` adds things to the finished plan run from the outside, one at a time, so the 223 main runs and their fingerprint don't change. With nothing added it reproduces the plan exactly. It covers more rooftop solar with home batteries, car charging that moves and cars that feed power back, better use of today's lines, solar and batteries sharing a gas plant's grid connection, new hydro and pumped storage (`data/new_hydro.csv`, from ReEDS's public supply curves), cheaper geothermal, cheaper small reactors, and states lifting reactor limits. Most amounts and dates are assumptions, stated in `EX` and on the page. Hydro, rooftop, cars and line tools are added on a fixed schedule whether or not they pay. The model chooses the rest on cost. Not tested: savings on local wires, and rated credit for flexible cars in PJM's own test.

The same file reads what a steady clean source would be worth in each region: energy, storm hours and clean credits, less its place in the connection queue. That stands in for fusion, wave power and clean fuels, which have no cost record to model.

## What the simulator can't show

- A dry year for hydro. Water follows 2025's months, scaled to a normal year.

- Voltage, stability, or what happens in seconds after a fault. The lights "staying on" means supply meets demand.
- Congestion inside a zone. Reported waste of wind and solar in Texas, the Plains and California is folded into output, not shown as waste.
- Contracts. Take-or-pay coal and pipeline contracts explain most of the regional misses in 2025.
- Plant crews, spare parts and fuel piles for coal units that hardly run. It lets a unit stand by for years and still start in a storm.
- Household bills by income, the dividend, the border charge and industry's side of the carbon price. Those are in the project's energy and household models.
- Alaska, Hawaii, Puerto Rico and the territories, hour by hour.
- Full power costs. It adds up fuel, upkeep and payments on what is built after 2025, not older plants and wires.

## Main results, version 0.4.0

| | 2026 | 2030 | 2035 | 2040 | 2050 |
| --- | --: | --: | --: | --: | --: |
| Today's law: clean share | 43% | 49% | 57% | 64% | 66% |
| Today's law: power plant CO2, Mt | 1,503 | 1,485 | 1,286 | 1,112 | 1,036 |
| Today's law: coal open, GW | 164 | 139 | 111 | 99 | 94 |
| Adopted plan: clean share | 43% | 49% | 66% | 87% | 95% |
| Adopted plan: power plant CO2, Mt | 1,503 | 1,490 | 722 | 290 | 132 |
| Adopted plan: coal open, GW | 164 | 139 | 95 | 0 | 0 |
| Plan without the December 23 decisions: clean share | 43% | 49% | 65% | 86% | 95% |

These are this model's own answers, not results of record. The plan now includes the four December 23 grid decisions (`DEC-2026-12-23-01` to `-04`). Texas is assumed to accept the offer. The permit-damages limit (`-05`) changes money, not the grid, so its switch does nothing here.

The Mid-Atlantic, GW short on PJM's test:

| | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Today's law | 3.6 | 4.9 | 0 | 0 | 0 | 0 | 0 |
| Adopted plan | 3.6 | 5.0 | 1.3 | 0 | 0 | 0 | 0 |
| Plan, no new gas before 2035 beyond plants announced | 3.6 | 6.4 | 3.0 | 0 | 2.7 | 1.9 | 0 |
| Plan, demand as PJM forecasts | 3.6 | 9.9 | 6.9 | 2.2 | 0 | 0 | 0 |
| The same, no new gas before 2035 beyond plants announced | 3.6 | 10.6 | 9.1 | 7.0 | 8.6 | 10.4 | 6.1 |

PJM's own study (October 2026) has 2.7 GW short in 2029, 11.6 in 2030, 14.1 in 2031, 16.9 in 2032, 18.6 in 2033 and 28.6 in 2035.

## Known weak points

- **How fast regions can connect plants** is the assumption that matters most. Growth of 6.4% a year is the 2005-2025 record; the permitting law's extra, up to 4 points in regions with a grid operator, is a judgment. Started from 2015, the same rule gives 50 GW a year nationally for 2023-25 against 44 in fact, and misses region by region: it allows Texas 6 where 10 opened. In 2015 the known trend was only 2.0%.
- **Small Mid-Atlantic gaps aren't stable.** Gaps of 2 to 3 GW after 2030 moved between versions 0.3 and 0.4, when only the siting of wind and reactors changed. With PJM's demand, the plan was 2.2 GW short in 2035 in version 0.3 and isn't in 0.4; with no new gas on the project's demand, a gap returned in 2033-34 that wasn't there before.
- **The Mid-Atlantic after 2031 may be too hopeful.** PJM's study has rated supply nearly flat; here a shortage pays owners to build, and they do. PJM's ratings for later years assume a different mix of plants than the plan's. Its emergency purchase (about 6.8 GW by June 2032, not cleared by federal regulators) isn't included. Half of a new line's size counts toward the requirement, an assumption.
- **Where wind and reactors go.** Until version 0.4 nothing stopped a state with no wind farms from building 3 GW a year, or put reactors only where state law allows them. Now each zone's yearly land wind starts from its own best year (or 200 MW) and grows 17% a year, the upper quarter of what zones that built wind have done; tested at 11% and 25%. Ten zones get no new reactors because of state law (`data/nuclear_sites.csv`), and any other zone at most 1 GW a year. State laws are held as they stand; several states are weighing changes. The wind limit is still generous over 25 years: the plan has 41 GW in Tennessee and 40 in Louisiana by 2050, where there is almost none today.
- **Data centers turning down.** The rule allows a site to be turned down by all the use it hasn't matched. The model assumes half of new use, from 2030, for sites connecting after the act.
- **A Mid-Atlantic storm depends on the neighbors.** With 2022's plant failures and imports held to 3.5 GW, the region is short in the storm repeat. With all the help the lines allow, it isn't. By 2040 the gap in that repeat is larger under the plan (25 GW) than under today's law (15 GW), where the plan's peak is 56 GW higher and its coal is closed.
- **The year-by-year view.** Real developers look ahead. The model tends to build a little late and to hold on to old plants.
- **Existing wind, solar and batteries** are replaced in place at the end of their lives, at full cost.
- **The 2025 test and the forward years differ.** The test adds plant start-up limits, coal that runs whatever the price, and running reserve. The forward years leave them out so that hundreds of runs can finish; at 2025 gas prices the forward model makes 755 TWh of coal power against 739 recorded.
- **Pairs of policies.** 53 pairs were run, and 20 sets of three among the policies that overlap most. The rest involve a policy that changes little alone. A mix that wasn't run is estimated. Twelve random mixes that played no part in building the estimate were run in full to test it: its 2035 clean share was within 0.3 points in the middle case and 0.6 at worst, and up to 2.0 points off in another year. Twelve earlier mixes were used to choose the sets of three, so they aren't counted. Run a mix in full before relying on it.
- **Lines** are drawn as point-to-point links with typical lengths and dates. The stall draw is fixed, so runs can be compared, but any one modeled line is an illustration.
- **State prices and the federal carbon price.** The higher applies. The law's crediting rule isn't written yet in that detail.

## Tests

Results, including the failures, are in `data/results/` and on the page under "How sure". Two independent reviews of version 0.1 found 12 model errors and 19 policy mismatches; all were fixed or are stated (`data/results/review.json`). In short: 2025 national output by fuel is within 5% for every major fuel, CO2 within 1%; five regional fuel totals miss the 15% mark, each with a reason.

## Version

0.5.0, December 24, 2026. All runs redone, because the clean standard and state standards were charged on all the power the grid carries instead of on sales, which are 7.9% lower. That had made the standard's payments more than twice too high, and the plan too clean after 2040. Also added: a page on every power source and tool, ten runs of sources the plan holds low or leaves out, and what a new clean source would have to cost.

0.4.0, December 24, 2026. All 223 runs redone. Changes: wind on land grows from each zone's own record; no new reactors where state law blocks them, and a yearly limit elsewhere; pairs run to 2050; sets of three policies in the quick estimate; two tests of faster connections together with data center turn-down. National clean shares moved by half a point at most.

0.3.1, December 24, 2026. The runs are the same as 0.3.0. Changes: a shortage in a storm week is now shared over hours and zones, so its worst hour is well defined (energy short is unchanged; worst hours fell, for example from 26 to 24 GW in the Mid-Atlantic's 2040 storm); a finding that put a 2050 shortage in Texas was wrong, it is in New York and New England; the 70% and 90% clean standard test, dropped by mistake from 0.3.0, is back; a page that compares any two runs; a test of every region without its neighbors (`gridsim/alone.py`).

0.3.0, December 24, 2026. Changes from 0.2.0: PJM's own test of whether it has enough plants, with its ratings, requirement and prices; the December 23 decisions moved from tests into the plan; data center turn-down only for sites connecting after the act; tests with PJM's demand forecast and with no new gas; a page on the Mid-Atlantic shortage.

0.2.0, December 23, 2026. Changes from 0.1.0: connection growth from the 2005-2025 record (6.4% a year, was an assumed 5%); the permitting law's connection rules only where its signed text applies them; long storage starts storm weeks full; tests of the December 23 choices and of faster connections; a region-by-region comparison with the regional design. Built from public data and the project's files; the regional design is main `6fe58e7` or later.
