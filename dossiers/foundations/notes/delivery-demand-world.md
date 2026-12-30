# Can the trades keep up with the energy build? The delivery model on the demand world

Role: findings for Espen on `DEC-2026-12-04-49`: the delivery-capacity model (`MOD-delivery` 0.10.0) run on the energy model's demand-world build (`MOD-energy` 0.2.3), to test whether electricians, line workers and the other building trades keep up with the build ramp in `DEC-2026-12-04-47`. Status: exploratory, December 5, 2026. Books nothing. The model's results of record are unchanged; this is the new `demand_world` scenario in `models/tools/delivery/results.json` (code: `models/tools/delivery/demand_world.py`; recorded run `RUN-delivery-2026-12-05-f`). The section "What moved with MOD-energy 0.2.3" gives the before and after.

**Whole budget first (unchanged):** FY2040 deficit $2,303.8 billion (4.25% of GDP); public debt 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`DEC-2026-12-03-01`). Nothing here moves a booked figure.

> **Update, December 29, 2026, latest (`MOD-energy` 0.8.0).** Espen raised the line-worker goal to about 70,000 above trend by 2036 (`DEC-2026-12-29-08`), and the energy model now lets the grid grow only as fast as those workers can build it (`-09`). Building crews train from 2029 (`-10`). The plan connects 74, 112 and 135 GW in 2030, 2033 and 2035, and clean power is 74% in 2035. If training reaches only the earlier 45,000, 2035 is 110 GW and 71%. The delivery model's own `demand_world` runs still start from the grid people would want, without that limit, because they measure the shortage. This replaces the entry below.
>
> **Update, December 29, 2026, later (`MOD-energy` 0.7.0).** Factories now grow with orders, and solar takes up demand that wind can't meet (memos 12 and 13). The plan connects about 71, 108 and 138 GW of wind and solar in 2030, 2033 and 2035, all within 2% of the goals of 70, 110 and 140. If crews, equipment and siting are all slow it is 56, 74 and 89 GW. Those figures assume enough line workers. Held to the line workers who can be trained, 2035 is 106 GW on the plan's own lines, or 123 GW with training from 2029 at the trade's best pace; counting the lines today's law brings, 79 and 96 GW. Clean power in 2035 is then 66% to 72%. This replaces the entry below.
>
> **Update, December 29, 2026 (`MOD-energy` 0.6.0).** Solar now pays for the batteries built with it, so less of it is built. The plan connects about 63 GW of wind and solar in 2030 (goal about 70), 96 GW in 2033 (goal 110) and 111 GW in 2035 (goal 140), so 2033 is 13% under and 2035 is 21% under the goals in `DEC-2026-12-04-47`. The goals were set on an earlier version of the model. Espen kept them on December 29, 2026 and asked for work on closing the gap: `dossiers/clean-power/memos/12-wind-factories.md`.
>
> **Update, December 25, 2026 (`MOD-energy` 0.5.0).** The figures below are from December 5, when the energy model let builders act on the plan before it was law. Corrected, the plan connects about 62.5 GW of wind and solar in 2030, 11% under the goal of about 70 GW in `DEC-2026-12-04-47`; 2033 and 2035 stay within 10% of their goals. Whether 70 GW stays as a goal that depends on early equipment orders, or is restated, is Espen's decision. Current results are in `models/tools/delivery/results.json`.

## The short version

1. **Electricians keep up.** In the central case they are short in one year only, 2031, by about 4,000 (a tenth of what the plan needs that year), when the build steps up from 71 to 81 GW. From 2032 the plan's training adds more electricians than the ramp needs. Training a year early (`DEC-2026-12-04-47`) closes 2031. This answers the Fable review's worry that electricians would run short from about 2033 (`fable-energy-review.md`, part 3): they don't, on the central reading.
2. **Line workers do not keep up, and they are now the binding trade.** Today there are about 132,000. The plan's own grid build needs about 39,000 more than trend by 2035 and 45,000 by 2036. Only about a third can be trained in time on the plan's current schedule: short every year 2031-40, peaking at about 29,000 in 2036. Even training from 2029 at the trade's best pace leaves about 13,000 short in 2036. Counting the extra grid work current law already brings (the permitting law, BAAJA, and data-center load), the need is about 61,000 in 2035 and 68,000 a year from 2036, and three-quarters of it cannot be met: about 48,000 short in 2035 and 52,000 in 2036.
3. **The other construction trades are just over their limit.** The demand world adds about 190,000 construction jobs over the results of record in 2035 (638,000 against 447,000), all of it the faster power and grid build. Growth needed rises from 1.7 to 2.0 points a year above trend, at the ceiling: about 6,000 short in 2031, then enough. Counting current law's grid work too, they are short in 2031-32 (about 49,000, then 25,000). Training a year early closes both.
4. **For the 70% and 75% figures, the line workers decide it.** If transmission can grow only as fast as line workers can be trained, 2035 clean power falls from 73% to **71%** when only the plan's own lines need the added crews (the build reaches about 103 GW a year in 2035, not 135), and to **67%** when current law's own grid work draws on the same crews (76 GW). Early training plus larger apprenticeships brings these to **72%** (120 GW) and just under **70%** (69.6%, 93 GW). So 70% holds with the levers either way, but on the harder reading with none of its 3-point cushion; 75% is out of reach on both.

