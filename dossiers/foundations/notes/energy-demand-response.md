# The energy model's demand world: design note for review

Role: the design of `MOD-energy` 0.2.0's demand-responsive mechanisms, written for the Fable session Espen asked to review and improve them. Status: **draft, December 4, 2026**; exploratory, books nothing. The code is in the engine (`models/tools/energy/engine/cfd-model.js`, options `txDemand`, `dcLoad`, `dcElast`, `icCong`, `stCurt`, `vreCap`). The inputs are `models/tools/energy/demand_response.csv` and `models/tools/delivery/baaja_paths.csv` (transmission). The runs are `models/tools/energy/baaja_run.py` → `baaja_results.md`; the tests are at the end of `test_energy.py`. The policy findings are in `dossiers/foundations/notes/baaja-paths.md`.

**Whole budget first (unchanged):** FY2040 deficit $2,303.8 billion (4.25% of GDP); debt 116.0% of GDP in FY2040 and 113.5% in FY2056; goal under 100%.

## Why

The engine (Espen's carbon model v3.4 with M4's options) set most of the power system's pace with fixed rates:
- transmission grew at an assumed rate, plus a hand-set permitting bump;
- load grew 1.1% a year, plus the engine's own vehicles and heat pumps;
- interconnection took a fixed four years;
- storage was a fixed 0.35 GW per GW of solar;
- nothing capped how fast wind and solar could be built, except the engine's supply-chain ("industry") growth.

The BAAJA re-run showed these assumptions decide the 2035 clean-power figure. Espen asked for the model to respond to demand "for transmission and more".

## The mechanisms

Every mechanism is a world option that is off by default. The model's results of record (`results.json`, which the clean power booking reads) are unchanged except for the code hash.

| Mechanism | What it does | Evidence | Status |
| --- | --- | --- | --- |
| **Transmission** (`txDemand`) | Growth target = base + response + the existing credit, fee, builder and grid-statute terms. Response = ceiling × (1 − e^−pull). The ceiling is 0.3 points without the permitting law and 4.0 at full strength. The pull is a weighted sum of four pressures: queue backlog (years of connections against 2026), curtailment above 2%, load growth above 1% a year, and the clean standard's shadow price over its cap. Growth then follows the engine's existing lag and is capped by a line-mile ceiling: 2,510 miles a year in 2030 (best three years), rising 8% a year to the 3,980-mile record | Calibrated: RFF, +30% transmission by 2041 with BAAJA (model +31% at high load). Checked: DOE NTP 2.1-2.6× by 2050 (model 2.3× at high load, 1.7× central); REPEAT ≥2% a year (plan 3.6%); Rhodium 1.9-2.6 TW-mi a year interregional (plan 3.2 all-transmission); the 2013-15 build | Binds in current law; in the plan it hits the line ceiling from 2033 |
| **Data centers** (`dcLoad`, `dcElast`) | Use follows LBNL: 176 TWh in 2023, 452 in 2028 (range 325-580), then 8%, 4% and 2% a year. It sits on top of base growth of 0.4% without data centers or electrification (the engine adds vehicles and heat pumps itself). Data centers answer price at −0.05 | LBNL 2024 (SRC-4409); Grid Strategies (SRC-4413): about 65 GW by 2030 from analysts, the utility forecast of about 90 GW likely overstated. The model adds about 31 GW of average load by 2030 | Central adds about 110 TWh to 2030 use over the old 1.1% path; high load cuts 2035 clean power by 6 points |
| **Queue congestion** (`icCong`) | Study time grows 0.3× per unit of backlog growth over 2026, up to 1.75×; BAAJA's automated studies (sec. 2110) halve the slowdown at full strength | LBNL Queued Up: 22 months (2008), 36 (2015), 55 (2024), 61 (2025) as the queue grew about 3.3× (SRC-4784, EV-CLP-733) | Inert in the plan: grid access binds, not study time. Matters in current law only |
| **Storage** (`stCurt`) | The storage-to-solar ratio rises from 0.35 by half of itself for each 5 points of curtailment above 2%, up to 0.8 | 2025: 16.4 GW of batteries with about 30 GW of solar; LBNL's queue holds 890 GW of storage against 1,400 GW of generation | Inert: the engine's curtailment stays under 2% because the grid limits connections first |
| **Wind and solar build ceiling** (`vreCap`) | At most 36 GW a year in 2025 (the record level), growing 12% a year (range 8% to the record 20.4%) | EIA-860M via `physical_limits.csv`: 14.4 GW (2019) to 36.3 (2024), 20.4% a year; #577 found the plan's 68-83 GW a year not credible | **Binds through the mid-2030s and sets the 2035 figure** |
| **Price feedback** | Already in the engine: retail price changes move load at −0.12, with a lag; data centers now at −0.05 | engine (SRC-0077) | Unchanged |
| **Retirements** | Already economic for coal (going-forward cost against the cheapest replacement, plus the scheduled and rule-driven exits); gas plants never retire | engine | Not changed; see challenges |

