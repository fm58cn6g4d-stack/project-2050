# How well does solar keep its value? The energy model's rule against the evidence

Role: tests the assumption that `model-comparison.md` (part 4) found behind most of the gap between the two power models after 2040. Status: a check, December 29, 2026. It books nothing and changes no model. Scripts: `solar_value_check.py` (`MOD-energy` 0.5.0) and `solar_lines_check.py` (0.8.0, part 6). The first version blamed how much value batteries give back. The second said the rule was right within 11 points everywhere, but it left out the boost the model gives solar for faster permitting. This version includes it. **Part 6, added the same evening, answers the open question about permitting; it replaces the last point below.**

## In brief

- **The rule fits under current law but is too generous in the plan.** Under current law it lands within 4 points of the simulator. In the plan from 2035 it is 15 to 25 points too high. Against California it is close in 2019 and 2022, about 20 points too high in 2023-24, and 10 too low in 2025.
- **The extra in the plan comes from permitting.** The model lets faster permitting cut solar's loss of value by up to a quarter, an assumption with no source. Without that boost the plan fits within 10 points, but current law comes out 4 to 11 too low.
- **The clear error is who pays for the batteries.** The energy model adds about a third of a gigawatt of batteries with each gigawatt of solar. It counts what they do for solar's value, but leaves their cost out when it decides how much solar to build. So solar looks cheaper than it is, and more solar brings more batteries, which make solar look better still.
- **That carries the model past any evidence.** By 2050 a new solar plant earns 100% of the average power price, with solar at 55% of all power. The simulator has it at 84% or less in every year checked, and California was at about 65% in 2025.
- **Charging solar for its batteries fixes much of the current-law gap.** Current law falls from 74% clean in 2050 to 67%, the same as the simulator.
- **The plan and the budget barely move.** The plan is 97% clean in 2050, not 99%. Payments under the standard rise from $35 billion to $51 billion over 2031-39, and 2056 debt is about 0.1 point lower.
- **Recommended: charge solar for its batteries in the next version of the energy model,** and rebook with it. The booking needs Espen's approval.
- **(Answered in part 6.) Leave the permitting boost alone for now, but treat it as an open risk.** The evidence points both ways, and it matters more to the budget than the battery fix: without the boost, payments would be $124 billion, not $51 billion, and 2056 debt about 0.4 point lower still.

## What the model assumes

A new solar plant's value, as a share of the average price, is 100%, less 2.2 points for each point of solar in the mix, plus 3 points for each point of yearly power that batteries can move. It can't go above 100% or below 25%. Once permitting reform is fully in place, the 2.2 points become 1.65, because new lines carry solar power further. All three numbers were assumptions.

| Year | Plan: solar share | Solar's value | Current law: solar share | Solar's value |
| --- | ---: | ---: | ---: | ---: |
| 2030 | 14% | 85% | 12% | 85% |
| 2035 | 30% | 79% | 17% | 86% |
| 2040 | 45% | 83% | 21% | 89% |
| 2050 | 55% | 100% | 37% | 100% |

## The rule against two sets of figures

**California.** Berkeley Lab measures solar's value each year against a plant that runs all the time [1]. The national figure was 82% in 2025, at 9% of load; the rule gives 80% there without batteries.

| California's grid | Solar share | Batteries, GW | The model's rule | The rule without batteries | Observed, about |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2019 | 15% | 0.2 | 67% | 67% | 65% |
| 2022 | 22% | 4 | 60% | 52% | 55% |
| 2023 | 26% | 7 | 57% | 43% | 40% |
| 2024 | 30% | 11 | 56% | 34% | 35% |
| 2025 | 34% | 14.5 | 55% | 25% | 65% |

Batteries did little for solar's value until 2025, and then it jumped. Berkeley Lab credits large storage additions and changes in how California counts capacity. Most of the jump was in capacity value.

**The simulator.** It has no such rule. It works out prices zone by zone and hour by hour, and its session measured what solar earned:

| Simulator run | Solar share | Batteries, GW | The energy model's rule at that mix | The rule without the permitting boost | What the simulator found |
| --- | ---: | ---: | ---: | ---: | ---: |
| Plan, 2030 | 14% | 127 | 81% | 79% | 83% |
| Plan, 2035 | 30% | 195 | 64% | 49% | 39% |
| Plan, 2040 | 35% | 350 | 66% | 48% | 51% |
| Plan, 2050 | 31% | 359 | 71% | 54% | 54% |
| Current law, 2030 | 14% | 124 | 81% | 80% | 84% |
| Current law, 2035 | 20% | 126 | 77% | 68% | 77% |
| Current law, 2040 | 22% | 126 | 74% | 62% | 73% |
| Current law, 2050 | 22% | 131 | 73% | 61% | 69% |

