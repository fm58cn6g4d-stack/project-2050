# Climate: recommendations on timing, the open design questions and the records

Role: recommendations for Espen's discussion of the climate notes in this folder (`climate-bills-analysis.md`, `climate-bill-credit-r1-and-timing.md`, `climate-inconsistencies-2026-12-17.md`). Status: recommendations only; nothing is decided until Espen answers and the lead records it. Written against `main` at 83937fe, December 17, 2026; **rechecked against `main` at cce9dc6 (#747), December 22, 2026**, with changed lines marked *(December 22)*. **Espen answered on December 22: yes to all except the methane fee, which is enacted in R1** (`climate-decisions-2026-12-22.md`; the lead records the answers as decision-log entries dated December 22, numbered from 03 (DEC-2026-12-22, -03 on)). This note keeps the reasoning; where a December 22 line differs from what Espen answered, Espen's answer stands.

Cost lines are the project's quick estimates (`models/tools/goal_cost.py --estimate`), not model runs. *(December 22)* Booked FY2056 debt is now **100.87%** (it was 99.1% on December 17). Since then the HS3-G6 option D and its pay-fors (#730), the NIH, NSF and Corps restores (#734), the Corps' expansion (#738) and the consultation funds (#740) were booked, and Espen accepted FY2056 debt over 100% for now, up to about 100.9% (`DEC-2026-12-18-02`, `-19-03`, `-20-02`). So there is **no room under the 100% goal**, and about 0.03 point under the 100.9% Espen accepted, which public broadcasting's queued +0.04 (AI-10) already uses. Every cost below goes past that line and needs Espen's OK (or an offset). The costs are shown to two decimals, because at one decimal everything here rounds to 0.0 or 0.1.

## The recommendations at a glance

| # | Question | Recommendation | Cost to the goals |
| --- | --- | --- | --- |
| 1 | Move the bill credit to R1? | **Yes.** Enact it in R1, together with bill protection; first credits in winter 2029-30 | About +0.02 point ($8B once, FY2030) |
| 2 | How is LIHEAP's money structured? | **Keep the booked split** ($8B mandatory credit on top of the restored, appropriated block grant). Make the mandatory credit **cover the base** if appropriations fall below the restored level. | None as booked; the guard pays only if Congress cuts |
| 3 | Restore clean power credits earlier? | **Yes, for power and storage only:** R1 restores 45Y and 48E for projects that begin construction after R1 is enacted. Price it on the energy model first. *(Decided as recommended, December 22. Priced on the energy model: about $13B, about +0.04 point; range $13-54B, +0.04 to +0.15; `climate-r1-power-credits-pricing.md`.)* | Roughly +0.1 points (rough, unmodeled); *priced December 22 at about +0.04* |
| 4 | The worker transition guarantee | **Enact it whole in R1**, covering job losses from R1's enactment | About +0.003 point (under $1B) |
| 5 | The methane fee's timing | **Enact it in R2, charged on emissions from January 1, 2031**, the same date as the carbon fee. *(Not taken. Espen, December 22: enacted in R1, "since it's really just restoring something that was previously enacted and then delayed"; charged from January 1, 2030 as booked, no cost; `climate-decisions-2026-12-22.md`.)* | About +0.01 point (gives up the 2030 charge, about $4B, about $3B after the tax offset); *R1 from 2030: none* |
| 6 | Home repair's single "front door" | **One application, one assessment, one income record; but eligibility flows one way only:** a household that qualifies for LIHEAP, Weatherization or the bill credit qualifies for home repair automatically, not the reverse. Don't merge the programs. | None |
| 7 | Charger credit plus Charging Gap award | **Allow both, with total federal support capped at the program's 80% of cost**; the auction award is reduced by the credit's value | Slight saving |
| 8 | Buy Clean on federally funded highways | **Yes, phased:** concrete, cement and steel first; asphalt and glass once their environmental product declarations are common. Written in the clean power and climate act; Moving America cross-refers. | None to the budget |
| 9 | The five conflicting decision records | Record the booked figure or the later decision in each case (details below) | None |
| 10 | The clean-up | **Public case and site first**, then one routine clean-up PR per dossier, then the ledger | None |

Items 1-5 change when people get help or pay, so they belong on your **commitments** shelf. Items 6-8 set rules for decided programs. Items 9-10 are record-keeping.

## 1. The bill credit to R1: yes

**Recommendation.**
- Enact the automatic bill credit (CLI-5H.01, .02) and bill protection (CLI-5L.01) in R1.
- Aim for the first automatic credits in winter 2029-30. States that can't match records in time pay that winter on applications, as LIHEAP does now, and switch to automatic payment for winter 2030-31.
- Keep the fixed yearly sum, scaled down evenly if matched credits exceed it.

**Why.**
- **Bills are rising now,** for reasons that have nothing to do with the plan: residential prices are up about 31% from 2020 to 2025 (EV-CLP-001), and data-center demand and capacity shortfalls are on top of that. R1 is the plan's "restore and protect" bill, and help with today's bills belongs there.
- **It fixes a real ordering error.** Bill protection (R2) is paid through the credit (R3), which doesn't exist yet when R2 passes.
- **It costs little extra:** one more winter, about $8B, about +0.02 point of FY2056 debt *(December 22)*.
- **The credit doesn't depend on the carbon fee.** In FY2030-39 it is paid from the general fund in any case.
- **It helps the household test where that test is weakest.** "Every fifth ahead from the first year" (F2) is thinnest in FY2030.

**What to watch.**
- **States' lead time.** R1 passes about February 2029, and states file their FY2030 LIHEAP plans by September 1, 2029. That's tight but workable if the 2027-28 dry-run match happens. Three dossiers still say "R1 by about mid-2029"; that should be corrected to your early-2029 assumption (`DEC-2026-11-28-02`), and if R1 really slips to mid-year, the first winter becomes mostly application-based.
- **R1's committee instructions** need to reach HELP and Energy and Commerce. They likely already do, since R1 carries health and apprenticeships, but this is on the procedural checklist the scenario dossier already flags.

## 2. How LIHEAP's money is structured: keep the split, add a guard

**What I found.** The money agrees across the files: about $4.35B of restored, appropriated LIHEAP (RST-LIHEAP) plus about $8B of new mandatory money, about $12B in all. My audit note first suggested a possible double count; there isn't one. The real difference is structural. The clean power specification calls the whole $12B "LIHEAP made mandatory", while the budget model leaves the $4B base in annual appropriations.

**The options.**
- **(A) Keep the booked split.** The base stays appropriated; the $8B credit is mandatory. *Cost:* as booked. *Risk:* the administration has proposed ending LIHEAP (EV-CLP-035). If a later Congress cuts the base, states lose the application path and crisis money, and the credit's benefit tables are built on a weaker program.
- **(B) Make the whole $12B mandatory, and stop appropriating the base.** *Cost:* about the same in total, but the restoration row moves to mandatory spending, and the plan's appropriations track must drop LIHEAP so it isn't paid twice. *Gain:* fully protected.
- **(C) Make the credit mandatory at the full $12B and keep appropriating the base as well.** *Cost:* about $4B a year more, **about +0.35 point** of FY2056 debt *(December 22)*. Too expensive for what it buys.

**Recommendation: (A) plus a guard.**
- Keep the booked split, which preserves the plan's appropriations track.
- Add one rule: **if appropriations for the block grant fall below the restored level, the mandatory credit's funding rises by the shortfall.**
- *Cost:* nothing while Congress funds LIHEAP; the guard pays only if it is cut.
- *Gain:* the protection of (B), without rebuilding the appropriations side.
- *Fix the specification's wording to match:* "a mandatory credit of about $8 billion a year on top of the restored block grant."

## 3. Clean power credits in 2028-29: restore power and storage credits in R1

**The gap.** Under the 2025 law, new wind and solar projects lose their credits unless construction began by July 4, 2026 or they are in service by the end of 2027. R2 brings the credits back only from tax year 2030. So projects that would start in 2028-29 have no credit, and big projects take two or more years to build.

**Why it matters for your goals.**
- **The build goal:** about 70 GW of wind and solar in 2030 (CLI-14.03), against a record of 36 GW in 2024. Much of what gets connected in 2030 has to start construction in 2028-29. Without credits those starts stall, and the 2030 goal slips.
- **Your own direction:** on December 4 you treated 80% clean power by 2035 as at risk and pulled the grid list, the public builder and line-crew training forward into 2029-30 (`DEC-2026-12-04-22`). This is the same move for generation.
- **Bills:** new wind and solar is the cheapest new power in most regions (`2-what-works.md`), so a stalled pipeline also keeps bills higher.

**Recommendation.**
- **R1 restores the power and storage credits (45Y, 48E) for projects that begin construction after R1 is enacted.** Projects already underway don't get a windfall.
- **Leave the household and vehicle credits in R2,** since a 2029 start for them buys little on the build ramp.
- **Price it on the energy model before you decide.** My rough guess is $20-40B, roughly +0.1 points of FY2056 debt, and that is not a model result. If it comes in well above that, a narrower version could restore storage alone, or wind and solar only in regions short of capacity.

*(December 22, written after the recheck and before Espen's answer was known here; Espen decided the recommendation above, answer 3, which stands. The energy model's price is in `climate-r1-power-credits-pricing.md`: about $13B, about +0.04 point, with no measurable change in building on that model.)* Two things the recheck found:
- **Storage, nuclear and geothermal never lost their credits.** The 2025 law keeps them at full value for construction starting through 2033 (EV-CLP-222; `3-design.md:11`). Only wind and solar are in the gap (EV-CLP-220), so "storage alone" is not an option and the cost is smaller than the $20-40B above.
- **The energy model finds grid access, not price, limits wind and solar building** (`models/tools/energy/results.md:54`), so an earlier credit adds less to the 2030 build than this section implied. What a 2029 credit buys most is certainty for projects that start in 2029 and finish in 2030 or later, and those already get R2's credit if R2 applies to projects placed in service from 2030.

So a cheaper version was possible: **R1 enacts R2's wind and solar restoration now, for projects placed in service from January 1, 2030.** Developers starting in 2029 then know the credit is law, not a promise. It costs about nothing beyond the booking, which already pays credits from FY2030. The broader version (credits also for projects started after R1 and finished in calendar 2029, mostly solar) is roughly $5-15B, about +0.02 to +0.05 point (central about +0.03). That range is rough, good to a factor of about two: it scales two existing figures to one part-year of wind and solar, the JCT score of the 2025 law's cuts to the production and investment credits (about $152B over FY2026-33, EV-CLP-217, an analysis graded C) and the engine's credit total (about $1.03T over FY2030-39, `results.md:72`); it is not a model run. The specification's "from tax year 2030" against `5-delivery.md:90`'s "from the tax year of enactment" also needs settling either way (inconsistencies note, Part 2 row 6).

## 4. The worker transition guarantee: enact it whole in R1

**Recommendation.** Enact the guarantee (CLI-11.01 to .08) in R1, covering job losses from R1's enactment instead of January 1, 2030. The general fund pays until the carbon fee starts, as you decided for other transition help (`DEC-2026-12-02-06`).

**Why.**
- Coal closures are scheduled before 2030: 172 GW of coal in May 2025 falls to 145 GW by the end of 2028 (EV-CLP-508). Retirements now held back by federal emergency orders are likely to come once those orders lapse.
- Workers laid off in 2029 shouldn't fall outside a guarantee meant for exactly them.
- R1 already writes the guarantee into wage insurance's rules (LAB-18.07). Enacting the guarantee in the same bill removes a cross-reference to a law that doesn't exist yet.
- *Cost:* small. It is booked at $0.73B in FY2030, and an extra year of coverage is likely under $1B, about +0.003 point *(December 22)*.
- *(December 22)* The ledger already books CLI-11 on R2 (`ledger-bills.csv`), while the specification puts it in R3; moving it to R1 settles that too.

## 5. The methane fee: R2, charged from January 2031

**The problem.** R3 passes about summer 2030 but charges emissions from January 2030. That is partly retroactive, and it is out of step with the carbon fee, which now starts January 2031.

**Recommendation.** Enact the fee in R2 (late 2029) and charge it on emissions from January 1, 2031.
- **No retroactivity.**
- **One start date** for the carbon fee and the methane fee, so EPA and the IRS run one launch.
- **A full year's notice before the first ton is charged.** The fee's purpose is to get operators to fix leaks and earn the exemption; notice before the charge does that better than a surprise bill.
- *Cost:* the fee raises about $22B over FY2030-39 on the revenue menu (`ledger-revenue.csv`, C3), mostly in the early years before exemptions grow. *(December 22)* It isn't a booked row of its own; it enters the booked path through CLI-5's own financing and the tax offset (`models/bookings/clean_power_booking.py`). Giving up the 2030 charge loses about $4B, about $3B after the tax offset: about +0.01 point.
- *Alternative,* if you want the 2030 receipts: R2 enacted by October 2029, charged from January 1, 2030. That works only if R2 is on time.

## 6. Home repair's single front door: one door, one-way eligibility

**The problem.** The housing specification says anyone eligible for any of home repair, Weatherization, LIHEAP or the clean-power retrofits is eligible for all of them. Home repair reaches owners up to 120% of area median income (grants below 80%, loans from 80 to 120%). LIHEAP and Weatherization have much lower income limits. So the rule as written would open LIHEAP and Weatherization to households well above their limits, spreading fixed money thinner across better-off households.

**Recommendation.**
- **Keep the one door:** one application, one home assessment, one income record. Readiness repairs are paid from the repair fund.
- **Eligibility flows one way.** A household that qualifies for LIHEAP, Weatherization or the bill credit qualifies for home repair automatically, with no new test. A household that qualifies only for home repair doesn't thereby get LIHEAP or Weatherization money.
- **Don't merge the programs.** Weatherization stays with DOE and repair with HUD, each as today, joined at the front door. That follows your "use existing machinery first" rule (`DEC-2026-11-13-08`) and answers the question the housing dossier left to clean power.

**Why:** the poorest households face no extra test, which is your "guide, don't police" rule, and the money keeps going to them first. *Cost:* none.

## 7. Charger tax credit plus Charging Gap awards: allow both, cap the total

**The problem.** A charging site could take the restored charger credit (30C) and a Charging Gap award of up to 80% of its cost. Stacked, federal money could exceed the site's whole cost.

**Recommendation.**
- **Allow both, but total federal support (award plus credit) may not exceed 80% of the site's documented cost.** The award is reduced by the credit's value. Because awards are auctioned, bidders will price that in.
- **Simplest to run:** the site states its expected credit when it bids, and the award agreement caps the total.
- The overlap ends anyway when the vehicle credits phase out after 2034 (CLI-1A.02), so this is a rule for a few years only.
- *Cost:* a slight saving.

## 8. Buy Clean on federally funded highways: yes, phased

**Background.** Buy Clean is decided (memo 2, part 2 A). The specification applies it to "federal construction and federally funded highway projects". Highways are the largest public buyer of cement, steel and asphalt, and Buy Clean is the demand side for the clean steel and cement your contracts for difference pay to build (CLI-9.01). Without highways, Buy Clean covers only a small share of that market.

**Recommendation.**
- **Yes, phased.** Concrete, cement and steel first, where suppliers already publish environmental product declarations. Asphalt and glass come in once declarations for them are common.
- **Limits are set from declarations suppliers already publish,** tightening every three years.
- **Small projects below a size threshold** (set in implementation) are exempt, to spare small towns the paperwork.
- **Written once,** in the clean power and climate act. The Moving America Act of 2031's highway division cross-refers to it, so state DOTs see one rule.

## 9. The conflicting decision records

*(December 22)* Rechecked on main at cce9dc6: none of the five has been recorded since; all still stand as described.

| Conflict | Recommendation |
| --- | --- |
| Credit hold: `DEC-2026-11-25-03` says about $52B; the booking says $47.1B (S17: $22.9B and $24.2B) | A correction entry that records the booked $47B, as your rule for quick-sized decisions asks (`DEC-2026-12-09-01`) |
| The larger carbon fee: added by `-11-25-05`, dropped by `-11-25-14`; the status file doesn't show it | Mark `-11-25-05`'s carbon fee step as changed by `-11-25-14` in `decision-status.csv`. Don't revive it now. |
| B3 measurement: `-12-04-07` (decade average) vs `-12-08-02` (every or nearly every year) | Mark `-12-04-07`'s B3 clause as changed by `-12-08-02` |
| The public builder's early credit: `-12-04-48` defers it; the booking plan and ledger item RF-052 say "booked" | `-12-04-48` stands, as the later and specific decision. Correct the booking plan and RF-052 to "deferred". |
| You plan on 70% clean power in 2035 (`-12-04-46`), but the standard's payments are booked on the model's 73% path | **Leave the booking as is** and say so where the figures appear. At 70%, suppliers fall further short and pay more into the general fund, so booking at 73% *understates* receipts; it is the cautious side for the debt goal. Reconcile when the demand-responsive model arrives (`-12-04-48`). |

## 10. The clean-up: public pages first

1. **First, the public case and the site** (`9-public-case.md` and the site's clean power text). They need:
   - the January 2031 start at about $36 a ton;
   - "$405 an adult in 2035" (not "$440 a person");
   - the 2035 result on the goal's own measure, about 43% below 2005 in net greenhouse gases (not 41% energy carbon dioxide);
   - a recomputed cost headline.

   This is what people read, and today it is wrong on dates and numbers. *(December 22)* The site now says $405 an adult; the public case and the rest of the site are unchanged.
2. **Then the clean power specification and `provisions.json`.** Rebuild `provisions.json` from the corrected specification, so the two can't drift apart again. The specification needs:
   - the fee start;
   - clean heat at 45% in 2032 and 60% in 2034;
   - the FY2038-39 ceiling on the credits;
   - the grid list and public builder in 2029-30;
   - the vehicle placements from milestone fix B-2;
   - provisions for line-worker training and permitting staff;
   - *(December 22)* the Corps' place in CLI-7K and CLI-8.01 (`DEC-2026-12-21-05`), and a line that FEMA's Disaster Relief Fund stays at CBO's baseline (`DEC-2026-12-19-01`).
3. **Then transportation** (the January fuel-tax steps, already in `provisions.json` and `5-delivery.md` since #723 *(December 22)*, still to carry into the specification and `3-design.md`; the per-mile charges from October 2031; the model's re-booked top-up figures), **secure floor** (the child benefit's start; the dividend's rail), and **fair financing** (the dropped carbon fee step).
4. **Last, the ledger and vote files:** the seven rows booked on a different bill from the one the specifications name, and the clean power act counted as three bills.

Steps 2-4 are routine. Step 1 changes no commitment, but it is public, so it's worth your look before it goes up.

**Order relative to your answers:** if you take items 1, 3, 4 and 5, the clean power specification changes again. So answer those first, and let step 2 of the clean-up carry them in the same pass.
