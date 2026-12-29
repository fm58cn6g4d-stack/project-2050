# Memo 13: Let solar fill in for wind in the energy model

Role: decision memo for Espen; follows memo 12, decided December 29 (`DEC-2026-12-29-04`, `-05`). Status: **decided: A** (`DEC-2026-12-29-06`; Espen, December 29: "Sure"; the rebooking is a later tier-3 PR). It books nothing and changes no policy. Arithmetic: `../regional/solar_fills_in_check.py`, on a copy of `MOD-energy` 0.6.0.

**Decision line.** Recommended: **A, make this second fix in the same rebooking as the turbine factory rule.** Together they put the plan at 71, 108 and 138 GW of wind and solar in 2030, 2033 and 2035, against goals of 70, 110 and 140. FY2056 debt rises about 0.23 point, about the same as the factory rule alone (0.24).

## What is wrong

Under the plan, investors want far more wind than turbine makers can supply: about 163 GW in 2030, when 14 can be built. The model passes the unmet demand to gas, carbon capture and nuclear, but never to solar. Real buyers who can't get wind would look at solar too. Memo 12 missed this, and blamed nearly the whole gap on turbines.

In the test copy, wind that is short gets dearer until buyers want no more than can be built. Solar and the other sources then compete for the rest at their own cost.

| GW of wind and solar connected in the year | 2030 | 2033 | 2035 | of it wind, 2035 | Clean power in 2035 | FY2056 debt, points |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Goal** | **70** | **110** | **140** | | 70%, aiming for 75% | |
| As booked | 63 | 96 | 111 | 35 | 69.1% | |
| Factory rule alone (decided) | 66 | 107 | 134 | 57 | 72.6% | +0.24 |
| Solar fills in alone | 63 | 108 | 138 | 31 | 71.4% | +0.14 |
| **Both** | **71** | **108** | **138** | **52** | **72.7%** | **+0.23** |
| Both, slow factories on every measure | 71 | 107 | 123 | 22 | 70.3% | +0.10 |
| Both, a fifth fewer crews and less equipment | 57 | 86 | 114 | 25 | 65.7% | -0.19 |
| Both, a fifth more crews and equipment | 74 | 124 | 138 | 58 | 76.0% | +0.39 |

Under current law nothing changes, because investors there don't want more wind than can be built.

## The choice

**A. Fix it in the same rebooking (recommended).**
- *Cost:* no new policy. FY2040 debt is about +0.16 point and FY2056 about +0.23, almost the same as the rebooking you already approved.
- *What it buys:* a result that depends much less on turbine factories. If they are slow, the plan reaches 123 GW in 2035 instead of 99.

**B. Leave it out, and show it as a test.** The booked model would keep understating solar whenever wind is short.

## What it means for the gap

**Turbines stop being the main limit.**
- **Through 2034 it is trained workers.** The model's yearly ceiling is the smaller of what the workforce and the supply of grid equipment can support. The workforce is the smaller one every year from 2029 to 2040. In the slow case for both, the plan reaches 74 GW in 2033 and 89 in 2035.
- **From 2035 it is grid connections.** A fifth more crews doesn't raise 2035 at all; with 20 GW a year more connections as well, it reaches 158 GW.

**Early turbine orders still look like "not yet,"** as you decided. With this fix, they add nothing to total building in the main case, as the grid simulator found. If factories are slow they still add about 15 GW in 2035 here (123 to 138), and none in the simulator.

**Faster connection studies would help, but only later.** The grid simulator's session tested this on December 29 (not published), with every other supply chain held to about its past growth:

| Growth in connection studies, a year | 2030 | 2033 | 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| 20%, the 2016-2025 average | 56 | 133 | 122 | 72.8% |
| 30% | 56 | 136 | 135 | 73.4% |
| 40% | 56 | 136 | 140 | 73.6% |

Projects take two to five years to open after their study, so faster studies do little before 2034. That simulator gives the permitting law credit for clearing the projects already waiting, but not for any lasting speedup.

## Limits

- **The workforce ceiling now decides most of the result,** and it is set from sources and judgment. It is the next part to make responsive, and what would raise it is the next policy question.
- **When crews are short, the model cuts wind and solar by the same share.** Real builders might favor whichever pays more.
- **Connection studies almost never hold building back in this model,** which may be too hopeful; the simulator finds them a main limit in 2035.
- **2030 could be lower.** The simulator connects 56 GW that year, because construction crews run out.
