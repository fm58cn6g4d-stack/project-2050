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

The grid simulator now limits building to the line workers available (its session's runs of December 30, corrected December 31; they come with #835). Both models say the plan needs far more line workers than the trend, and that a slow start in training costs building. They disagree on when the 70,000 goal matters.

| GW of wind and solar, 2030 / 2033 / 2035 | Grid simulator, middle case | Energy model, as booked (`MOD-energy` 0.8.0) |
| --- | ---: | ---: |
| Goal of about 70,000 met | 80 / 126 / 117 | 74 / 112 / 135 |
| Goal of about 45,000 met | 63 / 121 / 115 | 74 / 95 / 110 |
| No limit on line workers | 81 / 130 / 122 | 74 / 112 / 138 |

- **In the simulator the larger goal matters in 2030:** 17 GW more that year, and almost nothing by 2035, when connection studies and wind turbine factories hold building back instead.
- **In the energy model it matters from 2033:** 25 GW more in 2035.
- **The likely cause is one input in the energy model: what 1% of grid growth costs.** The model uses $30 billion a year (`line_worker_grid_bn`). That is about what the country spends on all transmission today, replacing old lines included. The cost of added lines alone looks much lower: about $7-8 billion for each 1% in Princeton's Net-Zero America, in 2018 dollars (perhaps $8-10 billion today) [3]. If each 1% costs less, the same line workers can build more of it.

The energy model rerun with only that input changed (`../regional/grid_work_check.py`), GW of wind and solar in 2030 / 2033 / 2035:

| Cost of 1% of grid growth, a year | 70,000 line workers | 45,000 line workers |
| ---: | ---: | ---: |
| $30 billion (booked) | 74 / 112 / 135 | 74 / 95 / 110 |
| $20 billion | 74 / 112 / 138 | 74 / 111 / 133 |
| $15 billion | 74 / 112 / 138 | 74 / 112 / 138 |
| $12 billion | 74 / 112 / 138 | 74 / 112 / 138 |

**Other evidence** on transmission cost for each GW connected:

| Source | $ billion for each GW |
| --- | ---: |
| Net-Zero America: extra lines divided by extra wind and solar, between its scenarios (2018 dollars) [3] | 0.50 |
| Texas's CREZ lines: $6.9 billion for 18.5 GW of wind (dollars of the time) [4] | 0.37 |
| Midwest grid operator's two approved plans: $32.1 billion for 135.8 GW of all kinds, gas and storage included [5] | 0.24 |

These support the simulator's $0.32 billion better than the energy model's figure, which works out to about $1.15 billion for each GW above the first 24.

**What it means.**

- **The booked wind and solar path isn't at risk from this:** a lower cost adds at most about 3 GW in 2035.
- **The case for 70,000 over 45,000 is weaker than this memo said.** The 25 GW it was worth in 2035 shrinks to about 5 GW at $20 billion and to nothing at $15 billion. The simulator still finds it worth 17 GW in 2030. At about $0.9 billion, once (as booked in #829), it is now better described as insurance than as a need.
- **Reasons for caution:** line costs have risen faster than other prices since these studies, the plans' costs are estimates, and past plants partly used spare room on the grid that a faster plan would use up.

**How much of today's spending adds lines:** 50% in the utilities' 2025 survey, 42% the year before [6]. Berkeley Lab, counting projects another way, puts new lines and stations at 31% of spending in 2023-25, plus 12% for projects that mix new and old, and 42% plus 14% in the plans for 2026-28 [7].

**Proposed for the energy model's next version: $15 billion for each 1% of growth, range $10-30 billion,** half of today's $30 billion. BLS's trend already staffs the replacement work, so the added workers' job is the new lines. The booked path would change by about 3 GW in 2035. It is an adopted input, so Espen decides when that version is booked.

## Sources

Read December 29, 2026. Not in the evidence register yet; they would be added if an option is adopted.

1. Bureau of Labor Statistics, Quarterly Census of Employment and Wages, private power and communication line construction (NAICS 23713), yearly averages: 173,706 jobs in 2016; 221,241 in 2021; 239,681 in 2024; 251,549 in 2025. <https://data.bls.gov/cew/>. It counts every job at these contractors, not only line workers.
2. GridLab and UC Berkeley, *2035 Reconductoring Technical Report*. <https://leg.mt.gov/content/Committees/Interim/2023-2024/Energy-and-Telecommunications/Meetings/July-16-17-2024/GridLab_2035-Reconductoring-Technical-Report.pdf>
3. Princeton University, *Net-Zero America*, final report summary, October 29, 2021 (2050 scenario tables). <https://netzeroamerica.princeton.edu/img/Princeton%20NZA%20FINAL%20REPORT%20SUMMARY%20%2829Oct2021%29.pdf>. Its transmission totals include replacing old lines; comparing scenarios is meant to take most of that out. The size of today's grid, about 200,000 GW-miles, is from REPEAT Project, September 2022. <https://doi.org/10.5281/zenodo.7106175>. Both read December 30, 2026.
4. Cost: Texas Public Policy Foundation, <https://www.texaspolicy.com/an-economic-assessment-of-the-765-kv-strategic-transmission-expansion-plan/>. Capacity: Cambridge working paper EPRG 2616, <https://www.jbs.cam.ac.uk/wp-content/uploads/2026/07/eprg-wp2616.pdf>. Both seen December 30, 2026 in search summaries only, not read in full.
5. Midcontinent Independent System Operator (MISO), *MTEP24 Report*, "Generation Enablement". <https://legalectric.org/f/2026/06/MTEP24-Full-Report658025-1.pdf> (a copy; excerpt read December 30, 2026). Costs: Tranche 1, $10.3 billion in 2022 dollars; Tranche 2.1, $21.8 billion in 2024 dollars.
6. Edison Electric Institute, *Adaptation, Hardening, and Resilience*, member survey (2025). <https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Adaptation-Hardening-Resilience.pdf>. The 2024 figure is from Lawrence Berkeley National Laboratory and Brattle, *Retail Electricity Price Trends and Drivers*, July 2026. <https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf>. Investor-owned utilities only; read December 30, 2026.
7. Lawrence Berkeley National Laboratory, *The Price of Power Delivery: Transmission Cost Trends and Drivers*, December 2026. <https://eta-publications.lbl.gov/sites/default/files/2026-12/transmission_cost_trends_final.pdf>. Excerpts read December 30, 2026.
