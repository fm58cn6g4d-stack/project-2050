## What the dossiers already say about workers, agency capacity and real resources, 2029-2040

All paths are relative to `/home/user/project-2050/`. Line numbers are from today's checkout.

**Overall:**
- Care is the only dossier with an occupational worker-demand model (`dossiers/care/tools/workforce_demand.py`).
- Housing, clean power and transportation give **no** construction or trades worker numbers. `dossiers/foundations/notes/fable-review-1-findings.md:52` already records this.
- Agency staffing is sized in three places: housing's §2.10, work's §2, and democratic renewal's part G table.

---

### 1. Quantified worker and staff needs, and physical outputs that imply labour

**Care (HLT-7 health; part B long-term care memo 6 B / HLT-9; FAM-2; HLT-10/11)**

Source of the numbers: `workforce_demand.py:111-122`, as written up in `1d-problem-workforce.md:80-89`. "Workers" means people employed, not FTE (`workforce_demand.py:11-12`).

| Need | Central (low-high) | Timing | Basis / file:line |
|---|---|---|---|
| Home care workers, memo 6 B, three activities | 3.2M (1.0-9.8M); 4.3M at two activities | At maturity; demand mostly from 2035 | 2.75/3.9/5.6M new users × $31k-82.5k, plus $15-45B richer budgets, ÷ $43-60/hr ÷ 1,200-1,700 paid hrs/yr. `workforce_demand.py:22-31`; `1d:82` |
| ...of whom new recruits (memo 9 E) | 2.3M (0.6-7.9M); 1.9M under 9 A | Same | Family share 20-40% (9 E) or 30-50% (9 A). `wd.py:36-37`; `1d:83` |
| Infant and toddler staff (memo 10 B) | 0.4M (0.2-0.75M) | Hiring peak 2031-33 | 1-3M more under-3s in paid care (judgment) at 4-6 children per staff member. `wd.py:44-47`; `1d:84` |
| Pre-K staff (memo 11 A) | 0.17M (0.1-0.23M) | Peak 2031-33 | 3.4M more children; 1/3 to 2/3 need new rooms; 1 adult per 10 children. `wd.py:51-53`; `1d:85` |
| Registered nurses (HLT-7) | ~170k (100-280k) | "At full scale"; endpoint 2035 | 3-8% extra clinical demand × 3,465,400 RNs. `wd.py:59-60`; `1d:86` |
| Physicians (HLT-7) | ~50k (30-80k) | Same | × ~1M physicians (judgment; not in the evidence register). `wd.py:62` |
| Nursing-home RNs (memo 16 / HLT-11) | ~16,000, plus nurse aides | RN 24/7 and 0.55 hrs from 1 Jan 2031; 3.48 total by 2035 | CMS estimate. `wd.py:65`; `1d:87`; `5bcd-delivery.md:55,64` |
| **Total care recruits** | **2.8M (0.9-8.8M); 3.6M at two activities** | On top of BLS current-law growth | `1d:89`; `3d-design-workforce.md:274` |

Other care figures:
- **BLS current-law baseline:** aides +18.1% to 5.52M by 2035, about 760,500 openings a year; nursing assistants +2.6%; RNs +5.6%; child care workers −2.0% to about 990,400. `1d:72-76`.
- **Today's stock:** 5.4M direct care workers (2024); 4.68M aide jobs; 1.51M nursing assistants; 1.01M child care workers; 583,200 preschool teachers; 3.47M RNs. HRSA projects a 10% RN shortage in 2026/2031, 9% in 2036. `1d:28-39`.
- **Physical outputs:**
  - About 12M home care users from 2035: 7.8M existing plus 3.9M new, phased 2035-36. `5bcd-delivery.md:33`
  - Under-3 paid care: 4.5M FTE (3.5-6.0M). `3c-design-child-care.md:68`
  - Facilities fund of about $5B a year (FY2031-35) for new rooms. `4bcd-specification.md:75`
  - 14,000 residency slots, 2,000 a year over FY2030-36. `4bcd-specification.md:99`; `3d:227`

**Housing (HOU)** — **no construction worker number.** Physical outputs:
- About 1.3M homes built or preserved over 2030-39 (0.8-1.9M); the construction money's share is about 900k. National goal: 15M homes completed 2030-39 (13-16.5M). `7-validation.md:17,82-93,134-135`; `4-specification.md:462,481-483`
- Revolving funds: $3B (2030), $5B (2031), $10B a year (2032-33), $11B a year (2034-37). Construction loans: $10B (2030), $20B (2031), $30B (2032), then $40B a year (2033-38), $300B of commitments in all. `5-delivery.md:92,207-209`; `7-validation.md:88`
- Repair: about 220k-330k homes a year (`9-public-case.md:203`), and 200k-300k a year at $12-18k (`research-repair-aging.md:151`).
- Housing-agency caseworkers, at about 1 per 120 leased households: about 7,500 by 2034, 20,000 by 2039, 30,000 by about 2041. Driven by 250,000 new awards a year from 2030. `5-delivery.md:65,160`
- Services workforce (supportive housing): no number. Only vacancy and turnover evidence. `5-delivery.md:108-118`

