# Grid simulator: model card

Role: the model card of `MOD-grid`, which shows how the plan's power policies work, together and apart, on a realistic U.S. grid from 2026 to 2050. It serves Espen's planning. Status: **exploratory** (a planning aid; not reviewed for release). It books nothing: no budget figure, result of record or dossier number comes from it, and the energy model (`MOD-energy`) stays the source for those. Owner: the Project 2050 lead session (Claude Code), through GitHub issues on this repository. Version: 0.6.1, see [`CHANGELOG.md`](CHANGELOG.md). Every output is analysis of the evidence, not an official score or a benefit determination.

License: the code is Apache 2.0, this card and the model's other writing are CC BY 4.0, and its parameter and data files are CC0 (see [`LICENSES.md`](../../../LICENSES.md); `DEC-2026-11-25-33`), except data from others, which keeps the terms listed in [`DATA-REGISTER.md`](DATA-REGISTER.md). The page includes the HiGHS solver (`web/highs.js`, `web/highs.wasm`, version 1.16.1), under the MIT license in `web/highs.LICENSE.txt`.

## What it answers

- When a power policy is added, dropped, moved or made stronger, what happens on the grid, where, and why: 2026 to 2050, in 55 zones of the lower 48 states.
- How two or more policies overlap or help each other.
- Which coal units close and which lines open, when, and what holds each region back.
- Whether the Mid-Atlantic meets its grid operator's own test of having enough plants, and whether past storms would leave any region short.
- What more of a source would do, and what a new clean source would have to cost to be worth building.

## What it is for, beside the energy model

Espen set the split on December 25, 2026: this simulator tries different sets of assumptions to see what outcomes they give, while `MOD-energy` holds one baseline judged reasonably well supported, with ranges, for booking. So a result here isn't a competing forecast, and the two needn't agree. The page's Assumptions tab runs eight whole sets of assumptions on both today's law and the plan, three more on the plan alone, and moves each main one alone.

## What it cannot answer

