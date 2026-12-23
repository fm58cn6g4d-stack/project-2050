# Model card: grid simulator

**Purpose.** Show Espen how the plan's power policies work, together and apart, on a realistic U.S. grid from 2026 to 2050. **Not for** booking money, replacing the project's energy model, engineering a real line, or predicting any one plant's fate.

## How it works

1. **Places.** 55 zones: ReEDS's published 54-zone set, with Virginia split so Northern Virginia's data centers are visible, and New York City moved out of upstate. Why this set: it is the finest that keeps the transfer limits as published and still solves in minutes. Congestion inside a zone isn't seen.
2. **Time.** Each year is eight real days, weighted to a full year, plus four two-day stress events: Winter Storm Uri, Winter Storm Elliott, the least windy and sunny winter pair of days from 2016 to 2023, and each grid's summer peak. Three-hour steps. Years run one by one to 2035, then 2037, 2040, 2043, 2046, 2050.
3. **Each year, in order.** Plants and lines already under way open. The model then builds and runs the system at least cost for that year, within the limits below. It doesn't see the future, except that gas plant owners count the announced rise in the carbon price. Then each coal owner decides, and new lines start.
4. **Coal, unit by unit.** An owner closes a unit after two years of losses bigger than it will bear: none for merchants, $30 a kilowatt for investor-owned utilities, $40 for public power, $10 with the plan's refinancing. No unit closes by choice while federal hold orders last (to January 2029), or where the region would run short. Newer units may switch to gas or add carbon capture if that pays.
5. **Lines, one by one.** 66 announced lines, plus new ones the model starts where the price gap pays for them. Each goes through planning, cost sharing, permits, equipment, construction and switch-on. The 2026 permitting law shortens stages and makes fewer lines stall, as far as agency staff allow (the project's own staffing arithmetic).
6. **Shared limits.** Crews, transformers and switchgear, gas turbines, and the wind industry are national. Grid connections are regional; a closed plant's connection can be reused.
7. **Policies.** 18 switches in `gridsim/policy.py`, each with its decision or provision number. With all plan policies off, the settings are exactly today's law.
8. **The clean electricity standard.** Tradable, with a $40 buy-out. Capture below 90% earns nothing.
9. **Solver.** HiGHS, open source. Linear programs of about 60,000 variables a year, solved to a corner solution, each run starting from its parent's solution so that small differences between runs mean something. The page's design mode solves a smaller version in the browser with the same solver; `tests/test_web.py` checks they agree.

## What the simulator can't show

- Voltage, stability, or what happens in seconds after a fault. The lights "staying on" means supply meets demand.
- Congestion inside a zone. Reported waste of wind and solar in Texas, the Plains and California is folded into output, not shown as waste.
- Contracts. Take-or-pay coal and pipeline contracts explain most of the regional misses in 2025.
- Plant crews, spare parts and fuel piles for coal units that hardly run. It lets a unit stand by for years and still start in a storm.
- Household bills by income, the dividend, the border charge and industry's side of the carbon price. Those are in the project's energy and household models.
- Alaska, Hawaii, Puerto Rico and the territories, hour by hour.
- Full power costs. It adds up fuel, upkeep and payments on what is built after 2025, not older plants and wires.

## Main results, version 0.2.0

| | 2026 | 2030 | 2035 | 2040 | 2050 |
| --- | --: | --: | --: | --: | --: |
| Today's law: clean share | 43% | 49% | 57% | 64% | 67% |
| Today's law: power plant CO2, Mt | 1,503 | 1,485 | 1,293 | 1,125 | 1,038 |
| Today's law: coal open, GW | 164 | 139 | 110 | 99 | 92 |
| Adopted plan: clean share | 43% | 49% | 65% | 87% | 95% |
| Adopted plan: power plant CO2, Mt | 1,503 | 1,489 | 729 | 303 | 133 |
| Adopted plan: coal open, GW | 164 | 139 | 92 | 0 | 0 |
| Plan with the December 23 choices: clean share | 43% | 49% | 66% | 87% | 95% |

These are this model's own answers, not results of record. The December 23 choices (one connection queue outside the grid operators, the 35 GW layout Espen chose, data centers turning down first) are not yet in the plan's official text, so they are a test and not part of the adopted plan here. The rule that data centers bring new clean supply isn't modeled, and Texas is assumed to accept the offer.

## Known weak points

- **How fast regions can connect plants** is the assumption that matters most. Growth of 6.4% a year is the 2005-2025 record; the permitting law's extra, up to 4 points in regions with a grid operator, is a judgment. Started from 2015, the same rule gives 50 GW a year nationally for 2023-25 against 44 in fact, and misses region by region: it allows Texas 6 where 10 opened. In 2015 the known trend was only 2.0%.
- **The Mid-Atlantic may look too easy.** Its December 22, 2026 auction came up 16.3 GW short for 2029-30; the model shows no shortage there.
- **The year-by-year view.** Real developers look ahead. The model tends to build a little late and to hold on to old plants.
- **Existing wind, solar and batteries** are replaced in place at the end of their lives, at full cost.
- **The 2025 test and the forward years differ.** The test adds plant start-up limits, coal that runs whatever the price, and running reserve. The forward years leave them out so that hundreds of runs can finish; at 2025 gas prices the forward model makes 755 TWh of coal power against 739 recorded.
- **Pairs of policies.** 53 pairs were run, to 2040. The rest involve a policy that changes little alone.
- **Lines** are drawn as point-to-point links with typical lengths and dates. The stall draw is fixed, so runs can be compared, but any one modeled line is an illustration.
- **State prices and the federal carbon price.** The higher applies. The law's crediting rule isn't written yet in that detail.

## Tests

Results, including the failures, are in `data/results/` and on the page under "How sure". Two independent reviews of version 0.1 found 12 model errors and 19 policy mismatches; all were fixed or are stated (`data/results/review.json`). In short: 2025 national output by fuel is within 5% for every major fuel, CO2 within 1%; five regional fuel totals miss the 15% mark, each with a reason.

## Version

0.2.0, December 23, 2026. Changes from 0.1.0: connection growth from the 2005-2025 record (6.4% a year, was an assumed 5%); the permitting law's connection rules only where its signed text applies them; long storage starts storm weeks full; tests of the December 23 choices and of faster connections; a region-by-region comparison with the regional design. Built from public data and the project's files; the regional design is main `6fe58e7` or later.
