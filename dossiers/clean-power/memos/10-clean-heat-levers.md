# Memo 10: A higher first step for the clean-heat standard

Role: decision memo for Espen, the follow-up `DEC-2026-12-04-23` asked for: levers that could support a first step above 40% of heating sales in 2032, with costs, and whether 40% is the upper limit. Status: **options for Espen, not decided; books nothing (`DEC-2026-12-04-27`).** Every cost is a quick estimate for the R07-R17 debt packages to book. The schedule itself, 40% of sales in 2032 and 60% in 2034, is decided (`DEC-2026-12-04-23`) and not reopened here; this memo asks only whether to aim the 2032 step higher with added levers.

**Decision line.** Recommended: **B, a 45% first step in 2032 (then about 52% in 2033 and 60% in 2034 as decided), backed by four low-cost levers started in 2029-30:** heat-pump training for the heating trade through the plan's apprenticeship line, pooled multi-year equipment orders, banked early-action credits for manufacturers in 2030-31, and easy-install equipment for apartments and water heating. Quick estimate: about **$3 billion once over FY2029-33**, about zero cost to the debt goal. **40% is not a hard upper limit**, but it is about the most the record supports without new levers; with them, 45% is a reasonable step and 50% is a stretch.

## 1. Why 40%, and what binds above it

The delivery-capacity findings (#577, part 3, heat pumps) recommended the 40% step because the original 60% asked for two things at once that the country has not done:

- **Equipment.** On the delivery model's committed build path (`models/tools/delivery/results.json`, MOD-delivery 0.11.0), air-source heat-pump shipments would have to reach about 6.25 million in 2032 and 6.6 million at the 2038 peak, against a record of 4.33 million (2022) and 3.64 million in 2025 (AHRI shipment data, read in `dossiers/foundations/delivery-capacity/research/08-physical-limits-evidence.md`, part 5). The fastest three-year growth on record was 11.7% a year (2019-22); the fastest single year +19.6% (2014).
- **Installers.** The model's heating-trade line for the standard needs about 51,500 installer-years in 2032 and can fill about 43,500 at its central hiring ceiling: about 8,000 short, for that one year only (`results.json`, the "CLI-4H heat pumps" line).

**What each first step asks in 2032** (scaled from the same model inputs: about 4.5 million fossil-heating replacements a year, Weatherization's 250,000 homes on top, current law's 0.33 million conversions taken out; arithmetic, not a new model run):

| 2032 step | Homes converted by the plan in 2032 | Heat-pump shipments needed | Jump from 2031 (4.42 million) | Installer-years needed (fillable about 43,500) |
| --- | ---: | ---: | ---: | ---: |
| 40% (decided) | about 2.0 million | about 5.35 million | +21% | about 34,000: fits |
| 45% | about 2.3 million | about 5.6 million | +26% | about 38,000: fits |
| 50% | about 2.5 million | about 5.8 million | +31% | about 43,000: just fits |
| 60% (original) | about 2.9 million | about 6.25 million | +41% | about 51,500: short 8,000 |

So on the model's own readings the installers are not what holds the step at 40%: they fit up to about 50% at the central ceiling. **The tighter test is the one-year jump in equipment**: at 40% it is already about the best single year on record (+21% against +19.6%), and every step above it asks for a jump the industry has never made. Both tests rest on thin evidence: the installer figure on one small Vermont contractor study and UK benchmarks (MOD-delivery's `installer_years_per_thousand_heat_pumps`, range 20-50), the equipment figure on a judgment that no past jump above the record is a guide (the model's price note says no such episode was found).

**Why the equipment limit is softer than it looks.** A heat pump's outdoor unit is an air conditioner that also runs in reverse, made on the same lines. U.S. makers shipped 10.39 million heat pumps and central air conditioners together in 2022, and 7.75 million in 2025 (AHRI, research note 08). A home that converts usually buys a heat pump instead of a new air conditioner and furnace. So the 2032 need at 45-50% (5.6-5.8 million heat pumps) is a shift in the mix of outdoor units the industry already makes, well inside its 2022 combined output, more than new factories. This is a judgment from the shipment data; no study in the register tests how fast makers can shift the mix.

## 2. The levers

Each lever's effect on the 2032 share is a judgment; none has a U.S. evaluation in the register. Costs are quick estimates.

| Lever | What it does | Existing channel | Adds to the 2032 step (judgment) | Quick estimate | Burden it adds |
| --- | --- | --- | --- | --- | --- |
| **1. Heat-pump training for the heating trade** | A short heat-pump course (sizing, cold-climate installs, refrigerant handling) for about 100,000 of today's 441,000 heating and cooling technicians (BLS, 2025, in MOD-delivery's parameters, SRC-3330), and about 10,000 more heating apprentices a year from FY2029 | The plan's apprenticeship line (LAB-8.01, up to $12,000 an apprentice, with heat-pump instructors already named in LAB-8.02); its energy sector | Removes the installer limit up to about 55-60% | About $0.25 billion for the courses (about $2,500 each) and about $0.5 billion for apprentices over FY2029-32, partly inside LAB-8's booked $4-7 billion a year | Small: voluntary courses; employers release staff for a few days |
| **2. Pooled multi-year equipment orders** | DOE pools the heat pumps that Weatherization (CLI-5W.01), public housing and federal buildings will buy over 2030-33, about 0.5-1 million units, into published multi-year orders placed in 2029-30, so makers can plan the mix shift early. The same early-order idea as the grid equipment orders (`DEC-2026-12-04-42`, item 49) | DOE and GSA purchasing; the Weatherization network | With lever 4, makes a +26-31% jump plausible: about +5 to +10 points | About $0.3-0.5 billion for a price guarantee and administration; the units themselves are already paid for | Small: buyers agree specifications earlier than they would |
| **3. A heat-pump and compressor share of the 48C allocation** | Part of the manufacturing allocation the plan restores (CLI-1A.01) is reserved for heat-pump, compressor and cold-climate equipment plants, awarded in 2030 | Treasury and DOE's existing 48C process | Plants built by 2032 add capacity at the margin; mostly helps 2033-38 | About $0 added if carved from the booked allocation; about $1.5-2 billion if added on top | Small: one more award round |
| **4. Banked early-action credits** | Manufacturers earn tradable credits in 2030-31 for heat-pump sales above their 2029 share, usable toward the 2032 step, so the jump is spread over three years instead of one | DOE's appliance certification database and the standard's own credit ledger (CLI-4H.01, `5-delivery.md`) | Spreads the jump: a 45% step then needs about +12-15% a year over 2030-32, inside the record | About zero | Small for makers (they already certify); one more ledger entry for DOE |
| **5. Easy-install equipment** | A DOE purchase challenge for 120-volt plug-in heat-pump water heaters and window or saddle heat pumps for apartments, which need no panel upgrade and little installer time | DOE's appliance and building technologies programs; public housing purchasing | About +1 to +3 points; also cuts electricians' work on panels | About $0.1-0.2 billion | Small |
| **6. Point-of-sale help already in law or in the plan** | The restored 25C credit, transferred to the installer at the point of sale from tax year 2030 (CLI-1A.01, decided and booked). Under current law, the IRA's electric-home rebates (42 U.S.C. 18795a, $4.5 billion to states and tribes, available through September 30, 2031) may still be spending in 2029-31, but the House voted on a repeal in February 2026 (H.R. 4758) and DOE changed the program's guidance in May 2026, so the plan should not count on it | IRS and installers; state energy offices | Lowers the household's cost and keeps more replacements inside the share (fewer uses of the 10% emergency allowance); adds no supply | A higher first step pulls some 25C claims forward: about $0.5-1 billion more in 2032-33, mostly timing | None added |
| **7. Licence reciprocity** | Training grants under lever 1 go first to states that accept other states' heating-contractor licences | State licensing boards | Small, local | About zero | On states: a law or rule change |