- A dry year for hydro, in the main runs. Water follows 2025's months, scaled to a normal year. `gridsim/dams.py` tests one dry, cold week in the Northwest.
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
3. **Each year, in order.** Plants and lines already under way open. The model then builds and runs the system at least cost for that year, within the limits below. From 2029, when the plan's laws exist, builders count the scheduled carbon price over the next ten years. Otherwise it doesn't see the future. Then each coal owner decides, new lines start, and factories, crews, households and data centers respond to the year's prices (mechanism 7).
4. **Coal, unit by unit.** Each owner has yearly odds of deciding to close a unit. They rise with the unit's losses over its last two decisions, its age and a merchant owner, and are higher for units under 300 MW. A utility unit that is 45 years old and breaks even closes at about 3% a year. The odds are fitted to closings in 2017-2025 (`tests/test_coal_history.py`). Fitted only to closings through 2021, the rule gives 26 GW for 2022-2025, where 29 GW closed; without losses in it, it gives 33. Refinanced debt makes the same loss count for more. As a check from outside the U.S. record, the same odds leave Britain 10 GW of the 17.5 GW of coal it had when its carbon price rose in 2015, where 8.5 GW was left in 2019, if owners lost about $50 a kilowatt a year (an estimate; 12 GW at half that loss, 9 at one and a half times). No yearly limit applies. One variation, `coal_early`, adds a second rule: under a scheduled carbon price or closing date, an owner gives notice once losses pass what it will bear two decisions in a row (none for merchants, $30 a kilowatt for investor-owned utilities, $40 for public power, $10 with the plan's refinancing). It has no U.S. record behind it, and would leave Britain none, so the main runs don't use it. **Refinancing loans** (`CLI-11.07`, `DEC-2026-12-28-03`): from 2029 a utility, co-op or public owner may take one when it files its resource plan. Treasury gives the unit a last closing date at a year-end from 2033 to 2039, oldest first, as level as possible across all closings. The owner accepts if the interest saved (about $10 a kilowatt in the first year, falling over 20) is worth more than what the unit would earn after that date. It may still close sooner. The date moves by up to two years where power is short, never past 2039. A unit that switches to gas keeps the loan only for the equipment it shuts (70% of what is owed, a judgment). Upkeep spending tapers over the last five years before a known date. A closing unit may switch to burning gas, at EPA's cost for its size and distance to a pipeline, if that is the cheapest way to supply the area. No unit closes by choice while federal hold orders last (to January 2029), or where power is short.
5. **Lines, one by one.** 66 announced lines, plus new ones the model starts where the price gap pays for them. Each goes through planning, cost sharing, permits, equipment, construction and switch-on. The 2026 permitting law shortens stages and makes fewer lines stall, as far as agency staff allow (the project's own staffing arithmetic).
6. **Enough plants, PJM's way.** In the Mid-Atlantic, each kind of plant counts at the share PJM gives it (75% for large gas plants, 57% for four-hour batteries, 7% for solar in 2029), and the total must cover PJM's requirement. A shortage is allowed at the auction's price: $338 a megawatt-day in 2029, $594 after. For 2026 to 2028 the price is what PJM's auctions really cleared at ($329, $333 and $325). That payment goes to every plant there, including coal, is on the region's power bills, and old gas units stay open while it is above about $190. No other region has this rule.
7. **What can be built.** Fourteen supply chains (`gridsim/industry.py`, `data/industries.csv`): building crews, line crews, transformers and switchgear, gas turbines, factories for wind, solar and batteries, five young technologies, each area's wind and solar developers, and each region's connection studies. Each can deliver a normal amount a year, and a limited amount more at rising prices. When one more unit a year is worth more than the capacity to make it costs, the chain expands, and the new capacity opens after its lead time. When it sits idle, it shrinks. The formula is growth = response x ln(q), where q is what makers expect to earn on one more unit, over the years of orders they can count on, divided by what the capacity costs. Factory credits, public training, pooled equipment orders and laws that make demand last all raise q. Makers don't plan for more than 1.5 times today's orders. The response is fitted to each industry's own record (`tests/test_industry.py`); one value for all doesn't fit.
   **Connections:** what opens is the average of agreements signed two to five years before, times the 65% that get built, or up to 78% if someone pays the grid upgrade bills that make projects quit. Those payments, and the short lines that tie new plants to the grid, are in each year's cost. The waiting pile is a fixed stock: the permitting law clears it over about four years where its rules apply, and then study capacity sets the pace.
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
| Most new reactors (1 GW), gas plants (6 GW), batteries (15 GW), long storage (3 GW) and capture plants (4 GW) one zone adds a year | Guards against absurd answers in one place. In the finished plan the gas one is reached in one zone in 2034 and the reactor one in one zone in 2046; with cheap clean plants the reactor one is reached in up to 16 zones. Runs with it halved and doubled show what it does |
| Which lines stall for want of a permit or cost sharing | A fixed draw, made less likely by the permitting law |

### Sources and tools held out of the main runs

`gridsim/extras.py` adds things to the finished plan run from the outside, one at a time, so the main runs and their fingerprint don't change. With nothing added it reproduces the plan exactly. It covers more rooftop solar with home batteries, car charging that moves and cars that feed power back, better use of today's lines, solar and batteries sharing a gas plant's grid connection, new hydro and pumped storage (`data/new_hydro.csv`, from ReEDS's public supply curves), cheaper geothermal, cheaper small reactors, and states lifting reactor limits. Most amounts and dates are assumptions, stated in `EX` and on the page. Hydro, rooftop, cars and line tools are added on a fixed schedule whether or not they pay. The model chooses the rest on cost. Not tested: savings on local wires, and rated credit for flexible cars in PJM's own test.

The same file reads what a steady clean source would be worth in each region: energy, storm hours and clean credits, less its place in the connection queue. That stands in for fusion, wave power and clean fuels, which have no cost record to model.

### Demand that follows where people live

People come from the project's county population model, [`models/tools/population`](../population/MODEL-CARD.md) (`MOD-population`, exploratory), added up by zone (`data/people_zone.csv`). These are separate runs, not the simulator's standard. Making them the standard is a choice still to be made.

