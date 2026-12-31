# Memo 15: Three corrections to the energy model

Role: decision memo for Espen. It follows memo 14's note of December 30 and part 6 of `../regional/solar-value.md`, which each proposed a correction for the next version of the energy model. Status: **waiting for Espen.** It books nothing; a yes leads to a later tier-3 PR. Arithmetic: `../regional/next_version_check.py`, on `MOD-energy` 0.8.0.

**Decision line.** Should the energy model take these three corrections together, in its next version? Recommended: **yes.** The plan's 2056 debt barely moves (about −0.01 point), and the goals for wind and solar are met as before.

## The corrections

1. **Growing the grid costs less than the model says.** It charges $30 billion a year for each 1% of growth. That figure is all spending on power lines, and about half of it replaces old ones. Proposed: **$15 billion, with a range of $10 to $30 billion** (sources in memo 14's note).
2. **New power lines help solar and wind less than the model says.** It assumes faster permitting saves up to a quarter of the value they lose as more is built. The evidence supports **up to about 3% for solar and 5% for wind** (sources in `solar-value.md`, part 6).
3. **Scarce building crews should go where they add the most power.** The model already shares scarce grid connections that way. When crews and equipment run short, it instead cuts wind and solar by the same proportion. Proposed: **use the one rule for both.** This is a judgment about how builders behave, not a measured figure.

The third is new. It turned up when the first two were tested together: in the slow case, a cheaper grid made power *less* clean. More room on the grid let solar take crews from wind, and a gigawatt of solar makes less power.

## What changes

| Case | Wind and solar connected in 2030 / 2033 / 2035, GW | Clean power in 2035 / 2040 / 2050 | Debt in FY2056, points |
| --- | ---: | ---: | ---: |
| The plan, as booked | 74 / 112 / 135 | 73.7 / 94.3 / 97.4% | 102.63% of GDP |
| **The plan, all three** | **74 / 112 / 138** | **74.1 / 94.1 / 96.8%** | **−0.01** |
| Plants built slowly, as booked | 58 / 77 / 93 | 64.7 / 88.2 / 96.9% | |
| Plants built slowly, all three | 58 / 77 / 93 | 65.9 / 89.8 / 96.9% | +0.13 |
| Plants built fast, as booked | 73 / 122 / 138 | 75.8 / 94.7 / 97.3% | |
| Plants built fast, all three | 73 / 124 / 138 | 76.0 / 94.3 / 96.6% | −0.02 |
| Today's law, as booked | 35 / 35 / 35 | 54.7 / 59.3 / 66.8% | |
| Today's law, all three | 34 / 35 / 35 | 54.7 / 59.0 / 63.4% | |

Each debt change is measured against the same case as booked. The goals are about 70, 110 and 140 GW.

- **Each on its own, in the plan:** the grid cost −0.01 point, the value of new lines −0.03, the crews +0.01. With the grid cost at $10 billion, the result for all three is the same; at $30 billion, it is −0.02.
- **The slow case costs more because it is cleaner.** Suppliers pay less under the clean standard, power plants pay less carbon price, and more tax credits are paid.
- **Emissions rise slightly in the plan:** about 125 million tons in total over 2030-50, all from the second correction.
- **Today's law ends up less clean in 2050,** so the plan makes a bigger difference than the model shows now.

**It makes the line-worker goal look less necessary.** With the grid at $15 billion, the plan connects the same 74, 112 and 138 GW with 45,000 more line workers as with 70,000. This memo doesn't propose changing the goal. The grid simulator still finds that the larger goal adds 17 GW in 2030, and it is cheap insurance at about $0.9 billion, once.

## Options

- **A. Yes to all three (recommended).** They fix known errors, and testing them apart gives an odd result.
- **B. Only the first two.** The slow case would then show a cheaper grid making power less clean.
- **C. Wait.** Nothing the plan promises depends on this. The model would keep figures we no longer think are right.

## Limits

- Debt figures apply the model's changes to the booked budget. They count the clean standard's payments, the carbon price and the tax credits. The full booking run could differ slightly.
- The model has one national grid. It can't show a shortage in one region.
