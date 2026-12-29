# Climate: where the money comes from, reconciliation or annual appropriations

Role: for each climate provision, whether its money is meant to be enacted once in a reconciliation act (mandatory spending, a tax credit or a fee) or appropriated each year in the ordinary appropriations bills, and from which year. Reflects Espen's answers of December 22 (`climate-decisions-2026-12-22.md`). Sources: the clean power and transportation specifications' vehicle tables, and `models/data/inputs/ledger-bills.csv` (the "rail" column). Agent-Author: claude-code session_01UQzgBt2tbuQNVWrXeVfNgW. Status: a working map for the booking and the clean-up that follow Espen's answers; nothing in it is booked or decided beyond those answers. Rechecked against `main` at 9c9cbc4 on December 22: the ledger rails in part 4 are as stated (every row named is still on R2, CLI-7 on FLOOR); changed lines are marked *(December 22)*.

**Two kinds of money**
- **Reconciliation:** enacted once, and paid every year without another vote: mandatory spending, tax credits and fees. The Byrd rule lets reconciliation carry only things that change spending or revenue, plus the terms that decide how much is paid.
- **Annual appropriations:** a program law says what the money is for. The amount is then voted each year in the regular appropriations bills ("to be appropriated normally"), so a later Congress can cut it.

Where this map differs from the ledger, the ledger is the one to fix (part 4).

## 1. Reconciliation money, by act

### R1: the 2029 reconciliation act (about February 2029)

| Provision | Kind of money | From |
| --- | --- | --- |
| The automatic bill credit (CLI-5H.01, .02), *moved from R3 (Dec 22)* | Mandatory, about $8B a year on top of LIHEAP's base | Winter 2029-30 (FY2030) |
| The LIHEAP backstop, *new (Dec 22)* | Mandatory, paid only if appropriations fall below the restored level | FY2030 |
| Bill protection (CLI-5L.01), *moved from R2 (Dec 22)* | Mandatory | FY2030 |
| Power and storage credits, 45Y and 48E (part of CLI-1A), *moved from R2 for projects starting construction after enactment (Dec 22; priced at about $13B over FY2030-39, mostly FY2030, `climate-r1-power-credits-pricing.md`)* | Tax credits (direct pay counts as outlays) | Enactment, 2029 |
| The worker transition guarantee (CLI-11.01 to .08), *moved from R3 (Dec 22)* | Mandatory; the general fund pays until the carbon fee starts | Job losses from enactment, 2029 |
| Wage insurance (LAB-18), into which the guarantee is written | Mandatory | 2029 |
| The methane fee (REV-C3.01), *moved from R3 (Dec 22)* | Revenue, charged on emissions from January 1, 2030; EPA's running costs as a small mandatory appropriation (working choice) | Calendar 2030 |
| Moving America's 2029 act (MOV-29) | Revenue (permanent, indexed fuel taxes with their steps; the clean-vehicle per-mile charge from October 1, 2031); general-fund grants "to carry out" rail and transit package one, with obligation deadlines; renewal top-ups | Fuel rates from October 1, 2029 |

### R2: the FY2030 reconciliation act (planned for summer 2029, the ledger's target the bookings use; the calendar model's central runs finish it about October 2029 to January 2030)

| Provision | Kind of money | From |
| --- | --- | --- |
| The carbon fee and its coverage (REV-C1A.01, C1G.01, .02, C1P.01) | Revenue | Charged from January 1, 2031 (`DEC-2026-12-02-05`) |
| The Climate Dividend (CLI-2A.01 to .04, CLI-2O.01) | A permanent, indefinite appropriation from the dividend account: never voted again | First payment October-December 2030 |
| The dividend's administration at the IRS (under $2B over the window) | **Recommended:** mandatory in R2, so the first payment can't be held up by an annual bill. Otherwise it is appropriated normally in IRS operations from FY2030. | FY2030 |
| Household and vehicle credits (the rest of CLI-1A), the retrofit credit (CLI-4R.01) | Tax credits | Tax year 2030 |
| Clean-industry contracts (CLI-9.01) | Mandatory | FY2030 |
| The first grid tranche (CLI-10G.01) | Mandatory, time-limited capital | FY2030 |
| Low-income heat pumps through Weatherization (CLI-5W.01) | Mandatory, added to Weatherization's normal grant | 2031 |
| Disaster capital (CLI-7K.01), NFIP's debt (CLI-7N.01), the reinsurance facility (CLI-7C.01), flood premium help (CLI-7.01's money) | Mandatory | FY2030 |
| Farms and forests (CLI-13A.01, CLI-13F.01) | Mandatory, through the existing USDA conservation programs | FY2030 |
| Registered apprenticeships for construction, energy and care (LAB-8) | Mandatory | FY2030 |

### R3: the FY2031 reconciliation act (about summer 2030)

| Provision | Kind of money | From |
| --- | --- | --- |
| The border adjustment (REV-C2.01) | Revenue | With the carbon fee, 2031 |
| The add-ons (CLI-5F.01): the transmission credit, 45X, the resilience credit, the Weatherization and LIHWAP add-ons, agricultural research, minerals, adaptation finance | Tax credits and mandatory spending | FY2031 |
| The second grid tranche and the public builders' borrowing limits (CLI-10.01, .02) | Mandatory, time-limited capital; the builders' borrowing is repaid from rates | FY2033 (but see part 3) |
| Moving America's 2030 act (MOV-30) | Revenue (the weight-distance charge, rail diesel, the aviation surcharge); general-fund grants for package two; top-ups | Rates from October 1, 2030 and 2031 |

## 2. Money to be appropriated normally each year

