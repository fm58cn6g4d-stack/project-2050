# The scenario app, round 3: analysis and ideal design (phase 1)

Role: a critical look at how the scenario app works now for the tasks Espen wants it for, the app Espen should have (centered on finding and changing named policy levers), and what the app, its build and the models must expose to get there, as a ranked build plan. Status: **design, December 11, 2026**, on main at `1d0d151` (app version 0.5.1). It is phase 1 of round 3 (the lead's brief of December 11, extending `DEC-2026-12-09-07`; its own decision entry is not on main yet, so it is not cited here); phase 2, the build, starts only after Espen reacts. It books nothing and changes no code, input, data or booked figure. The clickable mockup is [`scenario-app-round3-mockup.html`](scenario-app-round3-mockup.html), beside this note: its booked-plan figures are real, every changed figure in it is rough mockup arithmetic.

Espen, December 11: "It's a little hard to identify and then adjust policy levers now beyond blunt methods like a blanket percent rise or cut to something."

Earlier rounds, which this builds on rather than redoes: [`scenario-app-v1.md`](scenario-app-v1.md), [`-v2.md`](scenario-app-v2.md), [`-v3.md`](scenario-app-v3.md), [`scenario-app-v4-diagnosis.md`](scenario-app-v4-diagnosis.md) (rounds 1 and 2, U1-U11, N1-N7, F1-F9) and Fable's review [`../../notes/fable-scenario-app-review.md`](../../notes/fable-scenario-app-review.md). Those made the app correct, readable and phone-friendly. This round is about something they did not address: **the app edits money paths, while Espen thinks in policies.**

## The short answer

- **The app's unit is a dollar path, not a policy.** Every edit is "a percent of a line's path from a year" (or flat, inflation-only, share of GDP, a restore, or typed dollars). Only three tax lines take a rate in points. No benefit amount, threshold, eligibility rule, start year or phase-in can be changed as itself.
- **So the user must translate.** "Raise the child benefit by $500" becomes "+17% of FAM-1's booked change", which needs the number of children, the benefit's current size and the fact that the line is the change from current law, not the whole benefit. None of that is on the page.
- **Finding a lever is organized by the budget's data layers** (program groups, accounts, plan lines, tax lines, the plan's taxes), not by what the plan does. Search is per tab, exact-substring, with no synonyms: "VAT" in Accounts finds "Innovation" and "Private Lands", "EITC" and "surtax" find nothing outside one tab.
- **The design that fixes it is a lever registry**: one table, built from what the models already hold, that names each policy's parameters (the child benefit's $300 and $360 a month, the VAT's 2.88%, the surtax's 3 points and $200K line, paid leave's 2030 start) with units, plan and current-law values, ranges and how a change moves the budget's rows. The page then shows a policy as a card of its own numbers.
- **Being honest about what can be live:** most levers can be live in the page, either exactly (start years, rates with a per-point figure the models already use, defense by title) or as labeled estimates (benefit amounts, scaled on a per-unit figure). Thresholds and eligibility need the household model (about 30 seconds a run on a computer, not inside the page). A few things no model in the project can do yet: a surtax threshold at $2M (no income-by-size data above the CPS's reach), defense or any spending's effect on households.
- **Build plan:** eight steps, each its own PR; none moves a booked figure. The first three (the registry with its first 25 levers, the lever card, one search across everything) would already make all five of Espen's example tasks possible except the $2M threshold.

## How it was checked

- Opened the committed page (`models/tools/budget/scenario-app/scenario-app.html`, version 0.5.1) in Chromium at 1280 pixels, from the file, and drove it by script: searched 15 plain words in each of the five tabs, opened the edit form of the lines each task needs, applied the edits and read the result line and the change list. No console errors.
- Read the builder (`build_scenario_app.py`), the template's `CORE` block, `scenario_reform.py`, the contract (`models/tools/budget/accounts/CONTRACT.md`), and the lever sources: `models/tools/budget/parameters.csv` (26 engine assumptions), `models/data/budget/provisions.csv` (299 rows with start, ramp, indexation, expiry), `models/data/inputs/fiscal-profiles.csv`, `settlement.json` and `settlement-paths.csv`, the receipts layer (`models/data/budget/receipts/`), the reforms (`models/tools/budget/reforms/`), the household model's `parameters.csv` (123 current-law parameters) and `rules.py`, and the package pricing library (`models/tools/financing-protection/packages.py`).
- Timed the two models a full run would call: `run.py --reform` on the plan, about 1 second; the household model (`models/tools/household/run.py`), about 30 seconds.
- Summed function 050's accounts in the ledger by appropriation title for the defense task.

## Part 1. The app as it works now, through Espen's tasks

### The five tasks

| Task | What the app can do | Where it fails | What a user must know that the page doesn't say |
| --- | --- | --- | --- |
| **1. Raise the child benefit by $500** | Search "child" in "The plan's lines", open FAM-1, "Scale the booked change by a percent". +17% from FY2030 gives +1.7 points of FY2056 debt (run). | No amount to change. The form offers only a percent of the line's path (and "restore", which makes no sense here). | That the benefit is $300 a month (6-17) and $360 (under 6), indexed; that roughly 70 million children get it (a rough count; the household model has the exact one); that FAM-1 is the *change* from today's credit, not the benefit, so +$500 is not +$500/$3,600; that the line also carries an income-tax part (−$50.3B in FY2040), which scales with it. The search also offers a group, "Child tax credit and the child benefit (outlay part)", which is current law's account, and FAM-1E, the 2029 start, both of which look like the same thing. |
| **2. Phase paid leave in two years later** | Paid leave appears as "Paid leave actual contributions and benefits", a presentation line. −100% from FY2030 is accepted (−0.8 points, contributions removed with it). | **A delay can't be expressed at all.** A line takes one rule; a second ("+100% from FY2032") is refused, the button turns into "Update this edit". There is no start-year or phase-in control anywhere, though `provisions.csv` and `fiscal-profiles.csv` hold every bill's `start` and `ramp`. | That FAM-3 is the bill and the presentation line is its gross; that it pays for itself, so a delay barely moves debt and the real effect, two years of benefits not paid, never shows. |
| **3. Drop the VAT to 2.5% and see what else must give** | "The plan's taxes", S15, "Scale the booked receipts by a percent": −13.2% from FY2035 gives +1.5 points (run). The package panel has a VAT ceiling, but only at its fixed steps (2.88%, about 4%, about 5%). | No rate. The rebate (S16, $150 an adult a point) and the price step (S20, S21) stay as booked, so the cut's cost is overstated by about 40% (at 2.5% the receipts fall about $34B in FY2040 and the rebate about $9.7B, rough per-point arithmetic); the page says so but cannot do it. Nothing answers "what else must give": no way to ask for the offset that holds the debt. | 2.5/2.88; that the rebate is a separate line; which other lever to try and how big. |
| **4. Cut defense procurement but not personnel** | "Defense (budget function 050)" is one group of 257 accounts; any edit spreads over all of them. The Accounts tab finds each procurement account. One account at −10% works (−0.2 points). | **No grouping by appropriation title.** Procurement is 61 accounts ($187B in FY2030, current law); personnel is 33 ($187B); O&M 36 ($308B); RDT&E 19 ($150B); construction and housing 39 ($18B); 164 others ($164B) (ledger, FY2030). A procurement cut is 61 separate edits. "procurement" in Accounts also returns non-defense accounts. | Which accounts are procurement; that the plan's S07 and S08 already restructure defense (they appear only under "The plan's lines", named "Settlement S07/S08"). |
| **5. Start the top surtax at $2M** | Nothing. S14 and S23 (3 points above $100K/$200K) can be scaled by a percent; C43 (45% above $5M) and HS3 (gains as ordinary income above $1M) likewise. | **No threshold anywhere, and no model that could move one this high.** The household model's CPS tops out far below $2M; the repository holds no IRS income-by-size tables. | That "scale S14 by −80%" is not a $2M threshold: income above $2M is a far smaller and more volatile base, with a much larger response (the stack note's elasticity range, `dossiers/foundations/notes/stack-2026-11-16.md` part 3.1). |

