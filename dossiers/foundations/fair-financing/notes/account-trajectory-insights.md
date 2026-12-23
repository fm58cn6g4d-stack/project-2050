# What the account trajectories say about the plan

Role: reads the account-level ledger (R24.2) for trajectories that bear on the outcomes in `charter/outcomes.md`, so the lead and Espen can see where current law is already moving money toward or away from Project 2050's aims, and where the plan has no row. It feeds board item 7 (bending the deficit) and item 8 (the outcomes refresh). Status: analysis note for R24, December 1, 2026. It changes no model number, input, baseline or booked figure, and nothing in it is adopted. The deficit candidates in section 6 are **candidates, not recommendations**.

**Every figure in the generated blocks is computed** by `models/tools/budget/accounts/insights.py` from the committed ledger, through the explorer's own arrays (`build_explorer.explorer_data()`), and `test_insights.py` fails if a block here is stale. Figures in the prose are quoted from those blocks. Reproduce:

```bash
python3 models/tools/budget/accounts/insights.py            # print every block
python3 models/tools/budget/accounts/insights.py --write    # rewrite this note's blocks
python3 models/tools/budget/accounts/test_insights.py       # the checks
```

**How to read the figures.**
- FY2010–2025 are OMB's recorded actuals (data). FY2026–2036 are CBO's February 2026 current-law projection by account, which for discretionary programs is CBO's extrapolation of the appropriations in force, not enacted law. FY2026 by account is still CBO's projection: the FY2026 actuals exist only as category bridges.
- "Pre-2025" means FY2024, the last year before the current administration: Espen set the pre-Trump reference as pre-2025 (December 1, in the lead session, recorded on the board, `charter/PROGRESS.md` "Next, in order" item 5: "pre-trump levels in this case meant pre-2025"; it clarifies the R24 answer that is recorded in `charter/decisions.md`). FY2019, the last year before the pandemic, is shown as a second comparison only. Real figures are FY2026 dollars on the GDP price index; shares of GDP use each year's GDP. Both are the explorer's own conversions.
- Discretionary *funding* is budget authority (BA), what Congress provides. Footprints and mandatory programs are outlays, what is spent.
- A drop from FY2024 can be an FY2024 one-off (an emergency supplemental), a shift between accounts (VA's Toxic Exposures Fund moved costs from discretionary to mandatory), the end of an advance appropriation (the 2021 infrastructure law's money for highways, energy and water ran FY2022–26), or a real cut. The tables flag the clearest one-offs; the rest needs reading account by account in the explorer.

## 1. Headlines

<!-- insights:headlines:start -->
- Outlays rise from 23.32% of GDP in FY2024 to 24.44% in FY2036 (+1.12 points): net interest +1.55; health +1.06; Social Security +0.86; defense discretionary -0.58; nondefense discretionary -0.87; other mandatory -0.90.
- Net interest passes defense in FY2024 (3.04% against 2.94%) and passes Medicare net of premiums by FY2036 (4.59% against 4.22%).
- The median nondefense bureau changes by -5.2% in real budget authority from FY2024 to FY2026; CBO's baseline then holds it about level in real terms while GDP grows, so nondefense discretionary outlays fall from 3.31% of GDP (FY2024) to 2.45% (FY2036).
- SNAP falls from 0.369% of GDP (FY2024) to 0.221% (FY2036), -25% in real terms; TANF stays at $16.7B nominal through FY2036, -27% in real terms from FY2024.
<!-- insights:headlines:end -->

What follows for the plan:

1. **Current law already squeezes the parts of the budget the outcomes depend on, and the squeeze is quiet.** It comes less from named cuts than from nominal freezes: CBO's baseline carries discretionary programs at their current level plus inflation, so each falls as a share of the economy. A program "held harmless" in the plan is still a program shrinking against the population it serves.
2. **On CBO's current-law baseline, spending growth comes from interest, health and Social Security; the other categories shrink as shares of GDP.** A reading for item 7, not a finding about policy: its room looks to be mostly on the revenue side and in interest (which only lower deficits reduce), and further cuts to the shrinking categories would buy little and could work against OUT-01 to OUT-10.
3. **The 2025 law moved money in both directions that the plan answers only partly.** SNAP and Medicaid fall as shares of GDP under it; the plan's INC-2 restores SNAP and the single health plan replaces Medicaid. The FY2025 mandatory money for immigration enforcement and defense is not spent out before the plan starts: on CBO's projection more than half of the Homeland Security new money's FY2026–35 outlays fall in FY2029–35 (defense's spend-out is earlier), and only part of it is addressed.
4. **Several outcome-bearing programs have no row at all.** The plan's own FY2029 note says so for WIC, LIHEAP and Head Start. TANF, disaster relief, the Corps of Engineers, CDC, public media and the Universal Service Fund are in the same position (section 5).

## 2. Where the money goes as a share of GDP

