# Change-load calendar: raw event table

Role: research note for the delivery-capacity model's change-load calendar (stage 3). Status: a helper agent's working paper of December 4, 2026, kept as written. Companion to `data/change_events_all.csv` (316 rows; new_rule 137, new_program 61, new_system 51, workload_step 49, reorg 18). Built from the delivery sections of secure floor, care (A and B-D), housing, clean power, immigration, work, transportation and democratic renewal, plus the workforce inventory's section 6 and two fair-financing files. Every quote was checked by script against the cited line (`build.py` in the same folder fails if a quote is not a verbatim substring of a cited line).

## How to read the counts

- **A row is one event for one office type.** An event that lands on the IRS and SSA is two rows, so the "all" line counts office-loads, not distinct events.
- **Granularity is a judgment and it drives the counts.** Where one dated line bundles distinct systems or rules, it is split. The two big cases: the January 1, 2031 state unemployment changes (one date, 8 state_ui rows) and the November 2030 voting floor (one election, 9 state_elections rows). Read counts as "distinct things to build or apply", not as "dates".
- **"other" is a mixed bag** (state SNAP agencies, NLRB, DHS, the judiciary, AmeriCorps, state survey agencies and more; the notes column says which). It is excluded from the "most loaded" ranking.
- **every_state:** `yes` = lands on every state (or all 53 UI jurisdictions) at once; `cohort` = groups of states in different years (only the Medicaid acute-care move, 2033-35); `no` = federal offices, opt-in or partial state coverage. For employers, `yes` means a nationwide rule at once; E-Verify and the health employer cohorts are `no` because they phase by firm size.
- **Fiscal years:** "starts in FYxxxx" is counted in the calendar year the fiscal year begins (October 1); "by FYxxxx" is counted in xxxx. Each such row says so in notes.
- **Relative dates** ("within 90 days of R2", "180 days after signature") are placed on the working timeline and flagged "assumed" in notes (22 rows mention an assumption).
- **Office assignments I inferred**, flagged in notes: employers for the paid-leave and Social Security payroll changes; IRS for paid-leave collection (text says Treasury); Fiscal Service for the state-payment offset and the trust-fund fold; emergency-fund grantees under state_housing.
- No dated row was found for FEMA; DOT has one. See "Undated".

## Events by office type and calendar year (all kinds)

| office_type | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| state_medicaid | 3 | 3 | 3 | . | 1 | 1 | 5 | . | . | 1 | . | . | 17 |
| state_ui | . | 1 | 8 | 1 | 2 | . | . | . | . | . | . | . | 12 |
| state_labor_other | 3 | 2 | . | . | 1 | 1 | . | . | . | . | . | . | 7 |
| state_child_care | . | 4 | 1 | 1 | 2 | . | . | 1 | . | . | . | . | 9 |
| state_housing | 1 | 7 | 2 | 4 | 1 | 1 | . | . | 1 | 1 | . | . | 18 |
| state_energy | . | 1 | 2 | . | . | . | . | . | . | . | . | . | 3 |
| state_dmv_transport | . | 2 | 1 | . | . | . | . | . | . | . | . | . | 3 |
| state_elections | . | 9 | . | 2 | . | . | . | . | . | . | . | . | 11 |
| state_revenue | . | 1 | . | . | . | . | . | . | . | . | . | . | 1 |
| employers | 3 | 6 | 8 | 3 | 4 | 2 | 2 | 1 | . | . | . | . | 29 |
| IRS | 7 | 14 | 7 | . | 1 | 2 | 1 | 1 | . | . | 2 | . | 35 |
| SSA | 1 | 6 | 7 | 1 | 1 | 1 | 1 | . | . | . | . | . | 18 |
| CMS | 2 | 3 | 4 | 1 | 1 | 1 | 3 | 1 | 1 | . | . | . | 17 |
| ACF | . | 2 | . | 1 | 1 | . | . | . | . | . | . | . | 4 |
| HUD | 6 | 9 | 1 | 1 | . | 1 | . | . | 1 | 1 | . | . | 20 |
| USDA_RD | 3 | 2 | . | 1 | . | . | . | . | . | . | . | . | 6 |
| DOL | 7 | 6 | 4 | . | 1 | 2 | 1 | . | . | . | . | . | 21 |
| USCIS | 1 | 3 | 2 | 1 | 1 | 1 | . | . | . | . | . | 1 | 10 |
| EOIR_courts | 2 | 1 | 1 | . | 2 | . | . | . | . | . | . | . | 6 |
| DOE_FERC | 1 | 1 | 3 | 2 | 1 | . | 1 | . | . | . | . | 1 | 10 |
| EPA | 1 | 1 | . | . | . | . | . | . | . | . | . | . | 2 |
| DOT | . | . | 1 | . | . | . | . | . | . | . | . | . | 1 |
| Treasury_Fiscal | 2 | 2 | . | . | 1 | . | 1 | . | . | . | . | . | 6 |
| FEMA | . | . | . | . | . | . | . | . | . | . | . | . | 0 |
| OMB_OPM | 4 | 1 | . | . | . | . | 1 | . | . | . | . | . | 6 |
| other | 16 | 13 | 8 | 3 | 1 | 1 | 2 | . | . | . | . | . | 44 |
| **all** | 63 | 100 | 63 | 22 | 22 | 14 | 18 | 4 | 3 | 3 | 2 | 2 | 316 |


