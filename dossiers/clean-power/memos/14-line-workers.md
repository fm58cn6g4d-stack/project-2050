# Memo 14: Training enough line workers for the 2035 goal

Role: decision memo for Espen, who decided on December 29, 2026 to "keep the wind and solar goals and work on closing the gap" (`DEC-2026-12-04-47`, kept in `DEC-2026-12-29-03`). It follows memos 12 and 13 and rests on the rebooking they led to (#824, `MOD-energy` 0.7.0, `DEC-2026-12-29-07`). Status: **decided: 1 B, 2 yes, 3 yes** (`DEC-2026-12-29-08`, `-09`, `-10`; Espen, December 29: "yes to all"). It books nothing; the rebooking is a later tier-3 PR. Arithmetic: `../regional/line_worker_check.py`.

**Decision line.** Three choices:

1. **The goal.** Recommended: **B, raise the line-worker goal from about 45,000 to about 70,000 above the current trend by 2036.** Training costs about $0.8 billion more, once.
2. **The model.** Recommended: **yes, make the energy model count line workers,** at whatever goal you choose in 1.
3. **Building crews.** Recommended: **yes, pay for the first year of energy and construction apprenticeships in 2029, not 2030.** You already set early training as a goal, but the budget has no money for it before 2030. It costs about $0.4 billion, once. *(Corrected after your answer: about $1.0 billion; see choice 3.)*

If you say yes to all three, the plan connects 74, 111 and 134 GW of wind and solar in 2030, 2033 and 2035, against goals of 70, 110 and 140. FY2056 debt rises about 0.07 point.

## The problem

New wind and solar need new power lines, and power lines need line workers. There are about 132,000 today. The energy model checks for building crews, equipment and sites, but it assumes there are always enough line workers. The delivery model checks them, and finds too few.

How short depends on who builds the lines that today's law already brings, from the 2026 permitting law and data centers:
- **If those lines find their own workers,** the plan needs about 45,000 more than trend by 2036. Your current goal covers that.
- **If they need the same workers,** the need is about 68,000. We think this is closer to the truth, because there is one trade and the trend figure leaves little room for that much new work (judgment). *(Clarified December 29, after the decision: 68,000 is the delivery model's count of the workers the grid work takes in 2036 (`models/tools/delivery/results.json`, `demand_world`, reading B, central). It is not enough to keep the 138 GW booked for 2035: in the table below, about 70,000 by 2036 gives 134 GW in 2035, 4 below the booked figure and 6 below the goal, and keeping 138 takes about 86,000.)*

| Line workers above trend by 2036, if today's law's lines need them too | GW in 2030 | 2033 | 2035 | Clean power in 2035 |
| --- | ---: | ---: | ---: | ---: |
| **Goal for wind and solar** | **70** | **110** | **140** | 70%, aiming for 75% |
| 32,000 | 71 | 86 | 96 | 68.7% |
| **46,000: the current goal, met** | 71 | 96 | 111 | 70.7% |
| 58,000 | 71 | 104 | 123 | 72.0% |
| **69,000: option B** | 71 | 108 | 134 | 72.9% |
| 86,000 | 71 | 108 | 138 | 72.7% |

If today's law's lines find their own workers, the current goal gives 138 GW in 2035.

## Choice 1: how many line workers

**A. Keep about 45,000.** Nothing new to pay.
- *What it gives up:* about 23 GW of building in 2035 and 2 points of clean power, if both sets of lines need the same workers. About 500 million more tons of greenhouse gas over 2030-50.

**B. Raise it to about 70,000 by 2036, still starting in 2029 (recommended).**
- *Cost:* about $0.8 billion more for training, at the $18,800 per apprentice already budgeted ($1.55 billion over FY2029-35 for the current goal). FY2056 debt moves by about 0.0 point. The added building also earns credits: about $55 billion more over FY2030-39 than under A if workers are short, which is about 0.13 point.
- *Is it possible?* It takes growth of about 6% a year from 2029 to 2036. Power and communication line contractors added jobs at 5.0% a year in 2016-21, and 5.0% again in 2025 [1], with no national training program. So this is a little faster than the record, kept up for longer. Line work takes three to five years to learn, and experienced workers have to supervise, so the limit is places and trainers more than money.
- *What it gives up:* these workers may be needed less after about 2040, when building slows.

**C. Use fewer line workers per mile.** Rewiring existing lines with better wire usually costs less than half as much as a new line for the same added capacity [2]. If the grid work took a third fewer line workers, the current goal would connect 135 GW in 2035, about the same as B. We found no source for the labor it saves, so this is a test, not a finding. The plan already puts rewiring first (memo 9). It can add to B, but shouldn't replace it yet.

## Choice 2: the model

**Yes (recommended).** The energy model limits power lines to what the trained workers can build, counting today's law's lines too. The limit follows your training goal, not the trade's past growth.
- *Cost to the budget:* with B, FY2056 debt about +0.03 point against #824. With A, about −0.10, because less gets built and fewer credits are paid.
- *Why:* you asked for the budget to use the assumptions we're most confident in. The 138 GW in #824 holds only if line workers don't run short.

**No.** Keep the limit as a warning beside the booked figures, as #824 does.

## Choice 3: building crews a year earlier

The energy model assumes the building workforce grows 10% a year until 2029, and 15% once the plan's training starts in 2030. `CLI-14.03` says training starts before then, but apprenticeship money (`LAB-8`) begins in FY2030.

**Yes (recommended).** Pay for a first intake of energy and construction apprentices in FY2029, alongside the line-worker money already booked for that year.
- *Cost:* about $0.4 billion, once: half of the $0.9 billion booked for FY2030, the half being our guess at these trades' share. *(Correction, December 29, after the decision: this counted only the first of three payments per apprentice. The same apprentices are paid for again in FY2030 and at completion in FY2032, so the full cost is about $1.0 billion: $0.4 billion in FY2029, $0.3 billion in FY2030 and $0.2 billion in FY2032. FY2056 debt moves by less than 0.01 point more. The booking uses the full cost.)* More building also means about $15 billion more in credits over FY2030-39, about 0.06 point of FY2056 debt.
- *What it buys:* 74 GW in 2030 instead of 71, and 112 in 2033 instead of 108. If everything is slow, it adds 2 to 4 GW a year.
- *Doubt:* new apprentices take time to become useful. The model counts them from the first year, so the 2030 gain is the upper end.

**No.** Start in FY2030 as booked.

## Limits

- **How many line workers a given amount of grid work needs is a judgment:** 30% of the labor in power-line building, range 20% to 40%.
- **The training money may not be enough.** It assumes about 5 apprenticeships started for every 3 workers added. Nobody has shown that federal grants can grow this trade so fast.
- **The grid simulator can't check this.** It counts only the largest lines and has no limit on line workers. Its session calls this check the better evidence for 2035. *(December 30: it now has a limit on line workers; see the note below.)*
- **Trade between states isn't counted,** nor are crews from Canada or from utilities' local lines.
- **These are not full budget runs.** They apply the change in the energy model to the booked case.

## Added December 30, 2026: the grid simulator's answer, and the number behind the difference

*A note after the decision. It changes nothing decided or booked.*

The grid simulator now limits building to the line workers available (its session's runs of December 30, not yet in the repository). Both models say the plan needs far more line workers than the trend, and that a slow start in training costs building. They disagree on when the 70,000 goal matters.

| GW of wind and solar, 2030 / 2033 / 2035 | Grid simulator, middle case | Energy model, as booked (`MOD-energy` 0.8.0) |
| --- | ---: | ---: |
| Goal of about 70,000 met | 80 / 126 / 117 | 74 / 112 / 135 |
| Goal of about 45,000 met | 63 / 123 / 118 | 74 / 95 / 110 |
| No limit on line workers | 81 / 130 / 122 | 74 / 112 / 138 |

- **In the simulator the larger goal matters in 2030:** 17 GW more that year, and almost nothing by 2035, when connection studies and wind turbine factories hold building back instead.
- **In the energy model it matters from 2033:** 25 GW more in 2035.
- **The likely cause is one number: how much transmission work a new GW needs.** The energy model uses about $1.15 billion a year for each GW added beyond the first 24 (26 GW for each 1% of grid growth, from Princeton's REPEAT project and DOE's Needs Study). The simulator uses about $0.32 billion, its own estimate, close to the 2014-2024 record.
- **The test** (`../regional/grid_work_check.py`): with the energy model at $0.75 billion, a goal of 45,000 already gives 136 GW in 2035. At $0.60 billion or less, the limit no longer binds in those years with either goal.

**What it means.** The 70,000 goal is still worth having: it helps in both models, at different dates, for about $0.8 billion. But how much of 2035's building depends on it is less certain than this memo said. The next step is to find what the grid work per GW should be, from plans and records of real lines, before the energy model is next booked.

## Sources

Read December 29, 2026. Not in the evidence register yet; they would be added if an option is adopted.

1. Bureau of Labor Statistics, Quarterly Census of Employment and Wages, private power and communication line construction (NAICS 23713), yearly averages: 173,706 jobs in 2016; 221,241 in 2021; 239,681 in 2024; 251,549 in 2025. <https://data.bls.gov/cew/>. It counts every job at these contractors, not only line workers.
2. GridLab and UC Berkeley, *2035 Reconductoring Technical Report*. <https://leg.mt.gov/content/Committees/Interim/2023-2024/Energy-and-Telecommunications/Meetings/July-16-17-2024/GridLab_2035-Reconductoring-Technical-Report.pdf>
