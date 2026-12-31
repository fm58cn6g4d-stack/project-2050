# A regional design for the grid and energy system

Role: where Project 2050's clean power plan gets built, region by region: the generation, the lines, the firm power, who builds, under which law, and when. Status: **draft, December 23, 2026; figures redone December 30 on the plan as booked in `MOD-energy` 0.8.0. Espen answered its five questions on December 23; `policy-changes.md` holds the exact policy text.** The rest is a proposal. It changes no booked figure or model of record, and the specification changes only when those answers are entered there. Written on the signed text of BAAJA (P.L. 119-155) [SRC-4622] and the plan as it starts on January 20, 2029.

Files: `policy-changes.md` (the five decisions as exact changes), `results.md` (the siting check's output), `storage.md` and `storage_check.py` (why the national model builds so much storage), `solar-value.md`, `solar_value_check.py` and `solar_lines_check.py` (how well solar keeps its value in the energy model, and whether new lines help), `next_version_check.py` (three corrections tested together, for memo 15), `wind_factory_check.py` and `solar_fills_in_check.py` (what limits wind and solar building, for memos 12 and 13), `regional_check.py` and `build_inputs.py` (how it was made; a design aid, not a project model), `bills.md` and `regional_bills.py` (home electric bills by region, and more clean supply in the Mid-Atlantic), `baaja_debt_check.py` (what option C, BAAJA with the standard on sales, does to debt, line by line), `model-comparison.md` and `model_comparison.py` (the energy model and the grid simulator side by side, and why they differ), `energy_model_timing.py` (an earlier test of three of the energy model's rules, on its version 0.4.0), `coal-timing.md` and `coal_timing_check.py` (the transition guarantee if coal closes later), `coal_spread_cost.py`, `late-coal-units.csv` and `coal-dates/` (the arithmetic, the plant list and the simulator's results behind memo 11, `../memos/11-coal-closing-dates.md`).

**What the update changed (December 30, 2026).** The first version used an energy model from December 23. The booked plan now has more wind (392 GW in 2035, not 310), less solar (700, not 821), about half the batteries, and coal plants that mostly stand by until closing dates that run to 2040. The design holds: the same places come first, and the 35 GW layout works better than before. Three findings moved. New gas needs are smaller, because the coal plants standing by and the ones that switched to gas help in storms. The layout no longer raises Texas's power prices. And the Mid-Atlantic needs little new gas in 2035 unless data centers grow at the high rate.

## 1. The design in brief

1. **Keep the national goals.** Plan on 70% clean power in 2035, aim for 75%, and keep the standard at 80% by 2035 and 100% by 2040 (`CLI-3A.01`, `CLI-14.03`). The siting check, which gives each region its own weather, demand and limits, lands at about 72%, or 72-78% in other sets of weeks. That supports planning on 70%; the national model says 74%. In 2040 it reaches about 88% (89-94% in other weeks) against the national model's 94%. The connection goals are about 70 GW of wind and solar in 2030, 110 in 2033 and 140 from 2035; the booked plan reaches 74, 112 and 135 (`MOD-energy` 0.8.0). **The last tenth is the hard part.**
2. **Three speeds of building.** First, get more out of the lines we have (2027-31). Second, build lines inside regions, most of them already planned (2029-35). Third, build new ties between regions (2032-42).
3. **Put the first big ties on Texas's borders.** By 2035 all 20 GW of the new ties the check builds touch Texas. They cost about $30 billion and replace about 34 GW of new gas plants, nearly all of them in Texas.
4. **Then connect the Midwest to the Mid-Atlantic and New York.** By 2040 the check picks 8 GW from the Midwest into PJM, or 16 if up to 70 GW of ties can be built, when it is the largest path.
5. **Bridge the years before the lines exist with flexible data centers.** Only about 8 GW of ties can realistically be finished by 2035, and they replace just 7 GW of new gas. If half of the new large load can be turned down first, Texas needs 12 GW of new gas instead of 32.
6. **Bring firm clean power to the places lines help least:** PJM, New York City, New England and the Southeast.
7. **Treat PJM as the emergency.** On December 22 its auction came up 16.3 GW short for 2029-30, more than double July's gap [SRC-4624]. That is the first year of the plan.

**What ties do and don't do.** In the check, ties add 0.4 points of clean power in 2035 and about 0.7 in 2040. They save about $2 billion a year in 2035 and $3.5 billion in 2040. Their main value is fewer new gas plants and surviving severe storms. The clean share itself depends on how fast wind, solar and storage get connected, so interconnection comes first.

**Who gains.** In 2040 the 35 GW layout cuts PJM's wholesale energy price by about 5% and leaves Texas's and the Midwest's almost unchanged (about 1% higher in the Midwest). The first version of this page had both rising about 5%. Texas also gets storm insurance and sales. With the largest set of ties, 55 GW, Texas's price does rise, by about 8%, so the offer to Texas should still be open about it.

## 2. What the law now does, and the gaps it leaves

| Subject | What the law does | What the plan still has to do |
| --- | --- | --- |
| Siting | FERC can permit interstate lines of 230 kV or more after a state's one-year clock [SRC-4622, §2101]. TVA, Bonneville and WAPA are covered; state, city and most co-op utilities are not unless they volunteer | Staff FERC to use it from day one |
| Existing corridors | Upgrades within, and up to a quarter mile beside, existing rights-of-way skip environmental and historic review [§2102]. FERC must require grid-enhancing technology and better conductors where they pay [§2109] | Fund public and co-op utilities, which the FERC rule misses |
| Planning between regions | Joint planning is required: rule due June 2027, filings December 2028, so first selections about 2030-31 [§2103] | **No minimum transfer amount exists in law.** `CLI-6A.01` supplies it |
| Interconnection | One plan, one queue and a fixed fee per MW, **in RTO regions only** [§2106] | **The Southeast and the non-RTO West are left out.** `CLI-6A.04` (new) supplies it |
| Data centers | Other customers may not carry the costs a data center adds, including generation. No size threshold; computing loads only [§2107] | Other large loads, clean supply, and Texas (`CLI-6A.03`, amended). The section has no ERCOT exclusion, but whether it binds Texas's retail rates is unsettled |
| Permits | Agencies face damages for "interference" and for treating like projects differently [§§1401-1402] | Protect the plan's own standards, and cap damages (`CLI-3A.03`, rewritten) |
| Credits | Wind and solar credits ended for projects starting after July 4, 2026; storage, nuclear and geothermal continue | R1 restores them for projects that start after enactment (Espen, December 22, answer 3) |
| Texas | Outside FERC siting and planning [§§2101, 2103] | An offer, not a mandate (`CLI-10.04`, new) |

Emergency orders keeping old plants open need a clean end. In September 2026 the D.C. Circuit rejected DOE's use of them for the Campbell coal plant [SRC-4646]. From January 2029, DOE should let them lapse unless the grid operator shows a specific shortage, and then use short, paid contracts with an end date.

## 3. The national backbone

| Stage | Where | Size | Cost | Carrying power |
| --- | --- | --- | --- | --- |
| **A. Finish what's started** | Southern Spirit, Texas-Southeast (3 GW, expected 2032 [SRC-4628]); Grain Belt Express, Kansas-Indiana (5 GW, federal permits expected January 2027 [SRC-4640]); TransWest Express (2029), SWIP-North, Cross-Tie (2030) [SRC-4639] | About 8 GW across the regions' borders, plus the western lines | Private, with DOE loans or capacity contracts where a project stalls | 2029-33 |
| **B. Texas's borders** | North to the Plains, east to the Gulf states of the Midwest region, west to New Mexico and Arizona | To about 20 GW | $30-40B | From 2035 |
| **C. Midwest to PJM to New York** | Converters and high-voltage lines joining MISO's 765 kV grid to PJM; PJM to New York | At least 8 GW into PJM, 12-20 where joint plans support it (the check picks 8-16); 2-5 GW into New York | $13-23B | 2036-42 |
| **D. Storm insurance** | Georgia-Florida, Georgia-Carolinas, Carolinas-PJM, Front Range-Plains, Utah-California | NERC's list, 0.3-2 GW each [SRC-4623] | About $5-10B | 2035-40 |

**Goal (new):** about 10 GW of new ties in service by 2035, 35 GW by 2040 (NERC's figure, `CLI-6A.01`) and about 50 GW in the early 2040s. The check would build 20 GW by 2035 if it could. That isn't realistic: BAAJA's first joint plans arrive about 2030-31, and the standby builder's first lines carry power about 2037 (`CLI-10.03`). With only the 8 GW from stage A, the check still adds 26 GW of new gas in Texas by 2035. Flexible data centers cut that to 6 GW, which is why the data center rule comes first.

**Espen's layout against NERC's list.** In 2040 the chosen 35 GW leaves almost no new gas to build; NERC's list (27.6 GW between these regions) leaves 13 GW, and no ties leaves 38 GW. It avoids as much gas as the check's own best placement, for about $1 billion a year more.

**Money.** The 2040 ties cost about $48-64 billion in all (35 to 50 GW). The first tranche alone has $25B in grants, $100B in loans and $20B in capacity contracts (`CLI-10G.01`), so the plan needs no new money for ties. Lines inside regions are larger, and mostly paid by the region's customers. The Midwest's current set is now estimated at $27.2 billion, up from $21.9 billion [SRC-4626].

**Who builds.** Private and regional builders first. If none files within a year, the standby builder steps in under `CLI-10.03`: WAPA for the Plains and Southwest, Bonneville for the Northwest, TVA and the new eastern corporation for the East.

## 4. Region by region

Shares are clean power as a share of the region's own generation: 2035 from the check with ties, 2040 with the 35 GW layout Espen chose. GW are totals including what stands today. The check places wind and solar where they are cheapest, so it understates what New York, New England and the Northwest will build under their own laws. Treat the figures as guides, not quotas. Two places sit at the check's siting limits in 2040 (wind in the Midwest and solar in the Mid-Atlantic, 250 GW), which says how much the plan leans on them, not that so much can be sited there.

| Region | Clean, 2035 → 2040 | Solar, 2035 | Wind, 2035 | Storage, 2035 | First job |
| --- | --- | --- | --- | --- | --- |
| California | 89 → 94% | 93 | 14 | 41 | Trade midday solar across the West |
| Northwest (WA, OR) | 79 → 87% | 3+ | 8+ | 2+ | Firm winter supply, one western market |
| Mountain and Basin | 88 → 94% | 23 | 58 | 7 | Open wind and geothermal land |
| Southwest (AZ, NM) | 80 → 91% | 40 | 11 | 16 | Storage at every solar site |
| Texas (ERCOT) | 77 → 91% | 182 | 47 | 110 | Ties, winter hardening, flexible data centers |
| Plains (SPP) | 88 → 92% | 12 | 90 | 7 | 765 kV out of the wind belt |
| Midwest (MISO) | 73 → 88% | 77 | 106 | 26 | Finish the 765 kV grid; replace coal in place |
| Mid-Atlantic (PJM) | 59 → 80% | 102 | 35 | 10 | Close the 16 GW gap without locking in gas |
| New York | 67 → 90% | 4+ | 12+ | 2+ | Firm power for New York City by 2032 |
| New England | 65 → 90% | 4+ | 9+ | 3+ | Winter energy: Maine and offshore wind |
| Carolinas | 81 → 92% | 29 | 0 | 9 | Solar with storage; nuclear uprates |
| Southeast (GA, AL, MS) | 65 → 84% | 65 | 0 | 26 | Real regional planning; fewer new gas plants |
| Tennessee Valley | 66 → 86% | 19 | 0 | 2 | Change TVA's gas plan |
| Florida | 42 → 88% | 48 | 0 | 8 | Solar well above today's plans, then storage |

### The West

**California.** Clean already most hours; evenings and dry years are the problem. Build storage that lasts longer than four hours, use the Salton Sea and northern geothermal fields, and send midday solar east. From January 1, 2028, state law lets California's grid operator run the western markets under rules set by a new independent body, ROWE, once the operator's board, federal regulators and the state utilities commission have each signed off [SRC-6625]. The operator still runs the markets; the day-ahead market it runs for the West already has PacifiCorp (May 2026) and Portland General (October 2026), with more members due in October 2027 and October 2028 [SRC-4632].

**Northwest.** Hydro is flat and winter peaks are growing; NERC rates it high risk from 2029 [SRC-4415]. Add wind from Montana and Wyoming, storage, heat pump efficiency and demand response. Use Bonneville's added $10B borrowing (`CLI-10.02`) on its own grid first. Bonneville proposed joining Markets+ in 2028 [SRC-4633] and is said to be reconsidering [SRC-4634]. **Design choice: one market for the whole West,** or at least rules that remove the friction between two. DOE can direct Bonneville and WAPA toward it.

**Mountain and Basin.** The West's supplier, with Wyoming and Montana wind and Nevada geothermal. BAAJA speeds public-land rights-of-way and geothermal. Finish Gateway West, TransWest, SWIP-North, Greenlink and Cross-Tie. WAPA's $10B borrowing backs lines no utility will.

**Southwest.** The best solar in the country, and the SunZia line (3 GW) has run since April 2026 [SRC-4639]. Pair nearly all new solar with storage. This region becomes Texas's western tie. Tribal nations should be offered ownership in lines and plants that cross their land.

### The center

**Texas.** The most solar and storage of any region, and the place where isolation costs most. Without ties, the check needs about 32 GW of new gas by 2035 to ride out another February 2021; with 20 GW of them, none. If storms knocked out only half as many extra gas plants as assumed, that need would fall to 15 GW. NERC found Texas still short in a repeat even after 14 GW of ties [SRC-4623], so ties go with winterized gas supply, storage and data centers that can turn down. Texas now makes large loads pay transmission charges on at least 85% of contracted peak for 15 years [SRC-4627]. Federal money comes with conditions, first that the ties run both ways, and ERCOT keeps its independence (`CLI-10.04`).

**Plains.** The wind belt. Its 765 kV lines are being bid now (SPP bid list, December 11, 2026) [SRC-4648]. Extend them south to Texas and east to the Midwest. Rural co-ops get USDA financing and help upgrading existing lines.

**Midwest.** NERC's first high-risk year is 2028 [SRC-4415]. The 3,631-mile 765 kV program survived a five-state challenge at FERC on December 17 and is due 2032-34 [SRC-4626]. Reuse coal plants' grid connections for storage, wind and solar, so towns keep a plant and a tax base; the worker guarantee (`CLI-11`) covers the rest. After 2035 the region exports east.

### The East

**Mid-Atlantic (PJM).** The hardest region: one-fifth of the country's demand, the most data centers, the least room. In order:
1. *By 2029:* PJM's emergency purchase, now waiting on FERC until February 28, 2027 [SRC-4625], should count storage, demand response, nuclear uprates and surplus grid connections equally with gas. New data centers bring new clean supply or accept being turned down first. PJM tried a version of this; FERC rejected it on October 9, 2026, because it appeared to regulate retail customers [SRC-4649]. PJM plans to refile in January 2027. `CLI-6A.03` gives FERC the authority it lacked.
2. *2029-33:* upgrade conductors, connect the backlog, and add storage at retiring plants.
3. *2033-40:* 12-20 GW from the Midwest, more offshore wind, and about 8-10 GW of clean firm power by 2035 and 13-16 GW by 2040 (nuclear restarts and new units, gas with carbon capture, geothermal where possible).

**Turning data centers down doesn't fix PJM.** In the check it saves no new gas there, because PJM is short of energy all year, not only of supply in storms. On the plan's main path it needs only about 3 GW of new gas by 2035, since its coal plants still stand by. If data centers grow at the high rate it needs 32 GW, and new clean supply cuts that to 13.

Any new gas plant should be carbon-capture ready and priced to run less each year.

**New York.** The city is short from 2032, by up to 1,850 MW for 15 hours at a time by 2036; four-hour batteries alone can't fill that [SRC-4635]. The Champlain Hudson line (1,250 MW) opened in May but isn't counted on in winter. Build Sunrise and Empire 1, open the upstate bottleneck, add 2-5 GW from PJM, and develop upstate nuclear for firm supply.

**New England.** Winter fuel is the risk, not summer peak. Maine approved contracts on December 22 for 600 MW of northern wind, running 2033-34, on a new line [SRC-4636]. Massachusetts has again delayed 1.9 GW of offshore wind contracts, to January 2027 [SRC-4637]. From 2029, reopen those with federal permits settled, and add Québec and Maritimes ties and heat pump efficiency.

**Carolinas.** Large nuclear fleet and good solar. North Carolina just directed Duke to pursue about 3.8 GW of new gas for 2030-33 [SRC-4641]. The standard and restored credits should shift the later units to solar, storage and nuclear uprates.

**Southeast.** The planning gap. Regional planning here largely adds up each utility's own plan, a pending complaint says [SRC-4629, a party's claim]. No RTO means no BAAJA interconnection reform. Southern has 10 GW of large load contracted and says "there's a lot of gas in the plan" [SRC-4631]. The design: an independent regional planner with one queue (`CLI-6A.04`), without forcing an RTO.

**Tennessee Valley.** The one utility the federal government owns. Its August plan adds 7-26 GW of gas by 2040 and keeps coal running [SRC-4630]. From 2029 a new board majority, as seats open, should redo that plan to meet the standard, using the $60B bond limit (`CLI-10.02`) for storage, nuclear, solar and lines to its neighbors.

**Florida.** Almost an island: gas-heavy, hurricane-exposed and thinly tied. Florida Power & Light plans 20 GW of solar and 8 GW of storage by 2035, with gas still about 57% [SRC-4638]. The check builds 47 GW of solar and 8 GW of storage statewide by 2035 (that utility serves roughly half the state) and 138 and 60 by 2040, so most of Florida's change comes late: it is only 42% clean in 2035. That one utility alone already plans as much storage as the check puts in the whole state, so read the storage figure as low. Add a second path to Georgia, and rooftop solar with batteries at shelters, clinics and water plants.

### Outside the lower 48

- **Puerto Rico.** Rooftop solar is already a fifth of capacity, with batteries at 171,000 sites [SRC-4642]. FEMA has paid out only $2.7B of $11.1B, and DOE cut or moved about $715M of solar aid [SRC-4643]. On day one: release obligated money, restore low-income solar, and run home batteries as one power plant.
- **Alaska.** The Railbelt faces a Cook Inlet gas shortage [SRC-4647]. Expand Bradley Lake hydro, add a second link between its regions, wind and heat pumps. Diesel villages get wind, solar and batteries through USDA and the Denali Commission.
- **Hawaii.** Hawaiian Electric's islands were 37% renewable in 2025: 32% on Oahu, 57% on Hawaii Island. About 45% of its single-family homes have rooftop solar [SRC-4651]. State law asks for 100% by 2045. The live question is liquefied natural gas: state regulators sent one company's $2 billion plan back to competitive bidding in November, and talks continue [SRC-4652]. The design: storage and geothermal first; any new plant must be able to run on clean fuel and be sized as backup. No federal money for a new gas import terminal.
- **Guam.** Solar awards total about 242 MW toward a 330 MW goal by 2028, with batteries that move power into the evening [SRC-4653]. Peak demand is 266 MW, and an efficient 198 MW oil-fired plant opened in December 2025 [SRC-4654]. Island law requires 50% renewable by 2030 and 100% by 2045 [SRC-4653]. Help pay for batteries and typhoon-hardened lines.
- **U.S. Virgin Islands.** Two solar farms with batteries on St. Croix now supply more than 30 MW, and 35 MW more is planned for St. Thomas [SRC-4655]. Finish those and release rebuilding money.
- **Northern Marianas.** Two super typhoons hit in 2026. Rota's grid was about 60% restored at the November report, while a solar and battery contract for all three islands nears award [SRC-4656]. Rebuild with solar, batteries and buried or hardened lines, not like for like.
- **American Samoa.** A 25 MW solar farm with 80 MWh of batteries is planned at the airport by the end of 2027 [SRC-4657].
- **All of them** rely on imported fuel. Use FEMA rebuilding money, Interior grants and USDA loans together, and let FEMA pay for a better system than the one that failed.

## 5. Beyond power plants

- **Buildings.** Heat pumps and weatherization go first where winter peaks bind: the Northwest, New England, the Southeast and Tennessee Valley, which rely on electric resistance heat. That is the cheapest new winter capacity there (`CLI-5W`, `CLI-4H`). *The regional order is a judgment; the check doesn't model buildings.*
- **Flexible demand.** Cars, water heaters and batteries can sell into RTO markets under BAAJA [§2108]. The Southeast and West need the same right by statute.
- **Industry.** Contracts for difference (`CLI-9`) favor Gulf Coast, Midwest and Plains sites near clean power.
- **Rights, workers and communities.** Early tribal consultation, real alternatives for landowners, local benefits and the whole worker guarantee in R1.

## 6. Schedule

| When | Do |
| --- | --- |
| **2027-28** (preparation; needs others to act) | Comment on FERC's planning and data center rules. Press for pooled transformer orders and for states and unions to start line-worker training; the plan's own training money starts in FY2029, toward about 70,000 more line workers by 2036 (`DEC-2026-12-29-08`, `-10`). Urge states to join joint plans before the December 2028 filings |
| **January 20, 2029** (executive) | End unneeded emergency orders; release obligated money; name FERC and TVA nominees as seats open; direct Bonneville and WAPA toward shared western planning; publish the list of priority lines |
| **February 2029** (R1) | Restore wind, solar and storage credits; bill credit and protection; worker guarantee; methane fee |
| **2029-30** (clean power and climate act) | The standard; transfer minimums; interconnection reform for non-RTO regions; fixes to the permit damages; the standby builder |
| **October 2029 - summer 2030** (R2, R3) | First grid tranche; then the second tranche and public builders' borrowing |
| **2030-31** | First joint interregional plans; year-long listing clock starts for the standby builder |
| **2032-35** | Southern Spirit, Grain Belt, Midwest and Plains 765 kV, Maine line; 110-140 GW a year of wind and solar. From the end of 2033, coal plants that took a refinancing loan reach their closing dates, a group each year through 2039 (`CLI-11.07`) |
| **2035-42** | Texas border ties, Midwest-PJM-New York, new nuclear and geothermal; the last tenth. Coal power without carbon capture ends by 2040 |

## 7. What Espen decided

On December 23, 2026 Espen said yes to all five. `policy-changes.md` gives the current text, the new text, the working choices and the log entries.

1. **The 35 GW minimum goes where it pays:** about 20 GW on Texas's borders, at least 8 GW between the Midwest and PJM (`CLI-6A.01`).
2. **Faster interconnection reaches the Southeast and the non-RTO West,** with no forced market (`CLI-6A.04`, new).
3. **Texas gets an offer, not a mandate** (`CLI-10.04`, new).
4. **Data centers bring new clean supply or are turned down first** (`CLI-6A.03`).
5. **Permit damages are capped, and the clean standard is protected** (`CLI-3A.03`; `CLI-3A.04` retired).

## 8. How sure this is

- **The check is a sketch.** 14 regions, 13 weeks of 2025 in 3-hour steps, plus four stress weeks (February 2021, September 2022, December 2022 and June 2025) with load 5% higher as a margin. It has no limits inside a region and no 2050 climate. Unserved power is priced very high, so every case kept the lights on in those weeks; that shows what it takes, not a guarantee. With the 2035 plants, and then the 2040 plants, held fixed, it also served all load in 25 other weeks of 2025.
- **It was tested against 2025,** with the plants in service that year. At first it moved power far too freely (90 TWh into California, against 41 in fact). A $7 a MWh cost of moving power between regions cut the average miss from 13.0 to 7.2 TWh a region. It still understates flows into New York, the Midwest and Tennessee. The cost was fitted to the same year, so this isn't an independent test, and the fit sits on an edge: at $5, California's imports nearly double. **The design doesn't depend on it.** At $5 or $10, the 35 GW layout still reaches 88% clean in 2040 and saves $3.3-3.7 billion a year.
- **Line costs matter a lot.** At twice the assumed cost, the cheapest plan builds 20 GW of ties by 2040, not 35. The 35 GW minimum is worth having for reliability, but FERC should test each line's cost, as `CLI-10.03` already requires for public ones.
- **Many inputs are working choices,** labeled in `regional_check.py`: siting limits by region (raised by a quarter in this update, new clean firm plants included, because the plan now has more wind), line costs ($3,000 per MW-mile), storm outage rates and Texas's growth (60% of NERC's). Raising the siting limits by another fifth moves the clean share by 0.1-0.2 points and doesn't change the layout. Texas's result depends heavily on the storm rates.
- **Coal plants standing by do some of the work.** The plan still has 99 GW of coal in 2035 that hardly runs, and 29 GW that switched to gas. The check lets them run in storms. If they closed sooner, more new gas or storage would be needed in 2035. In 2040 no coal is left, and the layout still avoids nearly all new gas.
- **High demand breaks the 2035 goal.** If data centers grow as fast as the national model's high case, the check gets 66% clean in 2035, not 72%, and 41 GW of new gas. If the extra data centers bring their own wind and solar, it gets 73% and 13 GW. That takes about 200 GW more wind and solar than an already steep plan, so treat it as the direction, not a forecast.
- **Flexible means able to shut off.** A 2026 EPRI-led study finds such sites would lose under 0.1% of their yearly energy at 50 GW nationally, but in most regions must drop by more than 90% for at least an hour [SRC-4650].
- **Without Texas's agreement,** the 2040 design still works: 38 GW of ties, 88.0% clean instead of 88.6%, about $3 billion a year more, and Texas builds about 35 GW of its own new gas for storms.
- **How much storage is right is still open.** The plan has 246 GW of batteries in 2035, down from 482 GW in the model this page first used, which missed plants that exist (`storage.md`). Left free to choose, the check builds only 106 GW by 2035, or 138 if storage costs 40% less; those include 23 GW of pumped storage. Its three-hour steps and few weeks understate storage's value. Builders do pair storage with solar today: 2025 added 17 GW of batteries.
- **The check is less hopeful than the national model for 2040:** 88% clean against 94%. Part of that is that it sees weather and lines region by region; the gap hasn't been fully traced. The budget uses the national model.
- **Bills by region are a rough estimate** (`bills.md`): about $10 a month more for a typical home in 2035 than under current law, before the dividend, and most in Florida, the Southeast and the Mid-Atlantic. They leave out lines inside a region and how each utility sets rates.
- **Sources.** Many were read as search extracts, noted in `library/catalog.csv`. BAAJA was read in its enrolled text and FERC's October order in extract. The Hawaii and territories part now has sources, but no modeling. No entries were added to `evidence.json`; that comes with entering the decisions in the specification.
