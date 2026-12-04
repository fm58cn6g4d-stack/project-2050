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
| **Wind and solar build ceiling** (`vreCap`) | Built from named, sourced constraints, not past growth (Espen, December 4). It counts utility, developer, union and state action from 2026 and the plan's federal measures from 2029. The ceiling is the smaller of what equipment supports (45 GW a year in 2025, +9% a year in 2026-28, +15% from 2029) and what the workforce supports (42 GW, +7% a year in 2026-29, +15% from 2030). It is then cut to the share of projects that can find a site: 85%, rising to 93% by 2033 from 2026 (Espen expects more state reforms). About 57 GW in 2030, 90 in 2033, 118 in 2035 | See "Sources for the build ceiling" below; every row of `demand_response.csv` names its sources and marks [P] or [S]. A history-based ceiling (12% a year) is kept as a reference only | **Binds through the mid-2030s and sets the 2035 figure** |
| **Price feedback** | Already in the engine: retail price changes move load at −0.12, with a lag; data centers now at −0.05 | engine (SRC-0077) | Unchanged |
| **Retirements** | Already economic for coal (going-forward cost against the cheapest replacement, plus the scheduled and rule-driven exits); gas plants never retire | engine | Not changed; see challenges |

## What it shows (Path L, the decided set, BAAJA in the baseline)

| Step | Clean power 2035 / 2040 | 80% in |
| --- | --- | --- |
| Hand-set transmission effect (the earlier run) | 79% / 96% | 2036 |
| Transmission responds to need | 82% / 97% | 2035 |
| + data centers on their own path | 81% / 96% | 2035 |
| + queue congestion, + storage response | 81% / 96% | 2035 |
| **+ the sourced build ceiling (equipment, workforce, siting): the demand world** | **69% / 94%** | **2037** |
| The plan's orders and training a year earlier; two years earlier | 71%; 73% (2035) | 2037 |
| Build constraints at their high ends; low ends | 78%; 61% (2035) | 2036; 2040 |
| High data-center load; low load | 64%; 75% (2035) | 2039; 2036 |
| Favourable corner; hard corner | 85%; 55% (2035) | 2035; 2042 |
| Reference: a history-based ceiling (12% a year from 2025) | 70% / 94% | 2037 |
| Without BAAJA | 67% / 85% | 2039 |

- **The binding constraint has moved.** It is no longer transmission or permitting but the workforce ramp in 2029-33, with equipment close behind. Transmission runs ahead of what can be connected.
- **Starting early is the strongest lever:** each year earlier adds about 2 points in 2035.
- **BAAJA adds about 2 points in 2035 and 9 in 2040.**
- **The standard's payments rise to about $193 billion** over FY2030-39, above the booked $163 billion.

## Sources for the build ceiling

From two research passes on December 4. [P] means read in the primary source; [S] means a snippet or secondary report. The full notes, with URLs, were working files and are not in the repository; the key sources are named in each row of `demand_response.csv`.

**Equipment:**
- **Built and planned:** EIA: 53 GW added in 2025; 86 GW planned for 2026, including 43.4 GW solar and 11.8 GW wind [P].
- **Shortfall and imports:** Wood Mackenzie: a 30% power-transformer shortfall in 2025; about 80% of power transformers imported; step-up transformer demand up 274% since 2019 [P].
- **Lead times:** over 160 weeks for step-up transformers and 125 weeks for breakers in 2026 (Reuters [P]).
- **New factories:** about $1.8-2 billion of U.S. expansions arriving 2026-28: Hitachi South Boston, Siemens Energy Charlotte, Prolec GE, Hyundai [P/S].

**Utility actions now:**
- **Procurement:** utilities are reserving factory slots, prepaying and signing long-term deals (Reuters, July 2026 [P]).
- **Capital spending:** $208 billion in 2025, +16% (EEI), and about $1.3 trillion for 2026-30 (S&P) [P/S].
- **Resource plans:** about 20 GW a year of wind and solar to 2035 (RMI, July 2026 [P]). Most of the rest comes from merchant and corporate buyers.
- **Interconnection:** record numbers of interconnection agreements in CAISO, ERCOT, SPP and MISO, 536 GW in all (LBNL Queued Up 2026 [S]). The bottleneck is getting from agreement to operation.
- **The credit deadline:** the 2025 budget law's deadline drives a 2026-27 rush (BNEF [P]).

**Workforce:**
- **Solar jobs:** 280,119 in 2024 (IREC [S]); about 53,000 short for 2026's build (USEER/IREC [S]).
- **Apprentices:** IBEW apprentices up 7-8% a year since 2020 [S]; energy-industry registered apprentices +14% in FY2025 (DOL [S]).
- **Projections:** BLS projects solar installers +42% and wind technicians +50% over 2024-34 [P]. NREL has solar labor per MW falling about 10% a year to 2030 [S].
- **Precedent:** solar jobs grew about 18.5% a year in 2010-16 [S].
- **Competition:** data-center construction competes for electricians [S].