The main runs have no population in them: homes, businesses and industry grow 0.4% a year everywhere, car charging is placed by each zone's power use, and heat pumps by power use and cold. `gridsim/people.py` replaces that from the outside, like the added sources, so the main runs and their fingerprint don't change. It uses the project's population model (`people.csv` and `grid_inputs.csv`, expected immigration; trend is the default). Zones are made of whole counties, so no county is split, and people add up exactly (`etl/p1_people.py`).

- **Moves with people:** homes, local businesses, car charging (people times miles driven per person by state) and heat pumps (people times cold). Use per person is the same across a state.
- **Stays:** data centers, industry, freight trucks, transit and rooftop panels.
- **National demand is held** at the main run's, year by year and after prices, so a difference shows only the effect of location.
- **`stations` and `danger` are tests, not goals.** `stations` asks whether people would choose to live elsewhere if they had access to train travel, on an early draft of an illustrative rail network (a workshop sketch, not an official plan). Power for those trains, and less driving near stations, aren't counted in these runs. `gridsim/rail.py` estimates the power apart: about 0.9 TWh in 2050 for the ten high-speed lines (0.5 to 1.4), and 1.1 in 2055 (0.6 to 1.8), too little to move a result (`data/results/rail.json`). Its second feeds and their costs are rough, from maps that don't show whether a line has room. Each moves 25% of the growth that could be steered; `stations_full` and `danger_full` move all of it. Both shares are invented, and 100% is an upper limit, not a forecast.
- **Fourteen runs:** the plan with cars and heat pumps placed with people but nobody moving; trend and the four tests, on the plan and on today's law; and three random shifts the size of `stations`, to show what chance alone does.

On trend, the plan is 74.8% clean in 2035 (74.2% in the main run) and costs 1.4% less in 2050. Florida uses 19% more power in 2050 and is 14 GW short, for 33 hours, in a week with the weather of the December 2022 storm; the main run isn't short there. The 25% tests change little: the clearest effect is 11 TWh (1.2%) less power use in the Southeast in 2050 with stations. At 100%, stations moves 44 TWh (5%) out of the Southeast in 2050. **That isn't a finding:** it depends on which lines the draft network counts as hourly. Adding Raleigh-Charlotte alone turns North Carolina's loss of 0.9 million people into a small gain, and Charlotte-Atlanta nearly halves South Carolina's loss. Danger takes 13 TWh (3%) from Florida and as much from Texas, and leaves Florida 12 GW short instead of 14. No test moves the plan's 2035 clean share by more than 0.2 point, or its 2050 cost by more than 1%. Results: `data/results/people_runs.json`, with its money in 2026 dollars.

**Does Florida's shortage rest on one source?** The population model takes state totals from UVA's projections. One more run (`gridsim/people_states.py`) takes them from two county projections instead, which puts about 2 million fewer people in Florida and 4 million more in California by 2050. Florida still uses 12% more power than in the main run and is 11 GW short in the same storm. The plan is 74.8% clean in 2035 either way, and its 2050 cost is within 0.5%. Results: `data/results/people_states.json`.

### Results borrowed from the regional check

The page's Bills tab, and one table on its Shortages tab, show results of the project's regional check (`dossiers/clean-power/regional/bills.md`), copied by `gridsim/regional_bills.py` and labeled as that check's. It takes its national totals from `MOD-energy`, so it isn't a second opinion on them.

## Main results, version 0.6.0

| | 2026 | 2030 | 2035 | 2040 | 2050 |
| --- | --: | --: | --: | --: | --: |
| Today's law: clean share | 43% | 48% | 57% | 63% | 67% |
| Today's law: power plant CO2, Mt | 1,506 | 1,510 | 1,292 | 1,107 | 949 |
| Today's law: coal open, GW | 164 | 141 | 118 | 95 | 65 |
| Adopted plan: clean share | 43% | 48% | 74% | 90% | 93% |
| Adopted plan: power plant CO2, Mt | 1,506 | 1,512 | 513 | 224 | 187 |
| Adopted plan: coal open, GW | 164 | 141 | 81 | 0 | 0 |
| Adopted plan: coal units switched to gas so far, GW | 0 | 1 | 1 | 25 | 25 |

