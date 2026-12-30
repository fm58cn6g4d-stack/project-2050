# Delivery-capacity model: changelog

Role: the version history of `MOD-delivery`, newest first, one entry per version under the rule in `models/schema/README.md` ("Versions"). Each entry says how far the headline results moved. Status: current.

## 0.37.0 (2026-12-29)

The booked plan's outlays follow MOD-energy 0.8.0 and the larger line-worker training (LAB-8L) and FY2029 apprentices (LAB-8; `spending_sort.csv`). `demand_world_build.csv` carries the new version label with the same build: it keeps the grid people would want, unlimited by line workers, because this model measures that shortage. No code or interface change.
- **Results:** the demand world's build, line-worker shortage and clean power don't move (71, 108 and 138 GW in 2030, 2033 and 2035). The rough inflation readings move by at most 0.001 point and the policy-rate readings by at most 0.006 point; business payments rise by up to $1.7B a year (FY2040).

## 0.36.0 (2026-12-29)

The demand world's build path (`demand_world_build.csv`) and the booked plan's outlays follow MOD-energy 0.7.0: factories grow with orders, and solar takes up what wind can't meet. No code or interface change.
- **Results:** the plan connects about 71 GW of wind and solar in 2030, 108 GW in 2033 and 138 GW in 2035 (63, 96 and 111 before), all within 2% of the goals (about 70, 110 and 140, `DEC-2026-12-04-47`). `test_delivery.py` holds all three years to within 10% again. Clean power in the demand world 73% in 2035 (was 69%) and 94% in 2040 (93%).

## 0.35.0 (2026-12-29)

The demand world's build path (`demand_world_build.csv`) and the booked plan's outlays follow MOD-energy 0.6.0: solar is charged for the batteries built with it. No code or interface change.
- **Results:** the plan connects about 63 GW of wind and solar in 2030, 9% under the goal of about 70 GW (`DEC-2026-12-04-47`; it was 11% under), but 96 GW in 2033 (goal 110) and 111 GW in 2035 (goal 140), 13% and 21% under, where both were within 10% before. `test_delivery.py` pins those two gaps until Espen decides on the goals. Clean power in the demand world 69% in 2035 (was 71%) and 93% in 2040 (94%).

## 0.34.0 (2026-12-28)

The booked plan's outlays follow MOD-budget 0.39.0: the worker guarantee moves to later coal closing years. No code or interface change.
- **Results:** the plan's payments to households that the model reads fall by up to about 0.1% in a year, and the rough inflation and policy-rate readings move by at most 0.002 point.

## 0.33.0 (2026-12-25)

The demand world's build path (`demand_world_build.csv`) and the booked plan's outlays follow MOD-energy 0.5.0: coal owners decide plant by plant, no one acts before the plan is law, and factories grow by degrees. No code or interface change.
- **Results:** the plan connects about 62.5 GW of wind and solar in 2030, 11% under the goal of about 70 GW (`DEC-2026-12-04-47`); 2033 and 2035 stay within 10%. `test_delivery.py` pins the 2030 gap until Espen decides on the goal.

## 0.32.0 (2026-12-24)

The demand world's build path (`demand_world_build.csv`) follows MOD-energy 0.4.0, which charges the clean standard on suppliers' sales, not generation. No code or interface change.
- **Results:** in the demand world, the plan's clean power 74.2% in 2035 (was 74.3%) and 95% in 2040 (unchanged); current law unchanged. The 2031 central construction gap falls (line-building reading A: 400 workers, was 700); in the stress case the electrician gap of 2039 rises about 1,200. The other worker gaps move by less than 5%, and by less than 1,000 workers.
- **Results, the budget's option C booking (MOD-budget 0.37.0, `DEC-2026-12-24-05`):** the booked plan's outlays and receipts the model reads move with the rebooked C3A, CXA and CLI-1 (building outlays about 2-6% higher in FY2030-39, business receipts lower); the demand-pressure readings follow the larger deficit (the rough inflation reading 0.167 points, was 0.165; the rough policy-rate reading 0.806, was 0.797) and the interest cost of one point is up about $0.1B.

## 0.31.0 (2026-12-24)

