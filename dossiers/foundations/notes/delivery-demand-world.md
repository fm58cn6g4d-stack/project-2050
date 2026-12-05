# Can the trades keep up with the energy build? The delivery model on the demand world

Role: findings for Espen on `DEC-2026-12-04-49`: the delivery-capacity model (`MOD-delivery` 0.10.0) run on the energy model's demand-world build (`MOD-energy` 0.2.2), to test whether electricians, line workers and the other building trades keep up with the build ramp in `DEC-2026-12-04-47`. Status: exploratory, December 5, 2026. Books nothing. The model's results of record are unchanged; this is the new `demand_world` scenario in `models/tools/delivery/results.json` (code: `models/tools/delivery/demand_world.py`; recorded run `RUN-delivery-2026-12-05-c`).

**Whole budget first (unchanged):** FY2040 deficit $2,303.8 billion (4.25% of GDP); public debt 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`DEC-2026-12-03-01`). Nothing here moves a booked figure.

## The short version

1. **Electricians keep up.** In the central case they are short in one year only, 2031, by about 4,000 (a tenth of what the plan needs that year), when the build steps up from 71 to 81 GW. From 2032 the plan's training adds more electricians than the ramp needs. Training a year early (`DEC-2026-12-04-47`) closes 2031. This answers the Fable review's worry that electricians would run short from about 2033 (`fable-energy-review.md`, part 3): they don't, on the central reading.
2. **Line workers do not keep up, and they are now the binding trade.** Today there are about 132,000. The plan's own grid build needs about 26,000 more than trend by 2035 and 31,000 by 2036. Only about half can be trained in time: short every year 2031-39, peaking at about 15,000 in 2036. Counting the extra grid work current law already brings (the permitting law, BAAJA, and data-center load), the need is about 61,000 in 2035 and 68,000 a year from 2036, and three-quarters of it cannot be met: about 47,000 short in 2035 and 52,000 in 2036.
3. **The other construction trades fit, but only just.** The demand world adds about 160,000 construction jobs at the peak over the results of record (607,000 in 2035 against 447,000), all of it the faster power and grid build. Growth needed rises from 1.7 to 2.0 points a year above trend, right at the ceiling. Counting current law's grid work too, they are short in 2031-32 (about 49,000, then 25,000).
4. **For the 70% and 75% figures, the line workers decide it.** If transmission can grow only as fast as line workers can be trained, and current law's own grid work has to be staffed from the same pool, 2035 clean power falls from 73% to **67%**, below the 70% plan figure, and the build reaches only about 76 GW a year in 2035 instead of 135. Early training plus larger apprenticeships brings it back to just under **70%** (69.6%, 93 GW): the plan figure with no cushion. If someone else staffs current law's grid work, 2035 stays at 73%.

## By year (central case, thousands of workers above trend)

