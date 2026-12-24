# Electric bills by region, and a cleaner Mid-Atlantic

Role: two follow-ups to `README.md`: what the plan does to home electric bills in each region, and what more clean supply would do in the Mid-Atlantic. Scripts: `regional_check.py` (cases ending in `_fix`) and `regional_bills.py`. Status: a design aid, not a project model of record. It books nothing and changes no policy.

## In brief

- **A typical home's electric bill is about $14 a month higher in 2035 than under current law, and about $11 higher in 2040.** That is before the carbon dividend, about $34 a month for each adult in 2035.
- **The rise is uneven.** Florida, the Southeast and the Mid-Atlantic pay most. The Mountain states and California see almost no change.
- **In 2035 the main reason is gas; by 2040 it is building.** Florida, the Mid-Atlantic, New York and New England still burn a lot of gas in 2035 and pay the carbon price and the clean standard on it. By 2040 most of the rise is the cost of new plants and batteries, highest in Florida. Homes in the South also use about twice as much power as homes in New York or New England, so the same rise per kWh costs them more.
- **The dividend is the same everywhere,** so it covers less of the rise in Florida than in Colorado. A home with two adults still gets more than its electric bill rises in every region. The dividend also has to cover higher prices for gasoline, heating and goods, which this page doesn't count by region.
- **In the Mid-Atlantic, firm clean power does the most.** Adding 25 GW of solar room, 5 GW of offshore wind and 5 GW of firm clean power takes it from 55% clean to 61% in 2035. More lines to the Midwest alone do nothing for it by then.

## 1. Bills

Change in the monthly bill of an average home, plan against current law, 2025 dollars, before the dividend. Both sides include BAAJA. Home use stays at its 2024 level.

| Region | Bill in 2024 | 2035 | 2040 |
| --- | ---: | ---: | ---: |
| Florida | $156 | +$27 to +$35 | +$28 to +$40 |
| Southeast | $158 | +$22 to +$26 | +$18 to +$21 |
| Mid-Atlantic | $143 | +$18 to +$23 | +$17 to +$23 |
| Tennessee Valley | $143 | +$16 to +$17 | +$15 to +$17 |
| Texas | $164 | +$13 to +$15 | +$1 to +$7 |
| Carolinas | $146 | +$12 to +$14 | +$13 to +$14 |
| Midwest and mid-South | $121 | +$12 | +$5 to +$7 |
| New England | $166 | +$11 to +$12 | +$9 to +$11 |
| New York | $140 | +$10 to +$12 | +$8 |
| Southwest | $145 | +$9 to +$12 | +$4 to +$7 |
| Northwest | $117 | +$8 to +$11 | +$7 to +$9 |
| Plains | $124 | +$3 to +$8 | $0 to +$6 |
| California | $161 | −$1 to +$3 | +$1 to +$3 |
| Mountain | $109 | −$4 to +$3 | −$5 to +$1 |
| **All** | **$142** | **+$13 to +$14** | **+$11** |

The two ends are two ways of fitting the regions to the national figure (part 3), not a full range of what could happen.

**What it suggests.** The plan already has a winter bill credit and bill protection (`CLI-5H`, `CLI-5L`). If Espen wants more help where bills rise most, two routes fit: efficiency and heat pumps first in the South, where homes use the most power, and a larger bill credit there. A dividend that varies by region would be simpler to write but would pay people to live where power is dirtier. None of these is proposed here, and none has been costed.

## 2. The Mid-Atlantic

This is the region with the most new data center load, and it is only 55% clean in 2035 with the plan's lines. Each case adds supply there on top of the plan's national totals.

| Case | Mid-Atlantic clean share | Its gas power, TWh | Its new gas plants, GW | Nation, clean share |
| --- | ---: | ---: | ---: | ---: |
| 2035, the plan's first lines | 55.4% | 505 | 17.0 | 71.5% |
| Room for 25 GW more solar | 56.2% | 497 | 16.8 | 72.2% |
| 5 GW more offshore wind | 57.0% | 488 | 14.6 | 71.8% |
| 5 GW more firm clean power | 58.1% | 475 | 12.5 | 72.1% |
| All three | 60.5% | 448 | 9.6 | 73.2% |
| 8 GW of new lines to the Midwest by 2035, not 2.5 | 54.8% | 507 | 16.9 | 71.5% |
| **2040, the plan's 35 GW of lines** | 76.2% | 273 | 0 | 88.4% |
| 2040, twice all three | 84.3% | 197 | 0 | 90.5% |

- **Firm power is worth the most per GW,** because it runs in every hour, including winter nights. It means restarts and upgrades at nuclear plants, then new reactors and geothermal. Five GW beyond the 8 GW the check already allows there by 2035 is a stretch.
- **Solar mostly goes elsewhere.** Given 25 GW more, the check builds only about 6 GW of it in the Mid-Atlantic, because other regions are sunnier.
- **Offshore wind helps** but depends on federal permits and on a supply chain that has shrunk.
- **Lines come later.** By 2035 the Midwest has little spare clean power to send. By 2040 the lines bring in 223 TWh a year, which is why they belong in the second half of the 2030s.
- **The rest is load.** `CLI-6A.03` already makes large data centers bring new clean supply or be turned down first. That rule is the plan's main tool here.

## 3. How sure this is

- **It is an estimate of differences, not a forecast of bills.** The order of the regions is firmer than the dollars.
- **The regional check runs high.** On its own it gives a rise of 2.8 cents a kWh in 2035 and 2.3 in 2040. The national model gives 1.5 and 1.2. Part of the 2035 gap is that the check charges the standard's $40 on all gas power, not only on the shortfall. Each region is moved by the same amount, or scaled, to match the national figure. Those are the two ends in the table.
- **Coal under current law is close to the national model's.** Both have 91 GW of plants in 2035 and 58 in 2040. The check runs them for 406 and 256 TWh a year; the national model, for 355 and 205.
- **Closing coal plants counts as a saving:** the upkeep of the coal plants that current law keeps open, at $50 a kW a year (a working choice). Without it, no region's bill moves by more than about $1 a month.
- **It leaves out** lines and wires inside a region, lines between regions, state programs, and how each utility sets rates. Regulated and market regions pass costs on differently.
- **Whole states stand in for grid regions.** Ohio counts as Mid-Atlantic, and Arkansas and Louisiana as Midwest.
- **New Mid-Atlantic supply is tested, not priced against alternatives.** The amounts are working choices.
- **Source for 2024 bills and use:** EIA, *2024 Average Monthly Bill: Residential*, table 5A (Form EIA-861) [SRC-6624].
