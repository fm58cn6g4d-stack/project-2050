# The scenario app, first version (R24.4a)

Role: what the scenario app's first version does, what it approximates, and what R24.4b's full recompute adds. Status: **Opus draft, December 3, 2026**, for Fable 2b's critique (`DEC-2026-12-03-11`). It books nothing and changes no model input or result. The app: https://claude.ai/artifact/WeraJcj2PJZSpvWSz3qgva (private to Espen). Its source and build: [`models/tools/budget/scenario-app/`](../../../../models/tools/budget/scenario-app/README.md). The design it follows is [`budget-model-unification.md`](budget-model-unification.md) part 4.

## What v1 does

1. **Shows the whole federal budget first.** Outlays, receipts, net interest, the deficit and debt held by the public, FY2029-2056, in % of GDP or dollars, for current law, the booked plan and the scenario. The booked plan ends at **113.5% of GDP in FY2056**, against the goal of under 100% (`DEC-2026-12-03-01`) and the 110% milestone. A **"cost to the goals"** line gives the scenario's change in FY2056 debt, in points, against the booked plan. A general-fund margin is never shown, and never called a surplus.
2. **Edits spending three ways from one shared state** (`DEC-2026-12-01-23`): by program group (the default view, 42 groups from `groups.csv`), by account (3,266 accounts from the ledger), or by one of the plan's 100 outlay lines. Every edit is stored by account. A group edit is spread over its accounts in proportion to each one's booked amount that year. Every view reads the same stored edits, so switching views shows the same scenario.
3. **Six kinds of edit** for FY2029-2036: a percent change from a start year; held flat in dollars; grown with inflation only; held at its share of GDP; restored to its FY2019 or FY2024 level (in real terms or as a share of GDP); or typed by hand. A plan-line edit scales the line's booked change, on every account it reaches and on its unallocated part, every year to FY2056.
4. **After FY2036 an edited account or group holds its FY2036 share of GDP** (`DEC-2026-12-01-24`), labeled on the page. Accounts stop at FY2036 because CBO projects categories, not accounts, after that.
5. **Five what-if cases** (`DEC-2026-12-03-05`, `-12`), each labeled "what-if, not a booking" and built from the repository's own figures:

| What-if (alone, on the booked plan) | What changes | Source | Deficit FY2040 | Debt FY2056 |
| --- | --- | --- | ---: | ---: |
| Booked plan | | `whole-federal-budget.csv` | 4.25% | 113.5% |
| The VAT fails | Settlement S15 (−$260.1B of receipts in FY2040) and its rebate S16 (−$73.7B of outlays) both gone | recovery audit, case `mixed` | 4.67% | 121.5% |
| Employers pass through only half the health savings | The exclusion's revenue net of the employer contribution (HX + HEX, $358.1B in FY2040) cut by the health booking's own low-case share, 35.5%: about $127B | `health_booking.py`; care review F-3; EV-CAR-299 | 4.55% | 120.3% |
| The states' payment is struck | Health from FY2031 and long-term care from FY2035 stop: **$771.1B in FY2040** | the engine's components, as in PR #571 | 6.02% | 151.0% |
| Health's budget cap is missed | The national health budget's savings (HLT-7/national-budget, $248.9B in FY2040) never arrive | the engine's component; the settlement's own risk row is $243.4B | 4.75% | 123.5% |
| Higher inflation, higher interest | Every rate 1 point higher from FY2035, reaching old debt as it rolls over | `debt-gap-results.md` part 5 | 5.24% | 136.1% |

The states' case reproduces PR #571's 151.0% and the rate case reproduces the debt-gap review's 136.1% (both tested). The health-cap case grows the savings with the engine's own path; Fable's review grew the risk row with GDP instead and got 122.4%.

6. **Stores scenarios in the app itself** (`DEC-2026-12-02-02`): named scenarios with a description, saved in the artifact's own store, so they follow Espen between devices and Claude can read them. Only Espen (and anyone Espen makes an editor) can save. Up to four saved scenarios can be drawn beside the working one. **"Copy as structured text"** gives the change list by account, the effect on the totals, the what-ifs switched on, and a draft PR scope. Where the store is not available (outside Claude, or signed out), the page saves in that browser only and says so.

## What v1 approximates

