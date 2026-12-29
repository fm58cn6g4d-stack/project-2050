# Memo 12: Closing the wind and solar gap

Role: decision memo for Espen, who decided on December 29, 2026 to "keep the wind and solar goals and work on closing the gap" (`DEC-2026-12-04-47`: about 70 GW a year connected in 2030, 110 in 2033 and 140 from 2035). Status: **decided**: choice 1 yes (`DEC-2026-12-29-04`; the rebooking is a later tier-3 PR) and choice 2 A, not yet (`DEC-2026-12-29-05`); Espen, December 29: "Both memo 12 choices as recommended". It books nothing, and `CLI-14.03` stays as decided. Arithmetic: `../regional/wind_factory_check.py`, on a copy of `MOD-energy` 0.6.0.

**Decision line.** Two choices:

1. **The model.** Recommended: **yes, let turbine factories respond to demand in the energy model the budget uses.** This corrects the model; it changes no policy. The plan then connects 66, 107 and 134 GW, against 63, 96 and 111 as booked. FY2056 debt rises about 0.24 point, to about 102.6% of GDP.
2. **The policy: early federal orders for wind turbine parts.** Recommended: **A, not yet.** The two models disagree on what orders would do. If factories are slow, this energy model says they add 17 GW a year of building by 2035. The grid simulator says they bring more wind but no more building overall, because solar falls by nearly as much. Orders would be placed from 2029, so there is time to find out which is right. If the gain holds, **B** (10 GW a year in 2029 and 2030, sold on at cost) would cost about $2 billion once (range $0 to $6 billion, judgment), plus more in tax credits.

## Why the plan falls short

**It is almost all wind, and almost all turbine supply.** With the plan's credits, price and standard, investors want about 140 to 190 GW a year of wind in 2031-35. Solar gets built nearly as fast as investors want it.

The booked model starts turbine makers at 12 GW a year and lets them grow at a fixed 15% to 20%, however many turbines are wanted. No source supports that fixed pace. In the grid simulator, factories expand when buyers will pay enough for one more turbine to cover the cost of a new plant, and new plants take two years to open.

This memo puts that rule into the energy model, with two brakes:
- **Factories respond no more strongly than they have before.** The rule was fitted to U.S. wind in 2004-2012, and prices under the plan would go well beyond that record. The main case holds the response to the fitted range, which gives at most about 34% growth a year. The 2004-2012 record was 27%.
- **Wind developers have a limit too.** Leases, permits and local agreements take time. This limit comes from what each of 55 areas has built before.

| GW of wind and solar connected in the year | 2030 | 2033 | 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| **Goal** | **70** | **110** | **140** | 70%, aiming for 75% |
| As booked | 63 | 96 | 111 | 69.1% |
| **Factories respond (main case)** | **66** | **107** | **134** | **72.6%** |
| The same, never faster than the 2004-2012 record | 66 | 104 | 128 | 71.6% |
| New factories take 3 years, not 2 | 66 | 98 | 113 | 70.0% |
| Factories shrink to 10 GW a year before 2030 | 63 | 94 | 117 | 69.2% |
| Slow factories on every measure | 66 | 93 | 99 | 67.4% |

So the existing plan comes within 6% of each goal in the main case, but it depends on factories moving fast. **That is the risk to insure against.** Today's signs are poor. U.S. plants can make about 27 GW of nacelles (turbine housings) a year, but only 12 GW of towers and 7 GW of blades; imports make up the rest. No U.S. wind factory was under construction in the third quarter of 2026, and investment in them was down 93% in a year [1].

## Choice 1: the model

**Yes (recommended).** The next version of the energy model uses the factory rule, and the budget is rebooked on it. The change follows your December direction that supply should respond to conditions, not grow at a rate set by judgment.
- *Cost:* no new policy, but the booked debt moves: FY2040 about +0.16 point, FY2056 about +0.24. More wind means about $57 billion more in credits over 2030-39 and about $33 billion less in payments from power companies that miss the standard. If factories are slow, debt is about 0.2 point lower than booked, because less gets built.
- *What it buys:* about 765 million tons less greenhouse gas over 2030-50 than the booked model shows.
- *Current law doesn't change at all,* because investors there want fewer turbines than factories already make.

**No.** Keep the fixed growth, and show the factory rule as a test.

## Choice 2: the policy

| GW connected in 2033 / 2035 | Main case | Factories shrink first | Slow factories |
| --- | ---: | ---: | ---: |
| A. As decided | 107 / 134 | 94 / 117 | 93 / 99 |
| **B. Early turbine orders, 10 GW a year** | **108 / 138** | **108 / 138** | **108 / 116** |
| B at half the size | 108 / 138 | not run | 101 / 106 |
| Bigger factory grants (50% of cost, not 30%) | 107 / 134 | not run | 93 / 99 |
| Opening wind areas early (3 GW a year) | 107 / 138 | not run | 93 / 99 |

**The grid simulator's test of B** (December 29, not yet published):

| Wind + utility solar, GW connected | 2033 | 2035 | of it wind, 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| Growth held near past records | 133 | 122 | 42 | 72.8% |
| The same, with orders | 134 | 120 | 42 | 72.5% |
| Slow supply chains | 104 | 122 | 30 | 69.6% |
| The same, with orders | 106 | 121 | 49 | 70.5% |

