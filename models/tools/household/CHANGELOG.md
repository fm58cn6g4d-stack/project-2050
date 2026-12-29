# Household model: changelog

Role: the version history of `MOD-household`, newest first, one entry per version under the rule in `models/schema/README.md` ("Versions"). Each entry says how far the headline results moved. Status: current.

## 0.34.0 (2026-12-29)

Line workers limit the grid, and training starts sooner (MOD-energy 0.8.0): the row CES follows the rebooked C3A ($29B to $19B over FY2030-39); PH3 and E1h follow the rebooked CLI-1; CLI11 follows the coal closing years; the FY2029 apprentices (LAB-8) are an FY2029 line, outside the window. No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,917 (was +$14,913), Q2 +$12,761 (was +$12,755), Q3 +$10,535 (was +$10,527), Q4 +$4,423 (was +$4,413). B3 6.7% (was 6.7%); F2's thinnest gain +$257 (was +$253).

## 0.33.0 (2026-12-29)

More clean power gets built (MOD-energy 0.7.0): the row CES follows the rebooked C3A ($62B to $29B over FY2030-39); PH3 and E1h follow the rebooked CLI-1; CLI11 follows the coal closing years. No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,913 (was +$14,897), Q2 +$12,755 (+$12,733), Q3 +$10,527 (+$10,496), Q4 +$4,413 (+$4,375). B3 6.7% (was 6.8%); F2's thinnest gain +$253 (was +$244).

## 0.32.0 (2026-12-29)

Solar pays for the batteries built with it (MOD-energy 0.6.0): the row CES follows the rebooked C3A ($42B to $62B over FY2030-39); PH3 and E1h follow the rebooked CLI-1; CLI11 follows the coal closing years. No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,897 (was +$14,909), Q2 +$12,733 (+$12,750), Q3 +$10,496 (+$10,521), Q4 +$4,375 (+$4,406). B3 6.8% (was 6.7%); F2's thinnest gain +$244 (unchanged).

## 0.31.0 (2026-12-28)

The worker guarantee on the coal closing years of MOD-energy 0.5.0 and memo 11 (`DEC-2026-12-28-03`): the row CLI11, with its 2029 closures, $12.8B over FY2030-39 (was $15.1B). No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,909 (was +$14,910), Q2 +$12,750 (+$12,752), Q3 +$10,521 (+$10,523), Q4 +$4,406 (+$4,408). B3 6.7% (unchanged); F2's thinnest gain +$244 (+$247).

## 0.30.0 (2026-12-25)

The energy model's owners' decisions (MOD-energy 0.5.0): the row CES follows the rebooked C3A ($15B to $42B over FY2030-39), PH3 and E1h follow the rebooked CLI-1. No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,910 (was +$14,921), Q2 +$12,752 (+$12,768), Q3 +$10,523 (+$10,544), Q4 +$4,408 (+$4,433). B3 6.7% (unchanged).

## 0.29.0 (2026-12-24)