<!-- insights:categories:start -->
| % of GDP (adopted baseline) | FY2010 | FY2019 | FY2024 | FY2025 | FY2026 | FY2030 | FY2036 | FY2024 to FY2036, points |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Social Security | 4.71 | 4.88 | 5.02 | 5.19 | 5.14 | 5.57 | 5.88 | +0.86 |
| Medicare net of offsetting receipts | 3.05 | 3.37 | 3.48 | 3.26 | 3.28 | 3.63 | 4.22 | +0.74 |
| Medicaid, CHIP and marketplace subsidies | 1.83 | 1.92 | 2.13 | 2.74 | 2.61 | 2.41 | 2.45 | +0.32 |
| Other mandatory programs, net of other offsetting receipts | 3.26 | 2.67 | 3.39 | 2.55 | 2.95 | 2.77 | 2.50 | -0.90 |
| Discretionary defense outlays | 4.63 | 3.18 | 2.94 | 2.94 | 2.73 | 2.58 | 2.35 | -0.58 |
| Discretionary nondefense outlays | 4.42 | 3.11 | 3.31 | 3.23 | 3.07 | 2.74 | 2.45 | -0.87 |
| Net interest | 1.32 | 1.76 | 3.04 | 3.20 | 3.40 | 3.83 | 4.59 | +1.55 |
| Health, both categories (the FY2025 seam nets out) | 4.89 | 5.29 | 5.61 | 6.00 | 5.89 | 6.04 | 6.67 | +1.06 |
| **Total outlays** | 23.23 | 20.89 | 23.32 | 23.11 | 23.18 | 23.52 | 24.44 | +1.12 |
| **Revenue** | 14.53 | 16.27 | 17.00 | 17.26 | 16.94 | 17.64 | 17.77 | +0.77 |
| **Deficit** | 8.70 | 4.62 | 6.33 | 5.85 | 6.25 | 5.89 | 6.67 | +0.34 |
<!-- insights:categories:end -->

The two health categories have to be read together: before FY2025 CBO's Medicare category holds CHIP and the marketplace subsidies (`categories.csv`), so each alone jumps in FY2025.

**Growth drivers.** Interest is the largest single driver of growth to FY2036 and the one the plan cannot program: it falls only if deficits fall. Health is next; the plan's single health plan (HLT-7) takes over most of it from FY2031, so health's trajectory belongs to the health financing settlement, not to account-level trimming. Social Security grows with the retired population; the plan's SS lines and dedicated revenue already address it. Defense falls as a share of GDP under current law even before the settlement's S07 and S08.

## 3. Cut or eroded since FY2024

<!-- insights:nondefense-summary:start -->
- Nondefense bureaus with at least $0.3B of FY2024 budget authority: **128**. Median real change FY2024 to FY2026: **-5.2%**; 97 of them lose 4% or more in real terms; 18 lose 15% or more without a one-off FY2024.
- Their total budget authority, FY2026 dollars: FY2024 $969.5B, FY2026 $859.2B (-11.4%), FY2030 $857.3B (-11.6% against FY2024).
- Nondefense discretionary outlays, % of GDP: FY2010 4.42, FY2019 3.11, FY2024 3.31, FY2030 2.74, FY2036 2.45. Defense: 4.63, 3.18, 2.94, 2.58, 2.35.
<!-- insights:nondefense-summary:end -->

The bureaus with the largest real losses in budget authority, FY2024 to FY2026 ("one-off" marks an FY2024 more than 25% above the FY2022–23 average):

<!-- insights:nondefense:start -->
| Bureau (nondefense discretionary BA, $B in FY2026 dollars) | FY2019 | FY2024 | FY2025 | FY2026 | FY2030 | FY2024 to FY2026 | FY2019 to FY2026 | FY2024 one-off? |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Federal Emergency Management Agency (Department of Homeland) | 20.9 | 45.5 | 60.9 | 28.8 | 28.9 | -37% | +37% | yes |
| International Security Assistance | 14.4 | 27.8 | 9.3 | 11.2 | 11.2 | -60% | -22% |  |
| Veterans Health Administration (Department of Veterans) | 98.8 | 130.8 | 122.1 | 116.2 | 105.9 | -11% | +18% |  |
| Agency for International Development (International Assistan) | 12.6 | 20.1 | 7.1 | 11.6 | 11.7 | -42% | -8% |  |
| Administration of Foreign Affairs (Department of State) | 19.5 | 18.0 | 18.9 | 12.0 | 12.2 | -33% | -38% |  |
| Housing Programs (Department of Housing) | 7.6 | 14.6 | 12.7 | 9.4 | 10.3 | -36% | +24% | yes |
| Other (Department of State) | 18.1 | 20.9 | 14.1 | 16.1 | 16.1 | -23% | -11% |  |
| Community Planning and Development (Department of Housing) | 15.0 | 13.3 | 21.9 | 9.3 | 9.3 | -30% | -38% |  |
| Energy Programs (Department of Energy) | 17.0 | 29.4 | 28.4 | 25.8 | 25.7 | -12% | +52% |  |
| National Institutes of Health (Department of Health a) | 48.1 | 49.8 | 48.3 | 47.0 | 47.2 | -6% | -2% |  |
| Federal Highway Administration (Department of Transpor) | 6.2 | 12.2 | 18.3 | 9.8 | 9.8 | -20% | +57% |  |
| Administration for Children, Families, and Commu (Department of Health a) | 33.5 | 36.5 | 35.6 | 34.1 | 34.1 | -6% | +2% |  |
| Corps of Engineers--Civil Works | 12.8 | 9.9 | 10.1 | 8.3 | 8.4 | -16% | -35% |  |
| Office of Elementary and Secondary Education (Department of Educatio) | 30.0 | 28.9 | 28.1 | 27.4 | 27.4 | -5% | -9% |  |
| Office of Federal Student Aid (Department of Educatio) | 32.4 | 28.1 | 27.4 | 26.7 | 26.7 | -5% | -18% |  |
| Health Resources and Services Administration (Department of Health a) | 8.8 | 9.4 | 8.3 | 8.0 | 8.0 | -15% | -9% |  |
| National Aeronautics and Space Administration | 27.3 | 26.2 | 26.3 | 24.8 | 25.1 | -5% | -9% |  |
| U.S. Customs and Border Protection (Department of Homeland) | 20.7 | 20.3 | 19.7 | 18.9 | 19.7 | -7% | -8% |  |
<!-- insights:nondefense:end -->

