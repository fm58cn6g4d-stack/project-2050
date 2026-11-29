# Strategic review: recommendations and progress

Role: the working recommendation register and handoff for Espen's strategic review. Status: proposals and work tracking, not adopted policy. Owner: Codex interim lead `interim-lead-root-2026-11-28`, authorized by Espen in chat while Claude is unavailable until Monday morning, November 30. Current-main authority remains `charter/STANDARDS.md` and `charter/decisions.md`; Espen retains all commitment decisions.

## Reporting priority

Espen explained that incremental general-fund reporting had led them to believe the whole federal budget ran surpluses. They asked for a clear whole-budget picture to support policy decisions. R01 addresses presentation and accounting scope, not a change to fiscal inputs or the adopted debt goal. The annual federal deficit, primary balance and incremental general-fund margin must always be identified separately.

## Inherited work and current priority

- **SS-1 completion merged in #520:** the saved `claude/ss1-donut` branch at `c4ebf55dcd013d8d5f152b641abd2b37b1063c1d` was recovered, audited and completed. Changelogs, recorded runs, settlement text, separate household key, external cash/projection reconciliation, focused regressions, toolkit reassessment, full checks and separate-session review are complete. Read the PR and the completion scope below, rather than repeating the saved worker's unfinished list.
- **Pinned SS-1 audit:** [the audit](notes/ss1-completion-audit.md) preserves the independent examination of the inherited branch and its omitted direct paths; it is provenance, not the final projection. #520 resolves those findings. VAT remains 2.88%; diagnostic 2.97% supersedes the incomplete saved 2.81% solve. No Social Security payroll revenue diversion is authorized.
- **Chat-analysis coverage:** [the archive index](notes/chat-analysis/README.md) maps the original 21 recommendations, calculation methods, data, resource proxy, widgets and local patch to their durable files and current replacements. R22–R24 extend the original register. Historical exhibits are explicitly superseded where appropriate; earnings/national-income shares remain unfinished.
- **Front-door re-pin:** #516 asks for `build_day.py --pin <merge commit>` after merge, with the anchor lock and preview rebuilt. Public release still requires Espen's review. Fix reporting scope before advancing misleading public claims.
- **Small fixes:** retain the board's day-page test wiring, stale clean-power cost text, MOD-immigration contribution-rate/income-share mix-up, agenda status fixes, and dynamic double-counting notes. Changes to adopted inputs or `.github/` use their tier-3 route; do not combine them silently with reporting work.

## Recommendation register

Status distinguishes a recommendation from authorization to adopt it. All rows are owned by the interim lead for triage; a future worker receives a bounded brief. Implementation links, validation and next actions belong in the relevant PR and this register.

