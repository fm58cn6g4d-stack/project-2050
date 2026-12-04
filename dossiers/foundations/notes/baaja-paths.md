# BAAJA in the baseline: two capacity paths, timeline estimates and goals

Role: the findings of the BAAJA re-run of the energy and delivery models, asked for by Espen on December 4, 2026 (`DEC-2026-12-04-42`: "recheck for BAAJA and effect of additional grid provisions of project 2050, calculate timeline estimates and use to set plan goals"). Status: **draft, December 4, 2026.** It is a scenario analysis that books nothing; the clean power booking and the energy model's results of record are unchanged until the lead books a change. Model outputs: `models/tools/energy/baaja_results.md` (generated) and `models/tools/delivery/results.json`, key `baaja_paths` (`MOD-delivery` 0.9.0). Levers: `models/tools/delivery/baaja_paths.csv`; agency facts: `models/tools/delivery/baaja_agencies.csv`. Background on the law: `dossiers/foundations/notes/baaja.md`. **Superseded in part:** the 2035 clean-power figures, the transmission totals and goals 2-4 below use a hand-set transmission effect, and `claude/energy-tx-demand` (`MOD-energy` 0.2.x, the demand-responsive energy model, the next PR) replaces them. Take the staffing, line-date and HUD results from this note, and the energy figures and goals from that branch.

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
- **The plan's own grid provisions: about 3 points in 2035 on this run, but most of it is credited too early.** The grid statute and the standby builder (CLI-6, CLI-10) add about 3 points in 2035 and 1.4 TW-miles by 2035 on top of BAAJA. Most of that is the builder (the statute adds about 0.3), and the engine credits the builder before its first lines can carry power in 2037-38. About 1.1 points come from its connection access (reconductoring and upgrades in existing rights-of-way, plausible from 2030-31). About 0.8 come from a transmission-growth bump that credits new lines too early. With transmission that responds to demand and a ceiling on wind and solar building (the next branch, `claude/energy-tx-demand`), the two add nothing in 2035 and about 1.5 points in 2040.
- **The standard's payments nearly vanish.** Suppliers fall short of the path far less, so the capped payments drop from about $163 billion over FY2030-39 to $17-18 billion. The clean power booking (CLI-3A.02) still carries the pre-BAAJA figure. That is a receipt and an outlay of the same size; the bill credit it funds (CLI-5H) is the part a rebooking would have to look at. This note books nothing.
- **The physical build is the catch.** The central case needs about 3,560 miles of 345 kV+ line a year at its peak. That is under the record year (3,980 in 2013) but above the best three years (2,510), and nearly double the pre-BAAJA plan's 1,836. RFF's figure would need about 4,660 miles, above any year on record. This is why the central case stays below RFF.
- **The builder's first lines** (`baaja.py`, `line_arrival`). The sum is: the builder starts, takes a year to pick projects, goes through BAAJA's review, then about three years of construction. BAAJA's review is about 2.5 years at full staff (range 2 to 3.5), stretched by the capacity index.
  - **Path E:** the builder starts in 2030 (`DEC-2026-12-04-22`); first lines carry power in **2037** (range 2035-39).
  - **Path L:** the builder also starts in 2030; its thinner review staff stretch the review (capacity 0.83 against Path E's), and first lines still carry power in **2037** (range 2035-39). An earlier version also moved Path L's start to 2031, counting the understaffing twice (the review of #588).
  - **Without BAAJA,** the same builder would deliver in 2039-40. #577's "after 2036" holds, now with a date. The transmission effect does not move these dates; they rest on review and construction time.

## What BAAJA does not fix

- **Transformers.** Large power transformers take two to four years to deliver and their prices rose 73% in 2020-25 (`physical_limits.csv`). BAAJA has nothing on supply. The pooled early orders (`DEC-2026-12-04-42`) are the plan's tool.
- **Line crews.** #577 found about 5,000 more line workers needed a year than can be trained through 2036, at the pre-BAAJA pace (1,836 miles at peak). The central case raises the peak to about 3,560 miles, so the need for line workers nearly doubles. The FY2029 apprenticeships (#577) become the plan's binding step for the 2035 goal, and they likely need to be larger than #577 sized them.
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

1. **Assume Path L for plan goals; treat Path E as the upside and the 2027-28 ask.** Path E depends on a divided government passing staff money in FY2027-29. For clean power the choice barely matters (79.3% against 79.5%). It matters for agency dates (about two years); the builder's first lines arrive in 2037 on both paths, a few months later on Path L.
2. **Clean power, 2035:** plan on **78%**, up from "73% or lower". That is about a point under the central 79% to allow for transformers and line crews, which the engine does not limit; the range is 76-83%. Keep the standard at 80% by 2035. The central case reaches 80% in 2036, and the high end in 2035, so 80% by 2035 is now a stretch the plan can reach, not a target it is built to miss.
3. **Grid lines:**
   - Set the goal as the **public builder's first new lines carrying power in 2037** (both paths; range 2035-39).
   - Add about **18 TW-miles of transmission in 2026-35 and about 39 by 2040**, against 12.7 and 22.8 before BAAJA. That is a peak of about 3,500 miles of 345 kV+ line a year in the late 2030s.
4. **Size the line-worker apprenticeships and pooled transformer orders to the central build, not the pre-BAAJA one.** These, not permitting, are what stand between 78% and 80%.
5. **Keep the plan's grid provisions** (CLI-6, CLI-10) and the builder's start in 2029-30, mainly for 2040. Their 2035 value here (about 3 points) is mostly credited before the builder's lines exist; see the energy section.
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