## New systems and new programs only (kind = new_system or new_program)

| office_type | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| state_medicaid | . | 1 | 1 | . | . | . | 2 | . | . | 1 | . | . | 5 |
| state_ui | . | 1 | 3 | . | 1 | . | . | . | . | . | . | . | 5 |
| state_labor_other | 1 | 1 | . | . | 1 | . | . | . | . | . | . | . | 3 |
| state_child_care | . | 3 | . | . | 1 | . | . | . | . | . | . | . | 4 |
| state_housing | 1 | 5 | . | 1 | . | 1 | . | . | . | 1 | . | . | 9 |
| state_energy | . | 1 | . | . | . | . | . | . | . | . | . | . | 1 |
| state_dmv_transport | . | 2 | . | . | . | . | . | . | . | . | . | . | 2 |
| state_elections | . | 4 | . | 1 | . | . | . | . | . | . | . | . | 5 |
| state_revenue | . | 1 | . | . | . | . | . | . | . | . | . | . | 1 |
| employers | . | . | . | . | 1 | . | . | . | . | . | . | . | 1 |
| IRS | 3 | 11 | 4 | . | 1 | 1 | . | . | . | . | . | . | 20 |
| SSA | . | 4 | 4 | . | . | . | . | . | . | . | . | . | 8 |
| CMS | . | 1 | 2 | . | . | . | 2 | . | . | . | . | . | 5 |
| ACF | . | 2 | . | . | . | . | . | . | . | . | . | . | 2 |
| HUD | 2 | 7 | . | . | . | 1 | . | . | . | 1 | . | . | 11 |
| USDA_RD | . | 2 | . | 1 | . | . | . | . | . | . | . | . | 3 |
| DOL | 1 | 2 | 1 | . | 1 | . | . | . | . | . | . | . | 5 |
| USCIS | . | 2 | 1 | . | . | . | . | . | . | . | . | . | 3 |
| EOIR_courts | . | . | . | . | . | . | . | . | . | . | . | . | 0 |
| DOE_FERC | . | 1 | 1 | 2 | . | . | . | . | . | . | . | . | 4 |
| EPA | . | 1 | . | . | . | . | . | . | . | . | . | . | 1 |
| DOT | . | . | 1 | . | . | . | . | . | . | . | . | . | 1 |
| Treasury_Fiscal | 1 | 2 | . | . | 1 | . | . | . | . | . | . | . | 4 |
| FEMA | . | . | . | . | . | . | . | . | . | . | . | . | 0 |
| OMB_OPM | 1 | 1 | . | . | . | . | . | . | . | . | . | . | 2 |
| other | 2 | 4 | 1 | . | . | . | . | . | . | . | . | . | 7 |
| **all** | 12 | 59 | 19 | 5 | 7 | 3 | 4 | 0 | 0 | 3 | 0 | 0 | 112 |


## The five most loaded office-years (excluding "other")

