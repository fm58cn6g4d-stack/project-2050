# Dossiers to accounts: the account-mapping review (R24.3)

Role: the structured review behind R24.3's first pass, which allocates the booked plan to federal budget accounts in the account ledger (`models/tools/budget/accounts/`). For each dossier it records what was mapped, to which account, at what share and on what source; what stays unallocated and why; the gaps (provisions with no booked line or no account home); and bounded questions for Espen. Status: working review, December 2026; R24.3b added the program groups for outcomes and the account crosswalk (sections "Program groups" and "The account crosswalk"); R24.3c allocated the next tranche from sources only (section "R24.3c"). It books nothing and changes no adopted input, baseline or booked figure: every allocation divides a line the plan already books, and the parts add back to it in every year FY2026-2056. The brief is [`federal-budget-integration.md`](federal-budget-integration.md); the sources are in [`federal-budget-sources.md`](federal-budget-sources.md).

## What was done

- **Every booked line was reviewed**: the 159 line-and-side pairs (outlay or receipt) of the plan's audit (`legacy/sources/recovery-budget-audit.csv`, case `mixed`), against each owning dossier's specification and cost sections, the booking components (`models/data/inputs/fiscal-components.csv`), the profiles (`fiscal-profiles.csv`) and the decision rows they cite.
- **The allocations are data**, by hand, each row with its basis: `models/data/budget/accounts/policy-accounts.csv` (419 rows) and `new-accounts.csv` (43 proposed accounts). `build_ledger.py` applies them; `test_ledger.py` checks them.
- **Components carry their own paths.** Where a line is booked as components (HLT-4, HLT-7, HLT-9, FAM-1, FAM-2, IMM-1, HOU-1), each component is allocated year by year on its own path from the long-term model's engine, so a component that ends in 2034 (HLT-4's bridge) or starts in 2035 (HLT-9's benefit) moves its account's share with it. The capacity trims are split on the three lines they trim.
- **Three kinds of home.** An existing account line in CBO's February 2026 file; a proposed **new mandatory part** of an existing account where the plan books mandatory money and CBO projects the account only as discretionary (21 of them, e.g. `NEW-091-0900-M`, Title I's mandatory part); or a proposed **new account** for a new program (22, e.g. `NEW-HHS-NATIONAL-HEALTH-PLAN`, function 550, HHS/CMS). Receipt changes go to the baseline's five receipt categories.
- **Nothing is spread silently.** What has no sourced home stays unallocated, one row per line or per component, with its own reason (51 rows). Components of opposite sign are never netted out of sight.

### Coverage

Share of the plan's gross pieces allocated (each allocated or unallocated row at its absolute value):

