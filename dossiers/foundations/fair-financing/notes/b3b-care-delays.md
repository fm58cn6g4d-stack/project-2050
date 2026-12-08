# R07-R17 stage 2, batch 3b: the child care and long-term care delays

Role: the method and sources for batch 3b's booking, rows 1 and 2 of the decided-but-unbooked list ([`r07-r17-unbooked.md`](r07-r17-unbooked.md)): the child care and pre-K delay (`DEC-2026-12-04-15`) and the long-term care delay with the transfer a year later (`DEC-2026-12-04-16`, `-50`). Status: booked in R07-R17 stage 2, batch 3b, December 7, 2026. Written by `session_01UQzgBwGhe5HA3sM3jxcqtV`. The account mapping is [`b3b-care-delays-accounts.csv`](b3b-care-delays-accounts.csv). Both rows are decided savings: `booking` rows on the debt account that need no offset (`charter/STANDARDS.md`, "The debt goal").

**The whole federal budget first.** With batch 3b booked, the federal government runs an overall deficit of $2,410.8B in FY2040 (4.45% of GDP; $2,432.1B before). Debt held by the public is 116.6% of GDP in FY2040 (117.6% before) and **115.6% in FY2056 (116.6% before; 115.5% with the delays alone, before the restorations' re-estimates below)**, against the goal of under 100% (`DEC-2026-12-03-01`) and the aim of under 95% (`DEC-2026-12-05-11`).

## The timeline, written first

The care dossier's delivery timeline (`dossiers/care/5bcd-delivery.md`, part 3) and the provisions that carry the dates (`4bcd-specification.md`: HLT-4.01, HLT-9.02, 9.07, 9.08, FAM-2.03, FAM-2G.01) now read:

| Date | What | Decision |
| --- | --- | --- |
| 2031-37 | Child care and pre-K places grow with the staff hired, in about equal steps each year | `DEC-2026-12-04-15` |
| 2033-34 school year | Federal shares step to 80% (child care) and 75% (pre-K), as decided; the early educator salary scale's first step | unchanged |
| 2034-35 school year | Early educators at parity with elementary teachers (pulled forward from 2036-37; working date) | `DEC-2026-12-04-15` |
| January 1, 2035 | Health's last state cohort; nursing homes at 3.48 hours (paid in Medicaid until the benefit starts) | unchanged |
| December 31, 2035 | The bridge ends (one year later); the hold-harmless date | `DEC-2026-12-04-50` |
| January 1, 2036 | The long-term care benefit and transfer start: today's Medicaid users move, the top tiers' new users start, the plan pays the care part of nursing-home stays, joining states' payment begins, the floor moves into the plan's rates | `DEC-2026-12-04-50` |
| 2036-38 | The other tiers' new users start as the home care workforce allows: about two-thirds served in 2036, four-fifths in 2037, nine-tenths in 2038 (working choice) | `DEC-2026-12-04-16` |
| 2036-37 school year | Pre-K for every 3-year-old | `DEC-2026-12-04-15` |
| 2037-38 school year | Every child under 3 whose family wants a place is offered one | `DEC-2026-12-04-15` |
| January 1, 2039 | Everyone meeting the line is served | `DEC-2026-12-04-16` |

`dossiers/care/tools/care_timeline.py` holds these dates as numbers, and `care_bcd_path.py` and `status_rule.py` read them, so the cost path cannot drift from the timeline. Three readings are working choices, each labeled there:
- **"Keeping the January 2035 start" and the transfer.** `DEC-2026-12-04-16` kept the benefit's January 2035 start; `-50`, the same day, moved "the long-term care transfer" to January 2036, on the proposal in `dossiers/foundations/notes/baaja-paths.md` ("the long-term care benefit starts a year later"), which Espen accepted ("yes and yes"). The unbooked list priced it that way, and so does this booking: the benefit, the transfer, the states' payment and the floor in the plan's rates all start January 1, 2036. Espen asked to return to long-term care timing once everything else open is through (`-50`).
- **New users' schedule.** The share served each year is the delivery model's central hiring ceiling against the new users' workforce need (`models/tools/delivery/results.json`, run `RUN-delivery-2026-12-04-h`: 1.50, 1.78 and 2.07 million of 2.27 million new workers feasible in 2036, 2037 and 2038; all from 2039).
- **Parity's date.** "Pulled forward from 2036" has no date in the decision. The working date is the 2034-35 school year, midway between memo 15 A (parity in 2032-33) and memo 15 B as decided (2036-37), so the raise recruits ahead of the guarantee, as the delivery findings' option (a) asked. Parity is paid on the staff on board.

## What is booked

`care_bcd_path.py` is rebuilt on the timeline; `models/bookings/care_booking.py --write` (new) writes its derivation into the adopted inputs that `test_fiscal_care.py` checks (`fiscal-years.csv`, `fiscal-components.csv`, `fiscal-profiles.csv`, `ledger-bills.csv`, `incidence-phase-in.csv`, `ledger-dynamic.csv`). Each piece keeps its decided level in each year; the dates decide when it is paid and to how many:

| Row | Change | FY2030-39 ($B) | FY2040 ($B) |
| --- | --- | ---: | ---: |
| FAM-2 (child care, pre-K, educators' pay, territories) | Places from 2030-31's first year in equal steps to the mature program in 2037-38 (child care) and 2036-37 (pre-K); the 80% share from 2033-34 on the places offered; parity per worker in 2034-35, paid on the staff on board | −229 | 0 |
| HLT-9 (the benefit, the care part, the states' payment, the state option, room and board, territories, status rule) | From January 1, 2036; new users served as above; option 2's 10% lower tiers on the budgets paid | −336 (gross of S05) | +0.1 |
| HLT-10 (the floor in the plan's rates) | From January 1, 2036, on the hours served | −42 | 0 |
| HLT-4 (the bridge, the floor in Medicaid, Medicaid's small items, the territories' bridge) | One more year, to December 31, 2035 | +52 | 0 |
| S05 (the states' long-term care payment's other half, settlement) | Follows HLT-9's states' payment from 2036 (`settlement_booking.py --write`) | +115 | 0 |
| **Together** | | **about −440** | **about 0** |

Parts B-D are $3,108B over FY2030-39 as booked ($3,662B before) and $750B in FY2040 (unchanged). Section 6 of the care dossier (`dossiers/care/6bcd-cost.md`, part 1) decomposes the decided pieces' $549B: long-term care a year later with the bridge a year longer −$343B; new users on the workforce schedule against the old schedule a year later +$9B; child care and pre-K places −$222B; parity forward +$16B; reading the first years and the salary scale as equal steps −$9B.

## Full model against the quick estimate

**−1.09 points of FY2056 debt (116.62% → 115.53%) against the quick estimate's −1.2** (child care −0.5, long-term care −0.7; `goal_cost.py --estimate` with the unbooked list's arguments). FY2040 −1.01 points (quick −1.2).

- **Child care: about as quick.** The full path saves $229B over FY2032-37 against the quick $214B. From FY2035 the education fund carries 70% of FAM-2 in case `mixed`; its surplus is invested in Treasury bonds, so the whole saving reaches booked debt, as the booking plan's part 2, check 4, expected.
- **Long-term care: less than quick, about +0.2.** Net of the states' payment (S05 included) and the bridge's extra year, it saves about $210B over FY2035-39 against the quick $314B. The quick figure phased new users in a straight line; the workforce ceiling serves about two-thirds in the benefit's first year, more than the old schedule's half, so less is saved in 2036-38.
- **Option 2 on the budgets paid.** The booked path took the 10% lower tiers off every new user, served or not. It now applies to those served; that adds about $10B over the window. Small, and inside the figures above.

**The running total.** Batch 2 was +0.5 over its quick figure, batch 3 −1.7, batch 3b +0.1. Cumulatively the full model is now about 1.1 points below the quick figures. The scenario app (`models/tools/budget/scenario-app/`, its P4 pricer's starting point now without rows 1 and 2, `BOOKED_UNBOOKED_ROWS`) reads **Espen's P4 set at about 97.7%** in FY2056 (97.4% before; 97.6% with the delays alone) and the recommended way on at **about 93.8%** (93.5% before), the restorations' re-estimates below included. Inside the stop rule.

## What moves with it

- **The general fund before the settlement:** short in FY2036-39 and closing in FY2035 again (it was short every year FY2035-39). The settlement still closes every year from FY2040.
- **The health fund's rate path does not move:** the fund's rule, run on the rebuilt case, gives the booked path (a), 4.30% from FY2047 and 4.55% in FY2056 (`DEC-2026-12-07-03`), and the contribution share stays 0.282760.
- **Household tests.** Care reaches households later, so D3 falls in every fifth below the top (Q-G, FY2030-39 average): Q1 +$15,346 (was +$15,873), Q2 +$13,219 (+$13,743), Q3 +$10,821 (+$11,187), Q4 +$4,371 (+$4,546), after main's S20 recipient keys (#654). **B3 8.9% → 8.8%** (the states' long-term care payment, on state taxes, also starts a year later). F2's thinnest year stays Q4 in FY2030 at +$296. A2 81.6%, unchanged.
- **The delivery model's change calendar** (`MOD-delivery` 0.14.0) follows the dates: the 2035 peak of four major changes on state Medicaid offices splits into one in 2035 and four in 2036, which was the point of `-50`. Its care workforce ramps keep the dates the findings note assessed; re-running them on the new dates is owed (below).
- **Coverage.** Outlays placed by account: 78.3% / 86.6% / 89.1% in FY2030 / 2035 / 2040 (78.3 / 87.8 / 89.1 before); receipts 95.4 / 96.7 / 97.3, unchanged. FY2035's dip is arithmetic: two placed lines (the long-term care benefit and child care) are smaller that year. No line lost its placement (`DEC-2026-12-06-17`).
- **Model versions:** budget 0.21.0, household 0.16.0 and delivery 0.14.0, with changelogs (main's #654 took budget 0.20.0 and household 0.15.0).

## The restorations' re-estimates (RF-493, RF-496)

Batch 3 deferred two review findings on the restorations (`models/bookings/restorations.py`, `DEC-2026-12-01-18`) to this batch. Both are re-estimates, booked as their own `re-estimate` row:
- **RF-496, precision.** The ledger rounded each restoration row to $1B over FY2030-39, so Head Start booked $7.0B, not $7.5B; LIHEAP $3.0B, not $2.7B; TANF $44.0B, not $43.6B; the Social Services Block Grant $3.0B, not $3.4B. `ledger-build.py` now keeps these four rows to $0.1B (`EXACT_ROWS`).
- **RF-493, growth after FY2040.** TANF's and the block grant's amounts in law are flat, so the gap to their FY2024 real level grows faster than prices. They now carry the gap itself after the window in `fiscal-after.csv` through FY2050 (TANF $13.0B in FY2050, was $8.8B on the CPI), then the CPI.
- **Together: +0.08 points of FY2056 debt** (115.53% → 115.60%); FY2040 is unchanged.

## Owed, not done here

- **MOD-delivery's care ramps on the new dates** (`ramp_home_care`, `ramp_under3`, `ramp_prek` in `models/tools/delivery/parameters.csv`): the findings note's verdicts answer the old dates; a re-run would show whether the 2037-38 and 2039 dates fit the central ceilings (the findings say they need 3.4-3.9 points a year for child care, above the central 3.0).
- **Parity's working date** (2034-35) is a judgment the decision left open; if Espen meant another year, the cost moves by about $7-9B over FY2030-39 per year of difference (2033-34: +$7B; 2035-36: −$8B; 2036-37, the old date, −$17B), and not at all from FY2040.