**Clean power (CLI)** — **no construction, electrician or lineworker number.** Outputs and workers:
- Transition-guarantee layoffs: 80,000 over FY2030-39 (14k a year 2030-34; 2k a year 2035-39; range 50-130k). `6-cost.md:75`; `review-m4.md:126`. State UI load of about 8,000 covered layoffs a year. `5-delivery.md:55`
- Low-income heat pumps: about 250,000 homes a year from 2031 (CLI-5W.01). `4-specification.md:104`
- Clean electricity standard: 80% by 2035, 100% by 2040 (CLI-3A.01, `4-spec:71`). Energy model: 73% clean in 2035, 87% in 2040, "limited by grid access, not price". `4-spec:72`
- Clean-heat standard: 60% of space heating sales in 2032 → 100% in 2040 (CLI-4H.01). `4-spec:78`
- Transfer capability: +35 GW interregional (CLI-6A.01). `4-spec:88`
- Grid tranche CLI-10G.01: $25B grants, $100B loans, $20B capacity contracts, 2030-39. `4-spec:91`
- The model's builder credits +15 GW a year of reconductoring. `design-test.md:38`
- Context: transmission ran about 536 mi/yr in 2020-24 vs 1,781 in 2010-14; 435 mi of ≥345 kV in 2025. `1-problem.md:34`. "Transmission must roughly double its growth rate." `memos/9…md:15`
- Coal: 31 GW left in 2030, none by 2035. `6-cost.md:75`

**Transportation (MOV)** — **no worker number.** Workforce money only:
- MOV-30.04: rail workforce and domestic supplier base $2.50B. MOV-30.05: transit workforce and FTA capacity $1.00B. `4-specification.md:60-61`
- MOV-31.45: transit workforce title $2.85B, of which apprenticeships $1.60B. `4-spec:118`
- MOV-31.70: rail industrial base and workforce $3.95B (rolling stock $1.75B, workforce $1.75B). `4-spec:141`
- Spending windows: FY2032-36 programs, obligated by 2036-37, spent by 2038-39. `5-delivery.md:32`

**Work (LAB)**
- Apprentices (LAB-8.04): 600,000 new a year by FY2034, from 311,035 in FY2025, i.e. about +300k a year. Sectors: construction, energy, care, advanced manufacturing. Up to $12k per apprentice. `work/4-specification.md:229,232`; `3-design.md:101`
- National service (LAB-9.01): +150,000 full-time positions; ramp about 30,000 a year. `5-delivery.md:75,104`
- Secure floor on-ramps (LAB-10.01): $100B over FY2030-39, about $14B in FY2040, in care, construction and repair, rail and transit, housing, clean power. `secure-floor/4-specification.md:78`. No trainee count.
- Industry-group figures cited, both uncorroborated: construction needs 349,000 new workers in 2026; about 3,450 jobs per $1B of construction spending. `secure-floor/2-what-works.md:177`

**Immigration (IMM)**
- USCIS: 8-10M filings over the decade; 6-8M green cards. `5-delivery.md:25`
- Tier A covers current farm, care and construction workers (1,035 hours or 180 days in 2 years). About 1.5-3M people outside tier B. `4-specification.md:54,70`

### 2. Supply side: pipelines, pay, visas, stated limits