In the simulator, wind developers and connection studies limit building in each area, and solar takes up most of what wind can't. In this energy model, solar takes up little of it, so more turbines mean more building. (Memo 13 finds why: the model never moved unmet wind demand to solar.) Both agree that orders help clean power mostly when factories are slow: by about 1 point in 2035 in the simulator and 3.5 points here.

**A. Leave it as decided for now, and settle the disagreement first (recommended).** `CLI-14.03` already orders transformers, switchgear and inverters early, but not turbines.
- *Cost:* none new.
- *What it gives up:* little, if the answer comes before 2029.

**B. Add wind turbine parts to the early orders.** In 2029 and 2030 the Department of Energy signs firm orders for 10 GW a year of turbines, blades and towers first, from plants that add capacity for them. It sells them at cost to projects that are ready to build.
- *Cost:* the orders are worth about $21 billion in all, at about $1,050 a kilowatt. Nearly all of it comes back when the parts are sold. The federal cost is what can't be sold at full price: about $2 billion if a third sold at 30% off, up to about $6 billion if all of them did (judgment). More building also means about $20 billion more in credits over 2030-39 in the main case.
- *What it buys:* insurance against slow factories. In this model, 17 to 21 GW a year more building in 2035; in the simulator, about 19 GW more wind and about 1 point more clean power, but no more building overall.
- *What it gives up:* the government takes the risk of misjudging which turbines developers want.
- *Timing:* with slow factories, starting a year later gives 104 GW in 2033 instead of 108, and slightly more in 2035 (120 instead of 116). Starting early serves the 2033 goal, not the 2035 one.

**C. Guarantees instead of orders.** The government backs manufacturers' bank guarantees, as Europe does: the European Investment Bank set aside €5 billion in guarantees in 2023, meant to help build 32 GW [2].
- *Cost:* smaller, and paid only on defaults.
- *What it gives up:* it helps makers finance orders they already have. It doesn't create the early orders that would get new factories started. Not tested here.

**If something is done, why orders and not bigger grants.** Buyers would already pay far more than a new factory costs. What holds makers back is how long a plant takes and how many orders they can see today. Money for factories changes neither; orders change the second.

**Cost to the goals** (quick estimate, not a model run): $2B once in FY2031 moves FY2056 debt by about 0.0 points. The added credits from more building are extra: about +0.08 point in the main case, about +0.3 if factories are slow.

## What orders won't fix

- **2030 stays 4 to 7 GW short** in every version: too few wind projects are ready to build that soon.
- **Crews and grid equipment.** If workers and transformers are also slow, the plan reaches 74 GW in 2033 and 89 in 2035, with or without turbine orders. The early training and transformer orders already in `CLI-14.03` address that, and they matter most in that case.
- **Factories would be left with too much capacity.** Wind building peaks at about 78 GW in 2037 and falls to about 40 by 2040. Ordering much more than 10 GW a year would make that worse.

## Limits

- **How strongly factories respond is the weakest part.** It rests on one U.S. boom. With no limit on the response, 2035 reaches 138 GW without orders.
- **Each gigawatt ordered is assumed to open one gigawatt of factories.** If makers fill orders from plants they already have, the gain is smaller.
- **Crews and transformers still follow a yearly ceiling set from sources and judgment.** They are the next part to make responsive.
- **The price of scarce turbines isn't in power bills here.** Buyers would pay up to about $1,000 a kilowatt extra in 2031-35, about double. Orders shorten that shortage.
- **Areas are treated as one national pool** in this check. The grid simulator, which handles them one by one, finds developers the main limit by 2034-35. Starting with a third fewer gives 126 GW in 2035.
- **The grid simulator agrees on the total, but not on the mix.** Its session tested its plan run on December 29 with the same limits (not yet published). It connects 142 GW in 2035, but only 41 GW is wind; more solar fills in. This check has 57 GW of wind.
- **Connection studies could be the next limit.** When the simulator also holds solar developers, crews, transformers and connection studies to about their past growth, 2035 falls to 122 GW, mostly because of the studies. Here, the grid's room for new connections stays above what gets built in 2030-35.
- **2030 could be lower.** The simulator connects 56 GW that year, because construction crews run out.
- The line-worker shortage in the 2030s (`DEC-2026-12-05-01`) wasn't rechecked against the higher build.

## Sources

Read December 29, 2026. They are not in the evidence register yet; they would be added if an option is adopted.

1. Rhodium Group, *The State of US Clean Energy Supply Chains in 2026*, October 15, 2026: <https://rhg.com/research/clean-investment-monitor-us-clean-energy-supply-chains-2026/>
2. European Investment Bank, July 31, 2024: <https://www.eib.org/en/press/all/2024-308-eib-and-deutsche-bank-to-boost-europe-s-wind-manufacturers>

Factory figures: `models/tools/grid/data/industries.csv` and `models/tools/grid/tests/test_industry.py` (`MOD-grid` 0.6.0). The response limits and the wind-area figures come from the grid simulator's session, December 29.
