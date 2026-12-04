# The states' payment: legal and fiscal re-check

Role: the re-check that `DEC-2026-12-03-07` asked for: the states' payment into the plan, its legal footing, the cost if a court strikes it, and who pays then. Status: **analysis note, December 3, 2026, on main at `3d85d1b`.** It books nothing and changes no model input, provision or decision. Figures come from the committed model files through [`tools/states_payment_recheck.py`](tools/states_payment_recheck.py), a read-only script (run it from the repository root). Dollars are nominal billions by federal fiscal year. Legal readings marked **Judgment** are my judgment, not a legal opinion; the dossier's L4 legal review should test them.

## In one page

1. **The payment is bigger than the figure in the brief.** As booked, the states pay **$771B in FY2040 (1.42% of GDP)**, not $614B: $474.8B for health and **$296.2B** for long-term care. The $148.1B often quoted for long-term care is only half of it: the 50% the care dossier booked (HLT-9.09), with G1 A's added 50% (S05) on top. Health's $466B (`health-cost-review.md`) and the model's $474.8B are the same payment on two slightly different bases.
2. **Espen's reading is right about the money and wrong about the law.** In the base year no state pays more than it spends today. But today states spend that money inside Medicaid, a program they choose to run. The plan instead makes it a debt owed to the Treasury "whether or not [the state] keeps a Medicaid program" (HLT-7.17). The clawback survived because the federal government defended it as the price of taking part in Medicaid, a program a state can leave. HLT-7.17 gives up exactly that defense (part 2).
3. **Legal risk, Judgment:** as drafted, the payments after the 2035 endpoint are **more likely than not to be struck** if a state takes them to the Supreme Court. I put it at about 60-75%. The main ground is the rule against commandeering: Congress may not order a state to raise and hand over money. The rule against coercion (*NFIB*) applies if the payment is read as a condition. Safer parts: the 2030-34 bridge condition (low risk), and health's payment while states still run Medicaid (moderate). One ruling would reach all of it.
4. **If it is struck and nothing replaces it, whole budget:** debt held by the public reaches **151.0% of GDP in FY2056**, against 113.5% as booked and a goal of under 100%. The FY2040 deficit is 6.0% of GDP, against 4.3%. A ruling that takes effect in FY2034 or FY2036 changes this by only 1-3 points of GDP. Long-term care alone: 127.3%. Health alone: 137.2%.
5. **Fallbacks.** The general fund would need 1.70% of GDP more by FY2056. The health contribution would need about **+3.5 points** on its 3.80% base rate in FY2040. A smaller plan would need to cut about 10.5% of the single plan's gross cost. A redesigned opt-in costs about $77B in FY2040 and stands on firm legal ground.
6. **Recommendation:** redesign the instrument before enactment, as an **opt-in with a retained share**. The federal takeover of a state's Medicaid costs is the new money; a state's payment is the condition of that takeover; and the state keeps about 10% of its current share as its saving, as the clawback let states keep 10-25%. A state that declines keeps running its Medicaid program at today's match, so the federal budget gets much the same result either way. Cost: about $77B in FY2040; **+3.7 points of debt in FY2056** (117.2% against 113.5%). Under `DEC-2026-12-03-02` that needs a named offset or Espen's OK. G1 A can stand on the same footing, at the same uniform share.

## 1. The mechanism as booked