| ID | Recommendation / deliverable | Status | Next action |
| --- | --- | --- | --- |
| R01 | Annual whole-federal-budget current law / booked plan / difference: revenue, primary spending and balance, interest, total spending, deficit, public debt, dollars and GDP shares | Merged in #517 and #521; refreshed with #520 | Report and CSV generated; refresh from each new numerical booking and validate signs, GDP denominators and provenance |
| R02 | Reconcile stale financing, housing and care summaries | Partly done: board and settlement opening | Continue the dossier audit; identify current adopted commitment before rewriting each summary; historical options stay explicitly historical |
| R03 | 2029–32 legislative and household-delivery sequence | Queued | Include narrow-majority, procedural-failure and later-loss-of-control branches; distinguish enactment and delivery |
| R04 | Complete household incidence for omitted adopted provisions | Queued | Transportation taxes and latest housing change first; reconcile every adopted line before claiming completeness |
| R05 | Separate earnings, disposable cash and service-inclusive resources; before/after quintile distributions | Queued | Define denominators and populations; do not treat the prior income-equivalent overlay as earnings or national-income shares |
| R06 | Subgroup winners/losers and household cash flow by year | Queued | Include childless workers, retirees, renters, rural households and income shocks |
| R07 | Compare smaller/later VAT, lower household health contributions, debt endpoints and bounded early delivery | Analysis only | Prior mechanical illustrations hold GDP/rates fixed; reproduce against current main and jointly stress before any decision |
| R08 | Price temporary leave/education contribution bridges | Analysis only | Preserve services and reserves; account for offsets and rate responses; the illustrative $300B envelope is not adopted |
| R09 | Review first health wave and later transition of already-insured children | Queued | Reprice contributions and compensation as well as coverage costs; maintain prompt uninsured-child coverage |
| R10 | Health continuity and overlapping premiums/contributions | Queued | Trace transition cohorts and identify actual net double-payment cases rather than assume them |
| R11 | Later additional household fuel taxes with repair/transit bridge | Queued | Price the bridge and household incidence; keep maintenance and service delivery funded |
| R12 | Faster wage floor and earlier childless-worker assistance | Queued | Compare current path with $12 initially / $17 by 2033 as an option; assess prices, employment and small businesses |
| R13 | Combined health, child-care, home-care and agency implementation capacity | Queued | Identify shared workforce/system bottlenecks and continuity measures; sequence lower-priority expansions |
| R14 | Housing/clean-power supply, unmet need, emissions and affordability | Queued | Compare funded reach with promises; price options that change outcomes |
| R15 | Early democratic/labor institutions; delivery-focused competition, innovation and small-business agenda | Queued | Protect enabling institutions and scope new work around concrete bottlenecks |
| R16 | No-later-VAT, legal/revenue-loss and health-cost contingencies | Queued | Apply joint downside tests; name financing and commitment choices without weakening D3/D4 |
| R17 | VAT rebate response to current income shocks and household size | Queued | Compare burden and cost of current-income updates and phase-out alternatives |
| R18 | Compact Espen decision batch and Monday handoff | Initial handoff prepared; later decision batch queued | Espen now sets the November 30 hand-back target at 2 a.m. ET (07:00 UTC); preserve the earlier reported 07:30 UTC trigger as unverified schedule metadata, not the target; hand back current queue and model scopes |
| R19 | Practitioner and affected-person scrutiny before a full public release | Queued | Prepare review questions and material; do not contact anyone without Espen's authorization |
| R20 | Joint tax-stack, avoidance, legal and administrative review | Queued | Assess actual yield and incidence across corporate, wealth, capital, payroll and income taxes; do not assume additional top-rate increases yield their headline amounts |
| R21 | A few measurable first-term outcomes and household delivery targets | Queued | Use `charter/outcomes.md`; propose targets tied to bank accounts, service access and worker power for Espen to decide, rather than inventing commitments |
| R22 | Complete the FY2029/FY2030 governing-budget bridge, including increases to existing programs | Governing sequence/cash scenarios merged; child-cost basis audited; booking/allocation pending | See [child-cost reconciliation](notes/fy2029-child-reconciliation.md) and [FY2029 coverage review](notes/fy2029-coverage-review.md); distinguish adopted-but-unbooked cash, new acceleration choices, and additional appropriations above baseline; do not read the booked $5B advance as a completed first-year budget |
| R23 | Distinguish debt held by the public from gross federal debt | Public debt is explicitly labeled; gross-debt reconciliation queued | The user asked for total debt. Add gross debt only after reconciling all intragovernmental holdings; do not relabel public debt or add selected fund reserves as if they were the entire difference |
| R24 | Full federal appropriations/outlays and detailed-revenue integration, with an interactive policy-overlay explorer | Requested by Espen; scoped, implementation queued | [Implementation brief](notes/federal-budget-integration.md): reconcile actual/enacted/projected baseline detail, layer policy changes without double counting, and show annual/selectable-decade totals; begin with R22, then full model and interface |

## Validation and boundaries

- **R22 validation:** PR #518 at `2ca2c3dd4368a1accd6991ceac5d4b9141e16450` has a refreshed separate-session review. Full implementation checks and all 14 focused cash tests pass; the last report/source-hash clarification reran the focused suite. The reviewer caught and verified fixes for the health count year and duplicate administration, including regressions that make each new test fail. Existing canonical numerical outputs remain unchanged. The new JSON/Markdown are unbooked working estimates, not a completed/adopted FY2029 budget.
- **R22 current direction:** merged decision PR #518 records Espen’s retained 2028 R1 slot, fall-2028 CR followed by full-year FY2029 appropriations, and child/ACA credits immediately on passage in 2029. The immediate-start audit also found enactment-effective Medicaid repeal missing from FY2029 cash. The former 2030 child start is superseded by this new instruction. The working cash tool now prices credit/restoration timing and optional appropriation envelopes; macro/micro calibration, tax/claims mechanics, representative-cohort limits and program allocations remain explicit before booking. Old booked numeric outputs do not include these estimates.
- **Publication and review complete:** #517–#521 are remotely verified merged. #520 merged at `a8aed4a6894283571f7d2fd69ef47af24c2ca054`; #521 merged at `c65f395770b24ae69038c16cb6fb7bc9d0774f7a`. Full author checks and distinct-session review evidence are preserved in those PRs. #521's final main merge preserved the reviewed tree and feature diff; the gate accepted carryover, final CI passed, and the merge was verified remotely. R01 is reporting only; #520 is the separate numerical booking.