## What it shows (Path L, the decided set, BAAJA in the baseline)

| Step | Clean power 2035 / 2040 | 80% in |
| --- | --- | --- |
| Hand-set transmission effect (the earlier run) | 79% / 96% | 2036 |
| Transmission responds to need | 82% / 97% | 2035 |
| + data centers on their own path | 81% / 96% | 2035 |
| + queue congestion, + storage response | 81% / 96% | 2035 |
| **+ the wind and solar build ceiling (12% a year): the demand world** | **70% / 94%** | **2037** |
| Build ceiling at 14%, 16%, 18%, 20.4% a year (2035 only) | 74%, 77%, 79%, 80% | 2036 |
| Build ceiling at 8% a year | 64% / 85% | 2039 |
| High data-center load; low load (2035 only) | 64%; 76% | 2039; 2036 |
| Favourable corner; hard corner (2035 only) | 85%; 59% | 2035; 2041 |

- **The binding constraint has moved.** It is no longer transmission or permitting but how fast the country can build wind and solar. At the central ceiling the transmission range no longer moves 2035 at all.
- **BAAJA's gain now comes after 2035.** In the demand world, the plan reaches 69% in 2035 and 86% in 2040 without BAAJA, against 70% and 94% with it.
- **The plan's grid provisions add little in 2035** (70.3% without against 70.2% with) but 1.4 points in 2040. The model barely separates them while building binds.
- **The standard's payments rise back** to about $168 billion over FY2030-39, near the booked level ($163 billion), because the build ceiling keeps suppliers short.

## What I was unsure of

1. **The build ceiling's pace (12% a year) is a judgment and the largest single input.** Each 2 points of growth moves 2035 by about 3-4 points of clean power. The record pace (20.4%) came off a low base in 2019-24. The engine's own supply-chain growth (`kGrow`, 15-25% a year) said building could go faster. The delivery model (#577) said even 68-83 GW a year was not credible. I took the middle.
2. **Base load growth without data centers (0.4%).** It rests on 2014-23 history, when total use was flat while data centers grew. The engine's old 1.1% (AEO2026) holds some data-center growth and some electrification that the engine also adds itself, so it may have double counted. A reviewer should check how AEO2026 splits its growth.
3. **The data-center path after 2028** (8%, then 4%, then 2%) is an assumption; LBNL stops at 2028.
4. **The transmission calibration uses RFF's high-demand case** with this model's high-load path as a stand-in. At central load, current law with BAAJA reaches only 1.7× the 2020 system by 2050, under NTP's 2.1-2.6×. Either NTP's mid demand grows faster than this model's central, or the response is still too low.
5. **The four pressures are weighted 1, 1, 1.5 and 1**, chosen by judgment except load, which was calibrated with the ceiling. Curtailment never acts.
6. **The line-mile ceiling's crew growth (8% a year)** is a judgment between the delivery model's line-worker ceiling (stricter) and the 2013 record year (looser).

## What a reviewer should challenge

- **The build ceiling's form.** It is one number for wind and solar together, set nationally and growing at a constant rate. Should it be split, made to grow with investment (as the engine's `kGrow` does), or tied to the delivery model's installer and electrician supply? Does it double-limit with the engine's own `industry` capacity and the grid connection limit?
- **Whether storage and queue congestion should act at all.** Both are inert because the engine's grid limit binds first and its curtailment stays low. Is the engine's curtailment (`curtNet`) too low against ERCOT and CAISO's 4-6%?
- **Gas retirements.** The engine never retires gas plants. With high data-center load that may be right; with the standard it may keep too much gas capacity.
- **Data-center load and the standard.** BAAJA sec. 2107 makes large loads pay their own transmission; the engine does not model who pays. Data centers' own clean-power buying is not modeled either.
- **The NTP shortfall at central load** (item 4 above).
- **The versioning gap.** The results of record carry no results header, so the toolkit cannot check `MOD-energy`'s version. `CHANGELOG.md` starts here at 0.2.0.
- **Whether the demand world should become the results of record.** That would change the clean power booking: the standard's payments and CLI-5H's bill credit. It is a lead and Espen decision.
