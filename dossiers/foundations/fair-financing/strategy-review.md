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
| R02 | Reconcile stale financing, housing and care summaries | Partly done (#326; the settlement's stale parts on `claude/fable-2b-stage5`) | Re-read each dossier summary against the generated figures after R07-R17 books (ledger WS row) |
| R03 | 2029–32 legislative and household-delivery sequence | Partly done: delivery capacity by year in MOD-delivery (#577, #597, #598; `DEC-2026-12-04-15` to `-26`) | One calendar joining MOD-delivery's dates with the bills' enactment dates, after R07-R17 |
| R04 | Complete household incidence for omitted adopted provisions | Done (#540) | — |
| R05 | Separate earnings, disposable cash and service-inclusive resources; before/after quintile distributions | Done (#539, #541, #542) | — |
| R06 | Subgroup winners/losers and household cash flow by year | Done (#541, #542) | — |
| R07 | Compare smaller/later VAT, lower household health contributions, debt endpoints and bounded early delivery | In progress: R07-R17 stage 1 (`DEC-2026-12-04-27`) | Espen chooses among 2-3 debt packages; stage 2 books the chosen one |
| R08 | Price temporary leave/education contribution bridges | In progress inside R07-R17 | As R07 |
| R09 | Review first health wave and later transition of already-insured children | In progress inside R07-R17 | As R07 |
| R10 | Health continuity and overlapping premiums/contributions | Not started | A note tracing who pays twice in 2031-35 |
| R11 | Later additional household fuel taxes with repair/transit bridge | In progress inside R07-R17 | As R07 |
| R12 | Faster wage floor and earlier childless-worker assistance | Minimum wage booked (#554, #556); the faster path not priced | Price as an R07-R17 option if B3 or F2 needs it |
| R13 | Combined health, child-care, home-care and agency implementation capacity | Done: MOD-delivery (#570 to #598) | — |
| R14 | Housing/clean-power supply, unmet need, emissions and affordability | Clean power done (#587, #588, #595; `DEC-2026-12-04-46`, `-47`); housing reach not redone | A housing reach-against-need table on current bookings |
| R15 | Early democratic/labor institutions; delivery-focused competition, innovation and small-business agenda | Not started | Scope with Espen at the stage-boundary review |
| R16 | No-later-VAT, legal/revenue-loss and health-cost contingencies | Done: the risk register (#602) | Backups stay proposals until sized (`DEC-2026-12-04-30`) |
| R17 | VAT rebate response to current income shocks and household size | In progress inside R07-R17 | As R07 |
| R18 | Compact Espen decision batch and Monday handoff | Superseded by the decision pages and the three-shelf sheet (`DEC-2026-12-04-06`, `-14`) | — |
| R19 | Practitioner and affected-person scrutiny before a full public release | Held at Espen's word (`DEC-2026-12-04-28`) | — |
| R20 | Joint tax-stack, avoidance, legal and administrative review | Not started: the estimation-bias audit (`DEC-2026-12-03-09`) has not run | Espen: run it before or after R07-R17's packages |
| R21 | A few measurable first-term outcomes and household delivery targets | Done (`DEC-2026-12-03-08`, `DEC-2026-12-04-07`; `charter/outcomes.md`) | Measure each target (ledger WS rows) |
| R22 | Complete the FY2029/FY2030 governing-budget bridge, including increases to existing programs | Steps 1-4 done and booked (#529 to #543); G32 D is a placeholder | Revisit G32 with the scenario app's recompute (R24.4b); the rest in R07-R17's unbooked list |
| R23 | Distinguish debt held by the public from gross federal debt | Not started | Reconcile intragovernmental holdings, then add gross debt |
| R24 | Full federal appropriations/outlays and detailed-revenue integration, with an interactive policy-overlay explorer | R24.1 to R24.4a done (#533, #544-#546, #549-#553, #574); R24.3a, 4b, 4c, 5, 6, 7 owed | R24.3a, the interoperability contract, first (`notes/budget-model-unification.md` part 5) |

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
