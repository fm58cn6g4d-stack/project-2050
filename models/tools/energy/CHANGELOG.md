# Energy and climate model: changelog

Role: the version history of `MOD-energy`, newest first, under the rule in `models/schema/README.md` ("Versions"). Status: current. The model's results of record (`results.json`) carry no results header yet, so the toolkit check cannot read their version (`rc_versioned` fails, as before); this file starts the record.

## 0.8.0 (2026-12-29)

The grid grows only as fast as the plan trains line workers, and building crews train a year sooner (Espen, December 29, 2026: `DEC-2026-12-29-08`, `-09` and `-10`; `dossiers/clean-power/memos/14-line-workers.md`).

- **Added: line workers limit the grid** (`lineCrew`, `line_workers.py`). Before, the model checked building crews, equipment and sites, but took it that there were always enough line workers. Now the grid grows no faster than the workers added by the plan's goal can build: 70,000 above the BLS trend by 2036, then held there. The lines today's law brings draw on the same workers. The limit follows the goal, not the trade's past growth. The rates are the delivery model's (`models/tools/delivery/parameters.csv`, now an input).
- **Changed: building crews grow at the plan's faster pace from 2029, not 2030** (`crew_training_from`), because apprenticeships are now paid for from FY2029. New apprentices count from the first year, so 2030's gain is the upper end.
- **Range cases** move with it: built slowly, training reaches only the earlier goal of 45,000; built fast, 86,000. New cases: `lines_free` (no limit), `lines_45` and `crews_2030`.
- Both apply to the plan's cases. Current law gives the same results with the limit on.
- The staffing-path runs (`baaja_run.py`) and the delivery model's demand world, which reads them, keep the grid people would want: they measure the shortage of workers, so they don't assume it away.
- Off in `LEGACY_WORLD`, so the legacy reproduction is unchanged.
- **Results of record, the decided set, before and after:** wind and solar connected 71, 108 and 138 GW to 74, 112 and 135 in 2030, 2033 and 2035 (110 in 2035 if training reaches only 45,000 line workers, 93 if everything is slow); clean power 73% to 74% in 2035, 94% in both in 2040, 97% in both in 2050; carbon price receipts $1,131B to $1,114B over FY2030-39; the standard's payments $29B to $19B ($7B to $8B built fast, $209B to $161B built slowly); credits $1,182B to $1,196B.
- **Booked with this version:** the rows that read the model (`dossiers/clean-power/6-cost.md`, part 6, 6l).
- **Benchmarks:** no result changes between pass and fail.

## 0.7.0 (2026-12-29)

Factories and wind developers grow with demand, and solar takes up demand that wind can't meet (Espen, December 29, 2026: `DEC-2026-12-29-04` and `-06`; `dossiers/clean-power/memos/12-wind-factories.md` and `13-solar-fills-in.md`).

- **Changed: turbine and module factories no longer grow at a fixed rate** (`makers`, `makers.py`). Wind makers grew 15% a year, 20% with the credits, however many turbines were wanted. Now makers add capacity when what buyers would pay for one more unit, times the years of orders they can count on, is worth more than the plant costs; new plants open after a lead time and idle ones close. The rule and its numbers are the grid simulator's (`models/tools/grid/data/industries.csv`, now an input). What buyers would pay comes from this engine's own demand. The response is held to the range it was fitted on, U.S. wind in 2004-2012.
- **Added: wind developers have a limit of their own,** from what 55 areas have built before, pooled into one national figure. Permitting reform halves the time leases and permits take.
- **Fixed: solar takes up demand that wind can't meet** (`fillIn`, `solar_fills_in`). When turbines are short, wind gets dearer until buyers want no more than can be built, and solar competes for the rest. Before, unmet wind demand went only to gas, carbon capture and nuclear.
- Both are off in `LEGACY_WORLD`, so the legacy reproduction is unchanged. New cases: `makers_fixed` (the factory rule before), `makers_slow` and `fill_off` (solar as before).
- **Results of record, the decided set, before and after:** wind and solar connected 63, 96 and 111 GW to 71, 108 and 138 in 2030, 2033 and 2035 (123 in 2035 if factories are slow); clean power 69% to 73% in 2035, 93% to 94% in 2040, 97% in both in 2050; carbon price receipts $1,211B to $1,131B over FY2030-39; the standard's payments $62B to $29B ($60B to $7B built fast, $200B to $209B built slowly); credits $1,120B to $1,182B.
- **Booked with this version:** the rows that read the model (`dossiers/clean-power/6-cost.md`, part 6, 6k).
- **Current law doesn't change:** investors there want less wind than can be built.
- **Monte Carlo:** its draws of the fixed growth rates no longer matter, so its range leaves out how fast factories respond.
- **Benchmarks:** no result changes between pass and fail.

