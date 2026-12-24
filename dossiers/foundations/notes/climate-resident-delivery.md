# Climate: a broad audit, and getting help to residents sooner

Role: the next step of the climate review, for Espen (they/them) through the lead. Espen's aim, December 22, 2026: "the general move i wanted to make was to audit the climate plans broadly but also make sure to speed delivery of direct-to-resident facing policies, like utility bill credits and LIHEAP increase, etc." The note does three things: (1) a broad audit of the climate plan that adds to `climate-inconsistencies-2026-12-17.md` and `climate-funding-map-2026-12-22.md` without redoing them; (2) every climate provision that reaches residents directly, with when it starts, when it could start, what limits it and what moving it costs; (3) numbered questions for Espen. Status: for Espen, through the lead, December 22, 2026. **Nothing is booked, decided or fixed here.** It builds on Espen's answers of December 22 (`climate-decisions-2026-12-22.md`): the bill credit, bill protection, the LIHEAP backstop, the worker guarantee, the methane fee and the power and storage credits all move to R1. Figures are from `main` at 9c9cbc4 plus PR #748's notes. Costs are quick estimates from `models/tools/goal_cost.py --estimate`, not model runs, shown to two decimals.

**The debt line first.** Booked FY2056 debt is 100.87%. Espen accepted up to about 100.9% for now (`DEC-2026-12-20-02`). The December 22 answers add about +0.06 point once booked, and AI-10's public broadcasting another +0.04, for about 100.97%. **Every cost below adds to that.** The recommended set in part 3 adds about +0.01 point.

## The short answer

1. **The biggest resident-facing moves are already made:** on December 22 Espen moved the automatic bill credit, cooling help and bill protection into R1, with the first credits in winter 2029-30. LIHEAP's restored block grant starts in FY2029, the earliest year the plan governs.
2. **The fastest new help costs nothing:**
   - About $8.8B of the Inflation Reduction Act's home rebates is already appropriated, available until September 30, 2031 (EV-HOU-629). DOE's notices of May 29, 2026 ended the rebates for switching from fossil fuel to electric equipment and dropped the 40% low-income share (EV-HOU-630, -631). An executive action on January 20, 2029 can restore both, with no new money and no bill. The plan doesn't take a position on these rebates today.
   - If the 2027-28 attempt to reauthorize flood insurance fails, NFIP needs a bridge in the FY2029 appropriations: extensions are routine and cost nothing.
3. **What limits speed is delivery, not law.**
   - HHS laid off about two dozen LIHEAP staff in April 2025 (EV-CLP-036). The bill credit's delivery plan assumes states' existing administrative allowance (`clean-power/5-delivery.md:54`) and has no federal staffing line.
   - The point-of-sale transfer of home credits to installers needs an IRS system that has never existed. The IRS's 2030 launch list counts only a restart of the dealer portal (`delivery-capacity/irs-2030-launches.md:14`).
4. **Two cheap speed-ups:**
   - Enact the low-income heat pumps through Weatherization (CLI-5W) in R1, so installs start in 2030. The booking already pays from FY2030 (`fiscal-profiles.csv`), so this costs nothing extra.
   - Restore the home efficiency and heat-pump credit (25C) for tax year 2029: about $3B, about +0.01 point.
5. **Keep in R2:** rooftop solar (25D) and the vehicle credits. They cost more (about +0.03 and +0.06 point for a year earlier), and they reach fewer low-income households. **Keep the Climate Dividend's date** (first payment October-December 2030): an earlier payment would be an advance with no fee behind it.

## Part 1. The broad audit: what the earlier notes miss

`climate-inconsistencies-2026-12-17.md` covers decisions the files don't yet show, and files that disagree with each other. `climate-funding-map-2026-12-22.md` covers which money is reconciliation and which is annual appropriations. This part adds what neither covers. It was checked on main at 9c9cbc4.

### A. Design gaps