One more task from Espen's earlier wishes, "restore the 2025 SNAP cuts", already works one click deep (INC-2 is a named plan line), but can't be partial ("restore only the work rule"), because INC-2.01 is one row.

### How levers are found

1. **By data layer, not by policy.** Five tabs (program groups, accounts, the plan's lines, tax lines, the plan's taxes) each search only themselves. "Paid leave" finds a presentation line in two tabs and nothing in groups; "VAT" finds two lines in one tab and 85 false hits in another. A user has to know which layer holds the thing.
2. **Substring search with no synonyms or word edges.** "VAT" matches "Innovation", "Private", "Conservation"; "EITC", "surtax", "millionaire", "value-added" find nothing in the tabs where the lines live under other words ("Earned income credit", "AGI surtax"). There is no list of what each plan area contains.
3. **Names in the plan's taxes and lines are still the plan's bookkeeping.** "Settlement S14", "H1b", "housing_extra", "EDU replacement, net of existing-law and old agenda", "Matched dedicated uses (gross presentation proxy)", "SS actual 2031 start, high-base package and SS-7.01 fallback". Round 2 named every line (N1), but a name taken from a ledger row is not a policy a person would look for.
4. **Lines that are the same policy look like separate things.** FAM-1 shows up as an outlay line, a tax line, FAM-1E, a current-law group and a current-law account; the VAT is four settlement lines; paid leave is a bill and a presentation line.
5. **The largest levers are at the end of a path nobody would guess.** The top five plan tax lines by size (HEC, HX, HCU, HEX, HCW: $1.95T to $0.33T) are the health financing, and three of them are locked or need the full model.

