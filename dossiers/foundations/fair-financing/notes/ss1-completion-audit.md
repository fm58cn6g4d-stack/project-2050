# SS-1 completion: scope, reconciliation and limits

Role: the read-only completion audit of Claude's saved donut branch, for the interim lead and returning Claude lead. Status: historical audit of the saved branch, followed by the completion reconciliation below. The saved-branch numbers remain pinned comparisons; they are not the completed plan. The saved source is `claude/ss1-donut` at `c4ebf55dcd013d8d5f152b641abd2b37b1063c1d`; the comparison main is `b41ab8ad114eb294cba8b1868dbf5230616c61ac`. Preserve the saved work. The booked VAT stays 2.88%; the 2.81% goal-B solve is information only.

## Reproduced scopes

The worker's standalone figure and the integrated figure reproduce, but describe different calculations. Both still fail the model's conservative sustainability criterion.

| OASDI calculation | Depletion | Actuarial balance, percentage points of taxable payroll |
| --- | ---: | ---: |
| Main, standalone D8 + SS-5 | 2099 | −0.2036305433 |
| Saved donut, standalone D8 + SS-5 | 2100 | −0.1947390000 |
| Main, integrated mixed | 2093 | −0.3110517487 |
| Saved donut, integrated mixed | 2094 | −0.3021602054 |

These are model projections, not an SSA whole-package score. “Lasts to 2100” is not proof of permanent solvency, and it must not replace the integrated result without reconciliation.

## Inherited omission in the integrated projection

In the saved source, `models/tools/budget/engine/funds-model.py`, around line 152, includes four direct booked paths in the standalone plan scenarios. `models/tools/recovery-budget/model.py`, around lines 194–202, constructs its OASDI projection without them. The issue predates the donut change.

The saved integrated actuarial balance decomposes as follows:

| Term | Effect, percentage points of payroll |
| --- | ---: |
| Core SS-1 through SS-5 | −0.7203566889 |
| Joint interaction adjustment | −0.3122311869 |
| Expected SS-7.01 fallback | +0.7389516988 |
| SSA administration | −0.0085240285 |
| **Saved integrated result** | **−0.3021602054** |

The omitted direct paths are:

| Direct path | Actuarial effect, percentage points |
| --- | ---: |
| IMM-EV-SS, E-Verify | −0.0324480650 |
| WRK-UI-SS, work UI | −0.0274118700 |
| IMM-1-SS, immigration status | +0.0193282573 |
| HX-SS, OASDI's tax-on-benefits share | +0.5661493667 |
| **Total** | **+0.5256176889** |

Adding those paths **only to the OASDI projection in a controlled diagnostic** gives no depletion through 2100 and a +0.2234574834-point actuarial balance. It still fails the conservative sustainability test. This is not an adopted result and does not establish a reconciled federal-budget correction.

**Implementation guard:** do not append the paths indiscriminately to a shared list used for consolidated fiscal receipts. Trace the corresponding ledger, tax and reclassification lines first; otherwise a valid reserve-projection correction could count the same federal receipt twice. Preserve Social Security's ownership of its revenue and reconcile the general-fund, dedicated-fund and unified accounts separately.

## Household distribution is still on the old threshold

The saved branch still routes O1 through `above250k_wages`:

- `models/data/inputs/incidence-rows.csv`, row O1, retains the old “SS tax above $250K” label and key.
- `models/data/inputs/incidence-keys.csv` and `models/tools/household/keys.csv` retain that key's legacy shares.
- HCA and HCAg also use the key for the Medicare-tax fold-in.
- `models/tools/recovery-budget/model.py`, around line 447, retains the same diagnostic mapping.

Closing the gap below $250,000 changes which earnings are taxed. A new SS-specific earnings-above-the-current-taxable-maximum key is needed in both household allocation routes; Medicare's existing key must remain unchanged. The saved D3 rerun therefore does not yet establish the result under the newly taxed band's distribution. Recompute it after that correction and add a regression that separates the two bases.

## Benefit-credit scaling is present, but needs a regression