| Payment | What the law says | Indexed to | From | Booked where |
| --- | --- | --- | --- | --- |
| **Health** (HLT-7.17; `DEC-2026-11-15-25`) | Each state pays the plan's fund, monthly, **100%** of its former Medicaid spending for the residents who move to the plan, CHIP's state part included. It is "a direct obligation written in the Act, on the model of Medicare Part D's 'phased-down state contribution'… It is not a condition on Medicaid or on any grant: a state owes it whether or not it keeps a Medicaid program". It is collected by offset against federal payments to the state, with interest. | The plan's per-person cost growth, then CBO's Medicare category after FY2039 | FY2031, with the Medicaid waves (full from the 2035 endpoint) | Offsetting receipts (negative outlays) in two equal halves: 50% netted inside `HLT-7/plan-spending`, and 50% as `HLT-7/states-payment` (`models/data/inputs/fiscal-components.csv` line 51; `fiscal-years.csv`). Spec: `dossiers/care/4-specification.md` HLT-7.17; `health-cost-review.md` part 5 |
| **Long-term care** (HLT-9.09 at 50%; G1 A raised it to 100%, `DEC-2026-11-20-05`) | Each state pays the fund, monthly, its own current Medicaid spending on home care and on the care part of institutional care. It is collected on HLT-7.17's instrument and in the same calculation. "The offset therefore reaches any federal payment to the state or its agencies other than payments to individuals… That goes beyond the Part D clawback" | CBO's Medicare category (`out_medicare_net`) | FY2035 (January 1, 2035 benefit start) | `HLT-9/states-payment` (the 50%, `fiscal-components.csv` line 55) plus **S05** (the second 50%, `models/data/inputs/settlement-paths.csv`; `settlement.json` option `ltc_state_share`). Spec: `dossiers/care/4bcd-specification.md` HLT-9.09; `fair-financing/2-settlement.md` part 2 |
| The 2030-34 bridge (HLT-4.01) | States that take the bridge's new home-care money keep their own home-care spending | — | FY2030 | A condition on new money, not a payment; nothing booked as receipts |
| A declining state's child care and pre-K share (FAM-2.08) | A state that declines still owes its share | — | FY2030-31 | Netted in FAM-2's costs; about $25B in FY2040 at risk on the same instrument (`6bcd-cost.md` part 6). Not priced again here |

The money flows into the plan's health fund (HLT-7.22; `2-settlement.md` part 8). From FY2040 the general fund pays whatever the fund's sources and the contribution's fixed share leave (G27 A). So a lost state payment falls on the general fund **by default**, and in the unified budget it adds dollar for dollar to the deficit.

**The payments as booked** ($B; script output):

| | FY2031 | FY2033 | FY2035 | FY2040 | FY2045 | FY2050 | FY2056 | FY2030-39 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Health, 100% | 63.1 | 151.3 | 340.8 | 474.8 | 617.1 | 777.8 | 1,002.2 | 2,542.6 |
| Long-term care, 100% | — | — | 172.2 | 296.2 | 385.0 | 485.2 | 625.2 | 1,210.6 |
| of which the 50% (HLT-9.09) | — | — | 86.1 | 148.1 | 192.5 | 242.6 | 312.6 | 605.3 |
| of which G1 A's added 50% (S05) | — | — | 86.1 | 148.1 | 192.5 | 242.6 | 312.6 | 605.3 |
| **Both** | 63.1 | 151.3 | 513.0 | **771.1** | 1,002.0 | 1,263.0 | **1,627.4** | 3,753.2 |

**Correction to the record.** `fable-review-1-findings.md` finding 5 and the brief for this note give $614B ($466B + $148.1B). The $148.1B is S05 alone: G1 A's step from 50% to 100%. The full long-term care payment at 100% is twice that, $296.2B (`models/tools/financing-protection/packages.py`, `opt_ltc_state_share`: S05 is the HLT-9 component scaled by share/0.5 − 1). Health's $466B is `health-cost-review.md`'s sources table. The engine books $474.8B, two halves of $237.4B, and the difference is the basis of the path. The correct FY2040 exposure is **about $760-771B**, larger than any risk with a backstop in `2-settlement.md` part 5.

## 2. The legal re-check

### The sources

