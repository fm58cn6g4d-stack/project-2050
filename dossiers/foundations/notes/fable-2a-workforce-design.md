# Fable session 2a: design for a delivery-capacity model (workers, institutions, real resources)

Role: the design note asked for in Fable session 2a's brief, question 1: "Can this plan actually be delivered with the workers, institutions and real resources the country will have in 2029-2040?" Status: **design for Espen's approval, December 3, 2026, on main at `1fec2a4`. Nothing is built.** Building starts only after Espen approves, in staged PRs. Written by `session_01UQzgBtFBXucSNWCQkUDcNF`. It changes no model, input, decision or board line.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8B (4.25% of GDP) in FY2040, and federal primary spending rises by about 10 points of GDP between FY2029 and FY2036 (`models/data/whole-federal-budget.csv`; `notes/whole-federal-budget.md`). This design is about whether the country can physically do what that money pays for, on the dates the plan sets. It moves no dollar figure by itself.

## 1. One page for Espen

**What is missing today.** Each dossier checks its own delivery. Nothing adds them up. Only care counts workers, and only at one point in time. Housing, clean power and transportation give no worker numbers. No model has a limit on workers, on agency hiring, or on how much the economy can absorb.

**Why it matters: the plan's hiring peaks land in the same years.**

| Years | What the dossiers schedule |
| --- | --- |
| 2031-33 | Child care and pre-K hiring peak; health plan wave 1 (January 2031); paid leave and unemployment changes in every state (January 2031); immigration filings open; most agency hiring |
| 2032-36 | The transportation act's programs; housing construction loans at $40B a year; the clean-power standard climbing to 80% by 2035; apprenticeships doubling to 600,000 a year by FY2034 |
| 2035-37 | The health plan's endpoint (January 2035); the long-term care benefit, with about 3.9 million new home care users |

**One number to hold in mind (arithmetic on figures already in the repository, not a model result).** CBO projects the whole U.S. labor force to grow by about 5.1 million people from 2029 to 2036 (174.8 to 179.9 million). The care dossier alone needs about 2.8 million new paid care workers at maturity (range 0.9 to 8.8 million), on top of the growth BLS already expects. The plan's immigration changes add about 0.9 million workers by 2040. Construction, power, transit and agency staff come on top, uncounted.

**What I propose to build.** One model, `MOD-delivery`, that answers for each initiative and each year from 2029 to 2040:
1. How many workers it needs, by kind of worker.
2. How many the country can supply, given training time, pay, immigration and what the other initiatives are taking.
3. Whether the agencies and states that run it can hire and build systems fast enough.
4. Whether named physical limits (transformers, grid connections, child care rooms) bind.
5. How much room the whole economy has for the plan in that year.
6. Where the plan's demand for workers and goods could push prices up, by sector and year (Espen, December 3: "i want to better account for inflation risks, too"; the twelfth December 3 decision, being recorded in PR #567).

Its main output is a plain table: **each initiative is "on time", "tight" or "late by about N years", with the reason and the change that would fix it.** That table is also the real-resource calendar session 1 asked R03 to become.

**What to expect.** Honest ranges, not point forecasts. The care dossier's own range for one number is 0.9 to 8.8 million. The model will rank what binds first and show how much each lever moves it. Session 1's guess stands: some start dates will move later, which lowers early deficits and delays early household gains.

**Decisions I need from Espen**

1. Approve building it in the five stages in section 6? (Each stage is a routine PR; nothing is booked.)
2. When initiatives compete for the same workers, what should the model assume? Recommended: show an even split as the neutral default, plus the result under any priority order you give.
3. May the model's recommendations include changing the plan's own supply measures (visa numbers, training money, pay floors, start dates)? Recommended: yes, as flagged options; decided items stay as they are until you decide.
4. The economy-wide check: a simple bounded indicator (recommended), or wait for a full macroeconomic model? The indicator takes days; a real macro model is a project of its own.
5. Where the new evidence lives: a new folder `dossiers/foundations/delivery-capacity/` with its own evidence register (recommended), or spread across the existing dossiers?

## 2. What exists today

Two read-only helpers inventoried the dossiers and the models; I re-checked the figures quoted in section 1 against the files.