- No size for the boost fits both. Current law favors keeping it, because BAAJA speeds permitting there too. The plan favors dropping it.
- With 25% more batteries and all else fixed, solar's value in the simulator's plan rises from 60% to 77% in 2040, and from 57% to 72% in 2050. So batteries do give solar a lot of value back. The lasting effect is smaller, because better prices would bring in more solar.
- The rule was never tested where the energy model ends up: solar at 55% and 975 GW of batteries. Neither California nor the simulator gets there.

## What a fix would change

"Charged for its batteries" adds the cost of the batteries built with solar to solar's own cost, less what a gas turbine giving the same backup would cost. That comes to $6 to $11 a megawatt-hour in the plan.

| Test | Clean share, plan 2035 / 2040 / 2050 | Clean share, current law 2050 | Payments 2031-39, 2025 $ billion | Greenhouse gases avoided 2030-50, Mt | Debt FY2056, points |
| --- | ---: | ---: | ---: | ---: | ---: |
| As it is | 71 / 94 / 99% | 74% | 35 | 30,798 | |
| **Solar is charged for its batteries** | 69 / 93 / 97% | 67% | 51 | 31,227 | −0.11 |
| The same, and solar earns at most 80% of the average price | 68 / 92 / 96% | 64% | 73 | 30,847 | −0.21 |
| Faster permitting gives solar no value back | 68 / 90 / 97% | 68% | 82 | 30,686 | −0.28 |
| The same, and solar is charged for its batteries | 65 / 88 / 96% | 65% | 124 | 29,929 | −0.48 |
| Solar earns at most 80% of the average price | 71 / 94 / 98% | 67% | 34 | 31,785 | +0.01 |
| At most 65% | 64 / 88 / 96% | 64% | 145 | 29,630 | −0.58 |
| Batteries give nothing back | 66 / 85 / 95% | 64% | 129 | 29,712 | −0.53 |
| The simulator's costs | 69 / 93 / 99% | 84% | 52 | 26,236 | −0.13 |
| The simulator's costs, and solar is charged for its batteries | 68 / 92 / 98% | 73% | 70 | 30,683 | −0.17 |

Debt falls in the slower cases because suppliers pay more under the standard, the carbon price raises more, and fewer tax credits are paid. Slower clean power isn't a gain in itself.

The fix doesn't close the whole gap. The energy model still builds 1,764 GW of solar by 2050 in the plan, against the simulator's 1,061. On the simulator's costs, current law is still 73% clean.

## 6. Does faster permitting help solar keep its value? (added December 29, 2026, evening)

**Hardly, and it no longer matters much to the budget.** The model assumes the new lines that faster permitting brings cut the value solar and wind lose by up to a quarter. The evidence supports up to about 4% for solar and 6% for wind. Using those sizes moves 2056 debt by about −0.03 point, not the −0.4 this note first gave.

**What the studies say.** Lines help wind, because the wind blows at different times in different places. The sun sets nearly everywhere at once, so solar's problem is the hour, not the place.

- *Northwestern Europe, modeled:* removing every limit on trade between countries had "virtually no impact" on what solar is worth. Wind gained [5].
- *Thirty European price zones, 2015-23:* solar loses about 3.8 points of value for each point of solar added at home and next door, however well a zone is connected. Wind loses about 1.2 points in the least connected zones and just under 1 in the most connected [6].
- *California, modeled:* spreading wind farms out raised wind's value 27% at a 40% share. The authors didn't test it for solar, because it "can do little to affect the timing of the sunset". Cheap storage was what helped solar [7].

**What the grid simulator says.** Its session took the finished systems of 2035, 2040 and 2050 and changed only how much power can move between zones:

| 25% more transfer capacity cuts the value lost by | Solar | Wind |
| --- | ---: | ---: |
| Plan | 6-13% | 18-20% |
| Current law | 3-4% | 25-35% |

The permitting law adds only 4% to 8% more transfer capacity in the plan and 0% to 3% under current law. In proportion, that keeps up to about 4% of the value solar loses and 6% of what wind loses. In the same system, 25% more batteries keeps 43% of solar's loss in 2040.

**What it does to the plan now** (MOD-energy 0.8.0; `solar_lines_check.py`):