| Source | What it holds | Where |
| --- | --- | --- |
| U.S. Const. art. I, sec. 8, cl. 1 (Spending Clause); amend. X | Congress may spend for the general welfare and attach conditions; powers not delegated are reserved to the states | Primary |
| *South Dakota v. Dole*, 483 U.S. 203 (1987) | Conditions on federal money must be unambiguous, related to the spending's purpose, and not so coercive that "pressure turns into compulsion" | Primary; cited by the SG brief below |
| *New York v. United States*, 505 U.S. 144, 188 (1992) | "The Federal Government may not compel the States to enact or administer a federal regulatory program." Congress may offer incentives, and a state keeps the choice to "decline a federal grant" (at 168) | Primary; text checked December 3 |
| *Printz v. United States*, 521 U.S. 898 (1997); *Murphy v. NCAA*, 584 U.S. 453 (2018) | Anti-commandeering applies to state officers and to direct orders to state legislatures, and is read broadly | Primary |
| *NFIB v. Sebelius*, 567 U.S. 519 (2012) | Threatening all of a state's existing Medicaid money (over 10% of its budget) to force a new program was coercive. The remedy barred the threat and left the program standing | EV-CAR-351, EV-CAR-352 |
| 42 U.S.C. 1396u-5(c) (Part D clawback, 2003 law, payments from 2006) | States pay a share (90% in 2006, falling to 75% from 2015) of what they would have spent on drugs for dual eligibles. Unpaid amounts are offset against **federal Medicaid payments** (sec. 1396b(a)) | EV-CAR-353, EV-CAR-354, EV-CAR-355 |
| *Texas v. Leavitt*, No. 135, Orig., leave to file denied, 126 S. Ct. 2915 (2006) | Several states, led by Texas, challenged the clawback as a tax on states and as commandeering. The Court declined to hear the case in its original jurisdiction **without ruling on the merits**. No later merits ruling has been found | Docket; the denial's citation is from the 2007 law review literature (Leonard; Weeks) and should be confirmed at L4 |
| Solicitor General, Brief for the Federal Defendants in Opposition, *Texas v. Leavitt*, No. 135, Orig. (2006) | The United States' defense of the clawback (quoted below) | justice.gov/osg/brief/original-texas-v-leavitt-opposition, read December 3 |
| Medicaid maintenance-of-effort precedents: the ACA's eligibility maintenance of effort (42 U.S.C. 1396a(gg)); the 2009 Recovery Act's and the 2020 Families First Act's maintenance of effort for higher matching rates | Each is a **condition on Medicaid participation or on new money**; none orders a state to pay outside a program it has chosen to run | Primary statutes; section numbers to confirm at L4 |
| *Massachusetts v. United States*, 435 U.S. 444 (1978) | A nondiscriminatory federal fee that fairly approximates a benefit the state receives can be charged to a state | Primary; the states relied on it in 2006 and the SG called it inapposite |

### What the clawback's survival actually rests on

The United States did not defend the clawback as a debt Congress may simply impose on states. It defended it as a Medicaid condition. In the SG's words (brief, part b and c):

- "Congress has simply required, as a reasonable and valid condition on its generous grant of federal funding for state Medicaid programs, that States return a portion of the savings that they realize".
- The test is "whether Congress prescribed the limitation as a requirement for States that elect to participate in the program".
- "Congress has neither required nor prohibited any state action apart from compliance with the requirements for participation in an optional federal funding program… the States can choose not to participate in the Medicaid program, in which case they will not be subject to any remittance or offset requirement."
- "Far from being a tax, Congress structured Section 1396u-5(c) to provide a net financial benefit for the States", because they keep 10-25% of their savings.

Three features carried the defense:
- it was a condition of a voluntary program;
- it was collected only against that program's own money;
- states came out ahead.

### How the plan's design compares

| Feature | Part D clawback | HLT-7.17 / HLT-9.09 as drafted |
| --- | --- | --- |
| Legal form | A condition of Medicaid participation (SG brief) | "Not a condition on Medicaid or on any grant: a state owes it whether or not it keeps a Medicaid program" |
| Can a state leave and owe nothing? | Yes, by leaving Medicaid (SG brief) | No |
| What it is offset against | Federal Medicaid payments only (EV-CAR-354) | Any federal payment to the state other than to individuals (HLT-9.09), because after 2035 little Medicaid money is left to offset (`review-milestone-bcd.md` F-1) |
| State's share of its own savings | Pays 90% falling to 75%; keeps 10-25% | Pays 100% of health and, after G1 A, 100% of long-term care; keeps nothing |
| Size | Small against Medicaid's federal money (SG: "a relatively small adjustment") | About $771B in FY2040, about 1.4% of GDP |
| Merits ruling | None (leave to file denied, 2006) | None |

The design chose "an obligation, not a condition" to escape *NFIB*'s limit on conditions (`8-change-our-minds.md`). That choice moves it out of the Spending Clause, where the clawback lives, and into anti-commandeering and intergovernmental immunity, the grounds the states pressed in 2006. A federal law that orders a state to put money from its own treasury into a federal fund, with no program it can leave, is close to the plain core of *New York*'s rule. The offset against highway, education or other money makes a coercion reading more likely if a court treats the payment as a condition at all (`review-milestone-bcd.md` F-1).