| Item | Statement | file:line |
|---|---|---|
| Stated limit | "Pay raises supply but cannot double it in five years. Part B's 2035 start and part C's phasing give time." | `care/3d-design-workforce.md:274` |
| Health supply | Residency takes 3-7 years (judgment); nurse faculty grants $0.5-1B a year | `3d:227-231`; `4bcd:99` |
| Care pay | $20/hr floor (2026 $, indexed) from 1 Jan 2030 in Medicaid home care and nursing homes. Early educators reach parity by 2036. | `3d:39-40,262-269`; `5bcd:52,61,66` |
| Care training (HLT-10.06) | Free entry-level training, about $1-2B a year FY2030-39, "peaking ahead of 2035 and part C's 2031-33 hiring". Health and human services apprenticeships +47% in 5 years. | `3d:214-216` |
| Care visa (IMM-2.09) | Portable; paid at least the $20 floor; green card after 3 years | `immigration/4-specification.md:110` |
| Construction visa (IMM-2.10) | Prevailing wage; portable; tied to housing and transportation construction | `4-spec:111` |
| Visa volumes (IMM-2.11) | Up to **50,000 a year per route** at the start (working). Set yearly by Labor from the decided programs' hiring needs. Paused if the route's unemployment is ≥2 points above its 5-year average. | `4-spec:112,272` |
| Legal numbers (IMM-2.04) | +32,000 family-sponsored, +18,000 employment-based a year from FY2031 | `4-spec:105` |
| Immigrant shares | 30% of direct care workers (33% in home care); 34% of construction trades | `1d:31`; `home/3-design.md:352` |
| Enforcement and deportation risk | Secure Communities cut nursing-home care hours about 2%. Construction workers who could be lost to deportation: 1.7-1.8M. | `1d:105`; `home/3-design.md:354` |
| Apprenticeship capacity | "No evidence in the register shows it can be met." About 42% complete on time. Registration staff "not yet sized". | `work/4-spec:232`; `5-delivery.md:73,245` |
| LAB-10 boards | Need 2 years to build sector partnerships; 4-year ramp | `secure-floor/5-delivery.md:34` |
| AmeriCorps | Binding constraint is host sites and supervisors | `work/5-delivery.md:75` |
| Housing contractors | Contractors scarce. Pennsylvania counties could not find contractors and closed applications. | `home/5-delivery.md:38,133,137` |
| Rural Development | "Bottleneck is staff and contractors, not money" | `home/memos/13-rural.md:113` |

### 3. Federal and state agency staffing

| Agency | Number / timing | file:line |
|---|---|---|
| IRS | +24,000 enforcement and +6,000 service FTE; $8.8B surge, $94.2B sustained. Child benefit build $1-2B a year; monthly file ready by July 2030. | `democratic-renewal/3-design.md:111`; `secure-floor/5-delivery.md:31` |
| SSA | 52,100 staff in Sep 2025 (−6,500). +8,000 restored, +4,000 for the pre-2025 shortfall. Paid leave 12-20M claims a year at maturity; benefits Jan 2031. | `secure-floor/5-delivery.md:32`; `dr/3-design.md:112` |
| CMS | About +2,500 FTE; $8.0B / $17.4B. Plan administration about 5% of spending (3-8%). Wave 1 on 1 Jan 2031. | `dr/3-design.md:113`; `care/5-delivery.md:29` |
| ACF (HHS) | "Several hundred more staff", planned 2029-30; $1.0B / $1.9B | `5bcd:39`; `dr/3-design.md:118` (approx.) |
| HUD | 8,800 → 6,300 staff in 2025. Plan peak about 1,250 federal staff by 2037-40 (about 400 by 2031; delivery office about 60; lending office 50/150/200 over 2029-31; audits about 200). Base: +2,500 restored. | `home/5-delivery.md:50,156-170`; `dr/3-design.md:114` |
| State housing fund staff | About 10-30 per state, about 1,000 in all | `home/5-delivery.md:162` |
| USDA Rural Development | 3,058 FTE in FY2026 → about 5,000 by FY2032 (+1,000 by FY2031, +2,000 by FY2032); about $0.3-0.5B a year | `home/5-delivery.md:148,167`; `rural-delivery.md:11,185` |
| USCIS | Legacy about 12,000 hires. $17-27B over FY2030-39. Asylum officers about 800 for 75k cases, scaled to 250-350k decisions; 1,500 officers (1,000-2,500). | `immigration/5-delivery.md:28,33` |
| EOIR immigration judges | About 1,670 judges (+920 over 753) at about 250 hires a year from FY2030; peak FY2033; about 1,250 by FY2040. About $1.5M per judge team a year. | `immigration/5-delivery.md:60-64`; `dr/5-delivery.md:107-114` |
| Wage and Hour (WHD) | 611 → 1,200 investigators by FY2034, about 120 net hires a year | `work/5-delivery.md:55` |
| OSHA | 618 → about 1,200 inspectors, i.e. about +1,100 staff vs the DR table's +700 | `work/5-delivery.md:60` |
| NLRB | +400-600 FTE; field staff back to 1,067 by FY2032 | `work/5-delivery.md:49` |
| State UI agencies | 53 jurisdictions change on 1 Jan 2031. Conformity grant $1-2B over FY2030-32. | `work/5-delivery.md:65-67` |
| DOE, EPA, FRA/FTA | Not sized. EPA administration about $0.02T (CLI-3). FRA staff −22%. Eastern grid corporation "a few dozen" staff. | `clean-power/5-delivery.md:51-53`; `transportation/5-delivery.md:44` |
| FEMA | About +5,000 | `dr/3-design.md:115` |
| OMB delivery unit | 30-50 staff | `dr/5-delivery.md:79` |
| Election offices | Over 770,000 poll workers in 2024; 47.9% of jurisdictions had trouble recruiting | `dr/5-delivery.md:126` |
| Aggregate | About 54,000 staff across 6 agencies, against a net loss of 258,108 federal staff since Jan 2025. "The pace is the constraint, not the money." Sustained money $10.4B (FY2030) → $26.8B (FY2034) → $31.9B (FY2039). | `dr/5-delivery.md:158`; `dr/3-design.md:146-150` |

