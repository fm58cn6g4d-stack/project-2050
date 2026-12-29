# Federal budget model: changelog

Role: the version history of `MOD-budget` (`models/schema/README.md`, "Versions"), newest first. Status: current.

## 0.42.0 (2026-12-29)

Line workers limit the grid, and training starts sooner (MOD-energy 0.8.0; `DEC-2026-12-29-08` to `-10`). CLI-1's window is $10.4B higher, and its tail follows; C3A, the standard's payments, are $19.4B over FY2030-39 (was $28.9B) and none from FY2036, with its offset CXA; CLI-1R1 is $6.7B (was $6.9B), $0.6B in FY2040 and $2.1B over FY2041-47. LAB-8L is $2.4B over FY2029-35 (was $1.55B). LAB-8 has a first intake in FY2029 ($1.0B over FY2029-32), and the ledger keeps it to $0.1B. No interface change.
- **Results:** the plan's FY2056 debt 102.628% of GDP (was 102.562%), FY2040 112.959% (112.921%), FY2050 106.425% (106.362%); the FY2040 deficit +4.7B, to $2,078.2B.

## 0.41.0 (2026-12-29)

More clean power gets built (MOD-energy 0.7.0: factories grow with orders, and solar takes up what wind can't meet). CLI-1's window $45.8B higher and its tail $48.4B in FY2040 (was $42.5B); C3A, the standard's payments, $28.9B over FY2030-39 (was $62.2B) and none from FY2036, with its offset CXA; PH-3's hold $34.0B (was $28.8B); CLI-1R1 $6.9B (was $12.0B), $0.4B in FY2040 and $1.3B over FY2041-47; CLI-4R $1.0B (was $2.0B); CLI-11 moves by less than $0.1B. No code or interface change.
- **Results:** the plan's FY2056 debt 102.562% of GDP (was 102.379%), FY2040 112.921% (112.779%), FY2050 106.362% (106.183%); the FY2040 deficit +$5.7B, to $2,073.5B.

## 0.40.0 (2026-12-29)

Solar pays for the batteries built with it (MOD-energy 0.6.0). C3A, the standard's payments, $62.2B over FY2030-39 (was $42.3B) and none from FY2038, with its offset CXA; CLI-1's window $42.5B lower and its tail $42.5B in FY2040 (was $39.2B); PH-3's hold $28.8B (was $18.9B); CLI-1R1 $12.0B (was $8.1B), $3.4B in FY2040 and $9.8B over FY2041-47; CLI-4R and CLI-11 move by less than $0.2B. No code or interface change.
- **Results:** the plan's FY2056 debt 102.379% of GDP (was 102.502%), FY2040 112.779% (112.915%), FY2050 106.183% (106.302%); the FY2040 deficit +$1.6B, to $2,067.8B.

## 0.39.1 (2026-12-29)

Provenance only, no figure: the results' input hashes move with the ledger's rails for CLI-3A (FLOOR, the clean power and climate act) and CLI-10 (R3), as the clean power specification has them, and with the vehicle parts of two climate rows in `provision-splits.csv` (CLI-5's bill credit money on R1, CLI-7's premium help on R2). `provisions.py` reads those parts for the bill windows only; every scored path is unchanged.
- **Results:** no headline figure moved: FY2056 debt 102.502% of GDP and FY2040 112.915%, as at 0.39.0; only the input hashes in the results' headers changed.

## 0.39.0 (2026-12-28)

The worker guarantee on the coal closing years of MOD-energy 0.5.0 and memo 11 (`DEC-2026-12-28-03`): CLI-11 $11.8B over FY2030-39 (was $13.6B), $1.7B in FY2040 (was $0.7B) and $1.3B in FY2041 (`fiscal-after.csv`), then the amount booked before, growing with GDP; CLI-11R1 $1.2B over FY2029-38 (was $1.6B). No code or interface change.
- **Results:** the plan's FY2056 debt 102.502% of GDP (was 102.507%), FY2040 112.915% (112.919%); the FY2040 deficit +$0.8B, to $2,066.2B.

## 0.38.0 (2026-12-25)

The energy model's owners' decisions (MOD-energy 0.5.0): C3A, the standard's payments, $42.3B over FY2030-39 (was $15.1B) and none from FY2037, with its offset CXA; CLI-1's window $13.7B lower and its tail $39.4B in FY2040 (was $40.5B); PH-3's hold $18.9B (was $20.8B); CLI-4R $0.90B in FY2040; CLI-1R1 $8.1B (was $10.0B), and now $2.1B in FY2040 and $9.0B over FY2041-47 (`fiscal-after.csv`). No code or interface change.
- **Results:** the plan's FY2056 debt 102.51% of GDP (was 102.59%), FY2040 112.92% (113.00%), FY2050 106.31% (106.39%); the FY2040 deficit -$1.1B, to $2,065.3B.

## 0.37.0 (2026-12-25)

Option C for the clean electricity standard's payments (`DEC-2026-12-24-05`; MOD-energy 0.4.0: BAAJA in every case, the standard charged on sales). C3A, the standard's payments, $15.1B over FY2030-39 (was $167.0B) and nothing from FY2035, following the energy model to FY2050 in `fiscal-after.csv` instead of growing FY2040's amount with GDP, with its offset CXA; CLI-1's window +$128.1B, BAAJA's added credits (`models/bookings/cli1_tail.py` `window_reestimate()`: a `fiscal-years.csv` row for CLI-1, its legacy amount 1.028 in `climate-adoption.json`, the ledger +0.128T); CLI-1's tail $40.5B in FY2040 (was $48.6B); PH-3's hold $20.8B (was $47.1B); CLI-4R $1.8B on its path ($2.0B in the ledger, as before) and $0.98B in FY2040; CLI-1R1 $10.0B (was $11.0B). No code or interface change.
- **Results:** the plan's FY2056 debt 102.59% of GDP (was 100.95%), FY2040 113.00% (112.36%), FY2050 106.39% (105.15%); the FY2040 deficit +$36.4B, to $2,066.4B. Base revenue FY2030-39 $21.83T (was $21.95T).

## 0.36.0 (2026-12-24)

A new baseline: the 2026 farm bill (H.R. 11270, sec. 4102) delays P.L. 119-21's SNAP state benefit share from FY2028 to FY2030, so the adopted baseline adds ADJ-S1 and ADJ-S2, $5.64B and $5.63B of federal outlays in FY2028 and FY2029 (CBO's by-year figures for sec. 10105; `ASM-ADJ-S`). Interface: a post-February adjustment to an outlay category is now counted as outlays (the fiscal model's `adj_outlays`, the account ledger's outlay bridges and `adjustment_split`, the scenario page), where every adjustment before was lower customs receipts; `ledger_categories` leaves the adjustment bridges out, so the zero-difference gate is unchanged.
- **Results:** current law's FY2028-29 primary outlays +$5.6B a year, and the debt after them higher by that plus its interest; the plan's FY2056 debt 100.95% of GDP (was 100.91% on main), FY2040 112.36% (112.32%; +0.033 point), FY2050 105.15% (105.11%), the FY2040 deficit +$0.7B.

## 0.35.0 (2026-12-23)

