# Stage I sheet: a stated position for eight programs the plan does not replace

Role: the decision sheet for Espen (they/them) on the eight "unstated" rows of `models/data/budget/accounts/program-stances.csv` (ledger WS-044, `DEC-2026-12-11-07`; board "Owed" item 3). It prices each program's options, recommends one, and puts each item on its shelf by `charter/STANDARDS.md`, "Decision memos" (form: `charter/decision-sheet.md`). Status: for Espen, through the lead, December 18, 2026. **Nothing is booked and nothing is decided here.** Every figure is from the committed ledger on main (`833e66e`; the merge of `513fcc0` changed only the board), printed by `stances.py` and `goal_cost.py`; the commands are at the end.

## The whole federal budget first

From `python3 models/tools/goal_cost.py` and `models/data/whole-federal-budget.csv` (booked plan, main at `833e66e`):

| | FY2040 | FY2056 |
| --- | ---: | ---: |
| Overall federal deficit | $1,979B, 3.65% of GDP | $2,540B, 2.65% of GDP |
| Debt held by the public | 111.28% of GDP | **99.09% of GDP** |
| Gap to under 100% | | −0.91 point (passes) |

Debt account: −11.15 points still to offset (FY2056 debt is 11.15 points below the account's opening figure). 75-year test: passes (+0.24% of taxable payroll). Household tests: A2 81.7%, B3 7.0%, F2 thinnest +$240.

**The room depends on HS3-G6.** HS3-G6, the tax on gains at death, is not booked yet and is back with Espen (board, `charter/PROGRESS.md`, December 18). This sheet does not reopen that choice; it only reads the room each option would leave under 100% in FY2056: **option A** (INC-1U about 12% wider, plus reserve trim row 21) about 99.5%, leaving about **0.5 point**; **option B** (the per-person floor, with reserve trims 14, 15, 21 and 22) about 99.3%, leaving about **0.7 point**; **option D** (a floor that phases out, spousal deferral, the family home) is still being priced. Both A and B already use reserve trims to get there. Every costly option below is measured against that room.

## How to read the costs

- **What a stance is.** For each program the plan does not replace, the plan says one of: *keep* it at CBO's baseline; *restore* it to its FY2024 funding in real terms (FY2024 is the base year, `DEC-2026-12-01-15`); hold its FY2024 *share of GDP*; *fold it into* a plan program; or *redirect* its money to one (`DEC-2026-12-11-07`). Keep is a real choice too: it says out loud that the plan accepts CBO's path.
- **Which measure (#716's note).** Every stance here is set and priced on **budget authority**: what Congress provides, the "funding" of the account explorer and of the six restorations already booked (`models/bookings/restorations.py`). Outlays, what is actually spent in a year, can move differently, mostly because money from earlier years is still being spent. Where the two tell different stories, the item shows both. **CDC and EOIR are the two that flip**: on budget authority both stay above FY2024 in real terms, so restoring them costs nothing; on outlays both fall (CDC by 21%), so a restore measured on outlays would cost money. Consent item 9 asks Espen to confirm budget authority as the measure.
- **The cost.** Each option's cost is the gap to CBO's account baseline, FY2030-36 (the years CBO projects by account), from `stances.py --options`. A restore never cuts: a year where the baseline is above the FY2024 level costs zero.
- **The cost to the goals** is a quick estimate, not a model run: the option's FY2030-36 average share of GDP, held every year from FY2030 (`goal_cost.py --estimate yearly:2030:<share>`). Its points are printed to two decimals by `stances.py --estimates`, since the shelf line is 0.05 point. It slightly overstates a restore after FY2036, because a restored program's gap grows with prices, not with the economy.
- **Shelves.** A position that costs money is a commitment (`DEC-2026-12-11-07`, under the debt-first rule `DEC-2026-12-04-27`), so every item with a costly option Espen might choose sits on shelf 1, largest first. The two items whose every reasonable option costs nothing on the stance's own measure are consent items.

## At a glance

| # | Program | Outcome | Real change by FY2036 against FY2024: funding / spending | Options priced | Recommended | Its cost, FY2030-36 | FY2056 debt (estimate) |
| --- | --- | --- | --- | --- | --- | ---: | ---: |
| 1 | FEMA's Disaster Relief Fund | OUT-05 | −41% / −35% | keep; restore | **Keep** | $0 | 0 |
| 2 | NIH | OUT-13 | −6% / −10% | keep; restore; GDP share | **Restore to FY2024** | $25.9B | +0.26 |
| 3 | FCC Universal Service Fund | OUT-09, OUT-10, OUT-12 | −28% / −31% | keep; restore | **Keep** | $0 | 0 |
| 4 | Corps of Engineers, civil works | OUT-05 | −14% / −30% | keep; restore | **Keep** | $0 | 0 |
| 5 | Public broadcasting (CPB) | OUT-09, OUT-10 | −90% / −90% | keep; restore; fold into AI-10 | **Fold into AI-10 at the FY2024 level** | $4.5B, when AI-10 is booked | +0.04 |
| 6 | National Science Foundation | OUT-13 | −5% / −13% | keep; restore; GDP share | **Restore to FY2024** | $3.7B | +0.04 |
| 7 | CDC | OUT-03, OUT-13 | +7% / −21% | keep; restore; GDP share | **Restore to FY2024** (a floor; costs nothing) | $0 | 0 |
| 8 | Immigration courts (EOIR) | OUT-07 | +6% / −4% | keep; restore; fold into IMM-1 | **Fold into IMM-1** | $0 here | 0 |

Together the recommendations add about **+0.34 point** of FY2056 debt and about +0.13 of FY2040 debt (one `goal_cost.py` run of the three: "About +0.3 points of FY2056 debt"). That fits in the room HS3-G6's option A or B would leave (about 0.5 or 0.7 point), taking FY2056 to about 99.8% or 99.6%, but uses most of A's room; D's room is not known yet (question 10).

## Shelf 1. Commitments: Espen decides each one

### 1. FEMA's Disaster Relief Fund (OUT-05)

**What it does.** Pays for federal disaster response and recovery after a presidential declaration: aid to survivors, rebuilding public facilities, and the post-disaster mitigation grants. OUT-05 counts disaster losses and uninsured losses.

**What is happening to it.** The FY2024 figure is not a normal year. The fund's budget authority was $12-23B a year in FY2019-23, then $36.5B in FY2024 and $51.7B in FY2025, years carrying large emergency additions; FY2026 is $22.7B. CBO's baseline carries the regular appropriation forward, about $23B a year in today's dollars, flat in real terms ($24.8B in FY2030, $28.0B in FY2036). The "41% below FY2024" is mostly FY2024's extra money, not a cut.

**The question.** Should the plan hold the Disaster Relief Fund at CBO's baseline, or restore it to FY2024?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| **A. Keep at CBO's baseline (recommended)** | $0 | none |
| B. Restore to FY2024 in real terms | $126.6B ($19.1B); on outlays $89.6B ($13.2B) | `--estimate yearly:2030:0.0433`: about **+1.27 points** of FY2056 debt (99.1% → about 100.4%), FY2040 +0.49 |

No other stance fits: holding FY2024's share of GDP costs more still ($184.7B, about +1.84 points), and the plan has no program to fold the fund into.

**Why A.** Restoring would book FY2024's emergency money as if it came every year: about $17-19B a year, about twice the room HS3-G6's options would leave under 100%. Real disasters bring emergency appropriations under every option, as they do now; neither CBO's baseline nor the plan books them in advance. The plan already changes the fund where it matters for OUT-05: CLI-7 raises the post-disaster mitigation share from 15% to 20% and pays Public Assistance on estimates, both on this fund (`policy-accounts.csv`, CLI-7), and CLI-7K adds a standing mitigation fund of $3-6B a year and buyouts of $1.9-4.7B a year (`dossiers/clean-power/4-specification.md`, CLI-7K.01, CLI-7.01).

**What stays open.** Future emergency disaster money is outside both the baseline and the plan's fiscal tests. That is a risk to the debt figures, not a stance; it is noted for the risk register's owner (shelf 3).

### 2. NIH (OUT-13)

**What it does.** The National Institutes of Health fund most of the country's biomedical research, through grants to universities, hospitals and its own labs. OUT-13 ("the country leads in research") measures "federal research funding in real terms (NIH, NSF)", and no plan line funds NIH yet (`DEC-2026-12-11-01`).

**What is happening to it.** Budget authority was $47.9B in FY2024 and $47.0B in FY2026; CBO's baseline grows it with prices from there, so it stays about 6% below FY2024 in real terms for good (outlays about 10% below).

**The question.** Should the plan keep NIH at CBO's baseline, restore it to FY2024, or hold its FY2024 share of GDP?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| A. Keep at CBO's baseline | $0 | none |
| **B. Restore to FY2024 in real terms (recommended)** | $25.9B ($3.7B a year); on outlays $41.6B | `--estimate yearly:2030:0.0089`: about **+0.26 point** of FY2056 debt, FY2040 +0.10 |
| C. Hold FY2024's share of GDP (research grows with the economy) | $102.2B ($19.1B) | `--estimate yearly:2030:0.0345`: about **+1.01 points**, FY2040 +0.39 |

**Why B.** It answers OUT-13's own measure, real research funding, at a quarter of C's cost, and it matches how the plan already treated the programs Espen restored on December 1 (`DEC-2026-12-01-18`). Keep (A) would leave OUT-13's research measure below FY2024 permanently, which the outcome was written to prevent. C is the stronger "leads in research" stance, but it costs about a full point of FY2056 debt, more than the room any HS3-G6 option leaves.

**What stays open.** The money is not the whole of 2025's damage to research: grant terminations and the cap on universities' overhead costs are rules, not funding, and a restore does not undo them. If Espen wants those addressed, that is design work for a later dossier step, not a stance.

### 3. FCC Universal Service Fund (OUT-09, OUT-10, OUT-12)

**What it does.** Pays for phone and broadband service for low-income households (Lifeline), rural and high-cost areas, schools and libraries (E-Rate) and rural health care. It is not paid from taxes: phone companies pay a charge on their interstate revenues, set by the FCC each quarter to cover what the fund pays out, and pass it to customers' bills. CBO counts the charge as federal revenue and the payments as spending (for example, its 2016 estimate for H.R. 5525, where cutting Lifeline lowered both, and the deficit barely moved).

**What is happening to it.** Spending was $8.4B in FY2024 (budget authority); CBO projects it falling in dollars, to $7.8B in FY2036, about 28% below FY2024 in real terms. That is CBO's projection of what the programs will pay, not a cut Congress made.

**The question.** Should the plan accept CBO's path for the fund, or restore it to FY2024?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| **A. Keep at CBO's baseline (recommended)** | $0 | none |
| B. Restore to FY2024 in real terms | $15.3B ($3.0B) in spending; on outlays $18.3B | `--estimate yearly:2030:0.0051`: about **+0.15 point** on spending alone. If the FCC raises the phone charge to match, as it sets the charge each quarter to cover payouts, the debt effect is close to zero and the cost falls on phone bills instead |

**Why A.** Restoring would mostly mean a bigger charge on every household's phone bill, whatever its income, to pay for programs the plan has not designed. The plan has no connectivity design that says who should get more (Lifeline households, rural areas or schools). Keep says so plainly and leaves the fund's future to that design.

**What stays open.** Whether the fund should grow, and whether its charge should move to a wider base (broadband, or general revenue), is a design question for whichever dossier takes up connectivity. No other stance fits until then.

### 4. Corps of Engineers, civil works (OUT-05)

**What it does.** Builds and maintains flood control (levees, dams, coastal storm protection), navigation channels and harbors, and some water infrastructure, mostly through annual Energy and Water appropriations.

**What is happening to it.** Budget authority was $9.7B in FY2024 ($28.4B in FY2022, with the 2021 infrastructure law's money) and $8.5B in FY2026; CBO's baseline grows it with prices from there, about 14% below FY2024 in real terms. Outlays fall further, about 30%, as the infrastructure law's money finishes spending out.

**The question.** Should the plan keep the Corps at CBO's baseline, or restore it to FY2024?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| **A. Keep at CBO's baseline (recommended, a close call)** | $0 | none |
| B. Restore to FY2024 in real terms | $11.9B ($1.7B a year); on outlays $19.2B | `--estimate yearly:2030:0.0041`: about **+0.12 point** of FY2056 debt, FY2040 +0.05 |

Holding FY2024's share of GDP ($27.3B, about +0.27 point) does not fit: much of the Corps' budget is navigation, which has no reason to grow with the economy.

**Why A.** The plan's push on flood risk for OUT-05 runs through CLI-7K's mitigation fund, buyouts and wildfire work and CLI-8's building and flood standards, which are larger than the Corps' gap and aimed at the households most exposed. With 0.5-0.7 point of room after HS3-G6, mostly used by NIH's restore on option A, $1.7B a year for the Corps' general program is a lower priority than NIH. B is reasonable if Espen wants flood protection held at FY2024 as well; it is the first item to add back if room appears.

**What stays open.** Whether CLI-7K's large competitive projects should be open to Corps projects. That is clean power's design, not this stance.

### 5. Public broadcasting (CPB) (OUT-09, OUT-10)

**What it does.** The Corporation for Public Broadcasting passed federal money to about 1,500 local public radio and television stations and to national programming. OUT-09 and OUT-10 cover trusted information and civic life.

**What is happening to it.** Congress rescinded CPB's funding in 2025 ($535M a year in FY2024, per the legacy score inputs), and CPB's board voted to dissolve the corporation (Current, January 5, 2026). CBO's baseline keeps about $60-70 million a year, about 90% below FY2024. The plan already has a home for public media: AI-10, "Public media and FOIA", chosen at L1, which funds public broadcasting by a multi-year advance appropriation or a mandatory line so it cannot be rescinded year to year (`legacy/domains/domain-ai.md`, AI-10; `agenda/agenda.csv`). AI-10 rides AI-1, whose cost is held until designed (`DEC-2026-12-06-02`, row 8).

**The question.** Should the plan leave federal public media funding at today's near zero, restore it as its own row, or fold it into AI-10 at the FY2024 level?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| A. Keep at CBO's baseline (about zero) | $0 | none |
| B. Restore to FY2024 in real terms, as its own row | $4.5B ($0.68B) | `--estimate yearly:2030:0.0015`: about **+0.04 point**, FY2040 +0.02 |
| **C. Fold into AI-10, sized at FY2024 in real terms (recommended)** | $0 on this row; the same $4.5B on AI-1's line when AI-10 is designed and booked | the same, about **+0.04 point**, when booked |

**Why C.** Same money as B, but through the plan's own public-media design, which already answers the problem that ended CPB: funding that a single rescission can wipe out. A restore row for a corporation that no longer exists has nowhere to land. Keep (A) would leave OUT-10's footprint, already about $2B a year, falling by a quarter.

**What stays open.** Who delivers the money now that CPB is dissolved: a re-chartered corporation, or station grants through an existing agency. That is AI-10's design question, for the AI dossier.

### 6. National Science Foundation (OUT-13)

**What it does.** Funds basic research and science education across fields other than medicine (engineering, computing, physics, biology, social science), mostly through university grants.

**What is happening to it.** Budget authority was $9.2B in FY2024 and $9.3B in FY2026; CBO's baseline holds it about 5% below FY2024 in real terms (outlays about 13% below, as earlier money finishes spending out).

**The question.** Should the plan keep NSF at CBO's baseline, restore it to FY2024, or hold its FY2024 share of GDP?

| Option | Cost, FY2030-36 (FY2036 alone) | Cost to the goals (estimate) |
| --- | --- | --- |
| A. Keep at CBO's baseline | $0 | none |
| **B. Restore to FY2024 in real terms (recommended)** | $3.7B ($0.54B a year); on outlays $10.7B | `--estimate yearly:2030:0.0013`: about **+0.04 point**, FY2040 +0.01 |
| C. Hold FY2024's share of GDP | $18.4B ($3.5B) | `--estimate yearly:2030:0.0062`: about **+0.18 point**, FY2040 +0.07 |

**Why B.** The same reasons as NIH: it answers OUT-13's research measure, it is cheap, and it treats the two research agencies alike. C is affordable on its own but not beside NIH's restore within the room left.

**What stays open.** Nothing for this sheet.

## Shelf 2. Consent items: adopted as recommended unless Espen strikes one

The tool confirms each costs the goals nothing on the stance's own measure (`stances.py --estimates`).

| # | Item | Recommendation | Cost to the goals |
| --- | --- | --- | --- |
| 7 | **CDC** (OUT-03, OUT-13): the Centers for Disease Control and Prevention, the national public health agency (disease tracking, outbreak response, grants to state and local health departments) | **Restore to FY2024 in real terms, on budget authority.** CBO's baseline is already above that level (+7% by FY2036), so it costs nothing now; it states a floor, as WIC's restore does (`DEC-2026-12-01-18`). The plan's added CDC money stays where it is booked: CAP-7's staff, CAP-7S's biosurveillance, and NSC-8's pandemic preparedness when designed. Measured on outlays it would cost $19.6B ($2.5-3.1B a year): CDC's outlays fall because pandemic-era money is finishing spending out ($16.0B spent in FY2022 on $8.6B of new budget authority), not because funding is cut. Holding FY2024's share of GDP would cost $8.3B (+0.08 point) | none (confirmed by the tool) |
| 8 | **Immigration courts (EOIR)** (OUT-07): the Executive Office for Immigration Review, the Justice Department's immigration courts and appeals board | **Fold into IMM-1.** The plan already sizes the courts: IMM-3.08 repeals the judge cap and funds about 920 judge teams above today's 753 (about $13B over FY2030-39), booked on EOIR's account within IMM-1 (`policy-accounts.csv`). Keep and restore cost nothing on budget authority (+6% by FY2036; FY2025's one-time boost aside); restore on outlays would cost $0.4B over seven years | none (carried by IMM-1, already booked) |
| 9 | **The measure (#716's note)** | Stances are set, priced and booked on **budget authority**, as the six restorations already are; outlays are shown beside for comparison (`stances.py --measure out`). Costs from a stance are booked as outlays equal to the budget-authority gap, as `restorations.py` does | none (a convention) |

## Shelf 3. For information: nothing asked

- **The tool.** `stances.py` now prices a third option, the FY2024 share of GDP, for each unstated row, can price any option on outlays for comparison (`--measure out`), and prints each option's quick estimate to two decimals (`--estimates`); `test_stances.py` checks all three (this PR). No booked figure, input or rule changed.
- **Which third stance fits** was the sheet's judgment: the FY2024 GDP share for NIH and NSF (a research-intensity goal) and as a reference for CDC; fold-in for CPB (AI-10) and EOIR (IMM-1); none for FEMA, USF and the Corps, for the reasons in each item.
- **Notes for owners, not fixed here:**
  - Risk register: future emergency disaster appropriations sit outside the baseline and the plan's fiscal tests (item 1).
  - `models/data/budget/accounts/groups.csv`: PRG-NIH's and PRG-NSF's `outcome_id` is blank, while `program-stances.csv` and `charter/outcomes.md` now tie both to OUT-13 (`DEC-2026-12-11-01`). The ledger's owner.
  - When Espen answers, the lead's PR sets each row's `stance`, `status`, `decision` and `basis` in `program-stances.csv` (and `into` for a fold-in), and `test_stances.py`'s "the eight wait on Espen" test is retired. A costly stance is booked by its own plan row afterwards, with its offset (`DEC-2026-12-04-27`).

## Questions for Espen

Each is decided on its own.

**Commitments**
1. FEMA's Disaster Relief Fund: A, keep at CBO's baseline (recommended); B, restore to FY2024 (about +1.27 points).
2. NIH: A, keep; B, restore to FY2024 (recommended, about +0.26 point); C, hold FY2024's share of GDP (about +1.01 points).
3. Universal Service Fund: A, keep (recommended); B, restore to FY2024 (about +0.15 point on spending, near zero if the phone charge rises with it).
4. Corps of Engineers: A, keep (recommended, a close call); B, restore to FY2024 (about +0.12 point).
5. Public broadcasting: A, keep (about zero); B, restore as its own row; C, fold into AI-10 at the FY2024 level (recommended; B and C both about +0.04 point).
6. NSF: A, keep; B, restore to FY2024 (recommended, about +0.04 point); C, hold FY2024's share of GDP (about +0.18 point).

**Consent items** (adopted unless struck; none costs anything)
7. CDC: restore to FY2024 on budget authority, a floor that costs nothing now.
8. EOIR: fold into IMM-1, which already sizes the courts.
9. Stances are set and priced on budget authority, with outlays shown beside.

**Paying for it**
10. The recommended answers to 2, 5 and 6 add about +0.34 point. That fits in the room HS3-G6 leaves on option A (about 0.5 point) or B (about 0.7), but D's room is not known yet. Once HS3-G6 is settled, should they be booked on Espen's OK by decision ID if they still fit under 100% (the debt account's route for a cost with no offset), with the lead bringing an offset only if they don't (`DEC-2026-12-04-27`)? This sheet does not pick an offset.

## How it was measured, and its limits

- Commands, on main at `833e66e`:
  - `python3 models/tools/budget/accounts/stances.py --options` (costs on budget authority) and `--options --measure out` (on outlays);
  - `python3 models/tools/budget/accounts/stances.py --estimates` (each option's FY2030-36 average share of GDP and its quick estimate, to two decimals);
  - `python3 models/tools/goal_cost.py`, and `--estimate yearly:2030:<share>` for each line quoted, and `--estimate yearly:2030:0.0089 --estimate yearly:2030:0.0013 --estimate yearly:2030:0.0015` for the recommended set.
- The real changes in the at-a-glance table are FY2036 against FY2024, in FY2026 dollars on the explorer's GDP price index, from the ledger: OMB's actuals to FY2025 and CBO's February 2026 account baseline from FY2026. The insights note's percentages (`account-trajectory-insights.md`, lines 180-197) are outlays and match the second figure.
- Quick estimates are rules of thumb, not model runs, and are marked so until an option is booked. FY2037 on, a restored program's gap grows with prices (`restorations.py`), so a share of GDP held from FY2030 slightly overstates it.
- Outside sources: CPB's dissolution (Current, "CPB will dissolve following unanimous board vote", January 5, 2026; news reporting, data); CBO's treatment of the Universal Service Fund (CBO, estimate for H.R. 5525, June 21, 2016: the fund's transactions are in the federal budget, its collections counted as revenue). CPB's FY2024 appropriation of about $535M is from `legacy/archive/ideas-project-2029-cbo-score-simulator-inputs.md`, line 771, and agrees with the ledger's $0.58B of budget authority to within the ledger's own split of accounts.