Option C (Espen, December 24, 2026; MOD-energy 0.4.0, BAAJA in every case, the clean standard on sales): the row CES follows the rebooked C3A ($167B to $15B over FY2030-39), PH3 the smaller FY2038-39 hold, and E1h, the households' 30% of CLI-1, the ledger's rebooked CLI-1 (+$128B, BAAJA's added credits). Code: `d3.py` reads E1h's legacy amount from `climate-adoption.json` (`legacy_gf_tn`) instead of a fixed $0.90T, and spreads it by year on CLI-1's own `fiscal-years.csv` row, the budget model's shape with the re-estimate year by year (it was flat; Codex's P2 on #784), so its year path keeps summing to the row and follows the booking.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,921 (was +$14,852), Q2 +$12,768 (+$12,668), Q3 +$10,544 (+$10,406), Q4 +$4,433 (+$4,265), Q5 −$70,415 (−$70,614). B3 6.7% (was 7.0%); F2's thinnest gain +$258 (+$240).

## 0.28.0 (2026-12-23)

The energy model's two fixes (MOD-energy 0.3.0): the row CES, the clean standard's capped payments passed to electricity users, follows the rebooked C3A ($157B to $167B over FY2030-39), and the ledger snapshot follows the rebooked lines. No code or interface change.
- **Results:** Q-G over FY2030-39, a household a year: Q1 +$14,852 (was +$14,855), Q2 +$12,668 (+$12,673), Q3 +$10,406 (+$10,413), Q4 +$4,265 (+$4,273), Q5 −$70,614 (−$70,604). A2, B3 and F2 do not change as shown.

## 0.27.0 (2026-12-23)

Fix: the typical families' SNAP standard deduction is read by household size (`families.py`, `snap`). Households of 4, 5 and 6 or more got the 2-, 3- and 4-person amounts. No ledger, input or interface change; no booked figure reads this calculator.
- **Results:** one typical-family figure moves: the married couple with two children at 75% of poverty loses 31.7 cents per added dollar (was 31.6) in the current-law, marketplace and plan columns. The 65-cent ceiling check, D3, poverty and every distribution figure are unchanged.

## 0.26.0 (2026-12-22)

The December 22 climate answers (`climate_r1_booking.py`): two new E rows in Q-G, CLI5H1 (the bill credit's first winter, on the low-income energy key) and CLI1HC (25C for tax year 2029, on the household clean-credit key), and CLI11 carries the guarantee's 2029 cohort (CLI-11R1). CLI-1R1 and CLI-5HA are public, with no household key. No code or interface change.
- **Results:** see the regenerated `results.md`; the household tests (A2, B3, F2) are reported in the PR's cost line.

## 0.25.0 (2026-12-21)

The consultation staff (`DEC-2026-12-21-04`): the snapshot ledger carries XP-ESA-CONSULT and XP-NMFS-PERMIT (ESA consultation and NOAA Fisheries' permitting staff). They are public goods with no household key, so no household line moves. No code or interface change.
- **Results:** the plan-wide gap's middle reading is $7.58T (was $7.57T), $3.01T after the accepted items ($3.00T); B3, F2 and A2 unchanged.

## 0.24.0 (2026-12-21)

The Corps' expansion, option C (`DEC-2026-12-20-02`): the snapshot ledger carries XP-CORPS-REG and XP-CORPS-BLD (more permit staff and civil works construction). They are public goods with no household key, so no household line moves. No code or interface change.
- **Results:** the plan-wide gap's middle reading is $7.57T (was $7.54T), $3.00T after the accepted items ($2.97T); B3, F2 and A2 unchanged.

## 0.23.0 (2026-12-20)

The program stances' restores (`DEC-2026-12-19-01`, `-03`): the snapshot ledger carries RST-NIH, RST-NSF and RST-CORPS (NIH, NSF and the Corps of Engineers' civil works at FY2024 real funding). They are public goods with no household key, so no household line moves. No code or interface change.
- **Results:** the plan-wide gap's middle reading is $7.54T (was $7.48T), $2.97T after the accepted items ($2.91T); B3, F2 and A2 unchanged.

## 0.22.0 (2026-12-19)

Booking 3, the HS3-G6 joint re-estimate with G6's option D and its pay-fors (`DEC-2026-12-17-04`, `DEC-2026-12-18-01`, `-02`): the snapshot ledger follows the booked plan (G6, G6D and HS3L; C35 at a 50% rate; the surtax's third point at 1.25), and D3 puts G6 and G6D's heirs' share on the capital key (0.275, with the home cap portable as the review of #730 found it should be) with the spouse's deferral as their year shape. No code or interface change.
- **Results:** the reconciled Q4 is +$4,269 (was +$4,324). B3 10.46% at worst (FY2039), 7.0% on average; F2's thinnest is Q4 in FY2030 at +$202; A2 81.7% (unchanged).

## 0.21.0 (2026-12-17)

The December 17 bookings (#723; `DEC-2026-12-17-01`, `-03`): the snapshot ledger follows the booked plan, with EDU-10.03 as a fixed $300M a year from FY2031 and the fuel-tax steps on January 1 (MR1 and MR2 smaller). No code or interface change.
- **Results:** D3 (Q-G, FY2030-39 average, model keys) Q1 +$14,841 (was +$14,836), Q2 +$12,677 (+$12,668), Q3 +$10,430 (+$10,419), Q4 +$4,324 (+$4,310). F2's thinnest is Q4 in FY2030 at +$240 (+$237); B3 7.0% (unchanged), by year about a tenth lower from FY2036. A results change, so a minor version.

## 0.20.0 (2026-12-15)

The education booking (stage I step I-4; `dossiers/agenda/education/6-cost.md` part 8): the snapshot ledger follows the booked plan (EDU-8 at $1.7B a year; the new rows EDU-5.02, 5.04, 5.06, EDU-6, EDU-10.03 and the revenue row EDU-5.05; LAB-9's award at the $9,500 Pell maximum), and D3's EDUB row (the education fund's benefits beyond the chosen rows, scenario Q-H7) carries the fund's larger outlays (IDEA's share on a GDP-grown base, Title I held harmless, the staff line): $0.1963T, was $0.0494T. No code changed besides the version.
- **Results:** D3 (Q-G, FY2030-39 average, model keys) Q1 +$14,836 (was +$14,714), Q2 +$12,668 (+$12,536), Q3 +$10,419 (+$10,307), Q4 +$4,310 (+$4,224), Q5 −$71,741 (−$71,797). Every fifth below the top stays ahead. A results change, so a minor version.

## 0.19.0 (2026-12-11)

The plan's provision parameters as named parameters (scenario app round 3, step 7, part 1; `dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`, part 3): FAM-1's child benefit amounts ($300 and $360 a month), phase-out lines ($150,000/$112,500 and $400,000/$300,000), rate (5%) and floor ($166.67 a month); INC-1.01's childless credit rate (15.3%), phase-in end and phase-out starts and lowest age; INC-1's upper tier (`INC1_UPPER`); and C20's surtax rate and lines move out of the functions in `rules.py` into a new input, `plan-parameters.csv` (a reform's values, so not in `parameters.csv`, whose `policy` rows are current law). Each of `afa_child_benefit`, `surtax_100k`, `childless_eitc_2021` and `inc1_childless_eitc` takes the numbers as `P`, the plan's when left out, so a scenario can run the rule at other values (the scenario app's `household_runs.py`). A new input and parameter interface that leaves every result unchanged, so a minor version.
- **Results:** no figure moved. Every rule gives the same number, to the bit and of the same type, on every 2025 and 2029 tax unit and on law years 2026-2036 (1.4 million rule evaluations against the old `rules.py`), and `run.py`'s `results.json` and `results.md` are byte for byte the same outside the header's hashes (the new input and the code).

## 0.18.1 (2026-12-09)

Speed only (the run-all speed-up): `provisions.weighted_group_sums` takes a key's quintile, top 1% and total sums in one pass over the households instead of seven, for `micro_shares` and the CBO-convention check's `_net_q`; each sum still adds the same products in the same order, so every figure is identical to the bit. Back to back on a quiet machine, `run.py` takes 23 seconds instead of 31 and the test suite 34 instead of 49.
- **Results:** no figure moved; only the code hashes in the results header changed (a patch version).

## 0.18.0 (2026-12-08)

The B3 guard (R07-R17 stage 2, batch 10; `DEC-2026-12-06-13`, shaped and sized by `DEC-2026-12-08-05`, option B): INC-1's upper tier as a new rule, `rules.inc1_upper_tier`, with its parameters in `rules.INC1_UPPER`. A refundable credit for working-age units (no head or spouse 65 or older) with no qualifying child, from tax year 2034: 5.09% of each worker's pay between $70,000 and $100,000 (at most about $1,527 a worker), phased out over $100,000-130,000 of AGI ($200,000-260,000 joint), in 2026 dollars indexed as the earned income credit's amounts are. A separate tier beside INC-1.01's phase-in. Sized so that B3 reads 10.5% or under in every year FY2030-39 (`DEC-2026-12-08-02`; memo `R07-R17-stage2-b10-b3-guard`). New key `inc1_upper` (`keys.csv`, measured on the rule) and D3 row INC1U (from FY2034); `models/bookings/b3_guard_booking.py` derives the row and the budget line INC-1U from the rule. A new rule, key and row, so a minor version. (Its first commit booked the tier at a rate of 0, `-06-13`'s shape; no figure moved then.)
- **Results:** on #658's branch (batches 4-11 with main), against 0.17.0: D3 (Q-G, FY2030-39 average, model keys) Q1 +$14,714 (was +$15,348), Q2 +$12,536 (+$13,235), Q3 +$10,307 (+$10,867), Q4 +$4,224 (+$4,470), Q5 −$71,797 (−$67,990). Every fifth below the top stays ahead; the snapshot ledger follows batches 5-9 (the decided items, P4's top-end measures and trims), and the tier itself moves Q2-Q5 (on the stack before main: Q4 +$3,670 → +$3,962, Q3 +$9,895 → +$9,939). B3 7.0% on the decade average (9.1% before the tier), 10.5% or under in every year FY2030-39; F2's thinnest +$181. A results change, so a minor version.

## 0.17.0 (2026-12-08)

The states' payment at 90% (R07-R17 stage 2, batch 4; `DEC-2026-12-04-09`, `-12`): the snapshot ledger follows the booked plan, and D3's LTCs row (the state relief returned, on state income taxes paid) is the states' long-term care payment at 90% less the holdout states' part (S22), which is not returned.
- **Results:** D3 (Q-G, FY2030-39 average) rises slightly in every fifth below the top, because less state relief is returned: Q1 +$15,348 (was +$15,346), Q2 +$13,235 (+$13,219), Q3 +$10,867 (+$10,821), Q4 +$4,470 (+$4,371); B3 8.6% (was 8.8%). A results change, so a minor version.

## 0.16.0 (2026-12-08)

The child care and long-term care delays (R07-R17 stage 2, batch 3b; `DEC-2026-12-04-15`, `-16`, `-50`): the snapshot ledger and the phase-in shapes follow the care path's new dates. FAM-2's places grow to every child under 3 in 2037-38 (F2's shape), HLT-4's bridge runs a year longer (H4) and HLT-9 starts in 2036 (H9); the E standard's rows follow (LTCs, the states' long-term care payment from 2036, and HLT10, the floor in the plan's rates). No code, key or interface change.
- **Results:** D3 (Q-G, FY2030-39 average) falls in every fifth below the top, because child care and long-term care reach households later: Q1 +$15,346 (was +$15,873), Q2 +$13,219 (+$13,743), Q3 +$10,821 (+$11,187), Q4 +$4,371 (+$4,546); B3 8.8% (was 8.9%). A results change, so a minor version.

## 0.15.0 (2026-12-07)

Settlement item S20, the VAT's price step on indexed benefits (C5), on its recipients' keys (Codex on #649): D3 already counts the VAT gross on consumption (VATg), so the benefits that rise with its prices are counted beside it, as `take_home_vat.py`'s reading (a) does. Four new Q-G rows from FY2035, $488.2B over FY2030-39 on S20's account shares (`settlement_booking.VATP_D3`): VATPs (Social Security, and federal and military retirement and veterans' compensation as a proxy, on `ss_benefit`), VATPi (`ssi`), VATPn (`snap`) and VATPc (the EITC and the child credit, on `ctc`). No code or key change in the model.
- **Results:** D3 (Q-G, FY2030-39 average) rises in every fifth below the top: Q1 +$15,873 (was +$15,534), Q2 +$13,743 (+$13,290), Q3 +$11,187 (+$10,819), Q4 +$4,546 (+$4,284). B3 and F2 unchanged (the step starts in FY2035). A results change, so a minor version.

## 0.14.0 (2026-12-06)

The estimation-bias audit's C7 (R07-R17 stage 2, batch 3): the snapshot ledger follows FAM-1, the child benefit at the outside score ($1.65T over FY2030-39, was $1.85T) with the ended credit for other dependents. C3, C4 and C5 start after the window or are settlement items, so they move no D3 row. No code, key or interface change.
- **Results:** D3 (Q-G, FY2030-39 average) falls a little in every fifth below the top: Q1 +$15,534 (was +$15,858), Q2 +$13,290 (+$13,531), Q3 +$10,819 (+$11,029), Q4 +$4,284 (+$4,397). B3 8.9% (was 9.0%). A results change, so a minor version.

## 0.13.0 (2026-12-06)

M1 A, the official scorers' method (`DEC-2026-12-05-15`; R07-R17 stage 2, batch 2): the snapshot ledger follows the budget model's G1 (the corporate rate, $1.65T to $1.02T over FY2030-39, JCT's score on CBO's current-law corporate base) and G5 (the buyback half at JCT's score, $0.40T to $0.27T). No code, key or interface change.
- **Results:** households carry less corporate tax, so D3 (Q-G, FY2030-39 average) rises in every fifth: Q1 +$15,858 (was +$15,827), Q2 +$13,531 (+$13,447), Q3 +$11,029 (+$10,861), Q4 +$4,397 (+$4,089), Q5 −$68,653 (−$70,648). A results change, so a minor version.

## 0.12.0 (2026-12-03)

Queued bookings (`DEC-2026-12-01-18`, `-27`, `-28`; `DEC-2026-12-02-03`, `-04`): the snapshot ledger gains the four restoration rows (RST-HS, RST-LIHEAP, RST-TANF, RST-SSBG), which D3 lists but does not distribute (`household_reconciliation.py`), and follows the budget model's 0.16.0 amounts. No code, key or interface change.
- **Results:** the D3 headlines don't move (F2's thinnest year stays Q4 in FY2030 at +$133). The snapshot ledger's gap block follows the restorations: `gap_mid` 7.91 (was 7.85) and `gap_after_accepted` 3.40 (was 3.34), $T over FY2030-39. A results change, so a minor version (0.11.1 was recorded first and is superseded).

## 0.11.0 (2026-12-02)

Model sync after A3 (`DEC-2026-12-02-05`): the D3 report's by-year text said leave contributions start in 2030 and that starting the carbon fee and leave contributions in 2031 was undecided. It now says both start in January 2031, as booked in 0.10.0. The snapshot ledger follows the budget model's 0.15.0 rebooking (CLI-1, CLI-5, CLI-9, CLI-2O and CXP move by $0.1B or less over ten years), and the household PH3 row (CLI-1's FY2038-39 hold) is rewritten from it ($14.1B, was $14.2B). No code path or interface change.
- **Results:** the headlines don't move. D3 (Q-G, FY2030-39 average) stays +$15,827 / +$13,447 / +$10,861 / +$4,089 / −$70,648 (Q1-Q5); F2's thinnest year stays Q4 in FY2030 at +$133. A few legacy-key cells move by $1 (scenario Q's Q4 −$42, was −$41).

## 0.10.1 (2026-12-02)

A3's FY2030 fix (`DEC-2026-12-02-06`): the general fund pays CLI-5's FY2030 transition help, sized to need, in FY2030 itself. CLI-5 is a general-fund program the household model does not allocate, so only the version header changes; no code, input or interface change.
- **Results:** no figure moved. D3 (Q-G, FY2030-39 average) stays +$15,827 / +$13,447 / +$10,861 / +$4,089 / −$70,648 (Q1-Q5); F2's thinnest year stays Q4 in FY2030 at +$133.

## 0.10.0 (2026-12-02)

A3, F2's levers booked (`DEC-2026-12-02-05`): the carbon fee and paid-leave contributions start in January 2031; no interface change.
- **Inputs:** `incidence-phase-in.csv` C1 has no FY2030 receipts; the E standard's leave rows (LVc, LVb) follow the booked leave path; the snapshot ledger follows CLI-2, CLI-2O, C1P, CB1 and CXP. The climate account's fee-linked flows (C1P, CB1, the dividend) are zero in FY2030.
- **Results:** D3 (Q-G, FY2030-39 average): Q1 +$15,827 (was +$15,836), Q2 +$13,447 (+$13,445), Q3 +$10,861 (+$10,848), Q4 +$4,089 (+$4,064), Q5 −$70,648 (−$70,690). F2 is met: Q4 in FY2030 +$133 (was −$570).

## 0.9.0 (2026-12-01)

The minimum wage's estimate, corrected after Codex's second review of #554 (`DEC-2026-12-01-13`); no interface change.
- **Code:** `min_wage_household.py` takes each worker's raise in each calendar year before blending to fiscal years (blending the floors first missed workers between the old and new floor), and reads the health contribution's 2026-dollar poverty lines against AGI in 2026 dollars. The 75/25 split of who pays is stated as a working assumption leaning toward prices.
- **Inputs:** the MW and MWc rows, their profiles and the `min_wage` key, rewritten by `household_reconciliation.py --write-d3`.
- **Results:** the gross raise in FY2030 is $4.1B (was $1.5B); FY2030-39 kept $423B (was $418B). Q-G's D3 moves from +$15,832 / +$13,442 / +$10,848 / +$4,066 / −$70,682 to +$15,836 / +$13,445 / +$10,848 / +$4,064 / −$70,690 (Q1-Q5). No poverty or tax-rate figure moved.

## 0.8.0 (2026-12-01)

Espen's December 1 answers to the household goal options (`DEC-2026-12-01-05` to `-14`), booked in one tier-3 PR. Data, inputs and one rule change; no interface change.
- **Data:** the extract (`extract.py`, `models/data/household/units.csv.gz`) gains, per tax unit, the head's and spouse's usual weekly hours and weeks worked (HRSWK, WKSWORK), for the minimum wage's imputed hourly pay, and who is on Medicaid or CHIP now by likely route (children, separate CHIP, adults with a disability, parents and caregivers, women 19-44, other adults, 65+) with members uninsured now, for the take-home note's breakdown of the 200-250% group. Every earlier column is byte-identical.
- **Inputs:** scenario Q-G gains D3's exemption (HXMg, key `health_floor`) and the narrow C2 credit (H7cm, key `health_credit_medicare`), written by `settlement_booking.py --write`; every booked household line R04 had added outside D3, now as Q-G rows under the E standard (SSF, LVc, LVb, HOU2, HOU2c, LTCs on the new key `state_tax`, PH3, IRSa, AI4a, CES, MR3, LKE, CROP, FEES, LAB10, HLT10, NSC10, CLI11), each on its booked profile; and the minimum wage (MW on the new key `min_wage`, MWc), written by `household_reconciliation.py --write-d3`.
- **Code:** `d3.py` pays the Climate Dividend on the climate account's annual shape scaled to the row's own amount, the decided CLI-2 ($0.97T over FY2030-39), not the legacy $1.53T (`DEC-2026-12-01-14`).
- **Results:** Q-G's D3 (model keys, FY2030-39 average) moves from +$14,809 / +$12,640 / +$10,750 / +$4,701 / −$68,225 to +$15,832 / +$13,442 / +$10,848 / +$4,066 / −$70,682 (Q1-Q5). Every fifth below the top stays ahead. Q-G's revenue-mix test reads 60%: the household-only cost rows (SSF, LVc, MR3, FEES, CROP, MWc) are left out of it (`d3.py` `NOT_GF`). No poverty or tax-rate figure moved.

## 0.7.0 (2026-12-01)

The ledger snapshot (`snapshot/ledger.json`) follows R22's tier-3 booking (`DEC-2026-12-01-01` to `-04`): the child benefit's 2029 start under memo 8 A as a new general-fund row, FAM-1E ($0.0135T over FY2030-39: January 2029's undisplaced old credit and the delivery lines' carryover; its FY2029 cash, $201.4B, is outside the D3 window); the decided taxes' first-year timing under G31 option 2+ as the base-revenue row G31P (−$0.0819T, FY2030 only); and the FY2029 appropriations placeholder APP-29 ($0.0126T in FY2030-32). D3 row F1 now sums FAM-1 and FAM-1E on FAM-1's key. The education contribution's January steps (G31.2 B) lower the EDUP and EDUPg rows (`incidence-rows.csv`: 1.462 to 1.4155 and 1.9692 to 1.9066, as case mixed books them). No code or interface change.
- **Results:** Q-G's D3 (model keys, FY2030-39 average) moves from +$14,789 / +$12,613 / +$10,710 / +$4,645 / −$68,339 to +$14,809 / +$12,640 / +$10,750 / +$4,701 / −$68,225 (Q1-Q5). Every fifth below the top stays ahead. No poverty, tax-rate or take-home figure moved. These are decade averages, not per-year household cash amounts.

## 0.6.0 (2026-11-30)

The ledger snapshot (`snapshot/ledger.json`) follows R22's booking of the passage-effective health relief from R1's February 2029 passage (`DEC-2026-11-28-03`) as a new general-fund row, HLT-1E (`DEC-2026-11-30-01`): $0.118T over FY2030-39 above HLT-1's unchanged $0.086T (its FY2029 cash, $75.5B, is outside the D3 window). D3 row H1 now sums HLT-1 and HLT-1E on HLT-1's key. No code or interface change.
- **Results:** Q-G's D3 (model keys, FY2030-39 average) moves from +$14,626 / +$12,501 / +$10,641 / +$4,609 / −$68,360 to +$14,789 / +$12,613 / +$10,710 / +$4,645 / −$68,339 (Q1-Q5); every scenario's lower fifths gain about $40-160 a year on the decade average. No poverty, tax-rate or take-home figure moved. This is the decade-average allocation of a two-year benefit, not a per-year household cash amount.

## 0.5.0 (2026-11-29)

Give the decided SS-1 donut closure its own measured incidence key, `ss_above_cap`, instead of Medicare's `above250k_wages`. Both allocation routes use the measured 2029 CPS base: head/spouse earnings above each person's indexed Social Security maximum, including 92.35% of positive self-employment earnings. CPS top coding and omitted dependent earnings limit the estimate; Medicare rows and their old key remain unchanged.
- **Results:** Q-G's D3 (model keys, FY2030–39 average) changes from +$14,626 / +$12,501 / +$10,641 / +$4,435 / −$67,982 to +$14,626 / +$12,501 / +$10,641 / +$4,609 / −$68,360. All four lower fifths remain ahead. This is net resources per household, not a claim that wages rise by these amounts. The SS key assigns approximately 0% / 0% / 0.003% / 0.595% / 99.402% of its base to the fifths; the top-1% estimate is 50.783%, subject to CPS limitations. Other changes flow from this explicit new key and the saved SS receipts; no income-tax rule or Medicare allocation changes.

## 0.4.0 (2026-11-28)

Stage G step 12 books G24 B's decided sources (`DEC-2026-11-28-01`) in scenario Q-G. Inputs and one rule in the revenue-mix test change; no interface change.
- **Inputs:** four new D3 rows in Q-G (`OUTg`, `DEDg`, `VATg`, `VATRg`, written by `models/bookings/settlement_booking.py --write`), each on its own FY2030-39 profile, and a new key `vat_rebate` (the measured adults key times the share of each fifth's adults who keep the rebate under G30; `keys.csv` takes it as a legacy key).
- **Code:** `d3.py`'s revenue-mix test counts the VAT row at its general-fund yield, net of the 25% income and payroll offset (`NET_SHARE`), as the financing screens' `packages.revenue_mix` does; the row itself is gross, what households bear.
- **Results:** Q-G's D3 (model keys, FY2030-39 average) moves from +$14,782 / +$12,855 / +$11,281 / +$5,525 / −$65,283 (Q1-Q5) to +$14,626 / +$12,501 / +$10,641 / +$4,435 / −$67,982; every quintile below the top stays ahead. Its revenue-mix test moves from 65% to 61% (the rule asks more than half). No other scenario, poverty, tax-rate or take-home figure moved.

## 0.3.0 (2026-11-25)

The ledger snapshot (`snapshot/ledger.json`) updated for stage G step 11's rebooking of IMM-1 (I1 A, `DEC-2026-11-25-27`: the status line on CBO's on-budget figure for H.R. 6, the ledger midpoint from $0.169T to $0.179T). No code or interface change.
- Results: the ledger's gap figures in `results.json` move by $0.01T (`gap_mid` 7.66 to 7.67, `gap_after_accepted` 3.15 to 3.16). No household, poverty, take-home or D3 figure moved.

## 0.2.0 (2026-11-25)

Step H3 of stage H: the model brought to the toolkit standard.

- **Interface:** `results.json` and `results.md` carry the toolkit's results header (model ID, version, status, commit, the hashes of every code and input file, units, price basis, year type, baseline vintage, scoring convention, scenarios, uncertainty, and the "not an official score or a benefit determination" line), stamped by `models/runlog.py`. `run.py` takes `--ledger` as an option (it was required), starts from `snapshot/ledger.json` when `build/ledger.json` is absent, and has `--record` and `--update-snapshot`. A minor version because the results file's shape changed (before 1.0.0, a results or interface change takes a minor version).
- **New:** `parameters.csv`, the model's current-law inputs (income tax, credits, payroll tax, SNAP, the poverty guideline), the SNAP work-rule calibration's inputs and the CBO-convention check's working values, on `models/schema/parameters.py`; `params.py`, `snap2025.py` and `conventions.py` read them (the 2025 law dictionary built from the file equals the old literal, checked). The card's evidence table is generated from it.
- **New:** `snapshot/ledger.json`; `fetch_cps.py` (downloads the CPS archive and checks its SHA-256); a validation table written by the test code (23 benchmarks, 9 pass and 14 miss, most of the misses the TPC denominator gap); a known-issues list; this changelog.
- **Changed (data boundary):** `intervals.py` no longer imports `health_cost_review.py` or `health_financing.py`: it reads their per-unit take-home results from `take-home-flags.csv.gz` (`take-home-flags.md`). Rerun on the Census archive, it gives the committed `intervals.json`'s `take_home` block exactly. `intervals.json` itself is not refreshed (its D3 block predates the settlement; Known issues).
- **Seeds:** none to fix. Nothing in the model draws random numbers (the intervals are successive difference replication); a test checks that no module imports `random`.
- **Results:** no figure moved. Every key outside `header` in `results.json` is identical to 0.1.0's (checked, and `results.md` differs from it in its header block only). The model code hashes changed (`params.py`, `snap2025.py`, `conventions.py`, `run.py`, `provisions.py`, `intervals.py`), and the inputs list now names `parameters.csv`, `take-home-flags.csv.gz` and the ledger snapshot.

## 0.1.0 (2026-11-24)

- The model as it stood at the financing settlement (#480), versioned retroactively in step H3 (it had no version and no results header). It is maintenance step M3's work (parts 1 and 2: the 2029 baseline, the provision interface, the D3 report, the secure floor's INC-1 to INC-5, the typical families, the 65-cent ceiling check, the replicate-weight intervals and the CBO-convention check) plus the stage G changes to its keys, rules and D3 scenarios (Q-H7 on 2026-11-20 and Q-G on 2026-11-24).
- The run-log rows from `RUN-household-2026-11-18-a` to `RUN-household-2026-11-24-a` in `models/runs.csv` are runs at the commits that changed `results.json`, back-filled and labeled 0.1.0 although the keys, rules and D3 scenarios changed between them: one version for the whole span, because the project did not number versions then. The hand-written runs a to g of 2026-11-13 and 2026-11-16 are in the card.