The energy model's two fixes (MOD-energy 0.3.0; `RF-053`), rebooked: C3A, the clean standard's payments, $167B over FY2030-39 (was $157B), with its offset CXA; CLI-4R $2.2B (was $2.5B); CLI-1R1 $11.0B (was $11.5B); CLI-1's tail after the window $77.0B in FY2040 (was $74.6B), zero from FY2047 as before. No code or interface change.
- **Results:** the plan's FY2056 debt 100.91% of GDP (was 100.94% on main), FY2040 112.32% (112.34%), FY2050 105.11% (105.13%); the FY2040 deficit $2,029.3B (was $2,028.3B).

## 0.34.1 (2026-12-23)

Climate clean-up step 4 (`DEC-2026-12-22-12`): the ledger rails of CLI-5H, CLI-5L, CLI-5W and CLI-11 move from R2 to R1 (with R1's target date), the methane fee's row C3 is assigned to R1 in `provisions.csv`, and `votes-bills.csv` gains the R1 climate row and the FY2029 climate appropriations row. Provenance only: the results headers' input hashes. No code or interface change.
- **Results:** no figure moved (FY2056 debt 100.94% of GDP, FY2040 112.34%).

## 0.34.0 (2026-12-22)

The December 22 climate answers (`DEC-2026-12-22-03` to `-07`, `-17`, `-19`; `models/bookings/climate_r1_booking.py`; `dossiers/foundations/notes/climate-r1-booking.md`): five new rows. CLI-5H1 (the bill credit's first winter, $8.0B in FY2030), CLI-1R1 (45Y and 48E from R1's enactment, the energy model's central case, $11.5B over FY2030-37), CLI-11R1 (the worker guarantee's 2029 cohort, February-September 2029, $0.46B in FY2029 and $1.13B over FY2030-38), CLI-5HA (HHS's LIHEAP office, $20M a year in FY2026 dollars from FY2029) and CLI-1HC (25C for tax year 2029, $3.0B in FY2030). The ledger keeps them to $1 million (FINE_ROWS). No code or interface change.
- **Results:** the plan's FY2056 debt 100.94% of GDP (was 100.87% on main), FY2040 112.34% (112.27%; +0.066 point).

## 0.33.0 (2026-12-21)

The consultation staff that permits wait on (`DEC-2026-12-21-04`): XP-ESA-CONSULT (BAAJA sec. 1307's $150M a year for ESA section 7 consultation, from FY2030, grown with prices after FY2031) and XP-NMFS-PERMIT (NOAA Fisheries' other permitting staff, $50M a year in FY2024 dollars, phased in over FY2030-32), both annual appropriations with outlays equal to budget authority, through `models/bookings/consultation_booking.py`, placed on the Fish and Wildlife Service's Resource Management and NOAA's Operations, Research and Facilities (`policy-accounts.csv`). `ledger-build.py` keeps the two rows to $1 million (a new `FINE_ROWS` set beside `EXACT_ROWS`), so the calibrated years are the sized ones (Codex on #740). No interface change.
- **Results:** the plan's FY2056 debt 100.87% of GDP (was 100.86% on main), FY2040 112.27% (112.27%; +0.006 point).

## 0.32.0 (2026-12-21)

The Corps of Engineers' expansion beyond its restore, option C (`DEC-2026-12-20-02`; the sheet `dossiers/foundations/notes/corps-expansion-options.md`): XP-CORPS-REG (the Regulatory Program up 50%, outlays equal to budget authority) and XP-CORPS-BLD ($3.0B a year more construction in FY2024 dollars, outlays on the nondefense spend-out, `budget_authority` `spendout`), both through `models/bookings/restorations.py`, grown with prices and phased over FY2030-32, placed on the Corps' Regulatory Program and Construction accounts (`policy-accounts.csv`). CLI-14P's Corps share is placed on the Regulatory Program first. The reference results follow the booked plan. No code or interface change.
- **Results:** the plan's FY2056 debt 100.86% of GDP (was 100.65% on main), FY2040 112.27% (112.19%).

## 0.31.0 (2026-12-20)

The program stances' restores (`DEC-2026-12-19-01`, `-03`; stage I owed item 1): RST-NIH, RST-NSF and RST-CORPS, each the gap between its program group's FY2024 budget authority in real terms and CBO's February 2026 account baseline, booked through `models/bookings/restorations.py` as RST-HS is (outlays equal to the gap), and placed pro rata on each program's nondefense discretionary accounts (`policy-accounts.csv`). The reference results follow the booked plan. No code or interface change.
- **Results:** the plan's FY2056 debt 100.65% of GDP (was 100.30% on main), FY2040 112.19% (112.04%).

## 0.30.0 (2026-12-19)

Booking 3, the HS3-G6 joint re-estimate with G6's option D and its pay-fors (`DEC-2026-12-17-04`, `DEC-2026-12-18-01`, `-02`), with the review's fixes (G6 and G6D's collected share rising after FY2040 in `fiscal-after.csv`, now FY2040-56; the estate step's deduction on the gains tax paid; GX and C35 on their own annual paths): the reference results follow the booked plan. No code or interface change.
- **Results:** the plan's FY2056 debt 100.30% of GDP (was 99.09% on main), FY2040 112.04% (111.28%).

## 0.29.0 (2026-12-17)

The December 17 bookings (#723; `DEC-2026-12-17-01`, `-03`): EDU-10.03 as a fixed $300M a year from FY2031, grown with GDP, and the fuel-tax and fossil-premium steps on January 1 (the transportation model's `Design.step_share`; MOV-29, MOV-30, MOV-31 and MR6 rebooked from it, MR6's perm 1.0205, MR1's indexing-and-steps score scaled to $364.5B; the climate rows fed by the carbon model's export reconciled, at most $0.011B over FY2030-39). No code or interface change.
- **Results:** the plan's FY2056 debt 99.09% of GDP (was 99.07%), FY2040 111.28% (111.26%), FY2040 deficit $1,979.2B (+$1.2B). A results change, so a minor version.

## 0.28.0 (2026-12-15)

The education booking (stage I step I-4; `dossiers/agenda/education/6-cost.md` part 8; `models/bookings/education_booking.py`), with Espen's OK (`DEC-2026-12-16-01`), free community college last-dollar (`-03`) and the checkpoints reset to this path (`-02`).
- **Code:** the recovery budget's education fund reads a component's booked path by year (`path_bn` in `recovery-budget/assumptions.json`); `engine/ledger-build.py` keeps the new education rows to $0.1B.
- **Inputs:** the fund's IDEA (the booked share on a GDP-grown base), Title I (held harmless) and staff (EDU-4.01, 4.02) paths, the FY2030-32 grants at zero; EDU-8 filled ($1.7B a year); new rows EDU-5.02, 5.04 (last-dollar), 5.06, EDU-6, EDU-10.03 and the revenue row EDU-5.05; LAB-9's award at the Pell maximum (work's path).
- **Results:** the booked plan's FY2040 deficit $1,978.1B (3.65% of GDP; was $1,910.2B, 3.53%); debt held by the public 111.3% of GDP in FY2040 (was 110.4%), 103.5% in FY2050 (was 101.7%) and 99.1% in FY2056 (was 96.6%); the 75-year balance +0.24% of taxable payroll, a pass. A results change, so a minor version.

## 0.27.0 (2026-12-09)

The account ledger as the baseline's base layer (R24.5; option B of `dossiers/foundations/fair-financing/notes/budget-model-unification.md`, `DEC-2026-12-01-22`).
- **Code:** `engine/fiscal-data.py` computes the baseline's seven outlay categories for FY2010-2036 from the account ledger (`models/data/budget/accounts/ledger.csv`: accounts plus named bridges, summed by `mod_category`) instead of CBO's category files (`ledger_categories()`, `from_ledger()`; `--ledger`, and `--no-ledger` for the category files alone). Its zero-difference gate stops the build when any category in any year differs from CBO's category files by more than $0.5 million. A new test, `engine/test_ledger_baseline.py` (run-all step 5c), holds the switch to zero difference: the identity inside the engine's tests, the baseline written both ways cell for cell, the committed baseline, the gate on a moved line, and the engine's results on both baselines. `run.py` hashes `ledger.csv` among its inputs, so a change to the ledger is now a version event (the unification note's last gap). Receipts, FY1962-2009 and FY2037-2056 are unchanged in method.
- **Interface:** `fiscal-data.py` reads a new input, the account ledger; run-all.sh passes it. An interface change, so a minor version.
- **Results:** no figure moved. `models/data/fiscal-baseline.csv` is byte for byte the same, and so is every result: debt held by the public 96.6% of GDP in FY2056, 110.4% in FY2040 and 101.7% in FY2050; the 75-year balance +0.24% of taxable payroll.

## 0.26.0 (2026-12-08)

The B3 guard, option B (R07-R17 stage 2, batch 10: `DEC-2026-12-06-13`, `DEC-2026-12-08-02`, `-05`; the checkpoints reset to its path, `-06`, batch 11).
- **Inputs:** a new ledger line, INC-1U (INC-1's upper tier: 5.09% of each working-age childless worker's pay between $70K and $100K, phased out over AGI $100-130K, $200-260K joint, from tax year 2034), on the general fund in `ledger-bills.csv`, `fiscal-years.csv`, `fiscal-profiles.csv` and `provisions.csv`, outlay on the EITC's account (`policy-accounts.csv`); derived from the household model's rule by `models/bookings/b3_guard_booking.py`. Each tax year is paid the fiscal year after: $24.5B in FY2035 to $29.4B in FY2040.
- **Results:** the booked plan's FY2040 deficit $1,910.2B (3.53% of GDP; was $1,874.2B, 3.46%); debt held by the public 110.4% of GDP in FY2040 (was 110.0%), 101.7% in FY2050 (was 100.8%) and 96.6% in FY2056 (was 95.3%); the 75-year balance +0.24% of taxable payroll, a pass. Figures from the top rebuild of #658's branch (batches 4-11 with main at `920ac3b4`). A results change, so a minor version.

## 0.25.0 (2026-12-08)

P4's trims (R07-R17 stage 2, batches 7, 8 and 9: `DEC-2026-12-06-02`; the health rate held on path (a), `DEC-2026-12-06-03`, `-15`, `DEC-2026-12-07-03`; the education rate held at 1.65, `-06-04`).
- **Code:** `recovery-budget/model.py` `education_components()` reads `held_from` (the staffing grants held from FY2033, row 10) and `old_agenda_from` (IDEA and Title I at the agenda's original increase from FY2033, row 9); `ledger-build.py` `MOV31_GF_KEEP` 0.9 (row 34) and `EXACT_ROWS` gains EDU-5 and LAB-9; `settlement_booking.py` pins the health contribution's rate path (`PINNED_PATH`, `pinned_rule()`; `rate_rule(fixed=...)` reports the reserve on it).
- **Inputs:** `recovery-adoption.json` (AI-4 held out, CAP-7 at five sixths, CAP-7S's surge at $59.8B, LAB-10 at its run rate) and `policy-accounts.csv`'s trim factors to match; `ledger-bills.csv` (NSC-10 and row 8's lines held, SAF-10 to its own sources, EDU-5 at the low end and phased in); the work, care and health bookings rewritten (LAB-9 halved; hospitals 1.10, physicians 1.025; long-term care tiers 20% below the top; FAM-2 10% leaner from FY2034); `assumptions.json` education components.
- **Results:** the booked plan's FY2040 deficit $1,874.2B (was $2,331.0B); debt held by the public 110.0% of GDP in FY2040 (was 114.9%) and 95.3% in FY2056 (was 112.7%). A results change, so a minor version.

## 0.24.0 (2026-12-08)

P4's top-end measures (R07-R17 stage 2, batch 6: `DEC-2026-12-06-01`, `DEC-2026-12-05-13`, `DEC-2026-12-06-14`).
- **Code:** `fiscal_revision.booking()` books the AGI surtax (S14) from FY2037, not FY2040, and a third point of it from FY2037 (`SUR3`, settlement S23); `packages.py` gains `opt_g11_tiers` (G11's $10-50M band at 0.04% of GDP and $50M-$1B tier at 0.065% from FY2031, settlement S24) and `opt_stack_cap`'s `surtax_netting` (S04 nets the added surtax points where the ceiling binds, about $7.5B a point in FY2040); D3 rows `SURg`, `SUR3g` and `G11Tg`; the joint yield risk (RSK-04) counts S14, S23 and S24 among the pre-2025-law scores.
- **Inputs:** `settlement.json` S04, S14, S23, S24; `decided-revenue.csv` registers `-06-01`, `-05-13` and `-06-14` as booked (and `-11-26-02`, `-11-26-03`, which `test_decided_revenue.py`'s cut at the attribution now catches).
- **Results:** the booked plan's FY2040 deficit $2,331.0B (was $2,530.6B); debt held by the public 114.9% of GDP in FY2040 (was 117.7%) and 112.7% in FY2056 (was 120.2%). A results change, so a minor version.

## 0.23.0 (2026-12-08)

The other decided items (R07-R17 stage 2, batch 5: unbooked rows 3, 4, 7-12, 15, 16 and 19; `DEC-2026-12-05-19` to `-24` and `-28`).
- **Code:** the leave fund's mature cost is calibrated on `leave_calibration_ramp` (0.5/0.8, the ramp the ledger's reading of FAM-3 was made on) when it is set, in the engine's `run_leave` and the recovery budget's `leave_fund`, so the staged roll-out (`leave_ramp` 0.25/0.8, `DEC-2026-12-05-19`) lowers 2031's benefits instead of raising the mature cost. `ledger-build.py` keeps the new small rows LAB-7P, LAB-8L, CLI-14P and HOU-ADM to $0.1 billion (`EXACT_ROWS`).
- **Inputs:** IMM-1 gains two components on MOD-immigration 0.3.0, the care visa at 75,000 and the early-educator stream (`care-streams`, $30.0B over FY2030-39, $8.3B in FY2040) and USCIS's filing-window load shared four ways (`filing-window`, $2.7B over FY2030-33); care's training money from calendar 2029 (FY2029 $1.5B, HLT-4) and the facilities fund's $25B in FY2030-32; Moving America's per-mile charges a year later (`moving_america.py`, the MR6 and MOV shapes rederived); wage insurance from January 2033 (`work_path.py`); new rows LAB-7P (state enforcement partners, $0.2B a year FY2031-38), LAB-8L (line-worker training, $1.4B over FY2030-35 and $0.15B in FY2029), CLI-14P (permitting staff, 0.00083% of GDP from FY2029) and HOU-ADM (HUD and Rural Development capacity, $1.6B over FY2030-34); HOU-1's down payment help from FY2031 and its revolving funds' first year at half; FY2029 lines for DEM-11 ($0.9B) and CAP-7S's shift at $5.35B (CAP-13's records build, $0.35B, with `early_admin_bn`); the clean-heat standard at 45% in 2032 stepping 7.5 points a year (`models/tools/energy/assumptions.csv`; the energy model rerun moves C3A, CXA, CLI-4R and CLI-1's tail).
- **Results:** the booked plan's FY2040 deficit $2,530.6B (was $2,519.9B); debt held by the public 117.7% of GDP in FY2040 (was 117.6%) and 120.2% in FY2056 (was 119.8%). A results change, so a minor version.

## 0.22.0 (2026-12-08)

The states' payment under hook (d) (`DEC-2026-12-04-09`, `-12`; booked in R07-R17 stage 2, batch 4; unbooked rows 5 and 6).
- **Inputs:** the states keep 10% of their health and long-term care payment: HLT-7.17's states-payment component (`health_booking.STATES_SHARE` 0.9; `fiscal-years.csv`, `fiscal-components.csv`, HLT-7's ledger line) and settlement item S05 are paid at 90% of the states' former spending. A new settlement item, S22, books the holdout states' long-term care gap at the central case: 5% of the payment at 90% goes unpaid from the transfer (FY2036), growing with HLT-9.09's line ($13.3B in FY2040). The health fund's contribution share re-founds at 0.2796 (was 0.2828); the rate path is unchanged.
- **Results:** the booked plan's FY2040 deficit $2,519.9B (4.65% of GDP; was $2,410.8B, 4.45%); debt held by the public 117.6% of GDP in FY2040 (was 116.6%) and 119.8% in FY2056 (was 115.6%); the 75-year balance +0.24% of taxable payroll, unchanged. A results change, so a minor version.

## 0.21.0 (2026-12-08)

The child care and long-term care delays (`DEC-2026-12-04-15`, `-16`, `-50`; booked in R07-R17 stage 2, batch 3b; `dossiers/foundations/fair-financing/notes/b3b-care-delays.md`), with two re-estimates of the restorations deferred from batch 3 (RF-493, RF-496).
- **Code:** `ledger-build.py` keeps the four restoration rows to $0.1 billion (`EXACT_ROWS`, RF-496), not $1 billion: Head Start books $7.5B over FY2030-39, not $7.0B; LIHEAP $2.7B, not $3.0B; TANF $43.6B, not $44.0B; the block grant $3.4B, not $3.0B.
- **Inputs:** the care rows follow the care dossier's rebuilt path (`dossiers/care/tools/care_bcd_path.py` on `care_timeline.py`; `models/bookings/care_booking.py --write`): FAM-2's places grow to every child under 3 in 2037-38 with parity in 2034-35; HLT-9 and HLT-10 start January 1, 2036, with new users served as the home care workforce allows to 2039; HLT-4's bridge and the floor in Medicaid run to December 31, 2035. Settlement item S05 follows HLT-9's states' payment. `provisions.csv` carries the new perms. RF-493: TANF's and the Social Services Block Grant's restorations carry their gap to the flat baseline after the window in `fiscal-after.csv` through FY2050 (`restorations.py --write`), not the CPI from FY2040: TANF $13.0B in FY2050, was $8.8B.
- **Results:** the booked plan's FY2040 deficit $2,410.8B (4.45% of GDP; was $2,432.1B); debt held by the public 116.6% of GDP in FY2040 (was 117.6%) and 115.6% in FY2056 (was 116.6%; 115.5% from the delays alone, before RF-493/496's +0.08). A results change, so a minor version.

## 0.20.0 (2026-12-07)

Espen's December 7 answer on the VAT's price step (milestone review B-1, option 1; R07-R17 stage 2, the batch 3 follow-up).
- **Code (recovery budget):** a general-fund transfer holds Social Security harmless for settlement item S20's Social Security share: `run_ss()` gets income equal to that cost each year (`s20_hold_harmless`). The general fund's view already carries all of S20, so booked (consolidated) debt and the general fund's own balance do not move; the transfer is intragovernmental. Social Security's surplus grows by the transfer, so the what-if without the trust funds' surpluses rises: 123.6% of GDP in FY2040 (was 122.7%) and 132.9% in FY2056 (was 129.2%).
- **Results:** the 75-year balance +0.24% of taxable payroll (was −0.16%), a pass again. Debt unchanged (117.6% of GDP in FY2040, 116.6% in FY2056). A results change, so a minor version.

## 0.19.0 (2026-12-06)

The estimation-bias audit's C3, C4, C5 and C7 (`DEC-2026-12-05-05`; re-estimates booked in R07-R17 stage 2, batch 3; `dossiers/foundations/fair-financing/notes/b3-corrections.md`).
- **Code:** `growth_index` (the engine and `provisions.py`) takes two new keys: `a>b`, index a through FY2040 and b after it; and `lower(a;b)`, each year's growth the lower of a's and b's (a cap).
- **Inputs:** C3, the flat-rate revenue rows (HCU, HCH, HS2, HS3, H1a, H1b, G11, G6) grow with GDP after FY2040 (`rev_individual>gdp`). C4, HLT-7's components grow at the lower of CBO's Medicare growth and GDP + 1 after FY2040. C5, settlement items S20 (the VAT's price step on indexed outlays, $120B in FY2040) and S21 (the 25% offset S15 is net of going away, $87B). C7, FAM-1's benefit at the outside score ($1.65T, was $1.85T over FY2030-39), FAM-1.11's ended credit for other dependents (−$59B) and FAM-1E's FY2029 cash on the same envelope ($189.6B, was $201.4B).
- **Code (recovery budget):** settlement item S20's Social Security share reaches `run_ss()` (the 75-year test), not the consolidated lines, which already carry it.
- **Results:** the booked plan's FY2040 deficit $2,432.1B (4.49% of GDP; was $2,436.0B); debt held by the public 117.6% of GDP in FY2040 (was 118.0%) and 116.6% in FY2056 (was 118.6%); the 75-year balance −0.16% of taxable payroll (was +0.25%), a fail. A results change, so a minor version.

## 0.18.0 (2026-12-06)

M1 A, the official scorers' method (`DEC-2026-12-05-15`; R07-R17 stage 2, batch 2): two revenue rows move to JCT's scores carried to FY2030-39 on CBO's current-law corporate base (`dossiers/foundations/fair-financing/notes/m1a-official-scores.md`). No code or interface change.
- **Inputs:** `ledger-revenue.csv` G1 (the corporate rate) $1.65T → $1.02T over FY2030-39; G5 (the buyback tax and corporate minimum) $0.40T → $0.27T, the buyback half at JCT's score.
- **Results:** the booked plan's FY2040 deficit $2,436.0B (4.50% of GDP; was $2,303.8B, 4.25%); debt held by the public 118.0% of GDP in FY2040 (was 116.0%) and 118.6% in FY2056 (was 113.5%). A results change, so a minor version.

## 0.17.0 (2026-12-05)

The scenario app's full recompute (R24.4b) and the model-ledger contract (R24.3a, `accounts/CONTRACT.md`), on Espen's option B (`DEC-2026-12-01-22`).
- **Interface, new:** a `rows` reform may set `"base": "plan"` (with `case`, default `mixed`), so its rows apply to the booked plan instead of current law; the results then add `booked_plan` and `change_from_plan`, and `paths.csv` adds a `booked-plan` series. `--reform` also takes a scenario as the scenario app saves it (`scenario-app/scenario_reform.py` converts it). Existing reform files run as before.
- **Contract:** the account ledger's `manifest.json` now pins this model's version (`model`), beside the baseline and audit hashes it already held; `accounts/test_contract.py` holds the ledger, the app and `run.py` to the contract (manifest pins, the round trip, decade sums) in `run-all.sh`.
- **Coverage (Espen, December 5):** the manifest reports the share of the booked plan placed by account in FY2030, FY2035 and FY2040 (`coverage`), shown in the explorer and the app; `accounts/unplaced-lines.csv` names the 29 booked lines on no account, and any other fails the contract's tests; a proposed row's mapping file (`*-accounts.csv` beside its memo) is checked by `accounts/mapping.py`, which also prints its promotion into `policy-accounts.csv` and `groups.csv` on booking. Presentation and tests only.
- **Rebuild inputs:** `run-all.sh` passes its freshly rebuilt `whole-federal-budget.csv` and recovery audit to the scenario app's builder (`--budget` and `--audit`, new) and to the risk register, so neither reads a stale committed budget or audit after a rebuild (Codex on #602, RF-534).

**Results:** no figure moved; the three reference payloads are identical after removing their headers. Only the code hash and model-version headers change.

## 0.16.3 (2026-12-04)

Provenance only. `models/data/inputs/funds-ss-provisions.csv` relabels SS-2 to SS-5 from "proposal" and "option" to "decided", matching `dossiers/secure-floor/4-specification.md` (Fable review 2b, small fix 8). The label is text the model does not compute with, so the input hash in each results header changes once.

**Results:** no figure moved; every deficit, debt, revenue and spending figure is unchanged. Only the input hash and model-version headers change.

## 0.16.2 (2026-12-04)

Provenance only. The `not_a_source` rows of `models/data/inputs/decided-revenue.csv` move to `models/bookings/decided-revenue-not-a-source.csv`, which no model reads, so the input hash in each results header changes once (Fable review 2b, small fix 3). From here a decision round that only classifies a decision as booking nothing changes no model input and needs no version step.

**Results:** all three reference payloads are identical after removing their headers; every deficit, debt, revenue and spending figure is unchanged. Only the input hash and model-version headers change.

## 0.16.1 (2026-12-03)

Provenance only. The December 3 decision round (#567) adds `not_a_source` rows to `models/data/inputs/decided-revenue.csv`, so the input hash in each results header changes.

**Results:** all three reference payloads are identical after removing their headers; every deficit, debt, revenue and spending figure is unchanged. Only the input hash and model-version headers change.

## 0.16.0 (2026-12-03)

Queued bookings of Espen's December 1-2 decisions.
- **Inputs, new rows (`DEC-2026-12-01-18`):** RST-HS, RST-LIHEAP, RST-TANF and RST-SSBG restore Head Start, LIHEAP's block grant, TANF and the Social Services Block Grant to their FY2024 real funding from FY2030: the gap between FY2024's budget authority in real terms and CBO's February 2026 account baseline (`models/bookings/restorations.py`; `ledger-bills.csv`, `fiscal-profiles.csv`, `fiscal-years.csv`, `provisions.csv`). WIC needs nothing (its baseline is above its FY2024 real level); the child care entitlement is already in FAM-2.
- **Inputs, categories:** HLT-4's 14,000 residency slots are their own component on Medicare's category (`out_medicare_net`; $0.011T of the safety-net part's $0.1378T, on its profile, so HLT-4 is unchanged in every year; `DEC-2026-12-01-27`); LAB-1 moves from discretionary to other mandatory spending (`DEC-2026-12-01-28`).
- **Code:** `health_booking.py` derives the residency part; `build_ledger.py` shows a credit the model books as an outlay as lower receipts where `policy-accounts.csv` says so (FAM-1, FAM-1E and CLI-1 split on CBO's convention, `DEC-2026-12-02-03`; nonrefundable credits as lower receipts, `DEC-2026-12-02-04`), presentation only; `groups.csv` gains OUT-05's "other" line and `test_ledger.py` checks that each OUT-05 account is on one line (`DEC-2026-12-01-19`).
- **Results:** the overall deficit is $2,154.8B in FY2030 (+$3.7B), +$31.6B over FY2029-35 and $2,303.8B in FY2040 (+$11.6B; 4.25% of GDP). Public debt is 116.0% of GDP in FY2040 (115.9%) and 113.5% in FY2056 (113.1%). Only the restorations move a total: spending +$3.7B in FY2030, +$5.8B in FY2035 and +$8.6B in FY2040, plus the interest on them. The category and presentation changes move no total.

## 0.15.0 (2026-12-02)

Model sync after A3 (`DEC-2026-12-02-05`): the carbon model and the energy model now charge the carbon fee from January 2031 (`carbon-parameters.csv` `c1_first_year`), as the ledger and the O5 account already did. The rows those models drive are rebooked from the reruns; no policy or design changes.
- **Inputs, from the energy model's rerun:** `fiscal-years.csv` C3A and CXA (the clean standard's payments and their offset: the same ten-year total, a slightly different year shape, FY2032 +$0.11B, FY2039 −$0.03B) and CLI-4R (FY2039 $1.24B, was $1.26B); their perms in `fiscal-profiles.csv` and `provisions.csv` (C3A and CXA 1.141824, was 1.141671; CLI-4R 1.052721, was 1.057221); `ledger-revenue.csv` C3A's low end $0.075T (was $0.074T) and CXA's high end −$0.0183T (was −$0.0181T); `fiscal-after.csv` CLI-1's FY2040-46 row up $0.01-0.11B a year (`cli1_tail.py` on the rerun's credit path).
- **Inputs, from the climate portfolio's rerun:** the portfolio reads the carbon model's config, so its pricing export (`legacy/sources/climate-portfolio-pricing.json`) is rebuilt and re-pinned in `climate-adoption.json`. `climate-integration.py` already zeroes the fee-linked O5 flows before 2031, so FY2030 moves by only −$0.07B (CLI-9). The ledger's climate rows follow the export's ten-year deltas (`ledger-bills.csv` CLI-1, CLI-5, CLI-5L, CLI-9, CLI-2O; `ledger-revenue.csv` CXP); CLI-5's year path and perm (0.147361, was 0.147128) follow in `clean_power_booking.py`'s derivation; S17 (PH-3) in `settlement-paths.csv` and the household PH3 row follow CLI-1.
- **Results:** the overall deficit is $2,151.1B in FY2030 ($0.07B lower), $0.8B lower over FY2029-35 and $2,292.3B in FY2040 ($0.1B higher); no year moves by more than $0.25B. Public debt stays 115.9% of GDP in FY2040 and 113.1% in FY2056.

## 0.14.0 (2026-12-02)

A3's FY2030 fix (`DEC-2026-12-02-06`; Codex's P2 on #558): the general fund pays CLI-5's FY2030 transition help in FY2030 itself, sized to need.
- **Code:** `clean_power_booking.py` books FY2030's lost transition share, 20% of FY2030's REV-C1 ($9.27B), in FY2030, instead of spreading A3's loss over the window on memo 1 B's shape. The ledger's $1 billion rounding of CLI-5's financing ($0.73B) is spread on that shape, as memo 1 B's own rounding already is.
- **Inputs:** `fiscal-years.csv` CLI-5 (FY2030 $18.70B, was $9.71B); CLI-5's perm 0.147128 (`fiscal-profiles.csv`, `provisions.csv`); `decided-revenue.csv` classifies `DEC-2026-12-02-06` `not_a_source`.
- **Results:** the overall deficit is $2,151.1B in FY2030 ($2,142.0B in 0.13.0, $2,094.2B on main) and $22.3B higher than main over FY2029-35 ($14.9B in 0.13.0); public debt is unchanged at 115.9% of GDP in FY2040 and 113.1% in FY2056. The general fund's FY2030 margin is −$47.3B (−$38.3B in 0.13.0).

## 0.13.0 (2026-12-02)

A3, F2's levers booked (`DEC-2026-12-02-05`).
- **Code:** `recovery-budget/model.py` and `funds-model.py` read `leave_contribution_start` (contributions from January of that year, nine months in its first fiscal year); `climate-integration.py` zeroes the O5 account's fee-linked flows before `c1_first_year`; `clean_power_booking.py` takes FY2030's REV-C1 out of C1, CX, CLI-2 and CLI-5's financing; the leave fund's repayment year is the first after its peak loan (it read 2041 for a loan repaid in FY2031). The carbon and energy models keep D7's 2030 price in their own runs.
- **Inputs:** `funds-parameters.csv` `leave_contribution_start` 2031; `carbon-parameters.csv` `c1_first_year` 2031; the ledger's C1, CX, CLI-2, CLI-2O, C1P, CB1 and CXP; `fiscal-years.csv` CX and CLI-5; CLI-5's perm.
- **Results:** the overall deficit rises $47.8B in FY2030 and $14.9B over FY2029-35 (lower from FY2032, when the leave fund's rate steps up a year sooner); public debt 115.9% of GDP in FY2040 (115.8%) and 113.1% in FY2056 (113.0%).

## 0.12.2 (2026-12-02)

Input hash only: `decided-revenue.csv` gains classification rows for `DEC-2026-12-01-21` (item 7's pricing list) and `DEC-2026-12-02-03`/`-04` (credit presentation), all `not_a_source`. No code or interface change.
- **Results:** no figure moved; only the input hash in the results header changes.

## 0.12.1 (2026-12-01)

Provenance only: the household model's D3 inputs (`incidence-rows.csv`, `incidence-phase-in.csv`, `incidence-keys.csv`) changed with the minimum wage's corrected estimate, and the reference results record their hashes. **Results:** every deficit, debt, revenue and spending figure is unchanged; only the input hashes and the model-version headers change.

## 0.12.0 (2026-12-01)

Espen's December 1 answers to the household goal options (`DEC-2026-12-01-07`, `-08`, `-12`). Inputs and the leave fund's ramp change; no interface change.
- **Inputs:** settlement items S18 (D3: the health contribution's exemption moved to 200%-300% of poverty, priced on the household model against HCU's path; `settlement.json` `health_contribution_exemption`) and S19 (the worker transition credit extended to working Medicare enrollees, the booked credit's path times the two groups' base ratio, 0.197), both in the health fund's lists; the fund's contribution share (0.2828) and rate path from FY2041 rewritten by the decided rule (G27 A). `funds-parameters.csv` `leave_ramp_timing` = calendar.
- **Engine:** `recovery-budget/model.py` and `funds-model.py` apply the leave ramp by calendar year (FY2031 nine months at 0.5, FY2032 three at 0.5 and nine at 0.8, FY2033 three at 0.8 and nine at full), the mature cost still calibrated on the ledger's reading.
- **Results:** in the booked plan, the overall federal deficit is unchanged in FY2029 ($2,186.8B) and FY2030 ($2,094.2B), $1,601.6B in FY2031 (−$3.7B), $2,291.0B in FY2040 (+$60.8B: S18 $33.4B, S19 $26.0B, leave $1.4B with interest) and $3,540.1B in FY2056 (−$3.8B, the rate rule's higher FY2054-56 rate offsetting the items). Public debt is 115.8% of GDP in FY2040 and 113.0% in FY2056, against 115.2% and 111.1%. The general fund is short in every year FY2035-39 and closes from FY2040.

## 0.11.0 (2026-12-01)

R22's tier-3 booking of Espen's December 1 answers (`DEC-2026-12-01-01` to `-04`). Inputs and three engine hooks change; no interface change.
- **Inputs:** new rows FAM-1E (the child benefit's 2029 start under memo 8 A: `fiscal-fy2029.csv` $201.4B, `fiscal-years.csv` $13.5B in FY2030), G31P (the decided taxes' first-year timing under G31 option 2+ with G11's first realization at December 31, 2029: `fiscal-fy2029.csv` −$200.9B, i.e. receipts, and `fiscal-years.csv` $36.1B less revenue in FY2030; a base-revenue row in `ledger-revenue.csv`) and APP-29 (memo G32 D, a placeholder: $5.6B in FY2029, $9.9B, $2.2B and $0.6B in FY2030-32), each with its `ledger-*.csv`, `fiscal-profiles.csv` and `provisions.csv` rows; FAM-1E replaces the unpriced FAM-1 row of `fiscal-fy2029.csv`. `funds-parameters.csv`: HI's FY2030 H1a credit 41.42 to 53.85 (tax year 2029's April 2030 settlement), and `leave_first_year_share` 0.75 (contributions from January 2030). `recovery-budget/assumptions.json`: the education contribution's steps on January 1 and the bridge grant through FY2035 (G31.2 B). `incidence-rows.csv`: F1 is FAM-1 plus FAM-1E; EDUP and EDUPg follow the January steps.
- **Engine:** `recovery-budget/model.py` books a revenue row's FY2029 amount as revenue (G31P) and applies the education steps' January timing and the leave fund's nine-month first year; `funds-model.py` applies the leave fund's first year too. The cash tool (`fy2029_cash.py`) now subtracts the booked February child path, as it does the health path.
- **Results:** in the booked plan, the overall federal deficit is $2,186.8B in FY2029 (+$6.3B: R1's 2029 tax receipts nearly offset the child benefit's 2029 start), $2,094.2B in FY2030 (+$65.7B), $1,605.3B in FY2031 (+$3.1B) and $2,230.2B in FY2040 (+$3.8B, interest only). Public debt is 107.6% of GDP in FY2029, 115.2% in FY2040 and 111.1% in FY2056, against 107.6%, 115.1% and 110.8%; the unchanged 110% goal is missed by more. The paid-leave fund's rule steps the rate up from 2031 (was 2032) and reaches its 1.10% ceiling in 2035 (was 2036); it never borrows. The education fund ends FY2035 at zero (was $11.4B) and does not deplete. HI's stand-alone depletion year stays 2037. No tax rate, VAT (2.88%; the information-only goal-B solve is 3.29%) or debt goal is changed to absorb it.

## 0.10.0 (2026-11-30)

R22's first booking: the passage-effective health relief (`DEC-2026-11-28-03`), with R1 passed in February 2029, the ledger's target. Enhanced premium credits (HLT-1.04) change for existing enrollees in the passage month; the Medicaid repeal (HLT-1.01, already enactment-effective) and new credit and marketplace enrollment reach full take-up over six months; calendar 2030 is a full year at full strength instead of the old first year. Espen chose to have the general fund pay it directly (`DEC-2026-11-30-01`, option B), so it is a new general-fund row, HLT-1E, outside the health fund. Inputs and one engine hook change; no interface change.
- **Inputs:** new row HLT-1E (`ledger-bills.csv` $0.118T over FY2030-39, `fiscal-years.csv` $98.4B / $19.9B in FY2030-31, `fiscal-profiles.csv`); `fiscal-fy2029.csv` prices it at $75.5B in FY2029 (added), in place of the unpriced HLT-1 row; `incidence-rows.csv` H1 is HLT-1 plus HLT-1E and `incidence-phase-in.csv` follows. `models/bookings/health_booking.py` derives all of it from the coverage model through the cash tool's `health_flows()` (`early_restoration()`). HLT-1 ($0.086T) and HLT-7 are unchanged.
- **Engine:** `recovery-budget/model.py` books every priced `added` row of `fiscal-fy2029.csv` in FY2029 (it had only the CAP-7S shift, as `early_admin_bn`, and now checks that the two agree). The long-term model's FY2029 line already read the file.
- **Results:** in the booked plan, the overall federal deficit is $2,180.5B in FY2029 (+$77.0B, interest included), $2,028.5B in FY2030 (+$103.0B) and $1,602.2B in FY2031 (+$27.2B); FY2040's is $2,226.4B (+$11.5B, interest only). Public debt is 107.6% of GDP in FY2029, 115.0% in FY2040 and 110.8% in FY2056, against 107.4%, 114.5% and 110.2%; the unchanged 110% goal is missed by more. The health fund's $250B standing reserve, the general fund's FY2035 close and the contribution rate path do not move. No tax rate, VAT (2.88%) or debt goal is changed to absorb it. The child benefit's 2029 start, its delivery lines, MOV-29 and the appropriations options remain unbooked.

## 0.9.0 (2026-11-29)

Complete the decided SS-1 donut closure (`DEC-2026-11-27-01`), preserving Claude's saved implementation. Tax all earnings above the current-law maximum from 2031, including the newly closed band in the estimated 2% benefit credit.
- Reconcile the integrated OASDI projection with all four adopted direct paths. Include IMM-EV-SS, WRK-UI-SS and IMM-1-SS in the unified budget once; their linked ledger rows are separate on-budget counterparts. Include HX-SS only in the reserve projection because HX/HEX already book its receipts. IMM-1-SS remains a net receipt-equivalent estimate, not a gross tax/benefit split.
- **Results:** public debt is 114.5% of GDP in FY2040 and 110.2% in FY2056, against 114.5% and 110.0% on main before these changes. The saved donut-only branch showed 114.3% and 109.8%; it omitted the three external OASDI cash effects from the integrated budget. The unchanged 110% goal is now missed. The FY2030–39 incremental general-fund deficit is $85.4B, against $78.5B; this is neither the whole federal deficit nor a surplus. The integrated OASDI actuarial balance is +0.2455 percentage points of taxable payroll with no depletion through 2100, but the unchanged conservative sustainability test still fails. No SSA whole-package score is claimed.
- VAT stays at the adopted 2.88%; the corrected goal-B solve is 2.97% (saved incomplete scope 2.81%), information only. No debt target, D3/D4 guardrail, benefit commitment or revenue rate is changed to make the corrected results pass.
The 0.8.1 FY2029 timing/provenance update is integrated. DEC-2026-11-28-03 is explicitly classified as a benefit cost, not a new revenue raiser; its first-year cash remains unbooked. Working cash scenarios are refreshed against this corrected baseline without adopting them.

## 0.8.1 (2026-11-28)

FY2029 coverage disclosure follows DEC-2026-11-28-02 and -03. The unpriced register now names passage-effective child and enhanced ACA credits and enactment-effective Medicaid restoration. Generated disclosures and reference-result provenance change; numerical result payloads and the interface do not. First-year cash costing and the new appropriations package remain incomplete. This patch is not a booking of the missing spending.

**Results:** all three reference payloads are identical after removing their headers; every deficit, debt, revenue and spending figure is unchanged. Only provenance and model-version headers change.

## 0.8.0 (2026-11-28)

Espen decided G29.1 (option 1, `DEC-2026-11-28-01`): every revenue source the plan has decided is booked wherever the models report it. New inputs and one engine hook; no change to the interface.
- **G24 B and PH-3 booked** as settlement items S12-S17 (`settlement.json`, `settlement-paths.csv`): the SALT-workaround fix and the itemized-deduction limits from FY2037, the AGI surtax from FY2040, the VAT at 2.88% from FY2035 with its rebate under G30 (`DEC-2026-11-25-14`, `-15`, `-16`, `DEC-2026-11-26-04`), and G17 B's hold on the clean-energy credits in FY2038-39 (`DEC-2026-11-25-03`). Priced by `models/bookings/fiscal_revision.py` `booking()`: $499.3B in FY2040 (the three steps $313.0B, the VAT net of its rebate $186.3B); PH-3 $47.2B over FY2038-39.
- **Engine:** `recovery-budget/model.py` gains `without_items()` and `revision_items()`, so a tool can build the booked case without the items it prices (fiscal_revision solves G24 B's VAT on the plan without G24 B; on itself it would solve to zero). Every case built otherwise carries them.
- **Results:** debt is 114.5% of GDP in FY2040, 113.3% in FY2045, 111.4% in FY2050 and 110.0% in FY2056, the decided goal (G23 B), against 117.8%, 121.4%, 124.5% and 129.3%. The general fund's gap is −$20.1B in FY2035 (+$57.3B), +$200.4B, +$83.9B and +$41.6B in FY2036-38, −$32.3B in FY2039, −$413.1B in FY2040 (+$86.2B), −$619.2B in FY2045, −$849.2B in FY2050 and −$1,071.5B in FY2056, and +$78.5B over FY2030-39 (+$1,225.9B). The health fund, its rate path and Social Security don't move.
- Current law and the CBO option change only in the hashes of the changed inputs.

## 0.7.0 (2026-11-27)

Espen changed G29 from C to A (`DEC-2026-11-26-03`): no law in the plan diverts Social Security payroll tax from the trust funds. One input changes; no change to the code or the interface. 0.6.0 was never on main.
- **G29 A:** the OASDI part of HX and HEX (0.28) goes to Social Security's trust funds from FY2031, HX's first year, as current law does (`settlement.json` `social_security_part` `from` 2031, not 2045). The recovery budget takes it off the general fund from then; HX-SS (`funds-ss-hx.csv`) starts in FY2031. Unified figures don't move.
- **Results:** debt is unchanged (121.4% of GDP in FY2045, 124.5% in FY2050, 129.3% in FY2056), as are the health fund's reserve ($250B standing, $62.7B drawn in FY2035) and the rate path. The general fund's gap is +$57.3B in FY2035 and +$86.2B in FY2040, falling to +$1.8B in FY2044 (it closed in every one of those years in 0.6.0); −$19.2B in FY2045, −$132.9B in FY2050 and −$189.4B in FY2056, as in 0.6.0; and +$1,225.9B over FY2030-39 ($718.5B). With the plan's package, Social Security's funds last to 2072, not 2069, and the 75-year balance is −1.07% of taxable payroll, not −1.17%.
- Current law and the CBO option change only in the hashes of the changed inputs.

## 0.6.0 (2026-11-26)

Espen's G29 and G30 decisions booked (`DEC-2026-11-26-03`, `-04`). New inputs and one new engine series; no change to the interface.
- **G29 C:** the OASDI part of the tax on former premiums (HX and HEX) is now 0.28, as memo G29 sources it, not the working 0.297 (`settlement.json` `source_shares` 0.72). It stays on the general fund through FY2044 and goes to Social Security's trust funds from FY2045 (`social_security_part`). The recovery budget takes it off the general fund from FY2045 (`social_security_part()`); the dedicated-fund engine books it as HX-SS (`funds-ss-hx.csv`, a new `direct` series). Unified figures don't move. With the plan's package, Social Security's funds last to 2069, not 2061, and the 75-year balance is −1.17% of taxable payroll, not −1.64%.
- **G29 R2:** a $250B standing reserve, with the rest of FY2030-34's surplus drawn against the FY2035 transfer: $312.7B built, $62.7B drawn, an FY2035 transfer of $304.6B. The rate rule, rerun on the $250B start, steps up in FY2043, a year earlier than in 0.5.0.
- **Results:** the plan's debt is 129.3% of GDP in FY2056, against 129.4% in 0.5.0. The general fund's gap is −$19.2B in FY2045, −$132.9B in FY2050 and −$189.4B in FY2056 (−$162.7B, −$322.2B and −$437.5B in 0.5.0), and $718.5B over FY2030-39 ($776.5B).
- **G30** is booked in `models/bookings/fiscal_revision.py` (the rebate's phase-out), not in this model's reference results.
- Current law and the CBO option change only in the hashes of the changed inputs.

## 0.5.0 (2026-11-26)

The health fund's sources weight HEX like HX (memo G29, finding 3; `settlement.json` `source_shares`). HEX, the tax on former premiums that the employer contribution takes back from HX, carries the same Social Security part as HX. 0.4.0 left HX's part out of the fund but kept HEX's take-back in full. A new input, with no change to the code or the interface.
- **Results:** the fund's reserve as built is $307.9B, up from $159.5B. The FY2035 transfer is $371.7B, down from $497.8B. The general fund's FY2030-39 gap is $776.5B, up from $628.1B, because the general fund now carries the take-back's Social Security part in FY2031-34. From FY2040 the general fund's gap doesn't move, since the law fixes its share.
- **The rate rule steps later:** 3.80% through FY2043, 4.05% FY2044-45, 4.30% FY2046-47, 4.05% FY2048-51, 4.30% FY2052-55 and 4.05% FY2056. The plan's debt in FY2056 is 129.4% of GDP, against 129.1% in 0.4.0 (0.4.0's entry says 129.3%, its figure before the HX fix). FY2040 stays 117.8%.
- Current law and the CBO option didn't move: their headers change only in the hashes of the changed inputs.

## 0.4.0 (2026-11-25)

Stage G step 11: the health fund booked as its own account (`DEC-2026-11-25-28`, `-30` to `-32`) and IMM-1 rebooked (I1 A, `-27`).
- **Interface:** the engine (`recovery-budget/model.py`) has a `health_fund()` account. Each case's rows add `health_fund_sources_bn`, `health_fund_spending_bn`, `health_fund_gf_transfer_bn` and `health_fund_reserve_bn`, and each case adds `health_fund`. The general fund's gap counts only the transfer to the fund. The settlement's S06 takes a rate path (`settlement.json`), and the funds model a third `direct` Social Security line, IMM-1-SS.
- **Results:** the plan's debt in FY2056 is 129.3% of GDP, down from 131.5% in 0.3.0: 2.0 points from the fund's rule and 0.1 from IMM-1. FY2040 stays 117.8%. The plan's general-fund gap moves in FY2030-35 with the fund holding its early surplus; unified figures don't. Current law and the CBO option didn't move: their headers change only in the hashes of the changed inputs.

## 0.3.0 (2026-11-25)

The plan's figures moved with CLI-1's step-down after FY2039 (memo G25; #493's `fiscal-after.csv` row): a new input, no change to the code or the interface.
- Results: the plan (`results/plan.json`) has debt at 131.5% of GDP in FY2056, 1.6 points below 0.2.0's 133.1%; FY2040 stays 117.8%. Current law and the CBO option did not move; their headers change only in the hash of `fiscal-after.csv`.

## 0.2.0 (2026-11-25)

Stage H step H4: the model released to the toolkit standard (not marked "released": memo H1 is undecided).
- One command, `run.py --reform FILE --out DIR`, from a fresh clone: the baseline, ledger, paths and funds into DIR, then the reform against current law. Current law is the default; `reforms/` ships current law, a neutral CBO option (Mandatory Spending Option 2, SRC-1855) and the plan as booked (case `mixed`).
- The engine (`fiscal-model.py`, `fiscal-data.py`, `fiscal-profiles.py`, `ledger-build.py`, `funds-model.py`, `climate-integration.py`, `window.py` and four tests) moved to `engine/`, with shims at the old paths; `fiscal-model.py` takes `--out-dir`. The plan's bookings and dossier tools moved to `models/bookings/`.
- The card on `models/MODEL-CARD-TEMPLATE.md`: evidence map from `parameters.csv`, the owner role, `MOD-budget`, status working, the validation-convention table, known issues.
- Results on the toolkit's schema: `results/*.json` with the header.
- Results: no figure moved. `run-all.sh` reproduces every committed figure; only the source hashes in `recovery-budget.json` and `fiscal-recovery-model.json` changed, because the engine files they hash moved.

## 0.1.0 (2026-11-12)

The budget model as built in pieces B1 to B6 (`WORKFLOW.md`): the data layer, the provision library, the benchmarks (B4 milestone met by `DEC-2026-11-12-11`), the viewer. No results header; versioned here for the first time.
- Results: the reference figures before step H4.