**`capacity-needs-inventory.md`** (`dossiers/foundations/democratic-renewal/`):
- What it is: a dated inventory as of 16 Nov 2026. It "sizes, decides and funds nothing".
- Columns (line 5): Flagship | Agency | Need | Size or date stated | Category | File:line | ID | Funded where.
- Sections:
  - A1 secure floor `:11-42`
  - A2 health `:44-67`
  - A3 care B-D `:69-97`
  - A4 housing `:99-138`
  - A5 clean power `:140-168`
  - A6 immigration `:170-201`
  - B transportation `:203-220`
  - C hand-offs to CAP-7 `:222-247`
  - D shared agencies `:249-277`
- It does not include worker or occupational supply.

**Capacity-funding tool:**
- `models/data/inputs/capacity-funding.csv`
  - Columns: `id, availability_fy, available_on_enactment, multi_year, target_vehicle, fy2029_outlay_bn, outlay_status, byrd_status, note`.
  - One row: CAP-7S, FY2029, R1. FY2029 outlay "unpriced". Booked $98.0B against the ledger's $560B.
- `models/tools/capacity-funding.py` is a shim to `models/bookings/capacity-funding.py` (59 lines).
  - It checks CAP-7S availability against `ledger.json` and `fiscal-years.csv`.
  - It writes `capacity-funding-model.md` and `capacity-funding.json`: available_bn, booked_bn, proxy cash for 2030-39, status flags.
  - Dollars only; no headcount.
- `models/tools/capacity-review/review.py`
  - Inputs: `legacy/sources/capacity-recovery-components.csv`, which has columns `row_type, agency, component, …, envelope, measure, revenue_role, ramp, layer, priced`. It holds 32 IRS, 20 HUD, 14 CMS, 12 SSA and 10 FEMA rows; about 19 rows carry FTE or staff units. Also `recovery-adoption.json`.
  - Assumptions: 3.5% growth; ramp 0.5 (2030) and 0.8 (2031).
  - Output per agency: surge, sustained FY2030-39, total, FY2040 run rate, old allocation, pro rata, unpriced items. Also the IRS enforcement yield (REV-G8), FY2029 cash, and the boundary ledger.
  - Dollars, not workers.

### 4. Non-labour real resources named

- **Grid:**
  - 2,290 GW waiting in interconnection queues; 61-month median wait; 13% of requests built. `clean-power/1-problem.md:33`
  - Large transformers take 3+ years (`1-problem.md:34`). About 30% short in 2025, about 80% imported (`design-test.md:62`).
  - A pooled DOE equipment reserve for transformers, breakers and conductor appears as an option in `memos/9…md:61`.
  - "Equipment is a separate bottleneck permitting reform doesn't solve" (`design-test.md:51`). A federal builder "competes for transformers and crews" (`design-test.md:67`).
  - CCS storage-well permits: 142 pending (`memos/8…md:25`).
  - Over 10,000 miles of ≥500 kV planned by 2034 (`design-test.md:61`).
- **Land and water:** BLM land sales; water supply in the interior West. `home/5-delivery.md:36,129`
- **Courtroom space:** "the slowest part to build". `immigration/5-delivery.md:64`
- **IT systems:**
  - IRS payment file; HUD's one application and record (2030; connections by 2032); RD mainframe loan system replaced by FY2032.
  - State UI systems: 17 of 50 states could not implement the CARES Act.
  - Medicare claims systems extended to home care; E-Verify about +35M checks a year.
  - `home/5-delivery.md:144,150,225-230`; `work/5-delivery.md:66`; `immigration/5-delivery.md:53`
- **Elections:** about 4,407 paperless precincts at about $8,500 each; 170M voter cards. `dr/5-delivery.md:241-242`
- **Transportation:** rolling-stock manufacturing capacity grants $1.75B. `4-spec:141`

### 5. Explicit admissions that something was not checked