The budget model's new baseline (MOD-budget 0.36.0: the 2026 farm bill's SNAP cost-share delay, ADJ-S1 and ADJ-S2) raises the debt the interest cost of a point of output gap is measured on. No code or interface change.
- **Results:** the interest cost of one point, $387.6B (was $387.4B) in the first case reported, and up by about $0.1B in each case; no other figure moved.

## 0.30.0 (2026-12-24)

The demand world's build path (`demand_world_build.csv`) follows MOD-energy 0.3.0, which counts 59 GW of existing plants toward the reserve and takes the plant credits off prices once. No code or interface change.
- **Results:** in the demand world, the plan's clean power 74% in 2035 (was 73%) and 95% in 2040 (unchanged); current law 60% in 2040 (was 63%). Current law builds less wind and solar in 2036-40 (47 GW in 2040, was 63). The central worker gaps of 2031 shrink (line-building reading A: electricians 2,700, was 4,100; construction 700, was 5,600); in the stress case the gaps last about two years longer. Line workers stay the binding trade, short by the same 29,000 at the 2036 peak.

## 0.29.0 (2026-12-23)

The change calendar adds the regional grid design's two dated federal steps: FERC's rule requiring transmission providers outside the regional markets to join an independent interconnection plan, 12 months after the clean power and climate act (CLI-6A.04, `DEC-2026-12-23-02`), and the Texas offer's close at 18 months, when DOE moves uncommitted money and FERC reassigns the Texas-border transfer minimums (CLI-10.04, CLI-6A.01, `DEC-2026-12-23-01`, `-03`). With the act in 2029-30, both fall in 2031. No code or interface change.
- **Results:** DOE and FERC's 2031 load has two more changes that are not major (other 1 to 3); major changes stay 2 and the flag stays raised. All 2031 offices together: other 36 to 38. Nothing else moves.

## 0.28.0 (2026-12-23)

The change calendar's rows citing `dossiers/clean-power/5-delivery.md` follow its new line numbers, after the regional grid design's two timeline rows (`DEC-2026-12-23-02`, `-03`). No new events, and no code or interface change.
- **Results:** unchanged apart from the inputs' hashes.

## 0.27.0 (2026-12-23)

The change calendar follows the clean power delivery timeline's grid dates (`DEC-2026-12-04-22`): DOE publishes the first national-interest list in 2029-30, not about 2031, and the first one-year windows close by 2031, not 2032. Rows citing `dossiers/clean-power/5-delivery.md` follow its new line numbers. No code or interface change.
- **Results:** change load only: DOE and FERC's raised year moves from 2032 to 2031 (two major changes), and one other change moves into 2030. Staffing and capacity paths unchanged.

## 0.26.0 (2026-12-23)