### Testing Espen's claim

Espen, December 3: the risk "may be smaller than it sounds because it rests on a principle of states continuing payments they are already making."

- **What is right.** In the base year no state pays more than its current state share (`fair-financing/notes/states-2026-11-20.md`). Fairness and politics can be argued on continuity, and the clawback was sold the same way. It has been paid since 2006, and no court has struck it.
- **What doesn't hold, and why** (Judgment on the legal reading; the facts are sourced):
  1. **The payments states make today are not payments to the federal government.** They are each state's share of its own Medicaid program, which it chooses to run. Continuing an amount does not continue its legal basis. The legal question is whether Congress can **order** a state to pay, and the answer to that does not depend on the amount.
  2. **The clawback's defense depended on the very feature the plan removed:** the state's choice to stay in Medicaid. After the 2035 endpoint there is no Medicaid program left to make the payment its price.
  3. **"Already making" wears off over time.** The payment grows with a national index. On the note's proxy, 30 states' long-term care costs grew more than a point a year slower than that index, so in later years they would pay more than their own path (`states-2026-11-20.md`).
  4. **States keep none of the saving.** The clawback let states keep 10-25%, which helped make it "not a tax". At 100% the plan keeps nothing for the states, and G1 A removed the long-term care half-share that did leave them something.

**Verdict, Judgment:** the risk is roughly as large as it sounds, for the instrument as drafted. It would become small if the instrument were rebuilt on the clawback's real footing (part 4, option R).

### How likely a successful challenge is, and to which parts (Judgment)

| Part | Footing | Likelihood struck if litigated to the Supreme Court |
| --- | --- | --- |
| 2030-34 bridge condition (HLT-4.01) | A condition on new money; existing money untouched, like the Recovery Act's maintenance of effort | **Low** (under 10%) |
| Health payment while the state still runs Medicaid (FY2031-34), collected against Medicaid payments | Closest to the clawback, but HLT-7.17's words ("whether or not it keeps a Medicaid program") cut the condition link | **Moderate** (about 25-40%); low if redrafted as a Medicaid condition |
| Health and long-term care payments from the 2035 endpoint, offset against any federal payment | A direct order to pay, with no program to leave, and collection beyond Medicaid | **High** (about 60-75%) |
| Declining state's child care and pre-K share (FAM-2.08) | Collects for a program the state refused | **High** |

Points that move these numbers:
- *NFIB*'s seven-justice coercion holding and *Murphy*'s broad reading of anti-commandeering show today's Court is receptive to states' sovereignty claims.
- In *Talevski* (2023), a dissent argued that spending conditions themselves are "commands to States, qua States".
- A challenge is near-certain: in 2006 several states sued within months of the first payments.
- **The remedy** would follow *NFIB*: bar the collection and leave the plan standing. That is why the money is lost while the benefits continue (the "struck" cases below).
- **One ruling reaches all the payments,** because they share one instrument (`review-milestone-bcd.md` F-1).
- **Timing:** suits on enactment (2029) or at the first payment (2031), and a final ruling plausibly in FY2032-35.

## 3. The risk priced: whole federal budget first

What-if cases only; nothing is booked. "Struck" means the payment stops from the year shown and nothing replaces it, so the lost receipts become borrowing. Read from `models/data/whole-federal-budget.csv` (booked plan) and the script.

| Case | Deficit FY2035 | Deficit FY2040 | Deficit FY2056 | Debt FY2040 | **Debt FY2056** | Added debt FY2056 ($B) |
| --- | --- | --- | --- | --- | --- | --- |
| **Booked** | 4.73% | 4.25% | 3.73% | 116.0% | **113.5%** | 0 |
| Long-term care struck (from FY2035) | 5.12% | 4.91% | 4.92% | 119.2% | 127.3% | 13,200 |
| Health struck (from FY2031) | 5.55% | 5.37% | 5.71% | 122.5% | 137.2% | 22,694 |
| **Joint, one ruling, from the start** | 5.94% | 6.02% | 6.90% | 125.6% | **151.0%** | 35,894 |
| Joint, ruling takes effect FY2034 | 5.91% | 5.99% | 6.87% | 124.9% | 150.2% | 35,096 |
| Joint, ruling takes effect FY2036 | 4.73% | 5.93% | 6.79% | 123.1% | 148.3% | 33,276 |
| For reference: G1 A undone (long-term care back to 50%) | 4.92% | 4.58% | 4.33% | 117.6% | 120.4% | 6,600 |