These are this model's own answers, not results of record. The plan includes the four December 23 grid decisions (`DEC-2026-12-23-01` to `-04`), which move its clean share by 0.2 point at most in any year shown. Texas is assumed to accept the offer. The permit-damages limit (`-05`) changes money, not the grid, so its switch does nothing here.

Clean share under whole sets of assumptions:

| | Today's law, 2035 | Plan, 2035 | Today's law, 2040 | Plan, 2040 |
| --- | --: | --: | --: | --: |
| The usual assumptions | 57% | 74% | 63% | 90% |
| Industry answers fast | 59% | 79% | 65% | 91% |
| Industry answers slowly | 56% | 70% | 62% | 85% |
| High demand, cheap gas | 47% | 71% | 51% | 89% |
| Low demand, cheap gas | 53% | 76% | 56% | 89% |
| Cheap clean plants, dear gas, low interest, fast industry | 71% | 81% | 80% | 94% |
| High demand, everything dear, slow industry | 56% | 64% | 64% | 79% |
| Local areas resist wind and solar | 56% | 72% | 63% | 88% |
| People and firms answer prices strongly | 57% | 75% | 63% | 90% |
| Half again as much federal aid |  | 75% |  | 91% |
| Half as much federal aid |  | 74% |  | 89% |
| Investors doubt the laws will last |  | 73% |  | 89% |

The Mid-Atlantic, GW short on PJM's test:

| | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Today's law | 2.3 | 1.6 | 0 | 0 | 0 | 0 | 0 |
| Adopted plan | 2.2 | 1.4 | 0 | 0 | 0 | 0 | 0 |
| Plan, no new gas before 2035 beyond plants announced | 2.2 | 2.2 | 0 | 0 | 0 | 0 | 0 |
| Plan, demand as PJM forecasts | 2.2 | 6.7 | 1.5 | 0 | 0 | 0 | 0 |
| The same, no new gas before 2035 beyond plants announced | 2.2 | 7.0 | 4.4 | 0 | 0 | 0 | 0.2 |

Payments under the clean standard: about $11 billion over 2031-39 in 2025 dollars, all of it in 2031 and 2032. The range is wide: $2 billion if industry is fast, $67 billion if it is slow, $180 billion if demand, gas, plant costs and interest rates are all high as well. The standard counts sales, so 100% is met from 2040, with the grid 90% clean.

What one added source or tool does to the plan's clean share, in points, and to the cost of running and building in 2035:

| | 2035 | 2040 | 2050 | Cost in 2035, $ billion |
| --- | --: | --: | --: | --: |
| Solar and batteries sharing gas plants' grid connections | +1.8 | +0.5 | 0 | +28 |
| Better use of today's lines | +0.9 | +0.4 | 0 | +6 |
| Car charging that moves, cars that feed power back | 0 | 0 | −0.1 | −1 |
| Cheaper geothermal | +0.3 | +0.5 | +0.1 | +2 |
| Much more new rooftop solar, with home batteries | +0.2 | −0.2 | −0.4 | +10 |
| New hydro and pumped storage | 0 | +0.1 | −0.2 | +1 |
| Cheaper small reactors | +0.2 | +0.2 | +1.6 | 0 |
| States lift reactor limits | 0 | 0 | 0 | 0 |
| All but the last | +3.7 | +1.1 | +2.1 | +31 |

**Prices when industry is full.** When factories, crews or equipment are at their limit, the model charges every buyer the going price, not only the last one, for as long as the plant lasts. That is about $54 billion of the plan's $246 billion in 2035, and $16 of $179 billion under today's law. Plants already under way, announced lines and data centers keep the price they agreed. It is money paid to makers, not extra steel or labor, and long contracts would make it smaller. Compare costs between runs with that in mind.

