# Codex chat analysis: coverage and preserved artifacts

Role: an index to the substantive analysis, recommendations, implementation and reviews from the Codex conversation, with the original local artifacts preserved for inspection. Status: historical analytical exhibits, **not current model outputs or adopted alternatives**. Current authority remains the standards, decision log and current model outputs. This is not a complete transcript of every separate Codex chat.

## Start here

The original **21 recommendations are R01–R21** in [the working register](../../strategy-review.md). R22 (first-year budget coverage) and R23 (public versus gross federal debt) were added later; the register now has 23, with the original IDs retained. Proposals remain proposals. The original local reporting patch was published and developed in #517; this archive preserves its earlier exact bytes, not another patch to apply.

| Requested material | Durable home |
| --- | --- |
| Recommendations and progress | [R01–R23](../../strategy-review.md), [progress board](../../../../../charter/PROGRESS.md) and PRs #517–#521 |
| SS-1 handoff audit | [Pinned completion audit](../ss1-completion-audit.md); implemented corrections and final review in #520 |
| Current whole federal budget, annual debt and deficit | [Generated report](../whole-federal-budget.md), [annual CSV](../../../../../models/data/whole-federal-budget.csv), [borrowing bridge](../../../../../models/data/whole-federal-borrowing-bridge.csv); #517 and #521 |
| Earlier calculation methods and limitations | [Original methods](originals/output/methods.md), [calculation log](originals/output/calculation-log.txt), [analysis script](originals/analyze.py) |
| Earlier annual budget and fund data | [Original data JSON](originals/output/data.json), [budget CSV](originals/output/budget.csv), [budget widget](originals/output/budget.html), [fund widget](originals/output/funds.html) |
| Where money comes from and goes | [Revenue/spending breakdown CSV](originals/output/financial-drivers.csv), [interactive money widget](originals/output/money.html), [chart generator](originals/make_charts.py) |
| Income-equivalent resource comparison | [Original household proxy CSV](originals/output/household-resource-proxy.csv), [household widget](originals/output/households.html); methodological limits below |
| Financing alternatives | [Original strategy widget](originals/output/strategy.html), data JSON sensitivities, methods; R07–R08 remain unadopted |
| Earlier local reporting patch and proposed handoff | [Original patch](originals/output/interim-lead-reporting.patch), [original PR draft](originals/interim-lead-pr-body.md); superseded by merged #517–#521 |
| FY2029 sequencing and unbooked cash scenarios | [Implementation crosswalk](../fy2029-implementation.md), [cash estimates](../fy2029-cash-estimates.md), [original interactive cash picture](originals/output/fy2029-cash-picture.html) |

The HTML files preserve the chat widgets' source. GitHub normally displays HTML as source rather than running it; download and open locally to interact. They import the versioned external chart runtime at `persistent.oaistatic.com`, so they are not offline, self-contained applications. Payload files are chart configuration fragments. No public site is published by this archive.

## Political purpose and strategic assessment

Espen's aim is lasting progressive change in American life and its economic and governing institutions, under an assumed Democratic trifecta entering in January 2029 after the assumed 2026 wave. The first two to four years must deliver visible improvements in household finances and services. Early financing should emphasize wealthy people and large corporations; broadly borne costs require an understandable benefit and earned public trust. The later VAT phase-in is intended to support that trust-building sequence. This is the user's strategic rationale, not a claim that future election or legislative outcomes are certain.

What works: the plan combines household security with supply, public capacity and institutional reform; it already has staged delivery, a common fiscal framework and explicit incidence constraints. Financing comparisons should account for replaced private health payments as well as federal taxes. A larger federal spending share alone does not establish a larger total national cost.

What needs work: specify a short list of observable first-term results; reconcile legal enactment, actual household receipt and fiscal-year cash; show omitted policies and subgroup losers in the household model; test shared implementation bottlenecks; and pair the desired sequence with narrow-majority, procedural failure and loss-of-control contingencies. Avoid mistaking an incremental account margin for federal fiscal room.

The strategic risk is that contributions and other visible costs arrive before benefits, while later legislatures may not enact the VAT or sustain the delivery sequence. Trust cannot be assumed to translate into support for a particular tax. Compare smaller or later broad-base taxes, temporary contribution bridges, and narrower early service expansions against realistic revenue and implementation constraints. Protect early democratic and labor institutions as enabling conditions, not only near-term cash relief. These are recommendations for an Espen decision batch, not authority to cut programs, change taxes or loosen D3/D4.

## Planned sequence versus recommended work

Read the specifications and implementation crosswalk for exact effective dates; this is a plain-language navigation summary.

1. **Preparation and early 2029:** the planning assumption retains a 2028 reconciliation slot for R1 and uses a fall-2028 CR, followed by incoming-trifecta FY2029 appropriations and R1. Verify the cross-Congress parliamentary route. Day-one executive delivery actions use existing authority. Child and enhanced ACA credits begin on R1 passage; Medicaid eligibility-cut repeal is also enactment-effective. Appropriations plus-ups still need amounts and spend-out paths.
2. **Late 2029–2030:** current specifications start SNAP changes and transportation fuel steps October 1, 2029 (FY2030), SSI changes January 2030, and childless EITC/dependent-care changes in tax year 2030, with normal refunds later. Paid-leave contributions start January 2030 under R2; benefits start in 2031. Moving these starts is a separate choice.
3. **2031 onward:** the single-plan health transition begins in waves; SS-1 closes the payroll-tax donut from January 2031. Continuing education, care, housing and clean-power expansions and their financing need a household delivery/cost calendar rather than enactment dates alone. The VAT remains a later phased financing component; its exact adopted path is in settlement S15/S16, not this archive's alternatives.
4. **Before another strategic adoption:** finish actual FY2029 relief booking and early-receipt reconciliation, price existing-program appropriations options, then compare sequencing and financing packages with household and joint fiscal stress tests. R03, R05–R17 and R20–R22 retain the detailed work list. The original arithmetic sensitivities are not rescored packages.