## 0.6.0 (2026-12-29)

Solar is charged for the batteries built with it.

- **Fixed: a cost left out of solar's choice** (`battShare`, `solar_battery_share`). The engine builds about 0.35 GW of batteries with each GW of solar, and counts what they add to solar's value. But builders compared solar with other plants without the batteries' cost, so solar looked too cheap, and more solar brought more batteries that made it look better still. By 2050 a new solar plant earned 100% of the average price with solar at 55% of generation. Solar's cost now includes its batteries, less what a gas turbine giving the same firm capacity would cost. Power costs and prices always counted the batteries; only the choice left them out. Evidence and tests: `dossiers/clean-power/regional/solar-value.md`.
- Off by default and in `LEGACY_WORLD`, so the legacy reproduction is unchanged. The case `batt_free` keeps the old rule.
- **Results of record, the decided set, before and after:** clean power 71% to 69% in 2035, 94% to 93% in 2040, 99% to 97% in 2050; net greenhouse gases 41.3% to 40.5% below 2005 in 2035, 55.9% to 55.6% in 2040; carbon price receipts $1,170B to $1,211B over FY2030-39; the standard's payments $42B to $62B ($21B to $60B built fast, $205B to $200B built slowly); credits $1,177B to $1,120B. Coal closings barely change.
- **Current law:** clean power 54% to 55% in 2035, 59% in both in 2040, 74% to 67% in 2050 (the grid simulator, `MOD-grid` 0.6.0, has 67%).
- **Building fast no longer changes much.** Solar is now limited more by what it earns than by how fast it can be built, so the fast case is close to the middle one.
- **Benchmarks:** no result changes between pass and fail.
- **Booked with this version:** the rows that read the model (`dossiers/clean-power/6-cost.md`, part 6, 6j).

## 0.5.0 (2026-12-25)

Owners and builders react to the law, not before it (Espen, December 25, 2026: "fix the issues wherever they appear", and "make sure we're able to simulate power plant owner behavior").