## By year (central case, thousands of workers above trend)

"A" is the plan's own build above current law, the model's usual method. "B" also counts current law's own grid build above today's pace (2026), because the trend (BLS's projection) staffs only about today's level of work. Electricians read almost the same either way.

| Year | Wind and solar built (GW) | Electricians: needed / can add / short | Line workers (A): needed / short | Line workers (B): needed / short | Other construction short (A / B) |
| --- | --- | --- | --- | --- | --- |
| 2029 | 61 | 0 / 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 2030 | 71 | 16 / 17 / 0 | 2 / 0 | 9 / **7** | 0 / 0 |
| 2031 | 81 | 39 / 35 / **4** | 10 / **6** | 28 / **24** | **6** / **49** |
| 2032 | 94 | 48 / 53 / 0 | 16 / **10** | 42 / **35** | 0 / **25** |
| 2033 | 108 | 59 / 72 / 0 | 26 / **17** | 49 / **41** | 0 / 0 |
| 2034 | 124 | 70 / 92 / 0 | 33 / **22** | 55 / **44** | 0 / 0 |
| 2035 | 135 | 74 / 112 / 0 | 39 / **26** | 61 / **48** | 0 / 0 |
| 2036 | 143 | 70 / 133 / 0 | 45 / **29** | 68 / **52** | 0 / 0 |
| 2037 | 143 | 63 / 155 / 0 | 44 / **26** | 68 / **49** | 0 / 0 |
| 2038 | 143 | 69 / 178 / 0 | 43 / **22** | 68 / **47** | 0 / 0 |
| 2039 | 143 | 71 / 202 / 0 | 42 / **18** | 68 / **44** | 0 / 0 |
| 2040 | 121 | 53 / 226 / 0 | 40 / **13** | 68 / **41** | 0 / 0 |

The energy model's demand world builds 71 GW of wind and solar in 2030, 108 in 2033 and 135-143 from 2035, close to the goals of 70, 110 and about 140 (a test keeps the two within 10%).

**The range.** In the favourable case (fewer workers per megawatt, the high growth ceiling) only line workers are short: about 1,000 on reading A and 15,000 on B at the peak. In the stress case (more workers per megawatt, the low ceiling) electricians are short every year from 2030, about 106,000 at the peak, and line workers 69,000 (A) to 109,000 (B): that is the slow-ramp world in which the energy model already puts 2035 at about 64%.

## What closes the gap

Growth needed is in points a year above trend; the central ceiling is the fastest the trade has grown before, as the model reads history (electricians 2.0, line workers 1.5, construction 2.0; high ends 3.0, 2.5, 3.0).

| Lever | Electricians | Line workers (A) | Line workers (B) | Other construction (B) |
| --- | --- | --- | --- | --- |
| As planned (training from 2030) | 4,000 short in 2031 (needs 2.2) | 29,000 short in 2036 (needs 4.3) | 52,000 short (needs 9.7) | 49,000 short in 2031 |
| Training a year early (2029; `DEC-2026-12-04-47`) | **closed** (needs 1.5) | 27,000 short | 50,000 short | **closed** |
| Training two years early (2028; the 2027-28 exception) | closed (needs 1.1) | 24,000 short | 47,000 short | closed |
| Larger apprenticeships (the high ceiling) | **closed** | 18,000 short | 41,000 short | **closed** |
| Early training and larger apprenticeships | closed | **13,000 short** (needs 3.5) | 36,000 short | closed |

- **Electricians and the other trades:** early training alone does it (other construction on reading A needs it too, for 2031). The plan already has the tools: apprenticeship money (LAB-8) and the on-ramps (LAB-10) from FY2030; moving their first intake into 2029 is the "early training" goal Espen set.
- **Line workers, plan's own build (A):** even both levers, training from 2029 at about the fastest the trade has ever grown and holding it for a decade, leave about 13,000 short in 2036. That is what the decided goal buys (`DEC-2026-12-05-01`: about 30,000 above trend by 2036): about two-thirds of the plan's own need of 45,000. Closing it fully needs growth about 3.5 points a year above trend from 2029, a pace the trade has not sustained. `DEC-2026-12-04-22` already moves line-crew training into 2029-30.
- **Line workers, whole ramp (B):** no lever in the plan closes it. The growth needed (about 7 to 10 points a year above trend) is several times anything on record. Something else has to give: transmission grows more slowly than the energy model assumes, more of it is reconductoring and upgrades in existing rights-of-way (which use fewer new-line crews), or crews come from outside the trade (utility distribution crews, Canada). The model does not count any of those.
- **Care and construction (#577).** Care and the building trades hire from different pools, so the demand world does not take workers from home care or child care. What it does is use up the construction trades' last margin, which #577 found already tight with housing and transportation (1.7 points against 2.0). The construction price flag stays "raised" and now has no room left: a slip in housing or transportation hiring would show up as higher bids on the grid and power lines.

## What it means for 70%, 75% and the ramp

- **Electricians do not threaten the ramp.** The energy model's own workforce limit (15% a year growth of the wind and solar workforce from 2030) is consistent with the delivery model's electricians, given early training.
- **Line workers are the limit on the ramp.** The energy model has the grid growing about 4% a year from 2036 in the plan, about four times today's pace and close to the 2013 record of 3,980 miles of high-voltage line, held every year. Current law alone, with BAAJA and data-center load, grows the grid about 2.1% a year by 2035.

| The energy engine rerun with transmission held to what line workers can staff | 2035 clean power | Wind and solar built in 2035 | 2040 clean power |
| --- | --- | --- | --- |
| The demand world as modeled (no line-worker limit) | 73% | 135 GW | 95% |
| Reading A, training as planned | **71%** | 103 GW | 92% |
| Reading A, early training and larger apprenticeships | **72%** | 120 GW | 94% |
| Reading B, training as planned | **67%** | 76 GW | 84% |
| Reading B, early training and larger apprenticeships | **70%** (69.6%) | 93 GW | 90% |

- **The 70% plan figure** holds with the line-crew goal on either reading: 72% if current law's grid work finds its own crews, about 70% if it competes for the same ones, with none of the 3-point cushion `DEC-2026-12-04-46` was chosen for. Without the goal, the harder reading gives 67%.
- **The 75% goal** (`DEC-2026-12-04-46`): in the energy model alone, orders and training a year early give about 75% (74.8%) and two years early about 76% (75.7%; `baaja-paths.md`, goal 2). Those runs do not limit transmission by line workers. With the limit, the central case is 72% on reading A and at most 70% on reading B, so 75% also needs line-worker training beyond the decided goal.
- **The ramp goal of 110 GW in 2033 and 140 from 2035** holds in 2033 on reading A with the levers (108 GW) but falls short by 2035 (120 GW, not 135-140), and is out of reach on reading B (74-86 GW in 2033), because the grid cannot connect the projects.
- **Decided: a named line-worker training goal.** Espen said yes on December 5 (`DEC-2026-12-05-01`): about 30,000 line workers above trend by 2036, with training from 2029, beside `DEC-2026-12-04-47`'s goals. It was sized on MOD-energy 0.2.2, where it closed the plan's own gap; on 0.2.3 it closes about two-thirds (see below). Treat 70% as at risk if the national line-worker count is not growing at about 2.5 points a year above trend by 2031. It books nothing here.

## What moved with MOD-energy 0.2.3

Codex found, on #595, that the energy model's transmission response counted generation replacing retired coal as load growth. `MOD-energy` 0.2.3 takes it out; the response's ceiling, rechecked against RFF, stays the same. The plan's own build barely moves; current law builds less transmission (16.2 TW-miles in 2026-35, not 18.2), so more of the plan's grid build counts as the plan's own (reading A).

| | Before (0.2.2) | After (0.2.3) |
| --- | --- | --- |
| 2035 clean power, the demand world as modeled | 73.2% | 73.2% |
| Wind and solar built, 2030 / 2033 / 2035 | 71 / 108 / 135 GW | 71 / 108 / 135 GW |
| Electricians: short | about 4,000 in 2031 | about 4,000 in 2031 |
| Line workers, reading A: short at the peak (2036) | about 15,000 | about **29,000** |
| Line workers, reading A, with both levers | closed | about **13,000** short |
| Line workers, reading B: short at the peak (2036) | about 52,000 | about 52,000 |
| Other construction, reading A | fits (0 short) | about 6,000 short in 2031 |
| 2035 clean power, line-worker limit, reading A as planned / with both levers | 73% / 73% | **71% / 72%** |
| 2035 clean power, line-worker limit, reading B as planned / with both levers | 67% / 70% | 67% / 70% |
| Wind and solar built in 2035, line-worker limit, reading A as planned / with both levers | 119 / 135 GW | **103 / 120 GW** |

## How it was run, and what to be careful of

- **The build is read from the energy model, not set by hand.** `demand_world.py` runs MOD-energy's engine on `baaja_run.py`'s cases `decided_L` and `cl_L` (Path L, the decided set and 2029 current law, every demand mechanism on) and writes `demand_world_build.csv`. A test fails if the file no longer matches the engine. The worker counts per megawatt and per dollar, the trade shares and the growth ceilings are the model's own (`parameters.csv`); only the power and grid build change. Housing, transportation and heat pumps keep the results of record's paths.
- **2029.** The demand world has developers building ahead of the law in 2028-29 (61 GW in 2029 against current law's 30). Like the results of record, the model counts the plan's own need from 2030 and leaves 2028-29 to the industry's own hiring, which the energy model assumes grows 10% a year.
- **2031's electrician gap partly comes from method.** The model counts half of 2030's build (programs open during the year), so 2031 looks like a jump. A smoother start would spread it.
- **Line workers are the least certain input.** Transmission workers are counted from dollars ($30 billion a year at today's pace, 2.5 on-site workers a year per $ million, 30% of them line workers) scaled by the energy model's growth in high-voltage lines. Lower-voltage and replacement work may not scale that way, so reading B is an upper bound. Even so, the plan's own build (reading A) is short.
- **The 2030 line cap** (0.11.0, Codex on #597): the delivery balance counts half of 2030's build (`build_first_year_share`), so the transmission growth line workers can staff in 2030 is twice what a full year would allow. The capped reruns now use that; reading A as planned moved from 71.7% to 71.3% in 2035 (72% to 71% rounded), every other capped case by 0.1 point or less. The question for Espen is unchanged: keeping the 30,000 goal is the case with early training and larger apprenticeships, which stays at 72%.
- **Not counted:** wages pulling workers in from other trades faster than history, productivity gains in line work, crews from abroad, and data-center construction's own pull on electricians (it would make electricians tighter).

## Carried items

- **Clean-power change events and the January 2031 carbon fee (#588): confirmed.** The events in `models/tools/delivery/change_events.csv` match `dossiers/clean-power/5-delivery.md`: the first dividend October-December 2030; the price, the quarterly dividend and the excise-return line from January 1, 2031; the first excise returns in April 2031. The test that each event quotes its source line passes.
- **The democracy act's grants event: updated.** With #592 on main, DEM-11's first grants to election offices move from "spring 2030 the outer date" to the 2029 working enactment (`DEC-2026-12-04-45`), within 60 days of it. Election offices now carry one major change in 2029 and three in 2030 (was four), and stay high in 2030.

## For the board

- **Done:** MOD-energy 0.2.3 (Codex's finding on #595); MOD-delivery 0.10.0, the demand-world scenario (`demand_world`); this note. Books nothing; results of record unchanged.
- **Next:** write the line-worker goal (`DEC-2026-12-05-01`) into the labor dossier's apprenticeship line (LAB-8) and the clean-power goals; when the demand world becomes the energy model's results of record (`DEC-2026-12-04-48`), make it the delivery model's build path too.
- **Open question for Espen:** the line-worker goal (`DEC-2026-12-05-01`, about 30,000 above trend by 2036) was sized before 0.2.3; it now closes about two-thirds of the plan's own need (45,000 by 2036). Raise it toward 45,000, or keep 30,000 and accept that the model's central 2035 figure is 72% rather than 73% (still above the plan's 70%), with the ramp at about 120 GW in 2035?