**IRS, 2030: 14 events (11 new_system/new_program)**
- Paid leave payroll contributions begin at 0.6% (collection into the leave fund) [new_program; January 2030; FAM-3.04] (secure-floor/5-delivery.md:46)
- Filing season 2030: reconcile the 2029 child benefit under the safe harbor [workload_step; Filing season 2030; FAM-1.06] (secure-floor/5-delivery.md:50)
- Clean energy credits turned back on: elective pay, transfer registration, dealer portal restarted [new_system; From enactment (tax year 2030); CLI-1A.01 to .04] (clean-power/5-delivery.md:66)
- First Climate Dividend: one-time payment through the 2020-21 economic impact payment process [new_program; April-June 2030; CLI-2A.01 to .04] (clean-power/5-delivery.md:67)
- Carbon price begins at $25: new line on the quarterly excise return (Form 720) [new_system; July 1, 2030; REV-C1A.01, REV-C1G.01] (clean-power/5-delivery.md:68)
- Quarterly Climate Dividend joins the child benefit's payment file and notice [new_system; By July 2030; CLI-2A; FAM-1.09] (clean-power/5-delivery.md:69)
- First quarterly carbon excise returns from power plants and industrial facilities [workload_step; October 2030; REV-C1A.01] (clean-power/5-delivery.md:70)
- IRS yes-or-no residence answers from filing records; back-tax instalment plans [new_system; No later than about October 1, 2030 (FY2031); IMM-1.06, 1.11, 6.06] (immigration/5-delivery.md:78,15)
- Small-business wage credit: new claim line on Form 941 (three step years) [new_system; January 1, 2030; LAB-5.01] (work/5-delivery.md:96)
- Per-mile clean-vehicle charge, weight-distance charge and rail diesel tax begin (new kind of excise) [new_system; October 1, 2030; MOV-30] (agenda/transportation/5-delivery.md:30)
- IRS becomes a voter registration agency (passes citizen-of-voting-age record to states) [new_system; November 5, 2030; DEM-1.02] (foundations/democratic-renewal/5-delivery.md:239)
- Wealth tax: first valuation December 31, 2029; first payment April 2030 [new_program; first valued December 31, 2029; no ID] (foundations/fair-financing/memos/G31-effective-dates.md:5,35)
- Billionaire mark-to-market tax: first deemed realization December 31, 2029 [new_program; December 31, 2029; G11] (foundations/fair-financing/memos/G31-effective-dates.md:3)
- Every other plan tax starts in tax year 2030 [new_rule; tax year 2030; no ID] (foundations/fair-financing/memos/G31-effective-dates.md:5)

**HUD, 2030: 9 events (7 new_system/new_program)**
- HUD allocates first 250,000 awards; backstop administrator, reallocation rules [new_program; 2030; HOU-4A.01, 4A.02] (home/5-delivery.md:207)
- HUD names emergency fund grantees and oversees the one-time start [new_program; 2030; HOU-1D.01 to .04] (home/5-delivery.md:207)
- HUD construction loans start at $10 billion [new_program; 2030; HOU-3C.02] (home/5-delivery.md:95)
- Source-of-income protection in force; fair housing testing grants 2030-34 [new_rule; 2030; HOU-4.06] (home/5-delivery.md:207)
- Recovery-housing grants (2030-34); HUD services backstop begins; peer training [new_program; 2030; HOU-4.10, HOU-4.12] (home/5-delivery.md:207)
- First version of the shared household record / application system for emergency fund and new awards [new_system; 2030; HOU-4.02] (home/5-delivery.md:230)
- HUD issues down payment help formula and notice [new_program; within 90 days of R2; HOU-10.01] (home/5-delivery.md:125)
- FHA premium cut takes effect [new_rule; January 1, 2030; HOU-10.02] (home/5-delivery.md:127)
- HUD issues home repair fund formula and notice [new_program; within 90 days of R2 (FY2030); HOU-12.01 to .04] (home/5-delivery.md:136)