- Earlier chat analysis at `b41ab8ad` checked audit sums, budget identities and mechanical debt comparisons, but did not rerun the full repository suite. It was not a new score or an adopted financing revision.
- The income-equivalent overlay combined midpoint expanded cash income with decade-average net valued benefits. It was explicitly not earnings, standard after-tax income, or shares of all national income; do not promote it into a canonical result.
- R01 is reporting only. No adopted tax rate, benefit, spending envelope, D3/D4 rule or debt target changes with it.
- Espen explicitly directs separate Codex author/reviewer session IDs. The second session has reviewed #517, #518 and #519. Governance #519 is remotely verified merged at `a35128243ecbae85d2f52179f4bee31c669f7416`; distinct Codex author/reviewer sessions now count under the machine policy. Same-session approval is never allowed. Preserve integration/head checks, owners and human-only labels; do not treat a posted verdict as proof the gate accepted it.
- The old scheduled reviewer/coworker automation remains disabled. No continuing schedule has been created by this register.
- **Claims:** bounded claims and completion/release comments are in #517 (tracking), #518 (cash work) and #519 (governance). Consult those current comments before new writing; completed work does not reserve paths indefinitely. The earlier publication blocker is resolved.

## Next working sequence

1. #517–#522 are verified merged. Keep the current reports and archive index visible. Record R24’s full-budget explorer scope; do not reopen completed SS-1, borrowing or archival work.
2. Reconcile R22's cash assumptions and allocate FY2029 existing-program options; the reviewed working estimates already trace carryover, interest and debt. Audit already-decided early receipts without inventing offsets. Book adopted early relief through all affected accounts once; preserve explicit warnings until complete.
3. Triage inherited small fixes, separating policy/CI inputs from wording-only maintenance.
4. Complete R04–R06 before asking Espen to choose a financing or governing-sequence revision.
5. Present R07–R17 in bounded decision memos; carry adopted decisions through the normal approval route.
6. Advance R24’s staged account/revenue integration and explorer alongside the established toolkit sequence. Its first-year foundation uses R22; a complete explorer is not a prerequisite for delivering or booking already-authorized relief.


### SS-1 completion update

PR #520 preserves the saved worker commit and completes the fiscal/projection trace and separate household key. Three adopted OASDI external cash effects were missing from the integrated budget; HX receipts were present and must not be duplicated. The corrected FY2056 debt ratio is 110.2%, above the unchanged 110% target. VAT stays 2.88%; the 2.97% re-solve is diagnostic only, superseding the saved incomplete 2.81% solve. Integrated OASDI reserves last through 2100 but fail the unchanged conservative sustainability test. Carry these corrected scopes into R07 and later strategic choices; do not use the former donut-only debt improvement as fiscal room. R22 cash scenarios have been refreshed against this corrected baseline but remain unbooked; resolve their stated assumptions before adoption. R04–R06, including the distinction between earnings and net resources, remain open.


### Annual borrowing reconciliation

Espen asked whether the general-fund primary margin reduces that year’s borrowing. The current model already counts it once: net interest minus the whole-government primary balance equals the overall deficit. A 28-year check reconciles the current-law deficit plus incremental GF primary change, other primary effects/reclassifications and the interest change to the plan deficit, and reconciles public-debt growth using CBO’s retained stock-flow adjustment. Merged #521 makes that bridge explicit and rejects double subtraction; its other-primary line is transparently a reconciliation residual, not a new independent fund score. The registered fiscal outputs are unchanged.
