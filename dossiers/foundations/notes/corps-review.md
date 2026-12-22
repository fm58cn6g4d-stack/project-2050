# Stage I: a review of the Corps of Engineers

Role: the review Espen asked for on December 20, 2026 (`DEC-2026-12-20-03`): what the U.S. Army Corps of Engineers does, what it needs and can deliver, every place Project 2050 relies on it, what BAAJA and other laws already change, and what else could be done for permitting and its other work. Status: **research note for Espen (they/them), through the lead, December 20, 2026.** **It books nothing and decides nothing.** The restore (RST-CORPS, #734) and option C of the expansion (`DEC-2026-12-20-02`) are settled; a separate worker books C. Every cost line here is a quick estimate from `goal_cost.py --estimate`, not a model run. It builds on `corps-expansion-options.md` (#735) and does not repeat its tables.

**Whole budget first** (`python3 models/tools/goal_cost.py` on main `d01dd2d`, after #734): FY2056 debt held by the public 100.65% of GDP, FY2040 112.19%. Option C adds about +0.26 point when booked (about 100.9%; Espen accepted up to about that for now). Nothing in this note moves those figures.

## The short answer

1. **The Corps' binding limits are people, execution and sponsors' shares, more than money.** It had about $45B appropriated and not yet spent in February 2026, spent 36% of its available funds in FY2025, and its permit staff fell by an estimated 15-30% in 2025. Construction money runs about $3B a year now.
2. **BAAJA does most of the legal work on permitting already.** Its section 1204 moves a large share of wetland permits from individual review to general permits, and its section 401, ESA and NEPA deadlines cut the outside waits the Corps blames for its misses. The Supreme Court's *Sackett* ruling (2023) and a pending narrower definition of "waters of the United States" shrink the Corps' reach further. WRDA 2026, passed by Congress on December 19, adds electronic permit tracking but no money or staff.
3. **What's left is mostly capacity and coordination:** staff (option C's permit half), the other agencies' consultation staff, clocks for section 408 permissions, and hiring tools. Most of these cost nothing or very little.
4. **Option C fits the findings.** Two riders at no cost would make it fit better: work plans put repair of existing locks, dams and levees first, and the third year of permit hiring waits on a first-year reading of district counts (questions 1 and 2).
5. **Plan gaps:** grid and clean-power building needs Corps permits, but no clean-power row says so. CLI-7K's flood money is closed to Corps projects. Ports and inland waterways have no plan row. CAP-7 and CAP-11 don't name the Corps.

## 1. What the Corps does now

**Civil works missions** (data unless marked) [SRC-6607] [SRC-6606]:
- **Navigation.** Inland waterways with 218-219 locks at about 176 sites, and coastal harbors. The Corps operates and maintains them, paid from the Harbor Maintenance Trust Fund (HMTF, $3.5B in FY2026) for coastal and Great Lakes harbors. Inland lock construction is cost-shared with the Inland Waterways Trust Fund. WRDA 2024 cut the trust fund's share to 25% from October 1, 2024, so the general fund pays 75% (P.L. 118-272 sec. 1126 [SRC-6608]).
- **Flood and coastal storm risk.** About 14,000 miles of levees in about 2,200 systems within the Corps' safety program, most run by local sponsors, plus about 700 Corps dams. These figures come from older Corps pages; no 2026 count was found (agency data, dated).
- **Ecosystem restoration**, for example the Everglades ($296M requested for FY2027, plus $150M of district salaries [SRC-6606]).
- **Water supply** storage in Corps reservoirs, **hydropower** at its multipurpose dams (the power marketing administrations sell the power), and **recreation** at Corps lakes.
- **Emergency response.** Flood fights and levee repair under P.L. 84-99, paid from the small Flood Control and Coastal Emergencies account ($40M in FY2026) and then from emergency supplementals: $1.5B in December 2024's American Relief Act and $3.0B, $0.56B and $0.7B of construction in 2022, 2023 and 2025 (CRS R48572, via #735).
- **Other assigned work:** FUSRAP cleanup of early nuclear sites ($75M in FY2026, down from $300M), environmental infrastructure grants Members direct ($360M in FY2026), and the small Corps water infrastructure loan program.

**The Regulatory Program** (account 096-3126, $221M in FY2024-26):
- *Clean Water Act section 404:* discharges of dredged or fill material into "waters of the United States". *Rivers and Harbors Act section 10:* structures and work in navigable waters. Most decisions go through general permits (nationwide permits, reissued effective March 15, 2026 and expiring March 15, 2031) and the rest through individual permits.
- FY2025 workload: about 72,000 actions and 15,000 jurisdictional determinations. FY2024 times: 55 days for a nationwide-permit verification and 253 days for a standard individual permit (#735, agency data).
- *Section 408* (33 U.S.C. 408): permission to alter a Corps project, such as a utility line through a levee or a bridge pier in a channel. It is handled by civil works staff, not the Regulatory Program. WRDA 2024 sec. 1105 requires one set of district guidance and pre-application meetings [SRC-6608].
- *Section 214* (WRDA 2000, 33 U.S.C. 2352): public utilities, railroads, gas companies and others may fund Corps staff to review their own permits. WRDA 2024 sec. 1133 added tribes and ecosystem restoration projects to the eligible list [SRC-6608]. GAO found 23 agreements covering more than 3,600 permits by July 2024, with weak transparency (GAO-25-107637, via #735).

**Budget by account** (CRS R48599 [SRC-1902]; $ billions, regular appropriations; data):

| Account | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 enacted | FY2027 request |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Investigations | 0.14 | 0.17 | 0.14 | 0.14 | 0.15 | |
| Construction | 2.49 | 1.81 | 1.85 | 1.85 | **3.17** | |
| Mississippi River and Tributaries | 0.37 | 0.37 | 0.37 | 0.37 | 0.53 | |
| Operation and maintenance | 4.57 | 5.08 | 5.55 | 5.55 | 6.01 | |
| Regulatory | 0.21 | 0.22 | 0.22 | 0.22 | 0.22 | |
| Other (expenses, FUSRAP, emergencies, loans) | 0.56 | 0.66 | 0.56 | 0.56 | 0.35 | |
| **Total** | **8.34** | **8.31** | **8.70** | **8.70** | **10.44** | **6.66** |

- **The trend.** Flat in dollars from FY2022 to FY2025, so falling in real terms. Then a 20% jump in FY2026, almost all of it construction, much of it Members' directed projects (218 items, $1.8B) [SRC-6607].
- **The FY2027 request** cuts the total 36%, to $6.66B, and moves district salaries ($2.43B) into a new account [SRC-6606]. The House committee marked up $9.78B and the Senate committee $10.59B. Whether FY2027 money has been enacted was not confirmed by December 20.
- **The plan's baseline is CBO's** (the account ledger), which predates FY2026 and carries construction at $1.61B. The restore (#734) lifts the Corps group to FY2024 in real terms, and option C adds above that.
- **The 2021 infrastructure law** gave $17.1B, of which $11.6B was construction, mostly in FY2022 [CRS IN11723, via #735]. As it spends out, construction outlays run about $4.5-5.0B a year in FY2024-28 and then fall back (the ledger). By January 2029 most of it is spent; the drop-off is the "cliff" option C partly fills.
- **Withheld and unspent money.** During the October 2025 shutdown, OMB announced a pause on "over $11 billion in lower-priority projects". In February 2026 the Assistant Secretary told Congress that $45B was appropriated but not spent, and that USACE must "be better at executing the funding" [SRC-6606]. This is executive-branch testimony from 2026 and partly a result of the administration's own pause, so it gets the extra skepticism `DEC-2026-10-30-01` asks for. The order of magnitude fits the Corps' own 36% spend rate (#735).

**Staff.** About 26,000 civilians in civil works (FY2025 financial report, via #735). The Regulatory Program normally has about 1,300; an estimated 15-30% left in 2025 [SRC-6612]. That estimate comes from a former program chief quoted in the press; the Corps said it had no count. No official departure count is published (`baaja_agencies.csv`, row `corps`, uses the same press estimate).

**How projects are authorized, funded and shared** [SRC-6607]:
- A project needs two authorizations from Congress, a study and then construction, nearly always in a biennial Water Resources Development Act (WRDA), and appropriations for each.
- The Administration's yearly work plan places lump sums, and Members now direct specific projects again.
- Sponsors share costs. Flood and storm projects are typically 65% federal and 35% sponsor, with the sponsor providing land and running the project afterwards. Ecosystem restoration is also 65/35. Harbors vary by depth. Inland waterways construction is 75% general fund and 25% trust fund.
- The Corps designs and manages; contractors build.
- The construction backlog was $96B in 2020 (about $32B new projects and $64B rehabilitation and repair) and about $109B in 2021, the last official count [CRS R46320, via #735]. A 2025 Member's paper says over 900 projects and over $100B (advocacy; consistent, not independent of the Corps' figure).

## 2. Needs and capacity

| Item | Figure | Kind and grade |
| --- | --- | --- |
| Locks past their 50-year design life | About 80% | Analysis: ASCE 2025 [SRC-6611], an engineering society that advocates more spending; the Corps' own leadership repeats it. The National Academies (2026) qualifies it: the Corps designs for a 100-year service life, and about 5% of navigation structures are over 100 and 28% are 80-100 |
| Report-card grades, 2025 | Ports B; inland waterways C−; dams and levees D+ (all up from 2021) | Analysis, ASCE [SRC-6611] |
| Construction backlog | $96-109B (2020-21) | Agency data, dated; no update since 2021 |
| O&M on CBO's baseline | About 28% below FY2024 in real terms | Data (the account ledger, #735) |
| Funds appropriated, not spent | $45B (February 2026); 36% of available funds spent in FY2025 | Executive testimony (skeptical weight) and agency data |
| Standard individual permit | 253 days average (FY2024), against a 120-day target met 60% of the time (FY2025) | Agency data (#735) |
| General permits within 60 days | 83% (FY2025), against an 85% target | Agency data (#735) |
| Permit times by district | **Not published.** The financial report gives national shares only; district data sit in the Corps' internal ORM system | Gap; see option P1 |
| Regulatory staff | About 1,000 now against 1,300 before 2025; back to about 1,430 by FY2034 at the Corps' record hiring pace (`baaja-paths.md`) | Press estimate; model analysis |
| Contractors | Running at about $4.5-5.0B a year of construction outlays through FY2028 on infrastructure-law money | Data (the ledger) |
| Sponsors | Must find 35% of flood and restoration costs plus land; WRDA 2024 sec. 1139 widened "ability to pay" waivers; buyouts went mostly to richer counties [EV-CLP-624] | Law; analysis |

**What this means for decisions:**
- **Permits.** The district-by-district count the plan's measure relies on (#735) is not public. Publishing it is the one new step the measure needs, and it costs nothing.
- **Construction.** The limit in the 2030s is the Corps' ability to obligate and spend, and sponsors' shares, more than appropriations. Option C's pace (about $4.8B a year in FY2024 dollars) matches what contractors are doing now on infrastructure-law money, so contractor capacity is tested. Sponsors' capacity at that pace is not.
- **Repair.** Two-thirds of the 2020 backlog was rehabilitation and repair of existing works. Major lock rehabilitation and dam-safety work are paid from the construction account, so option C's money can reach them without a new account. Routine O&M cannot.

## 3. Where Project 2050 touches the Corps

| Plan item | What it asks of the Corps | Says so? |
| --- | --- | --- |
| **RST-CORPS** (#734, `DEC-2026-12-19-01`, `-03`) | The whole civil works group back to FY2024 in real terms, about $1.7B a year | Yes |
| **Option C** (`DEC-2026-12-20-02`) | Regulatory Program +50% (about 650 staff, FY2030-32) and construction +$3.0B a year | Yes |
| **CLI-14P** (`clean-power/6-cost.md`, 6e) | Permitting staff across five agencies, including the Corps' return to about 1,430; $0.3B a year, unplaced by agency | Yes, but unplaced. Place it before booking C, so the two are not counted twice |
| **CLI-10G.01, CLI-10.01-.03** (the grid tranches, public builder) | New lines and upgrades cross waters and levees, so they need section 404/10 permits and section 408 permissions | **No.** Neither row names the Corps; BAAJA's siting changes run through FERC, not the Corps |
| **CLI-3A.03** (permitting with BAAJA in law) | BAAJA's permit-certainty section covers Corps permits too: Corps 404 permits in effect after November 6, 2026 can rarely be reopened | Not named. The amendment's carve-outs (standards, retirements) do not reach Corps permits, which is likely fine |
| **CLI-7K.01** (the mitigation fund, buyouts, wildfire) | Its large competitive projects could pay for Corps nonstructural or nature-based flood projects | **Open** (stance sheet item 4). FEMA only today |
| **CLI-7.01, CLI-8.01** (disaster rules, the flood standard for federal rebuilding) | Corps projects are federal construction; the forward-looking flood standard should bind Corps design | **No.** CLI-8.01 names FEMA only |
| **HOU-11.03** (infill exempt from NEPA) | A Corps 404 permit still applies where a site has regulated waters, which is rare on infill | Not needed; noted |
| **MOV-31.72, MOV-31.83** (transportation's permitting parity) | Clocks for Corps section 408 permissions on transit and highway bridges and Coast Guard and Corps permit clocks | Yes, for transportation only |
| **Ports and inland waterways** | HMTF and the inland trust fund, harbor deepening, lock replacement | **No plan row.** The transportation dossier covers roads, transit and rail only |
| **CAP-7, CAP-11** (agency rebuild; direct-hire and pay authorities) | Option C's permit half needs hiring faster than the Corps' record (#735) | **No.** CAP-7's agency list and CAP-11 do not name the Corps |
| **OUT-05** (a prepared country) | Flood protection is the Corps' half of "prepared" | Partly: RST-CORPS is listed; no flood measure is set |
| **OUT-13** (research and public health) | Only marginal: the Corps' research centers and FUSRAP cleanup | No change suggested; the Corps stays under OUT-05 |
| **Emergency money** | Corps disaster supplementals, like FEMA's, sit outside CBO's baseline | The board owes a risk-register line for FEMA; it should name the Corps too |

## 4. What BAAJA and other laws already do

Under the time-frame rule, everything enacted by January 2029 is baseline. "Effect on permit time" is this note's judgment from the provisions, not a measurement.

| Law or ruling | What it changes for the Corps | From when | Effect on permit time |
| --- | --- | --- | --- |
| **Fiscal Responsibility Act, 2023** (P.L. 118-5, NEPA amendments) | One-year deadline for an environmental assessment, two years for an impact statement; page limits; one lead agency and one document; sponsors may prepare documents; categorical exclusions can be borrowed from other agencies | June 2023 | Moderate for individual permits that need an assessment (most do); none for general permits |
| **Infrastructure law, 2021** (P.L. 117-58) | $17.1B, mostly construction; $160M one-time for the Regulatory Program | FY2022, spending out to about FY2028 | Small and temporary on permits; large on construction, ending before 2029 |
| ***Sackett v. EPA*** (598 U.S. 651, May 2023) and the conforming rule (September 2023) | Wetlands count only with a continuous surface connection to other covered waters; many fewer waters are federal | 2023 | Fewer permits needed; some projects leave federal review entirely, and protection then depends on states |
| **Proposed WOTUS rule** (November 20, 2025; supplemental September 9, 2026, 91 FR 57284) | Narrows "waters of the United States" further | Not final as far as found by December 20, 2026; likely final before 2029 | More of the same: fewer jurisdictional calls, faster ones |
| **CEQ rescission and Army NEPA rules** (2025; *Seven County*, May 2025) | CEQ's rules gone from April 11, 2025. Army interim rules of July 3, 2025 replace the Corps' NEPA procedures for permits and section 408 (33 CFR 333). *Seven County* gives agencies wide deference on scope | 2025 | Moderate; makes reviews shorter and harder to overturn. An interim rule can be changed by a later administration |
| **WRDA 2024** (P.L. 118-272, January 4, 2025) [SRC-6608] | Section 408 guidance and pre-application meetings (sec. 1105); permit-finder status for section 214 permits (sec. 1106); section 214 extended to tribes and restoration (sec. 1133); inland trust fund share 25% (sec. 1126); ability to pay (sec. 1139); a status report on the long-overdue backlog report (sec. 1150) | 2025 | Small, procedural |
| **Nationwide permits, 2026** (91 FR, January 8, 2026) | 57 general permits, one new | March 15, 2026 to March 15, 2031 | Holds the general-permit route; the next reissuance (2031) falls in the plan's first term |
| **BAAJA, 2026** (H.R. 2347, signed December 3, 2026) [SRC-6200] | **Sec. 1204:** general permits judged only on water quality; under two acres of impact presumed minimal; certain nationwide permits must be kept, with higher thresholds; general permits run 10 years; EPA's 404(c) veto window narrowed. **Sec. 1205:** 150-day limit on suits, remand instead of vacatur. **Sec. 1202:** state 401 review limited to water quality and one year. **Sec. 1302:** ESA consultation 60 days. **Sec. 1106:** deadlines for authorizations after NEPA, with consequences. **Sec. 1401:** permit certainty. **Sec. 1403:** one year for permits without NEPA documents. NACo reads it to exclude Corps water projects under $50M from NEPA [SRC-6204] (not in CRS's summary; unconfirmed) | December 2026; the rules take a year or more | **Large.** Sec. 1204 alone shifts many individual permits to general permits; secs. 1202 and 1302 cap the outside waits the Corps blames. What's left is mainly the Corps' own staff time, which is option C's permit half |
| **EPA section 401 rule** (FR 2026-24610, December 4, 2026) | Revises the 2023 certification rule toward water quality only; a trade summary gives February 2, 2027 as the effective date (unconfirmed) | 2027 | Small on top of BAAJA sec. 1202 |
| **WRDA 2026** ("Sam Graves" act; H.R. 11424, passed the House December 16 and the Senate by unanimous consent December 19, 2026; the same text is the FY2027 NDAA's division G) [SRC-6610] | More than 170 new studies and more than 20 projects; electronic permit submission and tracking (sec. 7104); a NAPA study of Corps workforce needs (sec. 7137); a GAO study of multiyear contracts (sec. 7209); equal weight for nonstructural flood approaches (secs. 7125-7126); deauthorizing inactive projects (sec. 7301); a review of the inland waterways system (sec. 7207); HMTF allocation reporting (sec. 7118); the Alaska District's regulatory staffing (sec. 7319) | On signature, expected before January 2029 | Small (tracking); no money and no staff. The workforce study reports in time for the plan's first budget |
| **FY2027 appropriations** | Request $6.66B; House committee $9.78B; Senate committee $10.59B [SRC-6606] | Not confirmed enacted by December 20 | Sets the 2027-28 path the restore starts from; the regulatory account was spared in the request |

**The net for 2029.** The law has done most of what statute can do to shorten Corps permitting: narrower jurisdiction, more general permits, deadlines on outside agencies, shorter suits and fewer vacaturs. Three things are left, and none is a law change:
- staff;
- the other agencies' consultation capacity (BAAJA authorizes $150M a year for ESA consultation in FY2027-31, sec. 1307, but appropriates nothing);
- clocks for section 408 permissions outside transportation.

**What the law leaves at risk:**
- *Wetlands.* Narrower jurisdiction, the two-acre presumption and the 10-year general permits raise the risk of cumulative losses that nobody counts. Earthjustice and other critics say so [SRC-6207]; supporters say the tests were outdated [SRC-6203].
- *Lock-in.* Permit certainty (sec. 1401) locks in permits issued now, including any the plan would not have granted.
- These are value trade-offs, not facts this note can settle. The plan's existing position (CLI-3A.03) amends permit certainty only for energy rules.

## 5. What else could be done

Delivery goes through existing machinery throughout: the Regulatory Program's districts, the work plan, existing accounts and the existing nationwide-permit cycle (`DEC-2026-11-09-13`, `-11-13-08`). Costs are quick estimates (`goal_cost.py --estimate`, two decimals from its `estimate()` function, against FY2056 at 100.65%), not model runs. As #735 found, they likely overstate by about a fifth.

### Permits (CWA 404, RHA 10)

| Option | What it buys | Burden | Legal route | Cost (estimate) |
| --- | --- | --- | --- | --- |
| **P1. Publish district counts** (in option C) | The 120-day measure, district by district, beside each district's outside waits (ESA, 401) | On the Corps only; the data already exist in ORM | Appropriations report language or guidance | $0 |
| **P2. Fund the outside waits:** appropriate BAAJA sec. 1307's $150M a year for ESA consultation from FY2030, and carry it past FY2031 (FWS and NOAA Fisheries consultation staff) | Makes BAAJA's 60-day consultation deadline real; ESA waits are one of the two causes the Corps names | None on applicants | Appropriation; reauthorization after FY2031 | `--estimate yearly:2030:0.00042`: about **+0.01 point** (FY2040 +0.01) |
| **P3. General permits for the plan's build** at the 2031 reissuance: regional or programmatic general permits for transmission in existing rights-of-way, living shorelines and restoration, under BAAJA's 10-year terms, with yearly published acreage | Moves the plan's most common activities off the 253-day track | Applicants: a pre-construction notice instead of an individual permit (lighter). Public: wetland acreage counted and published instead of reviewed case by case | Rule (the nationwide-permit cycle) | $0 |
| **P4. Section 214:** keep as is, with the WRDA 2024 permit-finder transparency | Applicant-funded reviews where an applicant chooses to pay | Unchanged | None | $0 |

Not recommended:
- **Widening section 214.** It shifts service toward applicants who can pay (#735).
- **More statutory deadlines on the Corps.** BAAJA already sets them, with penalties.

**Recommended:** P1 (already in C), P2 and P3.

### Section 408 permissions

| Option | What it buys | Burden | Legal route | Cost |
| --- | --- | --- | --- | --- |
| **S1. Extend MOV-31.83's 408 clocks** from transit and highway bridges to all public infrastructure crossing Corps works: power lines, water and sewer, broadband | The grid build and CLI-10's public builder get a decision date at levees and channels | A deadline on the Corps; WRDA 2024 sec. 1105's guidance makes it workable | Statute (the next WRDA, 2028) or transportation's own vehicle | $0 |
| **S2. Leave it** to WRDA 2024's guidance | Nothing new | None | None | $0 |

**Recommended:** S1. It costs nothing and closes a gap in the grid plan.

### Construction and delivery

| Option | What it buys | Burden | Legal route | Cost |
| --- | --- | --- | --- | --- |
| **C1. Option C as booked,** plus a work-plan priority: rehabilitation of existing locks, dams and levees and dam-safety work first, then new projects | Aims C's money at the two-thirds of the backlog that is repair, through the same construction account | None new; the work plan already ranks projects | Appropriations report language | In C (+0.26) |
| **C2. Published execution counts:** each year, obligations and outlays by project, and unexpended balances, with a review trigger if balances keep growing | Checks the $45B claim and keeps C's money from piling up unspent | A report the Corps' financial systems already support | Report language | $0 |
| **C3. Move part of C to O&M** (for example $0.5B of the $3.0B), at no change in total | Routine maintenance, which is about 28% below FY2024 on the baseline | None | Appropriation | $0 against C |

**Recommended:** C1 with C2. C3 is reasonable, but the restore already returns part of O&M, and WRDA 2026's inland waterways review (sec. 7207) will say where maintenance falls short. Leave it open until then.

### Flood risk and adaptation

| Option | What it buys | Burden | Legal route | Cost (estimate) |
| --- | --- | --- | --- | --- |
| **F1. Open CLI-7K's competitive projects** to Corps nonstructural and nature-based flood projects, with the sponsor's share counted as the match | More flood protection from money already booked; matches WRDA 2026's equal weight for nonstructural approaches | Sponsors apply once, to FEMA | The clean power and climate act (CLI-7K's vehicle) | $0 (inside CLI-7K) |
| **F2. Apply CLI-8.01's forward-looking flood standard to Corps civil works design** | Federal flood projects built to the same standard the plan sets for rebuilding | Somewhat higher project costs, not priced | Statute, with CLI-8.01 | Not priced; likely small |
| **F3. Ability-to-pay fund:** about $0.2B a year to cover cost shares for low-capacity sponsors under WRDA 2024 sec. 1139 | Reaches poorer places that cannot raise 35% [EV-CLP-624] | None new; uses the existing waiver test | Appropriation | `--estimate yearly:2031:0.00055`: about **+0.02 point** |

**Recommended:** F1 and F2. F3 should wait for a first-year read of which sponsors drop out under C. That is the finding that would make it matter.

### Navigation and ports

| Option | What it buys | Burden | Legal route | Cost (estimate) |
| --- | --- | --- | --- | --- |
| **N1. State current law as the plan's position:** HMTF spent at its WRDA 2020 allocation targets, the inland trust fund at 25%, lock replacement through C1's priority | A stated position where the plan has none | None | None (current law) | $0 |
| **N2. A lock and dam O&M top-up,** about $0.5B a year (FY2024 dollars) from FY2031 | Fewer unscheduled lock closures on aging locks | None | Appropriation | `--estimate yearly:2031:0.0015`: about **+0.04 point** (FY2040 +0.02) |

**Recommended:** N1, written into transportation's L4 pieces. N2 should wait for sec. 7207's review.

### Workforce

| Option | What it buys | Burden | Legal route | Cost |
| --- | --- | --- | --- | --- |
| **W1. Name the Corps** (the Regulatory Program and civil works districts) in CAP-11's direct-hire and pay authorities and in CAP-7's agency list | Without them option C's 650 permit staff arrive in the late 2030s; with them, the early 2030s (#735) | None on the public | CAP-11's statute | $0 beyond C |
| **W2. Wait for WRDA 2026's NAPA workforce study** (sec. 7137) before sizing anything further | Evidence before more hiring | None | None | $0 |

**Recommended:** both. W1 now, W2 to check C's sizing.

**All recommended options together:** P2 is the only new cost, about +0.01 point of FY2056 debt (100.9% → about 100.9% with C). The rest are rules, report language, placement and existing money.

### Does option C, as booked, fit?

Mostly yes:
- Its construction pace matches what the Corps and its contractors carry now.
- Its permit half is the staff that BAAJA's deadlines assume.

Two findings argue for no-cost riders, not a change of size:
1. **Repair first.** The backlog is mostly repair of existing works, and C's construction money can reach repair through the existing account (C1).
2. **The permit load may shrink.** BAAJA sec. 1204, *Sackett* and the pending WOTUS rule will move many decisions off the individual-permit track. Section 408 work and the plan's own grid and clean-power build push the other way. The net is unknown. C phases its staff in over FY2030-32; holding the FY2032 tranche (about a third, roughly $0.04B a year) until a first-year read of district counts and the NAPA study costs nothing to decide now and protects against over-hiring. The tranche goes ahead unless the counts show staff are not the binding limit (question 2 below; `DEC-2026-12-21-03`).

These are questions for Espen, below, not changes. The booking worker books C as decided.

## Questions for Espen

1. **Option C's construction money: repair first?** Ask the work plan to fund rehabilitation of existing locks, dams and levees and dam-safety work before new projects, inside C's booked amount. *Recommended: yes* (no cost).
2. **Option C's third year of permit hiring.** Keep it automatic, or let the FY2032 tranche wait on a first-year read of district permit counts and the NAPA workforce study? *Recommended: wait on the read* (no cost). This is a hold on one tranche until the read is in: the tranche goes ahead unless the counts show staff are not the binding limit.
3. **Fund ESA consultation staff** (BAAJA sec. 1307, $150M a year from FY2030, carried past FY2031)? *Recommended: yes*, about +0.01 point (estimate).
4. **Open CLI-7K's large competitive projects to Corps flood projects**, and apply CLI-8.01's flood standard to Corps design? *Recommended: yes to both* (no booked cost).
5. **Clocks for Corps section 408 permissions for all public infrastructure**, and general permits for the plan's grid and shoreline work at the 2031 reissuance? *Recommended: yes* (no cost).
6. **Ports and inland waterways:** state current law (the HMTF targets, the inland trust fund at 25%) as the plan's position in transportation's L4 pieces, and leave an O&M top-up until WRDA 2026's inland waterways review? *Recommended: yes.*

## For the board

- **Done:** a review of the Corps in `dossiers/foundations/notes/corps-review.md`: its missions, budget and staff; needs, graded data and analysis; the plan's 14 touch points; eleven laws, rules and rulings with their effect on permit time; options in six areas with costs. Library additions SRC-6606 to SRC-6612 (WRDA 2024's text and summary, WRDA 2026's summary, two CRS products; citation rows for ASCE and E&E News). Nothing booked; no figure moves.
- **Next:**
  - the lead puts the six questions to Espen;
  - the booking worker places CLI-14P's Corps share before booking C;
  - the board's owed risk-register line on emergency money names the Corps as well as FEMA;
  - clean power's next pass adds the Corps to the grid rows (CLI-10G, CLI-10) and to CLI-8.01;
  - transportation's L4 list takes N1.
- **Watch:**
  - WRDA 2026's signature, which makes it baseline;
  - the FY2027 appropriation;
  - the final WOTUS rule;
  - whether the Army's 2025 interim NEPA rules are made final.

## Sources and commands

- Repository: `corps-expansion-options.md` (#735, with its CRS R46320, R48572, IN11723, GAO-25-107637, FY2025 financial report and 91 FR nationwide-permit sources); `baaja.md`, `baaja-paths.md`, `models/tools/delivery/baaja_agencies.csv`; `program-stances-sheet.md` item 4; `outcomes-refresh-2026-12.md`; `fair-financing/notes/account-trajectory-insights.md`; `clean-power/4-specification.md`, `6-cost.md`; `agenda/transportation/4-specification.md`; `home/4-specification.md`; `legacy/domains/domain-capacity.md` (CAP-7, CAP-11), `domain-climate.md` (CLI-7, CLI-8).
- Library:
  - SRC-1902, CRS R48599 (FY2026 accounts);
  - SRC-6200, CRS R49506 (BAAJA by section);
  - SRC-6203, SRC-6204, SRC-6207 (BAAJA readings);
  - SRC-6606, CRS IF13212 (FY2027);
  - SRC-6607, CRS IN11810 (primer);
  - SRC-6608, P.L. 118-272 (WRDA 2024);
  - SRC-6609, the Senate committee's WRDA 2024 section-by-section (its substitute, not the enacted text);
  - SRC-6610, WRDA 2026's conference section-by-section;
  - SRC-6611, ASCE's 2025 report card (analysis, advocacy);
  - SRC-6612, E&E News on permitting staff losses (press estimate).
- Cited by address, not saved:
  - the House committee's WRDA 2026 releases, https://transportation.house.gov/news/documentsingle.aspx?DocumentID=410373, and congress.gov's H.R. 11424 status, https://www.congress.gov/bill/119th-congress/house-bill/11424 (data);
  - Army interim NEPA rules, 90 FR 29461 and https://www.federalregister.gov/documents/2025/07/03/2025-12360 (rule);
  - the WOTUS supplemental proposal, 91 FR 57284, https://www.federalregister.gov/documents/2026/09/09/2026-18317 (proposed rule);
  - EPA's section 401 rule, https://www.federalregister.gov/documents/2026/12/04/2026-24610 (rule);
  - National Academies, *Innovative Materials in Water Resources Infrastructure* (2026), https://www.nationalacademies.org/read/29328/chapter/4 (analysis);
  - *Sackett v. EPA*, 598 U.S. 651 (2023); *Seven County Infrastructure Coalition v. Eagle County* (2025).
- The estimates, from the repository root:

      python3 models/tools/goal_cost.py
      python3 models/tools/goal_cost.py --estimate yearly:2030:0.00042    # P2, ESA consultation, $150M a year
      python3 models/tools/goal_cost.py --estimate yearly:2031:0.00055    # F3, ability to pay, about $0.2B a year
      python3 models/tools/goal_cost.py --estimate yearly:2031:0.0015     # N2, lock and dam O&M, about $0.5B a year (FY2024 dollars)