**state_elections, 2030: 9 events (4 new_system/new_program)**
- First recurring federal election grants (DEM-11) to states, passed through to local offices [new_program; As soon as possible; spring 2030 the outer date; DEM-11.01, 11.02] (foundations/democratic-renewal/5-delivery.md:224)
- State systems for registration from records built (with notice and decline) [new_system; 2030; DEM-1.01, DEM-11.03] (foundations/democratic-renewal/5-delivery.md:225)
- Voter card mailed to every registrant 45 days before the election (about 170 million cards) [workload_step; by September 21, 2030; DEM-1.07] (foundations/democratic-renewal/5-delivery.md:225)
- Same-day, online and preregistration [new_system; November 5, 2030; DEM-1.03] (foundations/democratic-renewal/5-delivery.md:239)
- Two weeks of early voting; mail voting and drop boxes [new_rule; November 5, 2030; DEM-1.04, 1.05] (foundations/democratic-renewal/5-delivery.md:239)
- Citizenship check by records, with flags reviewed by a person [new_system; November 5, 2030; DEM-1.08] (foundations/democratic-renewal/5-delivery.md:239)
- Notice and cure for mail ballot defects [new_rule; November 5, 2030; DEM-1.09] (foundations/democratic-renewal/5-delivery.md:239)
- Paper ballots and risk-limiting audits [new_rule; November 5, 2030; DEM-1.11] (foundations/democratic-renewal/5-delivery.md:239)
- Identity by list or statement; no purges for not voting; certification as a duty; restored rights [new_rule; November 5, 2030; DEM-1.06, 1.10, 1.12, DEM-12.01] (foundations/democratic-renewal/5-delivery.md:239)

**employers, 2031: 8 events (0 new_system/new_program)**
- Employers apply the Social Security payroll-tax changes [new_rule; January 2031; SS-1.01, 2.01, 5.01] (secure-floor/5-delivery.md:49)
- Job restoration duty for workers returning from paid leave in force [new_rule; January 2031; FAM-3.07] (secure-floor/5-delivery.md:49)
- E-Verify mandate tranche 1: employers with 500+ employees, new hires [new_rule; About July 1, 2031 (working); IMM-4.12] (immigration/5-delivery.md:81)
- Fast-food employers: first standards board standard [new_rule; By about January 2031; LAB-3.02] (work/5-delivery.md:98)
- UI wage base to $13,000; ABC test; new-employer wage insurance short form [new_rule; January 1, 2031; LAB-11.05, LAB-18.06] (work/5-delivery.md:99)
- Pay ranges in job postings and predictable schedules in force [new_rule; January 1, 2031; LAB-7.08, LAB-15.01] (work/5-delivery.md:99)
- Minimum wage step to $11.00 [new_rule; 2031; LAB-4.01] (work/5-delivery.md:203)
- Education fund contribution: payroll rate steps each January 1, 2031-35 [new_rule; January 1, 2031 (steps 2031-35); G7; G31.2 B] (foundations/fair-financing/memos/G31-effective-dates.md:41,44)

**state_ui, 2031: 8 events (3 new_system/new_program)**
- UI standards: new benefit formula, duration, part-time coverage, monetary test, latest quarter, partial earnings [new_rule; January 1, 2031; LAB-11.01 to 11.03] (work/5-delivery.md:99)
- UI: ABC test for employee status [new_rule; January 1, 2031; LAB-11] (work/5-delivery.md:99)
- UI: work sharing run in every state [new_program; January 1, 2031; LAB-11.01 to 11.03] (work/5-delivery.md:99)
- UI: new Extended Benefits triggers [new_rule; January 1, 2031; LAB-11.04] (work/5-delivery.md:99)
- UI: weekly attestation without contact counts; offered reemployment session [new_rule; January 1, 2031; LAB-11.07] (work/5-delivery.md:99)
- UI: identity and wage checks against SSA, IRS and new-hire records [new_system; January 1, 2031; LAB-11.06] (work/5-delivery.md:99)
- Wage insurance as Labor's agents: claim offer, monthly statement portal, determinations for non-claimants [new_program; January 1, 2031; LAB-18.01 to 18.08] (work/5-delivery.md:99)
- UI taxable wage base rises to $13,000 [new_rule; January 1, 2031; LAB-11.05] (work/5-delivery.md:99)


## Undated items (left out of the CSV)

Named in a delivery section with an office but no start date, or only an enactment date.