- **Fixed: investors acted on the plan from 2026.** The engine's owners and builders averaged the carbon price over the next ten years, starting before the plan could be law, so 105 GW of coal closed in 2026-29. `lawYear` (2029) stops that, for power plants and for road fuels. `credence` (off) tests owners who doubt that the later price will last.
- **Added: coal owners decide unit by unit** (`coalUnits`, `coal_owners.py`), in place of one rule for the whole fleet. Each year each owner compares a unit's earnings, at the carbon price expected over the next five years and with what firm capacity is worth, with its running and upkeep costs. The yearly odds of closing by age, size and owner are fitted to the 803 units open in 2015, 101 GW of which closed by 2025 (`coal_history.py`). Large losses raise the odds until every owner gives notice. The slope is set from Britain after its 2015 carbon price. There is no yearly ceiling. Firm capacity's value is paid on the 80% of a unit that counts as firm, for coal and for switched units alike; the fitted odds use energy earnings less upkeep, with no capacity term, so this doesn't change the fit. Its need counts next year's data-center load, as the builders' does. Announced dates count, at the rate owners have kept them while federal hold orders last.
- **Added: switching to gas is a cost decision** (EPA's conversion costs and its plant-by-plant gas line costs, 5% more fuel per MWh, a third less upkeep, and the clean standard's price on its gas power; its yearly capital and upkeep reach power costs like every other build; switched units run and count toward firm capacity as their own plant type, `cg`, and close where a policy ends their gas), and CLI-11.07's loans bring utilities' closings forward (`coalRefi`).
- **Changed: the minimum solar and wind build fades from 2035 to 2045** (`floorFade`). It stands for state mandates and signed contracts. It moves current law only.
- **Fixed: factory and crew growth no longer jumps** (`kSmooth`). Capacity to build wind, solar, reactors, capture plants and long-duration storage grew by a full step in a year above 85% of use and not at all below it. A tiny change in coal closings could move wind building by about 15% for good, and the credits by about $12 billion over FY2030-39. Growth now rises by degrees around the same mark.
- All are off by default and in `LEGACY_WORLD`, so the legacy reproduction is unchanged.
- **Results of record, the decided set, before and after:** net greenhouse gases 28% to 23% below 2005 in 2030, 43% to 41% in 2035, 56% in both in 2040; clean power 74% to 71% in 2035, 95% to 94% in 2040; carbon price receipts $1,081B to $1,170B over FY2030-39; the standard's payments $15B to $42B ($21B built fast, $205B built slowly); credits $1,196B to $1,177B; the dividend $403 to $434 an adult in 2035. Coal left open in 2035 goes from none to 99 GW, making 25 TWh; 77 GW closes only when the 2040 rule takes effect. About 32 GW switches to gas, against 23 GW without the loans, or if the loans don't reach switching units.
- **Benchmarks:** BL-1 now fails, 5.4% above AEO2026 in 2030 against a 5% tolerance (4.6% in 2035, 1.5% in 2040). BL-1m, the same with EIA's assumption that every announced coal date is kept, passes. BL-2 now fails just below Rhodium's range. EP-3 improves: coal falls 46% in the price's first year, against 51% in EPS (it was 83%).
- `models/tools/grid/data/coal_units.csv` is now an input. New files: `coal_owners.py`, `coal_history.py`, `coal_history.csv`, `coal_gas_line.csv` (EPA table 5-22, prepared by the grid simulator session).

## 0.4.0 (2026-12-24)

BAAJA in every case, and the clean standard on sales (Espen, December 24, 2026: "BAAJA should be accounted for in every possible future, since it is now law").

- **Changed: BAAJA (P.L. 119-155) is in the baseline of every case**, with the demand world that goes with it: agencies re-staffed on Path L, plants built at the central pace. The settings moved from `baaja_run.py` to `baaja_world.py`, which `model.py` reads too. The old permitting-package cases (`cl_permit`, `decided_permit`, `permit_bld_hi`) are gone; new range cases vary how the law is carried out: `decided_slow`, `decided_fast`, `decided_pathE`, `decided_hiload`. The benchmark runs matched to outside models keep their own settings.
- **Fixed: the clean standard was charged on generation.** CLI-3A.01 sets a share of suppliers' *sales*. `ces_sales_ratio` (0.921, sales over generation in 2025) turns the law's 80% and 100% into 74% and 92% of generation. The ratio was computed by the grid simulator's session and held constant to 2050.
- **Results of record, the decided set, before and after:** clean power 73% to 74% in 2035, 87% to 95% in 2040; energy CO2 40% to 41% below 2005 in 2035; retail price 15.5 to 15.6 cents in 2035; carbon price receipts $1,167B to $1,081B over FY2030-39; the standard's payments $167B to $15B ($0B built fast, $172B built slowly) and $42B to $0B in FY2040; credits $1,023B to $1,196B; the dividend $412 to $403 an adult in 2035. No benchmark's result changes.
- Results are not comparable with earlier versions' case by case: every case, current law included, now has BAAJA and the demand world.

## 0.3.0 (2026-12-23)

Two fixes to the results of record, booked together so the figures move once.

