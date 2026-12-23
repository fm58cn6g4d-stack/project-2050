# The December 22 climate answers, booked

Role: the sizing note behind `models/bookings/climate_r1_booking.py`. It books the money in Espen's December 22 climate answers: `DEC-2026-12-22-03` to `-07` (the climate recommendations, moved toward R1) and `-17` and `-19` (two of the resident-delivery answers). It also reports the two checks Espen asked for, `-16` (the IRA home rebates) and `-18` (the cost per home of Weatherization's heat pumps). Status: booked (stage I, December 22, 2026). Espen's OK to book past the about 100.9% accepted: `DEC-2026-12-22-15` for `-03` to `-07`; `-17` and `-19` were decided with their costs ("Take all seven", on the lead's question that named them). No offset is named. The overshoot comes back at the next rightsizing (`DEC-2026-12-22-01`, `-15`).

**Result, from the full model run:** FY2056 debt **100.94%** of GDP (was 100.87%, +0.071 point); FY2040 112.34% (was 112.27%, +0.066 point); the FY2040 deficit +$1.4B. Details are in "What the booking does to the goals".

## What is booked: five new rows

None of the five changes an existing row. All are nominal dollars by federal fiscal year.

| Row | Decision | What it pays for | FY2029 | FY2030 | FY2031-39 | In all | Vehicle |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| CLI-5H1 | `-03` | The automatic bill credit's first winter, 2029-30: one more winter at the credit's added amount above LIHEAP's base | — | $8.0B | — | $8.0B | R1, mandatory |
| CLI-1R1 | `-05` | 45Y and 48E for wind, solar and storage beginning construction after R1's enactment and finished in 2029 | — | $6.46B | $4.53B (about $0.7B a year, FY2031-37) | $11.0B (*$11.5B before MOD-energy 0.3.0, December 23*) | R1, tax credits |
| CLI-11R1 | `-06` | The worker guarantee's 2029 cohort: closures from R1's enactment to September 2029 | $0.46B | $0.45B | $0.67B (the places' tax replacement, falling) | $1.58B | R1, mandatory |
| CLI-5HA | `-17` | HHS's LIHEAP office rebuilt: about 30 staff, the records match, technical assistance to states and tribes | $0.021B | $0.022B | about $0.02B a year, with prices | $0.26B (FY2029-39), then on | Annual appropriations |
| CLI-1HC | `-19` | 25C (home efficiency and heat pumps) for tax year 2029 | — | $3.0B | — | $3.0B | R1, tax credit |

FY2029 is booked in `fiscal-fy2029.csv`, as the other FY2029 lines are; FY2030 on is in `fiscal-years.csv`.

### How each is sized

- **CLI-5H1, $8B once.**
  - Memo 5 B sized the credit at "$12 billion a year against LIHEAP's $4 billion", so a winter of the credit adds about $8B above LIHEAP's base.
  - The booked credit's first winter is 2030-31 (FY2031), so winter 2029-30 is one more winter, paid in FY2030.
  - Bill protection (CLI-5L) is paid inside the credit, and its booked line already starts in FY2030, so it adds nothing here.
  - States that pay the first winter on applications (the fallback) spend within the same sum.
- **CLI-1R1, the energy model's central price.**
  - It is priced in `climate-r1-power-credits-pricing.md`: a quarter of 2029's finished wind, solar and storage qualifies, about $13B over FY2030-39 before the ceiling. The range is $13-54B, a quarter to all of 2029's builds.
  - **FY2038-39 are booked at zero.** The credits' FY2038-39 ceiling (`DEC-2026-11-25-03`, `-18`) is written into law over all of them, so wind's production credit for the 2029 projects, about $0.72B in each of those years, falls inside the cap.
  - Split for the accounts as CLI-1's non-vehicle credits are: 5% elective payment, 95% claimed against tax.
- **CLI-11R1, the dossier's own arithmetic.**
  - It uses `clean_power_path.py`: the 14,000 covered closures a year that its profile uses from 2030, times 8/12 for February-September 2029. The profile runs by fiscal year, so its booked FY2030 cohort already covers October-December 2029 closures (Codex's P2 on #753).
  - Workers are paid half in the closure year and half the next. The places' lost tax is replaced in full, then 10 points less a year for ten years.
  - The decision's quick estimate was "under $1B". That counted one year of worker payments only. The full cohort, with both years of payments and the places' ten-year tail, is about $1.6B. It is still small: about +0.005 point.
- **CLI-5HA, an estimate.**
  - HHS laid off about two dozen LIHEAP staff in April 2025 (EV-CLP-036, data, graded C).
  - About 30 staff at about $0.2M each with overhead is about $6M. The records match (SNAP, SSI and FDPIR rolls against LIHEAP grantees' vendor files) and technical assistance to states and tribes add about $14M.
  - That is $20M a year in FY2026 dollars, grown with prices, from FY2029. It is placed on ACF's program-direction account (075-1536), where CAP-7 places HHS's staff.
- **CLI-1HC, one year of 25C.**
  - JCT scored 25C's repeal at $21.2B through FY2034 (EV-CLP-215, analysis, graded C): about $2.4B a year.
  - Here the credit is refundable, so take-up is a little higher: about $3B, claimed on 2029 returns in FY2030. The point-of-sale transfer starts in 2030 with the other household credits.

### What is not booked, and why

- **`-04`, the LIHEAP backstop:** it pays only if appropriations fall below the restored level, and RST-LIHEAP books the restored level every year. So it books nothing. The trigger is in FY2024 real terms, as the restoration is.
- **`-07` and `-13`, the methane fee in R1:** charged from January 1, 2030, as already booked, so the receipts don't change. EPA's small running-cost appropriation isn't sized separately. It is inside the booked figure's administration, as the Inflation Reduction Act's was.
- **`-18`, Weatherization's heat pumps in R1, installs from 2030:** CLI-5W's booked money already starts in FY2030 (`fiscal-profiles.csv`), so moving the law to R1 costs nothing. The check is below.
- **Rails.** The answers also move CLI-5H, CLI-5L, CLI-11 and the methane fee to R1. The ledger's rails are the clean-up's last step (`DEC-2026-12-22-12`), so the existing rows keep their rails for now. The five new rows carry R1, or appropriations for CLI-5HA.

## What the booking does to the goals

| | Before (main at 3e83f72b) | After | Change |
| --- | ---: | ---: | ---: |
| FY2056 debt held by the public | 100.87% | **100.94%** | +0.071 point |
| FY2040 debt | 112.27% | 112.34% | +0.066 point |
| FY2050 debt | 105.05% | 105.13% | +0.079 point |
| FY2040 deficit | $2,026.9B | $2,028.3B | +$1.4B |
| Debt account, points to offset | −9.37 | −9.30 | |
| Household tests | A2 81.7%, B3 7.0%, F2 thinnest +$202 | A2 81.7%, B3 7.0%, F2 thinnest **+$241** | F2's thinnest margin (Q4 in FY2030) improves, from the bill credit's first winter |
| 75-year test | passes, +0.24% of payroll | passes, +0.24% | none |

By quick estimate (`goal_cost.py`'s rules of thumb on each row's path), the +0.071 splits as:
- CLI-5H1 about +0.024;
- CLI-1R1 about +0.033;
- CLI-11R1 about +0.005;
- CLI-5HA about +0.001;
- CLI-1HC about +0.009.

**The checkpoints.** FY2040 and FY2050 now run +0.07 and +0.08 point above the checkpoints set on December 21 (`DEC-2026-12-21-01`: 112.27%, 105.05%), past the 0.05 line. As #734 and #738 did, this booking resets them to its own path (112.339%, 105.129%; `models/tools/goal_cost.py`, CHECKPOINTS) for Espen to confirm with the PR's label. If Espen says no, the reset comes out and the booking waits for an offset.

## The two checks Espen asked for

### `-18`: what Weatherization's heat pumps cost per home

**Short answer:** about $15,000 a home in 2025 dollars, inside the range the program was sized on. The "about $35,000-40,000" in `climate-resident-delivery.md` (A6) came from dividing the money by the wrong number of homes.

- **What the booking pays for.** The legacy components table defines CLI-5W as "low-income heat-pump retrofits **tripled** (+0.5m homes/yr 2031-39)". It is funded at $67.5B in 2025 dollars ($0.084T nominal), at an estimated "$10-25k a home" (`legacy/sources/climate-portfolio-components.csv`, row CLI-5W; `climate-portfolio-allocation.md`, item 3).
  - The first 250,000 homes a year are in the add-ons' LIHEAP and Weatherization line (CLI-5F, `legacy/domains/domain-climate.md:174`, "Weatherization able to fund heat pumps"; the energy model's `wxHomes` 0.25).
  - CLI-5W adds 500,000 more.
  - $67.5B over 4.5 million homes (2031-39) is $15,000 a home.
- **So there is no double count.** The add-ons pay for the first 250,000 homes a year and CLI-5W for 500,000 more: 750,000 in all.
- **Two things to fix, neither a booking:**
  - **The specification's wording.** CLI-5W.01 (`clean-power/4-specification.md:105`) says "about 250,000 low-income homes a year from 2031 ... on the booked $84 billion". It should say 500,000 more a year on top of the 250,000 the add-ons fund. This goes into the clean power clean-up.
  - **The energy model counts only the first 250,000** (`wxHomes` 0.25), so the booked CLI-5W homes don't appear in the emissions results. They are a small effect against the clean-heat standard, and the model can add them when it is next run for the clean-up.
- **The real risk is delivery, not price.** Weatherization's average cost-per-unit limit was $8,497 in 2024 (EV-HOU-620), for envelope work alone. 750,000 heat-pump homes a year is many times what the network does now, and nearly one home in five audited is deferred for repairs first (EV-HOU-623). Starting in 2030, as `-18` decided, helps. Home repair's readiness money (HOU-12.03) is what clears the deferrals.

### `-16`: how much of the IRA home rebates is left

**Short answer:** most of it. About $7.25B of the $8.8B was obligated by mid-2026, but only about $0.46B was spent. A rough reading is $5-7B unspent in January 2029, central about $6B. The executive action would redirect that money; it doesn't need new money. These are research figures for the note, not a booking.

| Figure | Value | Kind | Source |
| --- | --- | --- | --- |
| Obligated to states and territories (secs. 50121, 50122) | about $7.19B of $8.575B, 85 awards; about 9-10 states with no award (including AK, AR, DE, MS, MT, NE, ND, SD, TN) | data, summed for this note from award records (a keyword search, so a few awards may be missed) | USAspending.gov award search, queried December 22, 2026; latest record modified June 16, 2026 |
| Obligated to tribes | about $58.5M of $225M, 76 awards; DOE reopened applications to December 11, 2026 | data, as above | as above |
| Spent (states' drawdowns, including administration) | about $0.46B, about 6% of what is obligated | data, as above | as above |
| Paid to households | no national figure is published | — | DOE's program page, December 1, 2026 |
| States approved under DOE's revised rules | two (West Virginia, Florida) as of mid-October 2026 | data (trade press) | S&P Global, "DOE energy-efficiency rebates delayed as winter heating season begins", October 15, 2026 |
| Declined or returning funds | South Dakota declined; Idaho's legislature refused $24.6M in March 2025 (its award record still shows $40.4M) | data (press) | Inside Climate News, June 1, 2026; Idaho Capital Sun, March 19, 2025 |
| The 2025 reconciliation law | secs. 50121 and 50122 unchanged; sec. 50123's unobligated balance rescinded | data | CRS R49533, December 10, 2026, Table 1 |
| DOE's notices of May 29, 2026 | HOMES drops the 40% low-income reservation; HEEHR no longer pays for switching from fossil to electric heat; insulation and air sealing come first; states comply by September 1, 2026 | data | DOE program notices 26-1 to 26-3 (EV-HOU-630, -631) |

- **The estimate for January 2029.** It assumes $0.5-1.5B is spent each year from 2027 as states relaunch, which gives $1.5-3.5B spent by January 2029 and leaves $5-7B, available to September 30, 2031. It is an analysis for this note: no outside estimate exists.
- **Risks to it:**
  - faster spending once states relaunch (less left);
  - a rescission of DOE's unobligated part, about $1.5B, as sec. 50123's was;
  - DOE taking back declined states' money.
- **What it means for `-16`.** The January 20, 2029 action has real money to work with: most of it obligated to states, so restoring the fuel-switching rebates and the low-income reservation redirects balances already in states' hands. The action costs nothing to the goals as booked. CBO's baseline already spends these balances, and the plan changes what they buy, not how much.
- **Evidence entries.** These figures are research for this check, not yet registry entries. The clean-up's evidence pass adds them to the home and clean power registers with their grades.

## Commands

```
python3 models/bookings/climate_r1_booking.py           # the five paths
python3 models/bookings/climate_r1_booking.py --write   # write the rows (done in this booking)
python3 models/tools/goal_cost.py                        # the cost line against main
python3 dossiers/foundations/notes/climate-r1-power-credits-pricing.py   # CLI-1R1's price
```