| | FY2030 | FY2035 | FY2040 |
| --- | --- | --- | --- |
| Outlays, before (R24.2's seven lines) | 5.7% | 1.5% | 1.3% |
| Outlays, after R24.3 | 75.9% | 87.2% | 88.4% |
| Outlays, after R24.3c | **76.8%** | **87.7%** | **89.1%** |
| of which existing accounts and their mandatory parts | 72.8% | 15.4% | 11.7% |
| of which proposed new accounts | 4.0% | 72.3% | 77.4% |
| Receipts, before | 0% | 0% | 0% |
| Receipts, after (to the five categories; unchanged by R24.3c) | **91.8%** | **96.6%** | **97.2%** |
| Outlays, after R24.3c, without the matched gross-up (below) | 85.0% | 91.5% | 92.5% |

From FY2035 the single health plan dominates both the plan and the new-account share: its proposed account carries $3.77 trillion in FY2040, net of the federal money it replaces (question 1).

## Per dossier

Shares are of the line (or of the named component, year by year). "Assumption" marks a labeled working choice; everything else cites its source in `policy-accounts.csv`. FY2040 amounts in $ billion.

### Care, part A: health (`dossiers/care/`, `foundations/health-cost-review.md`)

| Line | Mapped to | Share and source | Unallocated, and why |
| --- | --- | --- | --- |
| HLT-1, HLT-1E (and HLT-1E's FY2029 row) | 075-0512 Grants to States for Medicaid; 020-0949 Refundable Premium Tax Credit | 0.479 / 0.521: the coverage model's restoration split at 2029 counts (`fy2029-cash-estimates.json`: Medicaid $74.0B of $154.6B) | None. The premium credit is booked as an outlay in full (see refundable credits) |
| HLT-2 | 075-8004 SMI, 075-8005 HI, 075-8308 Part D | 0.878 / 0.084 / 0.038: upgrades ($0.30T, 6-cost.md part 1) on Part B (assumption: dental, vision and hearing are Part B benefits as in H.R. 3 of 2019); the disability wait ($0.10T) pro rata to CBO's FY2033 benefits | None |
| HLT-6; HI's Part A share | 075-8004 SMI (Part B's 60%); 075-8005 HI (Part A's 40%) | 6-cost.md part 5 item 3 | None |
| HLT-7 (FY2040: $3,532B) | `NEW-HHS-NATIONAL-HEALTH-PLAN` ($3,768B: plan spending, territories, admin, drug prices, national budget, TRICARE/VA part of the federal-coverage correction); `NEW-HHS-HOSPITAL-TRANSITION-FUND` (HLT-7.15, FY2033-38); `NEW-HHS-PLAN-STATE-PAYMENTS` (−$237B, offsetting receipts, HLT-7.17); 016-0174 Training and employment services, mandatory part (HLT-7.16, Labor) | Components; TRICARE/VA 39% of the correction (part 6: $38B of $97.5B in 2032) | FEHB's 61% of the correction (−$91B: agencies' premium share sits in every agency's salaries account); the status rule (−$18B: nets the plan's lower base against Emergency Medicaid and DSH payments kept in Medicaid; the parts are not saved); the worker transition credit ($111B: a credit against the health contribution, lower receipts on CBO's convention) |
| HLT-8 | 012-1951 Rural Community Facilities | R24.2 | None |

### Care, parts B-D: long-term care, child care, workforce (`dossiers/care/*bcd*`)

| Line | Mapped to | Share and source | Unallocated, and why |
| --- | --- | --- | --- |
| HLT-4 | 075-0512 Medicaid: children's coverage, dental bundle, the bridge, the care floor in Medicaid, the small items, the territories; 075-8005 HI: the residency slots, as Medicare graduate medical education (`DEC-2026-12-01-27`) | Components (6bcd-cost.md part 5); the slots' $0.011T of the safety-net bundle's $0.1378T over FY2030-39 (an estimate) | Safety-net items (health centers in HRSA, Momnibus, Title X; no split); training and supply ($2.0B: Labor ETA and HRSA) |
| HLT-9 | `NEW-HHS-NATIONAL-HEALTH-PLAN-LTC` (benefit, institutional care part, territories, status rule); `NEW-HHS-PLAN-STATE-PAYMENTS` (HLT-9.09); 075-0512 Medicaid (room and board and the state option, HLT-4.08) | Components | None |
| HLT-10; HLT-11 | `NEW-HHS-NATIONAL-HEALTH-PLAN-LTC` (HLT-11 from FY2035) | 4bcd-specification.md HLT-10.01, HLT-9.08 | HLT-11 in FY2031-34: paid through Medicare's skilled nursing benefit and Medicaid rates, no split |
| FAM-2 (FY2040: $243B) | `NEW-ACF-CHILD-CARE-GUARANTEE` (guarantee, facilities, territories, educator pay); `NEW-ACF-PRE-K`; 075-1550 Child care entitlement to States (CCDF school-age block grant) | Components; FAM-2.01-2.08 | None |
| SETTLEMENT-S05 | `NEW-HHS-PLAN-STATE-PAYMENTS` | DEC-2026-11-20-05 | None |

### Secure floor (`dossiers/secure-floor/`)

| Line | Mapped to | Share and source | Unallocated, and why |
| --- | --- | --- | --- |
| FAM-1 (FY2040: $220B), FAM-1E, FAM-1E's FY2029 row | 020-0922 Payment Where Child Tax Credit Exceeds Liability (benefit, territories); 020-0912 Taxpayer Services, mandatory part (delivery) | Components; FAM-1.07: paid under the permanent refund appropriation | Offset protection ($2.5B: forgone collections across agencies) |
| INC-1; INC-4 | 020-0906 EITC payment account; `NEW-TREASURY-DEPENDENT-CARE-CREDIT-PAYMENT` | INC-1.01; INC-4.01 | None |
| INC-2, INC-2B, INC-3 | 012-3505 SNAP; 028-0406 SSI | R24.2 | None |
| INC-5 | — | — | All ($2.6B): the income exclusion raises benefits across SNAP, SSI, housing; total only |
| Social Security line | 028-8006 OASI, 028-8007 DI (benefits, pro rata to CBO's FY2033: assumption); receipts to payroll | ss_paths; secure-floor 6-cost.md part 4 | None. The receipts are net of the income-tax offset, and SS-2's investment-income tax is counted with social insurance receipts (assumption) |
| SSA OASDI reclassification | 028-8006 OASI, discretionary (administration) | Assumption: DI's part not split | None |

### Work (`dossiers/work/`)

| Line | Mapped to | Share and source | Unallocated, and why |
| --- | --- | --- | --- |
| LAB-11 | 016-8042 Unemployment Trust Fund (Extended Benefits); 016-0179 State UI operations, mandatory part (administration, conformity grant) | 0.825 / 0.175: 6-cost.md section 6 table ($48.5B and $10.3B of $58.8B) | None |
| LAB-18 | 016-0326 Federal unemployment benefits and allowances (wage insurance); 016-0179 (administration, hours field) | 0.885 / 0.115: same table | None |
| LAB-9; LAB-8; LAB-4.09 | 485-2728 AmeriCorps operating expenses, mandatory part; 016-0174 Training and employment services (D for LAB-8, M for LAB-4.09) | 6-cost.md; assumption for LAB-4.09's grant | LAB-9's education award (National Service Trust) is not split |
| LAB-10 participation; AI-4 | 016-0174 mandatory; 016-0326 mandatory | recovery-adoption.json (DOL-led); assumption for AI-4 | None |
| LAB-1, LAB-3, LAB-5 | — | — | LAB-1: CBO's net indirect effect of the wage floor, booked as other mandatory spending since `DEC-2026-12-01-28` (it was discretionary), with no split by account; LAB-3: enforcement across NLRB, WHD, OSHA, BLS, no split; LAB-5: a refundable payroll credit booked as an outlay, not yet split (`DEC-2026-12-02-03`) |
| Paid leave (FAM-3) | `NEW-PAID-LEAVE-FUND` (SSA, FAM-3.08, confirmed by `DEC-2026-12-01-26`); receipts to payroll | provisions.csv P1 | None |

### Home (`dossiers/home/`)

HOU-1 ($80B in FY2040) is allocated component by component (6-cost.md section 1.2): vouchers, search help, stage 3 and payment standards to 086-0302 Tenant based rental assistance, mandatory part ($43B); public housing repair to 086-0481's mandatory part; recovery housing and the services backstop to 086-0192 Homeless assistance grants (assumption); testing grants, the inspector general and administration to 086-0144, 086-0189, 086-0479; the FHA premium cut to 086-0183 (credit subsidy; CBO decides how it scores, spec HOU-10.02); rural staff, Section 502, rural rent help and self-help housing to USDA's 012-0403, 012-2081, 012-0137 and 012-2006. New programs get proposed HUD accounts: the emergency-rent fund, the state revolving funds, the construction loan program (with the social housing pilot and the federal builder), the zoning reward, down payment help, the home repair fund, older owners' help and manufactured home grants. **Unallocated:** HOU-2D's three tax credits ($15.2B and $1.0B in FY2040), booked as outlays but R2 *revenue* in the spec. Settlement S11 (stage 2 capped) goes to 086-0302's mandatory part. **The housing extra** ($39.5B in FY2040) stays unallocated: the adoption names no program.

### Immigration (`dossiers/immigration/`)

IMM-1's components: status and registry and USCIS's public-interest work to a proposed mandatory part of 070-0300 USCIS Operations and Support (`NEW-070-0300-M`); enforcement to 070-0540 ICE Operations and Support, mandatory part (assumption: E-Verify's share not split); asylum and courts half to 015-0339 EOIR, mandatory part and half to USCIS (assumption). **Unallocated:** the eligibility table ($17.0B in FY2040: the single plan, SNAP, SSI and others opened to people with status, no split by program) and the legal routes (−$7.0B: a net gain from workers' taxes, booked as a negative outlay). IMM-EV and IF1T go to individual income tax. The components are booked as mandatory (`fiscal-components.csv`, `out_other_mandatory`), so each goes to a mandatory account line, existing or proposed, never a discretionary one.

### Clean power (`dossiers/clean-power/`)

| Line | Mapped to | Share and source | Unallocated, and why |
| --- | --- | --- | --- |
| CLI-1 (FY2040: $46B); S17 | 020-0963 Elective Payment for Energy Property; 020-0964 Clean Vehicle Credit | 0.55 / 0.45, an assumption: vehicles about 0.45 of the carbon model's credit outlays (legacy climate-portfolio-components.csv, CLI-1A; not a score); the 0.55 is a remainder lumping power, heat pumps (25C, a point-of-sale credit, not an elective payment) and unpriced industry | None, but see refundable credits |
| CLI-9; CLI-10G, CLI-10; CLI-7C | `NEW-DOE-CLEAN-INDUSTRY-CONTRACTS`; `NEW-DOE-PUBLIC-GRID`; `NEW-FEMA-REINSURANCE-FACILITY` | Specification CLI-9.01, CLI-10.01-10.03 | None |
| CLI-7N; CLI-5W; CLI-5H; CLI-4R | 070-4236 NFIP fund; 089-0321 EERE (WAP, assumption); 075-1502 LIHEAP, mandatory part; 020-0963 (45Q elective pay) | Spec CLI-5H.01 (HHS, LIHEAP); assumptions labeled | None |
| CLI-13A; CLI-13F | 012-1004 NRCS conservation programs; 012-1105 State, Private and Tribal Forestry | Assumption | None |
| CLI-3, CLI-5, CLI-5L, CLI-7, CLI-7K, CLI-11, CLI-2O | — | — | Multi-agency lines with no component paths (CLI-5's add-ons, the disaster pieces, the transition guarantee across ETA, PBGC, PILT and the FFB), a net bridge (CLI-2O) and bill protection with no delivery account before FY2040 |

### Democratic renewal and capacity (`dossiers/foundations/democratic-renewal/`)

CAP-7 ($61B in FY2040), CAP-7P, CAP-7S, the 2029 advance and the capacity trims are allocated by agency on the capacity review's proposals (`legacy/sources/capacity-recovery-components.csv`): IRS enforcement, taxpayer services and systems; CMS and SSA administration (SSA by its FY2027 justification's OASDI, Medicare and SSI shares; Medicare half HI, half SMI); HUD, ED, USCIS, USAID, State, CDC, FEMA, NOAA, EPA, DOE, DOL, NLRB, FTC, FinCEN, OGE, EAC, OPM, NIST, ATF, ACF, HRSA, Fiscal Service, GSA and BIS. The surge (booked mandatory) goes to each account's mandatory line or proposed mandatory part. **Unallocated:** sustained shares with no single account (FEC, DOJ's FARA unit, the civil-rights offices, FNS: 1.3%) and surge shares (FTA, CAP-13's $8B of state grants, IG and GAO oversight: 14.6%). DEM-17.02 (IMLS) and CRT-20.01 (LSC) are R24.2's; CRT-P1 goes to 010-0920 courts' salaries; DEM-11 to `NEW-EAC-ELECTION-ADMINISTRATION-GRANTS`; DEM-16 to 091-0204 (assumption); DEM-3 to 000-0400 House salaries. DEM-1, DEM-17 and CAP-8 stay unallocated (multi-agency, no split).

### Fair financing: the settlement and the revenue lines

Every receipt line goes to its category in `fiscal-profiles.csv` (C38 split 0.75 corporate, 0.25 individual, as its basis says); the settlement's receipt lines follow the rows they change (S01, S03, S04, S06 individual; S02 payroll; S10, S12-S14 individual). **S15, the VAT**, goes to "other" (with excises), net of its income and payroll offset; the education and leave contributions and the Social Security line go to payroll, net of their income-tax offsets (each labeled). Outlays: S05 and S11 as above, S09 to 012-4085 crop insurance, S16 to `NEW-TREASURY-VAT-REBATE`, S17 on CLI-1's split. **Unallocated:** S07 and S08 (defense held flat in real terms and restructured: topline rules with no account split decided; −$42B and −$60B in FY2040), SMI administration premiums (offsetting receipts on CBO's convention), and the **matched dedicated uses** gross-up ($259B each side in FY2040: the recovery-budget model computes its parts but does not export them).

### Transportation (`dossiers/agenda/transportation/`)

MOV-29, MOV-30 and MOV-31 stay unallocated: Moving America's packages span FRA, FTA and FHWA accounts and the transportation model does not save its packages by account. MR6 goes to individual income tax (its profile).

### Lines from legacy domains with no dossier yet

EDU-1 to 091-0900's mandatory part (Title I, 0.24) and 091-0300 IDEA (0.76) on the legacy row's split; EDU-3 (R24.2); EDU-5 to 091-0200 Pell (0.42) and 091-0243 Direct Loans (0.58) on the legacy cost ranges' midpoints; SAF-10 to 015-0404 OJP, discretionary part, as booked (its mandatory-vs-discretionary conflict is unresolved and kept as booked, `models/tools/budget/provisions.md`). Unallocated: EDU-4 (ED and Labor), EDU-7 (a tax credit's repeal booked as an outlay saving), EDU-8, the education fund's replacement line (a net of three paths), AI-1, AI-9 (a payroll credit), NSC-8 (BARDA and CDC), NSC-10 (three VA accounts), DEV-P (programs not named) and APP-29 (a placeholder with no programs).

The scenario dossier books nothing.

## Refundable credits

Booked in the queued bookings (`DEC-2026-12-02-03`, `-04`), in the account ledger only: presentation, with no deficit change and nothing moved in the budget model's own inputs. A credit the budget model books as an outlay is shown, for the part CBO counts as lower receipts, as a negative receipt line (`PLAN-<row>-REC-...-AS-RECEIPT` in `policy-layer.csv`; `build_ledger.py`), so the ledger's outlays plus those lines equal the booked outlays, and its deficit is the booked deficit (`test_ledger.py`).
- **FAM-1:** 0.691 of the increment over today's child credit is outlays and 0.309 lower individual income tax, from the household model's 2029 tax units (the benefit above each unit's income tax before credits; `models/bookings/credit_splits.py`). The territories' benefit stays an outlay.
- **FAM-1E:** its FY2030 cash is January 2029's old credit plus the delivery carryover, so it splits on those parts: 0.668 lower receipts (the old credit's nonrefundable part), 0.148 child-credit outlays, 0.184 delivery on Taxpayer Services (`credit_splits.py` `fam1e_shares`).
- **Settlement S17** (CLI-1 held at FY2037 in FY2038-39) follows CLI-1's split, so no CLI-1 account goes below zero (`test_ledger.py`).
- **CLI-1:** non-vehicle credits (0.55 of the line) at the investment and production credits' 5% outlay share (CBO publication 61329), the rest lower corporate income tax (an assumption); vehicle credits (0.45) at 78% outlays, the share transferred to dealers in Treasury's first 2024 data (CRS IF12600), the rest lower individual income tax. Both shares are estimates.
- **Nonrefundable credits booked as outlays,** now lower receipts in full: HOU-2D's credits (corporate, an assumption) and EDU-7's repeal (higher individual receipts).
- **Not split yet:** INC-1, INC-4 and HLT-1's premium credits (outlays in full, as booked); LAB-5, a refundable payroll credit, and HLT-7's worker transition credit with settlement S19, refundable against the health contribution, all under `-03`'s later extension; AI-9, whose row joins a payroll credit and a conversion fund with no split.

## Program groups

`groups.csv` now holds 21 programs, 12 of them across several accounts: Medicare (CBO's Medicare category, including premiums and the intragovernmental lines that net out, plus the OMB history of the same trust-fund receipts so FY2010-2025 is shown net; tested against the baseline FY2025 and FY2027-2036), the National Health Plan's proposed accounts, ACA premium credits, CHIP, Medicaid, SNAP, SSI (benefits and administration), the child tax credit and EITC (outlay parts), Head Start (0.83 of 075-1536: $12.27B of $14.8B in FY2024, CRS R48598 and HHS's FY2027 justification), child care and early education, rental and housing assistance, LIHEAP, Pell (0.913 of 091-0200's discretionary part: $22,475M of $24,615M in FY2024, Education's FY2024 Budget Summary), student loans, K-12 formula funding, unemployment insurance, clean energy and immigration. CBP's and ICE's accounts are whole: their customs and investigations work is not separated (no sourced share).

**R24.3b** adds an `outcome_id` column (outcomes from `charter/outcomes.md`, several separated by `;`, blank where no outcome applies, such as Pell and NIH) and groups for the programs the [insights note](account-trajectory-insights.md) names in sections 5-6: WIC, TANF, the Social Services Block Grant, CDC, NIH, NSF, FEMA's Disaster Relief Fund, the Corps' civil works, public broadcasting, the Universal Service Fund and the immigration courts (EOIR), plus the nine outcome footprints (`PRG-FOOTPRINT-OUT-01` and so on), which move out of `insights.py` so each footprint has one home. Bureau groups (NIH, CDC, NSF, the Corps, public broadcasting) list every account of the bureau at 1. The one shared account among the new groups is EOIR's 015-0339 (Administrative Review and Appeals), which also funds the Office of the Pardon Attorney, about $5M a year (DOJ's FY2018 justification); it is kept whole and labeled, as no current split is sourced. The Medicare group drops one OMB receipt row (009-00-800436, the states' Part D payments): the crosswalk now carries its history on CBO's receipt line 020-9998-8-7-571, which the group already holds. Not settled here: whether the plan should state a stance for WIC, TANF and the other existing programs with no row (the insights note's question 1, Espen's).

## The account crosswalk (R24.3b)

`models/data/budget/accounts/crosswalk.csv` maps an OMB history account (as the explorer keys it: federal account, or OMB's own id where it has none, plus BEA category) to the CBO projection account(s) it continues as, with a share, a rule, a basis and its sources per row. `build_ledger.py` applies it to the OMB history lines: a joined line keeps its own `federal_account` and `account_id` and carries the CBO account in a new column, `series_account`, by which the explorer keys it; a split line becomes one line per CBO account, the last part taking the rounding so the parts add back exactly. Category, function and year are the line's own, so no money moves between them (`test_moves_no_money_between_years_or_categories` compares the totals with and without the crosswalk to the $1,000).

| Rule | Rows | What it covers |
| --- | ---: | --- |
| same-main-account | 109 | The same main account and title under a different Treasury agency code: OMB's database files most small independent agencies under 095 (AmeriCorps, the CFTC, the CFPB, the regional commissions, the Millennium Challenge Corporation, the mine workers' funds) or an older code (the NLRB, IMLS, the endowments, the TVA); CBO's file uses each agency's own code, which USASpending confirms where it lists the account |
| same-title | 51 | The same title and agency where the numbers differ: mostly receipt lines OMB keys by receipt account and CBO by its own receipt line (customs and immigration user fees, the Air Carrier proceeds), USDA's staff offices with no Treasury code in OMB's file, and the Farm Credit System Insurance Fund |
| merge | 7 | VA's compensation (036-0153) and pensions (036-0154), which OMB reports separately, into CBO's and Treasury's 036-0102; the five defense working capital funds OMB reports as sub-accounts, into CBO's 097-4930 |
| split | 27 | NIH's discretionary account in OMB's history (075-9915) over CBO's 26 institute and center accounts and its remainder in 075-9915, by each one's share of CBO's FY2026 outlays. NIH's total is exact; an institute's history is an estimate of its mix. USASpending's FY2024 gross outlays by institute were checked and not used: they count transfers (NIGMS's evaluation-tap funding nearly doubles its line) |

`crosswalk_candidates.py` drafts the one-to-one rows by the two rules (same BEA category, one-to-one pairing, agency names alike) and prints any not yet in the file; one proposal was turned down and is recorded there (FAA's trust-fund facilities account against the 2025 law's new facilities money). Checked first: `legacy/` holds no account crosswalk (its "crosswalks" are policy-to-domain tables), and `library/` holds no OMB MAX or Treasury FAST book extract; the sources are the committed OMB database, CBO's account file and the committed USASpending extract.

Results: accounts of at least $50M that start in FY2026 fall from 212 to 126, and those that stop after FY2025 from 342 to 276 (the insights note, section 7). What is left is in the generated `crosswalk-unmatched.csv`, by kind: receipt and pseudo-accounts and net interest, which net within their category (the largest are OMB's interest paid to trust funds and credit financing accounts, about $245B in FY2025, which CBO's file carries in other interest lines), and 58 program accounts, mostly real starts and stops (the 2025 law's new defense and homeland security accounts, loan program accounts that hold only reestimates, the Affordable Connectivity Fund, FFEL). Next, if wanted: NIH's institute mix by year from NIH's own appropriations history by institute; the Medicare trust funds' receipt history line by line; and the remaining program accounts one by one.

**The allocations test (reviewer follow-up on #550).** `test_allocations_keep_the_booked_category` now checks each allocation row on its own: a row for a component in `fiscal-components.csv` must land on an account line of that component's own category, and a whole-line row on one of the policy's booked categories. Before, it matched a line against the policy's whole set of booked categories, so a component booked as mandatory could have gone to a discretionary line of a policy with a discretionary part.

## Gaps

Provisions with no booked line, or no account home:

1. **The gross picture of replacement.** HLT-7 is booked net of the Medicare, Medicaid, CHIP and premium-credit money it replaces (about $2.1 trillion in 2032, care 6-cost.md part 4). So from 2035 those accounts keep CBO's current-law amounts in the ledger, and the plan's account carries only the net. The accounts do not show Medicare falling to near zero and the plan carrying the gross.
2. **Refundable credit splits** (above): FAM-1 and CLI-1 are split since `DEC-2026-12-02-03`; INC-1, INC-4 and HLT-1's premium credits are not.
3. **Unbooked or unpriced:** MOV-29's FY2029 cash (unpriced in `fiscal-fy2029.csv`); CAP-7S's FY2029 outlays ("unpriced, not zero"); the employer transitional contribution (HLT-7.18, reported at $1,061B net in FY2040, not booked until the settlement sets its share); SS-8 (recorded at zero) and the caregiver credit (SS-B4.01, not on the fund engine); CLI-7C's $75-150B contingent liability (disclosed, not scored); HLT-1.03's provider taxes ($0 central, up to about $0.25T high).
4. **No account home in the booking's own data:** the matched gross-up's parts, the education fund's gross grants by program, Moving America's packages by account, and HLT-7's status-rule parts are computed by the models but not saved. Saving them would allocate about $300B more a year with no new judgment.
5. **Multi-agency lines with no split:** HLT-4's safety-net items and training money, IMM-1's eligibility table, NSC-10, CLI-5, CLI-7's extreme-heat piece (D6), CLI-11, LAB-1, CAP-8, the rest of DEM-1, the defense settlement lines and the development programs. R24.3c (below) gives each its sourced reason. Each owning dossier's next cost revision could give component paths.
6. **Defense** (S07, S08): a topline rule; no account split exists to allocate.
7. **Agency assumptions to confirm:** AI-4 on the trade-adjustment account, the asylum-and-courts half split, HLT-2's upgrades on Part B.

## R24.3c: the next tranche, from sources only

R24.3c went line by line through the remaining unallocated plan lines that need no decision from Espen and no new export from the fiscal model, and allocated only where a dossier, settlement note or legacy source gives the split. Nothing is spread by a proxy (a baseline mix, a range's midpoint).

**Allocated:**

| Line | Where it now goes | Source |
| --- | --- | --- |
| CLI-7 (disaster pieces D2, D3, D6, D7, D8) | D2 and D7 (0.25) to FEMA's Disaster Relief Fund, mandatory part; D3 (0.2205) to the National Flood Insurance Fund, mandatory part; D8 (0.441) to a proposed Treasury Climate Insurance and Recovery Affordability account. D6, extreme heat (0.088), stays unallocated: FEMA and CDC with no split | `legacy/sources/climate-portfolio-disaster-components.csv` (the pieces' ten-year mids add to the booked $0.078T and share one ramp); agencies from `dossiers/clean-power/4-specification.md` CLI-7.01, which puts D8 at Treasury, not HUD or SBA as the earlier reason said |
| CLI-7K (D1, D5, D9) | D1, the mitigation fund, and D9, buyouts (0.745), to a proposed mandatory part of FEMA's National pre-disaster mitigation fund (070-0716); D5, wildfire (0.255), to the Forest Service's Wildland fire management, mandatory part | The same file (the pieces add to the booked $0.1125T); agencies from 4-specification.md ("FEMA; USDA (Forest Service) for wildfire"). The accounts are assumptions; the agencies are sourced |
| CLI-5L (bill protection) | LIHEAP's proposed mandatory part, as CLI-5H | 4-specification.md: "paid as part of the same bill credit (CLI-5H.01), not as a second program"; 5-delivery.md: "HHS (LIHEAP), through state LIHEAP offices" |
| The housing extra (from 2035) | Tenant based rental assistance, proposed mandatory part (086-0302), as HOU-4A.01 | It is HOU-4D.01, stage 2 (`dossiers/home/tools/test_housing.py`): new awards under section 8(o), "like HOU-4A.01" (`dossiers/home/4-specification.md`) |
| DEM-1 (electoral package) | 0.6 to a proposed FEC small-donor match fund (nondefense discretionary, as booked); 0.4 unallocated | `dossiers/foundations/democratic-renewal/6-cost.md`: the match is "about $6 billion" of $10.0B, "paid from a fund the FEC administers out of general revenue (INT-5B)"; the rest is unassigned room. The decade share is held in every year (an assumption) |

**Left unallocated, with the reason now sourced:**
- **Defense (S07, S08).** S07 is a topline rule on function 050. S08's memo names its cuts without amounts and says "The 5% is a working assumption, not a score" (`memos/G10-defense-path.md`). Spreading either on CBO's baseline mix by title would be an invention.
- **NSC-10.** Three pieces are named without amounts (clinicians, claims, community care).
- **Development programs (DEV-P).** The gap is sized against the FY2024 base by account, but no source divides the restored money among those accounts.
- **CLI-11.** The pieces can be separated in `clean_power_path.py`, but their shares drift by year (tax-base replacement 0.58 of FY2030-39, 0.76 of FY2040), and the inputs are working assumptions.
- **CLI-5.** Half of it is tax credits, and the booked line is a net of financing.
- **LAB-1.** The earlier reason was wrong: the row is CBO's net indirect effect of the wage floor, not enforcement. Enforcement staff are booked in CAP-7.
- **CAP-8.** Only legacy estimates rounded to $0.01T, with no account split.
- **HLT-4's safety-net bundle and training money.** The bundle has no dossier split. Its residency slots would belong in Medicare's HI trust fund, which conflicts with the component's booked health category: a booking question. The training money has ranges only.

**Also:** `crosswalk-unmatched.csv` is now in `run-all.sh`'s drift list. NIH's institute mix by year was not added: no public source is in the repository, and NIH's appropriations history by institute would be the one to fetch.

## Questions for Espen

All four are answered: (1) gross in the explorer, once the health booking exports the replaced amounts (`DEC-2026-12-01-25`); (2) refundable credits split on CBO's convention in the account ledger, FAM-1 and CLI-1 first (`DEC-2026-12-02-03`); (3) nonrefundable credits booked as outlays become lower receipts at their next booking (`DEC-2026-12-02-04`); (4) paid leave stays at SSA (`DEC-2026-12-01-26`). The questions as asked:

1. **Show the single plan gross or net?** (a) As booked: the plan's account carries the net, and Medicare's and Medicaid's accounts keep current law (now). (b) Gross: from each wave, the replaced amounts leave Medicare, Medicaid, CHIP and the premium credit and enter the plan's account, netting to the same total. Recommendation: (b) for the explorer, once the health booking exports the replaced amounts by account; it changes no total.
2. **Refundable credits:** keep them as outlays, as booked (now), or split them on CBO's convention once each dossier prices the split? Splitting moves dollars from outlays to receipts in the plan's totals, so it is a booking change. Recommendation: split FAM-1 and CLI-1 first, the two largest.
3. **Nonrefundable credits booked as outlays** (HOU-2D, LAB-5, AI-9, EDU-7, the worker transition credit): reclassify them as lower receipts at their next booking? Same totals, different side.
4. **Paid leave's agency:** SSA (assumed, as the FAMILY Act), Labor, or a new independent fund?

Each is a presentation or classification choice: none changes the plan's deficit.