**Demand for workers**
- Care: `dossiers/care/tools/workforce_demand.py` gives added workers at maturity for home care, child care, pre-K, nurses and physicians, with ranges. It has no year-by-year path. `1d-problem-workforce.md` holds the BLS baseline for those jobs.
- Housing: homes (about 1.3 million built or preserved over 2030-39), loan volumes and caseworkers (about 30,000 by 2041). No construction workers; `7-validation.md` says "assumes no shortage".
- Clean power: targets and dollars. The energy model computes capacity by technology each year but does not save it, and its builder "never waits on transformers, crews or siting" (`design-test.md`).
- Transportation: budget authority by year; no workers.
- Work: 600,000 new apprentices a year by FY2034, with "no feasibility evidence" (`work/3-design.md`).
- Agencies: about 54,000 staff across six agencies (`democratic-renewal/5-delivery.md`: "The pace is the constraint, not the money"). `capacity-needs-inventory.md` lists needs by agency but "sizes, decides and funds nothing". The capacity tools count dollars, not people.

**Supply of workers**
- No labor-supply model exists.
- Ready inputs: CBO's February 2026 labor force, employment, potential output and output gap to 2036 and levels to 2056 (`models/data/cbo/`); CBO population by single year of age (`models/tools/demographics/`); the immigration model's added labor force by year; BLS's 2025-35 projections for about 830 occupations, saved as text and not yet read by any model (`SRC-3330`).

**Economic room**
- The dynamic layer (`models/bookings/fiscal_dynamic.py`) has debt crowd-out and supply-side channels. It has no demand, inflation or capacity term.
- No file sorts plan spending into payments to people, purchases, pay and construction. That sorting is needed and is new work.

**Plan spending by initiative and year** is available for every booked line (`legacy/sources/recovery-budget-audit.csv`, case `mixed`).

## 3. The design

One model, seven layers, one shared set of years (2029-2040) and one shared list of worker groups. Every input sits in a parameter file with a source and a low-high range, as the toolkit rules require.

### Layer A. Supply: who is there to hire

