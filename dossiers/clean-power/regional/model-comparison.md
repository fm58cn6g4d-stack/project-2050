# Two grid models compared: the energy model and the grid simulator

Role: what the project's two power models agree on, where they differ and why, on the adopted plan with BAAJA (P.L. 119-155) and the clean standard charged on sales. Status: a comparison, not a result of record. It books nothing and changes no policy.

Versions: the energy model is `MOD-energy` 0.4.0 (`models/tools/energy`); the grid simulator is `MOD-grid` 0.5.0 (`models/tools/grid`). Compare them again after each major update of either.

## In brief

- **Both say the plan works, at different speeds.** In 2035 the energy model has the grid 74% clean and the simulator 66%. In 2040 it is 95% and 87%.
- **The simulator sits close to the energy model's slow-building case,** which has 65% in 2035 and 87% in 2040.
- **The standard's payments depend mostly on building speed.** In 2025 dollars over 2031-39: about $11 billion in the energy model, $95 billion in the simulator, $109 billion in the energy model's slow case and nothing in its fast case.
- **The biggest single difference is coal.** The energy model closes the last coal plant by 2034. The simulator still has 95 GW open in 2035 and none in 2040.
- **What this means for the budget.** The range should run from the fast case to the slow case, and the simulator points to its upper half. Help for coal workers may also be needed later than booked, at about the same cost (part 4).

## 1. What each model is for

| | Energy model | Grid simulator |
| --- | --- | --- |
| Covers | The whole country as one power market, plus vehicles, buildings and industry | The lower 48 states in 55 zones, power only |
| Answers | Emissions, prices, receipts and credits; feeds the budget | Where plants and lines get built, which coal units close, what happens in storms, how policies overlap |
| Limits building by | National ceilings on equipment and workers, sites, and grid connections | Grid connections region by region, national crews and equipment, and wind growth zone by zone |
| Feeds the budget | Yes | No |

They share facts, such as the 2025 sales share, the plan's dates and the workforce ceiling. They keep their own assumptions about how fast regions can connect plants. That is what makes a disagreement worth reading.

The regional check in this folder is not a third model. Its bills and Mid-Atlantic results are on the simulator's page, labeled as this check's.

## 2. Side by side

The adopted plan:

| Year | Clean share: energy model (slow to fast) | Clean share: simulator | Power CO2, Mt: energy model | Simulator | Coal open, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 52% (50-54%) | 49% | 1,083 | 1,490 | 41 | 139 |
| 2032 | 59% (54-63%) | 55% | 868 | 1,115 | 13 | 113 |
| 2035 | 74% (65-80%) | 66% | 553 | 723 | 0 | 95 |
| 2037 | 85% (73-90%) | 74% | 318 | 555 | 0 | 93 |
| 2040 | 95% (87-95%) | 87% | 122 | 289 | 0 | 0 |
| 2050 | 100% (99-100%) | 93% | 10 | 176 | 0 | 0 |

| Year | Wind, GW: energy model | Simulator | Solar, GW: energy model | Simulator | Batteries, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 216 | 195 | 374 | 348 | 195 | 132 |
| 2035 | 328 | 293 | 803 | 719 | 364 | 218 |
| 2040 | 497 | 493 | 1,309 | 1,165 | 586 | 430 |
| 2050 | 607 | 905 | 2,009 | 1,188 | 1,045 | 479 |

Current law:

| Year | Clean share: energy model | Simulator | Power CO2, Mt: energy model | Simulator | Coal open, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 48% | 49% | 1,370 | 1,485 | 128 | 139 |
| 2035 | 54% | 57% | 1,177 | 1,286 | 91 | 111 |
| 2040 | 60% | 64% | 1,009 | 1,116 | 58 | 99 |
| 2050 | 77% | 66% | 552 | 1,048 | 0 | 96 |

The standard's payments, $ billion in 2025 dollars, by calendar year:

