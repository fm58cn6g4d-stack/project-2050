# Fable review of the demand-responsive energy model (MOD-energy 0.2.0 → 0.2.1)

Role: an independent review of the energy model's "demand world" (`MOD-energy` 0.2.0, branch `claude/energy-tx-demand`, by session_01UQzgBuAworov7WweEYWCGi), asked for by Espen. It says what is sound, what was wrong or weak, what the reviewer changed, answers the author's questions, and gives a recommendation on the proposed goals. Status: **review, December 4, 2026**, by the Fable session session_01UQzgBtkwBrrfhLFBRr2PFA on branch `claude/fable-energy-review`. It books nothing. The design note it reviews is `energy-demand-response.md`; the policy findings are in `baaja-paths.md`; the model's outputs are `models/tools/energy/baaja_results.md`.

**Whole budget first (unchanged by this review):** FY2040 deficit $2,303.8 billion (4.25% of GDP); debt 116.0% of GDP in FY2040 and 113.5% in FY2056; the goal is under 100%.

## The short version

- **The model's central figure for clean power in 2035 moves from 69% to 73%.** 2040 moves from 94% to 95%. The 80% standard is still reached in 2037.
- **Three changes make that up.** Two fixes raise it, and one newer source lowers it:
  - siting losses were counted twice, which put the building ceiling below what is actually being built this year (+3 points);
  - workers' rising output per person was counted only from 2030 (+3 points);
  - Berkeley Lab's June 2026 data-center report shows more load coming than the model assumed (−2 points).
- **The range is wide: 64% to 79%** as the building constraints move, and 67% to 80% as data-center load moves.
- **The author's main finding holds.** How fast wind and solar can physically be built, not permitting or transmission, decides 2035. The design is sound and well documented.
- **My recommendation: plan on 73%, keep the author's 75% goal, keep the standard at 80%.** Part 5 has the options.
- **Nothing is booked and the results of record are unchanged.** Two problems I found sit in the results of record; I flag them in part 2 and did not change them.

## 1. What is sound

- **Every new mechanism is off by default.** The results of record (`results.json`, which the clean power booking reads) did not move in 0.2.0 and do not move now. Only the engine's code hash changes. I checked this by regenerating them.
- **The main finding is right in direction.** With transmission answering need and BAAJA in force, the grid stops being what limits building before 2035. The pace of building does. This holds on every version I ran.
- **The transmission response is well checked.** It is calibrated to RFF and tested against DOE's planning study, Rhodium, REPEAT and the 2013-15 record. After my changes: +32% by 2041 at high load against RFF's +30%.
- **Inputs are in a file with a source and a range on every row** (`demand_response.csv`), with primary and secondary sources marked. That made this review possible in a day.
- **The author's list of doubts was accurate.** The build ceiling is the largest input, and the two defects I found are both in it.
- **Both capacity paths give the same clean power.** That holds (73.2% on each).

## 2. What was wrong or weak

Each item gives the place, the scenario and the effect on Path L's clean power. Effects are measured one at a time on the current load path.

### Fixed in 0.2.1

| # | What | Where | Effect, 2035 / 2040 |
| --- | --- | --- | --- |
| 1 | Siting counted twice; the 2026 ceiling was below the measured build | `baaja_run.py:84` at the old head (`min(eq, wk) * site`); now `baaja_run.py:83` and engine `cfd-model.js:506-512` | +2.8 / +1.4 points |
| 2 | Productivity gains counted only from 2030 | `demand_response.csv:22` (`cap_work_growth_2026_29`) | +3.0 / +0.7 points |
| 3 | Data-center path out of date | `demand_response.csv:3-6`; `baaja_run.py:52` | −1.9 / −1.4 points |
| 4 | The builder's new lines credited years before they exist | engine `cfd-model.js:494` at the old head (`w.gpTx * gp`); now `:486` | 0 in the demand world; −0.9 in the hand-set run |
| 5 | Next year's peak left out data-center growth | engine `cfd-model.js:546` at the old head; now `:557` | under +0.1 |

