# Does the bill credit turn on SNAP's heating allowance for every SNAP household?

Role: analysis for Espen of an interaction between the secure floor's SNAP repeal (INC-2.01) and clean power's automatic bill credit (CLI-5H.01), raised in #764's "For the board" (question 1) and in `dossiers/secure-floor/7-validation.md`. Status: decided. Espen chose option (b) on December 24, 2026 (`DEC-2026-12-24-01`): "go with (b)". Its words are in CLI-5H.01 (`dossiers/clean-power/4-specification.md`), and the evidence is EV-CLP-786 to EV-CLP-792. Option (a)'s pricing below stays as the record of what was declined; it was not redone against the 2026 farm bill's baseline, which (b) made unnecessary. Nothing is booked. Every figure is project arithmetic on public data, not an official score.

## The answer in short

- **Yes, as now written.** The credit is a LIHEAP payment made on the household's behalf, it is far above $20, and it comes every year. Under the rule INC-2.01 restores, that alone gives a SNAP household the heating-and-cooling standard utility allowance (the HCSUA, the "heat and eat" link), whether or not it pays a heating bill.
- **Even without INC-2.01** the credit does this for households with an elderly or disabled member: the 2025 law kept the link for them.
- **Cost if allowed:** about 6 million more SNAP households get the allowance; about 3.6 million of them get a higher benefit, about $86 a month on average. That is about **$3.8 billion a year** (range $1.5-6.9 billion, FY2031) from the credit's first winter, 2029-30, on, plus about $1.8 billion for that first half-year in FY2030. Quick estimate: **about +0.3 point of FY2056 debt** (range +0.1 to +0.5).
- **Decided: option (b)** (`DEC-2026-12-24-01`). The act says the credit does not count as an energy assistance payment for SNAP's utility allowance, though it stays excluded from income. Cost: nothing beyond INC-2.01 as priced.

## 1. The rules

**The statute today** (7 U.S.C. 2014(e)(6)(C)(iv)(I), as amended by P.L. 119-21 sec. 10103(a); text at law.cornell.edu/uscode/text/7/2014, read December 23, 2026):

> "the standard utility allowance shall be made available to households with an elderly or disabled member that received a payment, or on behalf of which a payment was made, under the Low-Income Home Energy Assistance Act of 1981 ... or other similar energy assistance program, if in the current month or in the immediately preceding 12 months, the household either received such a payment, or such a payment was made on behalf of the household, that was greater than $20 annually"

What each part means for the credit:

| Question | Rule | Source |
| --- | --- | --- |
| Minimum payment | More than $20 a year. Before 2014 any amount counted, which is what "heat and eat" states used (payments as small as 10 cents) | 7 U.S.C. 2014(e)(6)(C)(iv)(I); Agricultural Act of 2014 (P.L. 113-79) sec. 4006; CRS R42591 |
| Payment to a utility on the household's behalf | Counts: "or on behalf of which a payment was made". The LIHEAP Act adds that the full payment is deemed spent on heating or cooling "without regard to whether such payments or allowances are provided directly to, or indirectly for the benefit of, such household", and "no distinction may be made" between the two | 7 U.S.C. 2014(e)(6)(C)(iv)(I); 42 U.S.C. 8624(f)(2)(A)-(B) [SRC-3886] |
| Timing | Paid in the current month or the 12 months before. A yearly credit keeps the allowance all year | same; 7 CFR 273.9(d)(6)(iii)(D)(3) |
| Records | The payment must be in dollars, and the state documents its date and amount; a payment scheduled for the current month may count | 7 CFR 273.9(d)(6)(iii)(D)(3)(ii)-(iv) (eCFR, as of December 1, 2026) |
| Elderly or disabled | Since July 4, 2025, only households with an elderly (60 or older) or disabled member get the allowance from a LIHEAP payment; others must show they incur heating or cooling costs. Their shelter deduction is also uncapped | P.L. 119-21 sec. 10103 [EV-SEC-508]; FNS information memorandum, September 4, 2025 |
| A "similar" program | A separate program paying heating or cooling help to low-income households also counts, so relabeling the credit outside LIHEAP would not by itself break the link | 7 CFR 273.9(d)(6)(iii)(D)(3)(i) |
| Income | LIHEAP payments are not income for SNAP | 42 U.S.C. 8624(f)(1) [SRC-3886] |

