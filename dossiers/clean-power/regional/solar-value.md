# How well does solar keep its value? The energy model's rule against the evidence

Role: tests the assumption that `model-comparison.md` (part 4) found behind most of the gap between the two power models after 2040. Status: a check, December 29, 2026. It books nothing and changes no model. Script: `solar_value_check.py` (`MOD-energy` 0.5.0). The first version blamed how much value batteries give back. The second said the rule was right within 11 points everywhere, but it left out the boost the model gives solar for faster permitting. This version includes it.

## In brief

- **The rule fits under current law but is too generous in the plan.** Under current law it lands within 4 points of the simulator. In the plan from 2035 it is 15 to 25 points too high. Against California it is close in 2019 and 2022, about 20 points too high in 2023-24, and 10 too low in 2025.
- **The extra in the plan comes from permitting.** The model lets faster permitting cut solar's loss of value by up to a quarter, an assumption with no source. Without that boost the plan fits within 10 points, but current law comes out 4 to 11 too low.
- **The clear error is who pays for the batteries.** The energy model adds about a third of a gigawatt of batteries with each gigawatt of solar. It counts what they do for solar's value, but leaves their cost out when it decides how much solar to build. So solar looks cheaper than it is, and more solar brings more batteries, which make solar look better still.
- **That carries the model past any evidence.** By 2050 a new solar plant earns 100% of the average power price, with solar at 55% of all power. The simulator has it at 84% or less in every year checked, and California was at about 65% in 2025.
- **Charging solar for its batteries fixes much of the current-law gap.** Current law falls from 74% clean in 2050 to 67%, the same as the simulator.
- **The plan and the budget barely move.** The plan is 98% clean in 2050, not 99%. Payments under the standard rise from $35 billion to $51 billion over 2031-39, and 2056 debt is about 0.1 point lower.
- **Recommended: charge solar for its batteries in the next version of the energy model,** and rebook with it. The booking needs Espen's approval.
- **Leave the permitting boost alone for now, but treat it as an open risk.** The evidence points both ways, and it matters more to the budget than the battery fix: without the boost, payments would be $124 billion, not $51 billion, and 2056 debt about 0.4 point lower still.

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
| **Solar is charged for its batteries** | 69 / 93 / 98% | 67% | 51 | 31,252 | −0.11 |
| The same, and solar earns at most 80% of the average price | 68 / 92 / 97% | 64% | 73 | 30,876 | −0.21 |
| Faster permitting gives solar no value back | 68 / 90 / 97% | 68% | 82 | 30,686 | −0.28 |
| The same, and solar is charged for its batteries | 65 / 88 / 97% | 65% | 124 | 29,947 | −0.48 |
| Solar earns at most 80% of the average price | 71 / 94 / 98% | 67% | 34 | 31,785 | +0.01 |
| At most 65% | 64 / 88 / 96% | 64% | 145 | 29,630 | −0.58 |
| Batteries give nothing back | 66 / 85 / 95% | 64% | 129 | 29,712 | −0.53 |
| The simulator's costs | 69 / 93 / 99% | 84% | 52 | 26,236 | −0.13 |
| The simulator's costs, and solar is charged for its batteries | 68 / 92 / 99% | 73% | 70 | 30,705 | −0.18 |

Debt falls in the slower cases because suppliers pay more under the standard, the carbon price raises more, and fewer tax credits are paid. Slower clean power isn't a gain in itself.

The fix doesn't close the whole gap. The energy model still builds 1,764 GW of solar by 2050 in the plan, against the simulator's 1,061. On the simulator's costs, current law is still 73% clean.

## Limits

- California's values and shares are read off a chart, to about 5 points. Battery sizes are rough mid-year figures from the grid operator's and industry counts [3, 4], and load is rounded to 215 TWh.
- The simulator's values are averages over its solar fleet, not a new plant's, and leave out credits. Its 2035 prices are unsettled because it is building fast that year. The figures are in `models/tools/grid/data/results/solar_value.json` (added in #811).
- The two models share many inputs, so the simulator is weaker evidence than California.
- An earlier study also found that each added battery is worth less as storage grows [2]. It was read in summary, not in full.
- Debt moves only the standard's payments, the credits and the carbon price.

## Sources

Read December 29, 2026. They aren't in the evidence register yet; they would be added if the rule changes.

1. Lawrence Berkeley National Laboratory, *Utility-Scale Solar, 2026 Edition* (slides, October 2026): https://eta-publications.lbl.gov/sites/default/files/2026-10/utility_scale_solar_2026_edition_slides.pdf
2. Mallapragada, Sepulveda and Jenkins, "Long-run system value of battery energy storage in future grids with increasing wind and solar generation," *Applied Energy* 275 (2020): https://ideas.repec.org/a/eee/appene/v275y2020ics0306261920309028.html
3. California ISO, *2024 Special Report on Battery Storage* (May 29, 2025): https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf
4. Modo Energy, on California's battery fleet at the end of 2025 (15.7 GW): https://modoenergy.com/research/caiso-battery-fleet-2025-q4-15gw-interconnection-queue-standalone-colocated
