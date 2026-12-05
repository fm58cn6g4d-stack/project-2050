# BAAJA in the baseline: two capacity paths, timeline estimates and goals

Role: the findings of the BAAJA re-run of the energy and delivery models, asked for by Espen on December 4, 2026 (`DEC-2026-12-04-42`: "recheck for BAAJA and effect of additional grid provisions of project 2050, calculate timeline estimates and use to set plan goals"). Status: **draft, December 4, 2026; the demand-world section and the recommended goals were revised the same day by the Fable review (`MOD-energy` 0.2.1, `dossiers/foundations/notes/fable-energy-review.md`).** It is a scenario analysis that books nothing; the clean power booking and the energy model's results of record are unchanged until the lead books a change. Model outputs: `models/tools/energy/baaja_results.md` (generated) and `models/tools/delivery/results.json`, key `baaja_paths` (`MOD-delivery` 0.9.1). Levers: `models/tools/delivery/baaja_paths.csv`; agency facts: `models/tools/delivery/baaja_agencies.csv`. Background on the law: `dossiers/foundations/notes/baaja.md`.

**Whole budget first (unchanged by this note):** FY2040 deficit $2,303.8 billion (4.25% of GDP); debt 116.0% of GDP in FY2040 and 113.5% in FY2056; the goal is under 100%.

## The two paths