- **The whole labor force** by year: CBO's baseline, plus the plan's own effects as separate, switchable lines:
  - immigration (the immigration model's added workers; the care and construction visas at their starting 50,000 a year each);
  - changes in who works (child care and paid leave raise it; CBO's convention is that wider health coverage lowers it slightly).
- **About twelve worker groups** that the initiatives actually draw on: home care aides; nursing assistants; registered nurses; physicians and advanced clinicians; child care and pre-K staff; construction trades; electricians; line workers; heavy civil and equipment operators; heating and cooling installers; transit and rail operators; and public administrators (claims, casework, IT, inspectors, judges).
- **For each group:** today's employment, BLS's expected growth and yearly openings, and a **ceiling on how fast it can grow above that**. The ceiling is the heart of the model. It comes from three kinds of evidence, each with a range:
  - how long training takes (weeks for an aide, 4-5 years for an electrician, 7 or more for a physician);
  - the fastest sustained growth the group has shown before (for example home care in the 2010s, construction in 2003-06 and 2021-24);
  - how supply has responded to pay.

### Layer B. Demand: who each initiative needs, year by year

Three methods, the best available for each initiative, cross-checked where two apply:

| Method | Used for | How |
| --- | --- | --- |
| Direct counts | Care, child care, health, agencies | The dossier's own worker numbers, spread over years on the dossier's own start dates and ramps |
| Physical output | Clean power, housing, grid, heat pumps | Units built each year (the energy model's capacity by technology, re-run and saved; homes; line miles) times workers per unit from published studies |
| Spending | Transportation, anything left | Booked dollars by year times jobs per dollar and the job mix for that kind of spending (BLS's published tables) |

- Demand is **net**: jobs the plan ends (health-insurance administration, coal plants, defense as it shrinks) are subtracted here, and only here. Those workers are already in CBO's labor force, so they are not added to supply as well; that would count them twice. They also do not move freely between groups: a claims clerk is not a home care aide. The model nets them only within the group they can plausibly join and reports the rest as people needing new work.
- Each initiative keeps its provision IDs, so a result traces back to `HLT-9`, `FAM-2`, `CLI-3A` and so on.

### Layer C. The balance: where it binds

For each worker group and year:
- **Pressure** = the plan's added demand as a share of the group's expected workforce.
- **Shortfall** = added demand above the growth ceiling.
- **Delay** = how many years later the initiative reaches its target if hiring can go no faster than the ceiling.
- **Competition:** when several initiatives want the same group (housing, clean power and transportation all want construction trades and electricians), the shortfall is shared by an assumed rule. The default is an even split; any priority order can be run.
- Each result is given at low, central and high, and labeled **on time**, **tight** or **late**.

### Layer D. Institutions: can the agencies and states run it

Not a simulation; two calendars built from the dossiers' delivery sections and `capacity-needs-inventory.md`:
- **Hiring calendar:** staff needed by agency and year, against the fastest that agency has ever hired and trained (OPM and inspector-general records already in the library for IRS, HUD and SSA).
- **Change-load calendar:** how many major new systems or rule changes land on the same kind of office in the same year. State Medicaid agencies, state unemployment agencies, housing agencies and the IRS each get a row. January 2031 already carries three changes for every state.

### Layer E. Named physical limits

A short list, each treated like a worker group: needed per year, the most ever delivered per year, how fast that can grow. Starting list from the dossiers: large transformers; grid connection approvals; high-voltage line miles; child care and pre-K rooms; nursing-home and hospital capacity; immigration courtrooms. Items are added only when a dossier names them.

### Layer F. Room in the whole economy

- **Sort every booked line** into: payments to people, purchases, pay for public workers, construction, and spending that replaces private spending (most of health). This is a hand-built table of about 160 lines, reviewed once.
- **Two indicators by year,** each with a low-high range from CBO's published multipliers:
  - the plan's *new claim on real resources* (new purchases and building, less what it displaces), as a share of the economy's potential output;
  - the plan's *net push on demand* (spending less the taxes that pay for it, weighted by who receives and pays).
- **Read against CBO's baseline,** which has the economy at about full use through 2036 (output gap +0.3% in 2029, −0.5% in 2036). A push well above the gap means higher prices or interest rates unless something else gives.
- It is an indicator, not a forecast. It says which years are crowded and by roughly how much. It does not predict the inflation rate.

### Layer G. Price pressure: where the plan could push prices up

Added for Espen's December 3 inflation decision (PR #567). It uses layers C, E and F; it adds no new machinery, only a way of reading them.

- **By sector and year.** Each worker group and each physical limit maps to the prices people and the budget actually pay: home care and nursing-home rates; child care fees; hospital and physician pay; construction costs (homes, transit, power plants); grid equipment; and, from layer F, consumer prices in general.
- **The flag.** A sector-year is flagged when the plan's added demand is above what supply can add (layer C's shortfall, layer E's ceilings). Three levels, each with a range:
  - *low*: added demand is inside the growth the group has sustained before;
  - *raised*: it needs growth at the top of the historical range, which in the past came with pay or prices rising faster than average;
  - *high*: it is above anything the group has done, so either prices rise or delivery slips.
- **How big.** For each raised or high flag the model gives a rough size from history: how much faster pay or prices rose in past episodes with similar pressure (for example construction costs in 2004-06 and 2021-23, nurses' pay in 2021-22, home care wages where states raised rates). These are ranges from past episodes, marked as analysis, not predictions.
- **Who bears it.** Each flag says whether the price rise lands mainly on the federal budget (the plan pays the rates: care, health, building programs), on households (child care fees, rents, general prices) or on both. Where it lands on the budget, the flag carries the affected lines and a rough added cost, so the dossier's cost range and the whole-budget figures can be stress-tested.
- **Economy-wide.** Layer F's push on demand, set against CBO's output gap, gives a three-level reading by year for general inflation and interest-rate risk. The interest side matters most for the budget: with debt above 100% of GDP, one point more on rates is large. The scenario app's higher-inflation, higher-interest case (another session's work under the same decision) can take these years as its input.
- **What it will not do:** forecast the inflation rate, model the Federal Reserve, or trace price changes through to wages economy-wide.

### What comes out

1. **The initiative table** (section 1): on time, tight or late, why, and what would fix it.
   - With it, **the price-pressure table**: sector by year, flagged low, raised or high, with who bears it.
2. **The calendar:** workers and agency staff by year, summed across dossiers (R03's real-resource calendar).
3. **Recommendations for Espen:** specific changes to start dates, ramps, visa numbers, training lead time or priority, each with what it buys. Flags only; nothing is changed without a decision.
4. Machine-readable results, so the scenario app (R24.4) can later show delivery pressure next to money.

## 4. How it will be checked

- **Against history.** Before it is trusted on the plan, the model is run on past surges and compared with what happened: Medicaid expansion and the health workforce after 2014; home care's growth in the 2010s; clean-energy construction after the 2022 law; the IRS's hiring in 2022-24; the Recovery Act's construction spending in 2009-11. Each becomes a benchmark in the model's tests.
- **Against the dossiers.** At maturity the model's care numbers must equal `workforce_demand.py`'s.
- **Against totals.** Group demand must sum to the whole-economy figure; nobody is counted twice across initiatives.
- **Toolkit rules.** A model card on the template, a parameter file on the schema, a versioned results header with the not-an-official-score line, a CHANGELOG, RUN rows, tests wired into `run-all.sh` and its drift check, and a registry row in `models/toolkit.csv`, status **exploratory**.
- **Evidence rules.** Every coefficient is an evidence entry marked data or analysis. Industry jobs-per-dollar claims are checked against an independent source before use (the two already in the repository are marked uncorroborated).

## 5. Limits, stated now

- It will not say where in the country shortages fall. Rural shortages matter (`rural-delivery.md`) and are noted in words only in the first version.
- Wages and prices are not solved for. Layer G flags where they would rise and gives a rough size from past episodes; it does not rebook program costs. Where a flag is large, the affected dossier's cost range should be revisited.
- The growth ceilings are judgments informed by history. They are the most important and most arguable inputs, so they get the widest ranges and the first review.
- The economy-wide layer is a bounded indicator, not a macroeconomic model.
- Enactment risk (session 1's finding 3) is outside it. It can be run on any "what passed" case once those exist.

## 6. Staged build plan

Each stage is one routine PR with its tests, card and run log, leading with the whole budget. No adopted input in `models/data/inputs/` changes.

| Stage | What is built | What Espen gets |
| --- | --- | --- |
| 1 | The model's frame; the supply layer (CBO, BLS, immigration); care, child care and health demand by year | A first answer for the largest known need: can care be staffed by 2035-37, and what would it take |
| 2 | Construction, power, housing, transportation and heat-pump demand; the competition rule; the named physical limits | Whether the three building programs fit together in 2032-36 |
| 3 | The agency hiring calendar and the state change-load calendar | Which offices are overloaded in which year |
| 4 | The spending sort, the two economy-wide indicators and the price-pressure table (layer G; its sector flags for care and building arrive with stages 1 and 2) | Which years the plan crowds the economy, where prices are at risk, and who would bear it |
| 5 | The history checks completed; a findings note with one entry per initiative and the recommended plan changes; R03's calendar | The answer to the question, in one note, for decision |

- Stages 1 and 2 need new research (workers per unit built, training times, past growth rates). Per the standards, the repository is searched first and each new source is catalogued.
- Stage 5's recommendations go to the lead for a decision sheet. They change nothing by themselves.

## 7. Context checked, and what was not

- **Verified (read):** CBO labor force 174.79 million (2029) and 179.905 million (2036), output gap +0.3 and −0.5 (`models/data/cbo/economic_economic_projections_fiscal_2026-02.csv`); `SRC-3330` in `library/catalog.csv`; the care range in `dossiers/care/1d-problem-workforce.md`; session 1's finding 6.
- **From the helpers' reading, not re-read by me:** the start dates in section 1's table (each dossier's `5-delivery.md`), the agency figures, the immigration model's 0.9 million by 2040, and the model inventory in section 2.
- **Not looked at:** whether any dossier's worker numbers are right. That is the build's job.
- **Running alongside:** the Opus worker on `claude/fable-followups-1` (B3 levers, outcome targets, debt two ways). Its outcome targets should include "paid care jobs filled against the number needed" (session 1's starter list); this model would produce that measure.
