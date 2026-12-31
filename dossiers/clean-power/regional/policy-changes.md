# Policy changes from the regional grid design

Role: the record of Espen's five answers on the regional design (`README.md`, part 7), as exact changes to Project 2050 policy. Status: **answered by Espen, December 23, 2026; entered in `charter/decisions.md` as `DEC-2026-12-23-01` to `-05` (#760) and in `4-specification.md` (#768).** Those two files are canonical; where this record and they differ, they stand.

**Espen's words** (December 23, 2026, session `session_01UQzgBv5h5KpyDPdK7Ljbza`, answering "Questions for you: I recommend yes on all five"): "Yes to all, but if those are changes to project 2050 policy plans, write them up clearly and specifically for the record."

They are changes to policy. In short:

| # | Decision | Provision | Kind of change |
| --- | --- | --- | --- |
| 1 | The 35 GW minimum for lines between regions favors Texas's borders and Midwest-PJM | `CLI-6A.01` | Amended |
| 2 | One-queue, fixed-fee interconnection reaches the Southeast and the rest of the West, with no forced market | `CLI-6A.04` | **New** |
| 3 | Texas gets an offer, not a mandate | `CLI-10.04`; `CLI-6A.03`, `CLI-10.03` | **New**, and two amended |
| 4 | The large-load rule adds only what BAAJA lacks for data centers | `CLI-6A.03` | Amended |
| 5 | The permit-damages fix is rewritten for the signed law | `CLI-3A.03`; `CLI-3A.04` | Rewritten; retired |

**How to read this page.** Each part separates what Espen **decided** (the question they said yes to) from **working choices**, which I filled in so the text could be exact. Working choices can change without reopening the decision. "The act" is the clean power and climate act (regular order, 2029-30). BAAJA is P.L. 119-155 [SRC-4622].

**What does not change:** the clean standard (`CLI-3A.01`: 80% by 2035, 100% by 2040), the 70% planning figure, the money in `CLI-10G.01` and `CLI-10.01`, and every booked figure.

## 1. The transfer minimum goes where it pays (`CLI-6A.01`, amended)

**Decided.** Keep the 35 GW total. Weight it toward Texas's borders and Midwest-PJM instead of following NERC's list pair by pair. Amends `DEC-2026-11-13-06` (memo 4 part 1 B) on this point.

**Current text.** "A statutory minimum transfer capability between neighboring regions, starting from NERC's 2024 study's 35 GW of added capability, with FERC enforcing the schedule and planning it where regions do not file"

**New text.** "A statutory minimum of 35 GW of added transfer capability between neighboring regions by the end of 2040, the total in NERC's 2024 study. **About 20 GW is on the borders between ERCOT and its neighbors,** available only as Texas accepts the offer in CLI-10.04. **The other 15 GW is outside Texas, at least 8 GW of it between the Midwest (MISO) and the Mid-Atlantic (PJM),** and the rest on the other pairs in NERC's study, chosen for storm reliability. FERC may raise Midwest-PJM to 12-20 GW by 2040 where joint plans show that customers benefit. If Texas has not accepted by the offer's deadline, FERC reassigns the 20 GW to other pairs that pass the same test. FERC enforces the schedule. Where regions file no joint plan, or an inadequate one, FERC writes it. Costs follow BAAJA's rule: customers who get no benefit, or a trivial one, are not charged"

- **Working choices:** the 2040 date, the 8 GW Midwest-PJM floor, and FERC's reassignment.
- **Why a statute is still needed.** BAAJA requires joint planning but sets no minimum. If regions don't file, it lets FERC grant up to six more months and provides no backup planner [SRC-4622, §2103, new FPA 225(j)].
- **Tested.** In the regional check for 2040, this layout leaves 10 GW of new gas plants to build, against 20 GW with NERC's list (27.6 GW of it falls between the check's regions, so it is also smaller) and 44 GW with no new lines. It saves about $3 billion a year. If lines cost twice as much, the check would build only 18 GW, so FERC should test each line's cost (`results.md`). *(December 30, 2026, on the plan as booked in `MOD-energy` 0.8.0: almost none, 13 GW and 38 GW; it saves about $3.5 billion a year. See `results.md`.)*
- **What is given up.** NERC's own list has about 15 GW on Texas's borders and about 20 elsewhere. Moving 5 GW means some smaller pairs on it lose their guaranteed minimum.
- **Agency:** FERC; NERC. **Vehicle:** the act. **Cost:** none booked; FERC is fee-funded.