- **Path E (early).** From FY2027 to FY2029 Congress steadily raises appropriations and staff at the permitting agencies (FERC, Energy, BLM, FWS, the Corps' regulatory program, EPA, NOAA Fisheries) and at HUD. Half a year of hiring at each agency's own record pace in FY2027 (the year began under the outgoing Congress), the full record pace in FY2028-29. BAAJA's own authorizations ($150 million a year for ESA consultation, sec. 1307; $20 million a year for the Permitting Improvement Fund) are appropriated.
- **Path L (late).** A tenth of the record pace in FY2027 and a quarter in FY2028; the re-staffing plan is enacted in 2029 with the plan's first budget bill (half a year in FY2029).
- **Both.** From FY2030 the plan funds every agency at its record pace until it reaches its target. No agency is assumed to beat its own record. The record is read two ways, as a percentage of the agency's size and as staff added a year (`DEC-2026-12-04-25`); the model does not choose.

Every lever and its basis is a row in `baaja_paths.csv`. The ones that matter most:
- **Targets:** September 2024 staff plus BAAJA's added work: 15% at FERC, 10% at BLM, FWS and the Corps, 5% at Energy, EPA and NOAA Fisheries. No published estimate of the staff BAAJA needs exists, so these are labeled assumptions.
- **Reviewers needed for the effect:** 40% of BAAJA's effect needs no added reviewers (range 30-60%). That share covers suit limits and remand-only remedies, the backstop's legal test, the reconductoring exclusion, and grant money no longer triggering review. The rest depends on reviewers meeting the new deadlines.
- **Productivity lag:** new staff become productive after a year (range one to three; the Corps puts full proficiency of a wetland specialist at two to three years).

## What the agencies lost, and how fast they come back

OPM's September files: staff on board, September 2024 and 2026.

| Agency | 2024 | 2026 | Target (due FY2030; FHWA FY2031; HUD FY2034) | Path E: reaches target (percentage / number reading) | Path L |
| --- | --- | --- | --- | --- | --- |
| FERC | 1,577 | 1,359 | 1,814 | FY2038 / FY2039 | FY2040 / FY2040 |
| Energy (less FERC) | 15,795 | 12,082 | 16,585 | FY2032 / FY2032 | FY2034 / FY2034 |
| BLM (adjusted) | 10,925 | 9,395 | 12,018 | not by 2040 | not by 2040 |
| FWS (adjusted) | 9,067 | 7,254 | 9,974 | FY2037 / FY2036 | FY2039 / FY2038 |
| Corps regulatory (estimated) | 1,300 | 1,000 | 1,430 | FY2034 / FY2034 | FY2036 / FY2036 |
| EPA | 16,839 | 12,351 | 17,681 | FY2036 / FY2035 | FY2037 / FY2037 |
| NOAA Fisheries (estimated) | 2,931 | 2,360 | 3,078 | not by 2040 | not by 2040 |
| HUD | 8,843 | 5,845 | 9,145 | FY2040 / FY2038 | not by 2040 / FY2040 |
| FHWA | 3,013 | 1,971 | 3,013 | FY2038 / FY2037 | FY2040 / FY2038 |

How to read the table:
- **Adjusted and estimated rows.** BLM and FWS are adjusted because Interior moved IT, HR and wildland-fire staff to the Secretary's office. The raw counts are 5,773 and 6,268. BLM's base is the 2024 count less Interior's whole-department fall of 14%. FWS's base is the 2024 count less its biologists' fall of 20%. OPM cannot separate the Corps' regulatory program or NOAA Fisheries; both rows are estimates from press reports [S].
- **The verdicts.** Every agency here is **late on both paths and both readings**. That is a new verdict for the permitting agencies and FHWA, which #577 did not test. Path E brings each about two years sooner than Path L, which is what three years of early money buys.
- **HUD.** Before this run HUD was not staffed by 2040 on either reading. Path E brings it to FY2038-40; Path L leaves it at FY2040 or later.
- **Why so slow.** The losses (14-35% at whole agencies, 20-33% in the reviewing occupations) are large against records of 1.5-6% a year. FAS's point holds: the law "assumes a government we haven't built yet" (SRC-6209).
- **What would change it.** Only hiring faster than any agency's record would change these verdicts. If the plan wants that, it needs its own tools: direct-hire authority, pay flexibility of the kind BAAJA gives FERC (sec. 2241), and rehiring the 2025 departures. The delivery model does not assume them.

## Energy: clean power and the grid with BAAJA built in

*This section's central case uses a hand-set transmission effect. Option 2, the next section, replaces it with a mechanism; the hand-set figures stay as its cross-check. Its figures are from before 0.2.1, which stops crediting the builder's new lines before they arrive: the hand-set Path L figure is now 78.1% in 2035 (`baaja_results.md`, `MOD-energy` 0.2.2).*

The engine's permitting effect (the `phi` lever: faster interconnection, less attrition in the queue, faster transmission growth) now takes BAAJA's strength in each year from the agencies' capacity. On Path E that strength is 0.66 in 2030 and 0.90 in 2031; on Path L it is 0.64 and 0.87 (full strength is 0.75 and 1.0). The "bill fails" case is gone.

**The transmission effect, central and range** (Espen, December 4: shift the range up toward RFF, since this run adds the plan's provisions and a Democratic government from 2029). Two independent models of BAAJA find large transmission gains:
- RFF: about 30% more transmission capacity by 2041 than without the law (SRC-4789; EV-CLP-745).
- Rhodium: 1.9-2.6 TW-miles a year of interregional additions through 2040, against 0.7 in 2015-24 (SRC-4788; EV-CLP-743).

The engine's own permitting effect gives about +9% by 2041, a third of RFF's. Both outside models start from current policy. This run adds a FERC and DOE that, from 2029, use the backstop without corridors and select lines through the required regional and interregional plans, plus the plan's grid statute and builder. So the central case raises the engine's transmission effect from 1.0 to 2.0 points (+18% at full strength by 2041, about 60% of RFF's gain). The engine's default is the low end and RFF's figure the high end. Below RFF in the central case because RFF ran high demand, 2024 costs and no tariffs, and neither outside model limits line crews or transformers (`baaja_paths.csv`, `pm_tx_central`, `pm_tx_low`, `pm_tx_high`).

| Case | Clean power 2030 / 2035 / 2040 | First year at 80% | TW-miles added 2026-35 / 2026-40 | Peak 345 kV+ line miles a year | Standard's payments FY2030-39 |
| --- | --- | --- | --- | --- | --- |
| Decided set before BAAJA (results of record) | 57% / 73% / 87% | 2038 | 12.7 / 22.8 | 1,836 | $163B |
| Decided set, BAAJA at full strength (every agency at target) | 57% / 80% / 96% | 2035 | 19.1 / 40.7 | 3,578 | $12B |
| **Path E** (central) | 57% / **79.5%** / 96% | **2036** | 18.5 / 39.4 | 3,567 | $17B |
| **Path L** (central) | 57% / **79.3%** / 96% | **2036** | 18.3 / 39.0 | 3,560 | $18B |
| Path L, low end (the engine's default effect) | 57% / 76% / 93% | 2036 | 15.5 / 30.7 | 2,642 | $84B |
| Path L, high end (RFF's effect) | 57% / 83% / 97% | 2035 | 21.8 / 49.7 | 4,662 | $3B |
| Path L without the plan's grid statute and builder | 57% / 76% / 92% | 2036 | 16.8 / 33.8 | 2,912 | $85B |

- **BAAJA, with the plan and a government that uses it, moves the 2035 figure from 73% to about 79%, within reach of the standard's 80%.** The range is 76% to 83%. The paths differ by a fifth of a point: agency staffing governs only part of the law's effect, and by 2032 both paths have most of it. The standard's 80% arrives in 2036 on the central case (2035 at the high end), against 2038 before BAAJA.
- **The plan's own grid provisions (corrected December 4; see the demand-world section).** An earlier version said the grid statute and the builder (CLI-6, CLI-10) add about 3 points in 2035. On the current engine (`MOD-energy` 0.2.2) the hand-set run gives about 1.8 points: about 1.5 from the builder and 0.4 from the statute (they overlap). On 0.2.0 it gave 2.4 (2.0 and 0.3), when the engine's grid program added both connection access (reconductoring and upgrades in existing rights-of-way, about 1.1 points) and transmission growth (about 0.8 points) from the builder's start; 0.2.1 makes the transmission growth wait for the builder's first lines (2037), so what remains before then is mostly connection access. In the demand world the two add nothing in 2035 and about 1.5 points in 2040.
- **The standard's payments nearly vanish.** Suppliers fall short of the path far less, so the capped payments drop from about $163 billion over FY2030-39 to $17-18 billion. The clean power booking (CLI-3A.02) still carries the pre-BAAJA figure. That is a receipt and an outlay of the same size; the bill credit it funds (CLI-5H) is the part a rebooking would have to look at. This note books nothing.
- **The physical build is the catch.** The central case needs about 3,560 miles of 345 kV+ line a year at its peak. That is under the record year (3,980 in 2013) but above the best three years (2,510), and nearly double the pre-BAAJA plan's 1,836. RFF's figure would need about 4,660 miles, above any year on record. This is why the central case stays below RFF.
- **The builder's first lines** (`baaja.py`, `line_arrival`). The sum is: the builder starts, takes a year to pick projects, goes through BAAJA's review, then about three years of construction. BAAJA's review is about 2.5 years at full staff (range 2 to 3.5), stretched by the capacity index.
  - **Path E:** the builder starts in 2030 (`DEC-2026-12-04-22`); first lines carry power in **2037** (range 2035-39).
  - **Path L:** the builder also starts in 2030; its thinner review staff stretch the review (capacity 0.83 against Path E's), and first lines still carry power in **2037** (range 2035-39). An earlier version also moved Path L's start to 2031, counting the understaffing twice (the review of #588).
  - **Without BAAJA,** the same builder would deliver in 2039-40. #577's "after 2036" holds, now with a date. The transmission effect does not move these dates; they rest on review and construction time.

## Option 2: transmission that responds to need

*Superseded for the 2035 figure by the demand world below, which adds a ceiling on wind and solar building; its transmission results still hold. The table's figures are from before 0.2.1.*

The lead's brief (December 4, at Espen's request) replaces the hand-set effect above with a mechanism in the engine (option `txDemand`; levers in `baaja_paths.csv`). Each year transmission growth is pulled up by four pressures:
- the backlog of wind and solar waiting to connect;
- curtailment above 2%;
- electricity growth above 1% a year;
- the clean standard's shadow price.

The most the pull can add rises with BAAJA's strength that year. It was 0.3 points without the law; it is now 4 points at full strength, calibrated so that at RFF's high demand BAAJA adds about +31% by 2041 against RFF's +30% (+32% before `MOD-energy` 0.2.3 took generation replacing retired coal out of the load pressure; the ceiling stays 4 points). Growth is then capped by a line-mile ceiling. The ceiling starts at the best three years on record (2,510 miles a year) in 2030 and rises 8% a year as the line-worker apprenticeships and pooled orders take hold, up to the 2013 record of 3,980.

| Case (2035) | Clean power | First year at 80% | TW-miles added 2026-35 / 2026-40 | Line miles a year, 2033 / 2035 / 2037 | Standard's payments FY2030-39 |
| --- | --- | --- | --- | --- | --- |
| Before BAAJA, results of record | 73% | 2038 | 12.7 / 22.8 | 1,505 / 1,708 / 1,836 | $163B |
| Before BAAJA, demand-responsive | 75% | 2037 | 14.3 / 26.2 | 1,710 / 1,944 / 2,090 | $128B |
| **Path E, option 2** | **83%** | **2035** | 22.1 / 47.9 | 3,162 / 3,688 / 3,980 | $2B |
| **Path L, option 2** | **82%** | **2035** | 21.9 / 47.6 | 3,162 / 3,688 / 3,980 | $4B |
| Path L, low end (ceiling a quarter lower, crews +5% a year) | 80% | 2035 | 19.9 / 43.2 | 2,845 / 3,203 / 3,532 | $11B |
| Path L, high end (ceiling a quarter higher, crews +15% a year) | 84% | 2035 | 24.2 / 50.4 | 3,699 / 3,980 / 3,980 | $1B |
| Path L without the plan's grid statute and builder | 81% | 2035 | 21.7 / 47.2 | 3,074 / 3,688 / 3,980 | $13B |
| Cross-check, Path L, hand-set 2.0 points | 79% | 2036 | 18.0 / 38.5 | 2,450 / 2,986 / 3,328 | $27B |

**Against the independent studies** (`baaja_results.md`):
- **RFF:** +21% by 2041 at the engine's demand and +32% at RFF-like high demand (RFF: +30%). On 0.2.3 (the demand world, retirement replacement out of the load pressure): +14% and +31%.
- **DOE's National Transmission Planning Study:** current law with BAAJA reaches 2.0 times the 2020 system by 2050, 2.4 at high demand (the study: 2.1-2.6); the plan reaches 2.4 times. On 0.2.3 in the demand world: 1.6 and 2.2 times; the plan 2.4.
- **Princeton REPEAT:** 3.6% a year over 2030-40, above REPEAT's "2% or more".
- **Rhodium:** 3.2 TW-miles a year of all transmission over 2026-40, against Rhodium's 1.9-2.6 a year for interregional lines alone.
- **DOE's Needs Study:** the plan is +29% by 2035, short of the study's +64%. The study measures need, not what crews can build.

**What it shows:**
- **The line ceiling is now what binds.** From 2033 transmission runs at the ceiling, not at what demand asks for. The 2035 result therefore rests on the crew ramp: about 3,200 miles in 2033 and 3,700 in 2035, 1.3 to 1.5 times the best three years on record, and the 2013 record every year from 2037.
- **The delivery model's own test is more pessimistic.** Its line-worker test (#577) finds crews short even at the pre-BAAJA plan's 1,836 miles, unless the apprenticeships lift its 1.5-point ceiling.
- **The plan's grid provisions add about a point in 2035** (82% against 81%). Demand already pulls transmission to the ceiling, so the builder and grid statute mostly bring lines forward in 2030-33.
- **The builder's first-line years do not change** (2037 on both paths; Path L a few months later). They rest on review and construction time.
- **The hand-set cross-check is 3 to 4 points lower** (79%, with 80% in 2036). Option 2 is higher because demand keeps pulling and the ceiling, not a fixed rate, sets the pace.
- **One correction to the BAAJA paths runs.** The builder's start year now also moves the builder's transmission ramp, not just its curtailment term. Before, the engine started that ramp in 2029 whatever the path. When Path L's builder started in 2031 (0.2.0), this moved the hand-set Path L figure from 79.3% to 78.7%; with both paths' builder starting in 2030 (#588) and 0.2.1's line-arrival fix, it is 78.1%.

## The demand world (MOD-energy 0.2.0): what limits the build

The lead widened option 2 at Espen's request ("more responsive to demand in general, for transmission and more"). Every BAAJA case now runs in a demand world. The mechanisms, their evidence and what a reviewer should challenge are in `dossiers/foundations/notes/energy-demand-response.md`.
- **Data centers** follow LBNL's 2025 update (June 2026): 464 TWh in 2028 and 649 in 2030, about 47 GW more average load by 2030 than in 2025. (0.2.0 used the 2024 report and had 31 GW.)
- **Interconnection studies** slow as the queue grows, eased by BAAJA.
- **Storage** answers curtailment.
- **Siting** thins the pool of ready projects (0.2.1; before, it cut the ceiling).
- **Transmission** responds to need, as in option 2.
- **A ceiling on wind and solar building, built from named, sourced constraints rather than past growth** (Espen, December 4). It counts what utilities, developers, unions and states already do from 2026, and adds the plan's federal measures from 2029. The ceiling is the smaller of two supply limits:
  - **Equipment** (transformers, switchgear, inverters): supports about 45 GW a year in 2025. It grows 9% a year in 2026-28 as utilities reserve factory slots and about $2 billion of announced U.S. plant expansions arrive, then 15% a year from 2029 with the plan's pooled orders on top of utility buying. Sources: EIA, Wood Mackenzie, Reuters, EEI.
  - **Workforce:** supports about 42 GW a year in 2025. It grows 10% a year in 2026-29 (7% headcount with union apprenticeships and utility-union pipelines, IBEW apprentices up 7-8% a year, plus 3% productivity), then 15% a year from 2030 with the plan's training (about 12% headcount plus 3% productivity). 0.2.0 counted no productivity before 2030. Sources: IREC, USEER, BLS, DOL, NREL.
  - **Siting is not in the ceiling (0.2.1).** 0.2.0 cut the ceiling to 85% of itself, rising to 93% by 2033. That counted siting losses twice (the engine's queue attrition already holds them) and put the 2026 ceiling at 39 GW, below the 41-49 GW that EIA's inventory shows 2026 heading for. The share now scales the pool of ready projects, which is two to four times the ceiling, so siting does not limit the plan's build.

  Workforce binds. The central ceiling is about 46 GW in 2026, 61 in 2029, 71 in 2030, 108 in 2033 and 142 in 2035. Every number, its source and its range is in `models/tools/energy/demand_response.csv`. The ceiling grown at a fixed 12% a year from past growth is kept as a reference only.

| Path L, the decided set | Clean power 2035 / 2040 | 80% in | Standard's payments FY2030-39 |
| --- | --- | --- | --- |
| Option 2, transmission only (above) | 82% / 97% | 2035 | $6B |
| **Demand world, central (0.2.1)** | **73% / 95%** | **2037** | $118B |
| The plan's federal orders and training start a year earlier (2028-29) | 75% / 95% | 2036 | $89B |
| Two years earlier (2027-28: the 2027-28 exception) | 76% / 95% | 2036 | $72B |
| The build constraints at their high ends | 79% / 96% | 2036 | $24B |
| The build constraints at their low ends | 64% / 88% | 2039 | $331B |
| High / low data-center load | 67% / 80% (2035) | 2038 / 2036 | $304B / $23B |
| Favourable corner / hard corner | 85% / 59% (2035) | 2035 / 2041 | — |
| Reference: 0.2.0's ceiling (cut by siting, no productivity before 2030), on the new load path | 67% / 92% | 2038 | $243B |
| Reference: a history-based ceiling, 12% a year from 2025 | 68% / 93% | 2038 | $229B |
| Without BAAJA, demand world | 68% / 83% | 2040 | $280B |

What changes:
- **The build ramp sets the 2035 figure through 2034; from 2035 the grid's connection limit binds again.** The ceiling's starting level matters as much as its growth: each 5 GW on the 2026 ceiling is worth 3 to 4 points in 2035. Transmission runs ahead of what can be connected until 2034: the grid could take about 124 GW in 2033, against about 108 GW of building. The transmission range moves 2035 by under a point.
- **Starting early helps.** A year earlier adds about 1.5 points in 2035; two years, about 2.5. Starting in 2027-28 needs the 2027-28 exception: states, a Democratic Congress, or pooled orders placed as soon as the plan takes office.
- **BAAJA's gain is about 5 points in 2035 and 12 in 2040** (73% against 68%; 95% against 83%).
- **The plan's grid provisions** add nothing in 2035 (on 0.2.3, slightly less: 73.2% with them, 73.6% without, within the noise of the line ceiling) and about 1.5 points in 2040.
- **Unchanged:** both paths give the same clean power. The builder's first lines stay 2037 on both paths. Transmission is about 22.8 TW-miles by 2035.
- **The standard's payments are lower than booked** (about $118 billion over FY2030-39 against $163 billion; 0.2.0 had $193 billion). They swing from $24 billion to $331 billion across the build-constraint range. Nothing is rebooked.

**The grid statute and builder, and where the transmission comes from** (asked by Espen through the lead, December 4). Path L, 2035, re-run on the current engine (`MOD-energy` 0.2.3, December 5; the hand-set row is the same on 0.2.2):

| Run | All | Without builder | Without statute | Without either | Statute share | Builder share |
| --- | --- | --- | --- | --- | --- | --- |
| Demand world (0.2.3) | 73.2% | 73.6% | 73.2% | 73.6% | 0 | about -0.4 |
| Hand-set effect | 78.1% | 76.7% | 77.8% | 76.3% | about 0.4 | about 1.5 |

- **The "about 3 points" was a leftover.** It came from the hand-set run before the builder's start year moved its transmission ramp. It does not hold in the demand world.
- **How the engine credits the builder before 2037-38.** In 0.2.0's hand-set run its 2.0 points split into two parts. Connection access is about 1.1 points: 7.5 GW a year at half strength, standing for reconductoring and upgrades in existing rights-of-way. That is plausible before new lines exist, if the builder does that work from 2030-31. A transmission-growth bump was about 0.8 points, and that one was an artifact: it credited new lines years before they could carry power. 0.2.1 removed it (`gridLines`), which leaves the builder about 1.5 points in the hand-set run.

**Where 2026-35's transmission comes from** (Path L, demand world on `MOD-energy` 0.2.3, 22.8 TW-miles; the hand-set run's 18.0 has the same shape):

| Source | TW-miles |
| --- | --- |
| Current law without BAAJA | 10.7 |
| The plan's pull without BAAJA (the standard, credits and carbon price): utilities and regions building to meet it | +2.9 |
| BAAJA: utility and regional lines under its planning rules and FERC's backstop | +9.2 |
| The grid statute and builder (the line ceiling binds from 2033; the builder's new lines arrive in 2037) | 0 |

- **Reconductoring** is not in TW-miles. The engine counts the builder's reconductoring as connection capacity in GW, and does not model BAAJA's reconductoring exclusion (sec. 2102) separately.
- **The builder's own new lines** add nothing before 2037.

## What BAAJA does not fix

- **Transformers.** Large power transformers take two to four years to deliver and their prices rose 73% in 2020-25 (`physical_limits.csv`). BAAJA has nothing on supply. The pooled early orders (`DEC-2026-12-04-42`) are the plan's tool.
- **Line crews.** #577 found about 5,000 more line workers needed a year than can be trained through 2036, at the pre-BAAJA pace (1,836 miles at peak). The demand world's central case climbs to the 2013 record pace (about 4,000 miles a year) by 2037, more than double the pre-BAAJA peak, so the need for line workers more than doubles. The FY2029 apprenticeships (#577) become the plan's binding step for the 2035 goal, and they likely need to be larger than #577 sized them.
- **Agency staff.** Federal permitting staff are down 20-30% since early 2025 (SRC-6208). The table above has the agency-by-agency figures. BAAJA authorizes $150 million a year for ESA consultation and little else, and it penalizes officials for missed deadlines.
- **Interconnection.** The rules come from FERC within one to two years, but utilities' studies still take years. The engine's faster interconnection assumes the rules work.
- **Lock-in.** For non-federal sponsors, permit certainty (sec. 1401) protects the plan's approvals after 2029, but it also locks in any permit in effect from November 6, 2026, including ones issued earlier (`baaja.md`, open question 5). This analysis does not model it.

## HUD, housing and transportation

- **HUD staff against the plan's path.** Awards are sized to staff (`DEC-2026-12-04-20`). The plan's path is 6,670 staff in FY2030, 7,495 in FY2031 and 8,320 in FY2032.
  - **Path E:** HUD has 6,594-6,850 in FY2030 (99-103% of the path), 6,825-7,136 in FY2031 (91-95%) and 7,064-7,424 in FY2032 (85-89%).
  - **Path L:** HUD has 6,231-6,376 in FY2030 (93-96%), 6,449-6,663 in FY2031 (86-89%) and 6,675-6,950 in FY2032 (80-84%).
- **HUD launch schedule.**
  - **Path E:** the first-year launches can run on schedule, and the later launches (down-payment, the rest of the repair fund, full shared-record work) can come in 2031.
  - **Path L:** keep #577's stagger. Rental awards and construction loans open in 2030; down-payment, the full repair-fund programs and the full shared-record system come in 2031-32.
  - **Either path, `DEC-2026-12-04-40`:** repair money starts in 2030 through existing channels: public housing capital formulas, HOME and CDBG, and the Weatherization network. These need no new HUD architecture, only formula staff HUD already has. The simple part of the shared-record work goes first: publishing data HUD already collects, and common identifiers. Before BAAJA, CDBG and HOME grantees spent review time on the federal-money trigger, which the law removes; that should speed these channels. The sources do not quantify it.
- **The ROAD to Housing Act.** It is law: Public Law 119-101, July 11, 2026, enacted without the President's signature; CRS R49354; `dossiers/home/road-act.md`. It is *not* the reason for HUD's staffing need, but it adds to it: about 38 new duties and nine rules, with no money. Path E's early HUD money is, in practice, what lets HUD carry ROAD's duties before the plan.
- **Housing production.** No source quantifies BAAJA's effect on housing starts; NACo and others name only the general NEPA changes (SRC-6204, SRC-6205). The model claims no production effect.
- **Transportation.**
  - FHWA lost 35% of its staff and its environmental protection specialists fell from 142 to 72. It reaches its 2024 level in FY2037-38 on Path E and FY2038-40 on Path L.
  - BAAJA's repair exemption takes most of the formula program's repair work out of review. The construction-cost pressure #577 found is unchanged.
  - **Obligation window:** keep `DEC-2026-12-04-41`'s run to FY2038. On Path L the plan will probably use it. On Path E the exemption and earlier staff may make it unnecessary.

## Recommended plan goals and the path to assume

1. **Assume Path L for plan goals; treat Path E as the upside and the 2027-28 ask.** Path E depends on a divided government passing staff money in FY2027-29. For clean power the choice does not matter (73.2% on both in the demand world). It matters for agency dates (about two years); the builder's first lines arrive in 2037 on both paths, a few months later on Path L.
2. **Clean power, 2035: the plan works on 70%, with a goal of 75%** (`DEC-2026-12-04-46`; Espen chose the author's option over the Fable review's 73%; the options are in `fable-energy-review.md`, part 5). The demand world's central 73% leaves a 3-point cushion.
   - The demand world's central case gives 73% (range 64-79% as the sourced build constraints move, 67-80% as data-center load moves). With the plan's orders and training started a year early it gives 75%; two years early, 76%.
   - The standard stays at 80% by 2035, which the central case reaches in 2037.
   - A 75% goal is reachable with what the plan controls: orders and training started a year early give 75%, two years early 76%. Before the review it needed a two-year head start and the ramps near their high ends.
3. **Grid lines:**
   - The **public builder's first new lines carry power in 2037** (both paths; range 2035-39).
   - About **23 TW-miles of transmission added in 2026-35 and about 49 by 2040**, against 12.7 and 22.8 before BAAJA.
   - A build of about **3,200 miles of 345 kV+ line in 2033, rising to about 4,000 a year (the 2013 record pace) by 2037**.
4. **Make the build ramp a plan goal of its own, and start it early** (decided: `DEC-2026-12-04-47`, in round numbers):
   - wind and solar connections of about 70 GW a year in 2030, 110 in 2033 and about 140 from 2035, or more if started early (the demand world gives 71, 108 and 135-143);
   - pooled orders for transformers, switchgear and inverters placed from 2027-28 (`DEC-2026-12-04-42`);
   - electrician and installer training starting before FY2030;
   - interconnection: from 2035 the grid's connection limit, not crews, holds the build at about 140 GW a year;
   - siting help for counties (it does not limit the plan's build in the model, but it does where projects are scarce).
   - These, more than permitting or transmission, decide where 2035 lands.
5. **Keep the plan's grid provisions** (CLI-6, CLI-10) and the builder's start in 2029-30, for 2040, not 2035. In the demand world they add nothing measurable in 2035 (building binds) and about 1.5 points in 2040. Whatever the builder adds before 2037-38 comes from reconductoring and upgrades in existing rights-of-way, which BAAJA exempts from review (sec. 2102), not from new lines. The builder stays the plan's fallback where utilities do not build.
6. **Add a permitting-staff line for 2027-28 and from FY2029.**
   - *2027-28 ask (labeled exception):* appropriate BAAJA's ESA consultation authorization and fund FERC's, Energy's and the Corps' review staff in FY2027-28.
   - *From FY2029:* fund every reviewing agency at its record pace, and seek direct-hire and pay authority for reviewers. On the record pace alone, BLM and NOAA Fisheries are not back by 2040.
   - Its cost needs a budget run. It is small against the plan, a few hundred million dollars a year, but it is not estimated here.

## Pooled purchasing in other plan areas (`DEC-2026-12-04-42`)

Where the plan's demand is large, lumpy and meets a supply that takes years to grow, pooled early orders help: transformers and switchgear (the grid), heat pumps (the clean-heat standard's first step is above the record shipment, #577), school buses and transit buses (Moving America's bus replacement), and modular housing components for the housing plan's construction loans. Each should be sized to the delivery model's need and timed to the year it is short. That sizing is a follow-up for each dossier; this note gives none.

## The January 2035 state hand-overs (`DEC-2026-12-04-38`)

**Proposed: move the long-term care transfer (HLT-9's move of Medicaid home care users and the 90% long-term care payment) to January 1, 2036. Keep the health plan's last cohort on January 1, 2035.**

- **Why this one.** The long-term care transfer rests on state Medicaid home care systems and on the care workforce, where #577 finds the largest gap (about 490,000 workers). The health endpoint is mostly a federal move (Medicare, FEHB, the hospital insurance trust fund). Moving the long-term care transfer separates the two state Medicaid changes by a year and gives the care workforce a year more.
- **What else moves with it.** The bridge (HLT-4.01) runs one more year at about $27-30 billion; the long-term care benefit starts a year later; "everyone served" stays where the care dossier sets it (January 2037, or 2039 under #577's recommendation 2(a)).
- **Cost.** It saves money once, by timing, and changes nothing permanent. Part B runs $193 billion in FY2035 and $303 billion in FY2036 (`dossiers/care/6bcd-cost.md`); shifted a year, net of the bridge's extra year, federal outlays fall about $160 billion in FY2035, $100 billion in FY2036 and $45-64 billion in FY2037: $64 billion if the shifted year costs what FY2036 did ($367 billion less $303 billion), about $47 billion if costs keep growing 5.5% a year. The quick estimate below uses the lower figure; the higher one moves FY2056 debt by a few hundredths of a point more. FY2040 is unchanged.
- **Cost to the goals** (quick estimate, not a model run, `goal_cost.py --estimate`): $160B saving once in FY2035; $100B saving once in FY2036; $45B saving once in FY2037. About −0.7 points of FY2056 debt (113.5% → about 112.8%); gap to under 100%: about 12.8 points. FY2040 debt about −0.7 points. Household tests: not estimated here.
- **Still to do.** The care dossier confirms the sequence and the bridge's extension, and the booking comes later through the lead.

## Limits

- The capacity index weights the agencies by a judgment of their share of energy review work (FERC 25%, the Corps 20%, BLM and FWS 15% each, Energy and EPA 10%, NOAA Fisheries 5%). The verdicts do not depend on it; the energy figures move little with it.
- The engine applies BAAJA as one strength across interconnection, queue attrition and transmission growth. It does not separate the data-center cost rule or the gas and nuclear provisions.
- State capacity (FAS, SRC-6208) is not modeled: states take over ESA consultation and run their own siting.
- The OPM 2026 counts are preliminary, and some Defense records (the Corps) may be missing.
