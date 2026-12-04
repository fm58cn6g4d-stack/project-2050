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
| **Wind and solar build ceiling** (`vreCap`) | Built from named constraints, not past growth (Espen, December 4). The ceiling is the smaller of what equipment can support (transformers, switchgear, inverters: 40 GW a year in 2025, +8% a year to 2028, then +22% with the plan's pooled orders) and what the workforce can support (40 GW, +5% a year to 2029, then +18% with the plan's training from FY2030). It is then cut to the share of projects that can find a site: 85% rising to 95% by 2033. About 50 GW in 2030, 90 in 2033, 125 in 2035 | EIA-860M via `physical_limits.csv` (36 GW in 2025; 2-4 year transformer waits; new factories in 1-3 years); BLS electricians (821,000 in 2025, `parameters.csv`); the plan's training start (FY2030). A history-based ceiling (12% a year) is kept as a reference only | **Binds through the mid-2030s and sets the 2035 figure** |
| **Price feedback** | Already in the engine: retail price changes move load at −0.12, with a lag; data centers now at −0.05 | engine (SRC-0077) | Unchanged |
| **Retirements** | Already economic for coal (going-forward cost against the cheapest replacement, plus the scheduled and rule-driven exits); gas plants never retire | engine | Not changed; see challenges |

## What it shows (Path L, the decided set, BAAJA in the baseline)

| Step | Clean power 2035 / 2040 | 80% in |
| --- | --- | --- |
| Hand-set transmission effect (the earlier run) | 79% / 96% | 2036 |
| Transmission responds to need | 82% / 97% | 2035 |
| + data centers on their own path | 81% / 96% | 2035 |
| + queue congestion, + storage response | 81% / 96% | 2035 |
| **+ the build ceiling from equipment, workforce and siting: the demand world** | **68% / 93%** | **2037** |
| Orders and training a year earlier; two years earlier | 71%; 73% (2035) | 2037 |
| Build constraints at their high ends; low ends | 77%; 57% (2035) | 2036; 2041 |
| High data-center load; low load | 62%; 74% (2035) | 2039; 2036 |
| Favourable corner; hard corner | 82%; 52% (2035) | 2035; 2042 |
| Reference: a history-based ceiling (12% a year from 2025) | 70% / 94% | 2037 |
| Without BAAJA | 63% / 77% | 2040 |

- **The binding constraint has moved.** It is no longer transmission or permitting but how fast equipment supply and the workforce can ramp up in 2029-33. Transmission runs ahead of what can be connected. At the central ceiling the transmission range no longer moves 2035.
- **Starting early is the strongest lever:** each year earlier adds about 2.5 points in 2035.
- **BAAJA adds about 5 points in 2035 and 16 in 2040.**
- **The standard's payments rise to about $216 billion** over FY2030-39, above the booked $163 billion, because suppliers stay short while building ramps up.

### The grid statute, the builder and the 2026-35 transmission

- **The grid statute and builder in 2035, Path L.**
  - **Demand world:** they add nothing (68.2% with them, 68.3% without; about 1.3 points in 2040).
  - **Corrected hand-set run:** they add 2.4 points, about 2.0 from the builder and 0.3 from the statute.
  - **The builder's 2.0 points come before its lines exist (2037-38).** About 1.1 is the grid program's connection access (`gpRecon`: reconductoring and upgrades in existing rights-of-way). About 0.8 is its transmission-growth bump (`gpTx`), which credits new lines too early. A reviewer should decide whether `gpTx` should wait for the builder's line arrival year.
- **Transmission 2026-35, Path L, demand world: 22.6 TW-miles.**
  - current law without BAAJA, 10.8;
  - the plan's own pull without BAAJA, +2.4;
  - BAAJA, +9.2;
  - the grid statute and builder, +0.2.
  - Reconductoring counts as connection capacity in GW, not TW-miles.

## What I was unsure of

1. **The build ceiling's constraints are judgments and the largest inputs.** They are equipment 40 GW in 2025, +8% then +22% a year; workforce 40 GW, +5% then +18% a year; siting 85% rising to 95%. Moving all of them to their high ends gives 77% in 2035; to their low ends, 57%. I set them from the plan's own levers (orders, training, siting help), not from past growth, as Espen asked. None is yet tied to a quantified source: no transformer factory pipeline, no electrician balance from the delivery model, no count of local siting limits. Those three are the reviewer's first job.
2. **Base load growth without data centers (0.4%).** It rests on 2014-23 history, when total use was flat while data centers grew. The engine's old 1.1% (AEO2026) holds some data-center growth and some electrification that the engine also adds itself, so it may have double counted. A reviewer should check how AEO2026 splits its growth.
3. **The data-center path after 2028** (8%, then 4%, then 2%) is an assumption; LBNL stops at 2028.
4. **The transmission calibration uses RFF's high-demand case** with this model's high-load path as a stand-in. At central load, current law with BAAJA reaches only 1.7× the 2020 system by 2050, under NTP's 2.1-2.6×. Either NTP's mid demand grows faster than this model's central, or the response is still too low.
5. **The four pressures are weighted 1, 1, 1.5 and 1**, chosen by judgment except load, which was calibrated with the ceiling. Curtailment never acts.
6. **The line-mile ceiling's crew growth (8% a year)** is a judgment between the delivery model's line-worker ceiling (stricter) and the 2013 record year (looser).

## What a reviewer should challenge

- **The build ceiling's form.** It is one national number for wind and solar together, the smaller of two constraint paths times a siting share. Should it be split, made to grow with investment (as the engine's `kGrow` does), or tied to the delivery model's installer and electrician supply? Does it double-limit with the engine's own `industry` capacity and the grid connection limit?
- **Whether storage and queue congestion should act at all.** Both are inert because the engine's grid limit binds first and its curtailment stays low. Is the engine's curtailment (`curtNet`) too low against ERCOT and CAISO's 4-6%?
- **The builder's transmission-growth term (`gpTx`) starts with the builder, not with its first lines.** It should probably wait for `line_arrival` (2037-38).
- **Gas retirements.** The engine never retires gas plants. With high data-center load that may be right; with the standard it may keep too much gas capacity.
- **Data-center load and the standard.** BAAJA sec. 2107 makes large loads pay their own transmission; the engine does not model who pays. Data centers' own clean-power buying is not modeled either.
- **The NTP shortfall at central load** (item 4 above).
- **The versioning gap.** The results of record carry no results header, so the toolkit cannot check `MOD-energy`'s version. `CHANGELOG.md` starts here at 0.2.0.
- **Whether the demand world should become the results of record.** That would change the clean power booking: the standard's payments and CLI-5H's bill credit. It is a lead and Espen decision.