## 2. Faster interconnection where BAAJA doesn't reach (`CLI-6A.04`, new)

**Decided.** Extend BAAJA's one-queue, fixed-fee process to the Southeast and the West outside California's grid operator, through an independent planner, without requiring a regional market.

**Current text.** None. BAAJA §2106 covers only a "Transmission Organization," such as PJM or MISO. §2110 asks other utilities only to use better software for their queues.

**New text.** "Within 12 months of enactment, FERC requires every transmission provider outside a Transmission Organization to join a regional interconnection and transmission plan that meets BAAJA §2106's standards: a joint 20-year look at lines and generation; published connection points; an upfront, fixed fee per megawatt; one queue with a single decision point; and nonrefundable deposits that deter speculative projects. The plan is run by a planner independent of any company that owns generation in the region. Regions file within two years of enactment and redo the plan at least every two years. If a region does not file, FERC appoints the planner. TVA, Bonneville and WAPA take part under the same terms as in BAAJA §2103. State, city and most cooperative utilities may join and are not required to. **Nothing here requires a utility to join a regional transmission organization or an energy market, or changes a state's authority over which plants its utilities build.** ERCOT is not covered"

- **Working choices:** the 12-month and two-year deadlines (matched to BAAJA's), the independence test, and FERC's appointment power.
- **Main risk.** Utilities and some state commissions there will oppose it, and may argue that the planner intrudes on state resource planning. The last sentences answer that.
- **Agency:** FERC; TVA, Bonneville and WAPA in their areas. **Vehicle:** the act. **Cost:** none booked; planners are paid through transmission rates.

## 3. An offer to Texas (`CLI-10.04`, new; `CLI-6A.03` and `CLI-10.03` amended)

**Decided.** Federal money for two-way lines to Texas, while Texas keeps control of its grid. No mandate. If Texas refuses, the money goes to the Midwest-PJM-New York lines.

**New text.** "**The Texas offer.** DOE may use the grid tranches (CLI-10G.01, CLI-10.01) for lines between ERCOT and its neighbors if: (a) the line can carry power both ways, in storms as well as ordinary hours; (b) it is open to all users on equal terms; (c) Texas's utility commission approves the Texas part and how its Texas share is paid for; and (d) large loads in ERCOT meet CLI-6A.03. **Building, using or trading over such a line does not make ERCOT, or any utility in it, subject to FERC's jurisdiction for any other purpose.** The offer is open for 18 months after enactment. Money held for it and not committed by then goes to lines between the Midwest, the Mid-Atlantic and New York"

- **Working choices:** the four conditions' wording, the 18 months, and lines paid for by loans and capacity contracts first, grants last.
- **Legal footing.** Current law already says that obeying FERC interconnection and wheeling orders doesn't make a utility subject to FERC for anything else (16 U.S.C. 824(b)(2)). BAAJA leaves ERCOT out of federal siting and planning. The act would state the same promise for these lines.
- **`CLI-10.03`, amended:** "ties between ERCOT and its neighbors stay on the list, sited in Texas under Texas law" gains "and only on the terms of CLI-10.04". Lines wholly inside ERCOT stay off the list, as now (`DEC-2026-11-13-10`).
- **`CLI-6A.03`, amended:** the act no longer "directs" Texas's utility commission. Applying the rule becomes a condition Texas accepts with the money (part 4).
- **Say openly:** in the check, the lines raise Texas's wholesale energy price by about 5% in 2040 because it sells more, and cut its new gas plants from 44 GW to 10. If Texas refuses, the national clean share barely changes (88.1% against 88.5%) and costs rise about $2 billion a year. *(December 30, 2026, on the plan as booked: the lines no longer raise Texas's price at 35 GW, and cut its new gas plants from 38 GW to almost none; if Texas refuses, 88.0% against 88.6%.)*
- **Agency:** DOE; the Public Utility Commission of Texas. **Vehicle:** the act. **Cost:** none new; it uses money already booked.

