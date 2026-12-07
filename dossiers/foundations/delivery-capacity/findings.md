# Can the country deliver what the plan pays for in 2029-2040? Findings and recommended plan changes

Role: the findings note of the delivery-capacity model (`MOD-delivery` 0.8.0, exploratory; `models/tools/delivery/`), asked for by `DEC-2026-12-03-10` and, for inflation risk, `DEC-2026-12-03-12`. It is also the real-resource calendar the strategic review asked R03 to become. Status: **analysis for Espen's decisions, December 4, 2026. It books nothing and changes no adopted input, date or decision.** Every recommendation is a flagged option. Written by `session_01UQzgBwTK82ZdaxQWFzMRvU`; the design is `dossiers/foundations/notes/fable-2a-workforce-design.md`. The figures are from the recorded run `RUN-delivery-2026-12-04-h`, except that since R07-R17 stage 2 batch 3b (MOD-delivery 0.14.0) the calendar's counts of major changes follow the care dates Espen moved after this note (`DEC-2026-12-04-15`, `-16`, `-50`: the long-term care transfer in 2036, so 2035's state Medicaid changes split over 2035 and 2036), and the economy-wide lines follow the booked spending on those dates (the push on demand is at most about 2.8% of potential output, in FY2036-39, not 3.0% in FY2036); the care workforce lines still carry the dates this note assessed, so their verdicts are the ones the decisions answered; the two tables marked "generated" are rewritten from `results.json` by `models/tools/delivery/findings_tables.py`, and a test fails if they drift.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8 billion (4.25% of GDP) in FY2040, and debt held by the public is 116.0% of GDP in FY2040 and 113.5% in FY2056, against the goal of under 100% (`models/data/whole-federal-budget.csv`). Nothing here moves those figures. This note asks whether the workers, agencies, states and physical supply lines exist to do what that money pays for, on the dates the plan sets. Where they do not, the likely effect is that spending arrives later than booked, which lowers early deficits and delays what households get.

## 1. The answer in one page

**Mostly yes on workers for building and health; no, on the plan's dates, for care, for several agencies, and for the pace of clean-power connections.** Five things bind, in this order:

1. **Child care and pre-K by 2034 cannot be staffed.** The plan needs 570,000 more early-education workers by 2034. That takes growth 6.6 points a year above trend; the most the field has managed is about 3 (range 2 to 4.5). At that pace the staff are there in 2040. This is the largest miss and the least sensitive to assumptions: even at the top of the range it is two years late.
2. **The long-term care benefit is two years late, and it competes with child care for the same people.** Home care needs 2.3 million new paid workers by 2037 and is 490,000 short that year. It is staffed in 2039. Home care, child care and nursing homes hire from one pool, and together they need 3.6 points a year against 3.0.
3. **Several agencies cannot hire at the plan's pace, and too much lands on a few offices in 2030.** Growing as fast as each ever has, HUD and USDA Rural Development do not reach the plan's staff by 2040; the immigration agency is six to nine years late for a filing window that opens in October 2030; OSHA, the Wage and Hour Division and the immigration courts are late by amounts that depend on how the record is read (section 3, "Agencies and states": six agencies are late on either reading, and Social Security, CMS and FEMA are the three whose verdict changes); Social Security is tight on staff (at risk, `DEC-2026-12-04-25`) while it builds paid leave from nothing in under two years, which no state has done in under two and a half. The IRS has nine new systems or programs in 2030 alone, and six more in 2031. Every state unemployment office gets eight changes on one day, January 1, 2031.
4. **Clean power asks the grid to connect twice the record, every year from 2030.** Workers are tight but there. The limit is physical: 68 to 83 gigawatts of wind and solar a year against a record of 36, wind alone at three times its record, and line crews short through 2037. The energy model already assumes this pace; history does not support it.
5. **The economy has room, with one soft spot at the start.** The plan's new claim on workers and materials is 1 to 2% of the economy's capacity, and after 2030 its taxes keep step with its spending. In 2029 and 2030 spending starts before most taxes do, and those two years are flagged for some general price pressure: small in size, absent in the favourable case. Price pressure is concentrated in sectors, not the whole economy: child care, grid equipment, heat pumps, then construction and home care.

**What I recommend Espen look at** (each is in section 3 with what it buys):

| # | Change | Why |
| --- | --- | --- |
| 1 | Move "every child offered a place" from 2034 to about 2037-38 and pull early educators' pay parity forward from 2036; or to 2040 if no faster hiring is assumed | 2037-38 needs hiring at 3.4 to 3.9 points a year, above the central 3.0 and inside the range; at 3.0 the date is 2040 |
| 2 | Keep the long-term care benefit's January 2035 start; move "everyone served" from January 2037 to January 2039, or keep 2037 and roughly double the care visa (to about 100,000 a year) | Either closes the 490,000 gap; doing neither means waiting lists the plan does not admit |
| 3 | Start paid leave benefits in January 2032, not 2031 (a judgment from state cases, not a model test) | No state has built such a program in under 30 months; the plan allows about 20 |
| 4 | Spread the January 2031 unemployment-insurance changes over 2031-33 (a judgment) | Eight changes on 53 state systems in one day, about 20 months after enactment |
| 5 | Take three or four of the IRS's nine 2030 launches into 2031-32 (a judgment) | Protects the child benefit and the main taxes, which have hard dates |
| 6 | Size HUD's and Rural Development's first-year programs to the staff they can have, and stagger HUD's seven 2030 launches | Neither agency reaches the plan's staff this decade at any pace it has shown |
| 7 | Phase the immigration filing window by group instead of opening it to everyone in October 2030 | About a fifth of the added staff are on board by then |
| 8 | Treat 80% clean power by 2035 as at risk; move the grid list, the builder's start and line-crew training into 2029-30 | Connections, not money or workers, set the pace |
| 9 | Step the clean-heat standard in over two more years (60% of sales in 2034, not 2032) | Heat-pump shipments would have to jump past their record in one year |
| 10 | No change for the economy as a whole; watch FY2029-30 | The flag is mild and rests on effective dates already decided |

**How far to trust it.** The model is exploratory. Its verdicts come from comparing what the plan needs with the fastest each workforce, agency or supply line has grown before. Those ceilings are judgments with wide ranges, and they decide the answers. Five tests against past episodes the model was not built from all pass. A sixth, which is not independent because the construction ceiling was set partly from the same years, misses in a way that matters (the model would have cried wolf on construction in 2013-18, when the industry was rehiring after a slump). The counts of changes landing on one office, behind recommendations 3 to 5, have no test against history: those three are judgments. The ranking above is firmer than any single number.

## 2. The real-resource calendar

Central case, by year. Care and building workers are calendar years; agency staff and the economy-wide lines are fiscal years.

<!-- generated:calendar:start -->
| | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Care and health workers the plan needs (thousands) | 0 | 40 | 263 | 406 | 603 | 759 | 1,935 | 2,615 | 3,068 | 3,068 | 3,068 | 3,068 |
| Building-trades workers the plan needs (thousands) | 0 | 89 | 286 | 397 | 451 | 487 | 549 | 588 | 614 | 570 | 521 | 471 |
| Workers short at the central growth ceilings (thousands) | 0 | 0 | 89 | 190 | 272 | 321 | 265 | 518 | 636 | 280 | 19 | 0 |
| Agency staff added on the plan's path, ten agencies (thousands) | 14 | 36 | 50 | 65 | 71 | 71 | 71 | 71 | 71 | 71 | 71 | 71 |
| Major changes landing on state offices | 3 | 18 | 4 | 2 | 3 | 2 | 1 | 4 | 0 | 2 | 0 | 0 |
| Major changes landing on federal offices | 12 | 32 | 19 | 3 | 3 | 2 | 3 | 2 | 0 | 1 | 0 | 0 |
| Kinds of office with three or more major changes | 2 | 6 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Wind and solar to connect, GW (record 36) |  | 68 | 71 | 75 | 77 | 77 | 79 | 81 | 83 | 82 | 81 | 81 |
| New claim on workers and materials (% of potential output) | 0.1 | 0.8 | 1.0 | 1.2 | 1.3 | 1.4 | 1.4 | 1.6 | 1.7 | 1.7 | 1.7 | 1.6 |
| Push on demand (% of potential output) | 0.8 | 1.9 | 1.5 | 1.9 | 2.0 | 1.8 | 2.1 | 2.9 | 2.9 | 2.9 | 2.8 | 2.3 |
| Economy-wide flag | raised | raised | low | low | low | low | low | low | low | low | low | low |
<!-- generated:calendar:end -->

- **The busiest year for government offices is 2030,** five years before the busiest year for workers (2036-37). The two peaks need different fixes.
- **Workers:** the plan needs about 3.2 million more workers in 2036, against labor force growth of 5.1 million over 2029-36 in CBO's projection; the plan's own immigration changes add about 0.6 million by 2036.
- **"Major change"** means a new system, a new program or a reorganised office. The count depends on how finely each dossier lists its steps, so read it as a ranking.

## 3. Each initiative: on time, tight or late

"Late" means late on the plan's own date in the central case. Each entry gives the reason and the change that would fix it. Ranges are in section 4's table.

### Care and health

**Child care for children under 3 and pre-K (FAM-2): late by about six years.**
- *Reason.* 570,000 more staff by 2034 needs 6.6 points of growth a year above trend. The field's best five years were 3 to 5% a year in total, and BLS expects no growth at all on current law. The shortfall peaks at 315,000 in 2034. State child care agencies also get three new programs in 2030.
- *Price risk: high in 2031-35.* When Quebec built a universal program, wages in the sector rose about 40% in four years. Rough added cost to the booked line over the flagged years: $120 to $480 billion, borne by the budget and by parents still paying fees.
- *What fits.* At the central ceiling (3.0 points a year) the staff are there only if the whole schedule runs six years later, in 2040. At the top of the range (4.5) it fits two years later, in 2036. Three years later needs 3.9 points a year and four years later 3.4: above the central reading, inside the range.
- *Recommended, as a choice between two.* (a) Set "every 3-year-old offered a place" for about the 2036-37 school year and the under-3 guarantee for 2037-38, and bring pay parity forward from 2036 so the raise does its recruiting early. This is a bet that earlier and higher pay lifts hiring to about 3.4 to 3.9 points a year, which the field has reached (child day care jobs grew 3.6% a year in 2014-19) but which this model does not show the pay rise delivering; it has no pay-response term. (b) Plan on 2040, the central reading, and bring dates forward if hiring runs ahead. Under either, spending moves later with the dates.
- *Other levers.* A care-and-education visa stream; more of the facilities fund early. Neither closes a gap this size alone.

**Long-term care benefit, home care (HLT-9): late by two years.**
- *Reason.* 2.3 million new paid workers by January 2037 (range 0.6 to 7.9 million: the dossier's own range is that wide). That needs 4.3 points a year against 3.5. Short 311,000 in 2036 and 490,000 in 2037; staffed in 2039. At the high end of what home care has done (it grew 5 to 7% a year in the 2010s), it fits.
- *Price risk: raised in 2035-40.* Aides' pay rose 15% in two years when 48 states raised rates in 2021-23. Rough added cost: $90 to $270 billion over the flagged years, on the budget, because the plan pays the rates.
- *Recommended, one of two.* (a) Keep the January 2035 start and move "everyone served" to January 2039: fits the central ceiling. (b) Keep 2037 and raise supply: the care visa at about 100,000 a year from 2030 instead of 50,000 adds about 400,000 workers by 2037, most of the gap; start the free training money in FY2029. Option (b) leans on immigration numbers the plan sets year by year anyway.
- *Do not do both this and child care on the current dates.* They draw on the same people.

**Single health plan, nurses and physicians (HLT-7): tight, on time.**
- *Reason.* 173,000 more nurses and 43,000 more physicians by 2035 need 0.8 to 0.9 point a year, inside what both have done. The margin is thin: after the 2014 coverage expansion the system absorbed 0.9 point with waits up about a day.
- *Institutions.* The health agency (CMS) is tight (at risk, no date change, `DEC-2026-12-04-25`). It must grow 7.5% a year against a best of 8.7%; read as staff added a year it needs 500 against a best of 419, a year late. State Medicaid agencies get four major changes in 2035, when the health plan's last cohort and the long-term care transfer land together.
- *Recommended.* No date change. Start the residency slots and nurse-faculty grants in FY2029. Consider moving one of the two January 2035 state hand-overs by a year; recommendation 2(a) does part of this.

**Nursing-home staffing (HLT-11): tight, on time for nurses; not sized for aides.** The care dossier gives no number for nursing assistants. It should.

### Building: housing, transportation, clean power, heat

**Construction trades as a whole: tight, on time.** Housing, transportation, clean power and the grid together need about 500,000 more construction workers at the peak (2037), 1.7 points a year above trend against 2.0. No program crowds another out in the central case, so no priority order is needed (Espen allowed light tuning of the sharing rule where data backs it; none was applied, because nothing is short to share). In the stress case all of them slip to 2040.
- *Price risk: raised in 2030-35.* In the last two booms, construction costs rose 17 to 58% in three years while wages did not outrun other wages: the pressure showed in bids and materials. Rough added cost on the transportation, grid and disaster-capital lines: $50 to $270 billion.

**Housing (HOU): workers tight; the agencies are late.**
- *Reason.* HUD has 5,845 staff (September 2026), down from 8,800 in 2024. The plan adds about 3,300 by FY2034. HUD's best three years ever added 287 a year; the plan needs about 660. It also has seven new programs or systems in 2030, and state and local housing agencies have five. USDA Rural Development must go from 3,007 to about 5,000 by FY2032; its best three years added 108 a year.
- *Recommended.* Size FY2030-31 awards to the staff on board, not the booked ramp; open rental awards and construction loans first and move the down-payment, repair-fund and shared-record launches to 2031-32; give Rural Development to FY2036 or let it contract. The housing dossier's fallback (Treasury as lead) is worth keeping live.

**Transportation (MOV): tight, on time.** It is the largest user of construction workers (about 230,000 at its peak). *Recommended:* no date change; allow obligations to run to FY2038 if bids come in hot.

**Clean power (CLI-3A): workers tight; the physical pace is not credible.**
- *Reason.* The energy model has the plan connecting 68 gigawatts of wind and solar in 2030, rising to 83 in 2037. The record is 36 (2024). Wind alone is asked for 21 to 44 gigawatts a year against a record of 15. A project finished in 2025 had waited a median of 61 months for its connection.
- *Price risk: high, 2030-40,* in equipment. Transformer prices rose 73% in 2020-25 and delivery takes two to four years.
- *Recommended.* Plan on the energy model's own 73% clean power in 2035 or lower, not the standard's 80%; move the grid project list (about 2031) and the public builder's start (2032) to 2029-30; place pooled equipment orders early (the clean-power dossier's own option). The standard's backstop payments mean a miss costs suppliers money, which is the design working, but the budget counts on those payments staying small.

**Grid lines (CLI-10): line crews short in 2030-37; miles feasible; lead time is the limit.**
- *Reason.* About 5,000 more line workers than can be trained are needed each year through 2036 (2.8 points a year against 1.5). The mileage is within what the country built in 2013-15. A new high-voltage line takes 7 to 10 years from plan to power.
- *Recommended.* Fund line-worker apprenticeships from FY2029 (a four-year program; the numbers are small and the cost with them); expect the builder's lines after 2036.
- *On the energy model's demand world (0.10.0, `DEC-2026-12-04-49`):* the faster build multiplies the gap: about 29,000 short at the peak (2036) from the plan's own lines (about 13,000 with training from 2029 at the trade's best pace), and about 52,000 counting current law's own grid work; held to what line crews can staff, 2035 clean power is 67-72%. Electricians keep up. See `dossiers/foundations/notes/delivery-demand-world.md`.

**Heat pumps (CLI-4H, CLI-5W): one year short of installers; shipments above the record from 2031.**
- *Reason.* The standard's first step (60% of heating sales in 2032) takes conversions from 1.1 to 2.9 million homes in one year. Shipments would need to reach 6.6 million a year against a record of 4.3 million and a best three-year growth of 12% a year.
- *Recommended.* Step the standard: about 40% in 2032, 60% in 2034. One year later fits the installers.

### Agencies and states

**Two ways to read "the fastest each agency has ever grown", shown side by side.** Six of the ten agencies are smaller in September 2026 than when they set their hiring records (the IRS, Social Security, HUD, the Wage and Hour Division, OSHA and USDA Rural Development); four are larger (CMS, USCIS, the immigration courts and FEMA). So the record can be read two ways, and I cannot say from the evidence which is right:
- *As a percentage of its size.* The agency grows by the same percentage a year as in its best three years. For the six smaller agencies this starts slower than the record (the same percentage of a smaller agency is fewer people); for the four larger ones it starts faster. It compounds, so it is generous to an agency asked to double, such as the immigration courts.
- *As staff added a year.* The agency adds the same number of people a year as in its best three years. This treats the hiring and training pipeline as a fixed size. It is kinder to the six smaller agencies at the start and harsher over a long build; for the four larger ones it is the harsher reading from the first year. That is why CMS, USCIS, the immigration courts and FEMA all look worse on it.

Six agencies are late on either reading: HUD, USDA Rural Development, USCIS, the Wage and Hour Division, OSHA and the immigration courts. How late differs: OSHA reaches its staff in FY2039 by number and not by 2040 by percentage; Wage and Hour is three years late by percentage and five by number; the immigration courts are one year late by percentage and not there by 2040 by number; USCIS is six years late or nine. The IRS is tight on both. Three verdicts change with the reading, and `DEC-2026-12-04-25` calls all three **tight (at risk, no date change)**: Social Security (a year late by percentage, tight by number), CMS (tight by percentage, a year late by number) and FEMA (on time by percentage, tight by number). The table below keeps each reading's own verdict. Elsewhere this note quotes the percentage reading, and states the number reading where it differs.

<!-- generated:agencies:start -->
| Agency (staff, September 2026; added by) | Record read as a percentage of its size | Record read as staff added a year | The two readings |
| --- | --- | --- | --- |
| Centers for Medicare & Medicaid Services (5,702; +2,500 by FY2034) | tight: needs 7.5% a year, record 8.7%; reached FY2034 | late by 1 year: needs 500 a year, record 419; reached FY2035 | depends on the reading |
| Immigration courts (756; +914 by FY2033) | late by 1 year: needs 21.9% a year, record 17.4%; reached FY2034 | late: not by 2040: needs 228 a year, record 69; reached not by 2040 | late under both readings |
| FEMA (20,126; +5,000 by FY2034) | on time: needs 4.5% a year, record 11.6%; reached FY2032 | tight: needs 1,000 a year, record 1,291; reached FY2033 | depends on the reading |
| Housing and Urban Development (5,845; +3,300 by FY2034) | late: not by 2040: needs 9.4% a year, record 3.5%; reached not by 2040 | late: not by 2040: needs 660 a year, record 287; reached not by 2040 | late under both readings |
| IRS (71,533; +30,000 by FY2034) | tight: needs 6.0% a year, record 7.2%; reached FY2034 | tight: needs 5,000 a year, record 6,186; reached FY2033 | same under both readings |
| Labor: OSHA (1,557; +700 by FY2034) | late: not by 2040: needs 7.7% a year, record 3.3%; reached not by 2040 | late by 5 years: needs 140 a year, record 72; reached FY2039 | late under both readings |
| Social Security Administration (49,720; +12,000 by FY2034) | late by 1 year: needs 4.4% a year, record 3.9%; reached FY2035 | tight: needs 2,400 a year, record 2,519; reached FY2034 | depends on the reading |
| U.S. Citizenship and Immigration Services (20,322; +13,500 by FY2030) | late by 6 years: needs 29.0% a year, record 6.7%; reached FY2036 | late by 9 years: needs 6,750 a year, record 1,305; reached FY2039 | late under both readings |
| USDA Rural Development (3,007; +2,000 by FY2032) | late: not by 2040: needs 18.5% a year, record 2.4%; reached not by 2040 | late: not by 2040: needs 667 a year, record 108; reached not by 2040 | late under both readings |
| Labor: Wage and Hour Division (870; +1,300 by FY2034) | late by 3 years: needs 20.1% a year, record 12.5%; reached FY2037 | late by 5 years: needs 260 a year, record 132; reached FY2039 | late under both readings |
<!-- generated:agencies:end -->

**IRS: hiring tight; nine major changes in 2030 and six in 2031.** It must add 30,000 staff by FY2034, 6.0% a year against a best of 7.2% (FY2021-24, since lost). In 2030 it starts the paid leave contribution, the first climate dividend (October-December), the clean-vehicle and weight-distance charges, a voter-registration feed, immigration record checks, a new employer credit, the wealth tax and the mark-to-market tax, on top of the child benefit; the carbon price's return and the dividend's move onto the child benefit's monthly file come in January 2031 (`DEC-2026-12-02-05`). In 2021 it delivered monthly child payments in four months, and its backlog of unprocessed returns went to almost five times normal.
- *Recommended, as a judgment (the same caveat: no test against history for how many launches an agency can carry).* Keep the child benefit and the main taxes on their dates. Move the voter-registration feed and the per-mile charges to 2031-32; the dividend's merger into the monthly payment file is already in 2031. The wealth tax's first valuation date is a decided item (`DEC-2026-12-01-02`); I flag it as the one most exposed to the staff it needs.
- *Decided* (`DEC-2026-12-04-19`): keep as many in 2030 as possible; the per-mile charges move; the voter-registration feed stays early. Which launches move, and how the feed is ready well before the midterms, is in `irs-2030-launches.md`.

**Social Security: tight on staff (at risk, no date change, `DEC-2026-12-04-25`: a year late by percentage, tight by number); paid leave is the risk.** Paid leave applications open in mid-2030 and benefits in January 2031, about 20 months after enactment. Ten states have built paid leave from nothing: the fastest took 30 months and the median 36. *Recommended, as a judgment from those cases:* benefits from January 2032.

**State unemployment offices: eight changes on January 1, 2031.** New benefit formula, new duration, a new employee test, work sharing, new triggers, record checks, wage insurance and a higher wage base, in 53 systems at once. In 2020, with three new programs at once, most states missed a 30-day mark on two of them. *Recommended, as a judgment (the count of changes an office can take has no test against history):* the formula and wage base in 2031, the record checks and work sharing in 2032, wage insurance in 2033, with the conformity grant paid ahead.

**Immigration (USCIS and the courts): late.** USCIS needs 13,500 more staff when filing opens on October 1, 2030 and has about a fifth of them by then at its best sustained pace; at its best single year, held every year, it is still a year late. USCIS reaches its staff in FY2036 on the percentage reading and FY2039 by number. The courts reach 1,670 judges a year late on the percentage reading, so the backlog clears about FY2036; read as judges added a year (69 at best, against the plan's 250), they do not reach it by 2040 and the backlog date does not hold. *Recommended:* open filing by group through FY2031-33.

**Labor enforcement (Wage and Hour, OSHA): late by three to five years or more on either reading.** The minimum-wage steps arrive on time; the inspectors do not. *Recommended:* accept it and say so, or fund state enforcement partners.

**Election offices: four new systems before November 2030.** The democratic renewal dossier already says the first covered election is 2032 if the law is late. *Recommended:* plan on 2032. *Decided otherwise:* Espen kept November 2030 and made passing the act in 2029 a priority (`DEC-2026-12-04-45`); the model now places DEM-11's first grants in 2029, within 60 days of enactment (0.10.0).

**FEMA: tight (at risk, no date change, `DEC-2026-12-04-25`: on time by percentage, tight by number).**

### The whole economy and prices

**On time, with FY2029-30 flagged raised (not in the favourable case).**
- *Reason.* The plan's push on demand is about 2% of the economy's capacity in FY2030 and 3% in FY2036. Most of the health plan replaces spending people already do, so it adds little. What matters for prices is a sudden change. In FY2029-30 the child benefit and health restoration start before most taxes, while CBO has the economy slightly above capacity. The reading is about one percent of capacity over, against three to five in 1966-68 and 2021. At the stress end (spending moving the economy as much as CBO's range allows, taxes offsetting as little) it is 2.0 and 2.7 percent, still under the high line of three; at the favourable end the plan's taxes outweigh its spending and no year is flagged. Rough size: 0.2 point of inflation (0 to 0.5) and under a point on short-term interest rates, for a year or two.
- *Why the budget should care.* Debt is above 100% of GDP, so each full point on interest rates, once the debt reprices, is about $400 billion a year.
- *Recommended.* No change. If Espen wants a margin, the lever is the effective dates of the 2029 spending against the 2030 taxes (`DEC-2026-12-01-02`).
- *Separate from demand:* the VAT from FY2035 lifts consumer prices once by about 0.9% if fully passed on.

## 4. The readings behind each verdict (generated)

<!-- generated:readings:start -->
| Line | Reading | Growth needed a year against the most judged feasible (range) | Central, favourable, stress |
| --- | --- | --- | --- |
| HLT-9 (home health and personal care aides) | late by 2 years | 4.3 points against 3.5 (2.3 to 5.3) | staffed 2039, 2037, not by 2040 |
| FAM-2 under 3 (child care workers and preschool teachers) | late by 6 years | 6.6 points against 3.0 (2.0 to 4.5) | staffed 2040, 2034, not by 2040 |
| FAM-2 pre-K (child care workers and preschool teachers) | late by 6 years | 6.6 points against 3.0 (2.0 to 4.5) | staffed 2040, 2034, not by 2040 |
| HLT-7 nurses (registered nurses) | tight | 0.9 points against 1.5 (1.0 to 2.5) | staffed 2035, 2035, 2037 |
| HLT-11 nurses (registered nurses) | tight | 0.9 points against 1.5 (1.0 to 2.5) | staffed 2031, 2031, 2037 |
| HLT-7 physicians (physicians) | tight | 0.8 points against 1.5 (0.5 to 1.7) | staffed 2035, 2035, not by 2040 |
| CLI-3A building (construction trades other than electricians) | tight | 1.7 points against 2.0 (1.0 to 3.0) | staffed 2038, 2038, 2040 |
| CLI-10 grid building (construction trades other than electricians) | tight | 1.7 points against 2.0 (1.0 to 3.0) | staffed 2037, 2037, 2040 |
| HOU-3C homes (construction trades other than electricians) | tight | 1.7 points against 2.0 (1.0 to 3.0) | staffed 2037, 2037, 2040 |
| HOU-5/12 repair (construction trades other than electricians) | tight | 1.7 points against 2.0 (1.0 to 3.0) | staffed 2033, 2033, 2040 |
| MOV programs (construction trades other than electricians) | tight | 1.7 points against 2.0 (1.0 to 3.0) | staffed 2037, 2037, 2040 |
| CLI-3A electricians (electricians) | tight | 1.5 points against 2.0 (1.0 to 3.0) | staffed 2038, 2038, 2038 |
| CLI-10 line workers (electrical power-line installers and repairers) | short in 8 years (2030-2037) | 2.8 points against 1.5 (0.8 to 2.5) | staffed 2038, 2037, not by 2040 |
| CLI-4H heat pumps (heating, air conditioning and refrigeration mechanics and installers) | short in 1 year (2032) | 3.5 points against 3.0 (1.5 to 4.5) | staffed 2038, 2038, not by 2040 |
| Home care, child care and nursing assistants as one pool | over | 3.6 points against 3.0 | |
| Centers for Medicare & Medicaid Services: +2,500 staff by FY2034 | tight | 7.5% against 8.7% (best single year 10.2%) | reached FY2034, 2032, 2035 |
| Immigration courts: +914 staff by FY2033 | late by 1 year | 21.9% against 17.4% (best single year 24.0%) | reached FY2034, 2033, 2037 |
| FEMA: +5,000 staff by FY2034 | on time | 4.5% against 11.6% (best single year 21.1%) | reached FY2032, 2030, 2032 |
| Housing and Urban Development: +3,300 staff by FY2034 | late: not by 2040 | 9.4% against 3.5% (best single year 5.0%) | reached not by 2040, 2038, not by 2040 |
| IRS: +30,000 staff by FY2034 | tight | 6.0% against 7.2% (best single year 10.2%) | reached FY2034, 2031, 2034 |
| Labor: OSHA: +700 staff by FY2034 | late: not by 2040 | 7.7% against 3.3% (best single year 9.6%) | reached not by 2040, 2032, not by 2040 |
| Social Security Administration: +12,000 staff by FY2034 | late by 1 year | 4.4% against 3.9% (best single year 6.3%) | reached FY2035, 2032, 2036 |
| U.S. Citizenship and Immigration Services: +13,500 staff by FY2030 | late by 6 years | 29.0% against 6.7% (best single year 21.6%) | reached FY2036, 2031, 2037 |
| USDA Rural Development: +2,000 staff by FY2032 | late: not by 2040 | 18.5% against 2.4% (best single year 7.0%) | reached not by 2040, 2035, not by 2040 |
| Labor: Wage and Hour Division: +1,300 staff by FY2034 | late by 3 years | 20.1% against 12.5% (best single year 21.9%) | reached FY2037, 2033, 2039 |
| Air-source heat pumps shipped | above the record | peak need 6.6 million units a year in 2038 against a record of 4.3 (2022) | above the record in 2031-2040 |
| Homes completed, whole country | inside what has been delivered | peak need 1.5 million a year in 2030 against a record of 2.1 (1973) | never above the record |
| Grid batteries (net additions) | above the record | peak need 30.3 GW a year in 2040 against a record of 16.4 (2025) | above the record in 2030-2040 |
| Large power transformers | not sized | lead time: about 120 weeks on average in 2024 (80 to 210 for large units), up from about 50 in 2021; a new factory takes one to three years | |
| High-voltage lines (345 kilovolts and above) | inside what has been delivered | peak need 1,835.6 miles a year in 2037 against a record of 3,980.0 (2013) | never above the record |
| Wind plants alone | above the record | peak need 43.5 GW a year in 2034 against a record of 14.9 (2020) | above the record in 2030-2040 |
| Wind and large solar plants connected to the grid | above the record | peak need 82.8 GW a year in 2037 against a record of 36.3 (2024) | above the record in 2030-2040 |
<!-- generated:readings:end -->

## 5. What this note does not settle

- **Whether the care dossier's worker numbers are right.** Home care's need runs from 0.6 to 7.9 million; this model takes the dossier's central figure.
- **Where in the country shortages fall.** Rural places will be worse.
- **Agencies and staff the dossiers do not size:** the children's office at HHS, Energy, EPA, and about 30,000 local housing caseworkers.
- **Transformers, factories and suppliers.** Only on-site workers are counted.
- **The new cost of delay.** Later start dates lower early spending and delay benefits. Neither is priced here; the budget model would have to rerun each changed date.
- **Evidence register.** The histories behind the ceilings and records are research notes in `research/` with every figure marked by how it was read. They are not yet register entries with saved sources.

## 6. For the lead and the board

- All five stages of the approved design are built: `MOD-delivery` 0.8.0, exploratory.
- The ten recommendations in section 1 are options for a decision sheet. Each changes a date or a volume the dossiers set; none is decided here.
- Three dossier inconsistencies found on the way (research note 09): the child benefit's start (on enactment in 2029, or July 2030); the carbon price's start (January or July 2030); the VAT's rate in the settlement text (about 4.9% in one place, 2.88% in another).
