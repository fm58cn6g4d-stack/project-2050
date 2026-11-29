Agent-Author: codex interim-lead-root-2026-11-28

The financing summaries expose the agenda's incremental general-fund margin much more prominently than the whole federal budget. Espen explained that this caused them to infer overall federal surpluses. This reporting correction leads with annual current-law, booked-plan and difference figures including interest, and separately labels primary balances, deficits, public debt and the incremental margin. No tax, benefit, fiscal assumption or adopted commitment changes.

## Changes

- `whole_federal_report.py` reads the existing recovery-budget JSON and generates annual FY2029–2056 figures in nominal $B and percent of GDP, with a machine-readable CSV and source hash. It validates accounting identities and rejects invalid inputs; it does not rescore the plan.
- The common rebuild generates and drift-checks both outputs. Root navigation and the generated settlement note lead readers to the whole-budget view before the incremental account detail.
- Tests cover all years and comparisons, accounting/sign correctness, malformed inputs, and reporting a worse deficit or an actual surplus correctly.
- The strategy register tracks 21 recommendations, proposal status, exact validation limits, inherited SS-1 work and remaining decisions. The board records Espen's temporary Codex lead authorization and removes superseded queue/fiscal statements.

## Validation

Six focused reporting tests pass. `bash .github/scripts/run-checks.sh` passed: no generated-output drift, all focused suites passed, toolkit 7 models / 0 errors / 0 warnings. Subsequent documentation-only handoff/opening updates passed registry/link and toolkit checks plus the six reporting tests. Adopted inputs and numerical recovery-budget, budget-toolkit and household results are unchanged against main b41ab8ad114eb294cba8b1868dbf5230616c61ac. Internal Codex quality review found no reporting defects; stale board findings were corrected. This is not eligible independent-vendor approval.

## For the board

- Done: the first reporting correction implemented and validated locally, with whole-budget report/CSV and recommendation register. Read-only SS-1 audit recovered the inherited closure task and identified both a shared Medicare-key coupling and threshold-independent benefit-credit cost that need care.
- Next: eligible independent review; then complete SS-1's closure on an isolated tier-3 branch, respecting its existing benefit credit and payroll-revenue protection. Refresh whole-budget and household/fund outputs after that booking. Continue inherited small fixes and household-model completeness before a strategic decision batch.
- Open: repository issue/comment writes and Git push returned HTTP403; no upstream claim, PR, review or merge is claimed. Repository metadata reports the user's push permission, but that does not establish the integration's write access; the runtime access-recovery check could not verify it. Preserve the local commits and patch until publishing is available.
- Scheduling: the old reviewer task stays disabled. The temporary continuation schedule awaits Espen's Monday hand-back time/timezone; no continuous or scheduled execution is claimed.
- Scope: a reporting/coordination PR only. Current VAT, debt target, services, D3/D4, input files and merge safeguards remain unchanged. Codex may not approve Codex-authored work; this is not independently approved.

Tier expected: 2 for dossier drafts, with code/board/navigation routine. Let the repository gate classify the actual diff. No human-only labels or direct merge.

Local head: `0fbd1923` on `codex/whole-federal-budget-reporting`; base `b41ab8ad114eb294cba8b1868dbf5230616c61ac`. Whole-budget report contains 84 current-law/plan/difference rows in each unit presentation and CSV. A patch series is saved outside the checkout for recovery.