FNS's September 2025 memorandum: "Households without an elderly or disabled member are no longer eligible based on a payment of any amount from a LIHEAA program" and "must incur heating or cooling expenses". States apply this at application and, at the latest, at recertification. The regulation's text has not been changed since the 2024 rule (89 FR 91198); FNS implemented the 2025 law by memorandum. CBO priced sec. 10103 at about $5.9 billion over FY2025-34: about $100 a month less for about 3% of households [EV-SEC-038].

**Does INC-2.01 restore the pre-2025 rule exactly?** Yes, if the repeal strikes sec. 10103's words. INC-2.01 repeals "the energy-assistance and internet-expense changes" (`dossiers/secure-floor/4-specification.md`). Sec. 10103 only inserted words into 7 U.S.C. 2014(e)(6)(C)(iv)(I) and (k)(4); striking them gives back the 2014 rule: more than $20, the current or prior 12 months, payments on the household's behalf counted, and no elderly-or-disabled condition. The LIHEAP Act's deeming rule (42 U.S.C. 8624(f)(2)) was never changed, and the regulation still has the old text, so no new rule is needed.

**The 2026 farm bill changes none of this.** The Farm, Food, and National Security Act of 2026 (H.R. 11270; passed the House December 11 and the Senate December 18, 2026; enrolled December 19) does not amend section 5 of the Food and Nutrition Act, 7 U.S.C. 2014, where the utility allowance rules are, or the LIHEAP Act's 42 U.S.C. 8624(f). Its SNAP subtitle (secs. 4101-4119) delays the states' share of benefit costs by two years, to FY2030 (sec. 4102; CRS IN12723, IF12047), and deals with food definitions, retailers, EBT and reports. Whether it has been signed was not checked here.

## 2. Does the bill credit count?

CLI-5H.01 pays each household on SNAP, SSI, LIHEAP or FDPIR in the prior year a yearly credit, "Paid by the state LIHEAP office ... to the household's utility or fuel vendor ... or to the household where heat is included in rent", with no application. Its money is a mandatory credit on top of LIHEAP's block grant (`DEC-2026-12-22-04`). Against the rules:

- **A LIHEAP payment, or a similar one:** yes. The state LIHEAP office pays it from money tied to LIHEAP. Even under a separate heading it is "a separate home energy assistance program" for low-income households.
- **On the household's behalf:** yes. Paying the utility counts, and the LIHEAP Act forbids treating it differently.
- **More than $20:** yes. Clean power's costing puts it at about $400-500 a household (`dossiers/clean-power/6-cost.md`, memo 5 B). Scaling it down to fit the fixed sum would not bring it near $20.
- **Within 12 months:** yes, every year from winter 2029-30.
- **Records:** easy. The credit is matched from SNAP's own rolls, so the state already knows who got it and how much.

So once R1 passes, every SNAP household the credit reaches gets the HCSUA. That covers households with an elderly or disabled member from the first winter under current SNAP law, and all households once INC-2.01 also passes. INC-2.01 and the credit both ride R1, so they start together.

## 3. What it would cost

*Not redone.* This pricing predates the 2026 farm bill's SNAP baseline (#770). Espen's choice of (b) means it is not booked, so it was left as it stands. The farm bill does not touch the allowance rules; the baseline would mainly change the number of SNAP households in FY2030. The first half-year is also undercounted: a December or January credit leaves 8 or 9 benefit months in FY2030, not 6.

**Who gains.** In FY2024, before the 2025 change took effect, 63.1% of 21.6 million SNAP households already got the HCSUA, 8.5% got a smaller utility allowance and 27.0% got none (USDA FNS, *Characteristics of SNAP Households: FY 2024*, Table B.11). Those already on the HCSUA include today's heat-and-eat households, whose restoration INC-2.01 already prices (CBO's sec. 10103 figure). The credit adds the other two groups:
- **A smaller allowance** (8.5%): they move up to the heating allowance, a smaller step.
- **No allowance** (27.0%): mostly people whose utilities are in the rent, who live with others, or who are homeless. Some of them the credit may not reach. It pays a utility account, or the household where heat is in the rent. A homeless household has neither, and someone living rent-free in another person's home may not either.

**Who gains in money.** The allowance raises the benefit only if it raises the shelter deduction. That leaves out households already on the maximum benefit (37.1% of all households in FY2024, Table 3.6), households whose rent and allowance stay under half their income, and households at the shelter cap (13.8%, Table B.4; elderly and disabled households have no cap). Each extra dollar of deduction adds 30 cents of benefit, so a $500-600 allowance is worth at most about $150-180 a month.