**The joint case, year by year** ($B):

| FY | Lost receipts | Added interest | Deficit, booked | Deficit, if struck | Debt, booked | Debt, if struck |
| --- | --- | --- | --- | --- | --- | --- |
| 2031 | 63.1 | 1.2 | 1,617.2 | 1,681.5 | 109.4% | 109.6% |
| 2033 | 151.3 | 9.0 | 2,145.7 | 2,305.9 | 110.9% | 111.7% |
| 2035 | 513.0 | 32.6 | 2,128.7 | 2,674.3 | 111.9% | 114.4% |
| 2040 | 771.1 | 188.0 | 2,303.8 | 3,262.9 | 116.0% | 125.6% |
| 2045 | 1,002.0 | 431.3 | 2,551.5 | 3,984.8 | 115.5% | 132.9% |
| 2056 | 1,627.4 | 1,406.2 | 3,570.2 | 6,603.8 | 113.5% | 151.0% |

What this shows:
- **It is the largest single financing risk in the plan.** At 1.42% of GDP in FY2040 it is larger than the risks without D2 and without the wealth tax combined ($353.3B; `2-settlement.md` part 5).
- **When the ruling lands barely matters.** Almost all the cost falls after the 2035 endpoint, so a ruling in FY2034 or FY2036 still adds 35-37 points of debt by FY2056.
- **It moves the debt goal (`DEC-2026-12-03-01`) out of reach.** The booked plan is already 13.5 points above the goal of under 100% by FY2056. The joint case adds 37.5 points more.
- **Reversing G1 A does not reduce the legal risk.** The 50% rides on the same instrument and would fall with the 100%. Undoing G1 A costs 6.9 points of FY2056 debt, and its only gain is a smaller loss if the payment is struck.

## 4. Fallbacks: who pays if it is struck

Sizes in FY2040 unless stated; the debt effect is against 113.5% in FY2056.

| Option | Who bears it | Size | Debt FY2056 | Notes |
| --- | --- | --- | --- | --- |
| **G. The general fund** (the default under G27 A, as booked) | Everyone through borrowing, until R07-R17 finds an offset | $771B; 1.70% of GDP in FY2056 | **151.0%** if nothing else changes | Needs an offset of 1.70% of GDP to hold debt where it is booked. `DEC-2026-12-03-02` requires the offset to be named |
| **H. The health contribution's base rate** | Workers and households through the contribution | **+3.45 points** (3.80% to about 7.25%) at $223B a point (`2-settlement.md` part 5); long-term care alone +1.33, health alone +2.13 | About 113.5% (neutral, if raised in step) | The settlement's own anchor: at +1.58 points about 51.6% of workers came out ahead (part 7.1 point 4, on the take-home test as it stood then). At +3.45 points the A2 headline would very likely fall well below half (Judgment, extrapolated). It would need a new contingent trigger like G13's |
| **S. A smaller plan** | People served | About 10.5% of the single plan's gross cost ($7,345B in FY2040, `health-cost-review.md`'s sources table; not 18.1% of the $4,251B spending line, which is net of the federal money replaced and of half the states' payment); or long-term care alone: cutting its gross cost ($571B) by 52% replaces its own payment | About 113.5% if sized to match | Against the plan's commitments; Espen would choose what to cut. Delaying the 2035 long-term care start saves less than it seems, because the payment and the benefit start together |
| **K. Keep long-term care (and residual coverage) in Medicaid with a higher federal match** | States, inside a program they run | Roughly neutral on the payment line if states keep participating; the risk moves to take-up | Near booked | The classic cooperative footing, legally safe. It gives up the national, uniform long-term care benefit (HLT-9.01-9.08): states could narrow optional home care. A design reversal, not a fallback for after a ruling |
| **F. Cut other federal grants to states by formula** | States, through smaller grants | Capped by what grants remain after the plan absorbs Medicaid, which is less than the payment (`review-milestone-bcd.md` F-1) | Partial | A prospective cut that is not tied to state conduct is not a condition, so it is legally simpler. But it hits states by grant formula, not by what they used to spend, and it can't carry the full amount |
| **R. Redesign as an opt-in with a retained share** (recommended) | States opt in to the takeover; the federal government gives up a 10% share | **$77B** (10%); $116B at 15% | **117.2%** at 10%; 119.1% at 15% | See below |