## 4. Data centers bring clean power or go first (`CLI-6A.03`, amended)

**Decided.** For data centers, add only what BAAJA lacks: bring new clean supply, or agree to be turned down first. Keep the current cost rule for other large loads. Amends `DEC-2026-11-13-07`, point 10.

**Current text.** "A new load of 20 MW or more, or new service of that size at an existing large load, pays for the generation capacity and the wires its connection requires, under tariffs the state commission or FERC approves, in every market. In ERCOT … the act directs the Public Utility Commission of Texas to apply the same rule … Other customers' rates may not carry those costs"

**New text.** "**(a) Large loads other than data centers.** A new load of 20 MW or more, or new service of that size at an existing large load, pays for the generation capacity and the wires its connection requires, under tariffs the state commission or FERC approves. Other customers' rates may not carry those costs. **(b) Data centers.** BAAJA §2107 already bars shifting their costs to other customers, and stays. In addition, a utility may take **firm** transmission service for a new computational load site of 20 MW or more only for the part that is matched by new clean supply: clean as CLI-3A.01 defines it, new since the load applied, deliverable in the same region, and enough to cover the load in the region's tightest hours. The rest takes **interruptible** service. It is turned down before any household or other firm customer, by up to all of it, and the site must show that it can do so. **(c) Who decides.** The duty falls on the utility taking wholesale transmission service. The state decides how the utility meets it with its own customers, and may be stricter. **(d) Backup power.** Diesel generators may not be the way a site meets (b) except in a declared grid emergency. **(e) Texas.** ERCOT loads are covered only as a condition of the money in CLI-10.04"

- **Working choices:** the 20 MW size for (b), the matching test, and all of (d).
- **Why it is written this way.** States may already require either condition; BAAJA confirms it but doesn't require it [SRC-4622, §2107, new FPA 229(c)(1)(D)-(E)]. On October 9, 2026 FERC rejected PJM's own version, finding that it appeared to regulate retail customers, which federal law leaves to the states [SRC-4649]. So the act puts the duty on the wholesale customer and gives FERC clear authority.
- **Tested: the two halves do different jobs.** In Texas, letting half of the new large load be turned down first cuts new gas plants from 49 GW to 28 by 2035, because those plants are storm backup. In PJM it saves none, because PJM is short of year-round energy. There, new clean supply does the work: if data centers grow fast, it cuts new gas from 50 GW to 29 (`results.md`). The rule needs both.
- **Why "by up to all of it".** A 2026 EPRI-led study finds that 50 GW of flexible load would lose under 0.1% of its yearly energy, but in most regions would have to drop by more than 90% in at least one hour [SRC-4650].
- **Agency:** FERC; state commissions; the Public Utility Commission of Texas under CLI-10.04. **Vehicle:** the act. **Cost:** none booked.

## 5. Permit damages, rewritten for the signed law (`CLI-3A.03`, rewritten; `CLI-3A.04`, retired)

**Decided.** Cap damages under both of BAAJA's sections, and protect the clean standard. Amends `DEC-2026-11-13-06` (memo 4 part 2 A) now that the package is law.

**What the law says now.**

| Section | When it applies | What it pays, from the Judgment Fund, with no appropriation |
| --- | --- | --- |
| §1401 | An agency interferes with a project that has its permits | Delay costs and legal fees; for bad faith, another 25-50% of what the project has spent |
| §1402 | An agency denies permits in bad faith, or delays them, as part of a pattern against one type of project | Economic damages and legal fees, plus 50-100% of the project's **expected construction cost** |

Both protect coal, oil and gas projects as well as wind and solar. Neither has a dollar limit.

**New text.** "**BAAJA's permit protections stay, with limits.** *What stays:* the bar on revoking permits, reinstatement by a court, the court-order requirement, legal fees, and BAAJA's transmission siting and faster reviews. *What is protected:* for both sections, the clean electricity standard, an emissions standard, a planned retirement, or a rule under this act that applies to a whole class of projects is not interference, bad faith or a pattern of disparate treatment. *The cap:* all money damages under §§1401 and 1402 together, other than legal fees, are limited to the lesser of 10% of what the project has actually spent or $100 million, per project per year. Anything above that needs an appropriation. *Timing:* the cap applies to agency actions taken after enactment"