**1. Siting was counted twice.**
- **What the model did.** It took the smaller of the equipment and workforce limits and then cut it to 85% (rising to 93% by 2033) for projects that cannot find a site.
- **Why that is wrong.**
  - The engine already removes a third of queued projects (`attr`), and its source is the same Berkeley Lab developer survey the siting share cites. The loss was taken twice.
  - A crew is not idle because some other project was refused a site. In the model the pool of ready projects is two to four times the ceiling in every year from 2029, so crews always have sited work.
- **The scenario.** In 2026 the model allowed 38.6 GW of wind and solar. EIA's own plant inventory, already in the repository (`delivery-capacity/research/08-physical-limits-evidence.md`, part 1), shows 28.8 GW started operating in January-October 2026. January-October was 59-70% of the year's total in each of 2021-25, so 2026 is heading for 41-49 GW. EIA's November outlook implies about 42 GW (SRC-4404). The ceiling was below what is being built, in a year the author's own note describes as a rush.
- **The fix.** The ceiling is now equipment and workforce only: 46 GW in 2026. Siting scales the pool of ready projects instead (engine option `siteShare`). A new test fails if the 2026 ceiling falls below the measured pace.

**2. Productivity counted only from 2030.**
- **What the model did.** Workforce capacity grew 7% a year in 2026-29 (headcount only) and 15% from 2030 (12% headcount plus 3% productivity).
- **Why that is wrong.** Output per worker does not wait for the plan. The author's own sources say so: NREL has solar labor per MW falling about 10% a year. Measured: solar jobs rose 12% over 2019-24 while yearly installations rose 286%; utility-scale jobs rose 6.8% in 2023 while additions rose about 69% (IREC, secondary).
- **The fix.** 10% a year in 2026-29 (range 6-14%), the same 3% added in both periods. The ceiling this gives for 2027, 51 GW, is close to EIA's outlook of about 50 GW.

**3. The data-center path was out of date.** This one lowers the figure.
- Berkeley Lab published an update in June 2026: 192 TWh in 2024, a reference case of 464 TWh in 2028 and 649 TWh in 2030 (range 521-843). I read these in the report's summary.
- 0.2.0 used the December 2024 report and an assumed 8% a year after 2028, reaching 527 TWh in 2030, which is now Berkeley Lab's low end.
- The model now follows the update: about 47 GW more average load in 2030 than in 2025 (0.2.0: 31 GW).
- Other forecasters are spread around it: EPRI's three cases for 2030 are 383, 596 and 793 TWh; the IEA is lower; BNEF is higher. The low and high cases cover most of that spread.
- **The report is not in the library yet.** It needs a catalog entry and an evidence row (a follow-up for the clean-power dossier; I did not edit the library).

**4. The builder's new lines were credited before they exist.** The author flagged this. The delivery model has the first lines carrying power in 2037-38, but the engine added their transmission growth from the builder's first year. A new option, `gridLines`, makes that growth wait. The builder's upgrades in existing rights-of-way still start at once. In the demand world this changes nothing in 2035, because the line ceiling binds anyway.

**5. Peak demand.** When planning firm capacity for next year, the engine left out next year's data-center growth. Fixed for the demand world; the effect is small.

### Found in the results of record: flagged, not changed

Changing either would move a booked figure, so I stopped, as the brief requires.

- **The builder's early line credit is also in the results of record.** `cfd-model.js:494` (old head) credits the builder's lines from 2029-32, though without BAAJA they arrive in 2039-40. In a hand-set run it is worth about 0.8 points of 2035 clean power, so the booked 73% is roughly a point too high on this count. Fixing it would raise the standard's booked payments ($163 billion over FY2030-39). **This needs a lead and Espen decision.**
- **The base engine adds about 100 GW of batteries in 2026.** `cfd-model.js:560` fills a firm-capacity gap with storage when gas turbines hit their supply limit: 44 GW in 2025 becomes 154 GW in 2026 in the decided set. About 20 GW is actually being built this year. It barely moves clean power (the engine shows no wasted output either way) but it raises the model's costs and retail prices from the first year. It should be fixed when the engine is next rebuilt.