**Clean power** (`dossiers/clean-power/5-delivery.md`)
- Border adjustment at CBP with EPA (REV-C2.01), methane fee at EPA (REV-C3.01), the add-ons (CLI-5F.01): line 72 gives only "By summer 2030 R3 enacted"; no go-live date.
- FEMA: mitigation formula floor and wildfire work (CLI-7K.01), NFIP premium help (CLI-7.01, 7N.01), building-codes condition with a three-year deadline (CLI-8.01): lines 30, 32, 101. In R2 by January 2030, no start date.
- Treasury Federal Insurance Office reinsurance facility (CLI-7C.01): line 31.
- FERC transfer minimums and large-load cost rule; state commissions approving large-load tariffs and securitization bonds (CLI-6A.01 to .03, CLI-11.07): lines 24, 36, 100.
- EPA and NHTSA Clean Air Act standards with statutory deadlines (CLI-4A.01, 4E.01); inventory publication date (CLI-14): lines 21, 23.
- Buy Clean limits at GSA and FHWA (CLI-9.02): line 19.
- Pension bridge at PBGC (CLI-11.04); tax-base replacement through Interior's PILT office with state assessors certifying (CLI-11.06): lines 34, 35, 103.
- Rural Development offices as front doors for the dividend (CLI-2A.02): line 16.
- Heat pumps in Weatherization (CLI-5W.01): no date in this file; the CSV row uses the workforce inventory's "from 2031".

**Housing** (`dossiers/home/5-delivery.md`)
- IRS and state allocating agencies: tax credits and the middle-income trial (HOU-2D.01 to .04): line 31.
- FHFA, Fannie Mae and Freddie Mac manufactured-home finance; state titling (HOU-11.01): line 35.
- Interior (BLM) land sales on a calendar the regular bill sets (HOU-11.02): lines 36, 129.
- Social housing pilot and the new small-builder corporation (HOU-8.01, 9A.01): line 30.
- Zoning reward and transportation condition, HUD and DOT (HOU-6.01, 6.02): line 29.
- Tribal housing set-asides (HOU-4.13): line 23.
- The rural map (HOU-14.05): takes effect "only when the loan system checks addresses against it", line 151.
- Accessible-unit share and decades of monitoring by state agencies (HOU-3C.03): line 26.

**Care** (`dossiers/care/5-delivery.md`, `5bcd-delivery.md`)
- CAPABLE demonstration at the CMS Innovation Center (HLT-4.07); family-caregiver count (HLT-4.06, only its report date, June 30, 2034): 5bcd lines 11, 12, 62.
- Training money through Labor (ETA) and HRSA; residency slots (HLT-10.06, 10.07): 5bcd lines 25, 26.
- Rural Development health facilities lead in each state office (HLT-8.01): 5-delivery line 82.
- CMS regional offices and a long-term care deputy in each: "settled with its capacity plan in 2029-30", 5-delivery line 86.
- Until "the settlement's payroll contribution starts", the employer contribution continues (5-delivery line 52): the switch date is not in the delivery section.
- IHS, VA, Defense systems paid as providers (HLT-7.24, 7.26): line 18.

**Immigration** (`dossiers/immigration/5-delivery.md`)
- Rural Development front doors for registry statements (IMM-6.04): line 112, no date (implicitly with filing, about October 2030).
- Labor's targeted inspections, work-route numbers and attestations (IMM-2.11, 2.12, 4.16, 4.17): line 17.
- DHS Inspector General's detention inspection unit (IMM-4.09): line 13.
- HUD, FNS, RHS rows of the eligibility table (IMM-1.20 to 1.35) beyond "programs on fiscal years": line 20.
- Counsel for adults and children (IMM-3.12; ORR contracts): line 66.

**Work** (`dossiers/work/5-delivery.md`)
- Domestic workers' board: "no deadline of its own", line 92.
- Separation-accuracy sample at state UI agencies (LAB-11.08); conformity reduction for non-conforming states (LAB-11.10): lines 154, 158.
- Territories' slower wage path (LAB-4.10): rule drafted, dates depend on medians, lines 202-203.
- Minimum wage steps for 2033 and 2034: not stated in this file.
- Severance and codetermination studies (LAB-14.01, 17.01): line 22.

