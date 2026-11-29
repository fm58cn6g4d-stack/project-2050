# FY2029 child benefit: reconciling the two cost bases

Role: a bounded R22 audit of the child-benefit cash bridge, using the existing model and dossier evidence. Status: diagnostic findings and next work, **not an adopted cost revision or completed FY2029 booking**. Basis: main `b58d04931b916a7b3b8a18321cb2b98d7dd9472c`. Read with [the cash estimates](fy2029-cash-estimates.md) and [implementation crosswalk](fy2029-implementation.md).

## Finding

The $1.85T FY2030–39 core benefit envelope is a rough planning estimate, not the household model's bottom-up score. The FY2029 tool correctly discloses that difference, but its $294.3B inferred annual gross benefit must not be described as a separately validated household estimate. Missing newborn payments explain only part of the difference. No supported calculation here establishes a replacement for the adopted envelope.

| Same 2029-dollar annual-exposure comparison | $B |
| --- | ---: |
| Household rule's gross child benefit, excluding newborn month | 250.892 |
| Gross benefit inferred by the cash bridge from the booked envelope and existing-credit offset | 294.312 |
| Difference in gross benefit bases | **43.421** |
| Existing-credit offset used by the bridge | 132.403 |

The bridge calibrates the gross benefit so that `0.25 × gross2029 + 0.75 × gross2029 × CPI2030/CPI2029 − TY2029 existing credits` reproduces the **$166.913B FY2030 core benefit path**. That is a fiscal-year calibration, not `gross2029 − credits` or a new entitlement formula. The delivery, identification, offset-protection and territory lines are outside that core path. Do not compare the full FAM-1 ledger row, including those lines, with the household rule as if their scopes matched.

## What the newborn month can explain

FAM-1.01 pays 800% of the indexed base monthly amount in the newborn month, replacing the normal 120% under-six month. At the household rule's 2029 indexed base of $330:

- normal under-six month: **$396**;
- newborn first month: **$2,640**;
- incremental newborn payment: **$2,244**, not another $2,640 on top of the normal month.

The repository's CBO child-population extract has age-zero stocks of 3,648,172 in 2026 and 3,540,480 in 2030. Linear interpolation gives an **illustrative 2029 age-zero stock proxy of 3,567,403**. Paying the full $2,244 increment to that many children gives **$8.005B** before phase-outs. At that illustrative cohort size this is the maximum unphased payment; the cohort itself is **not a demographic upper bound**. Age-zero population stocks are not annual live births, and CBO's Social Security-area population is not the CPS claimant universe. This is a scale check, not a newborn score.

Explaining the entire $43.421B difference with this increment alone would require about **19.35 million eligible births annually** at the maximum payment, over five times the proxy. The difference is therefore not plausibly attributable solely to the omitted newborn month. A genuine newborn cost still needs a suitable birth/eligibility series, household phase-outs, registration/payment timing and the passage-year transition. Do not translate this full-year exposure illustration into FY2029 outlays by silently assuming retroactive eligibility or a simple fraction of a year.

## Reach, populations and offsets

The existing cost dossier, `dossiers/secure-floor/6-cost.md` part 1, explicitly retains the planning range for automatic reach, newborn payments and survey limitations. Memo 2 B describes **2–4 million additional children** and about **$10–20B annually** in additional benefits, plus separate administration. This is an existing judgment, not an independently measured residual allocation.

At the same 2029 monthly amounts, 2 million additional older children at full benefits cost $7.92B a year; 4 million additional under-six children cost $19.008B. These are illustrative endpoints, before eligibility/phase-outs or overlap. Even adding the latter amount and the newborn proxy to the household gross leaves **$16.407B** of the original gap. This is not a proved minimum unexplained cost: the reach and newborn populations can overlap, actual birth counts differ, and other assumptions differ. It shows that those illustrations do not by themselves reconcile the envelope.

Three safeguards matter before any booking:

1. **Reconcile the same population and year.** The 2029 household baseline has about 70.416 million claimed under-18 children after household-count uprating; it is not the dossier's source-year 67.9 million count. Do not automatically scale it to an older 72 million headline. The household model ages weights by households, whereas the existing child-poverty target-year work uses age/sex demographic sensitivities and explicitly warns against using CBO's Social Security-area totals as absolute CPS controls. Reuse that work with matched definitions before choosing a target population. Income underreporting among represented families can overstate benefits through too little phase-out; it does not automatically justify a larger benefit cost.
2. **Do not count reach twice.** The macro envelope already invokes broader reach. The child's-own-ID line is also separately funded at $2.5B in CY2030 (about $2.444B on its 2029 price convention), alongside administration, territory and offset-protection lines. Trace which children and costs each line adds before stacking another generic reach allowance on top. The existence of these allowances does not by itself prove duplication, but their populations are not yet a reconciled partition.
3. **Do not deduct the other-dependent credit twice.** `tax.py` combines qualifying-child and other-dependent credits into `t_ctc_total`; `afa_child_benefit` subtracts that entire existing amount, including tax units without under-18 children. The cash bridge uses the same $132.403B offset. The older dossier's separately discussed $5–7B other-dependent saving is therefore not an additional offset to add to this bridge. Its refundable/nonrefundable split still needs the legal tax-year and fiscal cash treatment; this audit does not solve that transition.