What the levers do not fix: homes on oil and propane in cold climates, where a heat pump may need a larger unit, a backup and a panel upgrade, and where installs take longest. The emergency-replacement allowance (up to 10% of a maker's sales through 2039, CLI-4H.01) stays the protection for a household whose furnace fails in winter.

## 3. Options

**A. Keep 40% in 2032; fund levers 1, 2 and 4 as insurance.** The step stays where the record supports it, and the levers make the 2034 step to 60% (a +41% jump over two years from 2032's need) safer.
- *Quick estimate:* about $1.5 billion once over FY2029-33.
  `goal_cost.py --estimate once:2030:1.5`: **Cost to the goals** (quick estimate, not a model run): $2B cost once in FY2030. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here. (The tool rounds $1.5 billion to $2 billion.)
- *Burden:* small (the levers' own, above).
- *What it buys:* the decided path, made safer. Buildings' emissions are as decided.

**B. A 45% first step in 2032, then about 52% in 2033 and 60% in 2034, with levers 1, 2, 4 and 5, and lever 3 carved from the booked allocation (recommended).**
- *Quick estimate:* about $3 billion once over FY2029-33, including the 25C pull-forward.
  `goal_cost.py --estimate once:2030:3`: **Cost to the goals** (quick estimate, not a model run): $3B cost once in FY2030. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here.
- *Burden:* small for makers and the trade; households replacing a furnace in 2032-33 see a heat pump as the default a little more often, with the credit and the emergency allowance as before.
- *What it buys:* about 0.2 million more homes converted in 2032 and 0.1 million more in 2033 than under A (about a third of a million in all), a little earlier on the same 2040 end point. It keeps the 2032 jump inside the record once early-action credits spread it.

**C. A 50% first step in 2032, with every lever, lever 3 added on top of the booked allocation, and a two-year 25C top-up for 2031-32 conversions.**
- *Quick estimate:* about $6.5 billion once over FY2029-33.
  `goal_cost.py --estimate once:2031:6.5`: **Cost to the goals** (quick estimate, not a model run): $6B cost once in FY2031. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here.
- *Burden:* larger: installers at the edge of the model's ceiling in 2032, so a short year shows up as more emergency-allowance use and higher installed prices (the model's price note: about 10% higher, range 0-20%, a judgment); makers must shift the mix by about 30% in a year even with banked credits.
- *What it buys:* about 0.45 million more homes than A in 2032 and 0.2 million more in 2033 (about 0.7 million in all). The risk is that a missed step costs makers money and households price, the same reason the findings moved the original 60%.

## 4. Consequences at a glance

| | A. 40%, levers as insurance | **B. 45%, four levers** | C. 50%, every lever |
| --- | --- | --- | --- |
| Equipment jump needed in 2032 | +21% (record +19.6%) | +26%, spread to about +12-15% a year by banked credits | +31%, about +17-20% a year with credits |
| Installers in 2032 (central) | Fits with room | Fits | At the ceiling |
| Extra homes converted, 2032-33, against A | — | about 0.35 million | about 0.7 million |
| Quick estimate (once, FY2029-33) | about $1.5 billion | about $3 billion | about $6.5 billion |
| Cost to the debt goal | about 0 | about 0 | about 0 |
| Burden added | Small | Small | Moderate, on makers, installers and some households |

## 5. Recommendation: B

- **40% is about the record, not a ceiling.** The model's own figures put installers within reach of about 50%; the binding step is a one-year equipment jump, and banked credits plus early orders spread and signal that jump at almost no cost.
- **The levers use existing machinery:** the plan's apprenticeship line, DOE's purchasing and certification database, the 48C process and the restored point-of-sale credit (`charter/STANDARDS.md`, design lens).
- **It stops short of C** because C sits at the edge of both limits at once, and the findings' warning about the original 60% applies to it in smaller form.

**What would change this:** a study of installer output per worker in U.S. conversions (one Vermont study is all there is); AHRI's 2026-28 shipments (a return to the 2022 record by 2028 would make 50% credible); how DOE measures the share (below).

## 6. Open points the memo cannot settle

- **How the share is measured.** On AHRI's raw counts, heat pumps already outsold gas furnaces in 2025 (3.64 million against 3.25 million). The energy and delivery models read the standard's share as heat pumps' share of replacements of fossil heating (about 19-25% under the plan in 2031). CLI-4H.01 says "a rising share of heat pumps or other zero-emission heat in its sales", checked against AHRI's data before enactment. If the share were read on all heating equipment, including heat pumps replacing heat pumps in the South, 40% would not bind at all. The specification needs to say which, before any step is set; this memo uses the models' reading.
- **CLI-4H.01 still reads 60% in 2032.** The specification and section 3 have not yet been changed for `DEC-2026-12-04-23` (40% in 2032, 60% in 2034, then equal steps to 100% in 2040); that is a separate edit.
- **The IRA rebates.** Whether 42 U.S.C. 18795a's money is still there in 2029 depends on a repeal not yet law (H.R. 4758) and on DOE's 2026 guidance under the second Trump administration. Nothing here counts on it.

## Evidence still needed

- AHRI's heat-pump and air-conditioner shipment data are read in research note 08 but are not yet entries in the clean-power evidence register; nor is BLS's 2025 count of heating and cooling technicians (SRC-3330 is catalogued).
- The current-law status of 42 U.S.C. 18795a (US Code through Public Law 119-134), H.R. 4758 (Congressional Record, February 25, 2026) and DOE's Program Notices 26-1 and 26-2 (May 2026): not yet catalogued.
- No U.S. evaluation of pooled heat-pump orders, early-action credits under a sales standard, or apartment plug-in heat pumps is in the register; the effects in part 2 are judgments.
- Legacy: the legacy package kept 25C through 2039 as "the cheapest credit per ton (about $80)" and proposed to revisit it with a clean-heat standard (`legacy/sources/climate-portfolio-allocation.md`, line 134); its instructor pay line for heat pumps (LAB-8B, `legacy/domains/domain-labor.md`, line 150) is now LAB-8.02. Both are restated here as context, not relied on for any figure.