**Transportation** (`dossiers/agenda/transportation/5-delivery.md`)
- Tolling of rebuilt Interstate segments by states; rail corridor commissions; Charging Gap auctions: lines 10-15, no dates beyond the FY2032-36 program window.
- Standalone privacy bill before October 1, 2030: "not a plan commitment", line 81.
- FY2037 account shares (line 33) left out: an accounting change with no office load stated.

**Democratic renewal** (`dossiers/foundations/democratic-renewal/5-delivery.md`)
- FEC 6:1 match fund, DISCLOSE, contractor match (INT-5.01, 2.01, 14.03); SEC shareholder authorization (INT-15.01): lines 45, 47.
- Preclearance at DOJ's Civil Rights Division (DEM-1.16 to 1.19): line 28.
- Civic education grants (DEM-16.01); libraries fund (DEM-17): lines 36, 37.
- The 2033 package (nationwide multi-member districts, presidential method; DEM-4.02, 9.01): line 231 dates Congress's decision, not when election offices apply it.
- Judiciary inspector general; Supreme Court code "within a year of enactment (working)": lines 69, 223.
- State Department passport records for the citizenship check (DEM-1.08): line 22, covered by the SSA and USCIS rows' date but not given its own row.

**Fair financing.** There is **no delivery section or administration timeline** in `dossiers/foundations/fair-financing/` (no `5-delivery.md`; file 5 is `5-budget-process.md`). The IRS rows in the CSV come from `memos/G31-effective-dates.md` (decided effective dates, `DEC-2026-12-01-02`, `-03`) and three lines of `2-settlement.md`. They are tax start dates from fiscal memos, not delivery plans: no file says what the IRS must build for the wealth tax, the transactions tax, the mark-to-market tax or the VAT, or who pays the VAT rebate. Treat those rows as lower-confidence on load, firm on date.

## Inconsistencies between files

1. **Child benefit start: 2029 or July 2030.** `secure-floor/5-delivery.md:43` says the child benefit begins "Immediately upon R1 passage in 2029". `clean-power/5-delivery.md:69` still dates "The child benefit's first monthly payments (FAM-1.07)" to "By July 2030", and `democratic-renewal/5-delivery.md:143` has "By July 2030 | The IRS's monthly payment file and the shared rail; front doors open". The workforce inventory (line 194) follows the 2029 date. The CSV uses 2029 for the benefit and keeps July 2030 for the dividend joining the rail; if the older date is right, six IRS/SSA/Fiscal/RD rows move from 2029 to 2030.
2. **Carbon price start.** `clean-power/5-delivery.md:68` has July 1, 2030; line 83 of the same file says it is April 1, 2030 if R2 passes by October 2029, and that section 6 "starts the price in January 2030".
3. **VAT rate.** `fair-financing/2-settlement.md:18` says "a rebated VAT of about 4.9% from FY2035"; line 357 of the same file books "A broad VAT at 2.88% from FY2035 (two-year phase-in)". Same start date, different rate (possibly successive revisions).
4. **Housing 2029 items that hang on R2.** `home/5-delivery.md:206` lists "State fund plans due 9 months after R2" under 2029, and line 100 dates the emergency fund's standards to 2029 "within 6 months of enactment"; the same file puts R2 between late October 2029 and mid-January 2030 or later (line 192), which pushes both into 2030.
5. **When an agency is behind.** Democratic renewal itself records that the flagships differ (`5-delivery.md:172-175`): paid leave's start moves, care's dates move only by a vote of Congress, housing's rights never move. This matters for reading the calendar: only some dates slip under load.
6. **Stale cross-references, dates agree.** `democratic-renewal/5-delivery.md:143-153` cites flagship line numbers that no longer match (for example `care/5-delivery.md:43` for wave 1, now line 44; `secure-floor/5-delivery.md:46` for the payment file). The dates themselves match for wave 1, wave 2, the endpoint, paid leave, USCIS filing and the 2033 wage-record change.
7. **Heat pumps.** The workforce inventory (line 192) says "heat pumps from 2031"; the clean-power delivery section gives no date for CLI-5W.

No conflicts were found between the immigration and democratic-renewal files on the court transfer (both October 1, 2031, working), or between work and democratic renewal on the UI dates.