**Option R in detail.**
- **The condition.** The federal government's takeover of a state's Medicaid acute care (the waves to 2035) and long-term care (from 2035) is the new money. A state that takes it pays the plan 90% of its former share, indexed, collected only against the plan's own payments for that state's residents and its remaining Medicaid funds.
- **A state that declines** keeps its Medicaid program, with its existing federal money untouched (so no *NFIB* threat). For its Medicaid population, the move to the plan waits until it joins. This is the ACA expansion's choice structure turned around: here **declining costs the state money**, because it keeps paying 100% of its share through Medicaid instead of 90% to the plan. Every state that joins is better off, as with the clawback.
- **Fiscal effect of holdouts:** small. A holdout's share keeps flowing to its own Medicaid providers, so the federal budget gets about the same result. The cost is in coverage design: that state's Medicaid enrollees stay on Medicaid longer. If Congress chose to move holdout states' residents anyway, with their states paying nothing, holdouts worth 20% of the payment would bring FY2056 debt to 124.0% (script, upper case).
- **Legal footing, Judgment:** firm. A condition on new money that leaves existing money untouched, that relates to the program it funds and that leaves states ahead is the clawback as the United States defended it. Likelihood struck: low (under 10-15%).
- **Fiscal effect:** about $77B in FY2040, rising with the payment; +3.7 points of debt in FY2056. That needs a named offset or Espen's explicit OK (`DEC-2026-12-03-02`); R07-R17 is the natural home.
- **G1 A under R:** long-term care is paid at the same uniform 90%. The 50% half-share is not needed for legal reasons, and the 10% gives states a reason to opt in.
- **Burden** (design lens): one yearly calculation per state, as booked, plus a one-time election. No new test for people.

**Recommendation** (labeled as such): **option R**, priced at 10% for now, with:
1. the residual risk (holdouts, or a ruling against the redesigned condition) on the general fund, with a row in `2-settlement.md` part 5's risk table;
2. no automatic health-contribution trigger: at the size of this risk the trigger would undo A2, and a residual risk under R is far smaller;
3. FAM-2.08's declining-state share dropped or turned into a condition on child care money, since it collects for a program the state refused.

Second choice: keep the drafted instrument and name **G** (the general fund) as the fallback, with the 1.70%-of-GDP offset listed in R07-R17. This stays on the same footing and carries the 60-75% risk.

## 5. Decisions for Espen

1. **Who pays if it is struck:** the general fund (G, the default today), the health contribution (H, +3.45 points), a smaller plan (S), or redesign now so a strike is unlikely (R)? *Recommended: R, with the general fund holding the small residual risk.*
2. **Does G1 A stand?** Its legal risk is the same as the 50% it replaced. *Recommended: yes in substance, at the redesign's uniform 90%.* Undoing it costs 6.9 points of FY2056 debt and removes no legal risk.
3. **The retained share** under R: 10% (+3.7 points of FY2056 debt, $77B in FY2040) or 15% (+5.6 points, $116B)? It needs an offset or your OK (`DEC-2026-12-03-02`). *Recommended: 10%.*
4. **Record the corrected size:** about $771B in FY2040 (1.42% of GDP), not $614B, and add the row to the settlement's risk table. *Recommended: yes.* This is the lead's to carry, since this note changes no file outside itself.

## What this note did not do

- It did not change HLT-7.17, HLT-9.09, FAM-2.08, the settlement or any input. Option R would be a design change in the care dossier and the settlement (tier 3), with a booking of its own.
- It did not re-price state by state. `states-2026-11-20.csv` has the base-year table if option R's retained share is varied by state.
- It did not settle the territories' treatment under R (HLT-7.28). Their amounts are small.
- Its legal readings are not a formal opinion. The care dossier's L4 legal review should confirm the statute sections named "to confirm at L4" and the *Texas v. Leavitt* denial's reporter citation.