### How levers are adjusted

1. **Every edit is a path operation.** Percent from a year, flat, inflation only, share of GDP, restore, typed dollars (accounts and groups); percent of the booked change (plan lines); percent of booked receipts (the plan's taxes); percent or points of GDP (tax lines); rate points on three tax lines only (corporate, Social Security, Medicare). That is the "blunt method" Espen named.
2. **One rule per line**, so no shape (a delay, a phase-in, a cut that ends) can be built from two.
3. **No linked levers.** A VAT change leaves its rebate; a surtax change leaves the stack cap that nets it (S04); a child-benefit change leaves FAM-1E.
4. **No inverse.** The app answers "what does this do to debt"; it can't answer "how much of X holds debt where it is", which is how "what else must give" is asked.

### What the results show

- **Shown live:** debt, deficits, outlays and receipts, the budget by category, Social Security's trust fund and 75-year balance, each edit's cost to the goals split into itself and interest, labeled response ranges.
- **Not shown for edits:** A2, B3 and F2 (three of the six goals the merge gate watches); who gains or pays by income fifth. They appear only as the package panel's fixed table, never for an edit, although each booked line has a D3 incidence key that could give the fifths live.
- **The goals strip leads with one goal.** Debt in FY2056 is the headline; the others are below or absent.

### What already works and should stay

Everything rounds 1 and 2 built: the engine's own debt rule (exact; `CONTRACT.md` part 3), the booked plan as the starting point, current law as a comparison, the trust funds, the fund-paid lines counted with their rule, the budget by category, budget authority, save and compare, the recompute path, phone layout. The design below keeps all of it and adds a layer on top.

## Part 2. The ideal design

The mockup shows each piece. Principles first:

1. **A policy is a card of its own numbers.** The thing Espen changes is the thing a bill would say: an amount, a rate, a threshold, a start year, a phase-in, an eligibility line. Percent-of-path stays, as the fallback for lines that have no parameters yet and for agency budgets, where "5% less" is the real decision.
2. **Every number says how sure the page is.** Four badges, on every lever and every result:
   - **live, exact**: the page's own arithmetic, the engine's rule (a start year, a rate with a per-point figure the models use, a title of accounts);
   - **live, estimate**: a per-unit figure or a scaled path, labeled (a benefit amount, a rate whose per-point figure is a working assumption);
   - **full run**: the budget model or the household model must run it (thresholds, eligibility, A2, B3, F2); the page shows the last run and a button to ask for a new one;
   - **not modeled yet**: no model in the project can answer it; the page says what would.
3. **One search, by plain words, across everything,** with the policy levers first, then programs, then accounts.
4. **Results answer the questions Espen asks**: debt against the goal, all six goals, who gains and who pays, and what else must give.

### The screens

**A. "What do you want to change?"** One search box above everything, and a browse list by plan area (health; families and children; work and pay; housing; education; climate and energy; defense and security; taxes on top incomes; taxes on everyone; Social Security; the financing settlement). Results are grouped: **levers** (named parameters), **programs** (plan lines and groups), **accounts**. Search uses words, not letters inside words, and each lever carries synonyms ("VAT" ↔ "value-added tax", "sales tax"; "child benefit" ↔ "child tax credit", "AFA", "CTC"; "surtax" ↔ "millionaire", "top earners"). A lever is listed once even when it reaches five lines.

**B. The lever card.** Opening a lever shows:
- what the policy is, in one sentence, and where it lives (dossier, plan line, settlement row);
- each parameter as a number box with a slider, the plan's value and current law's beside it, its unit, its allowed range and its badge;
- the lines it moves (all of them: the VAT card moves S15, S16, S20 and S21 together);
- a "back to the plan's numbers" button.
A line with no registered parameters keeps today's percent-of-path form, under the heading "Change the money directly".

**C. The result**, always beside the card on a laptop and in a slim bar on a phone:
- FY2056 debt, large, with the change and the debt path chart (booked plan, scenario, goal line);
- the six goals in one table: debt FY2056 and FY2040, Social Security's 75-year balance (live), A2 (estimate where a lever has a key, else full run), B3 and F2 (full run), each badged;
- **who gains and who pays by income fifth**, from the lever's incidence key, in dollars for FY2040: live estimate for any lever whose booked line has a D3 key; "not modeled" for spending with no household incidence (defense);
- the effect on people the dollars hide: paid leave's delay shows the benefits not paid, not only the small debt change.

**D. "What else must give?"** Under a change that worsens debt, a balancer: pick another lever (surtax points, corporate rate, VAT, P4's trims, or "accept the higher debt") and the page solves for the size that holds FY2056 debt at the booked figure (or at the goal), then fills that lever's card for Espen to adjust. It works for any lever with a per-unit figure, which is a one-line solve because the debt rule is linear in a path. It never books anything.

**E. The scenario as a bill.** "Your changes" reads as plain sentences: "Child benefit: $340 a month (6-17) and $400 (under 6) from FY2030, +2.0 points"; "VAT 2.5% from FY2035, rebate following, +1.1". Conflicts are named (a lever and a percent edit on the same line; two levers on one line). Save, compare and the recompute stay as they are, with one change: **"Ask for a full run"** saves the scenario with a request flag in the app's store; a Claude session (the lead, or a scheduled task) runs `run.py --reform` and the household model on it and writes the results back, so the page shows model figures beside its own without Espen pasting files. This needs a session to pick the request up; the page says when the last run was.

**F. Compare.** Plan, current law, the scenario and saved scenarios on the same six goals and the fifths, side by side.

### What each kind of lever can do, honestly

| Lever kind | Examples | In the page | How |
| --- | --- | --- | --- |
| Start year, phase-in years | Paid leave from FY2032; the surtax from FY2035; FAM-1 a year later | **Live, exact** to the engine's profile rule for single-path lines; **estimate** for lines built from components | Shift and stretch the booked path, re-scaled to that year's GDP or prices (`fiscal-profiles.csv` holds `start`, `ramp`, `grow`) |
| Tax rate with a per-point figure | VAT ($90.3B a point in FY2040, `packages.VAT_POINT_2040`); surtax ($95B a point, S23); corporate rate (CBO option 64); payroll rates | **Live, exact** to the models' own per-point figures (themselves working assumptions, labeled) | Per point × the line's path shape; linked lines follow (the VAT rebate, the price step, the stack cap's netting) |
| Benefit amount | Child benefit per child; Pell maximum; SSI exclusions | **Live, estimate** (amount × recipients from the household model, priced on the line's path); **full run** for exact cost and the phase-out's interaction | Build-time per-unit figure from one household-model run per lever |
| Threshold, eligibility, phase-out | Child benefit phase-out; surtax line at $100K/$200K; INC-1's upper tier band | **Full run** (household model, about 30 seconds); the page shows the last run's figure and badges it | The household model's rules take the parameter (step 6); the page stores runs at a few points and shows the nearest |
| Threshold above about $1M | Surtax from $2M; 45% bracket from $5M; HS3 above $1M | **Not modeled yet** | Needs IRS income-by-size data (step 7) |
| Spending by title or account | Defense procurement; NIH; housing vouchers | **Live, exact** (today's arithmetic) | Titles as program groups built from account names |
| Fund-paid and locked lines | HLT-7, the health contribution (HCU, S06) | As now: the fund's rule, or locked | No change in this round |
| Household effects of spending | Defense, agency budgets | **Not modeled**; the page says so | No incidence key exists |
| People's and the economy's response | Any tax change | As now: a labeled range, never in totals | Round 2's F5 |

## Part 3. Working backwards: what the app and models must expose

### The lever registry

One new table, `models/data/budget/levers.csv` (with a builder and a check), read by the app's builder and nothing else, so it can't move a booked figure. One row per parameter:

| Column | What it holds | Example |
| --- | --- | --- |
| `lever_id`, `param_id` | Stable IDs | `FAM-1`, `amount_6_17` |
| `name`, `plain`, `synonyms` | What a person would call it | "Child benefit, a month per child 6-17"; "child tax credit; CTC; AFA" |
| `area` | The plan area for browsing | families and children |
| `unit`, `plan_value`, `current_law_value`, `min`, `max`, `step` | The numbers | $ a month, 300, 183 (the credit ÷ 12), 200, 450, 10 |
| `indexed` | How it grows | CPI-U from 2024, $10 steps |
| `moves` | The booked rows it reaches, each with its share | `FAM-1` outlays 1.0, `FAM-1` receipts 1.0, `FAM-1E` 1.0 |
| `response` | How a change becomes a path: `shift` (start year), `stretch` (ramp), `per_unit` (figure × units × the line's shape), `scale_booked` (fraction of the booked change), `runs` (household model at stored points), `none` | `per_unit` |
| `per_unit`, `per_unit_basis` | The figure and where it comes from | (illustration) about $0.55B a year per $10 a month, from one household-model run |
| `badge` | live-exact, live-estimate, full-run, not-modeled | live-estimate |
| `incidence_key` | The D3 key for the fifths | `F1` |
| `source` | DEC, dossier and model that set the plan value | `DEC-2026-11-12-06`; `dossiers/secure-floor/`; `rules.afa_child_benefit` |

Where the numbers come from, all already in the repository:
- **Start and ramp:** `models/data/budget/provisions.csv` and `models/data/inputs/fiscal-profiles.csv` for every bill.
- **Per-point taxes and linked lines:** `models/tools/financing-protection/packages.py` (`opt_vat`, `opt_g11_tiers`, `opt_fold_broad_points`, `opt_education_rate`, `opt_stack_cap`, the VAT's and HCU's per-point constants); `settlement.json` params; S23's booked $95B a point; CBO's option 64 for the corporate rate (already in the app).
- **Benefit amounts, thresholds and phase-outs:** the household model's `rules.py` (FAM-1's $300/$360 and $150K/$400K lines, INC-1's tiers, INC-3's exclusions, INC-4's credit) and `parameters.csv` for current law. These are written as constants inside functions today; step 6 lifts them into parameters.
- **Incidence keys:** `models/data/inputs/incidence-rows.csv` and `incidence-keys.csv`, with the household model's measured keys (`keys.csv`).

### The ranked build plan

Each step ships as its own PR, keeps "no edits = the booked plan" exactly (tested), and moves **no booked figure**: the levers act only on the page's scenario, and the booked plan's values are what each lever starts at. The only figures any step can move are those Espen produces by editing in the app. Sizes: S about a day of agent work, M two to three, L a week. Tiers are the standards' (Standard for work to a written spec, Most capable where model design is involved).

| Step | What | Delivers for Espen | Needs | Size, tier | Booked figures it can move |
| --- | --- | --- | --- | --- | --- |
| **1. The lever registry, first 25 levers** | `levers.csv`, its builder and check (every `moves` row exists in the booked plan; every plan value matches its booked source; ranges hold the plan value); levers for the plan's largest and most asked-about policies: start and ramp for every bill line; VAT rate and rebate; surtax points; corporate rate; payroll rates; G11's band and tier; the education fund's rate; the child benefit amounts; Pell's maximum; SNAP's deduction; paid leave's start; INC-1's upper tier amount | Nothing visible yet; the base for everything after | Data already in the repository | M, Most capable | None |
| **2. The lever card** | The app reads the registry; a lever opens as a card of its numbers with badges, linked lines move together, percent-of-path stays as "change the money directly"; one lever per line, conflicts named | Tasks 1-3 in plain numbers; the VAT's rebate follows | Step 1 | M, Standard | None |
| **3. One search across everything** | Word-edge matching, synonyms from the registry, levers first, a browse list by plan area; the presentation lines hidden behind their bill; FAM-1E and other timing rows folded into their policy | Finding a lever without knowing the tab | Step 1 | S, Standard | None |
| **4. Defense and agency titles** | Program groups by appropriation title, built from account names (military personnel, O&M, procurement, RDT&E, construction and housing), the same for other large agencies where titles are regular (VA, HHS discretionary) | Task 4 in one edit | The ledger | S, Standard | None |
| **5. Who gains and who pays, and the goals table** | The result shows the six goals, badged; fifths in dollars from each lever's incidence key; A2 as an estimate where a lever has a key, B3 and F2 as "full run" | The distributional half of every task | Incidence keys | M, Most capable | None |
| **6. The balancer** | "What else must give?": solve for any per-unit lever's size that holds FY2056 debt (or meets the goal), then fill its card | Task 3's second half | Steps 1-2 | S, Standard | None |
| **7. Thresholds through the household model, and "ask for a full run"** | Lift FAM-1's, INC-1's and the surtax's thresholds and amounts in `rules.py` into parameters (current law and plan values unchanged, results byte for byte the same); the app's builder stores a few runs per threshold lever; "ask for a full run" writes a request the lead picks up and answers by running `run.py --reform` and the household model and writing results to the app's store | Phase-out and eligibility levers; A2, B3, F2 for any scenario without pasting files | Household model; the app's store | L, Most capable | None (the refactor's test is that every result is unchanged) |
| **8. Top-income thresholds** | IRS Statistics of Income tables of income by size of AGI (tables 1.1 and 1.4, public) as library sources, a small model of income above a line grown to each year, the stack note's elasticity range; thresholds for the surtax, C43 and HS3 as levers, badged estimate | Task 5 | New data and evidence entries | L, Most capable | None |

Order of value: steps 1-3 turn the app from a path editor into a policy editor and answer tasks 1-3; step 4 answers task 4 and is small; step 5 shows the goals and households Espen cares about; steps 6-8 add depth. Steps 2, 3 and 4 can run in parallel once step 1 has merged.

### What stays out of this round

- The fund-paid and locked lines' treatment (decided, `DEC-2026-12-06-09`); the health plan shown gross (`DEC-2026-12-01-25`, waiting on the health booking's export); the rate case's inflation half (F9).
- Live household effects inside the page. The household model needs the CPS and 30 seconds of Python; the page can show stored runs and per-unit estimates, not run it.
- Any lever that writes back to the plan. A scenario reaches the plan only through a memo, a `DEC-` entry and a tier-3 booking (`CONTRACT.md` part 3).

## Part 4. Questions for Espen

1. **Should the app's main way of working become "find a policy and change its numbers"**, with today's percent edits kept as a fallback? *Recommended: yes.*
2. **Is it all right for some numbers to be estimates, as long as each is labeled** (a yellow "estimate" badge), rather than showing only what the page can compute exactly? *Recommended: yes; the alternative leaves most benefit amounts out.*
3. **Which levers first?** The first 25 cover the plan's biggest taxes, every program's start year, the child benefit, Pell, SNAP and paid leave. *Recommended: start there; tell us any lever you most want added.*
4. **Should "Ask for a full run" send scenarios to a Claude session automatically** (a scheduled check every few hours), so A2, B3 and F2 update without you pasting files? *Recommended: yes, checked by the lead's existing safety-net task, no new session.*
5. **Is bringing in IRS income-by-size data worth a week (step 8)** so top-income thresholds like "$2M" can be tried? *Recommended: yes, but last, after steps 1-6.*

## What this PR changes

Two new files: this note and the mockup beside it. No app, model, data, input or booked figure changes.
