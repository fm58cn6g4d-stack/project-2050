# Two grid models compared: the energy model and the grid simulator

Role: what the project's two power models agree on, where they differ and why, on the adopted plan with BAAJA (P.L. 119-155) and the clean standard charged on sales. Status: a comparison, not a result of record. It books nothing and changes no policy.

Versions: the energy model is `MOD-energy` 0.5.0 (`models/tools/energy`); the grid simulator is `MOD-grid` 0.6.0 (`models/tools/grid`). Written December 29, 2026. It replaces the comparison of 0.4.0 with 0.5.0, which is in this file's history at commit `54bc38f8`. Compare them again after each major update of either.

Sources: the energy model's figures come from `model_comparison.py`. The simulator's come from its yearly results file, `models/tools/grid/data/results/yearly.csv`, at commit `8e5167ae` on `claude/grid-simulator`.

## In brief

- **The two models now mostly agree through 2040.** In 2035 the energy model has the grid 71% clean and the simulator 74%. In 2040 it is 94% and 90%. The last comparison had them 8 points apart in both years.
- **The coal gap has mostly closed.** In 2035 the energy model has 99 GW open and the simulator 81. The old versions had 0 and 95. Both have none left without carbon capture in 2040.
- **The clean standard costs suppliers less in the simulator.** Payments over 2031-39, in 2025 dollars, are about $35 billion in the energy model and $11 billion in the simulator. With slow building they are $163 billion and $67 billion.
- **The last comparison's advice on the budget range no longer holds.** It said the simulator pointed to the upper half of the range for those payments. Now it points to the lower half. The booked middle figure should stay where it is (part 5).
- **The biggest gap left is after 2040, and it is mostly about solar.** By 2050 the energy model builds nearly twice as much solar and more than twice as many batteries. Two assumptions about solar explain most of that (part 4).

## 1. What each model is for

| | Energy model | Grid simulator |
| --- | --- | --- |
| Covers | The whole country as one power market, plus vehicles, buildings and industry | The lower 48 states in 55 zones, power only |
| Answers | Emissions, prices, receipts and credits; feeds the budget | Where plants and lines get built, which coal units close, what happens in storms, how policies overlap |
| Limits building by | National ceilings on equipment and workers, sites, and grid connections | Factories, crews and connection offices that grow when more building pays, region by region |
| Coal owners | Decide plant by plant, on what each plant earns | Decide unit by unit, at odds fitted to 2017-2025 |
| Feeds the budget | Yes | No |

They share facts, such as the 2025 sales share and the plan's dates. They keep their own assumptions about how fast regions can build. That is what makes a disagreement worth reading.

## 2. Side by side

The adopted plan:

| Year | Clean share: energy model (slow to fast) | Clean share: simulator (slow to fast) | Power CO2, Mt: energy model | Simulator | Coal open, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 49% (48-49%) | 48% (48-50%) | 1,392 | 1,512 | 148 | 141 |
| 2032 | 56% (53-57%) | 58% (55-61%) | 1,026 | 1,020 | 122 | 129 |
| 2035 | 71% (63-73%) | 74% (70-79%) | 650 | 513 | 99 | 81 |
| 2037 | 82% (71-84%) | 83% (77-89%) | 407 | 347 | 89 | 65 |
| 2040 | 94% (86-94%) | 90% (85-91%) | 149 | 224 | 0 | 0 |
| 2050 | 99% (97-99%) | 93% (91-94%) | 35 | 187 | 0 | 0 |

| Year | Wind, GW: energy model | Simulator | Solar, GW: energy model | Simulator | Batteries, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 205 | 201 | 320 | 333 | 103 | 128 |
| 2035 | 310 | 406 | 758 | 749 | 269 | 202 |
| 2040 | 511 | 728 | 1,245 | 998 | 483 | 373 |
| 2050 | 588 | 1,055 | 1,996 | 1,061 | 975 | 432 |

Current law:

| Year | Clean share: energy model | Simulator | Power CO2, Mt: energy model | Simulator | Coal open, GW: energy model | Simulator |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2030 | 47% | 48% | 1,415 | 1,510 | 148 | 141 |
| 2035 | 54% | 57% | 1,237 | 1,292 | 118 | 118 |
| 2040 | 59% | 63% | 1,122 | 1,107 | 103 | 95 |
| 2050 | 74% | 67% | 733 | 949 | 59 | 65 |

The standard's payments, $ billion in 2025 dollars, by calendar year:

| | 2031 | 2032 | 2033 | 2034 | 2035 | 2037 | 2040 | 2031-39 in all |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Energy model | 0 | 9.8 | 9.5 | 8.2 | 5.7 | 0 | 0 | 35 |
| Energy model, built slowly | 0 | 15.3 | 18.2 | 21.0 | 23.3 | 22.3 | 16.1 | 163 |
| Energy model, built fast | 0 | 7.5 | 5.6 | 3.2 | 1.0 | 0 | 0 | 17 |
| Simulator | 6.5 | 4.2 | 0 | 0 | 0 | 0 | 0 | 11 |
| Simulator, built slowly | 9.2 | 11.1 | 9.4 | 7.7 | 6.4 | 4.2 | 9.9 | 67 |
| Simulator, built fast | 1.6 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

The simulator skips some years after 2035; its totals fill them on a straight line. The budget uses the dollars of each year, so its figures are higher: $42 billion, $205 billion and $20 billion for the energy model's three rows over FY2030-39.

## 3. Why they differ