- **Working choices:** the cap's size (carried over from the current text), counting §1402 on money actually spent, and the timing.
- **The protection is a clarification for §1401.** That section already exempts action "taken pursuant to any applicable law or regulation" [§1401(b)(1)(F)]. §1402 has no such line, so the change matters most there.
- **The trade-off.** The same cap would limit what wind and solar developers could collect from a hostile administration later. They keep the stronger remedy, a court order putting the permit back.
- **`CLI-3A.04` is retired.** It applied only if the package failed. BAAJA supplies its pieces: FERC siting without a DOE corridor (§2101), review deadlines (§1403) and a 150-day window for court challenges.
- **Agency:** DOJ (the Judgment Fund); the permitting agencies. **Vehicle:** the act. **Cost:** none booked; it lowers a contingent cost (`6-cost.md`, "Permit-certainty damages").

## 6. What must change in the canonical files

| File | Change |
| --- | --- |
| `charter/decisions.md` | Five entries, below |
| `dossiers/clean-power/4-specification.md` | New text for `CLI-3A.03`, `CLI-6A.01`, `CLI-6A.03`; new rows `CLI-6A.04`, `CLI-10.04`; `CLI-3A.04` marked retired; `CLI-10.03`'s "if the permitting bill is enacted … if it is not" passage settled to the enacted case |
| `dossiers/clean-power/tools/build_provisions.py`, `provisions.json` | Add the two new IDs to the vehicle map (the act), drop `CLI-3A.04`, rebuild |
| `5-delivery.md`, `6-cost.md`, `7-validation.md`, `8-change-our-minds.md` | Remove the "if the package becomes law" branches; add the Texas offer's 18-month date |
| `dossiers/foundations/notes/climate-bills-analysis.md` | Rows 401, 403, 404, 501, 502 |
| `agenda/agenda.csv` | `CLI-3A`, `CLI-6A`: cite the new entries |
| `evidence.json` | Entries for the sources cited here |

The clean-power specification is also next in the climate clean-up (`DEC-2026-12-22-12`), so one session should make both sets of edits.

**Entries in the decision log** (`charter/decisions.md`, #760):

| ID | Date | Decision | Where |
| --- | --- | --- | --- |
| DEC-2026-12-23-01 | 2026-12-23 | **The 35 GW interregional minimum (CLI-6A.01) favors Texas's borders (about 20 GW) and Midwest-PJM, instead of NERC's list pair by pair.** FERC may raise Midwest-PJM to 12-20 GW by 2040. Amends `DEC-2026-11-13-06` on this point. Espen: "Yes to all" | `dossiers/clean-power/regional/policy-changes.md`, part 1 |
| DEC-2026-12-23-02 | 2026-12-23 | **BAAJA's one-queue, fixed-fee interconnection extends to the Southeast and the non-RTO West (new CLI-6A.04),** through an independent planner, with no RTO or market required. Espen: "Yes to all" | the same, part 2 |
| DEC-2026-12-23-03 | 2026-12-23 | **Texas gets an offer, not a mandate (new CLI-10.04):** federal money for two-way lines, and ERCOT stays outside FERC's jurisdiction. If Texas refuses, the money goes to Midwest-PJM-New York lines. Espen: "Yes to all" | the same, part 3 |
| DEC-2026-12-23-04 | 2026-12-23 | **For data centers, the large-load rule (CLI-6A.03) adds only what BAAJA lacks: new clean supply, or being turned down first.** The cost rule stays for other loads of 20 MW or more. Amends `DEC-2026-11-13-07`, point 10. Espen: "Yes to all" | the same, part 4 |
| DEC-2026-12-23-05 | 2026-12-23 | **The permit-damages fix (CLI-3A.03) is rewritten for P.L. 119-155:** damages under §§1401 and 1402 are capped, and the clean standard and planned retirements are protected. CLI-3A.04 is retired. Amends `DEC-2026-11-13-06` on this point. Espen: "Yes to all" | the same, part 5 |