Reading it:
- **Most of the total drop is one-offs and moves; the typical program's loss is a freeze.** The total falls about twelve percent, but the median bureau loses about five, which is two years of inflation on a flat nominal amount. International security assistance and FEMA were high in FY2024 because of supplementals; VA's drop is partly the shift of toxic-exposure care to a mandatory fund; highway and energy reflect the infrastructure law's advance appropriations.
- **Real cuts that touch the outcomes:** foreign affairs administration and USAID (no outcome in `outcomes.md` covers them, see section 5); HUD's community planning and development, which carries homelessness grants and CDBG (OUT-04); HRSA, which funds health centers (OUT-03); the Corps of Engineers, below its FY2019 level (OUT-05). NIH and the Education Department's student aid and K-12 offices are below FY2019 in real terms too.
- **Against FY2019**, the pre-pandemic comparison, the picture is mixed: FEMA, energy and highways are well above it (the infrastructure law and disasters), and foreign affairs, community development, the Corps and student aid are well below it.

## 4. Flat in nominal terms, shrinking in real terms

<!-- insights:flat:start -->
| Discretionary account, BA within 10% of its FY2010 nominal level in FY2025 | FY2010 $B | FY2025 $B | Real change | Change in share of GDP |
| --- | ---: | ---: | ---: | ---: |
| Military personnel, Army (021-2010) | 52.2 | 53.2 | -29% | -50% |
| Operation and maintenance, Marine Corps (017-1106) | 10.3 | 10.1 | -31% | -51% |
| Diplomatic Programs (019-0113) | 9.5 | 9.4 | -31% | -51% |
| Health resources and services (075-0350) | 7.5 | 8.0 | -25% | -47% |
| Special supplemental nutrition program for women, infants, a (012-3510) | 7.3 | 7.6 | -27% | -49% |
| Enforcement (020-0913) | 5.5 | 5.1 | -35% | -54% |
| Procurement, Defense-wide (097-0300) | 5.4 | 5.7 | -26% | -48% |
| Unemployment Trust Fund (016-8042) | 4.4 | 4.3 | -31% | -51% |
| Technology and Operations Support (020-0919) | 4.1 | 3.8 | -34% | -54% |
| Training and employment services (016-0174) | 3.8 | 3.8 | -30% | -51% |
| Procurement, Marine Corps (017-1109) | 3.7 | 3.7 | -29% | -50% |
| Safety, Security and Mission Services (080-0122) | 3.1 | 3.1 | -31% | -52% |
| Medicare-Eligible retiree health fund contribution, Army (021-1004) | 3.1 | 3.0 | -32% | -53% |
| Facilities and equipment (Airport and airway trust fund) (069-8107) | 2.9 | 3.2 | -24% | -47% |
| Career, technical and adult education (091-0400) | 2.0 | 2.2 | -25% | -47% |

24 discretionary accounts of at least $1B in FY2010 meet the test (the largest 15 shown).

| Mandatory account, FY2036 outlays between 85% and 102% of FY2026 (CBO) | FY2026 $B | FY2036 $B | Real change | Change in share of GDP |
| --- | ---: | ---: | ---: | ---: |
| Temporary assistance for needy families (075-1552) | 17.0 | 16.7 | -20% | -33% |
| Universal service fund (027-5183) | 8.6 | 7.8 | -25% | -38% |
| Child care entitlement to States (075-1550) | 3.6 | 3.5 | -19% | -32% |
| Payment Where American Opportunity Credit Exceeds Liability  (020-0932) | 2.6 | 2.3 | -29% | -41% |
| Victims Compensation Fund (015-0139) | 2.5 | 2.1 | -30% | -41% |
| Build America Bond Payments, Recovery Act (020-0935) | 1.6 | 1.4 | -29% | -40% |
| Treasury forfeiture fund (020-5697) | 1.1 | 1.0 | -22% | -35% |