The worker did address the earlier threshold-independent credit path. In the saved `funds-model.py`, around lines 129–134, E2.1 supplies the uncapped-base path and the incremental E2.14 credit cost scales with cumulative newly credited earnings. Controlled calculations change the credit's actuarial cost from 0.0734968753 points at $250,000 to 0.0737421278 points at threshold zero.

This is explicitly estimated scaling, not a new actuarial package score. Existing funds tests cover direct provisions; add a focused test that changing the threshold changes both credited earnings and benefit costs without changing Medicare's household base.

## Other saved results and completion order

The isolated saved branch reproduces public debt of 109.7919% of GDP in FY2056. Its FY2030–39 **incremental general-fund deficit** is $85.4093B, versus $78.4767B on main. A positive gap here is a shortfall, not money to spare; neither figure is the whole federal deficit.

Complete the work in this order:

1. Reconcile the direct OASDI projection paths with their existing fiscal bookings; test against duplicate consolidated receipts.
2. Add the separate SS household key and credit/threshold regressions, then rerun D3.
3. Finish changelogs, recorded runs and toolkit reassessment for the new model versions; integrate intervening main changes rather than overwrite them.
4. Refresh settlement text and all derived outputs. Keep the VAT at 2.88%; report the re-solve as information.
5. Run the full wrapper, open the before/after PR and obtain a review of its actual final head. Merge #517 before the donut, then the separate cleanup PR.

## Audit evidence and limits

The audit used a fresh isolated budget plan run and controlled decompositions on the exact saved source. Six funds tests and five widened revenue-guard tests passed; the widened scan found no newly unclassified revenue decision. The full wrapper was not run for this read-only audit, and no author worktree was edited. The temporary diagnostic scripts are `/tmp/ss1-audit.py`, `/tmp/ss1-audit-before.py` and `/tmp/ss1-audit-credit.py`; they are supporting scratch work, not the durable source of authority. Reproduce from the pinned model functions and recorded cases before adopting a correction.


## Completion reconciliation

The completion branch preserves the saved Claude commit and adds the supported fixes. The trace finds that IMM-EV-SS, WRK-UI-SS and IMM-1-SS have separate on-budget counterparts in the legacy rows; their own off-budget cash effects were omitted. They now enter both unified receipts (IMM-1-SS as a net receipt equivalent) and the OASDI projection once. HX/HEX already contain HX-SS receipts; only its reserve projection is added, and the existing general-fund reclassification is retained. The pre-settlement case does not receive that settlement allocation. Regression tests remove each direct path in turn and check reserve effects, consolidated receipts and the unchanged general fund separately.

The corrected integrated result is no depletion through 2100, +0.2455431305 actuarial points, still conservative sustainable=false. Public debt becomes 114.5074% of GDP in FY2040 and 110.2425% in FY2056; the old saved 109.7919% is superseded. The 110% target is now missed, not relaxed; VAT remains 2.88%. The incremental general-fund deficit over FY2030–39 remains $85.4093B. The old 2.81% goal-B solve described above applied to the incomplete scope and must not be presented as the current financing requirement.

A new `ss_above_cap` household key measures the closed band's base separately from Medicare, with hand-checked per-person cap and self-employment cases. The existing estimated credit scaling is retained and tested. CPS top coding, aggregated dependent earnings, static incidence keys and the net legal-status score remain disclosed limitations.

The corrected goal-B VAT solve is **2.97%**, compared with the saved incomplete scope’s 2.81%. This is information about the financing gap, not an adopted increase: the booked VAT remains 2.88%.

On the integrated fiscal-year/GDP basis, the three external paths reduce FY2030–39 receipts by $41.837B (IMM-EV-SS) and $43.288B (WRK-UI-SS), offset by a $22.224B net receipt-equivalent gain (IMM-1-SS): about $62.9B net lower receipts. These are separate from their on-budget counterparts.

The direct-path inputs encode nominal dossier/settlement dollars divided by Trustees payroll, not policy rates to scale again. The integrated bridge converts them into native reserve units by dividing by its GDP translation factor; its fiscal multiplication then recovers the encoded nominal dollars. HX is reserve-only. Beyond FY2056 the factor is held at FY2056 while the existing payroll-share tails continue. Per-year regression identities cover both cash and reserves; the initial unconverted diagnostic above remains a pinned audit comparison, not the completed result.
