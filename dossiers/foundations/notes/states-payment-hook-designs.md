# The states' payment: which hook for the opt-in

Role: a follow-up to [`states-payment-recheck.md`](states-payment-recheck.md). It answers Espen's question of December 3 about where the opt-in redesign's condition should attach. Status: **analysis note, December 3, 2026.** It books nothing and changes no model input, provision or decision. The redesign itself is decided: an opt-in with a 10% retained share, G1 A standing at the uniform 90%, and the $771B exposure recorded (Espen, December 3: "11-14 confirmed as recommended"; the lead records the `DEC-` rows). This note compares the hooks only. Figures come from [`tools/states_payment_hooks.py`](tools/states_payment_hooks.py), which reuses the re-check's script. Legal readings marked **Judgment** are mine, not a legal opinion.

## Espen's question

> "can't the same legal reasoning be applied to staying in the new plan, though? or is that not an option bc we're guaranteeing universal access to the plan to all people? could it be required for states to pay in as a condition of staying in the long-term care portion?"

**Short answer.** Yes, the same reasoning works, as long as the condition attaches to something **the state** gets or runs, not to **people's** right to the plan.
- A state can be asked to pay as the condition of the federal government taking over its long-term care costs, or all its Medicaid costs. A state that declines keeps running its own Medicaid program, so its residents are still covered.
- Making residents' access to the plan the condition is a different thing. It breaks the universal access the plan promises (HLT-7.01), and it punishes people for their state's choice.

## The four hooks compared

What the court asks under the Spending Clause:
- whether the condition is clear (*Pennhurst State School & Hospital v. Halderman*, 451 U.S. 1 (1981));
- whether it relates to the money (*South Dakota v. Dole*, 483 U.S. 203 (1987));
- whether declining costs the state money it **already has**, rather than only forgoing new money (*NFIB v. Sebelius*, 567 U.S. 519 (2012), EV-CAR-351).

What the 2006 clawback defense rested on, per the Solicitor General's brief in *Texas v. Leavitt*:
- a choice the state makes;
- payments states already make to the federal government under voluntary agreements. States have paid Medicare Part B premiums for dual eligibles under "buy-in" agreements since 1967.

| Hook | How it works | Legal footing and risk (Judgment) | What a declining state loses | Fits HLT-7.17 / HLT-9.09? |
| --- | --- | --- | --- | --- |
| **(a) Residents' plan access** | A state's residents get the plan only if the state pays | **Moderate to high risk.** Not commandeering, since the state can refuse. But the pressure is the loss of a universal federal benefit for every resident: about $4.25T of plan spending nationally in FY2040, far beyond *NFIB*'s "gun to the head". A court could treat that as coercion even though the money isn't the state's. **Ruled out on design grounds in any case** | Its residents' whole health and care coverage | No. It breaks HLT-7.01 (every resident entitled) and the "states run nothing" design |
| **(b) The long-term care takeover** | The state pays 90% of its long-term care share as the condition of the plan taking over its home and institutional care from 2035. A decliner keeps long-term care in Medicaid at today's match | **Low risk** for long-term care: a condition on new money, with existing Medicaid untouched. But it covers only HLT-9.09. Health's payment needs its own hook | Only the 10% saving (about $30B nationally in FY2040). Its residents also wait for the national long-term care benefit (HLT-9.01-9.08) | Yes for HLT-9.09; leaves HLT-7.17 as drafted unless paired with (d) |
| **(c) A new grant** (administration or transition) | The payment is the condition of a new grant | Low legal risk, but **it fails on the money.** States accept only if the grant is worth more than the payment, so either no one pays or the grant costs more than it raises. The re-check found this already (`8-change-our-minds.md`: "no grant the plan creates... is worth more to a state than the payment it would ask") | Only the grant | Technically yes. In practice it collects nothing |
| **(d) The whole health-and-care takeover** (recommended) | One election per state. The state pays 90% of its former Medicaid share (health and long-term care) as the condition of the plan taking over its Medicaid costs. It consents in its agreement to collection by offset. A decliner keeps its Medicaid program, with its existing federal match, for its Medicaid population | **Low risk** (under 10-15%): a condition on new money, with existing funds untouched, related to the money, and leaving states ahead. That is the footing the United States defended in 2006. Consent in the agreement answers the offset problem the re-check raised. *Bowen v. Public Agencies Opposed to Social Security Entrapment*, 477 U.S. 41 (1986), treats such federal-state agreements as federal law that Congress sets the terms of | The 10% saving (about $77B nationally in FY2040). Its Medicaid enrollees stay on Medicaid until it joins. It loses nothing it has now | Yes. It replaces "owed whether or not it keeps a Medicaid program" in HLT-7.17 with a single election covering HLT-7.17 and HLT-9.09 together |

**Coercion exposure in one line.** Under (b), (c) and (d) a declining state keeps everything it has today. Only (a) puts something large at risk, and what it risks is the residents' coverage.