## Reading the numbers safely

- Most original charts use main at **`b41ab8ad114eb294cba8b1868dbf5230616c61ac`**, before the SS-1 corrections in #520. Preserve them as the evidence behind yesterday's discussion; use the current generated reports for today's plan. The original FY2029 widget likewise predates the final corrected SS baseline. Old depletion, debt and diagnostic VAT figures are superseded.
- Dollar totals are nominal federal fiscal-year amounts. Each year's GDP shares use that year's projected nominal GDP. Plan/current-law comparisons use the common GDP path; no extra growth dividend is assumed. Public debt is not gross federal debt. Selected trust-fund reserves cannot simply be added to reconstruct gross debt, or summed without reconciling their accounting bases.
- Revenue/spending categories reconcile net audit changes, including offsets. Matched dedicated receipts and spending are presentation proxies with no net deficit benefit. Federalization of health payments must not be described as wholly new national resource use.
- The income-equivalent overlay adds average annual net valued plan benefits to baseline expanded cash income. It includes service values and other modeled benefits, fixes quintile membership and equal household weights, mixes a midpoint income baseline with a window-average benefit, and does not subtract baseline taxes. It is **neither earnings nor standard disposable income**. The CPS-based denominator undercovers top capital income; the shares are not shares of all US national income. Some adopted provisions were absent. R05's requested before/after earnings and national-income shares are still unfinished.
- Mechanical VAT/bridge comparisons hold GDP, rates and other policy paths fixed. Removing or halving the VAT also removes or halves its rebate. Illustrative $100B/year in FY2030–32 is not an adopted $300B package or a fully designed contribution bridge. Alternatives need new household, legal, delivery and joint downside review.
- The original methods/log describe their own limited validation: arithmetic identities and chart configuration/syntax, not browser rendering or a full policy rescore. Later PR validation is recorded separately in its reviews and checks. Do not transfer later test claims to the archived scripts.

## Completed work and remaining limits

At the audited main `c65f395770b24ae69038c16cb6fb7bc9d0774f7a`, #517–#521 are merged. Reviews are preserved on each PR, including [#517](https://github.com/fm58cn6g4d-stack/project-2050/pull/517#issuecomment-7256051910), [#518](https://github.com/fm58cn6g4d-stack/project-2050/pull/518#issuecomment-7256202918), [#520](https://github.com/fm58cn6g4d-stack/project-2050/pull/520#issuecomment-7257516778) and [#521](https://github.com/fm58cn6g4d-stack/project-2050/pull/521#issuecomment-7261411588). #519 records the separate-session review policy. The original branch at `c4ebf55dcd013d8d5f152b641abd2b37b1063c1d` remains the SS handoff's provenance, not the final result.

The final SS booking keeps VAT at 2.88%; the diagnostic solve is 2.97%, unadopted. Public debt reaches about 114.5% of GDP in FY2040 and 110.2% in FY2056, missing the unchanged 110% endpoint. Integrated OASDI has no modeled depletion through 2100, but the conservative sustainability test remains false; this is not an SSA joint-package score. See the current settlement/report for precise figures.

The borrowing reconciliation answers Espen's accounting question: a whole-government primary surplus reduces annual borrowing once. An incremental general-fund margin already included in the budget must not be deducted again. The reported roughly $413B FY2040 general-fund margin is not an overall federal surplus. Reporting must lead with the whole budget to prevent the misunderstanding Espen identified.

FY2029 cash scenarios remain **unbooked**, and no program-level appropriations envelope is adopted. Final earnings/national-income shares, gross federal debt reconciliation, complete incidence, strategic alternative scoring and the later decision batch remain open. No Codex continuation schedule is active. Claude's handoff says to read #517 first upon return.

## Integrity and reproduction

[manifest.json](manifest.json) records byte lengths and SHA-256 hashes of the 24 original local files. They are preserved unchanged, including historical paths and superseded statements. Do not execute or apply the old patch against current main. The archive does not copy the external chart library or another skill's helper code.

To reproduce the older arithmetic separately, restore the original script's `source/` inputs from commit `b41ab8ad114eb294cba8b1868dbf5230616c61ac` at the paths listed in its methods, then run `analyze.py` in a scratch copy; `make_charts.py` reads that output. The FY2029 builder contains original absolute workspace paths and expects an existing HTML template and the earlier FY2029 model outputs: its exact script is preserved, not represented as portable or as reproducing today's figures. The current repository rebuild remains the way to produce current results.

This coverage audit can attest to the conversation and files available to this session. It cannot certify unseen separate chats or recover messages that were never retained. The substantive material named by Espen is indexed above; remaining gaps are stated rather than marked complete.
