# Climate: Espen's answers, December 22, 2026, and where the climate notes are

Role: the record of Espen's answers to the climate recommendations, for the lead to enter in `charter/decisions.md`, and an index of the climate notes. Agent-Author: claude-code session_01UQzgBt2tbuQNVWrXeVfNgW. Status: a record of Espen's answers of December 22, 2026; **the lead records them in `charter/decisions.md` as decision-log entries dated December 22, numbered from 03 (DEC-2026-12-22, -03 on)**, and that log, not this note, is the record of what was decided. Figures rechecked against `main` at 9c9cbc4 on December 22 (marked *(December 22, recheck)*); what Espen decided is unchanged. Landed on main with the other climate notes in the climate notes PR.

## Where everything is

All the notes are in `dossiers/foundations/notes/`:

| File | What it is |
| --- | --- |
| `climate-bills-analysis.md` | The December 14 write-up: 43 climate elements, the bills they ride, summaries and section-by-sections. *(December 22, recheck)* Now rechecked against main and corrected in place (the January 2031 fee start at about $36, clean heat, the credit ceiling, the net-GHG goal, transportation's dates and re-booked figures, the Corps decisions); it predates these answers, so its bill assignments are the ones before them. |
| `climate-bill-credit-r1-and-timing.md` | The steps to move the bill credit to R1, and other provisions to revisit for timing |
| `climate-inconsistencies-2026-12-17.md` | The audit: decisions not yet carried into the files, conflicts between files, conflicts between decision records, and corrections to my own notes |
| `climate-recommendations-2026-12-17.md` | The ten recommendations Espen answered below |
| `climate-decisions-2026-12-22.md` | This file: Espen's answers |
| `climate-funding-map-2026-12-22.md` | Where each climate dollar is meant to come from: reconciliation (mandatory money or revenue) or ordinary annual appropriations, by year |
| `climate-r1-power-credits-pricing.md` (and its `.py`) | *(December 22)* Answer 3 priced on the energy model |

## Espen's answers

Espen, December 22, 2026, replying to the recommendations' asks: "Yes to all except methane fee which should be enacted earlier than R2 since it's really just restoring something that was previously enacted and then delayed."

| # | Decision | Notes for the lead |
| --- | --- | --- |
| 1 | **The automatic bill credit (CLI-5H.01, .02) and bill protection (CLI-5L.01) are enacted in R1.** The first credits go out in winter 2029-30. States that can't match records in time pay on applications for that winter. The fixed yearly sum is kept and scaled down evenly if matched credits exceed it. | About $8B more, once, in FY2030 (about 0.0 points of FY2056 debt; *(December 22, recheck)* about +0.02 at two decimals, with booked FY2056 debt now 100.87%, past the about 100.9% accepted once AI-10 is booked). Correct the three dossiers that say "R1 by about mid-2029" to February 2029 (`DEC-2026-11-28-02`). R1's instructions must reach HELP and Energy and Commerce. |
| 2 | **LIHEAP keeps the booked split, with a backstop.** The restored block grant (RST-LIHEAP) stays in annual appropriations, and the bill credit's roughly $8B a year is mandatory. If appropriations for the block grant fall below the restored level, the credit's mandatory funding rises by the shortfall. | About 0.0 points while Congress funds the base. Fix CLI-5H.01's wording, which now says "LIHEAP made mandatory at about $12 billion", to: "a mandatory credit of about $8 billion a year on top of the restored block grant". The backstop rides R1 with the credit. |
| 3 | **R1 restores the power and storage credits (45Y, 48E) for projects that begin construction after R1 is enacted.** Household and vehicle credits stay in R2. | **To be priced on the energy model before it is booked.** My rough guess is $20-40B, about +0.1 points, and it is not a model result. If the price is well above that, bring Espen the narrower options (storage only, or regions short of capacity). *(December 22, recheck)* Priced: about $13B over FY2030-39, about +0.04 point (range $13-54B, +0.04 to +0.15; storage only about $2B), with no measurable change in building on the model; not above the guess, so no narrower option is needed. `climate-r1-power-credits-pricing.md`. Storage, nuclear and geothermal kept full credits under the 2025 law through 2033 (EV-CLP-222), so the restoration matters mainly for wind and solar. |
| 4 | **The worker transition guarantee (CLI-11.01 to .08) is enacted whole in R1,** covering job losses from R1's enactment. The general fund pays until the carbon fee starts (`DEC-2026-12-02-06`). | Under $1B more (*(December 22, recheck)* about +0.003 point). This removes LAB-18.07's reference to a law that doesn't exist yet. |
| 5 | **The methane fee (REV-C3.01) is restored in R1, not R2 or R3.** It restores the Inflation Reduction Act's waste emissions charge, which was enacted in 2022 and then delayed to 2034 by P.L. 119-21 (EV-CLP-232). | See "The methane fee in R1" below. |
| 6 | **Home repair's front door:** one application, one assessment and one income record, but eligibility flows one way only. A household eligible for LIHEAP, Weatherization or the bill credit is eligible for home repair automatically; not the reverse. The programs are not merged. | Answers the question HOU-12.03 left to clean power. HOU-12.03's text ("eligible for all of them") needs correcting. |
| 7 | **The charger credit (30C) and a Charging Gap award may be combined, but total federal support is capped at 80% of documented cost.** The award is reduced by the credit's value, stated at bidding. | A slight saving. Ends when the vehicle credits phase out after 2034. |
| 8 | **Buy Clean applies to federally funded highways, phased in:** concrete, cement and steel first; asphalt and glass once their environmental product declarations are common. Limits are set from published declarations and tighten every three years. Small projects are exempt. It is written in the clean power and climate act, and Moving America division B cross-refers. | No budget cost. |
| 9 | **The decision records are fixed as recommended:** (a) a correction entry records the credit hold at the booked $47.1B, not $52B (`DEC-2026-11-25-03`); (b) `DEC-2026-11-25-05`'s carbon fee step is marked changed by `-11-25-14` and not revived; (c) `DEC-2026-12-04-07`'s B3 clause is marked changed by `-12-08-02`; (d) `DEC-2026-12-04-48` stands, and the booking plan and RF-052 say "deferred"; (e) the standard's payments stay booked on the 73% path, disclosed as cautious, and are reconciled when the demand-responsive model arrives. | Record-keeping |
| 10 | **Clean-up order:** the public case and site first; then the clean power specification and a rebuilt `provisions.json` (carrying answers 1-5 in the same pass); then transportation, secure floor and fair financing; last the ledger rails and `votes-bills.csv`. | Steps 2-4 are routine. Step 1 is public, so Espen sees it before it goes up. |

## The methane fee in R1

**Decision:** R1 (about February 2029) restores the waste emissions charge. Recommended terms, for the lead to confirm with Espen if any is wrong:

- **When charges start:** on emissions from **January 1, 2030**, as the specification already books ($1,200 a ton in 2030, $1,350 in 2031, $1,500 from 2032). Enactment in February 2029 gives operators about ten months' notice, with no retroactive charge. The booked receipts (about $22B over FY2030-39) don't change, so the cost to the goals is zero. *(December 22, recheck)* The $22B is the revenue menu's C3 row (`ledger-revenue.csv`); it reaches the booked path through CLI-5's own financing and the tax offset (`models/bookings/clean_power_booking.py`), not as a row of its own. The only change is the vehicle, R3 to R1.
- **EPA's rule must be authorized explicitly.** Congress disapproved EPA's 2024 implementing rule under the Congressional Review Act (P.L. 119-2, March 14, 2025; EV-CLP-233). Under that act EPA may not reissue a rule "in substantially the same form" unless a later law specifically authorizes it. R1 should therefore say plainly that EPA shall issue the rule, and may reissue the disapproved rule's substance. Otherwise the restored charge can't be collected.
- **Implementing money:** EPA's costs of running the charge (reporting, audits and the exemption's certification) ride R1 as a small mandatory appropriation, as the Inflation Reduction Act's did. This is a working choice. If the lead prefers, they can be appropriated normally from FY2030.
- **Byrd rule:** the charge changes revenue, as it did when it was enacted by reconciliation in 2022, so it can ride R1. The exemption's audit and certification terms are conditions of the charge and ride with it (milestone review B-2, "money travels with its terms").
- **Files to change:** clean power `4-specification.md` (the vehicles table: move REV-C3.01 from R3 to R1), `provisions.json`, the ledger (REV-C3 is booked inside CLI-5's financing on the R3 rail, so its receipts need their own R1 entry), and the scenario's R1 contents (`dossiers/scenario/4-2029-plan.md`).

## What the lead needs to do

1. Enter answers 1-10 in `charter/decisions.md`, quoting Espen's reply above.
2. Price answer 3 (the R1 power and storage credits) on the energy model before booking it. *(December 22, recheck)* Done: `climate-r1-power-credits-pricing.md`.
3. Run the clean-up in the order of answer 10. The audit note lists every file and line to change.
4. Use `climate-funding-map-2026-12-22.md` to label each climate dollar as reconciliation or annual appropriations, by year.