7 mandatory accounts of at least $1B in FY2026 meet the test.
<!-- insights:flat:end -->

What stands out for the plan:
- **Delivery machinery has been frozen for fifteen years.** IRS enforcement and IRS technology (OUT-09, and the revenue the plan counts on), the discretionary Unemployment Trust Fund line that pays for state UI and employment service administration (OUT-02, OUT-06), and DOL's training grants (OUT-06) each lost about a third of their real value since FY2010. The plan's capacity rows (CAP-7, CAP-7S) and the FY2029 placeholder (APP-29) address IRS and SSA; state UI administration and DOL training sit in the work dossier's lines but are not tied to these accounts.
- **WIC and HRSA's health centers** have been flat since FY2010 in nominal terms.
- **Fixed-dollar mandatory programs keep shrinking.** TANF's block grant and the child care entitlement are fixed sums in law; the Universal Service Fund, which pays for phone and broadband for low-income households, schools and rural areas, falls in nominal terms. The plan's child benefit (FAM-1) and care (FAM-2) do the work TANF and the child care entitlement were meant to do, but neither row says what happens to those two grants.

## 5. Outcome footprints and programs with no row

The footprints below are an analyst's grouping of existing accounts that bear most directly on each outcome; since R24.3b they are program groups in `models/data/budget/accounts/groups.csv` (`PRG-FOOTPRINT-OUT-01` and so on, each tagged with its outcome in `outcome_id`), so the explorer can show them, but they are still not complete. Outlays, FY2026 dollars, current law only:

<!-- insights:footprints:start -->
| Outcome | Footprint (outlays) | FY2019 $B | FY2024 | FY2026 | FY2036 | Real FY2024 to FY2036 | % GDP FY2024 | % GDP FY2036 | Booked plan rows that act on it |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OUT-01 | Child poverty: food, cash and early childhood | 268.0 | 296.7 | 279.9 | 254.8 | -14% | 0.97 | 0.67 | FAM-1, FAM-2, INC-1 to INC-5, EDU-3, RST-HS, RST-TANF, RST-SSBG |
| OUT-03 | Care: Medicaid, CHIP, marketplace credits, health access | 622.5 | 810.5 | 854.8 | 939.8 | +16% | 2.65 | 2.47 | HLT-1 to HLT-11 (the single plan replaces most of this footprint) |
| OUT-04 | A home: rental assistance and homelessness | 49.1 | 65.7 | 70.6 | 67.8 | +3% | 0.22 | 0.18 | HOU-1, housing stage 2 |
| OUT-05 | Prepared country: energy aid, efficiency, disasters, water | 39.5 | 61.5 | 75.0 | 55.6 | -10% | 0.20 | 0.15 | CLI-* (credits, contracts, the standard, the December 22 R1 rows), RST-LIHEAP, RST-CORPS, XP-CORPS-REG, XP-CORPS-BLD, XP-ESA-CONSULT, XP-NMFS-PERMIT; no row for FEMA |
| OUT-06 | Work: training, UI, labor-standards agencies | 39.8 | 47.1 | 49.2 | 51.9 | +10% | 0.15 | 0.14 | LAB-1, LAB-8, LAB-11, LAB-18 |
| OUT-07 | Immigration: adjudication against enforcement | 34.7 | 41.0 | 48.1 | 43.3 | +6% | 0.13 | 0.11 | IMM-1 to IMM-6 |
| OUT-09 | Delivery: SSA, IRS and CMS administration, elections | 27.9 | 25.7 | 23.1 | 25.4 | -1% | 0.08 | 0.07 | CAP-7, CAP-7S, DEM-11, APP-29 |
| OUT-10 | Connection: national service, libraries, public media, arts | 2.5 | 2.7 | 2.0 | 2.0 | -26% | 0.01 | 0.01 | LAB-9, DEM-17, DEM-17.02, AI-9 |
| OUT-12 | Getting around: highways, transit, rail | 79.2 | 94.6 | 105.6 | 102.4 | +8% | 0.31 | 0.27 | MOV-29, MOV-30, MOV-31 |

OUT-01's fall in share of GDP, FY2024 to FY2036, is $141.5B at FY2036's GDP; the booked child benefit (FAM-1) is $127.9B in FY2036 (nominal).
<!-- insights:footprints:end -->

The mandatory programs inside those footprints, with the booked plan where its rows are allocated to the account (only SNAP, SSI and child nutrition are, in this build):