- `home/7-validation.md:299`: "Construction workforce | Not checked here; capital arithmetic (1.4) assumes no shortage | Immigration and work dossiers".
- `home/4-specification.md:483,970`: the 15M goal is moved most by immigration and the construction workforce; check 8 is still owed.
- `transportation/5-delivery.md:52` and `3-design.md:67`: "no transportation-specific rule"; transportation names the shared labour pool but gives no number.
- `clean-power/design-test.md:42`: the model's builder "has no trigger and no supply limit… never waits on transformers, crews or siting".
- Care:
  - `care/7bcd-validation.md:27`: CBO assumed supply would meet the added demand.
  - `care/6-cost.md:31`: the health model "misses CBO's supply limits".
  - `care/review-milestone-bcd.md:162`: "In the first year, eligible families will find no slot in many places."
- Care evidence gaps: under-3 children in paid care today and the physician count are "not in the register"; HRSA's latest projections are not obtained. `wd.py:41-43,62`; `1d:116-118`
- Work:
  - The 600,000 apprentice target has "no feasibility evidence". `work/3-design.md:101`; `9-public-case.md:45`
  - Office of Apprenticeship staff "not yet sized". `5-delivery.md:245`
  - Hiring pace "if not, the floors' dates move". `5-delivery.md:266`
- `home/5-delivery.md:89,381`: no measure of state readiness for $10-11B a year of revolving funds.
- `home/5-delivery.md:156`: "no staffing standard for any of these programs"; every staff figure is judgment.

### 6. Start dates and ramps

| Initiative | Start → maturity | file:line |
|---|---|---|
| HLT-7 single plan | Wave 1 on 1 Jan 2031; wave 2 cohorts in 2033 and 2034; endpoint 1 Jan 2035; hospital rates at 1.15× Medicare by 2036 | `care/5-delivery.md:39-53` |
| Long-term care bridge → benefit (HLT-4/9) | Bridge from 1 Oct 2029; $20 floor from 1 Jan 2030; benefit 1 Jan 2035; middle tier July 2035; everyone served by 1 Jan 2037 | `5bcd:51-67` |
| Child care and pre-K (FAM-2) | Free tier 2030-31 school year; 7% cap 1 Jul 2032; every 3-year-old 2033-34; hiring peak 2031-33; parity 2036-37 | `5bcd:54-66` |
| Nursing-home staffing (HLT-11) | RN rule 1 Jan 2031 → 3.48 hours in 2035 | `5bcd:55,64` |
| Housing rental help | 250k awards a year 2030-33; stage 2 opens 2034 and becomes a right in 2037; stage 3 2038; 2040s route 2042 | `home/5-delivery.md:204-216` |
| Housing capital | Revolving funds 2030 → $11B a year 2034-37, last awards 2037; loans to $40B a year 2033-38; repair half-funded FY2030, $4B FY2031 | `home/5-delivery.md:92,177-180,207-215` |
| Rural Development rebuild | Hiring FY2030 → 5,000 staff by FY2032 | `home/5-delivery.md:148` |
| Clean power | Price from 1 Jul 2030; standard first year 2031 → 80% (2035) → 100% (2040); clean-heat standard 2032; grid list about 2031; builder windows 2032; second tranche from 2033; heat pumps from 2031 | `clean-power/5-delivery.md:60-81` |
| Immigration | R1 mid-2029 (USCIS hiring); filing opens about 1 Oct 2030; E-Verify tranches July 2031 to 2034; ICE replaced 1 Oct 2031; judges peak FY2033; backlog clear FY2035; care and construction visas from the 2029 act | `immigration/5-delivery.md:70-84` |
| Secure floor | Child benefit on R1 passage (2029); SNAP Oct 2029; LAB-10 grants Jan 2030 (4-year ramp); paid leave applications mid-2030, benefits Jan 2031 | `secure-floor/5-delivery.md:39-56` |
| Work | $9.50 floor 1 Jan 2030 → $17 in 2035; UI and wage insurance 1 Jan 2031; hours in wage records 2033; WHD, OSHA and 600k apprentices by FY2034; AmeriCorps 30k a year ramp | `work/5-delivery.md:85-106` |
| Transportation | Fuel steps Oct 2029; per-mile charges Oct 2030; 2031 act FY2032-36; spent by 2038-39 | `transportation/5-delivery.md:24-34` |
| CAP-7 / CAP-7S | Surge money on R1 (FY2029); sustained from FY2030; most hiring by FY2033-34; surge ends FY2035, last obligation 2036 | `dr/5-delivery.md:138-154,171`; `dr/3-design.md:146-150` |