- **The debt arithmetic is outside the full model.** The page adds the scenario's change in primary spending and receipts to the booked plan and rolls it into interest and debt with the engine's own rule: the marginal rate on new borrowing, with half a year of interest on the year's own flow (`fiscal-model.py` `debt_roll`). This is exact for the engine's treatment of a new row and matches PR #573's rule of thumb ($100B in FY2030 is 0.301 points of FY2056 debt; tested). It leaves out:
  - the **trust funds**: a cut to Social Security or Medicare spending lowers the deficit here, but does not move those funds' balances or the dedicated-fund rules of `DEC-2026-12-03-03`;
  - the **settlement's interactions**: the health fund's general-fund transfer, the backstop and the base-rate points that respond to a gap;
  - **economic feedback** and the inflation that higher spending could cause (Fable 2a's workforce model looks at that);
  - in the rate case, inflation's lift to nominal revenue and to indexed spending. Espen, December 4: deferred to the estimation-bias audit (`DEC-2026-12-03-09`, `-12`); v1 keeps the interest-only case, labeled.
- **After FY2036** an edit's size is a fixed share of GDP, not a modeled path.
- **Where a program shares an account** (Head Start is 83% of its account), an edit made to the program moves that dollar amount on the account; a group that holds part of an account sees an account-wide edit in proportion to its share. Overlapping groups are assumed to nest.
- **Edits add up** (Espen, December 4: "do what is best for integrity of the model and forecasting… probably adding together does this better"). An account edit and a group edit on the same account both count, and so do edits on two groups that hold the same account (Head Start inside the child care group). Adding keeps both intents and makes the result independent of the order the edits were made in; replacing would silently drop the earlier one. The page names every other edit that reaches a line, so a change made twice is visible, and lists every edit with its own cost to the goals.
- **The accounts the national health plan replaces** (Medicare, Medicaid, CHIP, ACA premium credits) show current law even after people move to the plan, because the plan is booked net: its own line already subtracts the money it replaces, so the whole-budget totals count it once (Espen's artifact comment, December 3). The page labels these lines and warns that a cut to them after the switch would count the saving twice. Showing the plan gross, with these accounts falling as people move, is decided (`DEC-2026-12-01-25`) and waits on the health booking's export.
- **Receipts are not editable by line.** Tax lines are reached only through the what-if cases until receipts by source arrive in R24.6 (Espen, December 4, as recommended).
- **What the page cannot see:** about 11% of the plan's FY2040 outlays are not yet allocated to accounts (the ledger README's coverage); a plan-line edit reaches them through the line's unallocated part, but an account edit cannot.

## What R24.4b's full recompute adds

**Built December 5, 2026** (R24.4b, with the model-ledger contract R24.3a: `models/tools/budget/accounts/CONTRACT.md`). A scenario goes to the budget model as a `rows` reform on the booked plan: one outlay row per edit, FY2029-2056, exactly what the page summed, and each what-if case's receipt and outlay rows. The page's "Copy as a run.py reform" gives it; `run.py --reform` also takes the scenario as the app saves it. `run.py` rebuilds the engine and the booked case from the committed inputs, adds the rows and their interest by the engine's rule, and writes `results.json` with the booked plan, the scenario and the change. "Load the recompute" takes that file back, checks it is the model's run of this scenario's rows, and marks the scenario recomputed with the model version; the model's debt path is shown beside the page's, never added to it, and changing an edit removes the mark. Only recomputed figures go into a memo; a scenario becomes a commitment only through a decision memo, a `DEC-` entry and a tier-3 booking PR.

What the recompute showed, and what it still leaves out:
- **For spending edits it agrees with the page to rounding** (within $0.01B a year and 0.005 points of FY2056 debt on the contract's reference scenarios), because the page already applies the engine's rule to the booked path. Its value is provenance: the model ran it, with its version and input hashes.
- **The trust funds and the settlement's responses are not yet in it.** The rows are general-fund changes: an edit to Social Security or Medicare moves unified deficits and debt, not those funds' balances or `DEC-2026-12-03-03`'s rules, and the settlement's lines are fixed paths. Routing those edits through the funds model is the next step this design leaves open (for the lead and R24.5).
- **The rate what-if** adds interest directly, which a reform cannot carry; the recompute lists it as not recomputed and the page says so.
- **Flags, after Fable's review** (`dossiers/foundations/notes/fable-scenario-app-review.md`): the recompute names, beside its figures, a plan-line edit that scales outlays and leaves the line's receipts booked, an edit and a what-if on the same booked line, a cut to an account the national health plan replaces, an edit to Social Security or Medicare spending (which moves unified debt, not the trust fund), and a scenario made on other inputs. It flags them; fixing them (scaling a line's receipts with its outlays, locking the replaced accounts) is version 2's design, after Espen's answers to that review.

## Keeping the page current

The common rebuild (`models/tools/run-all.sh`) runs the app's tests, including the check that the committed page matches a fresh build from the ledger, so the page cannot fall behind the ledger unnoticed (Espen, December 4, as recommended). After a rebuild, the page is republished to the same artifact so its link and saved scenarios stay.

## For Fable 2b's critique

Questions this draft leaves open, for the review: whether a group edit's spread should use the start year's weights rather than each year's; how the gross view of the national health plan should replace the current labels on the accounts it replaces; and whether the app should read PR #573's debt account directly once it merges. Espen settled four questions on December 4: edits add up; the app's checks run in the common rebuild; the rate case stays interest-only until the estimation-bias audit; tax lines stay in the what-ifs until R24.6.