### Weak, not fixed: what to keep in mind

- **The ceiling is still a judgment, and the figure is very sensitive to it.** Each 5 GW on the 2026 ceiling moves 2035 by 3 to 4 points. I found no published estimate of a labor or equipment ceiling in GW a year. Forecasters name permitting, interconnection and policy as what holds building back (SEIA/Wood Mackenzie, September 2026). The "53,000 workers short" figure comes from a recruiting firm, which has a stake. Read 73% as the middle of 64-79%, not as a forecast.
- **Batteries, gas plants and data centers use the same crews and equipment** but are not under the ceiling. Wind, solar and batteries together went from 25 GW in 2022 to 52 GW in 2025, and 42 GW in ten months of 2026. That cuts both ways: it shows the industry can grow fast, and it means batteries compete for the same people.
- **The engine is one national region and shows almost no wasted output** until wind and solar pass 60-70% of supply. ERCOT, CAISO and SPP already waste 4-10% at shares near 35%. A sensitivity (`curtThr`, waste starting at a 30% share) leaves 2035 unchanged and lowers 2040 by 2 points, to 92%.
- **Later years outrun the delivery model's electricians.** See part 3, question 1.

## 3. Answers to the author's questions

### "What I was unsure of"

1. **The build ceiling's constraints, and the 15% a year from 2030.**
   - *Level:* fixed, as above. It now sits just above the measured 2026 build.
   - *15% a year from 2030:* defensible. Wind, solar and battery connections together grew about 24% a year over 2019-25. Solar installer jobs grew 25% a year in 2017-22 and wind technicians 17.5% (delivery research note 05).
   - *The electrician check you asked for:* the delivery model's central case has room, but not enough for the whole ramp. Electricians need 1.5 points a year of growth above trend against a ceiling of 2.0, on the results of record's build of 68-83 GW a year. The demand world builds 71 GW in 2030, 108 in 2033 and about 140 from 2035. That is about 1.7 times the build the delivery model tested, so electricians would be short from about 2033. **The delivery model should be run on the demand world's build path** (the Opus worker's files; not mine to edit). Until then, treat the ceiling after 2033 as optimistic and the 2040 figure as softer than 2035.