| # | Gap | Where | Why it matters |
| --- | --- | --- | --- |
| A1 | **Bill protection's money and purpose don't fit its new date.** It is "added help while the standard and the price raise bills", paid "as part of the same bill credit" (`clean-power/4-specification.md:106`). The credit itself is "a fixed yearly sum", scaled down if credits exceed it (`:103`). Moved to R1 (FY2030), it now pays a year before the price starts (2031), against bills rising for other reasons. And the text doesn't say whether its booked $7.2B (`ledger-bills.csv`, CLI-5L) adds to the fixed sum or is scaled down with it. | clean power spec | Who gets how much in winter 2029-30. Settle when the specification is rewritten: recommended, bill protection's money is added to the fixed sum, and its purpose reads "while bills are above their 2029 real level" (the test it already uses to end). |
| A2 | **The LIHEAP backstop has no trigger level in writing.** "Below the restored level" could mean nominal or real dollars. | `climate-decisions-2026-12-22.md`, answer 2 | The restoration is in FY2024 real terms (`DEC-2026-12-01-18`), so the backstop should be too. Settle in the booking. |
| A3 | **The household resilience credit has no parameters.** It sits inside CLI-5F.01's add-ons "as booked" (`4-specification.md:107`). Only the legacy table describes it: roofs, shutters, elevation and defensible space, about $0.08T over ten years (`legacy/domains/domain-climate.md:173`). | clean power spec | No rate, cap or income limit, so no one can say who it reaches. Write it with the other household credits (R2, tax year 2030) in the clean-up. |
| A4 | **No low-income fares anywhere.** Transit operating help (MOV-29.06, MOV-30.05, MOV-31.40) has a service floor but no reduced-fare or low-income provision. A search of transportation and clean power found none. | transportation | A gap, not a fault: the plan has never decided one. Question 7. |
| A5 | **The IRA's home rebates (HOMES, HEEHR) have no plan position.** They are $8.8B, already appropriated and available to September 30, 2031, and DOE narrowed them on May 29, 2026 (EV-HOU-629 to -632). They are in the home dossier's evidence but in no climate file. | clean power, home | The cheapest resident-facing money there is. Question 1. |
| A6 | **The cost per home of Weatherization's heat pumps looks high.** $84B (CLI-5W, `ledger-bills.csv`) for about 250,000 homes a year from 2031 (`4-specification.md:105`) is roughly $35,000-40,000 a home over FY2030-39. The add-ons separately count "Weatherization able to fund heat pumps" inside a $0.12T legacy line (`domain-climate.md:174`), a possible overlap. | clean power, ledger | Check before booking anything new on CLI-5W. A review item, not a question now. |

### B. Delivery risks

| # | Risk | Evidence | What would reduce it |
| --- | --- | --- | --- |
| B1 | **HHS's LIHEAP office was gutted in 2025,** and the winter 2029-30 credit now depends on it: the guidance to states by spring 2029, the records match and tribes' plans. | EV-CLP-036 (data, graded C); `5-delivery.md:54` relies on states' allowances; `DEC-2026-12-01-04`'s +15% for benefit delivery in FY2029 is the only staffing money | Rebuild the office in the FY2029 appropriations: question 2 |
| B2 | **The home credits' point-of-sale transfer has no IRS system.** The plan transfers 25C and 25D to the installer at the point of sale (`4-specification.md:58`). The IRS ran a dealer portal for vehicles in 2024-25, but never one for installers. | `irs-2030-launches.md:14` counts only a restart | Count it as a new 2030 launch in the delivery-capacity work. For tax year 2029 (question 4), the credit is claimed on the return, as before 2026. |
| B3 | **NFIP's authority ran to December 11, 2026,** and the plan's reauthorization rides R2. | EV-CLP-608 (recheck due) | A bridge in the FY2029 appropriations if 2027-28 fails: question 6 |
| B4 | **States' Weatherization networks** must grow to about 250,000 heat-pump homes a year, on top of their usual work, with deferrals for homes needing repairs first. | EV-HOU-639; `4-specification.md:105` | Start in 2030 rather than 2031 (question 3), and use home repair's readiness money (HOU-12.03) for the deferrals |

