# Grid simulator: model card

Role: the model card of `MOD-grid`, which shows how the plan's power policies work, together and apart, on a realistic U.S. grid from 2026 to 2050. It serves Espen's planning. Status: **exploratory** (a planning aid; not reviewed for release). It books nothing: no budget figure, result of record or dossier number comes from it, and the energy model (`MOD-energy`) stays the source for those. Owner: the Project 2050 lead session (Claude Code), through GitHub issues on this repository. Version: 0.5.1, see [`CHANGELOG.md`](CHANGELOG.md). Every output is analysis of the evidence, not an official score or a benefit determination.

License: the code is Apache 2.0, this card and the model's other writing are CC BY 4.0, and its parameter and data files are CC0 (see [`LICENSES.md`](../../../LICENSES.md); `DEC-2026-11-25-33`), except data from others, which keeps the terms listed in [`DATA-REGISTER.md`](DATA-REGISTER.md). The page includes the HiGHS solver (`web/highs.js`, `web/highs.wasm`, version 1.16.1), under the MIT license in `web/highs.LICENSE.txt`.

## What it answers

- When a power policy is added, dropped, moved or made stronger, what happens on the grid, where, and why: 2026 to 2050, in 55 zones of the lower 48 states.
- How two or more policies overlap or help each other.
- Which coal units close and which lines open, when, and what holds each region back.
- Whether the Mid-Atlantic meets its grid operator's own test of having enough plants, and whether past storms would leave any region short.
- What more of a source would do, and what a new clean source would have to cost to be worth building.

## What it is for, beside the energy model

Espen set the split on December 25, 2026: this simulator tries different sets of assumptions to see what outcomes they give, while `MOD-energy` holds one baseline judged reasonably well supported, with ranges, for booking. So a result here isn't a competing forecast, and the two needn't agree. The page's Assumptions tab runs eleven whole sets of assumptions and moves each main one alone.

## What it cannot answer

- A dry year for hydro. Water follows 2025's months, scaled to a normal year.
- Voltage, stability, or what happens in seconds after a fault. The lights "staying on" means supply meets demand.
- Congestion inside a zone. Reported waste of wind and solar in Texas, the Plains and California is folded into output, not shown as waste.
- Contracts. Take-or-pay coal and pipeline contracts explain most of the regional misses in 2025.
- Plant crews, spare parts and fuel piles for coal units that hardly run. It lets a unit stand by for years and still start in a storm.
- Household bills by income, the dividend, the border charge and industry's side of the carbon price. Those are in the project's energy and household models.
- Alaska, Hawaii, Puerto Rico and the territories, hour by hour.
- Full power costs. It adds up fuel, upkeep and payments on what is built after 2025, not older plants and wires.
- It is not for booking money, replacing the energy model, engineering a real line, or predicting any one plant's fate. It never produces an official score or an individual benefit determination.

## Evidence map

Every number the model assumes is a row of [`data/assumptions.csv`](data/assumptions.csv), tagged sourced, project or assumption, with its basis and most with a tested range. Every outside source, with its date, terms and use, is in [`DATA-REGISTER.md`](DATA-REGISTER.md). Policy dates and strengths come from the adopted provisions, named beside each switch in `gridsim/policy.py`. The file isn't yet on the project's parameter schema.

## Mechanisms and their research basis

