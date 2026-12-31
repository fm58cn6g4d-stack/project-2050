# Electric bills by region, and a cleaner Mid-Atlantic

Role: two follow-ups to `README.md`: what the plan does to home electric bills in each region, and what more clean supply would do in the Mid-Atlantic. Scripts: `regional_check.py` (cases ending in `_fix`) and `regional_bills.py`. Status: a design aid, not a project model of record. It books nothing and changes no policy.

## In brief

- **A typical home's electric bill is about $10 a month higher in 2035 than under current law, and about $8 higher in 2040.** That is before the carbon dividend, about $35 a month for each adult in 2035.
- **The rise is uneven.** Florida, the Southeast and the Mid-Atlantic pay most. The Mountain states, California and the Plains see little change, and by 2040 Texas doesn't either.
- **In 2035 the main reason is gas; by 2040 it is building.** Florida, the Mid-Atlantic and the Southeast still burn a lot of gas in 2035 and pay the carbon price and the clean standard on it. By 2040 most of the rise is the cost of new plants and batteries, highest in Florida. Homes in the South also use about twice as much power as homes in New York or New England, so the same rise per kWh costs them more.
- **The dividend is the same everywhere,** so it covers less of the rise in Florida than in Colorado. A home with two adults still gets more than its electric bill rises in every region. The dividend also has to cover higher prices for gasoline, heating and goods, which this page doesn't count by region.
- **In the Mid-Atlantic, firm clean power does the most.** Adding 25 GW of solar room, 5 GW of offshore wind and 5 GW of firm clean power takes it from 58% clean to 63% in 2035. More lines to the Midwest alone do nothing for it by then.

*Redone December 30, 2026 on the plan as booked (`MOD-energy` 0.8.0). The first version, on 0.4.0, had $12 and $10. Florida's top figure is about the same in 2035 and $3 lower in 2040; the Mid-Atlantic's is up to $4 lower in 2040.*

## 1. Bills

Change in the monthly bill of an average home, plan against current law, 2025 dollars, before the dividend. Both sides include BAAJA, and the clean standard is charged on sales. Home use stays at its 2024 level.

| Region | Bill in 2024 | 2035 | 2040 |
| --- | ---: | ---: | ---: |
| Florida | $156 | +$22 to +$34 | +$19 to +$36 |
| Southeast | $158 | +$17 to +$23 | +$14 to +$22 |
| Mid-Atlantic | $143 | +$15 to +$21 | +$11 to +$18 |
| Tennessee Valley | $143 | +$15 to +$16 | +$10 to +$13 |
| Carolinas | $146 | +$11 | +$10 to +$13 |
| New England | $166 | +$8 to +$9 | +$5 to +$6 |
| Midwest and mid-South | $121 | +$9 | +$4 to +$5 |
| New York | $140 | +$7 to +$8 | +$5 to +$6 |
| Northwest | $117 | +$6 to +$9 | +$2 to +$5 |
| Texas | $164 | +$4 to +$9 | −$9 to +$2 |
| Southwest | $145 | +$3 to +$8 | −$3 to +$4 |
| Plains | $124 | −$1 to +$6 | +$1 to +$5 |
| California | $161 | −$2 to +$2 | −$4 to +$1 |
| Mountain | $109 | −$8 to +$1 | −$6 to +$1 |
| **All** | **$142** | **+$10 to +$11** | **+$7 to +$8** |

The two ends are two ways of fitting the regions to the national figure (part 3), not a full range of what could happen.

**What it suggests.** The plan already has a winter bill credit and bill protection (`CLI-5H`, `CLI-5L`). If Espen wants more help where bills rise most, two routes fit: efficiency and heat pumps first in the South, where homes use the most power, and a larger bill credit there. A dividend that varies by region would be simpler to write but would pay people to live where power is dirtier. None of these is proposed here, and none has been costed.

## 2. The Mid-Atlantic

This is the region with the most new data center load, and it is only 58% clean in 2035 with the plan's lines. Each case adds supply there on top of the plan's national totals.

| Case | Mid-Atlantic clean share | Its gas power, TWh | Its new gas plants, GW | Nation, clean share |
| --- | ---: | ---: | ---: | ---: |
| 2035, the plan's first lines | 58.4% | 458 | 2.9 | 71.5% |
| Room for 25 GW more solar | 59.9% | 440 | 0.9 | 72.3% |
| 5 GW more offshore wind | 60.0% | 441 | 0.7 | 71.9% |
| 5 GW more firm clean power | 60.9% | 432 | 0 | 72.2% |
| All three | 62.9% | 413 | 0 | 73.3% |
| 8 GW of new lines to the Midwest by 2035, not 2.5 | 58.2% | 452 | 2.0 | 71.6% |
| **2040, the plan's 35 GW of lines** | 80.4% | 246 | 0 | 88.0% |
| 2040, twice all three | 85.5% | 185 | 0 | 90.3% |

- **Firm power is worth the most per GW,** because it runs in every hour, including winter nights. It means restarts and upgrades at nuclear plants, then new reactors and geothermal. Five GW beyond the 10 GW the check already builds there by 2035 is a stretch.
- **Solar mostly goes elsewhere.** Given 25 GW more, the check builds only about 9 GW of it in the Mid-Atlantic, because other regions are sunnier.
- **Offshore wind helps** but depends on federal permits and on a supply chain that has shrunk.
- **Lines come later.** By 2035 the Midwest has little spare clean power to send. By 2040 the region brings in 118 TWh a year from its neighbors, against 74 in 2035, which is why they belong in the second half of the 2030s.
- **The rest is load.** `CLI-6A.03` already makes large data centers bring new clean supply or be turned down first. That rule is the plan's main tool here.

## 3. How sure this is

- **It is an estimate of differences, not a forecast of bills.** The order of the regions is firmer than the dollars.
- **The regional check runs high.** On its own it gives a rise of 2.6 cents a kWh in 2035 and 2.0 in 2040. The national model (`MOD-energy` 0.8.0) gives 1.15 and 0.8. Part of the 2035 gap is that the check charges the standard's $40 on all gas power, not only on the shortfall. Each region is moved by the same amount, or scaled, to match the national figure. Those are the two ends in the table.
- **Coal under current law is close to the national model's.** Both have 118 GW of plants in 2035 and 103 in 2040. The check runs them for 477 and 429 TWh a year; the national model, for 448 and 357.
- **Closing coal plants counts as a saving:** the upkeep of the coal plants that current law keeps open and the plan closes (19 GW in 2035, 103 in 2040), at $50 a kW a year (a working choice). Without it, no region's bill moves by more than about $1 a month.
- **Coal plants switched to gas count at what they cost:** about $73 a kW a year for the switch and upkeep, from the national model, for the 23 GW more that switch under the plan by 2035 and 25 by 2040. *Added December 31, 2026, after an automated review found it missing; three figures in the table moved by $1.*
- **It leaves out** lines and wires inside a region, lines between regions, state programs, and how each utility sets rates. Regulated and market regions pass costs on differently.
- **Whole states stand in for grid regions.** Ohio counts as Mid-Atlantic, and Arkansas and Louisiana as Midwest.
- **New Mid-Atlantic supply is tested, not priced against alternatives.** The amounts are working choices.
- **Source for 2024 bills and use:** EIA, *2024 Average Monthly Bill: Residential*, table 5A (Form EIA-861) [SRC-6624].