## Recommended next implementation

Preserve the decided benefit design, passage-effective 2029 start and $1.85T planning envelope while the reconciliation is unfinished. Keep the working February/April scenarios labeled unbooked. Do not manufacture a $43B saving, distribute the residual arbitrarily, or automatically change the tax package to hide it.

The next bounded step is an explicit benefit-population and cash crosswalk: ordinary monthly benefit, incremental newborn month, children added by automatic enrollment and the child's-own-ID rule, territories, administration, safe harbor and offset protection. Give each a mutually reconcilable scope, source year, count, phase-out treatment, existing-credit offset and fiscal payment path. Use the already committed child-poverty demographic and claimant work before collecting replacements. Resolve the first tax-year transition and refund/revenue split; retain the existing difference as a named planning allowance until its content is supported.

Then show Espen the consequences of retaining the planning envelope versus any supported bottom-up revision through the ordinary decision route, rather than presenting one as a numerical correction already authorized. Book only the supported paths across both fiscal engines, refresh the whole-budget report and affected household results, and run the normal checks. Early ACA/Medicaid cash and revenue timing remain separate R22 tasks.

## Reproduce this audit

Run from the repository root. This reads committed outputs and the existing household baseline; it changes no inputs or generated results. The code intentionally labels the infant stock as a proxy and the reach endpoints as illustrations.

```python
import csv, json, sys
from pathlib import Path
sys.path.insert(0, 'models/tools/household')
from budget import baseline
from params import econ
from rules import afa_child_benefit

d = json.loads(Path('models/data/fy2029-cash-estimates.json').read_text())
macro = d['cases']['february']['child']['gross_annual2029_bn']
micro = d['household']['survey_afa_gross_bn']
gap = macro - micro
monthly = 300 + round(300 * (econ('cpiu', 2028) / econ('cpiu', 2024) - 1) / 10) * 10
increment = (8 - 1.2) * monthly
with open('models/tools/child-poverty/empirical/cbo-child-population-2026-01.csv') as f:
    population = list(csv.DictReader(f))
def infants(year):
    return sum(float(r['number_of_people']) for r in population
               if int(r['year']) == year and int(r['age']) == 0)
proxy = infants(2026) + .75 * (infants(2030) - infants(2026))
newborn = proxy * increment / 1e9
reach = 4e6 * 12 * monthly * 1.2 / 1e9
b = baseline(2029)
recomputed = sum(u['weight'] * (afa_child_benefit(u, b['law']) + u['t_ctc_total'])
                 for u in b['units']) / 1e9
assert abs(recomputed - micro) < 1e-7
calibrated = (d['booked_child_benefit_fy2030_bn'] + d['household']['current_credit_bn']) / (
    .25 + .75 * d['household']['cpi_2030_over2029'])
assert abs(calibrated - macro) < 1e-7
children = sum(u['weight'] * (u['n_dep_u6'] + u['n_dep_6_16'] + u['n_dep_17'])
               for u in b['units']) / 1e6
print(dict(macro_bn=macro, micro_bn=micro, gap_bn=gap,
           credit_offset_bn=d['household']['current_credit_bn'],
           booked_core_fy2030_bn=d['booked_child_benefit_fy2030_bn'],
           monthly=monthly, incremental_newborn=increment,
           infant_stock_proxy=proxy, unphased_newborn_proxy_bn=newborn,
           births_to_explain_gap_millions=gap * 1000 / increment,
           illustrative_upper_reach_bn=reach,
           residual_after_illustrations_bn=gap - newborn - reach,
           household_claimed_children_millions=children))
```

Source trace: `models/bookings/fy2029_cash.py` (`household_anchor`, `child_flows`, `child_delivery`, `build`); `models/tools/household/rules.py` (`afa_child_benefit`), `tax.py` (existing-credit construction), `params.py` (`uprating`); `models/data/inputs/fiscal-components.csv` and `ledger-bills.csv`; `dossiers/secure-floor/4-specification.md` FAM-1.01, `6-cost.md` parts 1–2 and 6, and memo `2-delivery.md`; `models/tools/child-poverty/empirical/cbo-source-provenance.json` and `cps-target-year-preparation.json`; `legacy/sources/family-child-poverty-target-year-preparation.md` (read-only evidence). The existing projection and simulation limitations remain in force.
