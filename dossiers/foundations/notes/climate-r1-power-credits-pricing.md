# Climate answer 3 priced: R1's power and storage credits

Role: the price of Espen's climate answer 3 of December 22, 2026 (`climate-decisions-2026-12-22.md`): R1 restores the power and storage credits (45Y, 48E) for projects that begin construction after R1's enactment (about February 2029), a year before the booked start; the household and vehicle credits stay in R2. The decision asked for this price before anything is booked. Status: a pricing check on the energy model, for the lead and Espen. **It books nothing:** no row in `models/data/debt-account.csv`, no ledger change. Runs on `main` at 9c9cbc4 (the energy model is unchanged since cce9dc6); reproduce with `python3 dossiers/foundations/notes/climate-r1-power-credits-pricing.py`.

## The answer

*(December 29, latest: repriced on MOD-energy 0.8.0, where line workers limit the grid and building crews train from 2029. A quarter of 2029's builds costs $8.4B over FY2030-39. Of that $6.7B is booked, because the credits' ceiling absorbs $1.7B in FY2038-39. FY2040 costs $0.6B and FY2041-47 $2.1B, then nothing. Half of 2029's builds: $16.8B; all of them: $40.9B, over FY2030-39. This replaces the entries below.)*

*(December 29, later: repriced on MOD-energy 0.7.0, where factories grow with orders and solar takes up what wind can't meet, so an earlier start adds less later. A quarter of 2029's builds costs $8.7B over FY2030-39. Of that $6.9B is booked, because the credits' ceiling absorbs $1.8B in FY2038-39. FY2040 costs $0.4B and FY2041-47 $1.3B, then nothing. Half of 2029's builds: $17.2B; all of them: $36.9B, over FY2030-39. This replaces the entry below.)*

*(December 29: repriced on MOD-energy 0.6.0, where solar pays for the batteries built with it. A quarter of 2029's builds costs $16.0B over FY2030-39. Of that $12.0B is booked, because the credits' ceiling absorbs $4.0B in FY2038-39. FY2040 costs $3.4B and FY2041-47 $9.8B, then nothing. Half of 2029's builds: $23.9B; all of them: $39.9B, over FY2030-39.)*

*(December 26: repriced on MOD-energy 0.5.0, which replaces the table and the "one-time" reading below. A quarter of 2029's builds costs $12.5B over FY2030-39. Of that $8.1B is booked, because the credits' ceiling absorbs $4.5B in FY2038-39. **It no longer ends in FY2039:** $2.1B in FY2040 and $9.0B over FY2041-47, then nothing. The earlier credit gets a little more wind built early, about 7 GW more by 2032, and that wind keeps earning. Half of 2029's builds: $19.8B; all of them: $38.9B, over FY2030-39.)*

*(December 23: repriced on MOD-energy 0.3.0, which counts 59 GW of existing plants the reserve had left out, so fewer batteries are built in 2029. The booked central case is $11.0B, was $11.5B; `climate-r1-booking.md`. The table below is the 0.2.3 run.)*

| | FY2030-39 cost | FY2040 | FY2056 debt (quick estimate) |
| --- | ---: | ---: | ---: |
| **Central:** a quarter of 2029's wind and solar building qualifies | **about $13B** | about $0 | **about +0.04 point** |
| A half qualifies | about $26B | about $0 | about +0.07 point |
| Outer bound: every 2029 build qualifies (a loose "begin construction" test) | about $54B | about $0 | about +0.15 point |
| Narrower option: storage only (every 2029 build) | about $2B | about $0 | about +0.006 point |

- **The central price, about $13B and +0.04 point, is at or below the December 17 guess** ($20-40B, about +0.1 point). The half case sits inside the guess. Only the outer bound is above it, so by the lead's test the narrower options weren't strictly needed; storage only is priced anyway, because the run was free.
- *(On the 0.2.3 run; see December 26 above.)* **Almost all the money is paid in FY2030:** about $7B of the central $13B, from investment credits claimed on tax-year 2029 returns. The rest is wind's production credit, about $0.7B a year through FY2039, for the wind farms finished in 2029. Nothing continues past FY2039, so the cost is one-time and adds nothing to the permanent cost from FY2040.
- **With today's booked 100.87% FY2056 debt,** the central case takes it to about 100.91%. That is past the about 100.9% Espen accepted (`DEC-2026-12-20-02`), as AI-10's queued +0.04 already is. So the booking needs Espen's OK to go further, or an offset (board owed item 3).

**What the money buys, on this model: almost nothing measurable.** In every case the engine builds the same wind and solar in 2029-31 as without the earlier credit. Clean power in 2035 stays about 73%, and the 2035 cut stays about 42.7% below 2005. The engine builds about 66 GW of wind and solar in 2029 even without a credit (solar 289 to 337 GW, wind 196 to 214 GW), because grid access, not price, limits building there (`models/tools/energy/results.md:54`). So the credit lowers the cost of projects that are built anyway. The one visible effect is on bills: the credits are netted into prices, so 2030's average retail price is about 1% lower in the central case (14.15 to 14.01 cents a kWh, 2025 dollars), and about 4% lower in the outer bound.

**What the model cannot show.** The case for answer 3 was that a two-year credit gap stalls the pipeline: developers don't start projects in 2028-29 that would be connected in 2030 (`climate-recommendations-2026-12-17.md`, part 3). The engine has no financing risk, no construction lag and perfect foresight of R2's credit, so it can't see that stall, or the certainty answer 3 gives a project that starts in 2029 and finishes in 2030 or later. Those projects cost nothing extra here: the booking already credits everything finished from 2030. The price above is the cost of credits for **2029's finished projects**, and the benefit is outside the model. That is the honest reading of "no measurable gain": it doesn't show the decision is wrong; it shows the gain is the kind this model doesn't measure.

## Method

- **The model:** the energy model (`models/tools/energy/`, MOD-energy), the decided set of record (`decided` in `model.py`, the results behind `results.md`), with the decided step-down (CLI-1A.02), without the Monte Carlo draws.
- **The one change:** a copy of the engine (`engine/cfd-model.js`, in a temporary folder; the committed engine is untouched) lets the power credits reach builds in 2029 instead of from 2030. A share `f` of 2029's builds qualifies: 0.25, 0.5 or 1. The engine has no construction lag (a build year is the year in service), so `f` stands for the part of 2029's finished projects that began construction after R1's enactment.
- **Kept at 2030, as booked:** the parts of the engine's credit bill that aren't 45Y or 48E: the transmission credit (an R3 add-on), the extra lines it prompts, and the faster growth of suppliers' capacity from the manufacturing credits. Without that fix, the run also moves those a year earlier and adds about $1B a year that answer 3 doesn't buy (about $68B in the outer bound instead of $54B).
- **Storage:** storage keeps a 30% credit under current law for construction starting through 2033 (EV-CLP-222), and the engine's baseline already uses it. So only the plan's credit above that counts here (about 8 points, the engine's average bonus adders). Nuclear is unchanged in the run: it keeps its current-law credit, and the plan's nuclear terms are a separate lever, also from 2030.
- **Timing:** the engine's credits for calendar year *y* are claimed on that year's returns and paid in FY *y*+1. So calendar 2029-38 is FY2030-39, and 2029's credits fall in FY2030.
- **Dollars:** the engine's 2025 dollars are made nominal with the model's own deflator (`model.defl`). Debt points come from the rules of thumb behind `goal_cost.py --estimate` (`models/data/debt-rules-of-thumb.csv`), applied year by year to the one-time costs.

## How rough it is

- **The share that qualifies (`f`) is the largest uncertainty**, a factor of four across the table.
  - A utility-scale solar or storage project needs roughly 6-12 months of physical work, and wind longer. So only projects that start in early spring and finish by December qualify: a quarter is the central reading, a half is generous.
  - The outer bound applies if the "begin construction" test is loose enough that projects nearly finished at enactment can qualify. Writing R1's test as physical work of a significant nature, with no 5% cost safe harbor, keeps the price near the central case.
- **The engine's 2029 build volume.** About 66 GW of wind and solar a year in 2029 is high against today's record (36 GW in 2024; 27 GW of solar alone in 2025). If real 2029 building is smaller, the cost scales down with it. If the gap really stalls building, the credit buys more than the engine shows.
- **Credit values.** The engine's credits are the statutory values with average bonus adders (a 38% investment credit; $34/MWh production credit), an assumption in `engine/cfd-model.js`. Solar here takes the investment credit and wind the production credit.
- **Cross-check.**
  - JCT scored the 2025 law's cuts to these two credits at about $152B over FY2026-33 (EV-CLP-217, analysis, graded C), about $20-25B a year once fully in force. One year's worth is the outer bound's scale.
  - The engine's full credit bill is about $1.03T over FY2030-39 (`results.md:72`), against the booked $0.76T. The engine runs high on credits, so if anything the figures above lean high.
- **Regions short of capacity** (the decisions note's other narrower option) can't be run: the engine is national. Limiting the credit to those regions would scale the cost roughly with their share of 2029's building, perhaps half. It would add the burden of a regional test the design lens counts against.

## For the lead

- Book on the central case (about $13B, +0.04 point) if Espen accepts the debt line it crosses; the range goes in the booking's note.
- For information only: the version that enacts R2's restoration in R1, for projects finished from January 1, 2030, would cost about nothing on this model. That version and answer 3 give the same certainty to 2029 starts that finish in 2030 or later; answer 3 also credits 2029's finished projects. It was raised in a December 22 revision of the recommendations note, after Espen had answered. Answer 3 stands as decided.