Compared with `MOD-energy` 0.5.0 (the decided set, commit `7cfc52f`, merged in #798): the plan's 2035 clean share is 71% there and 74% here, and 94% against 90% in 2040. Coal open in 2035 is 99 GW there and 81 here; it hardly runs in either. Its payments under the standard are $42 billion over FY2030-39 in each year's dollars, with a range of $21 to $205 billion; the $11 billion here is in 2025 dollars and calendar years. Neither model was adjusted to match the other.

PJM's own study (October 2026) has 2.7 GW short in 2029, 11.6 in 2030, 14.1 in 2031, 16.9 in 2032, 18.6 in 2033 and 28.6 in 2035.

## Limits

- **The plan run goes beyond the records its growth rule was set from.** Each chain's response was set where q was about 1 to 3. In the plan run q for wind factories reaches 21, for wind developers 73 and for connection studies over 400. `gridsim/held.py` repeats the plan with growth held to what each chain has shown, and changes nothing else (`data/results/held.json`, money in 2026 dollars):

  | The plan | Clean, 2035 | Clean, 2040 | Clean, 2050 | New wind and solar, 2035, GW a year | Cost, 2050 |
  | --- | --: | --: | --: | --: | --: |
  | As published | 74.2% | 89.8% | 92.7% | 63 wind + 74 solar | $447B |
  | Wind factories held to the top of their record (q 3.2) | 74.4% | 89.8% | 92.7% | 62 + 83 | $447B |
  | Wind developers too (17% a year) | 73.4% | 89.0% | 92.7% | 41 + 100 | $467B |
  | Both at their usual record (27% and 11% a year) | 73.7% | 88.8% | 93.0% | 37 + 106 | $476B |
  | Wind, solar developers (43%), crews (24%) and transformers (22%) | 73.6% | 89.1% | 93.0% | 42 + 97 | $485B |
  | The same, and connection studies (20%) | 72.8% | 88.4% | 92.8% | 42 + 79 | $480B |

  Solar takes most of wind's place, so the clean share falls by 1.4 points at most in 2035. Building in 2035 falls from 138 GW a year to 122 once connection studies are held, below the plan's goal of 140. Battery and solar factories aren't held, lead times stay at their central values, and the records are single figures, not ranges. The slow set below changes more things at once and does more harm.

  **Early wind turbine orders, not in the plan** (`gridsim/orders.py`, `data/results/orders.json`). A test: orders at the end of 2029 and 2030 each bring 10 GW a year of new turbine factories. With every chain held as in the last row, they raise wind building from 32 to 44 GW a year in 2033. Wind developers and connections then fill up, solar falls by about as much, and the total stays near 134. The grid is 0.5 point cleaner in 2033 and 0.3 point less clean in 2035. With the slow set the gain is larger: 0.5 point in 2033, 1.0 in 2035 and 1.4 in 2037. What the orders would cost isn't counted.
- **How fast industry answers prices** is the assumption that matters most for the plan. With slow answers and long lead times everywhere, 2035 is 70% clean; with fast ones, 79%. The response is fitted to each industry's own past booms, and a rule fitted to wind predicts the other industries badly, so it is weakest for industries that haven't had a boom.
- **2030 is probably too low, because of how crews are hired.** In the main runs firms recruit only when crews are nearly full and scarce, and new workers take two years. So the plan's training adds nobody before 2031, and starting to pay for it earlier changes nothing. `gridsim/crews.py` gives the simulator the energy model's workforce path instead (`data/results/crews.json`, money in 2026 dollars): 7% more workers a year to 2029, 12% from 2030, whether or not firms feel a shortage. Every other chain is held to its record.

  | The plan | New wind and solar, 2030, GW a year | 2033 | 2035 | Clean, 2035 | Cost, 2050 |
  | --- | --: | --: | --: | --: | --: |
  | Firms hire only when short | 56 | 133 | 122 | 72.8% | $480B |
  | Steady growth, 7% then 12% | 81 | 130 | 122 | 72.6% | $461B |
  | Low end, 3% then 7% | 69 | 132 | 121 | 73.0% | $479B |

  So the plan's goal of 70 GW in 2030 depends on the workforce growing through the late 2020s. Raising growth to 12% in 2029 instead of 2030 changes nothing here, because factories and connections are full by then. With steady crews and no hold on factories, developers and studies (`plan~crews=free`), 2035 reaches 159 GW and 75.2%. The steady path assumes workers stay through 2028, when the model builds only 20 GW and crews are 57% used. That slump is partly an incomplete list of plants under way; a real one could send workers elsewhere.
- **What the permitting law does to connection studies is a guess, and it matters.** The plan run lets the law clear the waiting projects once. After that, studies grow as if there were no law. `gridsim/reform.py` tests a lasting effect, with every other chain held to its record (`data/results/reform.json`): the regions the law covers raise what they sign each year, for their size, to a share of what Texas or California signed in 2025.

  | What the law does | New wind and solar, 2033, GW a year | 2035 | Clean, 2035 | Clean, 2040 |
  | --- | --: | --: | --: | --: |
  | Clears the waiting projects only | 133 | 122 | 72.8% | 88.4% |
  | Also reaches half of Texas's rate in 7 years | 134 | 124 | 73.0% | 88.4% |
  | Also reaches Texas's rate in 4 years | 144 | 160 | 74.7% | 89.3% |
  | Also reaches California's rate in 3 years | 152 | 170 | 75.1% | 89.1% |
  | Clears only, and 43% of agreements get built, not 65% | 75 | 76 | 64.2% | 84.0% |
  | Texas's rate, and 43% get built | 76 | 102 | 65.3% | 88.4% |

  No case changes 2030 by more than 2 GW. The law asks for one decision point, a fixed fee and published connection points, close to a process approved for the Plains in March 2026, which a FERC commissioner said should give agreements in 9 to 10 months. No region has finished a cycle under it, and a June 2026 review found no evidence yet that reforms process requests faster. So these are what-ifs.
  **The share of agreements that get built matters more than how fast they are signed.** 65% fits what opened in 2023-2025 (the best fit is 69%). 43% is the share of all agreements signed in 2000-2022, so it is a warning and not the expected case. In the Mid-Atlantic, of 103 GW signed since 2020, 23 GW was running by March 2026, 45 was in progress, 8 was paused and 27 had withdrawn. The 43% rows also assume that paying for grid upgrades can't save a project.
- **The main runs have no limit on line workers, and the plan needs one tested.** `gridsim/drivers.py` and `gridsim/drivers_decided.py` add it, and combine it with how crews are hired, what the permitting law does and how many agreements get built: 96 combinations and 10 one-change tests, on the page's Building tab (`data/results/drivers.json`, money in 2026 dollars). Every other chain is held to its record. The middle case is the plan as decided on December 29, 2026: about 70,000 line workers above the trend by 2036, training from 2029, the law clearing the waiting projects once, and 65% of agreements built.

  | One change from the middle case | New wind and solar, 2030, GW a year | 2033 | 2035 | Clean, 2035 | Clean, 2040 |
  | --- | --: | --: | --: | --: | --: |
  | The middle case | 80 | 126 | 117 | 72.1% | 88.2% |
  | Line workers: 46,000 by 2036, the earlier goal | 63 | 121 | 115 | 72.1% | 88.2% |
  | Line workers: 16,000, about their best past pace | 28 | 83 | 95 | 64.0% | 82.4% |
  | Line workers: no limit | 81 | 130 | 122 | 72.6% | 88.3% |
  | Crews: firms hire only when short | 56 | 126 | 122 | 71.9% | 88.0% |
  | Crews: 7% a year, no added training | 80 | 126 | 117 | 72.1% | 88.2% |
  | The law had not passed | 80 | 110 | 111 | 71.6% | 87.8% |
  | The law also lifts studies to Texas's rate | 80 | 139 | 155 | 74.6% | 89.1% |
  | 43% of agreements get built | 54 | 75 | 100 | 65.4% | 84.2% |
  | New plants need twice the grid work | 61 | 120 | 121 | 72.1% | 88.2% |

  With the goal met, line workers are full only in 2030, or in 2030 to 2033 if plants need twice the grid work. After that, connections and wind factories hold building back, so 2035 stays below the goal of 140. `MOD-energy` 0.8.0, which counts line workers too, has 74, 112 and 135 GW. Training building crews beyond the 7% trend changes nothing here, because crews aren't what is full.
  **How much grid work a new plant brings is an estimate.** The middle reading moves half of today's $30 billion a year of transmission spending in step with the GW connected, $0.32 billion a GW; over the last ten years spending rose by about $0.25 billion for each added GW (`tests/grid_work.py`). That is a pattern, not proof of cause. If a plant needs only its own line and upgrades, the limit never binds. A new plant can reuse the connection of one that closed in its region, and then needs no grid work; each connection counts once. Long lines are assumed to get workers first, so when workers are short, the law's extra lines leave fewer for plants: with 16,000 or 46,000 more, 2030 is lower with the law than without it. Local lines and work across state borders aren't counted, and neither is the cost of training.
- **2028 is probably too low.** The main runs open 20 GW of wind and solar that year, by each listed plant's status. In EIA's November lists of 2021 to 2024, 1.15 GW of solar and 1.28 of wind opened for each GW listed two years ahead (`data/list_record.csv`). At that rate 2028 has 44 GW, and later years hardly change. The end of the tax credits could make 2028 differ from the record.
- **The four lower Snake River dams are still in the main runs.** Taking them out is a workshop scenario this simulator tested (Espen chose it for the Water 2050 workshop, December 30, 2026); no Project 2050 policy adopts it. The dates, two dams before August 2036 and two before August 2037, are a guess. `gridsim/dams.py` takes them out in a separate plan run and in one cold, dry January week on the grid the plan has in 2037 (`data/results/dams.json`, 2026 dollars, without tax credits).
  - *What they make when it is cold.* In the ten coldest five-day spells of 2016 to 2023, by the Army Corps' hourly record, they averaged 0.75 GW (0.57 to 1.53), and 0.67 in January 2024. The 2022 study for Bonneville counts 2.3 GW as dependable. The tests use both. The record shows how the dams were run, not the most they could have done in an emergency.
  - *What replaces them.* If the region's shortage is closed first, 1.2 GW of plants that run on demand by the record, or 2.6 GW by the study's figure, plus about 3 GW of solar (or 2 to 2.5 of wind) for the 7.1 TWh a year. Owning these costs about $370 to $510 million a year. With wind and 100-hour storage in place of gas or lines, replacing the dams costs $295 to $925 million a year, after closing the region's own gap the same way (which costs about $480 million a year more than with gas). Nobody has built that storage at this size.
  - *The region is short with the dams in place:* by up to 7 GW in that week if imports reach what they did in January 2024 (6.6 GW at most), 9.6 GW at the 3.75 GW of firm imports a 2026 regional study counts, and none if every line runs near full with spare power behind it.
  - *Limits.* One week at a time, with perfect foresight and cooperation; four states as four points, so nothing on local lines, voltage or reserves; the gas plants could burn hydrogen, which isn't priced; one weather record of eight winters.
- **Connections** follow signed agreements, but how fast the waiting pile clears under the permitting law (four years, tested at three to seven) is a judgment. One range test gives a result we can't explain: if a larger share of agreements gets built, the plan's 2035 clean share falls by half a point.
- **Small differences between runs mean little.** The model decides one year at a time, so a small change early can shift what gets built later. Several tests that should lower the plan's 2035 clean share raise it by 0.3 to 0.6 point (a later carbon price, credits that start in 2031, no restaffing). Read nothing into a difference under about half a point.
- **Coal owners' odds** are fitted to nine years of closings, when power demand was flat and gas mostly cheap. The effect of losses is measured loosely, so it is run at both ends of its range.
- **When coal closes** is less certain than how clean the grid gets. The main results follow the fitted odds and the loans' closing dates: 81 GW is open in 2035 and 26 GW closes at the end of 2039 (64 without the dates). If owners gave notice as soon as the carbon price is law, 49 GW would be open in 2035, 53 GW would close at the end of 2031 and 8 at the end of 2039 (`tests/coal_dates.py`). The clean share differs by less than half a point in any year checked. The plan's losses are larger than any in the record the odds were fitted to.
- **How many utilities take a loan** follows a rule of ours, not evidence: owners weigh only interest saved against earnings lost. In the plan loans cover 82 GW. In a repeat of the December 2022 storm with little help from neighbors, the Mid-Atlantic is 19.7 GW short in 2035 and 30.6 in 2040 with the dates, against 18.4 and 31.0 without.
- **Small Mid-Atlantic gaps aren't stable.** Gaps of 2 to 6 GW after 2030 have come and gone between versions. In this one the plan has none after 2030 on the project's own forecast. Don't read much into a small gap, or its absence, in any one later year.
- **The Mid-Atlantic after 2031 may be too hopeful.** PJM's study has rated supply nearly flat; here a shortage pays owners to build, and they do. PJM's ratings for later years assume a different mix of plants than the plan's. Its emergency purchase (about 6.8 GW by June 2032, not cleared by federal regulators) isn't included. Half of a new line's size counts toward the requirement, an assumption.
- **Where wind and reactors go.** Each area's wind and solar developers now grow with what more building there would earn, starting from the area's own record, and land comes from ReEDS's supply curves. Over 25 years that still puts wind where there is little or none today: by 2050 the plan has 44 GW on land in eastern Virginia, 38 in Tennessee, 27 in Louisiana and 26 in North Carolina. Treat those places as illustrations. One set of assumptions makes local areas slower to accept wind and solar. Ten zones get no new reactors because of state law (`data/nuclear_sites.csv`), and any other zone at most 1 GW a year. State laws are held as they stand; several states are weighing changes.
- **Data centers turning down.** The rule allows a site to be turned down by all the use it hasn't matched. The model assumes half of new use, from 2030, for sites connecting after the act.
- **A Mid-Atlantic storm depends on the neighbors.** With 2022's plant failures and imports held to 3.5 GW, the region is short in the storm repeat. With all the help the lines allow, it isn't. By 2040 the gap with little help is larger under the plan (31 GW) than under today's law (18 GW): the plan's peak is 45 GW higher and its coal is closed.
- **The year-by-year view.** Real developers look ahead. The model tends to build a little late and to hold on to old plants.
- **Existing wind, solar and batteries** are replaced in place at the end of their lives, at full cost.
- **The 2025 test and the forward years differ.** The test adds plant start-up limits, coal that runs whatever the price, and running reserve. The forward years leave them out so that hundreds of runs can finish; at 2025 gas prices the forward model makes 755 TWh of coal power against 739 recorded.
- **Pairs of policies.** 53 pairs were run, and 20 sets of three among the policies that overlap most. The rest involve a policy that changes little alone. A mix that wasn't run is estimated. Twelve random mixes that played no part in building the estimate were run in full to test it: its 2035 clean share was off by 0.3 points in the middle case and 0.7 at worst, and by up to 2.2 points in another year. Twelve earlier mixes were used to choose the sets of three, so they aren't counted. Run a mix in full before relying on it.
- **Where people move isn't in the main results.** They place growth evenly, which understates Florida, Texas and the Carolinas and overstates the Mid-Atlantic and Midwest. See "Demand that follows where people live".
- **Money** in this card, the model and its saved runs is in 2025 dollars. The page shows 2026 dollars: 3.4% more, from consumer prices in the ten months published for both years (`gridsim/dollars.py`).
- **Lines** are drawn as point-to-point links with typical lengths and dates. The stall draw is fixed, so runs can be compared, but any one modeled line is an illustration.
- **State prices and the federal carbon price.** The higher applies. The law's crediting rule isn't written yet in that detail.

## Validation

Results, including the failures, are in `data/results/` and on the page under "How sure". Two independent reviews of version 0.1 found 12 model errors and 19 policy mismatches; all were fixed or are stated (`data/results/review.json`). In short: 2025 national output by fuel is within 5% for every major fuel, CO2 within 1%; five regional fuel totals miss the 15% mark, each with a reason.

## Known issues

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
