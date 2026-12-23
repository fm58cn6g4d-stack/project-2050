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

## Known weak points

- **How fast regions can connect plants** is the assumption that matters most and has the least evidence: 5% growth a year under today's rules, up to 4 points more from the permitting law.
- **The year-by-year view.** Real developers look ahead. The model tends to build a little late and to hold on to old plants.
- **Lines** are drawn as point-to-point links with typical lengths and dates. The stall draw is fixed, so runs can be compared, but any one modeled line is an illustration.
- **State prices and the federal carbon price.** The higher applies. The law's crediting rule isn't written yet in that detail.

## Tests

Results, including the failures, are in `data/results/` and on the page under "How sure". In short: 2025 national output by fuel is within 5% for every major fuel, CO2 within 1%; five regional fuel totals miss the 15% mark, each with a reason.

## Version

0.1.0, December 23, 2026. Built in one session from public data and the project's files at main `e109e7d`.