| Test | Wind and solar connected 2030 / 2033 / 2035, GW | Clean share, plan 2035 / 2040 / 2050 | Clean share, current law 2050 | Greenhouse gases 2030-50, Mt | Debt FY2056, points |
| --- | ---: | ---: | ---: | ---: | ---: |
| As booked: a quarter for both | 74 / 112 / 135 | 73.7 / 94.3 / 97.4% | 66.8% | | |
| **The simulator's sizes: solar 3%, wind 5%** | 74 / 112 / 135 | 73.6 / 94.0 / 96.8% | 63.4% | +182 | −0.03 |
| No boost for solar | 74 / 112 / 135 | 73.7 / 94.1 / 96.3% | 64.6% | +219 | −0.04 |
| No boost for either | 74 / 112 / 135 | 73.6 / 93.9 / 96.7% | 62.8% | +221 | −0.03 |

With no boost for solar, debt in the plan's slow case doesn't move, and in its fast case it falls 0.04 point.

**Why the risk shrank.** On 0.5.0 and 0.6.0, less value for solar meant much less solar and much larger payments. Since 0.7.0, solar fills in when wind can't be built fast enough, so before 2040 the clean standard and the limits on building set the pace, not solar's price. The same switch, run on each version, moved 2035's clean share by 3 points in 0.5.0, 4 in 0.6.0 and none in 0.7.0 or 0.8.0.

**Recommended:** use 3% for solar and 5% for wind in the next version of the energy model that is booked for another reason. A separate booking isn't worth it for 0.03 point. The booking needs Espen's approval, as always.

**What this leaves open**

- The rest of the rule is still an assumption. Without the boost it fits the plan better, but it puts solar 4 to 11 points too low under current law. Changing how fast solar loses value doesn't fix both: the rate that fits the simulator's eight cases best is about 2.1 points, almost the 2.2 the model uses. So that number stays.
- The simulator doesn't model lines inside a zone. Permits that relieve local bottlenecks could help solar more than this shows.
- The simulator's test holds the mix of plants fixed. With more lines, builders would shift toward wind and better sites.
- Two of the three studies are European. All three are of systems with less storage than the plan builds.

## Limits

- California's values and shares are read off a chart, to about 5 points. Battery sizes are rough mid-year figures from the grid operator's and industry counts [3, 4], and load is rounded to 215 TWh.
- The simulator's values are averages over its solar fleet, not a new plant's, and leave out credits. Its 2035 prices are unsettled because it is building fast that year. The figures are in `models/tools/grid/data/results/solar_value.json` (added in #811). The test of more lines in part 6 was sent by the simulator's session on December 29; its file comes with that session's next pull request.
- The two models share many inputs, so the simulator is weaker evidence than California.
- An earlier study also found that each added battery is worth less as storage grows [2]. It was read in summary, not in full.
- Debt moves only the standard's payments, the credits and the carbon price.

## Sources

Read December 29, 2026. They aren't in the evidence register yet; they would be added if the rule changes.

1. Lawrence Berkeley National Laboratory, *Utility-Scale Solar, 2026 Edition* (slides, October 2026): https://eta-publications.lbl.gov/sites/default/files/2026-10/utility_scale_solar_2026_edition_slides.pdf
2. Mallapragada, Sepulveda and Jenkins, "Long-run system value of battery energy storage in future grids with increasing wind and solar generation," *Applied Energy* 275 (2020): https://ideas.repec.org/a/eee/appene/v275y2020ics0306261920309028.html
3. California ISO, *2024 Special Report on Battery Storage* (May 29, 2025): https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf
4. Modo Energy, on California's battery fleet at the end of 2025 (15.7 GW): https://modoenergy.com/research/caiso-battery-fleet-2025-q4-15gw-interconnection-queue-standalone-colocated
5. Hirth, "Market value of solar power: Is photovoltaics cost-competitive?", *IET Renewable Power Generation* 9 (2015): https://neon.energy/Hirth-2015-Market-Value-Solar-Power-Photovoltaics-Cost-Competitive.pdf
6. Stiewe, Xu, Eicke and Hirth, "Cross-border cannibalization: Spillover effects of wind and solar energy on interconnected European electricity markets" (2024): https://arxiv.org/abs/2405.17166
7. Mills and Wiser, *Strategies for Mitigating the Reduction in Economic Value of Variable Generation with Increasing Penetration Levels*, Lawrence Berkeley National Laboratory (2014): https://www.osti.gov/servlets/purl/1129522