### C. Provisions without money or a vehicle (beyond the funding map's part 4)

- **The December 22 moves aren't booked yet:** the LIHEAP backstop, the methane fee's own R1 receipts row, and the R1 power and storage credits (priced in `climate-r1-power-credits-pricing.md`). That is expected: they follow the lead's decision PR, in one booking.
- **The credits' household and vehicle shares are never priced apart from the power credits** (CLI-1, $0.756T, one row). So there is no resident-facing cost line for the credits. The FY2038-39 ceiling (`DEC-2026-11-25-03`) also caps them together, so in those years the low-income heat-pump credit (`4-specification.md:59`) competes with power credits inside one cap.
- **Wage insurance (LAB-18)** is R1 in the work specification but R2 in the ledger (the funding map lists it). The guarantee now rides R1 with it.

### D. Stale against current law

- **Transportation's text against its model.** The provisions text still ends the electric-vehicle fee bridge and the heavy-vehicle use tax on September 30, 2030 (`transportation/provisions.json`, MOV-29.04 and MOV-30.01). The per-mile charges now start October 1, 2031. The model is right: it carries both through FY2031 (`moving_america.py`, `ev_to` 2031; the use tax until `wd_from`, FY2032). So no booked receipts are lost. But the text, read alone, leaves FY2031 with neither the fee nor the charge. Fix it in transportation's clean-up.
- **Evidence the climate register lacks:**
  - whether the Low-Income Household Water Assistance Program (CLI-5H.02 makes it permanent) still exists, which no entry checks;
  - Weatherization's FY2026-27 funding;
  - the home rebates' status, which only the home register holds;
  - NFIP's status after December 11, 2026.

  These are research items for the clean power clean-up, before the public case cites them.
- Already listed elsewhere, not repeated: the credits' and fees' current-law status (`clean-power/3-design.md`, section 1 F), and every stale date in the specification (`climate-inconsistencies-2026-12-17.md`).

## Part 2. Every climate provision that reaches residents directly

"Now" means after Espen's December 22 answers. "Cost of moving" is the quick estimate for the earliest feasible date against the booking.