1. **Building before 2035.** Solar is about the same in both. The simulator builds about 100 GW more wind by 2035, which is most of its lead that year.
2. **The standard's payments.** They are a small gap between two large numbers. In 2035 each point of clean power a supplier falls short costs about $2.2 billion. So three points of difference between the models are enough to turn payments on or off.
3. **Coal in 2035.** The simulator has 18 GW less. The refinancing loans don't explain it: without them it has 88 GW and the energy model 116, a wider gap. What is left is how each model's owners decide. Little of it shows up in emissions, because the simulator's coal plants barely run by then (7 TWh in 2035).
4. **Batteries in 2035.** The energy model has 67 GW more. Solar doesn't explain it, since the two build about the same amount. The energy model must meet a national reserve requirement (`storage.md`); the simulator plans for real storms zone by zone. We haven't tested how much of the gap that explains.
5. **After 2040.** The energy model keeps adding solar and batteries. The simulator adds wind, and keeps 583 GW of gas plants to 2050, mostly as backup.

## 4. What drives the gap after 2040

`model_comparison.py` changes one assumption in the energy model at a time. Nothing here is booked.

| The plan's run | Clean share 2035 / 2040 / 2050 | Batteries 2035 / 2050, GW | Solar 2050, TWh | Wind 2050, TWh | Payments 2031-39, $ billion |
| --- | ---: | ---: | ---: | ---: | ---: |
| As it is | 71 / 94 / 99% | 269 / 975 | 3,989 | 1,781 | 35 |
| No clean standard | 70 / 92 / 98% | 262 / 964 | 3,990 | 1,778 | 0 |
| No minimum wind and solar build | 70 / 94 / 99% | 261 / 974 | 3,991 | 1,775 | 43 |
| Gas 25% cheaper | 71 / 93 / 98% | 270 / 958 | 3,985 | 1,755 | 39 |
| Solar's cost stops falling after 2025 | 68 / 90 / 96% | 241 / 709 | 3,031 | 2,671 | 76 |
| Solar loses value faster as more is built | 67 / 90 / 97% | 231 / 790 | 3,233 | 2,506 | 88 |
| Both solar changes | 64 / 84 / 96% | 194 / 518 | 2,237 | 3,419 | 156 |
| *The simulator* | 74 / 90 / 93% | 202 / 432 | 2,199 | 2,852 | 11 |

- **Two solar assumptions explain most of the 2050 gap.** They are how far solar's cost falls, and how fast it loses value as more is built. With both changed, the energy model's solar and batteries in 2050 land near the simulator's.
- **The clean standard doesn't explain it.** The standard counts power sold, so it is met with the grid about 92% clean. The energy model passes that without the standard, on cost and the carbon price.
- **The changes don't make the two models match.** They move 2035 and 2040 away from the simulator and raise payments to about $156 billion. So this shows where the models differ, not that the energy model should adopt these values.

The same two assumptions matter most under current law. There the energy model reaches 74% clean in 2050 and the simulator 67%:

| Current law, 2050 | Solar, TWh | Clean share |
| --- | ---: | ---: |
| As it is | 2,276 | 74% |
| No minimum wind and solar build | 2,230 | 72% |
| Gas 25% cheaper | 1,944 | 67% |
| Solar loses value faster as more is built | 1,711 | 67% |
| Solar's cost stops falling after 2025 | 1,276 | 63% |
| Both solar changes | 1,185 | 63% |
| *The simulator* | 1,345 | 67% |

This matters because the plan's gains are measured against current law. Which model is nearer the truth on solar isn't settled.

## 5. What to do with it

- **Budget range: keep it, and keep the middle figure.** The simulator's usual run ($11 billion) is below the energy model's fast case ($17 billion), and its slow run ($67 billion) is well inside the range. That makes the slow case's $163 billion look less likely. It isn't enough to lower the booked middle: the test in part 4 shows small changes in the solar assumptions can raise the payments as easily as the simulator lowers them. If the simulator is right, the budget collects less than booked, and debt ends slightly higher.
- **Coal closures: no change.** The transition guarantee (`CLI-11`) was rebooked in #803 on the energy model's closing years. The simulator's fleet is smaller in 2035, but both show a rush at the end of 2039 if the loans carry no closing dates: 77 GW in the energy model and 64 GW in the simulator (memo 11).
- **Next checks, in order:** the evidence on how fast solar loses value and how far its cost falls, since that drives both models' 2050 results; why the simulator builds more wind before 2035; and how much of the battery gap the reserve requirement explains.

## 6. The sales share

The standard is a share of power sold (`CLI-3A.01`). Both models use 0.921. The simulator worked it out for the lower 48 states as sales over generation plus net imports (4,064.7 over 4,412.8 TWh). The energy model applies it to generation. EIA's national figures support that use: 4,079.9 TWh sold in 2025 (Form EIA-861M, and *Electric Power Monthly* table 5.1) over 4,425.0 TWh generated at utility scale (table 1.1) is 0.922. It was 0.923 in 2024 and 0.926 in 2023. Both models hold it constant to 2050. A higher share would raise the target.

## Limits

- Both models are working or exploratory tools, not official scores.
- They share many inputs, so agreement between them is weaker evidence than two independent studies would be.
- "Slow" and "fast" are each model's own sets of assumptions. They don't change the same things by the same amounts.
- The simulator covers the lower 48 states. The energy model counts the whole country, less than 1% more power.
- The tests in part 4 change only the energy model. The reasons in part 3 are readings of the results, except where a test is named.
