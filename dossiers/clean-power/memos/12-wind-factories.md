# Memo 12: Closing the wind and solar gap

Role: decision memo for Espen, who decided on December 29, 2026 to "keep the wind and solar goals and work on closing the gap" (`DEC-2026-12-04-47`: about 70 GW a year connected in 2030, 110 in 2033 and 140 from 2035). Status: **open: two choices**. It books nothing. It would amend `CLI-14.03`. Arithmetic: `../regional/wind_factory_check.py` and `../regional/solar_fills_in_check.py`, on a copy of `MOD-energy` 0.6.0.

**Decision line.** Two choices:

1. **The model.** Recommended: **yes, fix two things in the energy model the budget uses, in one rebooking.** Let solar take up demand that wind can't meet, and let turbine factories respond to demand. These correct the model; they change no policy. The plan then connects 71, 108 and 138 GW, against 63, 96 and 111 as booked. FY2056 debt rises about 0.23 point, to about 102.6% of GDP.
2. **The policy: early federal orders for wind turbine parts.** Recommended: **A, not yet.** With solar filling in, orders add nothing to total building unless factories are slow. They would be placed from 2029, so there is time to see how factories are doing. **B** (10 GW a year in 2029 and 2030, sold on at cost) would cost about $2 billion once (range $0 to $6 billion, judgment), plus more in tax credits.

**The next thing to work on is trained workers.** Once the model is fixed, they are the main limit until 2034.

*Changed later on December 29:* the first version of this memo missed the solar problem. It blamed the whole gap on turbines.

## Why the plan falls short

**Most of the gap is in the model, not the plan.** With the plan's credits, price and standard, investors want about 140 to 190 GW a year of wind in 2031-35, far more than turbine makers can supply. The booked model handles that badly in two ways.

**First, it never lets solar fill in.** When wind falls short, the model passes the unmet demand to gas, carbon capture and nuclear, but not to solar, which is quicker to build. Real buyers who can't get wind would look at solar too. With that fixed and nothing else, the plan connects 108 GW in 2033 and 138 in 2035.

**Second, it fixes how fast turbine factories grow.** It starts turbine makers at 12 GW a year and lets them grow at a fixed 15% to 20%, however many turbines are wanted. No source supports that fixed pace. In the grid simulator, factories expand when buyers will pay enough for one more turbine to cover the cost of a new plant, and new plants take two years to open.

This memo puts that rule into a copy of the energy model, with two brakes:
- **Factories respond no more strongly than they have before.** The rule was fitted to U.S. wind in 2004-2012, and prices under the plan would go well beyond that record. The main case holds the response to the fitted range, which gives at most about 34% growth a year. The 2004-2012 record was 27%.
- **Wind developers have a limit too.** Leases, permits and local agreements take time. This limit comes from what each of 55 areas has built before.

| GW of wind and solar connected in the year | 2030 | 2033 | 2035 | of it wind, 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Goal** | **70** | **110** | **140** | | 70%, aiming for 75% |
| As booked | 63 | 96 | 111 | 35 | 69.1% |
| Solar fills in | 63 | 108 | 138 | 31 | 71.4% |
| Factories respond | 66 | 107 | 134 | 57 | 72.6% |
| **Both (main case)** | **71** | **108** | **138** | **52** | **72.7%** |
| Both, new factories take 3 years, not 2 | 71 | 108 | 138 | 32 | 71.9% |
| Both, slow factories on every measure | 71 | 107 | 123 | 22 | 70.3% |
| Both, a fifth fewer crews and less equipment | 57 | 86 | 114 | 25 | 65.7% |
| Both, a fifth more crews and equipment | 74 | 124 | 138 | 58 | 76.0% |
| Both, the slow case for crews and equipment | 56 | 74 | 89 | 13 | 62.9% |

So the plan comes within 2% of each goal in the main case, and slow turbine factories cost it much less than short crews do.

**What limits building then:**
- **Through 2034: trained workers.** The model's ceiling is the smaller of what the workforce and the supply of grid equipment can support, and the workforce is the smaller one every year from 2029 to 2040.
- **From 2035: grid connections.** A fifth more crews doesn't raise 2035 at all. With 20 GW a year more connections as well, 2035 reaches 158 GW.

**Turbine supply still matters for clean power,** because a gigawatt of wind makes more electricity than a gigawatt of solar. Today's signs are poor. U.S. plants can make about 27 GW of nacelles (turbine housings) a year, but only 12 GW of towers and 7 GW of blades; imports make up the rest. No U.S. wind factory was under construction in the third quarter of 2026, and investment in them was down 93% in a year [1].

## Choice 1: the model

**Yes (recommended).** The next version of the energy model makes both fixes, and the budget is rebooked on it. This follows your December direction that supply should respond to conditions, not grow at a rate set by judgment.
- *Cost:* no new policy, but the booked debt moves: FY2040 about +0.16 point, FY2056 about +0.23. More building means about $62 billion more in credits over 2030-39 and about $33 billion less in payments from power companies that miss the standard. The solar fix alone would be about +0.14 in both years. If crews and equipment are a fifth short, debt is about 0.2 point lower than booked, because less gets built. The booking would also need you to reset the FY2040 debt checkpoint.
- *What it buys:* about 775 million tons less greenhouse gas over 2030-50 than the booked model shows.
- *Current law doesn't change at all,* because investors there want less wind than can be built.

**No.** Keep the booked model, and show both fixes as tests.

## Choice 2: the policy