**Why one election and not two.** Option (d) can be split into (b) for long-term care plus the same hook for health. That lets a state take the acute care takeover and keep long-term care in Medicaid. The split is lawful, but it fragments the national long-term care benefit, which was the point of part B, and it doubles the elections, notices and collection rules. The design lens prefers one plain choice.

## Cost and debt, whole budget first

What-if cases against the booked path. Debt is held by the public, as a share of GDP. Script output.

| Case | Lost or forgone, FY2040 ($B) | Debt FY2040 | Debt FY2056 |
| --- | --- | --- | --- |
| Booked | 0 | 116.0% | **113.5%** |
| (a) upheld, all states pay 100% | 0 | 116.0% | 113.5% |
| (a) struck | 771 | 125.6% | 151.0% |
| (b) long-term care hook at 90%, health on the drafted instrument, both upheld | 30 | 116.4% | 114.9% |
| (b) long-term care upheld, health's drafted instrument struck | 504 | 122.8% | 138.6% |
| (c) states decline the grant | 771 | 125.6% | 151.0% |
| **(d) at 90%, all states join** | 77 | 117.0% | **117.2%** |
| (d) at 90%, a fifth of the payment in holdout states that keep Medicaid | 62 | 116.8% | 116.5% |
| (d) at 90%, a fifth in holdouts whose residents move to the plan anyway, unpaid | 216 | 118.7% | 124.0% |

Reading it:
- **(d) is the decided redesign.** It costs 3.7 points of FY2056 debt, and the offset is to be named in R07-R17, as Espen confirmed.
- **Holdouts cost little under (d)** as long as their Medicaid enrollees stay in Medicaid. Their state's share keeps paying for that care, so debt comes out slightly lower than with every state in.
  - The expensive case is the one where Congress moves holdout states' residents anyway, without payment. That is a policy choice to make later, not part of the hook.
- **(b) alone looks cheap only while health's drafted instrument survives.** Health's payment is the larger part ($475B of $771B), and the re-check put its drafted form at a 60-75% risk of being struck.

## How it changes HLT-7.17 and HLT-9.09 (for the tier-3 design PR)

- **HLT-7.17.** Replace "a direct obligation... a state owes it whether or not it keeps a Medicaid program" with:
  - **an election:** the state's agreement to the plan's takeover of its Medicaid costs, on the waves' dates;
  - **the payment:** 90% of its former share, indexed;
  - **collection:** by offset against federal payments, which the state consents to in the agreement, with interest;
  - **for a state that declines:** Medicaid continues as it is today for its Medicaid population;
  - **later joining:** a state may join at the start of any later year.
- **HLT-9.09.** Becomes part of the same election, at the same 90%, from 2035. The care dossier's language that "states run nothing, so there is no program to condition" stays true for joining states. For a decliner, long-term care stays in its Medicaid program.
- **FAM-2.08.** Make it a condition on the child care money, or drop it (the re-check's point 3).
- **Unchanged:** HLT-7.01's entitlement for everyone outside a holdout state's Medicaid population. How holdout states' Medicaid enrollees get the plan's added benefits (for example, the plan as secondary payer) is a drafting choice for the design PR.

## Recommendation (Espen chose it, December 4)

**Hook (d), the whole health-and-care takeover, as one election per state,** with the state's consent to offset written into the agreement. This is a recommendation.
- It is the only hook that has firm legal ground, collects money and keeps universal access.
- Its cost is the decided 10% retained share: about $77B in FY2040 and +3.7 points of FY2056 debt, with the offset to be named in R07-R17.
- Hook (b) is an acceptable variant if Espen wants states to be able to join health first and long-term care later.
- Hook (a) should not be used. Hook (c) does not raise the money.

## Decisions for Espen (answered)

Espen answered both, December 4, in this note's authoring session: "go with hook (d), keep enrollees on Medicaid". The lead records the `DEC-` rows.

1. **Which hook: (d)**, one election for health and long-term care together, as recommended. Options (b) and (a) are not chosen.
2. **In a state that declines, its Medicaid enrollees stay in Medicaid until the state joins**, as recommended. This costs nothing extra: the debt case is 117.2% of GDP in FY2056 with every state in, or slightly lower with holdouts.

## A correction to the re-check

`states-payment-recheck.md` part 4 sized the "smaller plan" fallback at 18.1% of the single plan's spending line ($4,251B in FY2040). That line is net of the federal money the plan replaces and of half the states' payment (`models/data/inputs/fiscal-years.csv`), so it is not the cost of benefits. Against the plan's gross cost, $7,345B in FY2040 (`health-cost-review.md`, the sources table), the $771B payment is about **10.5%**. The smaller-plan fallback would therefore mean cutting benefits by about a tenth, not about a fifth. No recommendation changes. (Codex review of #571.)

## What this note did not do

- It doesn't draft the statutory text or change any provision. That is the tier-3 design PR that follows Espen's answers.
- It doesn't price how many states would decline. Under (d), declining costs a state money, so the note treats holdouts as a bounded case.
- As in the re-check, the care dossier's L4 legal review should confirm the case citations and the buy-in history.
