# Strategic review: recommendations and progress

Role: the working recommendation register and handoff for Espen's strategic review. Status: proposals and work tracking, not adopted policy. Owner: Codex interim lead `interim-lead-root-2026-11-28`, authorized by Espen in chat while Claude is unavailable until Monday morning, November 30. Current-main authority remains `charter/STANDARDS.md` and `charter/decisions.md`; Espen retains all commitment decisions.

## Reporting priority

Espen explained that incremental general-fund reporting had led them to believe the whole federal budget ran surpluses. They asked for a clear whole-budget picture to support policy decisions. R01 addresses presentation and accounting scope, not a change to fiscal inputs or the adopted debt goal. The annual federal deficit, primary balance and incremental general-fund margin must always be identified separately.

## Inherited work comes first

- **SS-1 donut closure from 2031:** PRs #515 and #516 explicitly defer this to its own PR after G24 B is booked. #515 attributes the instruction to Espen on November 27, about 05:05 UTC. It affects the funds engine, recovery-budget tax offset and benefits, ledger SS-1 ranges and household key `above250k_wages`. No closure change is on main `b41ab8ad114eb294cba8b1868dbf5230616c61ac`. The prior 2093 depletion result is not a post-closure estimate. Before editing, recover the exact instruction and any unmerged branch work; then carry the decision and complete booking through the normal tier-3 route. Never divert Social Security payroll revenue or claim a joint SSA score.
- **SS-1 handoff audit completed (read-only):** the current spec is 12.4% above unindexed $250K from 2031 with a 2% credit, naturally closing the gap in 2034. No later closure entry is in `charter/decisions.md`; branch-name searches are not exhaustive. `funds-model.py` computes receipts above `max(threshold, current-law cap)` but its credit-cost path does not depend on that threshold, so a threshold-only edit would omit the changed early credit cost. Also `above250k_wages` is shared with HCA/HCAg's Medicare-tax fold-in: add a distinct SS earnings-above-current-law-cap key rather than repurposing it globally. Next task must preserve the existing credit unless Espen decides otherwise, reconcile its incremental cost, update the SS-only ledger/key and offset, then rebuild every account. Evidence paths: `dossiers/secure-floor/4-specification.md` SS-1.01, `models/data/inputs/funds-ss-provisions.csv`, `models/tools/budget/engine/funds-model.py` `earn_base`/`make_ss`, and `models/tools/household/keys.csv`.
- **Front-door re-pin:** #516 asks for `build_day.py --pin <merge commit>` after merge, with the anchor lock and preview rebuilt. Public release still requires Espen's review. Fix reporting scope before advancing misleading public claims.
- **Small fixes:** retain the board's day-page test wiring, stale clean-power cost text, MOD-immigration contribution-rate/income-share mix-up, agenda status fixes, and dynamic double-counting notes. Changes to adopted inputs or `.github/` use their tier-3 route; do not combine them silently with reporting work.

## Recommendation register

Status distinguishes a recommendation from authorization to adopt it. All rows are owned by the interim lead for triage; a future worker receives a bounded brief. Implementation links, validation and next actions belong in the relevant PR and this register.

| ID | Recommendation / deliverable | Status | Next action |
| --- | --- | --- | --- |
| R01 | Annual whole-federal-budget current law / booked plan / difference: revenue, primary spending and balance, interest, total spending, deficit, public debt, dollars and GDP shares | Implemented and validated locally; publication blocked | Report and CSV generated, six focused tests and full repository checks passed; publish when write access returns and obtain eligible independent review |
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
| R18 | Compact Espen decision batch and Monday handoff | Initial handoff prepared; later decision batch queued | Exact Monday hand-back time/timezone pending; publishing blocked; no temporary schedule created |
| R19 | Practitioner and affected-person scrutiny before a full public release | Queued | Prepare review questions and material; do not contact anyone without Espen's authorization |
| R20 | Joint tax-stack, avoidance, legal and administrative review | Queued | Assess actual yield and incidence across corporate, wealth, capital, payroll and income taxes; do not assume additional top-rate increases yield their headline amounts |
| R21 | A few measurable first-term outcomes and household delivery targets | Queued | Use `charter/outcomes.md`; propose targets tied to bank accounts, service access and worker power for Espen to decide, rather than inventing commitments |
| R22 | Complete the FY2029/FY2030 governing-budget bridge, including increases to existing programs | Coverage audit started | See [FY2029 coverage review](notes/fy2029-coverage-review.md); distinguish adopted-but-unbooked cash, new acceleration choices, and additional appropriations above baseline; do not read the booked $5B advance as a completed first-year budget |

## Validation and boundaries

- **R22 finding:** the report uses each year's growing projected nominal GDP, with no plan-induced GDP feedback. FY2029 is explicitly only partly priced in the model card and cash-input register; a complete 2029 governing budget and new program-by-program appropriations choices have not been established. The FAM-1 candidate's old 2029 date must be reconciled to the adopted 2030 start rather than treated as current policy. No fiscal input was changed by this coverage audit.
- **Access diagnosis refreshed:** installation `173884760` already includes `project-2050` and reports the user's push permission, but Git push (including dry-run) and integration writes still return 403. The exact scope/credential failure remains unverified. Inspect the existing installation's permissions/pending updates and connection authorization; do not assume reselecting an already included repository is sufficient.

- **R01 implementation validated:** six focused reporting tests pass; `bash .github/scripts/run-checks.sh` completed with “All checks passed”, no generated-output drift, and 7 toolkit models / 0 errors / 0 warnings. Adopted inputs, recovery-budget JSON/paths and budget/household numerical results are byte-for-byte unchanged against `b41ab8ad`. Subsequent settlement-opening and handoff updates are documentation only. The internal Codex quality check found no reporting-code issues; its stale-board findings were corrected. This is not eligible independent-vendor approval.

- Earlier chat analysis at `b41ab8ad` checked audit sums, budget identities and mechanical debt comparisons, but did not rerun the full repository suite. It was not a new score or an adopted financing revision.
- The income-equivalent overlay combined midpoint expanded cash income with decade-average net valued benefits. It was explicitly not earnings, standard after-tax income, or shares of all national income; do not promote it into a canonical result.
- R01 is reporting only. No adopted tax rate, benefit, spending envelope, D3/D4 rule or debt target changes with it.
- Codex cannot approve Codex-authored work under current merge policy. Eligible independent review is still required; path ownership may require Claude. Prepare reviewable work while Claude is unavailable and preserve the gate.
- The old scheduled reviewer/coworker automation remains disabled. No continuing schedule has been created by this register.
- Initial upstream issue creation and PR-comment claims through the GitHub integration returned HTTP 403; Git push also returned 403. Repository metadata reports the user has push permission, but integration write access could not be verified or recovered. The bounded local claim is November 28, 20:35–21:35 UTC, for the reporting generator, tests, generated report/CSV, rebuild wiring, report links and this register/board. No competing open PRs were present. Record a claim in the task PR when repository writes become available.

## Next working sequence

1. Publish the validated R01 branch/patch when repository write access is restored and obtain eligible independent review. The report is already generated from unchanged booked outputs; do not redo completed implementation or claim it is merged.
2. Recover and complete the inherited SS-1 closure in an isolated task, with all affected accounts and household keys reconciled; refresh R01 after that booking.
3. Triage inherited small fixes, separating policy/CI inputs from wording-only maintenance.
4. Complete R04–R06 before asking Espen to choose a financing or governing-sequence revision.
5. Present R07–R17 in bounded decision memos; carry adopted decisions through the normal approval route.