**The estimate** (SNAP households in FY2030 with the cuts repealed; benefit gains in FY2030 dollars):

| | Low | Central | High |
| --- | --- | --- | --- |
| SNAP households | 19.5M | 21.0M | 22.0M |
| Share of no-allowance households the credit reaches | 50% | 75% | 95% |
| Share of smaller-allowance households the credit reaches | 90% | 97% | 100% |
| Share of the new allowance households whose benefit rises | 50% | 60% | 65% |
| Average gain, no allowance before | $75 | $100 | $130 |
| Average gain, smaller allowance before | $35 | $50 | $70 |
| **Households newly on the HCSUA** | **4.1M** | **6.0M** | **7.5M** |
| **of which with a higher benefit** | **2.1M** | **3.6M** | **4.9M** |
| Average gain among those (a month) | $61 | $86 | $115 |
| **Federal cost, a full year (FY2031)** | **$1.5B** | **$3.8B** | **$6.9B** |
| FY2030, the first winter (about half a year) | $0.75B | $1.8B | $3.4B |
| **FY2056 debt (quick estimate)** | **+0.1 point** | **+0.3 point** | **+0.5 point** |

It grows with SNAP (about 2.5% a year, as INC-2.01's path does).

How the table was built:
- **The central $100 gain** is CBO's figure for the households sec. 10103 cuts: non-elderly households with no heating bill of their own, mostly renters with heat in the rent [EV-SEC-038]. That is the same group the credit would reach.
- **The high case is close to what heat-and-eat states show today:** where nearly every SNAP household gets a nominal LIHEAP payment, nearly every household has the HCSUA. Vermont is at 99.1%, Rhode Island 93.5%, New Jersey 87.9% (Table B.11). Nationally the high case takes the share to about 97%.
- **The low case** is a credit that pays only households with their own utility account or heat in the rent, and smaller gains.
- **A cross-check:** the 2014 law's $20 threshold cut about 850,000 households by about $90 a month in about 16 heat-and-eat states, about $8.6 billion over FY2014-23 (CBO, reported in CRS R42591 and R43332). The central case is about four times as many households, nationwide instead of in 16 states.

The quick estimates, using CBO's GDP of $38,813 billion for FY2031:

```
python3 models/tools/goal_cost.py --estimate once:2030:0.75 --estimate yearly:2031:0.0040   # low: +0.1 point
python3 models/tools/goal_cost.py --estimate once:2030:1.84 --estimate yearly:2031:0.0097   # central: +0.3 point (FY2040 +0.1)
python3 models/tools/goal_cost.py --estimate once:2030:3.37 --estimate yearly:2031:0.0178   # high: +0.5 point (FY2040 +0.2)
```

**What is judged, not measured:** what share of no-allowance households the credit reaches; what share gain, and by how much; and the elderly-or-disabled share below. SNAP's quality-control microdata, which hold each household's shelter costs, income and allowance, would replace these with a household-by-household run; they could not be downloaded from here. A different answer would move the cost within the range. It would not change the recommendation unless the cost came out near zero.

**Elderly or disabled households.** These are half of all SNAP households (10.8 million in FY2024, Table 3.3). They are less often at zero net income, and their deduction has no cap, so they are probably about half the gain: about $1.9 billion a year at the central case (taking their share at 40-60%). This half of the cost follows from the credit alone, even with today's SNAP law.

## 4. Options

| Option | What the act says | Households helped | Yearly cost (central, range) | FY2056 debt |
| --- | --- | --- | --- | --- |
| **(a) Let the credit trigger the HCSUA** | Nothing; the credit counts like any LIHEAP payment | About 3.6M get about $86 a month more food help (2.1-4.9M) | $3.8B ($1.5-6.9B) | about +0.3 point (+0.1 to +0.5) |
| **(b) The credit does not count for the allowance** | The credit is not a payment under the LIHEAP Act or a similar program for 7 U.S.C. 2014(e)(6)(C)(iv) and 42 U.S.C. 8624(f)(2), but stays excluded from income under 8624(f)(1) | None beyond INC-2.01: households with real heating or cooling costs keep the allowance, and households given ordinary LIHEAP grants get it as before 2025 | $0 | 0 |
| **(c) It counts only for elderly or disabled households** | As (b), but the credit confers the HCSUA on households with an elderly or disabled member, matching the line the 2025 law drew | About 1.8M older or disabled households | about $1.9B | about +0.1 point |

- **(a)** Real help for people who need it. But it is a SNAP increase of several billion dollars a year that comes from an energy program's paperwork, not from a SNAP choice. It is uneven: it is worth more where the state's allowance is high, and nothing to households already on the maximum benefit. And it gives a heating allowance to households whose heat is already paid inside their rent, which SNAP already counts as a shelter cost.
- **(b)** Keeps the allowance tied to real costs and keeps INC-2.01 exactly as priced. SNAP offices ignore the credit, which is the simplest rule for states. It needs a few lines in R1, and they should also name 42 U.S.C. 8624(f)(2), the LIHEAP Act's own rule that a payment counts as a heating cost for SNAP. That paragraph has no "notwithstanding" clause of its own; the one in (f)(1) ("unless enacted in express limitation of this paragraph") guards only the income exclusion, which (b) keeps. Naming (f)(2) still avoids any argument that the two laws conflict. One risk to guard: if a state pays some households the credit instead of an ordinary LIHEAP grant, those households must not lose an allowance the grant would have given them. The act can say that ordinary block-grant payments count as now.
- **(c)** Follows a line Congress already drew, and helps the group with no shelter cap and the hardest time showing utility bills. It costs about half of (a), with the same objection about heat already paid in rent. It also keeps a split that INC-2.01 removes for ordinary LIHEAP, so the two rules would differ.

**Recommendation: (b).** The credit was designed and paid for as energy help (`DEC-2026-12-22-03`, `-04`); a $4 billion SNAP increase should be chosen as a SNAP choice, priced and shown on the decision sheet, not arrive as a side effect. If Espen wants more food help for these households, raising SNAP's benefit directly does it more evenly. INC-2.02 (the 45% earned income deduction) is the plan's existing example.

Suggested words for (b), for whichever act carries CLI-5H.01 (R1): "A payment under section [CLI-5H.01] shall not be considered a payment under the Low-Income Home Energy Assistance Act of 1981 or a similar energy assistance program for purposes of section 5(e)(6)(C)(iv) of the Food and Nutrition Act of 2008 (7 U.S.C. 2014(e)(6)(C)(iv)) or section 2605(f)(2) of the Low-Income Home Energy Assistance Act of 1981 (42 U.S.C. 8624(f)(2)); such a payment shall not be considered income or resources under section 2605(f)(1) of that Act. Payments from a State's block grant under that Act are not affected."

## Sources

- 7 U.S.C. 2014(e)(6)(C) and (k)(4), with the 2014 and 2025 amendment notes (Legal Information Institute's copy of the U.S. Code, current through P.L. 119-21's amendments; read December 23, 2026).
- 7 CFR 273.9(d)(6)(iii)(D) (eCFR, version of December 1, 2026).
- 42 U.S.C. 8624(f) [SRC-3886].
- P.L. 119-21 sec. 10103; CRS R48552 [SRC-3610, EV-SEC-508]; CBO, August 11, 2025 [SRC-3612, EV-SEC-038].
- USDA FNS, "Supplemental Nutrition Assistance Program Provisions of the One Big Beautiful Bill Act of 2025 – Information Memorandum", September 4, 2025 (second Trump administration; used here only for what it says states must do).
- USDA FNS, *Characteristics of SNAP Households: Fiscal Year 2024* (corrected version, 2026), Tables 3.3, 3.6, B.4, B.11; and FY 2023 (April 2025), Table B.11. These are quality-control data (counts), not analysis.
- CRS R42591 (February 2014) and R43332 (April 2014) on the 2014 farm bill's $20 threshold and CBO's estimates.

In the library and evidence registers: 7 U.S.C. 2014, 2024 edition [SRC-3885, EV-CLP-786]; P.L. 119-21 [SRC-1374, EV-CLP-787]; 42 U.S.C. 8624(f) [SRC-3886, EV-CLP-788]; 7 CFR 273.9 [SRC-3899, EV-CLP-789]; the FNS memorandum, a citation only because usda.gov refuses the fetch script [SRC-6623, EV-CLP-790]; the FY2024 characteristics report [SRC-3995, EV-CLP-791]; CRS R42591 [SRC-6622, EV-CLP-792]. H.R. 11270's enrolled text is saved by #770. The current-law U.S. Code text was read on law.cornell.edu (not a government host) and is not saved: the 2025 amendments are in P.L. 119-21 itself.