1. **Places.** 55 zones: ReEDS's published 54-zone set, with Virginia split so Northern Virginia's data centers are visible, and New York City moved out of upstate. Why this set: it is the finest that keeps the transfer limits as published and still solves in minutes. Congestion inside a zone isn't seen.
2. **Time.** Each year is eight real days, weighted to a full year, plus four two-day stress events: Winter Storm Uri, Winter Storm Elliott, the least windy and sunny winter pair of days from 2016 to 2023, and each grid's summer peak. Three-hour steps. Years run one by one to 2035, then 2037, 2040, 2043, 2046, 2050.
3. **Each year, in order.** Plants and lines already under way open. The model then builds and runs the system at least cost for that year, within the limits below. From 2029, when the plan's laws exist, builders count the scheduled carbon price over the next ten years, and coal owners over the next five. Otherwise it doesn't see the future. Then each coal owner decides, new lines start, and factories, crews, households and data centers respond to the year's prices (mechanism 7).
4. **Coal, unit by unit.** Each owner has yearly odds of deciding to close a unit. They rise with the unit's losses over its last two decisions, its age and a merchant owner, and are higher for units under 300 MW. A utility unit that is 45 years old and breaks even closes at about 3% a year. The odds are fitted to closings in 2017-2025 (`tests/test_coal_history.py`). Fitted only to closings through 2021, the rule gives 26 GW for 2022-2025, where 29 GW closed; without losses in it, it gives 33. Refinanced debt makes the same loss count for more. A scheduled carbon price or closing date is a known loss: under those, an owner gives notice once losses pass what it will bear two decisions in a row (none for merchants, $30 a kilowatt for investor-owned utilities, $40 for public power, $10 with the plan's refinancing), in the year a utility files its resource plan, every three years. No yearly limit applies to either. Upkeep spending tapers over the last five years before a known date. A closing unit may switch to burning gas, at EPA's cost for its size and distance to a pipeline, if that is the cheapest way to supply the area. No unit closes by choice while federal hold orders last (to January 2029), or where power is short.
5. **Lines, one by one.** 66 announced lines, plus new ones the model starts where the price gap pays for them. Each goes through planning, cost sharing, permits, equipment, construction and switch-on. The 2026 permitting law shortens stages and makes fewer lines stall, as far as agency staff allow (the project's own staffing arithmetic).
6. **Enough plants, PJM's way.** In the Mid-Atlantic, each kind of plant counts at the share PJM gives it (75% for large gas plants, 57% for four-hour batteries, 7% for solar in 2029), and the total must cover PJM's requirement. A shortage is allowed at the auction's price: $338 a megawatt-day in 2029, $594 after. That payment goes to every plant there, including coal, and old gas units stay open while it is above about $190. No other region has this rule.
7. **What can be built.** Fourteen supply chains (`gridsim/industry.py`, `data/industries.csv`): building crews, line crews, transformers and switchgear, gas turbines, factories for wind, solar and batteries, five young technologies, each area's wind and solar developers, and each region's connection studies. Each can deliver a normal amount a year, and a limited amount more at rising prices. When one more unit a year is worth more than the capacity to make it costs, the chain expands, and the new capacity opens after its lead time. When it sits idle, it shrinks. The formula is growth = response x ln(q), where q is what makers expect to earn on one more unit, over the years of orders they can count on, divided by what the capacity costs. Factory credits, public training, pooled equipment orders and laws that make demand last all raise q. Makers don't plan for more than 1.5 times today's orders. The response is fitted to each industry's own record (`tests/test_industry.py`); one value for all doesn't fit.
   **Connections:** what opens is the average of agreements signed two to five years before, times the 65% that get built, or up to 78% if someone pays the grid upgrade bills that make projects quit. The waiting pile is a fixed stock: the permitting law clears it over about four years where its rules apply, and then study capacity sets the pace.
   **Demand:** power use falls 0.3% for each 1% rise in the price of power, over some years. New data centers move toward cheaper areas and away from those that make them wait. Rooftop solar follows its price after credits and the value of power, so the plan's household credit now adds panels.
   **Costs:** each doubling of cumulative output cuts a technology's cost by a set share. Reactors, geothermal, long storage, capture and offshore wind get cheaper only as they are built.
   **Old gas and oil plants** stay while they earn their upkeep and close, oldest first, when they don't.
8. **Policies.** 19 switches in `gridsim/policy.py`, each with its decision or provision number. With all plan policies off, the settings are exactly today's law.
9. **The clean electricity standard.** A share of power sold, which was 92.1% of the power the grid carried in 2025. Tradable, with a $40 buy-out. Capture below 90% earns nothing.
10. **Solver.** HiGHS, open source. Linear programs of about 60,000 variables a year, solved to a corner solution, each run starting from its parent's solution so that small differences between runs mean something. The page's design mode solves a smaller version in the browser with the same solver; `tests/test_web.py` checks they agree.

### What is still set in advance, and why

| Given | Why |
| --- | --- |
| Weather, water, and state and federal laws outside the plan | Outside the power system |
| Gas price path (federal forecast; moves with power plants' own gas use) | Set mostly by other users and exports; low and high cases run |
| Interest rates | Set by the wider economy; low and high cases run |
| Growth in all demand but prices' effect on it; electric cars and heat pumps, policy by policy | From `MOD-energy`; low and high cases run |
| National growth in data centers | No study of how it responds to power prices was found; low, high and price-sensitive cases run |
| Most new reactors (1 GW), gas plants (6 GW), batteries (15 GW), long storage (3 GW) and capture plants (4 GW) one zone adds a year | Guards against absurd answers in one place. In the finished plan the reactor and battery ones are reached in one zone, in some years; with cheap clean plants the reactor one is reached in up to 12 zones. Runs with it halved and doubled show what it does |
| Which lines stall for want of a permit or cost sharing | A fixed draw, made less likely by the permitting law |

### Sources and tools held out of the main runs

`gridsim/extras.py` adds things to the finished plan run from the outside, one at a time, so the main runs and their fingerprint don't change. With nothing added it reproduces the plan exactly. It covers more rooftop solar with home batteries, car charging that moves and cars that feed power back, better use of today's lines, solar and batteries sharing a gas plant's grid connection, new hydro and pumped storage (`data/new_hydro.csv`, from ReEDS's public supply curves), cheaper geothermal, cheaper small reactors, and states lifting reactor limits. Most amounts and dates are assumptions, stated in `EX` and on the page. Hydro, rooftop, cars and line tools are added on a fixed schedule whether or not they pay. The model chooses the rest on cost. Not tested: savings on local wires, and rated credit for flexible cars in PJM's own test.

The same file reads what a steady clean source would be worth in each region: energy, storm hours and clean credits, less its place in the connection queue. That stands in for fusion, wave power and clean fuels, which have no cost record to model.

### Results borrowed from the regional check

The page's Bills tab, and one table on its Shortages tab, show results of the project's regional check (`dossiers/clean-power/regional/bills.md`), copied by `gridsim/regional_bills.py` and labeled as that check's. It takes its national totals from `MOD-energy`, so it isn't a second opinion on them.

## Main results, version 0.5.0

| | 2026 | 2030 | 2035 | 2040 | 2050 |
| --- | --: | --: | --: | --: | --: |
| Today's law: clean share | 43% | 49% | 57% | 64% | 66% |
| Today's law: power plant CO2, Mt | 1,503 | 1,485 | 1,286 | 1,116 | 1,048 |
| Today's law: coal open, GW | 164 | 139 | 111 | 99 | 96 |
| Adopted plan: clean share | 43% | 49% | 66% | 87% | 93% |
| Adopted plan: power plant CO2, Mt | 1,503 | 1,490 | 723 | 289 | 176 |
| Adopted plan: coal open, GW | 164 | 139 | 95 | 0 | 0 |
| Plan without the December 23 decisions: clean share | 43% | 49% | 65% | 86% | 93% |

These are this model's own answers, not results of record. The plan now includes the four December 23 grid decisions (`DEC-2026-12-23-01` to `-04`). Texas is assumed to accept the offer. The permit-damages limit (`-05`) changes money, not the grid, so its switch does nothing here.

The Mid-Atlantic, GW short on PJM's test:

| | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Today's law | 3.6 | 4.9 | 0 | 0 | 0 | 0 | 0 |
| Adopted plan | 3.6 | 5.0 | 1.3 | 0 | 0 | 0 | 0 |
| Plan, no new gas before 2035 beyond plants announced | 3.6 | 6.4 | 3.0 | 0 | 2.7 | 1.9 | 0 |
| Plan, demand as PJM forecasts | 3.6 | 9.9 | 6.9 | 2.2 | 0 | 0 | 0 |
| The same, no new gas before 2035 beyond plants announced | 3.6 | 10.6 | 9.1 | 7.0 | 8.4 | 10.2 | 5.9 |

Payments under the clean standard: about $95 billion over 2031-39 in 2025 dollars, none from 2043. The standard counts sales, so it's met in full by 2043 with the grid 91% clean.

What one added source or tool does to the plan's clean share, in points:

| | 2035 | 2040 | 2050 |
| --- | --: | --: | --: |
| Solar and batteries sharing gas plants' grid connections | +5.1 | +1.5 | +0.2 |
| Better use of today's lines | +0.9 | +0.9 | +0.2 |
| Twice the new rooftop solar, with home batteries | +0.8 | +0.5 | 0 |
| Car charging that moves, cars that feed power back | +0.5 | +0.3 | +0.3 |
| Cheaper geothermal | +0.5 | +0.4 | +0.2 |
| New hydro and pumped storage | +0.4 | +0.1 | 0 |
| Cheaper small reactors | +0.3 | +1.2 | +2.2 |
| States lift reactor limits | 0 | 0 | 0 |
| All but the last | +7.1 | +2.2 | +2.3 |

Compared with `MOD-energy` 0.4.0 (the decided set in `models/tools/energy/results.md`, on main at `b15b958`; both models include the 2026 permitting law and charge the standard on power sold): the plan's 2035 clean share is 74% there and 66% here, and 95% against 87% in 2040. Its case with plants built slowly has 65% and 87%. Its payments under the standard are $15 billion over FY2030-39 in each year's dollars, from nothing built fast to $172 billion built slowly; the $95 billion here is in 2025 dollars and calendar years.

PJM's own study (October 2026) has 2.7 GW short in 2029, 11.6 in 2030, 14.1 in 2031, 16.9 in 2032, 18.6 in 2033 and 28.6 in 2035.

## Limits

- **How fast regions can connect plants** is the assumption that matters most. Growth of 6.4% a year is the 2005-2025 record; the permitting law's extra, up to 4 points in regions with a grid operator, is a judgment. Started from 2015, the same rule gives 50 GW a year nationally for 2023-25 against 44 in fact, and misses region by region: it allows Texas 6 where 10 opened. In 2015 the known trend was only 2.0%.
- **Small Mid-Atlantic gaps aren't stable.** Gaps of 2 to 3 GW after 2030 moved between versions 0.3 and 0.4, when only the siting of wind and reactors changed. With PJM's demand, the plan was 2.2 GW short in 2035 in version 0.3 and isn't in 0.4; with no new gas on the project's demand, a gap returned in 2033-34 that wasn't there before.
- **The Mid-Atlantic after 2031 may be too hopeful.** PJM's study has rated supply nearly flat; here a shortage pays owners to build, and they do. PJM's ratings for later years assume a different mix of plants than the plan's. Its emergency purchase (about 6.8 GW by June 2032, not cleared by federal regulators) isn't included. Half of a new line's size counts toward the requirement, an assumption.
- **Where wind and reactors go.** Until version 0.4 nothing stopped a state with no wind farms from building 3 GW a year, or put reactors only where state law allows them. Now each zone's yearly land wind starts from its own best year (or 200 MW) and grows 17% a year, the upper quarter of what zones that built wind have done; tested at 11% and 25%. Ten zones get no new reactors because of state law (`data/nuclear_sites.csv`), and any other zone at most 1 GW a year. State laws are held as they stand; several states are weighing changes. The wind limit is still generous over 25 years: the plan has 38 GW in Tennessee and 41 in Louisiana by 2050, where there is almost none today.
- **Data centers turning down.** The rule allows a site to be turned down by all the use it hasn't matched. The model assumes half of new use, from 2030, for sites connecting after the act.
- **A Mid-Atlantic storm depends on the neighbors.** With 2022's plant failures and imports held to 3.5 GW, the region is short in the storm repeat. With all the help the lines allow, it isn't. By 2040 the gap in that repeat is larger under the plan (25 GW) than under today's law (15 GW), where the plan's peak is 56 GW higher and its coal is closed.
- **The year-by-year view.** Real developers look ahead. The model tends to build a little late and to hold on to old plants.
- **Existing wind, solar and batteries** are replaced in place at the end of their lives, at full cost.
- **The 2025 test and the forward years differ.** The test adds plant start-up limits, coal that runs whatever the price, and running reserve. The forward years leave them out so that hundreds of runs can finish; at 2025 gas prices the forward model makes 755 TWh of coal power against 739 recorded.
- **Pairs of policies.** 53 pairs were run, and 20 sets of three among the policies that overlap most. The rest involve a policy that changes little alone. A mix that wasn't run is estimated. Twelve random mixes that played no part in building the estimate were run in full to test it: its 2035 clean share was within 0.3 points in the middle case and 0.6 at worst, and up to 1.9 points off in another year. Twelve earlier mixes were used to choose the sets of three, so they aren't counted. Run a mix in full before relying on it.
- **Lines** are drawn as point-to-point links with typical lengths and dates. The stall draw is fixed, so runs can be compared, but any one modeled line is an illustration.
- **State prices and the federal carbon price.** The higher applies. The law's crediting rule isn't written yet in that detail.

## Validation

Results, including the failures, are in `data/results/` and on the page under "How sure". Two independent reviews of version 0.1 found 12 model errors and 19 policy mismatches; all were fixed or are stated (`data/results/review.json`). In short: 2025 national output by fuel is within 5% for every major fuel, CO2 within 1%; five regional fuel totals miss the 15% mark, each with a reason.

## Known issues

- When a data center's connection is delayed in a place covered by the data center rule, the model still counts it as able to turn down. None of the 233 saved runs has both in one zone, and `tests/test_logic.py` fails if one ever does. The equation will be fixed in the next version, because that means redoing every run.
- The full model can't run in the project's automatic checks: it needs about 20 GB of public downloads and solver packages. Only `tests/test_files.py` runs there. The rest are run by hand before each version, and their results are committed in `data/results/`.
- Parameters aren't on the project's schema, and there is no results file with the project's header or run log yet.
- The runs use car, truck and heat pump demand from the energy model before its December 24 changes (#774, #784). Against version 0.4.0, none of the three is off by more than 4.8 TWh in any year.
- The 2025 share of power sold (92.1%) is held to 2050.
- The release review hasn't been done.

## How to run

See [`README.md`](README.md), "Run it". From a fresh clone, without downloads:

```bash
python3 models/tools/grid/tests/test_files.py
```

## Run log

None in `models/runs.csv`: no figure from this model is quoted in a dossier or booking. Each run file carries a fingerprint of the code and data that made it.