| This model, with solar filling in | 2033 | 2035 | of it wind, 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| Main case | 108 | 138 | 52 | 72.7% |
| **The same, with orders of 10 GW a year** | 108 | 138 | 63 | 73.8% |
| Slow factories | 107 | 123 | 22 | 70.3% |
| **The same, with orders** | 108 | 138 | 38 | 72.5% |

**The grid simulator's test** (December 29, not yet published):

| Wind + utility solar, GW connected | 2033 | 2035 | of it wind, 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| Growth held near past records | 133 | 122 | 42 | 72.8% |
| The same, with orders | 134 | 120 | 42 | 72.5% |
| Slow supply chains | 104 | 122 | 30 | 69.6% |
| The same, with orders | 106 | 121 | 49 | 70.5% |

**The two models now mostly agree:** orders bring more wind, solar gives way, and total building hardly changes. They still differ if factories are slow. This model then gets 15 GW more in 2035; the simulator gets none, probably because connection studies hold it back there.

**A. Leave it as decided for now (recommended).** `CLI-14.03` already orders transformers, switchgear and inverters early, but not turbines.
- *Cost:* none new.
- *What it gives up:* about 1 point of clean power in 2035 in the main case here, and about 2 points if factories are slow. It can be revisited in 2028, when it will be clearer whether factories are being built.

**B. Add wind turbine parts to the early orders.** In 2029 and 2030 the Department of Energy signs firm orders for 10 GW a year of turbines, blades and towers first, from plants that add capacity for them. It sells them at cost to projects that are ready to build.
- *Cost:* the orders are worth about $21 billion in all, at about $1,050 a kilowatt. Nearly all of it comes back when the parts are sold. The federal cost is what can't be sold at full price: about $2 billion if a third sold at 30% off, up to about $6 billion if all of them did (judgment). More wind also means more in credits.
- *What it buys:* insurance against slow factories, mostly as more wind in place of solar.
- *What it gives up:* the government takes the risk of misjudging which turbines developers want.

**C. Guarantees instead of orders.** The government backs manufacturers' bank guarantees, as Europe does: the European Investment Bank set aside €5 billion in guarantees in 2023, meant to help build 32 GW [2].
- *Cost:* smaller, and paid only on defaults.
- *What it gives up:* it helps makers finance orders they already have. It doesn't create the early orders that would get new factories started. Not tested here.

**If something is done, why orders and not bigger grants.** Raising the factory grants from 30% to 50% of cost changed nothing in the first test. Buyers would already pay far more than a new factory costs. What holds makers back is how long a plant takes and how many orders they can see today. Money for factories changes neither; orders change the second.

**Cost to the goals** (quick estimate, not a model run): $2B once in FY2031 moves FY2056 debt by about 0.0 points. The added credits from more wind are extra: about +0.1 point.

## What orders won't fix

- **Crews and grid equipment.** If workers and transformers are slow, the plan reaches 74 GW in 2033 and 89 in 2035, whatever turbine makers do. The early training and transformer orders already in `CLI-14.03` address that. **What more would help is the next question,** and it matters more than turbines.
- **Grid connections from 2035.** Faster studies and more use of existing lines would help then.
- **Factories would be left with too much capacity.** Wind building peaks at about 71 GW in 2037 and falls to about 44 by 2040. Ordering much more than 10 GW a year would make that worse.

## Limits

- **How strongly factories respond is the weakest part.** It rests on one U.S. boom. With solar filling in, it changes the amount of wind much more than the total.
- **Each gigawatt ordered is assumed to open one gigawatt of factories.** If makers fill orders from plants they already have, the gain is smaller.
- **Crews and transformers still follow a yearly ceiling set from sources and judgment.** They now decide most of the result, so they are the next part to make responsive. When crews are short, the model also cuts wind and solar by the same share; real builders might favor whichever pays more.
- **The price of scarce turbines isn't in power bills here.** Buyers would pay up to about $1,000 a kilowatt extra in 2031-35, about double. Orders shorten that shortage.
- **Areas are treated as one national pool** in this check. The grid simulator, which handles them one by one, finds wind developers a main limit by 2034-35. With no developer limit here, the total doesn't change.
- **The grid simulator agrees on the total, but not on the mix.** Its session tested its plan run on December 29 with the same limits (not yet published). It connects 142 GW in 2035, but only 41 GW is wind. This check has 52.
- **Connection studies could be the next limit.** When the simulator also holds solar developers, crews, transformers and connection studies to about their past growth, 2035 falls to 122 GW, mostly because of the studies. Here, studies almost never hold building back, which may be too hopeful.
- **2030 could be lower.** The simulator connects 56 GW that year, because construction crews run out.
- The line-worker shortage in the 2030s (`DEC-2026-12-05-01`) wasn't rechecked against the higher build.

## Sources

Read December 29, 2026. They are not in the evidence register yet; they would be added if an option is adopted.

1. Rhodium Group, *The State of US Clean Energy Supply Chains in 2026*, October 15, 2026: <https://rhg.com/research/clean-investment-monitor-us-clean-energy-supply-chains-2026/>
2. European Investment Bank, July 31, 2024: <https://www.eib.org/en/press/all/2024-308-eib-and-deutsche-bank-to-boost-europe-s-wind-manufacturers>

Factory figures: `models/tools/grid/data/industries.csv` and `models/tools/grid/tests/test_industry.py` (`MOD-grid` 0.6.0). The response limits and the wind-area figures come from the grid simulator's session, December 29.