| | 2031 | 2032 | 2033 | 2034 | 2035 | 2037 | 2040 | 2031-39 in all |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Energy model | 0 | 5.1 | 3.9 | 1.8 | 0 | 0 | 0 | 11 |
| Energy model, built slowly | 0 | 11.7 | 13.4 | 14.8 | 15.9 | 14.3 | 8.5 | 109 |
| Simulator | 7.9 | 9.8 | 12.4 | 13.6 | 14.6 | 10.9 | 2.2 | 95 |

The simulator skips some years after 2035; its total fills them on a straight line. The budget figures are in the dollars of each year, so they are higher: $15 billion and $172 billion for the energy model's two rows over FY2030-39.

## 3. Why they differ

1. **Building speed.** The energy model limits the country as a whole. The simulator also limits each region, so a slow region can't be made up for by a fast one.
2. **Coal.** The energy model treats coal as one national fleet. It closes 4 GW a year whatever the price (an assumption, `coalSched`), up to 15% of the rest each year as coal loses to other plants on cost, and another 15% once the fleet runs under 15% of the time. The simulator decides unit by unit, lets owners carry losses for a while, and keeps a unit where its region would run short. Many of its plants stand by and run little: with 95 GW open in 2035, the plan's emissions are still down by half from 2030.
3. **Batteries.** The energy model builds about 1.7 times as many by 2035. It uses them mostly to meet a national reserve requirement (`storage.md`). The simulator has no national requirement: it plans for real storms and heat waves zone by zone, and only the Mid-Atlantic has a reserve test, its grid operator's own. How much of the gap this explains hasn't been tested.
4. **After 2040.** The simulator stops adding solar and builds more wind, and levels off at 93% clean. The energy model keeps adding solar and batteries and reaches almost 100%. The standard is met either way, because it counts sales: about 92% of generation is enough. The simulator first meets it in full in 2043, at 91% clean.
5. **Current law after 2040.** The energy model reaches 77% clean in 2050. The simulator stalls at 66%. This matters because the plan's effect is measured against current law.
   - *Coal is the smaller part.* The energy model closes 4 GW a year by assumption. Ending unabated coal in 2040 in the simulator lifts its 2050 share to 70%, about 4 of the 11 points; gas replaces most of the coal.
   - *Solar is most of the rest.* In 2050 the energy model has about 2,270 TWh of solar and 424 GW of batteries; the simulator has 1,361 TWh and 155 GW.
   - *In the simulator the brake is cost, not building limits.* With no tax credits, more solar doesn't pay there. Adding only the plan's carbon price takes it to 89%.
   - *Not tested:* whether solar costs, battery costs, gas prices or the way each model runs plants makes the difference. One guess is that extra midday solar loses value faster in a model with 55 zones and real weather.

## 4. What to do with it

- **Budget range.** Carry the standard's payments from the fast case to the slow case, as option C does. The simulator is a reason to take the upper half of that range seriously, not to move the middle figure.
- **Coal closures.** The transition guarantee (`CLI-11`) is timed on the energy model's closures, mostly before 2035. On the simulator's dates its cost and the debt barely change, but a third or more of the workers would lose their jobs in 2038-40 (`coal-timing.md`).
- **Next checks, in order:** why solar keeps paying in the energy model under current law after 2040, and stops paying in the simulator; the energy model's coal closing rule, tested against the simulator's unit-by-unit dates; and the battery gap.

## 5. The sales share

The standard is a share of power sold (`CLI-3A.01`). Both models use 0.921. The simulator worked it out for the lower 48 states as sales over generation plus net imports (4,064.7 over 4,412.8 TWh). The energy model applies it to generation. EIA's national figures support that use: 4,079.9 TWh sold in 2025 (Form EIA-861M, and *Electric Power Monthly* table 5.1) over 4,425.0 TWh generated at utility scale (table 1.1) is 0.922. It was 0.923 in 2024 and 0.926 in 2023. Both models hold it constant to 2050. A higher share would raise the target.

## Limits

- Both models are working or exploratory tools, not official scores.
- They share many inputs, so agreement between them is weaker evidence than two independent studies would be.
- The simulator covers the lower 48 states. The energy model counts the whole country, less than 1% more power.
- The energy model's yearly figures come from its engine's cases `decided`, `decided_slow`, `decided_fast` and `cl`; the simulator's from its own runs, sent December 25, 2026.
