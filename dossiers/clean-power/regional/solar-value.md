# How well does solar keep its value? The energy model's rule against the evidence

Role: tests the assumption that `model-comparison.md` (part 4) found behind most of the gap between the two power models after 2040. Status: a check, December 29, 2026. It books nothing and changes no model. Script: `solar_value_check.py` (`MOD-energy` 0.5.0).

## In brief

- **The rule for solar losing value fits California well.** So does our 2.2 setting.
- **The rule for batteries giving value back is too strong in the long run.** By 2050 the model has each new solar plant earning 100% of the average power price, with solar at 55% of all power. No U.S. grid with a high solar share has done that. In California solar earned about 65% in 2025, at 33% of load, after a large battery build-out.
- **The plan and the budget barely depend on it.** With a lower value, the plan is still 95-98% clean in 2050, and 2056 debt is the same or up to 0.6 point lower.
- **The current-law forecast does depend on it.** It falls from 74% clean in 2050 to 64-67%, close to the simulator's 67%.
- **Recommended: replace the rule,** as its own change, once the simulator has measured what one more solar plant earns in 2035, 2040 and 2050. Don't pick a number by hand.

## What the model assumes

A new solar plant's value, as a share of the average price, is 100%, less 2.2 points for each point of solar in the mix, plus 3 points for each point of yearly power that batteries can move. It can't go above 100% or below 25%. Both numbers were assumptions.

| Year | Plan: solar share | Solar's value | Current law: solar share | Solar's value |
| --- | ---: | ---: | ---: | ---: |
| 2030 | 14% | 85% | 12% | 85% |
| 2035 | 30% | 79% | 17% | 86% |
| 2040 | 45% | 83% | 21% | 89% |
| 2050 | 55% | 100% | 37% | 100% |

## What the evidence says

Berkeley Lab measures solar's value each year against a plant that runs all the time [1]. The national figure was 82% in 2025, at 9% of load. The model's rule gives 80% there. California is the test at high shares:

| California's grid | Solar share | Batteries, GW | The model's rule | The rule without batteries | Observed, about |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2019 | 15% | 0.2 | 67% | 67% | 65% |
| 2022 | 22% | 4 | 60% | 52% | 55% |
| 2023 | 26% | 7 | 57% | 43% | 40% |
| 2024 | 30% | 11 | 56% | 34% | 35% |
| 2025 | 34% | 14.5 | 55% | 25% | 65% |

- **Batteries did little for solar's value until 2025, and then it jumped.** Berkeley Lab credits large storage additions and changes in how California counts capacity. Most of the jump was in capacity value, not energy value.
- **Utilities with even more solar earn less.** Solar's value was 39% in the Imperial Irrigation District, at 37% of load, and 43% at Public Service New Mexico, at 35% [1].
- **More batteries help less and less.** A study of two U.S.-style grids found each added battery is worth less as storage grows, because batteries compete for the same work [2]. The model's rule adds the same value for every battery until it reaches 100%.

## What a lower value would change

| Test | Clean share, plan 2035 / 2040 / 2050 | Clean share, current law 2050 | Payments 2031-39, 2025 $ billion | Greenhouse gases avoided 2030-50, Mt | Debt FY2056, points |
| --- | ---: | ---: | ---: | ---: | ---: |
| As it is | 71 / 94 / 99% | 74% | 35 | 30,798 | |
| Solar earns at most 80% of the average price | 71 / 94 / 98% | 67% | 34 | 31,785 | +0.01 |
| At most 70% | 68 / 92 / 97% | 64% | 71 | 30,972 | −0.21 |
| At most 65% | 64 / 88 / 96% | 64% | 145 | 29,630 | −0.58 |
| Batteries give back a third as much | 67 / 88 / 96% | 65% | 96 | 30,492 | −0.35 |
| Batteries give nothing back | 66 / 85 / 95% | 64% | 129 | 29,712 | −0.53 |

Debt falls in the slower cases because suppliers pay more under the standard, the carbon price raises more, and fewer tax credits are paid. Slower clean power isn't a gain: in most of these cases the plan avoids less pollution.

## Limits

- California's values and shares are read off a chart, to about 5 points. Battery sizes are rough mid-year figures from the grid operator's and industry counts [3, 4], and load is rounded to 215 TWh.
- One grid and seven years can't settle what happens at 50% solar. California also sells surplus solar to its neighbors, which a whole country can't do.
- Debt moves only the standard's payments, the credits and the carbon price.
- The study in [2] was read in summary, not in full.

## Sources

Read December 29, 2026. They aren't in the evidence register yet; they would be added if the rule changes.

1. Lawrence Berkeley National Laboratory, *Utility-Scale Solar, 2026 Edition* (slides, October 2026): https://eta-publications.lbl.gov/sites/default/files/2026-10/utility_scale_solar_2026_edition_slides.pdf
2. Mallapragada, Sepulveda and Jenkins, "Long-run system value of battery energy storage in future grids with increasing wind and solar generation," *Applied Energy* 275 (2020): https://ideas.repec.org/a/eee/appene/v275y2020ics0306261920309028.html
3. California ISO, *2024 Special Report on Battery Storage* (May 29, 2025): https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf
4. Modo Energy, on California's battery fleet at the end of 2025 (15.7 GW): https://modoenergy.com/research/caiso-battery-fleet-2025-q4-15gw-interconnection-queue-standalone-colocated