| Provision | Who gets what | Vehicle and first benefit now | Earliest feasible | What limits it | Cost of moving | Recommendation |
| --- | --- | --- | --- | --- | ---: | --- |
| Automatic bill credit (CLI-5H.01) | SNAP, SSI, LIHEAP and FDPIR households: a yearly credit on the energy bill, no application, about $12B a year with LIHEAP | R1; winter 2029-30 (decided) | Winter 2029-30 | States' plans (due September 1, 2029); the records match; HHS's office (B1) | already decided (+0.02) | Keep; rebuild HHS's office (question 2) |
| Cooling help and water help (CLI-5H.02) | Cooling counted like heating; water-bill help through water utilities | R1 with the credit (decided) | Winter 2029-30 for cooling; water help depends on whether the program still runs (part 1 D) | Water utilities' vendor agreements | inside the credit | Keep; check the water program's status |
| Bill protection (CLI-5L.01) | Added help for low- and moderate-income households | R1 (decided) | FY2030 | Its fit with the credit (A1) | already decided | Settle A1 in the specification |
| LIHEAP's block grant restored (RST-LIHEAP) | States and tribes; crisis and application help | Annual appropriations: FY2029 +10%, FY2030 on at FY2024 real | FY2029 (the full-year bill, early 2029) | Annual votes; the backstop covers cuts | none | Keep |
| LIHEAP backstop | Tops up the credit if appropriations fall short | R1 (decided) | FY2030 | Its trigger level (A2) | none unless Congress cuts | Write it in real terms |
| IRA home rebates (HOMES, HEEHR) | Rebates for efficiency, heat pumps and appliances, through states | Already appropriated ($8.8B, to September 30, 2031); narrowed by DOE in May 2026 | January 20, 2029, by executive action | DOE's notices; how much is unspent then (not known) | none | **Restore by executive action (question 1)** |
| Weatherization heat pumps (CLI-5W.01) | About 250,000 low-income homes a year | R2; from 2031 | 2030 (states' Weatherization program years) | Weatherization networks (B4); cost per home (A6) | about 0.00 (booked from FY2030) | **Enact in R1, first installs in 2030 (question 3)** |
| Weatherization base | Efficiency work for low-income homes | Annual appropriations, at least current level | Continues | Annual votes | none | Keep |
| Home repair and the one front door (HOU-12.01, .03) | Repair grants and loans to 120% of area median income; readiness repairs; one application | R2 money from FY2030 ($2B), $4B a year FY2031-38; a $300M bridge in FY2029 | FY2030 | Grantees' build-up; the HUD-DOE rule | none | Keep; the one-way eligibility of answer 6 goes into HOU-12.03 |
| Home efficiency and heat-pump credit (25C) | Up to the credit's limits for efficiency and heat pumps; refundable; at the point of sale from 2030 | R2; tax year 2030 (repealed after 2025, EV-CLP-225) | Tax year 2029, on returns | No point-of-sale system until 2030 (B2) | about $3B once: **+0.01** | **R1 for tax year 2029 (question 4)** |
| Rooftop solar and batteries (25D) | Homeowners installing solar and batteries | R2; tax year 2030 | Tax year 2029 | As 25C | about $9B once: +0.03 | Keep in R2 (question 5) |
| Vehicle credits (30D, 25E, 45W, 30C) | New and used electric vehicles at the dealer; chargers | R2; tax year 2030 (ended 2025-26, EV-CLP-224, -226) | Tax year 2029 | Dealer portal restart | about $21B once: +0.06 | Keep in R2 (question 5) |
| Household resilience credit (in CLI-5F.01) | Roofs, shutters, elevation, defensible space | R3; FY2031 | Tax year 2030 | No parameters (A3) | about 0.00 (the same tax year) | Write it with the household credits, tax year 2030 (clean-up) |
| Climate Dividend (CLI-2A) | Equal quarterly payment per adult, about $410 a year in 2035 | R2; first payment October-December 2030 | October-December 2030 | Paid from the carbon fee, which starts January 1, 2031 | — | Keep |
| Flood, wind, wildfire and hail premium help (CLI-7.01) | Low- and moderate-income primary homes | R2; FY2030 | FY2030 | New Treasury office; NFIP's systems; the codes condition | none | Keep; NFIP bridge (question 6) |
| Buyouts and the mitigation fund (CLI-7K.01) | Voluntary buyouts; local mitigation | R2; FY2030 | FY2030 | FEMA's capacity | none | Keep |
| Worker transition guarantee (CLI-11) | 90% of old wages for two years; training; pension bridge | R1; layoffs from R1's enactment (decided) | 2029 | States' unemployment systems | already decided | Keep |
| Transit and rail packages (MOV-29.06, .07; MOV-30.05; MOV-31.40) | Service and operating help; no fare help | R1 (2029), R3 (2030), the 2031 act | As planned | Obligation pace; the 2031 authorization | — | Keep; fares are question 7 |
| Workplace heat standard (LAB-6) | Water, shade, rest for workers | Executive action January 2029; the labor act | January 2029 | OSHA's rule record | — | Keep |
| Clean-vehicle per-mile charge (MOV-29.03), a cost | Electric-vehicle owners pay by the mile | R1; from October 1, 2031 | — | The IRS's collection system | — | Keep; fix the text (part 1 D) |

## Part 3. Questions for Espen

Recommendations first. Costs are quick estimates. Taken together, the recommended answers add about +0.01 point of FY2056 debt.

1. **Should the plan restore, by executive action on January 20, 2029, the IRA home rebates' coverage that DOE cut in May 2026:** rebates for switching from fossil-fuel to electric heating and appliances, and the 40% share reserved for low-income households? *Recommended: yes.* It uses money already appropriated (available to September 30, 2031), needs no bill and reaches households in 2029. *Cost:* none. *How much is left is not known:* the latest figure on file is from September 2024, when 27 states had applied for their full allocation, DOE had fully funded 11, and four had rebates open to consumers (EV-HOU-629). A research check of DOE's obligations before the lead puts this to Espen would size it. *Alternative:* leave the rebates as DOE left them.
2. **Should the FY2029 appropriations rebuild HHS's LIHEAP office, so the automatic bill credit can reach households in winter 2029-30?** *Recommended: yes.* About $10-20M a year for staff (replacing the roughly two dozen laid off in 2025), plus the records-match systems: under $50M a year, **about +0.004 point or less**. The 2027-28 dry-run match is the first use. *Alternative:* rely on states' allowances, as the delivery plan does now (no cost; more risk to the first winter).
3. **Should the low-income heat pumps through Weatherization be enacted in R1, so installs start in 2030 instead of 2031?** *Recommended: yes.* The booking already pays from FY2030, so moving the law costs about **0.00 point**. Before anything new is booked, the cost per home (A6) is checked. *Alternative:* keep R2 and 2031.
4. **Should R1 restore the home efficiency and heat-pump credit (25C) for tax year 2029,** a year before the other household credits? *Recommended: yes.* It costs about $3B once (JCT scored the credit's repeal at $21.2B through FY2034, EV-CLP-215; one year, with refundability, is about $2.5-3.5B): **about +0.01 point**. It is claimed on the 2029 return; the point-of-sale transfer starts in 2030. *Alternative:* keep tax year 2030 (no cost).
5. **Should rooftop solar (25D) and the vehicle credits stay in R2, for tax year 2030?** *Recommended: yes.* A year earlier would cost about $9B for 25D (+0.03) and about $21B for the vehicle credits (+0.06; JCT's repeal scores, EV-CLP-215, -216, one year). Both reach mostly households above the middle, and the vehicle market waits on the fleet standards anyway. *Alternatives:* move either one to R1.
6. **If the 2027-28 attempt to reauthorize flood insurance fails, should the FY2029 full-year appropriations carry an NFIP extension to R2?** *Recommended: yes.* Short extensions are routine (36 since FY2017, EV-CLP-608). *Cost:* none.
7. **Should the plan add low-income transit fares?** *Recommended: not now.* Leave it open for transportation's L4 list (board owed item 5), where it can be designed with the operating tier. It would be a new program: each $1B a year from FY2030 is about **+0.08 point**. *Alternative:* add a reduced-fare grant now.

**Not asked, for information:**
- Bill protection's fit with the credit (A1), the backstop's trigger level (A2) and the resilience credit's terms (A3) are settled in the booking and the clean power clean-up, as recommended above.
- The transportation text fix and the evidence gaps (part 1 D) go into the clean-up, which starts with the public case.

## Commands

```
python3 models/tools/goal_cost.py                                   # booked: FY2056 debt 100.87%
python3 models/tools/goal_cost.py --estimate yearly:2029:0.00014    # Q2, $50M a year: +0.004
python3 models/tools/goal_cost.py --estimate once:2030:3            # Q4, 25C for tax year 2029: +0.009
python3 models/tools/goal_cost.py --estimate once:2030:9            # Q5, 25D a year early: +0.027
python3 models/tools/goal_cost.py --estimate once:2030:21           # Q5, vehicle credits a year early: +0.063
python3 models/tools/goal_cost.py --estimate yearly:2030:0.0027     # Q7, $1B a year of fare help: +0.079
```

The tool prints one decimal; the two-decimal figures are its own `estimate()` function, read directly.
