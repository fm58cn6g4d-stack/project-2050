# Grid simulator: changelog

Role: the version history of `MOD-grid`, newest first. Status: current.

## Since 0.6.1

No existing run changed. The population model is now in the repository (`models/tools/population`), so the "outside the project repository" label is gone. `gridsim/held.py` repeats the plan with supply chains held to growth they have shown before: 2035 is 72.8 to 74.4% clean, against 74.2%. `gridsim/crews.py` lets building crews grow every year, as the energy model does: 2030 rises from 56 to 81 GW of new wind and solar, so the main runs are probably too low that year. `gridsim/reform.py` tests a permitting law that keeps connection studies faster for good, and agreements that get built less often. `gridsim/orders.py` tests early wind turbine orders, which aren't in the plan: they bring wind forward but hardly change the total built. One new check run asks whether Florida's shortage rests on one source for state populations (`gridsim/people_states.py`); it doesn't. The Southeast's loss near trains is no longer presented as a finding, because it depends on which lines the draft network counts as hourly. `tests/yearly.py` now lists batteries and long storage apart; `yearly.csv` had added them together under batteries. New: what wind and solar earn beside the average price (`tests/solar_value.py`, `data/results/solar_value.json`).

**What holds building back, in any combination** (`gridsim/drivers.py`, `gridsim/drivers_decided.py`, and a Building tab): how crews are hired, a new limit on line workers, what the permitting law does, and how many agreements get built. With the line-worker goal decided on December 29, 2026 (about 70,000 above the trend by 2036), the plan builds 80, 126 and 117 GW of wind and solar in 2030, 2033 and 2035 and is 72.2% clean in 2035. If line workers grow only at about their best past pace, that is 28, 94 and 108 GW and 66.9%.

**The Northwest without the four lower Snake River dams** (`gridsim/dams.py`, `etl/x5_snake_hourly.py`): what they make in cold spells, a cold and dry January week with and without them, the cheapest replacements, and the whole plan without them from 2037. National clean power doesn't move; costs rise by about $0.5 billion a year.

**Also new, apart from the main runs:** power and second supplies for the high-speed rail lines (`gridsim/rail.py`); how past federal lists of planned plants turned out (`etl/x4_list_record.py`); and a test of whether more long lines raise what wind and solar earn (`tests/solar_value.py lines`): 25% more cuts solar's shortfall by 6 to 13% in the plan and wind's by about 19%.

## 0.6.1 (2026-12-29)

No run and no result of the main cases changed.

- **Demand that follows where people live** (`gridsim/people.py`), from the project's population model, whose code is stored outside this repository: fourteen separate runs, a section on the What if tab, and a finding on Florida. The main runs don't use it. The station runs use an early draft of the project's rail plan.
- **Yearly figures** of the main runs and the slow and fast sets, for the comparison with `MOD-energy` (`tests/yearly.py`, `data/results/yearly.csv`, in 2025 dollars).
- **The page's money is in 2026 dollars** (`gridsim/dollars.py`), 3.4% above the model's 2025 dollars. Announced lines keep their builders' figures, and laws keep the amounts they name.

## 0.6.0 (2026-12-28)

Espen, December 25: "treat each component of the energy future as a variable to simulate based on factors that affect it". Rates that were set in advance now come out of the simulation. All runs redone.

