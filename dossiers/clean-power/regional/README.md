# A regional design for the grid and energy system

Role: where Project 2050's clean power plan gets built, region by region: the generation, the lines, the firm power, who builds, under which law, and when. Status: **draft proposal, December 23, 2026; not decided.** It changes no booked figure, provision or model of record. What Espen has already decided is cited by its ID; part 7 lists what is new and needs an answer. Written on the signed text of BAAJA (P.L. 119-155) [SRC-4622] and the plan as it starts on January 20, 2029.

Files: `results.md` (the siting check's output), `regional_check.py` and `build_inputs.py` (how it was made; a design aid, not a project model).

## 1. The design in brief

1. **Keep the national goals.** Plan on 70% clean power in 2035, aim for 75%, and keep the standard at 80% by 2035 and 100% by 2040 (`CLI-3A.01`, `CLI-14.03`). The siting check, which gives each region its own weather, demand and limits, lands at about 71-72%, or 72-77% in other sets of weeks. That supports planning on 70%. In 2040 it reaches 87-89% against the national model's 95%. **The last tenth is the hard part.**
2. **Three speeds of building.** First, get more out of the lines we have (2027-31). Second, build lines inside regions, most of them already planned (2029-35). Third, build new ties between regions (2032-42).
3. **Put the first big ties on Texas's borders.** By 2035 about 21 of the 24 GW of new ties the check builds touch Texas. They cost about $35 billion and replace about 31 GW of new gas plants, most of them in Texas.
4. **Then connect the Midwest to the Mid-Atlantic and New York.** By 2040 this becomes the largest path: 12-20 GW from the Midwest into PJM.
5. **Bring firm clean power to the places lines help least:** PJM, New York City, New England and the Southeast.
6. **Treat PJM as the emergency.** On December 22 its auction came up 16.3 GW short for 2029-30, more than double July's gap [SRC-4624]. That is the first year of the plan.

**What ties do and don't do.** In the check, ties add less than half a point of clean power in 2035 and about one point in 2040, and save about $2 billion a year in 2035 and $5 billion in 2040. Their main value is fewer new gas plants and surviving severe storms. The clean share itself depends on how fast wind, solar and storage get connected, so interconnection comes first.

## 2. What the law now does, and the gaps it leaves

| Subject | What the law does | What the plan still has to do |
| --- | --- | --- |
| Siting | FERC can permit interstate lines of 230 kV or more after a state's one-year clock [SRC-4622, §2101]. TVA, Bonneville and WAPA are covered; state, city and most co-op utilities are not unless they volunteer | Staff FERC to use it from day one |
| Existing corridors | Upgrades within, and up to a quarter mile beside, existing rights-of-way skip environmental and historic review [§2102]. FERC must require grid-enhancing technology and better conductors where they pay [§2109] | Fund public and co-op utilities, which the FERC rule misses |
| Planning between regions | Joint planning is required: rule due June 2027, filings December 2028, so first selections about 2030-31 [§2103] | **No minimum transfer amount exists in law.** `CLI-6A.01` supplies it |
| Interconnection | One plan, one queue and a fixed fee per MW, **in RTO regions only** [§2106] | **The Southeast and the non-RTO West are left out** (ask 2) |
| Data centers | Other customers may not carry the costs a data center adds, including generation. No size threshold; computing loads only [§2107] | Other large loads, clean supply, and Texas (ask 4). The section has no ERCOT exclusion, but whether it binds Texas's retail rates is unsettled |
| Permits | Agencies face damages for "interference" and for treating like projects differently [§§1401-1402] | Protect the plan's own standards, and cap damages (ask 5) |
| Credits | Wind and solar credits ended for projects starting after July 4, 2026; storage, nuclear and geothermal continue | R1 restores them for projects that start after enactment (Espen, December 22, answer 3) |
| Texas | Outside FERC siting and planning [§§2101, 2103] | A deal, not a mandate (ask 3) |

Emergency orders keeping old plants open need a clean end. In September 2026 the D.C. Circuit rejected DOE's use of them for the Campbell coal plant [SRC-4646]. From January 2029, DOE should let them lapse unless the grid operator shows a specific shortage, and then use short, paid contracts with an end date.

## 3. The national backbone

| Stage | Where | Size | Cost | Carrying power |
| --- | --- | --- | --- | --- |
| **A. Finish what's started** | Southern Spirit, Texas-Southeast (3 GW, expected 2032 [SRC-4628]); Grain Belt Express, Kansas-Indiana (5 GW, federal permits expected January 2027 [SRC-4640]); TransWest Express (2029), SWIP-North, Cross-Tie (2030) [SRC-4639] | About 8 GW across the regions' borders, plus the western lines | Private, with DOE loans or capacity contracts where a project stalls | 2029-33 |
| **B. Texas's borders** | North to the Plains, east to the Gulf states of the Midwest region, west to New Mexico and Arizona | To about 20 GW | $30-40B | From 2035 |
| **C. Midwest to PJM to New York** | Converters and high-voltage lines joining MISO's 765 kV grid to PJM; PJM to New York | 12-20 GW into PJM; 2-5 GW into New York | $13-23B | 2036-42 |
| **D. Storm insurance** | Georgia-Florida, Georgia-Carolinas, Carolinas-PJM, Front Range-Plains, Utah-California | NERC's list, 0.3-2 GW each [SRC-4623] | About $5-10B | 2035-40 |

**Goal (new):** about 10 GW of new ties in service by 2035, 35 GW by 2040 (NERC's figure, `CLI-6A.01`) and about 50 GW in the early 2040s. The check would build 24 GW by 2035 if it could. That isn't realistic: BAAJA's first joint plans arrive about 2030-31, and the standby builder's first lines carry power about 2037 (`CLI-10.03`). Until then, Texas needs demand flexibility, storage or some new gas to cover the difference.

**Money.** The 2040 ties cost about $48-68 billion in all. The first tranche alone has $25B in grants, $100B in loans and $20B in capacity contracts (`CLI-10G.01`), so the plan needs no new money for ties. Lines inside regions are larger, and mostly paid by the region's customers. The Midwest's current set is now estimated at $27.2 billion, up from $21.9 billion [SRC-4626].

**Who builds.** Private and regional builders first. If none files within a year, the standby builder steps in under `CLI-10.03`: WAPA for the Plains and Southwest, Bonneville for the Northwest, TVA and the new eastern corporation for the East.

## 4. Region by region

Shares are clean power as a share of the region's own generation: 2035 from the check with ties, 2040 with the larger set. GW are totals including what stands today. The check places wind and solar where they are cheapest, so it understates what New York, New England and the Northwest will build under their own laws. Treat the figures as guides, not quotas.

| Region | Clean, 2035 → 2040 | Solar, 2035 | Wind, 2035 | Storage, 2035 | First job |
| --- | --- | --- | --- | --- | --- |
| California | 85 → 95% | 80 | 14 | 31 | Trade midday solar across the West |
| Northwest (WA, OR) | 79 → 86% | 3+ | 8+ | 2+ | Firm winter supply, one western market |
| Mountain and Basin | 85 → 93% | 52 | 34 | 29 | Open wind and geothermal land |
| Southwest (AZ, NM) | 85 → 92% | 65 | 5 | 47 | Storage at every solar site |
| Texas (ERCOT) | 72 → 88% | 170 | 43 | 129 | Ties, winter hardening, flexible data centers |
| Plains (SPP) | 87 → 95% | 30 | 80 | 31 | 765 kV out of the wind belt |
| Midwest (MISO) | 77 → 91% | 125 | 85 | 82 | Finish the 765 kV grid; replace coal in place |
| Mid-Atlantic (PJM) | 57 → 78% | 98 | 29 | 26 | Close the 16 GW gap without locking in gas |
| New York | 67 → 93% | 4+ | 5+ | 2+ | Firm power for New York City by 2032 |
| New England | 54 → 95% | 4+ | 8+ | 3+ | Winter energy: Maine and offshore wind |
| Carolinas | 83 → 92% | 55 | 0-1 | 33 | Solar with storage; nuclear uprates |
| Southeast (GA, AL, MS) | 65 → 87% | 60 | 0 | 41 | Real regional planning; fewer new gas plants |
| Tennessee Valley | 75 → 87% | 17 | 0 | 4 | Change TVA's gas plan |
| Florida | 48 → 91% | 57 | 0 | 21 | Solar and storage well above today's plans |

### The West

**California.** Clean already most hours; evenings and dry years are the problem. Build storage that lasts longer than four hours, use the Salton Sea and northern geothermal fields, and send midday solar east. The state's utilities may join the new independent western market body (ROWE) from January 2028 [SRC-4632].

**Northwest.** Hydro is flat and winter peaks are growing; NERC rates it high risk from 2029 [SRC-4415]. Add wind from Montana and Wyoming, storage, heat pump efficiency and demand response. Use Bonneville's added $10B borrowing (`CLI-10.02`) on its own grid first. Bonneville proposed joining Markets+ in 2028 [SRC-4633] and is said to be reconsidering [SRC-4634]. **Design choice: one market for the whole West,** or at least rules that remove the friction between two. DOE can direct Bonneville and WAPA toward it.

**Mountain and Basin.** The West's supplier, with Wyoming and Montana wind and Nevada geothermal. BAAJA speeds public-land rights-of-way and geothermal. Finish Gateway West, TransWest, SWIP-North, Greenlink and Cross-Tie. WAPA's $10B borrowing backs lines no utility will.

**Southwest.** The best solar in the country, and the SunZia line (3 GW) has run since mid-2026 [SRC-4639]. Pair nearly all new solar with storage. This region becomes Texas's western tie. Tribal nations should be offered ownership in lines and plants that cross their land.

### The center

**Texas.** The most solar and storage of any region, and the place where isolation costs most. Without ties, the check needs about 41 GW of new gas to ride out another February 2021; with them, about 4 GW. NERC found Texas still short in a repeat even after 14 GW of ties [SRC-4623], so ties go with winterized gas supply, storage and data centers that can turn down. Texas now makes large loads pay transmission charges on at least 85% of contracted peak for 15 years [SRC-4627]. Federal money comes with one condition: the ties run both ways, and ERCOT keeps its independence.

**Plains.** The wind belt. Its 765 kV lines are being bid now (SPP bid list, December 11, 2026) [SRC-4648]. Extend them south to Texas and east to the Midwest. Rural co-ops get USDA financing and help upgrading existing lines.

**Midwest.** NERC's first high-risk year is 2028 [SRC-4415]. The 3,631-mile 765 kV program survived a five-state challenge at FERC on December 17 and is due 2032-34 [SRC-4626]. Reuse coal plants' grid connections for storage, wind and solar, so towns keep a plant and a tax base; the worker guarantee (`CLI-11`) covers the rest. After 2035 the region exports east.

### The East

**Mid-Atlantic (PJM).** The hardest region: one-fifth of the country's demand, the most data centers, the least room. In order:
1. *By 2029:* PJM's emergency purchase, now waiting on FERC until February 28, 2027 [SRC-4625], should count storage, demand response, nuclear uprates and surplus grid connections equally with gas. New data centers bring new supply or accept being turned down first.
2. *2029-33:* upgrade conductors, connect the backlog, and add storage at retiring plants.
3. *2033-40:* 12-20 GW from the Midwest, more offshore wind, and about 8 GW of clean firm power by 2035 and 13 GW by 2040 (nuclear restarts and new units, gas with carbon capture, geothermal where possible).

Any new gas plant should be carbon-capture ready and priced to run less each year.

**New York.** The city is short from 2032, by up to 1,850 MW for 15 hours at a time by 2036; four-hour batteries alone can't fill that [SRC-4635]. The Champlain Hudson line (1,250 MW) opened in May but isn't counted on in winter. Build Sunrise and Empire 1, open the upstate bottleneck, add 2-5 GW from PJM, and develop upstate nuclear for firm supply.

**New England.** Winter fuel is the risk, not summer peak. Maine approved contracts on December 22 for 600 MW of northern wind, running 2033-34, on a new 1,200 MW line [SRC-4636]. Massachusetts has again delayed 1.9 GW of offshore wind contracts, to January 2027 [SRC-4637]. From 2029, reopen those with federal permits settled, and add Québec and Maritimes ties and heat pump efficiency.

**Carolinas.** Large nuclear fleet and good solar. North Carolina just approved about 3.8 GW of new gas for 2030-33 [SRC-4641]. The standard and restored credits should shift the later units to solar, storage and nuclear uprates.

**Southeast.** The planning gap. Regional planning here largely adds up each utility's own plan, a pending complaint says [SRC-4629, a party's claim]. No RTO means no BAAJA interconnection reform. Southern has 10 GW of large load contracted and says "there's a lot of gas in the plan" [SRC-4631]. The design: an independent regional planner with one queue (ask 2), without forcing an RTO.

**Tennessee Valley.** The one utility the federal government owns. Its August plan adds 7-26 GW of gas by 2040 and keeps coal running [SRC-4630]. From 2029 a new board majority, as seats open, should redo that plan to meet the standard, using the $60B bond limit (`CLI-10.02`) for storage, nuclear, solar and lines to its neighbors.

**Florida.** Almost an island: gas-heavy, hurricane-exposed and thinly tied. Florida Power & Light plans 20 GW of solar and 8 GW of storage by 2035, with gas still about 57% [SRC-4638]. The check builds 57 GW of solar and 21 GW of storage statewide (that utility serves roughly half the state). Add a second path to Georgia, and rooftop solar with batteries at shelters, clinics and water plants.

### Outside the lower 48

- **Puerto Rico.** Rooftop solar is already a fifth of capacity, with batteries at 171,000 sites [SRC-4642]. FEMA has paid out only $2.7B of $11.1B, and DOE cut or moved about $715M of solar aid [SRC-4643]. On day one: release obligated money, restore low-income solar, and run home batteries as one power plant.
- **Alaska.** The Railbelt faces a Cook Inlet gas shortage [SRC-4647]. Expand Bradley Lake hydro, add a second link between its regions, wind and heat pumps. Diesel villages get wind, solar and batteries through USDA and the Denali Commission.
- **Hawaii.** Each island stands alone, so solar, longer storage and geothermal where communities agree.
- **Guam, the Virgin Islands, American Samoa and the Northern Marianas.** Solar with storage in place of oil, through Interior and FEMA rebuilding money. *Not researched here; a first sketch.*

## 5. Beyond power plants

- **Buildings.** Heat pumps and weatherization go first where winter peaks bind: the Northwest, New England, the Southeast and Tennessee Valley, which rely on electric resistance heat. That is the cheapest new winter capacity there (`CLI-5W`, `CLI-4H`). *The regional order is a judgment; the check doesn't model buildings.*
- **Flexible demand.** Cars, water heaters and batteries can sell into RTO markets under BAAJA [§2108]. The Southeast and West need the same right by statute.
- **Industry.** Contracts for difference (`CLI-9`) favor Gulf Coast, Midwest and Plains sites near clean power.
- **Rights, workers and communities.** Early tribal consultation, real alternatives for landowners, local benefits and the whole worker guarantee in R1.

## 6. Schedule

| When | Do |
| --- | --- |
| **2027-28** (preparation; needs others to act) | Comment on FERC's planning and data center rules. Press for pooled transformer orders and line-worker training. Urge states to join joint plans before the December 2028 filings |
| **January 20, 2029** (executive) | End unneeded emergency orders; release obligated money; name FERC and TVA nominees as seats open; direct Bonneville and WAPA toward shared western planning; publish the list of priority lines |
| **February 2029** (R1) | Restore wind, solar and storage credits; bill credit and protection; worker guarantee; methane fee |
| **2029-30** (clean power and climate act) | The standard; transfer minimums; interconnection reform for non-RTO regions; fixes to the permit damages; the standby builder |
| **October 2029 - summer 2030** (R2, R3) | First grid tranche; then the second tranche and public builders' borrowing |
| **2030-31** | First joint interregional plans; year-long listing clock starts for the standby builder |
| **2032-35** | Southern Spirit, Grain Belt, Midwest and Plains 765 kV, Maine line; 70-140 GW a year of wind and solar; coal power ends |
| **2035-42** | Texas border ties, Midwest-PJM-New York, new nuclear and geothermal; the last tenth |

## 7. Asks for Espen

1. **Weight the 35 GW minimum toward where it pays?** Recommended: yes. Keep NERC's total and storm list, but put about 20 GW on Texas's borders and let FERC raise Midwest-PJM to 12-20 GW by 2040. The alternative, NERC's list exactly, is simpler, backed by a neutral study and about as good through 2035 (9 GW of new gas against 10, for about $1 billion more a year). It already puts 15 GW on Texas's borders. Its weakness is after 2035: only 1 GW from the Midwest into PJM.
2. **Extend BAAJA's one-queue, fixed-fee interconnection to the Southeast and non-RTO West?** Recommended: yes, through an independent planner, without requiring an RTO. It is the largest gap in the law. Utilities there will oppose it.
3. **Offer Texas a deal instead of a mandate?** Recommended: yes. Ties are financed only if they run both ways, and the act says a tie doesn't bring ERCOT under FERC. If Texas refuses, the money goes to stage C.
4. **Narrow the large-load rule (`CLI-6A.03`)?** Recommended: keep the 20 MW rule for non-computing loads, and for data centers add only what BAAJA lacks: new clean supply, or agreeing to be turned down first.
5. **Rewrite `CLI-3A.03` to fit the signed law?** Recommended: yes. Keep the cap on damages, extend it to §1402 (up to 100% of construction cost, uncapped, and open to fossil projects after 2029 too), and state plainly that the clean standard and planned retirements aren't interference. `CLI-3A.04` can be retired, since the law passed.

## 8. How sure this is

- **The check is a sketch.** 14 regions, 13 weeks of 2025 in 3-hour steps, plus replays of the February 2021, September 2022 and December 2022 events. No limits inside a region, no reserve for equipment failure beyond average outages, and no 2050 climate. It priced unserved power very high, so every case kept the lights on in those weeks; that shows what it takes, not a guarantee. With the 2035 set of plants and ties fixed, it also served all load in 25 other weeks of 2025.
- **Many inputs are working choices,** labeled in `regional_check.py`: siting limits by region, line costs ($3,000 per MW-mile), storm outage rates and Texas's growth (60% of NERC's). Texas's result depends heavily on the storm rates.
- **High demand breaks the 2035 goal.** If data centers grow as fast as the national model's high case, the check gets 66% clean in 2035, not 71-72%. Rules that make data centers bring clean supply matter as much as any line.
- **Without Texas's agreement,** the 2040 design still works: 36 GW of ties, 88.3% clean instead of 88.6%, about $3 billion a year more, and Texas builds its own new gas for storms.
- **A question for the energy model.** Left free to choose, the check builds about 105-120 GW of storage by 2035, not the national model's 482. Requiring the full amount adds about 2 points of clean power and about $33 billion a year. Coarse hours and few weeks understate storage, so this isn't a finding against the plan, but MOD-energy's storage should be tested before any storage money is enlarged.
- **Bills by region are unknown.** MOD-energy has one national price, so this design makes no regional bill claim.
- **Sources.** Many were read as search extracts, noted in `library/catalog.csv`. BAAJA was read in its enrolled text. The Hawaii and territories lines rest on general knowledge and need sources. No entries were added to `evidence.json`; that comes with a decision to take this into the dossier.