The change calendar (`change_events.csv`) follows the clean power delivery timeline's December 22 dates (`DEC-2026-12-22-03`, `-06`; the climate clean-up's second step): the first automatic bill credits go out in winter 2029-30, not 2030-31, and the transition guarantee covers closures from R1's enactment (about February 2029), not January 1, 2030. Every row citing `dossiers/clean-power/5-delivery.md` follows its new line numbers. No code or interface change.
- **Results:** change load only: three major changes move from 2030 to 2029 (state LIHEAP offices, state unemployment agencies and Labor's guarantee office), so 2029 has 18 major changes and 2030 has 45; Labor becomes a high-load office in 2029 (three major changes) and is no longer raised in 2030. Staffing and capacity paths unchanged.

## 0.25.0 (2026-12-23)

The change calendar gets back rail diesel's October 2030 start, as its own rule change for the IRS. 0.24.0 dropped it when it moved the two per-mile charges to 2031 (found by Codex on #754). No code or interface change.
- **Results:** the IRS has one more other (not major) change in 2030. Major changes, staffing and capacity paths unchanged.

## 0.24.0 (2026-12-23)

The change calendar (`change_events.csv`) follows two dates the dossiers had carried past their decisions: the clean-vehicle and weight-distance charges begin in 2031, not 2030 (`DEC-2026-12-04-19`, as booked), and housing stage 2 does not become a right in 2037 (`DEC-2026-11-24-09`), so its two events are dropped. No code or interface change.
- **Results:** change load only: the IRS's peak falls from 9 to 8 major changes in 2030, and state motor vehicle and transportation departments are no longer flagged as raised. In `findings.md`, one major change moves from 2030 to 2031 for state offices and one for federal offices. Staffing and capacity paths unchanged.

## 0.23.0 (2026-12-22)

The December 22 climate answers (`climate_r1_booking.py`): the whole budget the model reads carries CLI-5H1, CLI-1R1, CLI-11R1, CLI-5HA and CLI-1HC, and two FY2029 lines (CLI-11R1, CLI-5HA), sorted in `spending_sort.csv`: payments to households (the first winter, the 2029 cohort, 25C), public pay (HHS's LIHEAP office), and the R1 power credits mostly as income to owners (the energy model finds they add no building in 2029). No code or interface change.
- **Results:** staffing and capacity paths unchanged; the economy block's outlays follow the plan (about $18.5B more in FY2030).

## 0.22.0 (2026-12-21)

The consultation staff (`DEC-2026-12-21-04`): the whole budget the model reads carries XP-ESA-CONSULT and XP-NMFS-PERMIT, about $0.25B in FY2040, sorted in `spending_sort.csv` as public pay (the services' consultation biologists). No code or interface change.
- **Results:** staffing and capacity paths unchanged; the economy block's outlays follow the plan.

## 0.21.0 (2026-12-21)

The Corps' expansion, option C (`DEC-2026-12-20-02`): the whole budget the model reads carries XP-CORPS-REG and XP-CORPS-BLD, about $4.3B in FY2040, sorted in `spending_sort.csv` as public pay (the permit staff) and building by contract (construction, nine tenths building). No code or interface change.
- **Results:** staffing and capacity paths unchanged; the economy block's outlays follow the plan.

## 0.20.0 (2026-12-20)

The program stances' restores (`DEC-2026-12-19-01`, `-03`): the whole budget the model reads carries RST-NIH, RST-NSF and RST-CORPS, about $6B a year, sorted in `spending_sort.csv` as research grants (mostly purchases) and civil works (half building). No code or interface change.
- **Results:** staffing and capacity paths unchanged; the economy block's outlays follow the plan.

## 0.19.0 (2026-12-19)

Booking 3, the HS3-G6 joint re-estimate with G6's option D and its pay-fors (`DEC-2026-12-17-04`, `DEC-2026-12-18-01`, `-02`): the whole budget the model reads follows the booked plan (receipts only). No code or interface change.
- **Results:** staffing and capacity paths unchanged; the economy block's receipts follow the plan.

## 0.18.0 (2026-12-17)

The December 17 bookings (#723; `DEC-2026-12-17-01`, `-03`): the model reads the re-booked budget rows (EDU-10.03 smaller; the general fund's transportation draw a little larger with the fuel-tax steps on January 1). The 2029 act's change event says the first 3-cent step follows on January 1. No code or interface change.
- **Results:** no flag, year or case reading changes. The largest figure moved is construction's booked outlays exposed in the stress case, $830.9B (was $815.9B), from the larger transportation draw; the change event's wording is the only text change. A results change, so a minor version.

## 0.17.0 (2026-12-17)

OUT-03-T2's reading (ledger WS-142, `DEC-2026-12-11-11`): `outcome_care_jobs()` adds `outcome_care_jobs` to the results, the share of the three care lines' need (home care, under-3 care, pre-K: 2.84 million in the central case) filled in each year 2036-2045 by case, with the first year each case reaches 80% and all of it. Filled is the smaller of a group's need and what it can add by the year (`feasible`, extended past 2040 at the same growth). The decided dates (`DEC-2026-12-04-15`, `DEC-2026-12-08-01`) all fall by 2039, so the 2040 and 2045 readings are the same on the old and the new schedule; the workforce ramps still carry the dates the findings note assessed (0.14.0).
- **Results:** a new output only; no existing figure moves. Central: 66% in 2036, 90% in 2038, all of it in 2040 (the target: 80% by 2040, all by 2045, met). Favourable: all of it from 2036. Stress (an 8.8 million need at the low ceilings): 23% in 2040 and 39% in 2045. A results change, so a minor version.

## 0.16.0 (2026-12-16)

The education booking (stage I step I-4, PR #710; `DEC-2026-12-16-01`, `-03`): the model reads the budget model's re-booked education rows. The spending sort adds EDU-5.02, 5.04 and 5.06 (grants to students), EDU-6 (agency staff and systems), EDU-10.03 (services bought) and the revenue row EDU-5.05 (with the broad-based income tax lines). No code or interface change.
- **Results:** the economy-wide lines read the booked spending, so the push on demand is higher from FY2030 (central case FY2031 1.26% of potential output, was 1.20%; FY2036 2.38%, was 2.25%; FY2040 1.65%, was 1.52%). A results change, so a minor version.

## 0.15.0 (2026-12-08)

The states' payment at 90% (R07-R17 stage 2, batch 4; `DEC-2026-12-04-09`, `-12`): the model reads the budget model's re-booked rows. The spending sort labels S05 at 90% and adds S22 (the holdout states' long-term care gap, a state payment not collected, sorted as S05). No code or interface change.
- **Results:** the economy-wide lines read the booked spending, so the push on demand is higher from FY2031, most from FY2036 when the long-term care transfer starts (central case FY2036 2.9% of potential output, was 2.8%; FY2040 2.3%, was 2.15%). The clinical price table's exposed outlays rise to $3,042B (was $3,003B). No workforce or agency-hiring figure moves. A results change, so a minor version.

## 0.14.0 (2026-12-07)

The care dates Espen moved on December 4 (`DEC-2026-12-04-15`, `-16`, `-50`; R07-R17 stage 2, batch 3b): `change_events.csv` follows the care dossier's new timeline (`dossiers/care/5bcd-delivery.md`, part 3). The long-term care transfer, the states' payment, the assessors and the fiscal agents move to January 1, 2036; new users' later tiers to 2036-38 and everyone served to January 1, 2039; pre-K for every 3-year-old to 2036-37 (now its own event; the federal shares still step in 2033-34); early educators' parity to 2034-35. The workforce lines' ramps (`ramp_home_care`, `ramp_under3`, `ramp_prek`) keep the dates the findings note assessed. No code or interface change.
- **Results:** the change calendar's major changes on state offices are 3 in 2033, 1 in 2035 and 4 in 2036 (were 4, 4 and 0), and on federal offices 3 in 2035 and 2 in 2036 (were 4 and 0). The economy-wide lines read the booked spending, so the push on demand is lower in FY2032-37 (FY2036 2.8% of potential output, was 3.0%); no workforce or agency-hiring figure moves. A results change, so a minor version.

## 0.13.0 (2026-12-06)

The estimation-bias audit's C3, C4, C5 and C7 (R07-R17 stage 2, batch 3): the model reads the budget model's re-estimated rows. Two new lines in the spending sort: S20 (the VAT's price step, payments to households) and S21 (the offset going away, the consumption tax). No code or interface change.
- **Results:** the demand-pressure readings follow the booked path. A results change, so a minor version.

## 0.12.0 (2026-12-06)

M1 A (`DEC-2026-12-05-15`; R07-R17 stage 2, batch 2): the model reads the budget model's lower corporate rows (G1 and G5 at JCT's scores). No code, input or interface change.
- **Results:** the business receipts the IRS's workload reads (`r_business`) fall about 17-20% a year (FY2030 $264.5B, was $330.1B); the demand-pressure readings follow the larger deficit (the rough inflation reading 0.172 points, was 0.166; the rough policy-rate reading 0.829, was 0.804; `demand_push_pct`, `tax_pull_bn` and the interest cost of a point move with them). A results change, so a minor version.

## 0.11.0 (2026-12-05)

- **Fixed: the 2030 line cap ignored the first-year share** (Codex on #597). `demand_world.line_caps` converts the line workers the plan can add into transmission growth; in 2030 the delivery balance asks for only `build_first_year_share` (0.5) of the year's work, so the same workers staff twice the growth. The cap now divides by the share in 2030. A minor version: the `demand_world` results move.
- **Results:** only `demand_world.line_check` and `demand_world_build.csv`'s capped cases move. 2035 clean power with transmission held to what line workers can staff: reading A as planned 71.3% (was 71.7%; 71% rounded, was 72%); reading A with both levers 72.4% (unchanged); reading B as planned 67.1% (was 67.0%) and with both levers 69.6% (unchanged). Reading B's 2030 wind and solar build 69 GW (was 66). No other figure moved.

## 0.10.0 (2026-12-05)

- **The energy model's demand world** (`DEC-2026-12-04-49`). A minor version: a new scenario layer, and one change event moved. `demand_world.py` reruns MOD-energy's engine (0.2.3) on `baaja_run.py`'s cases `decided_L` and `cl_L` (Path L, the decided set and 2029 current law, every demand mechanism on) in a child process and writes the yearly solar, wind, battery and transmission build to `demand_world_build.csv`, so the scenario reads the energy model's outputs, not hand-set inputs; a test fails if the file is stale. It then runs stage 2's own arithmetic for electricians, line workers and construction trades with that build in place of `build_paths.csv`'s power and grid lines, on two readings (A: the plan less current law; B: the whole ramp, counting current law's own build above today's 2026 pace), with four levers (training a year or two earlier, the growth ceiling at its high end, training a year earlier with the high ceiling). It also reruns the engine with transmission growth capped at what each reading's line workers can staff.
- **The democracy act in 2029** (#592, `DEC-2026-12-04-45`): DEM-11's first grants to election offices, quoted from `dossiers/foundations/democratic-renewal/5-delivery.md` line 224, move from "spring 2030 the outer date" to the 2029 working enactment (`change_events.csv`; the research copy too, with the EAC and FEC restructuring).
- **Results:** new key `demand_world`. The change-load calendar moves by that one event: state and local election offices carry 1 major change in 2029 (was 0) and 3 in 2030 (was 4); all offices together carry 15 major changes in 2029 (was 14) and 50 in 2030 (was 51); election offices stay high in 2030. No other figure moved. Central: electricians short only in 2031 (about 4,000, 11% of the need; growth needed 2.2 points against a ceiling of 2.0); line workers short 2031-40 on reading A (peak about 29,000 in 2036, about two-thirds of the need; about 13,000 with both levers) and every year on reading B (peak about 52,000, three-quarters); construction trades about 6,000 short in 2031 on A (growth needed 2.04 points against 2.0) and are short in 2031-32 on B (peak about 49,000). With transmission held to what line workers can staff, 2035 clean power is 72% on A (with or without the levers) and 67% on B (70% with early training and larger apprenticeships). Built on MOD-energy 0.2.3; on 0.2.2 reading A's line workers were about 15,000 short at the peak and 2035 held at 73%.

## 0.9.1 (2026-12-04)

- **Option 2's levers** (demand-responsive transmission in the energy engine; the lead's brief of December 4 at Espen's request). `baaja_paths.csv` gains the transmission response's levers (`tx_r0`, `tx_r1` and its ends, the four pressure weights, and the line-mile ceiling: `tx_cap_miles_start`, `tx_cap_growth` and its ends, `tx_cap_miles_max`), each with its basis. The energy model reads them (`models/tools/energy/baaja_run.py`; engine option `txDemand`). A patch: nothing in this model's own arithmetic reads them.
- **Results:** input hash only; no figure moved.

## 0.9.0 (2026-12-04)

- **BAAJA in the baseline, under two capacity paths** (Espen, December 4, 2026; `DEC-2026-12-04-42`). A minor version: a new scenario layer that leaves every existing result unchanged. `baaja.py` reads `baaja_paths.csv` (each path's levers by year, each with its basis) and `baaja_agencies.csv` (FERC, Energy, BLM, FWS, the Corps' regulatory program, EPA, NOAA Fisheries, HUD and FHWA: staff in September 2024 and 2026 from OPM's files, targets, records). It gives each agency's staff by fiscal year on Path E (Congress raises staff over FY2027-29) and Path L (small increases, most re-staffing in 2029), on both readings of the record; the verdicts; a permitting capacity index; BAAJA's effect by year for the energy engine; the public builder's first lines; and HUD's staff against the plan's path. `models/tools/energy/baaja_run.py` runs the energy engine on them (two engine options added, `permitPath` and `gridStart`; defaults unchanged, so `MOD-energy`'s results of record do not move). BAAJA's effect on transmission growth is set in the same levers file: central 2.0 points (about 60% of RFF's gain), the engine's default 1.0 as the low end and RFF's figure as the high end (Espen, December 4: shift the range up for the plan's provisions and a Democratic government from 2029).
- **The review of #588:** Path L's builder starts in 2030, as decided (`DEC-2026-12-04-22`); its thinner review staff already stretch its review, so the 2031 start counted the understaffing twice. First lines now arrive in 2037 on both paths. The BAAJA verdict for reaching a target in its due year is "just in time", since "tight" is the hiring calendar's word for another test.
- **Clean power's dates follow the decisions** (asked by the lead, December 4): the carbon fee starts in January 2031 (`DEC-2026-12-02-05`), with the first dividend in October-December 2030 and the first excise returns in April 2031; the child benefit starts on enactment in 2029 (`DEC-2026-12-04-32`). `dossiers/clean-power/5-delivery.md` and the eight change events that quote it (and the research copy) move together.
- **Results:** new key `baaja_paths`. The change-load calendar moves with the clean-power dates: the IRS has 9 major changes in 2030 (was 11) and 6 in 2031 (was 4); EPA's and the Fiscal Service's dividend and price events move from 2030 to 2031; federal offices carry 32 major changes in 2030 (was 36) and 19 in 2031 (was 15). No other figure moved. Every permitting agency is late on both paths and both readings (Path E about two years sooner than Path L); HUD reaches the plan's target in FY2038-40 on Path E against FY2040 or later on Path L (not by 2040 on both readings before).

## 0.8.0 (2026-12-04)

- **Three points from the review of #577.** (1) The agency hiring test now shows two readings of each agency's record side by side: as a percentage of its size (as before) and as staff added a year (`agency_hiring.csv`: `record_staff_sustained`, `record_staff_best_year`, the numbers already quoted in `record_basis`; `institutions.py`: `status_by_number`, `readings_agree`, `by_number` in each case). Six agencies are smaller in September 2026 than when they set their records and four are larger (CMS, USCIS, the immigration courts, FEMA; corrected after the review of #584), so the readings differ, in opposite directions; the model does not choose. The findings note has a generated table of both. (2) The delay sensitivity (`sensitivity.required_pts_by_delay`) runs to six years, not three, so the child-care figures the findings note quotes for four and six years are in `results.json`. (3) The card says the unscaled demand weights err toward flagging, and BM-DEL-18 (construction in 2013-18) is listed as in-sample, not independent, because `ceiling_pts_construction` cites the same years: five independent rows, all passing, and one in-sample miss.
- **Results:** no existing figure moved. New: six agencies are late on either reading (HUD and USDA Rural Development not by 2040 on both; USCIS six years late by percentage, nine by number; Wage and Hour three and five; OSHA not by 2040 and five; immigration courts one year and not by 2040). The IRS is tight on both. Three verdicts depend on the reading: Social Security (late by a year; tight), CMS (tight; late by a year), FEMA (on time; tight).

## 0.7.0 (2026-12-04)

- **Labels and provenance only, from #580** (the states' payment as one opt-in election, `DEC-2026-12-04-09`). A minor version, because the results' labels change (`models/schema/README.md`, "Versions"). Five change events quote lines of `dossiers/care/5-delivery.md` and `5bcd-delivery.md` that #580 rewrote. Their quotes now match the new lines, and their labels say what applies to states that join under HLT-7.17's election: wave 1's Medicaid and CHIP children, the first cohort's 90% payment, Treasury's collection with each state's consent, and the January 1, 2035 move of Medicaid home care users and the 90% long-term care payment (`change_events.csv`). The research copy (`dossiers/foundations/delivery-capacity/research/data/change_events_all.csv`) has the same changes.
- **Results:** labels and input hash only. No count, date, flag or figure moved: the model still counts every state's events, as if every state joins.

## 0.6.1 (2026-12-04)

- **One fix from Codex's third review of #577.** The stress and favourable cases of the economy-wide indicator took the same end of CBO's range for spending and for taxes, which partly cancel because taxes are subtracted. The stress case now pairs the high spending weights with the low tax weights, and the favourable case the reverse (`economy.py`). The weight on broad taxes also weights the spending that replaces private payments and the health swap; their net is a tax in every year, so it takes the tax side. A test holds the stress reading at or above central, and central at or above favourable, in every year.
- **Results:** central case unchanged. Stress: the push on demand in FY2030 is 4.40% of potential output (was 3.19%) and the reading against CBO's gap 2.72% (was 1.80%); FY2029 1.98% (was 1.70%); both years stay flagged raised, none high (the high line is 3.0). Favourable: the push is at or below zero in every year (was 0.3% to 0.9%); no year flagged, as before. No flag, verdict or recommendation moved.

## 0.6.0 (2026-12-04)

- **Two fixes from Codex's review of #577.** (1) An agency's first dated need is now a point in time, not the end of the fiscal year that contains it (`agency_hiring.csv`: `first_need_at`, `first_need_date`): USCIS's filing window opens on October 1, 2030, the first day of FY2031, so its staff are due by the end of FY2030, not FY2031; the IRS's, SSA's, HUD's and CMS's first needs fall inside a fiscal year and are read at that date. (2) The cap on the clean-energy credits in FY2038-39 (settlement S17) is sorted as the credits it reduces, not as bookkeeping (`spending_sort.csv`).
- **Results:** USCIS is late by six years, not five, and a year late even at its best single year held every year (it needs 29% a year for two years, not 18.5% for three); at its first dated need it has 21% of the added staff, not 32%. Share of added staff on board at the first dated need: IRS 31% (was 36%), SSA 12% (16%), CMS 25% (41%), HUD 5% (6%). Economy-wide: the new claim on real resources in FY2038 and FY2039 is 1.73% and 1.70% of potential output (was 1.75% and 1.73%), the push on demand 2.76% and 2.61% (was 2.80% and 2.65%); no flag moved. Nothing else moved.

## 0.5.1 (2026-12-04)

- **Two nits from the review of #575:** the care pool reads its start year from its members' `supply_start` parameters instead of a fixed 2030; the card says a building line's "by" year is its peak year, not a due date. (The reviewer's third nit, the replacement-battery undercount in 0.2.0, was fixed in 0.3.0.)
- **Results:** no figure moved.

## 0.5.0 (2026-12-04)

- **Stage 5:** thirteen more validation rows (`BM-DEL-12` to `-24`): four check the hiring and physical records against the research series; nine run the model's flags on past surges, six of them independent (construction in 2003-06, 2013-18 and 2021-24, health jobs after 2014, the Korean War build-up, the early-1980s build-up) and three the episodes the economy-wide thresholds were set between. Five of the six independent rows pass; the 2013-18 construction recovery is a miss, explained in the card. `remedies` (how much later each group's schedule would have to run to fit) is a new results key; `findings_tables.py` writes the generated tables of the findings note (`dossiers/foundations/delivery-capacity/findings.md`), and a test keeps them current.
- **Results:** no existing figure moved. New: child care and pre-K fit the central ceiling six years later than planned and the high ceiling two years later; home care two years later; line workers three; heating and cooling installers one.

## 0.4.0 (2026-12-04)

- **Stage 4:** room in the whole economy and the price table (`economy.py`; Espen's inflation-risk decision, `DEC-2026-12-03-12`). `spending_sort.csv` sorts every booked line of the budget model's case `mixed` by kind of spending and by who pays; two indicators by fiscal year against CBO's output gap (the new claim on real resources and the push on demand, with CBO's multiplier ranges as weights); a year-by-year price flag for each worker group (`year_flags`); the sector-by-year price table with who bears it and a rough size from past episodes; the VAT's one-time price step. New results keys `economy` and `price_table`.
- **Results:** no existing figure moved. New (central; favourable and stress in brackets): the plan's new claim on workers and materials rises from 0.8% of potential output in FY2030 to 1.7% in FY2036 (1.3, 2.1); its push on demand is 1.9% in FY2030 (0.7, 3.2) and 2.9% in FY2036 (1.0, 4.8). Read as a change against CBO's gap, FY2029 and FY2030 are flagged raised (about +1.1 points each; not flagged in the favourable case) and no year is flagged high; rough size 0.2 point of inflation (0 to 0.5). By sector, child care is high in 2031-35, grid equipment and line crews high in 2030-40, heat pumps high in 2031-40, construction and home care raised. The VAT is a one-time step of about 0.9% in consumer prices from FY2035.

## 0.3.0 (2026-12-04)

- **Stage 3:** the agency hiring calendar (`agency_hiring.csv`: ten agencies, OPM staff records 2005-2026), the change-load calendar (`change_events.csv`: 272 dated changes on 24 kinds of office, each quoted from a dossier line that a test re-reads) and the named physical limits (`physical_limits.csv`: wind and solar connections, batteries, high-voltage lines, heat pumps, homes, transformers), in `institutions.py`. New results keys `institutions` and `physical_limits`.
- **Two changes to stage 2:** storage now counts the batteries installed to replace worn-out ones (Codex's review of #575); and the first building year is phased, half of the measured 2030 build wanted in 2030 (`build_first_year_share`; a third favourable, all of it in the stress case), because the programs open during the year and part of the step is the energy model's investors acting early.
- **Results:** care and health did not move. Building: electricians go from short in 2030 to tight (1.5 points a year needed against a ceiling of 2.0, was 2.9); construction trades stay tight (1.7 points against 2.0, was 2.0); line workers stay short in 2030-37 (2.8 points against 1.5, was 3.7); clean-power building peaks at 113,000 workers, not 106,000. New: at their best past pace HUD, OSHA and USDA Rural Development do not reach the plan's staff by 2040, USCIS is five years late, Wage and Hour three, SSA and the immigration courts one; the IRS and CMS are tight; FEMA is on time. The IRS has 11 major changes in 2030, HUD 7; five kinds of state office have three or more in one year. Wind and solar connections, batteries and heat pumps are above the record in every year from 2030 or 2031; high-voltage miles and homes are inside it.

## 0.2.0 (2026-12-03)

- **Stage 2:** four worker groups (construction trades, electricians, line workers, heating and cooling installers) and eight building lines for clean power, the grid, housing, transportation and heat pumps, from the plan's build above current law (`build_paths.csv`, `build_paths.py`); the shared care pool (`care_pool`); the schedule sensitivity (`sensitivity`).
- **Fixes from the review of #570:** the growth ceiling is added to baseline growth, not compounded on top of it (Codex); an initiative counts as staffed only from the year its demand stays met (Codex); physicians' demand and supply use one base, BLS's jobs (reviewer); the sharing rule's label says what the code does (reviewer).
- **Results:** stage 1's readings hold: the long-term care benefit two years late, child care and pre-K six years late, nurses and physicians tight but on time. Inside them: home care's shortfall in 2037 is 490,000, not 456,000; physicians needed are 43,000, not 50,000; in the stress case nursing-home nurses are staffed in 2037, not 2032. New: construction trades as a whole are tight but covered (2.0 points a year needed against a ceiling of 2.0); line workers are short in 2030-37; electricians are short in 2030 and heating and cooling installers in 2032. Taken as one pool, home care, child care and nursing homes need 3.6 points a year against a pooled ceiling of 3.0.

## 0.1.0 (2026-12-03)

- **First version** (stage 1 of the design in `dossiers/foundations/notes/fable-2a-workforce-design.md`, approved by Espen on December 3, 2026): the supply layer (BLS's 2025-35 projections by worker group, CBO's labor force, the immigration model's added workers), demand by year for care, child care and health (the care dossier's arithmetic, imported), the balance with years late, and the price-pressure flag.
- **Results:** first results, so nothing moved. Central case: the long-term care benefit (HLT-9) is staffed two years late (2039, not 2037); child care under 3 and pre-K (FAM-2) six years late (2040, not 2034); nurses and physicians for the single health plan are tight but on time. Care, child care and health need about 2.6 million more workers by 2036, against labor force growth of 5.1 million over 2029-36.