"A" is the plan's own build above current law, the model's usual method. "B" also counts current law's own grid build above today's pace (2026), because the trend (BLS's projection) staffs only about today's level of work. Electricians read almost the same either way.

| Year | Wind and solar built (GW) | Electricians: needed / can add / short | Line workers (A): needed / short | Line workers (B): needed / short | Other construction short (A / B) |
| --- | --- | --- | --- | --- | --- |
| 2029 | 61 | 0 / 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 2030 | 71 | 16 / 17 / 0 | 2 / 0 | 9 / 7 | 0 / 0 |
| 2031 | 81 | 39 / 35 / **4** | 7 / **3** | 28 / **24** | 0 / **49** |
| 2032 | 94 | 48 / 53 / 0 | 12 / **6** | 42 / **35** | 0 / **25** |
| 2033 | 108 | 59 / 72 / 0 | 17 / **9** | 49 / **40** | 0 / 0 |
| 2034 | 124 | 70 / 92 / 0 | 21 / **10** | 55 / **44** | 0 / 0 |
| 2035 | 135 | 74 / 112 / 0 | 26 / **12** | 61 / **47** | 0 / 0 |
| 2036 | 143 | 70 / 133 / 0 | 31 / **15** | 68 / **52** | 0 / 0 |
| 2037 | 143 | 63 / 155 / 0 | 29 / **11** | 68 / **49** | 0 / 0 |
| 2038 | 143 | 69 / 178 / 0 | 28 / **6** | 68 / **46** | 0 / 0 |
| 2039 | 143 | 71 / 202 / 0 | 26 / **2** | 68 / **44** | 0 / 0 |
| 2040 | 122 | 54 / 226 / 0 | 25 / 0 | 68 / **41** | 0 / 0 |

The energy model's demand world builds 71 GW of wind and solar in 2030, 108 in 2033 and 135-143 from 2035, close to the goals of 70, 110 and about 140 (a test keeps the two within 10%).

**The range.** In the favourable case (fewer workers per megawatt, the high growth ceiling) nothing is short on reading A, and line workers are still short on B (about 15,000 at the peak). In the stress case (more workers per megawatt, the low ceiling) electricians are short every year from 2030, about 106,000 at the peak, and line workers 45,000 (A) to 108,000 (B): that is the slow-ramp world in which the energy model already puts 2035 at about 64%.

## What closes the gap

Growth needed is in points a year above trend; the central ceiling is the fastest the trade has grown before, as the model reads history (electricians 2.0, line workers 1.5, construction 2.0; high ends 3.0, 2.5, 3.0).

| Lever | Electricians | Line workers (A) | Line workers (B) | Other construction (B) |
| --- | --- | --- | --- | --- |
| As planned (training from 2030) | 4,000 short in 2031 (needs 2.2) | 15,000 short in 2036 (needs 2.9) | 52,000 short (needs 9.7) | 49,000 short in 2031 |
| Training a year early (2029; `DEC-2026-12-04-47`) | **closed** (needs 1.5) | 12,000 short | 49,000 short | **closed** |
| Training two years early (2028; the 2027-28 exception) | closed (needs 1.1) | 10,000 short | 47,000 short | closed |
| Larger apprenticeships (the high ceiling) | **closed** | 3,000 short | 40,000 short | **closed** |
| Early training and larger apprenticeships | closed | **closed** | 36,000 short | closed |

- **Electricians and the other trades:** early training alone does it. The plan already has the tools: apprenticeship money (LAB-8) and the on-ramps (LAB-10) from FY2030; moving their first intake into 2029 is the "early training" goal Espen set.
- **Line workers, plan's own build (A):** it takes both, starting in 2029 and growing line-worker training about as fast as the trade has ever grown, then holding that pace for a decade. That is a named, funded line-crew program inside LAB-8, not just a share of general apprenticeship money. `DEC-2026-12-04-22` already moves line-crew training into 2029-30; this says how big it has to be.
- **Line workers, whole ramp (B):** no lever in the plan closes it. The growth needed (about 7 to 10 points a year above trend) is several times anything on record. Something else has to give: transmission grows more slowly than the energy model assumes, more of it is reconductoring and upgrades in existing rights-of-way (which use fewer new-line crews), or crews come from outside the trade (utility distribution crews, Canada). The model does not count any of those.
- **Care and construction (#577).** Care and the building trades hire from different pools, so the demand world does not take workers from home care or child care. What it does is use up the construction trades' last margin, which #577 found already tight with housing and transportation (1.7 points against 2.0). The construction price flag stays "raised" and now has no room left: a slip in housing or transportation hiring would show up as higher bids on the grid and power lines.

## What it means for 70%, 75% and the ramp

- **Electricians do not threaten the ramp.** The energy model's own workforce limit (15% a year growth of the wind and solar workforce from 2030) is consistent with the delivery model's electricians, given early training.
- **Line workers threaten the 70% figure only if current law's grid work competes for them.** The energy model has the grid growing about 4% a year from 2036 in the plan, about four times today's pace and close to the 2013 record of 3,980 miles of high-voltage line, held every year. Current law alone, with BAAJA and data-center load, grows the grid about 2.7% a year by 2035.

| The energy engine rerun with transmission held to what line workers can staff | 2035 clean power | Wind and solar built in 2035 | 2040 clean power |
| --- | --- | --- | --- |
| The demand world as modeled (no line-worker limit) | 73% | 135 GW | 95% |
| Reading A, training as planned | 73% | 119 GW | 94% |
| Reading A, early training and larger apprenticeships | 73% | 135 GW | 95% |
| Reading B, training as planned | **67%** | 76 GW | 84% |
| Reading B, early training and larger apprenticeships | **70%** (69.6%) | 93 GW | 90% |

- **The 70% plan figure** holds if the plan's line-crew program is large and early and current law's grid work finds its own crews. If both compete for the same crews, it falls to 67%, and the levers bring it back only to about 70%, with none of the 3-point cushion `DEC-2026-12-04-46` was chosen for.
- **The 75% goal** needs the two-year head start and a favourable ramp (`DEC-2026-12-04-46`). It also needs line workers on the favourable side: on reading B no lever gets there.
- **The ramp goal of 110 GW in 2033 and 140 from 2035** is out of reach on reading B (74-86 GW in 2033), because the grid cannot connect the projects. On reading A it holds once training is early and large.
- **Decided: a named line-worker training goal.** Espen said yes on December 5 (`DEC-2026-12-05-01`): about 30,000 line workers above trend by 2036, with training from 2029, beside `DEC-2026-12-04-47`'s goals (about 2.5-3 points a year above trend, roughly the trade's best pace held for a decade). Treat 70% as at risk if the national line-worker count is not growing at about that pace by 2031. It books nothing here.

## How it was run, and what to be careful of

- **The build is read from the energy model, not set by hand.** `demand_world.py` runs MOD-energy's engine on `baaja_run.py`'s cases `decided_L` and `cl_L` (Path L, the decided set and 2029 current law, every demand mechanism on) and writes `demand_world_build.csv`. A test fails if the file no longer matches the engine. The worker counts per megawatt and per dollar, the trade shares and the growth ceilings are the model's own (`parameters.csv`); only the power and grid build change. Housing, transportation and heat pumps keep the results of record's paths.
- **2029.** The demand world has developers building ahead of the law in 2028-29 (61 GW in 2029 against current law's 30). Like the results of record, the model counts the plan's own need from 2030 and leaves 2028-29 to the industry's own hiring, which the energy model assumes grows 10% a year.
- **2031's electrician gap partly comes from method.** The model counts half of 2030's build (programs open during the year), so 2031 looks like a jump. A smoother start would spread it.
- **Line workers are the least certain input.** Transmission workers are counted from dollars ($30 billion a year at today's pace, 2.5 on-site workers a year per $ million, 30% of them line workers) scaled by the energy model's growth in high-voltage lines. Lower-voltage and replacement work may not scale that way, so reading B is an upper bound. Even so, the plan's own build (reading A) is short.
- **Not counted:** wages pulling workers in from other trades faster than history, productivity gains in line work, crews from abroad, and data-center construction's own pull on electricians (it would make electricians tighter).

## Carried items

- **Clean-power change events and the January 2031 carbon fee (#588): confirmed.** The events in `models/tools/delivery/change_events.csv` match `dossiers/clean-power/5-delivery.md`: the first dividend October-December 2030; the price, the quarterly dividend and the excise-return line from January 1, 2031; the first excise returns in April 2031. The test that each event quotes its source line passes.
- **The democracy act's grants event: updated.** With #592 on main, DEM-11's first grants to election offices move from "spring 2030 the outer date" to the 2029 working enactment (`DEC-2026-12-04-45`), within 60 days of it. Election offices now carry one major change in 2029 and three in 2030 (was four), and stay high in 2030.

## For the board

- **Done:** MOD-delivery 0.10.0, the demand-world scenario (`demand_world`); this note. Books nothing; results of record unchanged.
- **Next:** write the line-worker goal (`DEC-2026-12-05-01`) into the labor dossier's apprenticeship line (LAB-8) and the clean-power goals; when the demand world becomes the energy model's results of record (`DEC-2026-12-04-48`), make it the delivery model's build path too.
- **Open questions for Espen:** none.