<!-- insights:mandatory:start -->
| Program (outlays) | Outcomes | FY2019 % GDP | FY2024 | FY2026 | FY2030 | FY2036 | FY2036 with the booked plan's allocated rows | FY2024 $B (FY2026 $) | FY2036 $B (FY2026 $) | Real change FY2024 to FY2036 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SNAP | OUT-01 | 0.298 | 0.369 | 0.314 | 0.257 | 0.221 | 0.309 | 112.6 | 84.2 | -25% |
| Medicaid | OUT-03 | 1.923 | 2.133 | 2.219 | 2.077 | 2.099 | 2.130 | 651.4 | 799.9 | +23% |
| CHIP | OUT-01, OUT-03 | 0.083 | 0.067 | 0.079 | 0.065 | 0.033 |  | 20.5 | 12.5 | -39% |
| Premium tax credit (refundable) | OUT-03 | 0.228 | 0.381 | 0.314 | 0.236 | 0.282 |  | 116.2 | 107.4 | -8% |
| EITC (refundable part) | OUT-01, OUT-06 | 0.278 | 0.207 | 0.206 | 0.184 | 0.151 | 0.244 | 63.3 | 57.4 | -9% |
| Child tax credit (refundable part) | OUT-01 | 0.136 | 0.091 | 0.093 | 0.082 | 0.066 | 0.325 | 27.7 | 25.2 | -9% |
| TANF | OUT-01 | 0.073 | 0.061 | 0.053 | 0.045 | 0.036 | 0.046 | 18.6 | 13.7 | -27% |
| SSI | OUT-01, OUT-02 | 0.263 | 0.198 | 0.209 | 0.201 | 0.195 | 0.211 | 60.6 | 74.3 | +23% |
| Child nutrition | OUT-01 | 0.109 | 0.113 | 0.110 | 0.114 | 0.113 | 0.173 | 34.5 | 43.2 | +25% |
| Unemployment trust fund | OUT-02, OUT-06 | 0.128 | 0.137 | 0.139 | 0.131 | 0.123 | 0.135 | 41.9 | 47.0 | +12% |
| Social Security (OASI) | OUT-02, OUT-08 | 4.197 | 4.492 | 4.710 | 5.059 | 5.367 | 5.569 | 1371.5 | 2045.4 | +49% |
| Medicare SMI (Parts B and D) | OUT-03 | 1.713 | 1.801 | 1.925 | 2.177 | 2.735 |  | 550.1 | 1042.2 | +89% |
<!-- insights:mandatory:end -->