**Siting:**
- **LBNL's 2024 developer survey:** at least 30% of applications cancelled and half delayed; local ordinances the top cause for solar [P].
- **Sabin Center:** contested projects up from 293 (2023) to 567 (2026); new local restrictions slowing [P/S].
- **State siting reforms in force by 2024-27:** Michigan, New York, California, Illinois, Maryland, Virginia [S]. Some states are moving the other way: Ohio, Louisiana, Arkansas [S]. Espen expects more reforms as states focus on energy costs and the grid; the central 2033 share (93%) reflects that judgment.

**Not found:**
- a published growth rate for U.S. transformer capacity;
- a named U.S. utility capacity-reservation deal with a dollar figure;
- any published labor-based ceiling in GW a year;
- a sourced share of projects lost to local siting. The 15% is an estimate.

### The grid statute, the builder and the 2026-35 transmission

- **The grid statute and builder in 2035, Path L.**
  - **Demand world:** they add nothing (69.3% with them, 69.4% without; about 1.5 points in 2040).
  - **Corrected hand-set run:** they add 2.4 points, about 2.0 from the builder and 0.3 from the statute.
  - **The builder's 2.0 points come before its lines exist (2037-38).** About 1.1 is the grid program's connection access (`gpRecon`: reconductoring and upgrades in existing rights-of-way). About 0.8 is its transmission-growth bump (`gpTx`), which credits new lines too early. A reviewer should decide whether `gpTx` should wait for the builder's line arrival year.
- **Transmission 2026-35, Path L, demand world: 22.5 TW-miles.**
  - current law without BAAJA, 10.8;
  - the plan's own pull without BAAJA, +2.4;
  - BAAJA, +9.2;
  - the grid statute and builder, +0.1.
  - Reconductoring counts as connection capacity in GW, not TW-miles.

## What I was unsure of

1. **The build ceiling's constraints are the largest inputs.** They are now sourced (above), but each growth rate is still a reading of the sources, not a published figure. Moving all of them to their high ends gives 78% in 2035; to their low ends, 61%. The workforce's 15% a year from 2030 is the most consequential. It adds 3% of productivity to 12% of headcount growth, and the delivery model's own electrician balance should check it.
2. **Base load growth without data centers (0.4%).** It rests on 2014-23 history, when total use was flat while data centers grew. The engine's old 1.1% (AEO2026) holds some data-center growth and some electrification that the engine also adds itself, so it may have double counted. A reviewer should check how AEO2026 splits its growth.
3. **The data-center path after 2028** (8%, then 4%, then 2%) is an assumption; LBNL stops at 2028.
4. **The transmission calibration uses RFF's high-demand case** with this model's high-load path as a stand-in. At central load, current law with BAAJA reaches only 1.7× the 2020 system by 2050, under NTP's 2.1-2.6×. Either NTP's mid demand grows faster than this model's central, or the response is still too low.
5. **The four pressures are weighted 1, 1, 1.5 and 1**, chosen by judgment except load, which was calibrated with the ceiling. Curtailment never acts.
6. **The line-mile ceiling's crew growth (8% a year)** is a judgment between the delivery model's line-worker ceiling (stricter) and the 2013 record year (looser).

## What a reviewer should challenge

- **The build ceiling's form.** It is one national number for wind and solar together, the smaller of two constraint paths times a siting share. Should it be split, made to grow with investment (as the engine's `kGrow` does), or tied to the delivery model's installer and electrician supply? Does it double-limit with the engine's own `industry` capacity and the grid connection limit?
- **Whether storage and queue congestion should act at all.** Both are inert because the engine's grid limit binds first and its curtailment stays low. Is the engine's curtailment (`curtNet`) too low against ERCOT and CAISO's 4-6%?
- **The builder's transmission-growth term (`gpTx`) starts with the builder, not with its first lines.** It should probably wait for `line_arrival` (2037-38).
- **RTO interconnection reforms.** The research suggests +10-20% throughput in 2026-28 and +25-35% by 2030 where connect-and-manage is used. The engine has no separate lever for them; they matter only where the grid limit binds.
- **Gas retirements.** The engine never retires gas plants. With high data-center load that may be right; with the standard it may keep too much gas capacity.
- **Data-center load and the standard.** BAAJA sec. 2107 makes large loads pay their own transmission; the engine does not model who pays. Data centers' own clean-power buying is not modeled either.
- **The NTP shortfall at central load** (item 4 above).
- **The versioning gap.** The results of record carry no results header, so the toolkit cannot check `MOD-energy`'s version. `CHANGELOG.md` starts here at 0.2.0.
- **Whether the demand world should become the results of record.** That would change the clean power booking: the standard's payments and CLI-5H's bill credit. It is a lead and Espen decision.