- **Fixed: the plant credits came off retail prices twice.** `capNew` already nets the solar, storage and reactor investment credits out of plant costs; `retailNetCredits` then subtracted the same credits again as cash in the year they were paid. It also subtracted the grid program's spending, the transmission credit, and fusion and hydro money, whose costs are in no retail price. With `creditsOnce`, only wind's production credit is subtracted. The plan's price in 2031 had read below current law; it is now about 0.2 cents above.
- **Fixed: existing plants missing from firm capacity (`RF-053`).** `firmBase` adds 59 GW: hydro and other small plants at peak above their yearly average (15), pumped storage (20) and oil plants (24). The engine had started 2025 short by about that much and filled the gap with batteries. Cause and test: `dossiers/clean-power/regional/storage.md` (#767).
- Both options are off by default and in `LEGACY_WORLD`, so the legacy reproduction is unchanged.
- **Results of record, the decided set, before and after:** clean power 73% in both in 2035, 88% to 87% in 2040; energy CO2 41% to 40% below 2005 in 2035; net greenhouse gases 43% to 42%; retail price 14.9 to 15.5 cents in 2035 (current law 14.3 to 14.1); carbon price receipts $1,139B to $1,167B over FY2030-39; the standard's payments $157B to $167B; credits $1,030B to $1,022B; the dividend $403 to $412 an adult in 2035. Households, net on the carbon channel in 2035, lowest fifth first: +97, +82, +6, -183, -822 to +80, +62, -4, -184, -788.
- **BAAJA runs:** the plan's 2035 clean power 74% on both paths (was 73%). The delivery model's build path (`demand_world_build.csv`) follows.

## 0.2.3 (2026-12-05)

- **Fixed: the transmission response read generation replacing retired coal as load growth** (Codex on #595). The response's load pressure (`txDemand`, `pl`) now uses new electricity use only (base growth, the engine's vehicles and heat pumps, data centers); the generation that replaces retiring coal still counts toward what is built, as before. The response's ceiling, rechecked against RFF, stays at 4 points: BAAJA in current law gives +31% by 2041 at high demand (was +32%; RFF +30%) and +14% at the engine's demand (was +21%). Lever notes in `models/tools/delivery/baaja_paths.csv`.
- **Results:** results of record unchanged (only the engine's code hash). BAAJA runs: the plan's clean power unchanged (73.2% in 2035 on Path L, 94.6% in 2040; 80% in 2037), standard's payments $117.5B over FY2030-39 (was $117.5B), transmission added in 2026-35 22.8 TW-miles (was 22.9). Current law grows less transmission: 16.2 TW-miles in 2026-35 on Path L (was 18.2), 1.6 times the 2020 system by 2050 at central demand (was 1.8). Without the grid statute and builder, Path L's 2035 is 73.6% (was 73.2%), so those provisions now read about -0.4 points in 2035 (from about 0), within the noise of the line ceiling.

## 0.2.2 (2026-12-04)

- **Fixed: the builder's spending did not follow its start year** (Codex on #588). With `gridStart` set, the builder's yearly spending (`gpCost`) now runs ten years from its start, as its construction does; without it, 2030-39 as before. The results of record do not set `gridStart`, so they are unchanged (only the engine's code hash in `results.json` and `results.md`). In the BAAJA runs, which set it (Path E 2030, Path L 2031), Path L's builder spending moves a year later. Test: `test_energy.py`, "builder spending".
- **Results:** results of record unchanged. BAAJA runs: clean power unchanged (73% in 2035 on both paths); only the credit outlays move, by the builder's spending in its first and last years.

## 0.2.1 (2026-12-04)

The Fable review of 0.2.0 (`dossiers/foundations/notes/fable-energy-review.md`). Results of record unchanged (only the engine's code hash); every change below is in the demand world's options and the BAAJA runs.

- **Fixed: siting was counted twice, and the 2026 ceiling sat below the measured build.** 0.2.0 cut the wind and solar ceiling by a siting share (85% rising to 93%). The engine's attrition (`attr`, a third of queue projects, from the same LBNL survey) already holds siting losses, and the pool of ready projects is two to four times the ceiling in every year from 2029, so crews and equipment are never idle for want of a sited project. The result was a 2026 ceiling of 38.6 GW; EIA's inventory shows 28.8 GW built in January-October 2026, heading for 41-49 GW. The ceiling is now the smaller of equipment and workforce alone (46 GW in 2026). Siting acts on the pool of ready projects (new engine option `siteShare`).
- **Fixed: productivity counted only from 2030.** The workforce path added 3% a year of productivity from 2030 but none in 2026-29. It now counts in both periods (7% headcount plus 3%: 10% a year, range 6-14%). IREC: solar jobs rose 12% over 2019-24 while yearly installations rose 286%.
- **Updated: data centers follow LBNL's 2025 update** (June 2026): 192 TWh in 2024, 464 in 2028, 649 in 2030 (range 521-843), then the assumed growth. 0.2.0 used the 2024 report's range and reached 527 TWh in 2030, now LBNL's low end. About 47 GW more average load in 2030 than in 2025 (0.2.0: 31 GW).
- **Fixed: the builder's new lines credited before they exist.** New policy option `gridLines` (the delivery model's first-line year): the builder's transmission growth and curtailment relief wait for it; its connection access in existing rights-of-way still starts with the builder. Used in every BAAJA case. The results of record still credit the lines early (about 0.8 points of 2035 clean power in a hand-set run); changing that would move the booking, so it is flagged, not changed.
- **Fixed: next year's peak left out data-center growth** when planning firm capacity (`dcLoad` only). Small effect.
- **New sensitivity option `curtThr`:** the wind and solar share at which output starts to be wasted (default 0.42). The engine is one region and shows no curtailment until about a 60-70% share with its storage; CAISO, ERCOT and SPP already curtail 4-10% at shares near 35%.
- **New checks:** the 2026 ceiling against EIA's measured build (`ws_2026_jan_oct`, `ws_jan_oct_share` in `demand_response.csv`), and tests for each change. Reference cases keep 0.2.0's forms visible in `baaja_results.md`.
- **Results:** the plan's 2035 clean power is 73% on both paths (0.2.0: 69%), 95% in 2040, with 80% reached in 2037. Step by step: 69% as built; 67% with LBNL's update alone; 70% with siting out of the ceiling; 73% with productivity from 2026. Range 64-79% as the build constraints move, 67-80% as data-center load moves. The standard's payments are about $118 billion over FY2030-39 (booked: $163 billion; 0.2.0: $193 billion). Nothing is booked.

## 0.2.0 (2026-12-04)

- **The demand world** (the lead's brief of December 4, at Espen's request: "more responsive to demand in general, for transmission and more"). Six engine options, each off by default, so the results of record do not move. Each has its inputs in a file, a labeled basis, a validation source and a test (`test_energy.py`). The design note is `dossiers/foundations/notes/energy-demand-response.md`.
  - `txDemand`: transmission growth answers the queue backlog, curtailment, load growth and the clean standard's shadow price, up to a ceiling that grows with the permitting law's strength, under a line-mile ceiling. Levers are in `models/tools/delivery/baaja_paths.csv`.
  - `dcLoad` and `dcElast`: data-center use follows its own path (LBNL's 2023 and 2028 figures, then assumed growth) on top of base growth without data centers (`demand_response.csv`).
  - `icCong`: interconnection studies slow as the queue grows against the grid's yearly connections, calibrated to LBNL's 2015-25 history; BAAJA's automated studies offset part of it.
  - `stCurt`: storage built with solar rises with curtailment.
  - `vreCap`: a ceiling on yearly wind and solar connections, built from named, sourced constraints: equipment supply, workforce and siting, counting utility, developer, union and state action from 2026 and the plan's from 2029 (Espen, December 4). A history-based ceiling is kept as a reference case only.
  - Two earlier options from the BAAJA paths: `permitPath`, the law's strength by year, and `gridStart`, which now moves the builder's transmission ramp as well.
- **Runs:** `baaja_run.py` runs every BAAJA case in the demand world and adds a step-by-step table and sensitivities.
- **Results:** results of record unchanged (only the engine's code hash in `results.json`). In the BAAJA runs, the plan's 2035 clean power is 69% on both paths (range 61-78% as the build constraints move; 71% and 73% with the plan's orders and training started one or two years early), against 82% with transmission alone responding and 79% with the hand-set effect. 80% arrives in 2037. The equipment and workforce ramp binds first.

## 0.1.0 (before December 4, 2026)

- The model as built in step M4 (`README.md`, `MODEL-CARD.md`), without a changelog.