2. **Base load growth of 0.4%.** Supported. EIA's 2026 outlook has electricity use growing 0.9-1.6% a year across its cases, with vehicles and data-center servers making up 50-80% of the growth. That leaves 0.2-0.8% a year for everything else, and 0.4% is inside it. The old 1.1% did double count. I could not find the outlook's split for heat pumps and industry. One caution: the model's total use grows 2.5% a year over 2025-30, above EIA's near-term outlook (2.1% in 2026, 1.5% in 2027) and close to measured 2024-25 growth (2.7-3.0%).
3. **The data-center path after 2028.** Replaced through 2030 by Berkeley Lab's update. After 2030 it is still an assumption (8%, 4%, 2%). It matters less for 2035 than the 2030 level does.
4. **The transmission calibration and the planning-study shortfall.** Smaller now. With the higher load path, current law with BAAJA reaches 1.8 times the 2020 system by 2050 at central load (0.2.0: 1.7) and 2.3 at high load, against the study's 2.1-2.6. The remaining gap is plausibly demand: the study's mid case electrifies more than this model's current law does. I would not raise the response further, because RFF already matches.
5. **The four pressure weights.** They hardly matter. In the plan the pull is close to saturated: halving or doubling all four weights moves 2035 clean power by under a point (73.2% to 74.0%), and keeping only one pressure moves it by 1.6 points at most (71.6% with the standard's price alone). In current law they move transmission growth (2.1% to 3.4% a year in 2035) but not clean power, which stays at 54.3%. No change needed. Curtailment never acts because of the one-region limit above.
6. **Line crews growing 8% a year.** It no longer affects 2035: the low and high ends (5% and 15%) give 73% both ways. It matters for the peak line build of about 4,000 miles a year from 2037, which the delivery model's line-worker test says cannot be staffed without larger apprenticeships. That finding stands and belongs with the delivery-capacity work.

### "What a reviewer should challenge"

- **The build ceiling's form.**
  - *Split wind and solar?* No. Crews, transformers and breakers are shared, and the engine already limits each technology's own supply chain.
  - *Tie it to the delivery model?* Yes, as the next step (question 1 above).
  - *Does it double-limit with the engine's own supply limit and the grid limit?* Not in the central case. The engine's supply limit stays above the ceiling in every year. The grid limit takes over from 2035, which is a real hand-off, not a double count. The one double count was siting, now fixed.
  - *Grow with investment?* Not needed while the ceiling binds every year to 2034.
- **Whether storage and queue congestion should act at all.** Keep both; they cost nothing and do nothing in the plan (switching either off changes 2035 and 2040 by 0.0). They are inert for a sound reason (the build ceiling and the grid bind first) and an unsound one (the engine's curtailment is too low). The `curtThr` sensitivity is the honest way to show the second.
- **The builder's `gpTx` term.** Fixed (item 4).
- **Regional interconnection reforms.** Now worth a lever. After the fixes the grid's connection limit binds from 2035 at about 135-143 GW a year, so faster connection would raise 2036-40. The "+10-35% throughput" figures in the design note have no source in the repository; they need one before a lever is built.
- **Gas retirements.** Leave as is. Gas capacity that never retires does not change clean power, which depends on what runs. It overstates fixed costs a little.
- **Data-center load and who pays.** Not modeled, and not worth modeling here: it changes bills, not the clean share. Data centers buying their own clean power would raise the share; that is an upside the model does not count.
- **The planning-study shortfall.** Question 4 above.
- **The versioning gap.** Still open: the results of record carry no header. `CHANGELOG.md` now has 0.2.1.
- **Whether the demand world should become the results of record.** Not yet. Three things should come first: the delivery model run on its build path, a library entry for Berkeley Lab's update, and a decision on the two flagged problems in the results of record. Then it should, because it is the better model. The standard's payments would move from $163 billion to about $118 billion over FY2030-39, with a range of $24-331 billion.

## 4. What I changed

All in `models/tools/energy/` and the two notes; details in `CHANGELOG.md`, 0.2.1.

- **Engine** (`engine/cfd-model.js`): three new options, all off by default (`siteShare`, `gridLines`, `curtThr`), and the peak fix inside `dcLoad`.
- **Inputs** (`demand_response.csv`): the data-center rows follow Berkeley Lab's update; workforce growth in 2026-29 is 10%; two measured rows hold EIA's 2026 build as a check.
- **Runs** (`baaja_run.py`): siting out of the ceiling; the builder's line year passed to every BAAJA case; a table of the ceiling by year and what sets it; reference rows that keep 0.2.0's forms visible, so the effect of each change can be read in `baaja_results.md`.
- **Tests** (`test_energy.py`): ten new checks. All pass.
- **Notes:** `energy-demand-response.md` and the demand-world section and goals of `baaja-paths.md` carry the new figures. The earlier sections of `baaja-paths.md` (the hand-set and option 2 tables) are marked as pre-0.2.1 and not recomputed.
- **Not changed:** the results of record, any booking, `charter/PROGRESS.md`, `models/tools/delivery/`, the library.

**The new central case, Path L:**

| | 2030 | 2035 | 2040 | 80% in |
| --- | --- | --- | --- | --- |
| Clean power, 0.2.0 as built | 51% | 69% | 94% | 2037 |
| **Clean power, 0.2.1** | **52%** | **73%** | **95%** | **2037** |
| Build constraints low / high | 50% / 55% | 64% / 79% | 88% / 96% | 2039 / 2036 |
| Data-center load high / low | 49% / 54% | 67% / 80% | 89% / 97% | 2038 / 2036 |
| Orders and training one / two years early | 52% / 53% | 75% / 76% | 95% / 95% | 2036 |
| Without BAAJA | 52% | 68% | 83% | 2040 |

Wind and solar connections: 46 GW in 2026, 71 in 2030, 108 in 2033, about 140 a year in 2035-39.

## 5. The proposal: recommendation for Espen

The author proposed: plan on about 70% clean power in 2035, a goal of 75%, the standard staying at 80%, and the build ramp, early orders and early training as explicit goals. The standard at 80% is settled (`DEC-2026-12-04-42`) and not reopened here.

**Options for the planning figure and goal:**

| Option | Plan on | Goal | What it means |
| --- | --- | --- | --- |
| **A (recommended)** | **73%** | **75%** | The corrected central case, and a goal the plan can reach with its own levers: starting orders and training a year early gives 75%. Matches the 73% already decided, now on firmer ground |
| B (the author's) | 70% | 75% | Leaves a 3-point cushion against higher data-center load (67%) or a slow ramp (64%). The goal then needs a two-year head start plus luck |
| C | 73% | 78% | An ambitious goal. Needs the ramp near its high end or data-center load near Berkeley Lab's low case; neither is in the plan's hands |
| D | 73% | none | Simplest, but gives the early-start measures nothing to aim at |

**I recommend A**, for three reasons.
- 73% is where the evidence now points, and `DEC-2026-12-04-42` already says "73% or lower". No number in the plan has to change.
- 75% becomes a goal the plan's own measures can deliver, which is what a goal is for.
- The cushion in B is better shown as a range (64-79%) than hidden in the planning figure.

**On the build ramp, early orders and early training as explicit goals: yes, with three amendments.**
- **Use the corrected ramp:** about 71 GW a year of wind and solar connections in 2030, 108 in 2033 and about 140 from 2035 (the author had 57, 90 and 118).
- **Early start is worth less than the author found:** about 1.5 points for one year and 2.5 for two, not 2 points a year. It is still the cheapest lever the plan has for 2035, and still worth the 2027-28 ask.
- **Add interconnection to the list.** From 2035 the grid's connection limit, not crews, holds building at about 140 GW a year. It decides how fast the plan closes from 73% to 80% and beyond.

**What would change my mind.** A full-year 2026 count well under 41 GW; a delivery-model run showing electricians short before 2033; or data-center load tracking Berkeley Lab's high case. Any of them would point back toward option B.

## For the board

**Done.**
- Reviewed `MOD-energy` 0.2.0 and released 0.2.1 on `claude/fable-energy-review` (from `origin/claude/energy-tx-demand` at bbbba34). No PR opened; the lead opens it at its slot.
- Central 2035 clean power is 73% (was 69%); 95% in 2040; 80% in 2037. Range 64-79%.
- Results of record unchanged except the code hash. Nothing booked.

**Next.**
- Run the delivery model on the demand world's build path (electricians and line workers). Owner: the delivery worker.
- Add Berkeley Lab's 2025 update to the library and the clean-power evidence register.
- Source the regional interconnection-reform figures, then consider a lever.
- Recount the 2026 build when EIA publishes December's inventory (about late February 2027); the test `build ceiling: 2026's ceiling…` is where it goes.

**Questions for Espen.**
1. Plan on 73% clean power in 2035 with a 75% goal (option A), or keep the author's 70% and 75% (option B)?
2. Make the build ramp (71 GW a year in 2030, 108 in 2033, about 140 from 2035), early orders, early training and faster interconnection explicit plan goals?
3. The results of record credit the public builder's lines about eight years early, worth roughly a point of the booked 73% and some of the $163 billion of standard payments. Fix it in the results of record now, or when the demand world replaces them?
