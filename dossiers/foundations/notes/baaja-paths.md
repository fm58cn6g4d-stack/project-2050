# BAAJA in the baseline: two capacity paths, timeline estimates and goals

Role: the findings of the BAAJA re-run of the energy and delivery models, asked for by Espen on December 4, 2026 (December 4 decision -42 (PR #581): "recheck for BAAJA and effect of additional grid provisions of project 2050, calculate timeline estimates and use to set plan goals"). Status: **draft, December 4, 2026.** It is a scenario analysis that books nothing; the clean power booking and the energy model's results of record are unchanged until the lead books a change. Model outputs: `models/tools/energy/baaja_results.md` (generated) and `models/tools/delivery/results.json`, key `baaja_paths` (`MOD-delivery` 0.9.0). Levers: `models/tools/delivery/baaja_paths.csv`; agency facts: `models/tools/delivery/baaja_agencies.csv`. Background on the law: `dossiers/foundations/notes/baaja.md`.

**Whole budget first (unchanged by this note):** FY2040 deficit $2,303.8 billion (4.25% of GDP); debt 116.0% of GDP in FY2040 and 113.5% in FY2056; the goal is under 100%.

## The two paths

- **Path E (early).** From FY2027 to FY2029 Congress steadily raises appropriations and staff at the permitting agencies (FERC, Energy, BLM, FWS, the Corps' regulatory program, EPA, NOAA Fisheries) and at HUD. Half a year of hiring at each agency's own record pace in FY2027 (the year began under the outgoing Congress), the full record pace in FY2028-29. BAAJA's own authorizations ($150 million a year for ESA consultation, sec. 1307; $20 million a year for the Permitting Improvement Fund) are appropriated.
- **Path L (late).** A tenth of the record pace in FY2027 and a quarter in FY2028; the re-staffing plan is enacted in 2029 with the plan's first budget bill (half a year in FY2029).
- **Both.** From FY2030 the plan funds every agency at its record pace until it reaches its target. No agency is assumed to beat its own record. The record is read two ways, as a percentage of the agency's size and as staff added a year (December 4 decision -25 (PR #581)); the model does not choose.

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

| Case | Clean power 2030 / 2035 / 2040 | First year at 80% | TW-miles added 2026-35 / 2026-40 | Peak 345 kV+ line miles a year | Standard's payments FY2030-39 |
| --- | --- | --- | --- | --- | --- |
| Decided set before BAAJA (results of record) | 57% / 73% / 87% | 2038 | 12.7 / 22.8 | 1,836 | $163B |
| Decided set, BAAJA at full strength | 57% / 77% / 94% | 2036 | 15.9 / 31.4 | 2,653 | $75B |
| **Path E** | 57% / **76%** / 93% | **2036** | 15.5 / 30.9 | 2,645 | $82B |
| **Path L** | 57% / **76%** / 93% | **2036** | 15.5 / 30.7 | 2,642 | $84B |
| Path E without the plan's grid statute and builder | 57% / 73% / 88% | 2038 | 14.1 / 25.9 | 2,090 | $159B |
| Path E, transmission effect raised to RFF's (sensitivity) | 57% / 83% / 97% | 2035 | 22.0 / 50.4 | 4,673 | $2B |

- **BAAJA moves the 2035 planning figure from 73% to about 76% on both paths.** The paths differ by a tenth of a point. Agency staffing governs only part of the law's effect, and by 2032 both paths have most of it. The standard's 80% arrives in 2036 instead of 2038.
- **The plan's own grid provisions still matter.** The grid statute and the standby builder (CLI-6, CLI-10) add about 3 points in 2035 and 1.4 TW-miles by 2035 on top of BAAJA. They halve the standard's payments.
- **The builder's first lines** (`baaja.py`, `line_arrival`). The sum is: the builder starts, takes a year to pick projects, goes through BAAJA's review, then about three years of construction. BAAJA's review is about 2.5 years at full staff (range 2 to 3.5), stretched by the capacity index.
  - **Path E:** the builder starts in 2030 (December 4 decision -22 (PR #581)); first lines carry power in **2037** (range 2035-39).
  - **Path L:** the builder's effective start is 2031, because the reviewing agencies are under strength; first lines in **2038** (range 2036-40).
  - **Without BAAJA,** the same builder would deliver in 2039-40. #577's "after 2036" holds, now with a date.
- **Check against independent models.** RFF finds about 30% more transmission by 2041 with the bill (SRC-4789; EV-CLP-745). Rhodium finds 1.9-2.6 TW-miles a year of interregional additions through 2040 (SRC-4788; EV-CLP-743). The engine gives only about +9%, a third of RFF's figure.
  - Raised to RFF's figure (the sensitivity row), clean power reaches 83% in 2035. But that needs about 4,700 miles of 345 kV+ line a year, above the record of 3,980 (2013).
  - Both independent models start from current policy and leave out line crews and transformers. So the central case keeps the engine's own effect, and RFF's is an upside the plan can't count on until physical supply grows.

## What BAAJA does not fix

- **Transformers.** Large power transformers take two to four years to deliver and their prices rose 73% in 2020-25 (`physical_limits.csv`). BAAJA has nothing on supply. The pooled early orders (December 4 decision -42 (PR #581)) are the plan's tool.
- **Line crews.** #577 found about 5,000 more line workers needed a year than can be trained through 2036, at the pre-BAAJA pace (1,836 miles at peak). BAAJA raises the peak to about 2,640 miles, so the shortfall grows by roughly 40% unless the line-worker apprenticeships start in FY2029 as recommended.
- **Agency staff.** Federal permitting staff are down 20-30% since early 2025 (SRC-6208). The table above has the agency-by-agency figures. BAAJA authorizes $150 million a year for ESA consultation and little else, and it penalizes officials for missed deadlines.
- **Interconnection.** The rules come from FERC within one to two years, but utilities' studies still take years. The engine's faster interconnection assumes the rules work.
- **Lock-in.** Permit certainty (sec. 1401) protects the plan's approvals after 2029, but it also locks in 2026-28 approvals (`baaja.md`, open question 5). This analysis does not model it.

## HUD, housing and transportation

- **HUD staff against the plan's path.** Awards are sized to staff (December 4 decision -20 (PR #581)). The plan's path is 6,670 staff in FY2030, 7,495 in FY2031 and 8,320 in FY2032.
  - **Path E:** HUD has 6,594-6,850 in FY2030 (99-103% of the path), 6,825-7,136 in FY2031 (91-95%) and 7,064-7,424 in FY2032 (85-89%).
  - **Path L:** HUD has 6,231-6,376 in FY2030 (93-96%), 6,449-6,663 in FY2031 (86-89%) and 6,675-6,950 in FY2032 (80-84%).
- **HUD launch schedule.**
  - **Path E:** the first-year launches can run on schedule, and the later launches (down-payment, the rest of the repair fund, full shared-record work) can come in 2031.
  - **Path L:** keep #577's stagger. Rental awards and construction loans open in 2030; down-payment, the full repair-fund programs and the full shared-record system come in 2031-32.
  - **Either path, December 4 decision -40 (PR #581):** repair money starts in 2030 through existing channels: public housing capital formulas, HOME and CDBG, and the Weatherization network. These need no new HUD architecture, only formula staff HUD already has. The simple part of the shared-record work goes first: publishing data HUD already collects, and common identifiers. Before BAAJA, CDBG and HOME grantees spent review time on the federal-money trigger, which the law removes; that should speed these channels. The sources do not quantify it.
- **The ROAD to Housing Act.** It is law: Public Law 119-101, July 11, 2026, enacted without the President's signature; CRS R49354; `dossiers/home/road-act.md`. It is *not* the reason for HUD's staffing need, but it adds to it: about 38 new duties and nine rules, with no money. Path E's early HUD money is, in practice, what lets HUD carry ROAD's duties before the plan.
- **Housing production.** No source quantifies BAAJA's effect on housing starts; NACo and others name only the general NEPA changes (SRC-6204, SRC-6205). The model claims no production effect.
- **Transportation.**
  - FHWA lost 35% of its staff and its environmental protection specialists fell from 142 to 72. It reaches its 2024 level in FY2037-38 on Path E and FY2038-40 on Path L.
  - BAAJA's repair exemption takes most of the formula program's repair work out of review. The construction-cost pressure #577 found is unchanged.
  - **Obligation window:** keep December 4 decision -41 (PR #581)'s run to FY2038. On Path L the plan will probably use it. On Path E the exemption and earlier staff may make it unnecessary.

## Recommended plan goals and the path to assume

1. **Assume Path L for plan goals; treat Path E as the upside and the 2027-28 ask.** Path E depends on a divided government passing staff money in FY2027-29. For clean power the choice barely matters (76% either way). It matters for agency dates (two years) and for the builder's lines (a year).
2. **Clean power, 2035:** plan on **75%**, up from "73% or lower". That is a point under the model's 76% to allow for transformers and line crews, which the engine does not limit. Keep the standard at 80% by 2035 (December 4 decision -42 (PR #581)). The model reaches 80% in 2036.
3. **Grid lines:** set the goal as the **public builder's first new lines carrying power in 2038** (Path L; 2037 on Path E), with about 15.5 TW-miles of transmission added in 2026-35 and about 31 by 2040, against 12.7 and 22.8 before BAAJA.
4. **Keep the plan's grid provisions** (CLI-6, CLI-10) and the builder's start in 2029-30. They are worth about 3 points of clean power in 2035 on top of BAAJA.
5. **Add a permitting-staff line for 2027-28 and from FY2029.**
   - *2027-28 ask (labeled exception):* appropriate BAAJA's ESA consultation authorization and fund FERC's, Energy's and the Corps' review staff in FY2027-28.
   - *From FY2029:* fund every reviewing agency at its record pace, and seek direct-hire and pay authority for reviewers. On the record pace alone, BLM and NOAA Fisheries are not back by 2040.
   - Its cost needs a budget run. It is small against the plan, a few hundred million dollars a year, but it is not estimated here.

## Pooled purchasing in other plan areas (December 4 decision -42 (PR #581))

Where the plan's demand is large, lumpy and meets a supply that takes years to grow, pooled early orders help: transformers and switchgear (the grid), heat pumps (the clean-heat standard's first step is above the record shipment, #577), school buses and transit buses (Moving America's bus replacement), and modular housing components for the housing plan's construction loans. Each should be sized to the delivery model's need and timed to the year it is short. That sizing is a follow-up for each dossier; this note gives none.

## The January 2035 state hand-overs (December 4 decision -38 (PR #581))

**Proposed: move the long-term care transfer (HLT-9's move of Medicaid home care users and the 90% long-term care payment) to January 1, 2036. Keep the health plan's last cohort on January 1, 2035.**

- **Why this one.** The long-term care transfer rests on state Medicaid home care systems and on the care workforce, where #577 finds the largest gap (about 490,000 workers). The health endpoint is mostly a federal move (Medicare, FEHB, the hospital insurance trust fund). Moving the long-term care transfer separates the two state Medicaid changes by a year and gives the care workforce a year more.
- **What else moves with it.** The bridge (HLT-4.01) runs one more year at about $27-30 billion; the long-term care benefit starts a year later; "everyone served" stays where the care dossier sets it (January 2037, or 2039 under #577's recommendation 2(a)).
- **Cost.** It saves money once, by timing, and changes nothing permanent. Part B runs $193 billion in FY2035 and $303 billion in FY2036 (`dossiers/care/6bcd-cost.md`); shifted a year, net of the bridge's extra year, federal outlays fall about $160 billion in FY2035, $100 billion in FY2036 and $45 billion in FY2037. FY2040 is unchanged.
- **Cost to the goals** (quick estimate, not a model run, `goal_cost.py --estimate`): $160B saving once in FY2035; $100B saving once in FY2036; $45B saving once in FY2037. About −0.7 points of FY2056 debt (113.5% → about 112.8%); gap to under 100%: about 12.8 points. FY2040 debt about −0.7 points. Household tests: not estimated here.
- **Still to do.** The care dossier confirms the sequence and the bridge's extension, and the booking comes later through the lead.

## Limits

- The capacity index weights the agencies by a judgment of their share of energy review work (FERC 25%, the Corps 20%, BLM and FWS 15% each, Energy and EPA 10%, NOAA Fisheries 5%). The verdicts do not depend on it; the energy figures move little with it.
- The engine applies BAAJA as one strength across interconnection, queue attrition and transmission growth. It does not separate the data-center cost rule or the gas and nuclear provisions.
- State capacity (FAS, SRC-6208) is not modeled: states take over ESA consultation and run their own siting.
- The OPM 2026 counts are preliminary, and some Defense records (the Corps) may be missing.