- **OUT-01 is where current law moves hardest against an outcome.** The child-poverty footprint falls from about 0.97% to 0.67% of GDP by FY2036, mostly SNAP (the 2025 law's changes), the refundable credits (fixed parameters that erode against wages) and TANF. The plan's FAM-1 child benefit is larger than the whole erosion (the line under the table), and INC-2 restores SNAP to about its FY2019 share of GDP. The measure that matters is the net: the R05/R06 household analysis already counts it; the explorer can show it account by account once FAM-1's replacement of the credits is allocated.
- **CHIP** falls by half as a share of GDP after FY2029. That is partly CBO's convention for a program whose current funding ends (check before citing); the single plan absorbs CHIP in any case.
- **OUT-07 is lopsided in current law.** See the FY2025 mandatory money below: Homeland Security's new FY2025 mandatory authority is many times the immigration courts' (the ratio is in section 6's block). The plan's IMM rows fund adjudication and replace ICE, but much of the FY2025 enforcement money is still projected to spend out after January 2029 (section 6's block), and the plan does not address it.
- **OUT-10 is tiny and falling**: about $2B a year, down a quarter in real terms from FY2024, mostly because public broadcasting was cut by 90%. LAB-9 (national service) and DEM-17 add to it from FY2030.

**Existing programs with an outcome link and no flagship row.** None is in the plan's booked rows; each continues at CBO's baseline, so each shrinks or holds as shown. Each is a program group in `groups.csv`, with the outcomes it bears on in `outcome_id` (Head Start is now its sourced 0.83 share of 075-1536 rather than the whole account; FEMA's Disaster Relief Fund includes its small mandatory part; the immigration courts are added):

<!-- insights:no-row:start -->
| Existing program (outlays, FY2026 dollars) | Outcomes it bears on | FY2019 $B | FY2024 | FY2026 | FY2036 | Real FY2024 to FY2036 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| WIC | OUT-01 | 6.7 | 7.6 | 7.8 | 8.2 | +7% |
| Head Start | OUT-01 | 12.2 | 12.6 | 12.5 | 12.0 | -5% |
| TANF | OUT-01, OUT-02 | 19.7 | 18.6 | 17.0 | 13.7 | -27% |
| Social Services Block Grant | OUT-01, OUT-03 | 2.1 | 1.7 | 1.6 | 1.4 | -18% |
| LIHEAP | OUT-02, OUT-05 | 4.7 | 5.3 | 4.2 | 4.1 | -22% |
| FEMA Disaster Relief Fund | OUT-05 | 16.6 | 31.1 | 38.0 | 20.3 | -35% |
| Corps of Engineers, civil works | OUT-05 | 8.2 | 12.0 | 13.1 | 8.4 | -30% |
| CDC | OUT-03 | 9.3 | 12.2 | 10.6 | 9.7 | -21% |
| NIH | OUT-13 | 45.2 | 50.9 | 47.0 | 45.9 | -10% |
| National Science Foundation | OUT-13 | 9.2 | 9.9 | 9.9 | 8.6 | -13% |
| Public broadcasting (CPB) | OUT-09, OUT-10 | 0.6 | 0.6 | 0.1 | 0.1 | -90% |
| FCC Universal Service Fund | OUT-09, OUT-10, OUT-12 | 12.8 | 9.2 | 8.6 | 6.4 | -31% |
| Immigration courts (EOIR) | OUT-07 | 0.7 | 1.0 | 0.9 | 0.9 | -4% |
<!-- insights:no-row:end -->

Goals with no programmatic home, or only a partial one:
- **OUT-05's "prepared country" half.** The clean-power dossier books the energy transition; nothing books disaster relief, flood protection (the Corps) or heating aid. CBO's disaster relief projection after FY2026 is an extrapolation of base appropriations, and real disaster costs run well above it (CRS, as cited in the clean-power evidence base).
- **Public health and research.** No outcome in `outcomes.md` names science, medical research or public-health preparedness, and the plan has no row for NIH, NSF or CDC (NSC-8, pandemic preparedness, is the nearest). All three are below FY2024 in real terms through FY2036.
- **The United States in the world.** Foreign assistance and diplomacy had the deepest real cuts since FY2024 and no outcome or flagship covers them; the national security agenda (NSC) is L1.
- **Existing grants the new programs overlap.** TANF, the child care entitlement, Head Start and the Social Services Block Grant sit beside FAM-1 and FAM-2 with no stated fate: keep at baseline, fold in, or redirect.

## 6. Candidates for the item 7 deficit work

These are **candidates, not recommendations**: spending where the outcome case in `outcomes.md` is weakest per dollar, or money the plan has not yet addressed. Nominal $B, outlays, current law:

<!-- insights:candidates:start -->
| Candidate (outlays, nominal $B) | FY2024 | FY2026 | FY2036 | FY2027-36 | Where the plan stands |
| --- | ---: | ---: | ---: | ---: | ---: |
| Farm commodity payments (Commodity Credit Corporation fund) | 5.5 | 7.7 | 16.9 | 179.1 | No outcome in outcomes.md; the plan touches crop insurance (settlement S09) but not commodity payments |
| Crop insurance (Federal Crop Insurance Corporation fund) | 9.8 | 9.4 | 16.0 | 155.5 | Settlement S09 already books a reform; a deeper one is a candidate |
| FY2025 mandatory Homeland Security funds still spending out | 0.0 | 13.4 | 0.0 | 169.8 | New-money outlays of the accounts in the block below (ICE and CBP operations included, their baseline netted out). IMM-3.07 redirects unobligated wall money (booked at zero); the rest of the FY2025 balances are not addressed |
| Defense 'Reconciliation' accounts (FY2025 mandatory defense money) | 0.0 | 29.9 | 0.0 | 98.3 | Settlement S07/S08 restructure defense from FY2036; these balances spend out earlier |
| Discretionary defense (whole category) | 850.7 | 870.9 | 1100.0 | 9978.9 | Already the largest booked saving (S07, S08); listed for scale |
<!-- insights:candidates:end -->

The FY2025 mandatory appropriations behind the third and fourth rows (accounts with mandatory BA in FY2025 and none in FY2024, their projected outlays capped at the new authority; Homeland Security and Defense accounts whose mandatory BA at least doubled, by $0.5B or more, counting only the increase as new authority and only the account's spending beyond each year's own authority as the new money's outlays, so its baseline (CBP's user fees, for one) is netted out, such as ICE and CBP operations; and CBO's "Reconciliation" defense accounts. Mostly the 2025 reconciliation law; other agencies' doublings are left out because they mix in unrelated swings.):

<!-- insights:fy2025-mandatory:start -->
| Account (mandatory) | Agency | New FY2025 BA $B (increase over FY2024) | FY2026-35 outlays of the new money $B (CBO) | of which FY2029-35 |
| --- | ---: | ---: | ---: | ---: |
| Operations and Support, ICE | Department of Homeland Security | 74.1 | 74.1 | 37.8 |
| Procurement, Reconciliation | Department of Defense--Military  | 0.0 | 69.8 | 28.9 |
| Procurement, Construction, and Improvements, CBP | Department of Homeland Security | 56.7 | 51.8 | 41.2 |
| Operation and maintenance, Defense-wide | Department of Defense--Military  | 52.3 | 0.0 | 0.0 |
| Research, Development, Test, and Evaluation, Reconciliation | Department of Defense--Military  | 0.0 | 30.4 | 1.3 |
| Procurement, Construction, and Improvements, CG | Department of Homeland Security | 22.3 | 20.9 | 18.0 |
| Research, Development, Test and Evaluation, Defense-wide | Department of Defense--Military  | 18.7 | 0.1 | 0.0 |
| Shipbuilding and conversion, Navy | Department of Defense--Military  | 16.8 | 1.2 | 1.2 |
| Operation and Maintenance, Reconciliation | Department of Defense--Military  | 0.0 | 16.6 | 0.5 |
| Facilities and Equipment | Department of Transportation | 12.6 | 12.0 | 7.0 |
| Departmental Management and Operations | Department of Homeland Security | 10.0 | 10.0 | 0.9 |
| State Border Security Reinforcement Fund | Department of Homeland Security | 10.0 | 10.0 | 1.8 |
| Aircraft Procurement, Air Force | Department of Defense--Military  | 10.0 | 0.0 | 0.0 |
| Golden Dome for America Fund | Department of Defense--Military  | 8.2 | 0.0 | 0.0 |
| Operations and Support, CBP | Department of Homeland Security | 8.1 | 7.9 | 5.3 |
| Exploration | National Aeronautics and Space A | 7.4 | 7.4 | 2.2 |

- All such accounts: new FY2025 budget authority $393.7B; CBO's outlays from them FY2026-35 $353.3B (61 accounts), of which $160.4B (45%) falls in FY2029-35, after the plan starts. CBO's outlay timing is a projection; the obligation schedule is separately uncertain.
- Homeland Security's share: $192.5B of new FY2025 authority, $183.2B of FY2026-35 outlays ($108.3B in FY2029-35). Defense's: $153.6B and $131.2B ($36.6B in FY2029-35) (OMB records defense's FY2025 authority in the regular accounts; CBO projects its spend-out in separate 'Reconciliation' accounts, so the two columns do not pair row by row).
- The immigration courts (EOIR, discretionary and mandatory): FY2024 BA $0.8B, FY2025 $2.0B, FY2026 $0.9B; FY2026-35 outlays $10.9B.
- New FY2025 mandatory authority for Homeland Security per dollar of new FY2025 mandatory authority for the immigration courts: **160 to 1**.
<!-- insights:fy2025-mandatory:end -->

On the candidates:
- **Farm commodity payments** more than double in nominal terms from FY2026 to FY2036 under current law. They serve no outcome in `outcomes.md`; a bounded option would cap or means-test them and redirect part to the rural delivery the plan already uses (HLT-8, USDA Rural Development).
- **The FY2025 enforcement and defense balances.** CBO projects a large part of the Homeland Security money to be spent in FY2029–35 (the block above), so more remains after January 2029 than a front-loaded reading suggests. Outlays lag obligations, though: money obligated before 2029 can still be paid out later and is not available to rescind, and what is unobligated in mid-2029 is unknown (the immigration dossier says the same of the wall money). A candidate only for what remains unobligated.
- **Tax expenditures** are not in the ledger yet (R24.2 has receipts at category level only), so this note gives them no figures. The candidates worth pricing in item 7, beside the G11 mark-to-market option the board already holds, are the ones that favor the top of the distribution and serve no outcome: stepped-up basis at death, the preferential rate on carried interest, like-kind exchanges beyond settlement S10, and the pass-through deduction. Treasury's and JCT's tax expenditure tables would be the source (a suggested R24 addition below).
- **Interest** is the largest growth driver and is reduced only by lower deficits; every dollar of the candidates above saves interest on top, which the engine already computes.

## 7. What the explorer itself shows about the data

<!-- insights:breaks:start -->
- Before the crosswalk, accounts the explorer showed only from FY2026 (CBO, no OMB history), at least $50M: **212**, $330.3B of positive FY2026 outlays; accounts that stopped after FY2025 (OMB only): **342**, $488.1B of positive FY2025 outlays.
- The crosswalk (`models/data/budget/accounts/crosswalk.csv`, 194 rows for 168 OMB accounts: merge 7, same-main-account 109, same-title 51, split 27) joins history to projection where the two sources number a program differently. After it: **126** start in FY2026 ($39.9B) and **276** stop after FY2025 ($268.1B).
- What is left is listed in `crosswalk-unmatched.csv`, by kind: program accounts 42 stopping, 16 starting; receipt and pseudo-accounts 182 stopping, 90 starting; net interest 52 stopping, 20 starting. Receipt and interest lines are offsetting entries that net within their category; the program accounts are mostly real starts and stops (the 2025 law's new defense and homeland security accounts, loan program accounts that hold only reestimates, programs that ended).

| Still unjoined: largest program accounts (outlays, $B) | Account | Agency | Stops after FY2025 (FY2025) | Starts in FY2026 (FY2026) |
| --- | ---: | ---: | ---: | ---: |
| Research, Development, Test, and Evaluation, Reconciliatio | 097-0720:mandatory | Department of Defense--Military Pr |  | 11.8 |
| Operation and Maintenance, Reconciliation | 097-0710:mandatory | Department of Defense--Military Pr |  | 10.4 |
| Procurement, Reconciliation | 097-0715:mandatory | Department of Defense--Military Pr |  | 5.8 |
| Payments to the Unemployment Trust Fund | 016-0178:mandatory | Department of Labor | -4.6 |  |
| National Flood Insurance Reserve Fund | 070-5701:mandatory | Department of Homeland Security | 3.8 |  |
| Federal Family Education Loan Program Account | 091-0231:mandatory | Department of Education | 2.4 |  |
| FHA-Mutual Mortgage Insurance Program Account | 086-0183:mandatory | Department of Housing and Urban De | 1.5 |  |
| Military Personnel, Reconciliation | 097-0705:mandatory | Department of Defense--Military Pr |  | 1.5 |
| Rural Housing Insurance Fund Program Account | 012-2081:mandatory | Department of Agriculture | 1.4 |  |
| DOD operation & maintenance | 097-8004:discretionary | Department of Defense--Military Pr |  | 1.2 |
| Undistributed DoD Reductions | 097-9900:discretionary | Department of Defense--Military Pr |  | -1.1 |
| Water Infrastructure Finance and Innovation Program Accoun | 068-0254:mandatory | Environmental Protection Agency | 1.1 |  |
| Limitation on Administrative Expenses | 028-8704:discretionary | Social Security Administration | -0.8 |  |
| Business Loans Program Account | 073-1154:mandatory | Small Business Administration | 0.8 |  |
<!-- insights:breaks:end -->

**The data caveat, after the crosswalk (R24.3b).** An account's line now runs unbroken from FY2010 to FY2036 where OMB's history and CBO's projection number the same program differently: small independent agencies that OMB files under Treasury code 095 (AmeriCorps, the CFTC, the regional commissions) or under an older code (the NLRB, IMLS, the endowments, the TVA); receipt lines the two sources key differently; VA's compensation and pensions, which OMB reports as two accounts and CBO as one; the defense working capital funds; and NIH, which OMB reports as one account and CBO by institute. NIH's history is split over the institutes by each one's share of CBO's FY2026 outlays, so **NIH's total is exact in every year but an institute's line before FY2026 is an estimate of its mix**; read institute trends before FY2026 at the NIH level (the `PRG-NIH` group). The rows, shares and sources are in `models/data/budget/accounts/crosswalk.csv`; the build tests that every share set adds to 1 and that totals by year and category are unchanged. What is left unjoined is listed, not guessed, in `crosswalk-unmatched.csv`: mostly receipt and interest entries that net within their category (the largest are OMB's accounts for interest paid to trust funds, other federal accounts and credit financing accounts, about $245B in FY2025, which CBO's file carries in other interest lines), and real starts and stops (the 2025 law's new defense and homeland security accounts, loan program accounts that carry only reestimates, the Affordable Connectivity Fund). The count before the crosswalk differs by two from this note's earlier figure (342 against 340) because the count now includes accounts with budget authority but no outlays in one source.

## Questions for Espen

All five are answered: (1) restore the six programs to FY2024 real levels (`DEC-2026-12-01-18`, booked in #562); (2) OUT-05's disaster and flood half gets its own lines (`-19`); (3) both new outcome areas, for the outcomes refresh (`-20`); (4) price every item 7 candidate beside G11 (`-21`); (5) TANF is kept and refocused (`DEC-2026-12-02-01`). The questions as asked:

Each is bounded; none blocks R24.3.

1. **Programs with no row.** For WIC, LIHEAP, Head Start, TANF, the child care entitlement and the Social Services Block Grant, should the plan state a stance: (A) leave at CBO's baseline, (B) restore to FY2024 real levels, (C) hold at a FY2024 share of GDP, or (D) fold into FAM-1/FAM-2? (D) is already implied for the child care pieces.
2. **"Prepared country."** Should OUT-05's disaster and flood half get its own program line (FEMA, the Corps, LIHEAP), or stay outside the plan as appropriations at baseline?
3. **New outcomes for item 8.** Should the outcomes refresh add one for science and public health (NIH, NSF, CDC) and one for the United States' role abroad (diplomacy, development), or leave both outside the plan?
4. **Item 7 candidates to price first.** Of farm commodity payments, the remaining FY2025 enforcement balances and the tax expenditures named in section 6, which should the item 7 work price beside G11?
5. **TANF and the child benefit.** When FAM-1 starts, should TANF's block grant be kept as a flexible state fund, cut back, or redirected?

## Suggested additions to the plan's programmatic schema

- **An `outcome_id` column** on `policy-accounts.csv`, so every allocated plan row names the outcomes it serves. `groups.csv` has one since R24.3b, and the explorer filters its groups by outcome.
- **An "existing program stance" row type** in the plan: for each outcome-bearing program the plan does not replace, one of keep-at-baseline, restore-to-a-year, hold-a-GDP-share, fold-in or redirect, with its cost computed from the ledger. It makes the absent rows (section 5) explicit, and an absent cost is not zero.
- **Program groups** for the footprints and every program named above: done in R24.3b (WIC, LIHEAP, Head Start, TANF, the Social Services Block Grant, CDC, NIH, NSF, FEMA's DRF, the Corps, public broadcasting, the Universal Service Fund, EOIR, and the nine footprints).
- **A tax expenditure layer** beside receipts (Treasury's and JCT's tables), flagged as revenue forgone against a benchmark and never added to totals, so item 7 can price the tax candidates.
- **An account crosswalk**: done in R24.3b (section 7). Next: NIH's institute shares by year from NIH's own appropriations history by institute, in place of the FY2026 mix, and the Medicare trust funds' receipt history joined line by line to CBO's receipt lines (the `PRG-MEDICARE` group carries it whole meanwhile).