- **Factories, crews, equipment and connection offices** grow when one more unit a year is worth more than the capacity to make it costs, and shrink when idle (`gridsim/industry.py`, `data/industries.csv`, `tests/test_industry.py`). This replaces fixed yearly growth in wind, solar, batteries, reactors and connections.
- **Coal owners** have yearly odds of closing each unit, from its losses, age, size and owner, fitted to 2017-2025, and checked against Britain after 2015. This replaces a fixed tolerance for losses, which gave 45 GW of closings where 76 happened. The yearly limit on coal closings is gone.
- **Demand, data centers and rooftop solar** respond to the price of power. Old gas and oil plants close when they don't earn their upkeep. Young technologies get cheaper as they are built.
- **Connections** follow signed agreements, the share of them that gets built, and what upgrades cost.
- **Assumptions tab:** eight whole sets of assumptions on both today's law and the plan, and each main one alone.
- The comparison uses `MOD-energy` 0.5.0 (#798).

Results for the plan, 0.5.1 to 0.6.0: clean share in 2035 from 66% to 74%, in 2040 from 87% to 90%, in 2050 93% in both; coal open in 2035 from 95 GW to 81; payments under the clean standard over 2031-39 from about $95 billion to $11 billion. Today's law in 2035: 57% in both. The model now charges every buyer the going price when makers are full, which is about $54 billion of the plan's $246 billion cost in 2035; the page shows it.

**Refinancing loans now come with closing dates** (`DEC-2026-12-28-03`), in every run with the plan's coal loans. Loans cover 82 GW. They cut closings at the end of 2039 from 64 GW to 26, and leave the clean share, CO2 and cost about where they were. `tests/coal_dates.py` compares the plan with and without them.

**Fixed in the review of #801, with every run redone twice (December 28):**

- The clean standard's cost on power bills was a thousand times too small.
- The low and high tests of federal aid didn't change the public share of training costs.
- The going price for full factories was charged on plants already under way, announced lines and data centers, which have agreed their price, and reached each year's cost a year late.
- Coal units newly switched to gas didn't count toward the Mid-Atlantic's requirement in the year they switched.
- Coal owners giving notice early on a scheduled carbon price was part of the main runs. It has no U.S. record behind it, and Britain's record speaks against it, so it is now a variation (`coal_early`) and the main runs follow the fitted odds.
- After 2035 the model skips years, and several rules looked only one year ahead there. Old gas plants, coal decisions, learning, connections and new factories now use the real gap.
- What builders pay for extra connections, and for the short lines that tie new plants to the grid, was left out of each year's cost.
- The Mid-Atlantic's auction price wasn't on its power bills, and 2026 to 2028 used a modeled price where a real one exists.
- A later start for the tax credits still let rooftop solar and federal aid begin on time.
- Tests that loosen the building limits changed 2026 to 2028, before the plan's laws exist.
- A line opening partway through a step could be counted twice.

`tests/test_logic.py` has a check for the main ones.

Checks changed with the rules: builders may act on the carbon price from 2029, when the law exists, so the check on start dates allows that; and the test with nothing added leaves out one solver price, the worth of one more building site, that can have more than one right value.

## 0.5.1 (2026-12-25)

No run and no result of the main cases changed. Fixes from the review of #783: in the page's design mode, an old result clears when the design changes, gas plants already built can be removed (oldest first), and removing an existing plant saves its upkeep instead of its whole building cost (a plant the design itself added still comes off in full). A run that isn't fully solved can no longer be saved, a change to any committed input marks old runs as out of date, and the national demand files rebuild from named commits. A new check covers data centers that are waiting to connect. The comparison figures now come from `MOD-energy` 0.4.0, and the finding on the clean standard's payments compares them with the new booking (`DEC-2026-12-24-05`). The Bills tab has the regional check's new figures (#786).

## 0.5.0 (2026-12-25)

All runs redone, because the clean standard and state standards were charged on all the power the grid carries instead of on sales, which are 7.9% lower. That had made the standard's payments more than twice too high, and the plan too clean after 2040. Also added: a page on every power source and tool, ten runs of sources the plan holds low or leaves out, what a new clean source would have to cost, and the regional check's electric bills. The plan's payments over 2031-39 fell from $204 billion to about $95 billion, and its 2050 clean share from 95% to 93%.

## 0.4.0 (2026-12-24)

All 223 runs redone. Changes: wind on land grows from each zone's own record; no new reactors where state law blocks them, and a yearly limit elsewhere; pairs run to 2050; sets of three policies in the quick estimate; two tests of faster connections together with data center turn-down. National clean shares moved by half a point at most.

## 0.3.1 (2026-12-24)

The runs are the same as 0.3.0. Changes: a shortage in a storm week is now shared over hours and zones, so its worst hour is well defined (energy short is unchanged; worst hours fell, for example from 26 to 24 GW in the Mid-Atlantic's 2040 storm); a finding that put a 2050 shortage in Texas was wrong, it is in New York and New England; the 70% and 90% clean standard test, dropped by mistake from 0.3.0, is back; a page that compares any two runs; a test of every region without its neighbors (`gridsim/alone.py`).

## 0.3.0 (2026-12-24)

Changes from 0.2.0: PJM's own test of whether it has enough plants, with its ratings, requirement and prices; the December 23 decisions moved from tests into the plan; data center turn-down only for sites connecting after the act; tests with PJM's demand forecast and with no new gas; a page on the Mid-Atlantic shortage.

## 0.2.0 (2026-12-23)

Changes from 0.1.0: connection growth from the 2005-2025 record (6.4% a year, was an assumed 5%); the permitting law's connection rules only where its signed text applies them; long storage starts storm weeks full; tests of the December 23 choices and of faster connections; a region-by-region comparison with the regional design. Built from public data and the project's files; the regional design is main `6fe58e7` or later.