These have a program law (in a reconciliation act or a regular-order bill). The yearly amount is voted in the regular appropriations bills.

| What | Account | Appropriated normally from | About how much | Decision or source |
| --- | --- | --- | --- | --- |
| LIHEAP's block grant, restored | HHS, LIHEAP | **FY2029:** 10% above the prior year. **FY2030 on:** FY2024's level in real terms ($4.35B in FY2026 dollars), every year | Gap to CBO's baseline about $0.25-0.30B a year | `DEC-2026-12-01-04`, `DEC-2026-12-01-18`; the R1 backstop covers any shortfall |
| Weatherization's base grant | DOE, Weatherization | Every year, at least at its current level | Current level; the add-ons ride R2 and R3 | Existing machinery |
| Line-worker training (LAB-8L) | Labor, training | **FY2029** $0.15B; **FY2030-35** about $1.4B in all | About $0.2-0.3B a year | `DEC-2026-12-05-01`, `-03`; `DEC-2026-12-04-22` |
| Permitting staff for the grid and clean-power build (CLI-14P) | The permitting agencies (FERC, the Interior bureaus, the Corps, the Forest Service, DOE) | **FY2029** on | About $0.3B a year, growing with the economy | `DEC-2026-12-04-42` |
| Running the clean electricity standard, the clean-heat standard and the vehicle numbers (CLI-3, CLI-4) | EPA and DOE program accounts | FY2030 on, after the clean power and climate act | About $20B over FY2030-39 (CLI-3's booking) | The clean power and climate act authorizes; amounts appropriated each year |
| The greenhouse gas inventory (CLI-14.02) | EPA | FY2029 on (the work resumes by executive action on January 20, 2029) | Small | — |
| The higher post-disaster mitigation share and the disaster pieces' other rules (CLI-7.01's non-premium parts) | FEMA, the Disaster Relief Fund | Every year, through the Fund's normal appropriation and disaster adjustment | Part of CLI-7's $78B over the window | The Fund is appropriated each year today |
| Moving America's general-fund grants: freight and National Infrastructure Grants (MOV-31.27) and the expansion appropriations | DOT | **FY2032-36** | $17.24B of grants, plus the expansion appropriations | MOV-31 says "authorized to be appropriated" |
| Moving America's trust-fund programs (MOV-31 divisions B-D) | The Surface Transportation Trust Fund's three accounts | FY2032-36 | $936.57B authorized | Contract authority, a kind of mandatory budget authority, but each year's appropriations act sets an **obligation limitation**. In practice, how much is spent is voted yearly. |

## 3. Gaps and questions for the lead

1. **The public builder's start.** Espen moved the grid list and the public builder's start into 2029-30 (`DEC-2026-12-04-22`). The builder's money is still in CLI-10 (R3), booked "none before FY2033". Either the builder's start-up money goes into R2 (mandatory, from FY2030) or it is appropriated normally from FY2030. **Recommended:** R2, with the first grid tranche, since the list and the builder start together. This needs a booking.
2. **The dividend's administration:** confirm the R2 mandatory choice above, or leave it in IRS operations.
3. **The 2027-28 attempts** (LIHEAP's funding, NFIP's long reauthorization) don't change this map. Whatever passes moves into the 2029 baseline and lowers the bills' work, not their cost.
4. **FY2029** began October 1, 2028, before the new government. The FY2029 lines above (LIHEAP, line workers, permitting staff) assume the full-year FY2029 appropriations are finished in early 2029, as `DEC-2026-12-01-04` does.

## 4. Where the ledger's rails need to change

`models/data/inputs/ledger-bills.csv`, after the December 22 answers:

| Row | Ledger says | Should say |
| --- | --- | --- |
| CLI-5H (bill credit) | R2 | R1 |
| CLI-5L (bill protection) | R2 | R1 |
| CLI-11 (guarantee) | R2 | R1 |
| LAB-18 (wage insurance) | R2 | R1, per the labor specification (check) |
| REV-C3 (methane fee) | Inside CLI-5's financing, R3 | Its own receipts row, R1, from calendar 2030 |
| CLI-1 (credits) | R2 | R2, plus a new R1 row for the 45Y and 48E restoration (*December 22:* priced, about $13B, range $13-54B) |
| CLI-7 (disaster permanent pieces) | FLOOR, with $78B of money | Split: premium help R2; the mitigation share annual appropriations; the rules FLOOR |
| CLI-10 (second tranche, builder) | R2 | R3, per the specification, plus the builder's start (part 3, item 1) |
| CLI-3A, CLI-7, CLI-10, LAB-8 | Rails differ from the specifications | See `climate-inconsistencies-2026-12-17.md`, part 2 |

*Done in the clean-up's last step (`DEC-2026-12-22-12`):* CLI-5H, CLI-5L and CLI-11 (and CLI-5W, `DEC-2026-12-22-18`) are on R1; the methane fee's receipts row C3 is assigned to R1 in `models/data/budget/provisions.csv` and `votes-bills.csv` (row CLI-R1), still crediting CLI-5; the R1 rows for 45Y and 48E (CLI-1R1) and 25C (CLI-1HC) were booked in #753. Not done there: LAB-18, CLI-7's split and CLI-10's R3, which no December 22 answer decides. *December 28:* `climate-leftovers-2026-12-28.md` checks each: CLI-3A goes to FLOOR and CLI-10 to R3, as the specification has them; CLI-7 stays on the floor act with its premium help (66.2% of its money) split onto R2, not into annual appropriations (CLI-7.01); LAB-18 rides R2 with all the labor money, a question for Espen.
