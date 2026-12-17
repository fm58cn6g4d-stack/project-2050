# Education: cost

Role: section 6 of the education dossier: what each decided row costs, from the models, against what is booked; its fiscal-rule figures (yearly cost, permanent cost from FY2040, share of the plan-wide room); the items the model leaves out; the comparison Espen asked for between the student credit and a Pell living allowance; and how much of the debt goal's room the dossier uses. Status: draft (stage I step I-2), reviewed at L2 (`review-milestone.md`; its B-1 finds the IDEA share priced on a low growth rate, part 1 below). **Part 8 is the booking** (stage I step I-4, PR #710), run on the full model after the L2 milestone review's list, with Espen's OK (`DEC-2026-12-16-01`). Parts 1-7 are the quick estimates the decisions were taken on; part 7's community college choices are superseded by last-dollar (`DEC-2026-12-16-03`).

## How to read this section

- **Basis.** Booked figures are the budget model's: the education fund in `models/data/recovery-budget.json` (case `mixed`, nominal $B by federal fiscal year), EDU-5 and EDU-7 in the ledger (`models/data/inputs/ledger-bills.csv`, `fiscal-years.csv`). Every new cost is a **quick estimate** from `models/tools/goal_cost.py --estimate`, the rules of thumb in `models/data/debt-rules-of-thumb.csv`, against FY2056 debt as booked on main: **96.6% of GDP, 3.4 points of room** under the 100% goal (`DEC-2026-12-03-01`). Each is marked as an estimate until booked. GDP is the budget model's (FY2033 $41.8T, FY2040 $54.2T).
- **Spending and revenue stay apart.** EDU-5.05 (the student credit) and EDU-7.01 (the scholarship-credit repeal) are revenue lines; everything else is spending.
- **What each input is** (`dossiers/TEMPLATE.md`): *commitment* (decided), *working assumption* (with basis and range), *open question* or *study in implementation*.
- **The fund and debt.** The education fund's rate is held at 1.65 points (`DEC-2026-12-06-04`), so a change in what the fund pays moves its reserve, and booked debt counts the fund's reserve as lowering what the Treasury borrows (`dossiers/foundations/fair-financing/memos/R07-R17-stage2-close.md`, batch 9). So every row below moves debt in full, whichever account pays it.

## 1. The answer in one table

| Row | Provision | What changes against the booking | Quick estimate | FY2056 debt | FY2040 debt | Input |
| --- | --- | --- | --- | --- | --- | --- |
| Title I and IDEA as booked, mandatory | EDU-1.01, 2.01 | Nothing, except the hold-harmless | $2B once FY2033, $1B once FY2034 | +0.0 | +0.0 | Commitment |
| Staff: hard-to-staff pay and mental-health grants | EDU-4.01, 4.02 | Replaces the FY2030-32 grants ($42.8B) with a permanent line | $11B, $3B, $7B saved once FY2030-32; 0.027% of GDP a year from FY2033 (about $11B) | **+0.6** | +0.2 | Commitment; size a working assumption (part 3) |
| Pell to $9,500 and repayment at the bottom | EDU-5.01, 5.03 | None: as booked | 0 | 0 | 0 | Commitment |
| Pell's maximum kept whole | EDU-5.02 | New | 0.032% of GDP a year from FY2030 (about $12B) | +0.9 | +0.4 | Commitment; size CBO's baseline via CRFB |
| Free community college | EDU-5.04 | New | 0.035% of GDP a year from FY2031 (about $14B) | +1.0 | +0.4 | Commitment; size a working assumption |
| The $500 credit for dependent students | EDU-5.05 | New (revenue) | 0.005% of GDP a year from FY2030 (about $2B) | +0.1 | +0.1 | Commitment; size a working assumption ($1-7B) |
| Workforce Pell's looser test | EDU-5.06 | New | 0.001% of GDP a year from FY2031 (under $0.5B) | +0.0 | +0.0 | Working assumption |
| Successor department, transition | EDU-6.01 to 6.05 | New, one-time | $0.5B FY2030, $0.5B FY2031 (about $1B) | +0.0 | +0.0 | Working assumption (part 4) |
| Scholarship-credit repeal | EDU-7.01 | None: as booked (about $4B a year saved) | 0 | 0 | 0 | Commitment |
| AI rules, AI grants, research center, data systems | EDU-8.01, 8.02, 10.01-10.03 | Replaces the held zero | 0.0045% of GDP a year from FY2030 (about $2B) | +0.1 | +0.1 | Commitment; size the legacy estimate |
| Universal meals, Summer EBT at $60 | EDU-3.01, 3.02 | None: as booked | 0 | 0 | 0 | Commitment |
| **All decided rows together** | | | the terms above, run together | **+2.9** | **+1.0** | |

The run for all rows together:

```
python3 models/tools/goal_cost.py --estimate once:2033:2 --estimate once:2034:1 \
  --estimate once:2030:-11 --estimate once:2031:-3 --estimate once:2032:-7 --estimate yearly:2033:0.027 \
  --estimate yearly:2031:0.035 --estimate yearly:2030:0.005 --estimate yearly:2030:0.0045 \
  --estimate yearly:2030:0.032 --estimate yearly:2031:0.001 \
  --estimate once:2030:0.5 --estimate once:2031:0.5
```

**Cost to the goals** (quick estimate, not a model run): about +2.9 points of FY2056 debt (96.6% → about 99.5%); gap to under 100%: about −0.5 points. FY2040 debt about +1.0 points. Household tests: not estimated here.

**One figure not in the table:** IDEA's promise is a share of average per-pupil spending times children served (EDU-2.01), and the booked dollars assume that base grows 2.5% a year. If it grows with nominal GDP (about 3.6%), the same share costs about $10B more in FY2040 and about +0.5 point of FY2056 debt; at 4.5% (spending plus the recent rise in children served), about +1.1 (project arithmetic with the rules of thumb; `review-milestone.md`, B-1). The register's own data show the base rising faster than 2.5%: the share fell from 10.9% in FY2024 to 10.2% in FY2025 on a flat grant [EV-EDU-010] [EV-EDU-070]. The booking prices it on nominal GDP (part 8, item 1).

**The plain answer: the decided rows use about 2.9 of the 3.4 points of room, about 85% of it, and leave about 0.5 (99.5% of GDP in FY2056).** Espen's sheet carried about +2.5 points (96.6% to about 99.2%) on the memos' figures; the difference is memo 2 B's size (part 3), about +0.3, and the department's transition (part 4), under 0.05 point. Adding a Pell living allowance on top (part 5) would take another 0.3, to about 99.8%. FY2040 debt rises about 1.0 point, above the FY2040 checkpoint (110.38%, `DEC-2026-12-05-14`), so the booking row needs Espen's OK under its own decision ID (`models/tools/goal_cost.py`, checkpoints); the memo decisions chose the designs and do not stand in for it (`review-milestone.md`, C-2). FY2050 debt rises too, against its 101.71% checkpoint. The 95% aim (`DEC-2026-12-05-11`), missed today by 1.6 points, would be missed by about 4.5 (99.5% against 95%).

## 2. The fiscal-rule figures

On the same basis as the booking: the new yearly costs, in shares of GDP, are permanent from FY2040.

| Figure | Value | Note |
| --- | --- | --- |
| Yearly cost, FY2033 | about $44B | Staff $11B, Pell kept whole $13B, community college $15B, the rest about $4B (the FY2030-32 savings are over by then) |
| Permanent cost from FY2040 | about 0.104% of GDP, about $56B in FY2040 | Staff 0.027%, community college 0.035%, Pell kept whole 0.032%, credit 0.005%, research and AI 0.0045%, Workforce Pell 0.001% |
| Share of the plan-wide room | about 2.9 of 3.4 points of FY2056 debt (about 85%) | Quick estimate; the room is shared with every dossier not yet booked |
| Booked beside it | Education fund outlays $394.9B in FY2040 (Title I $38.5B, IDEA $54.8B, meals $81.0B, pipeline $2B, care's share $218.5B); EDU-5 $24.3B in FY2039; EDU-7 about −$4B a year | The fund's outlays and EDU-5 already count in the 96.6% |

**Title I and the staffing cliff, fixed.** The P4 hold left two booking artifacts (`3-design.md`, "For the board"). Both are fixed by Espen's answers:

| $B | FY2030 | FY2031 | FY2032 | FY2033 | FY2034 | FY2035 | FY2040 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Title I, booked | 30.0 | 31.3 | 32.6 | **30.9** | 31.9 | 32.9 | 38.5 |
| Title I, with point 6 (EDU-1.01) | 30.0 | 31.3 | 32.6 | 32.6 | 32.6 | 32.9 | 38.5 |
| Staffing grants, booked (teacher pay, para and mental health) | 11.0 | 13.6 | 18.2 | **0** | 0 | 0 | 0 |
| Staff, decided (EDU-4.01, 4.02; working size) | 0 | about 10.5 | about 11 | about 11 | about 12 | about 12 | about 15 |
| Pipeline (EDU-4.03), booked and kept | 5.0 | 5.0 | 5.0 | 5.0 | 3.7 | 2.7 | 2.0 |

The supplement starts in school year 2030-31, so FY2030 pays nothing and saves the booked $11B; from FY2033 the line continues at about 0.027% of GDP rather than stopping.

## 3. Memo 2 B's size: about twice the memo's figure

Memo 2 priced the supplement at about $5B a year for "about 1 million" teachers, a judgment it flagged as evidence still needed. NCES's counts put the eligible group near 2.25 million:
- There are 3.76 million public-school teachers [EV-EDU-051] (3.8 million [EV-EDU-050]; 3.23 million full-time equivalents [EV-EDU-052]).
- 24.9% of students are in schools above 75% low-income [EV-EDU-053], 20.4% in rural schools, and only 17.2% of rural students are in high-poverty schools [EV-EDU-054] [EV-EDU-055]. Using students for teachers, (a) or (b) covers about 41.8%.
- 31.0% of teachers have a main assignment in special education (14.4%), English as a second language (2.0%), mathematics (7.9%) or natural sciences (6.7%) [EV-EDU-056] [EV-EDU-058], spread about evenly across school types (special education is 14.8% in high-poverty schools, 13.5% in rural, 13.4% in the lowest-poverty) [EV-EDU-057].
- Treating field as independent of place: 1 − (1 − 0.418) × (1 − 0.310) = about 60%, about 2.25 million people by headcount, 1.9 million in full-time equivalents (project arithmetic; bounds 42-73%).

*Working assumption:* about 1.9 million full-time equivalents (the supplement is paid per full-time teacher, pro rata for part-time) at $5,000, about $9.5B, plus $1B of mental-health grants: about $10.5B in FY2031 (0.027% of GDP from FY2033), range $9-13B. *Cost of being wrong:* each 0.1% of GDP is about 2.7 points of FY2056 debt, so the range is about ±0.1 point. The design is Espen's, so this section does not narrow it; part 7 gives the sizing choices. Memo 2's "+0.3 points" becomes about +0.6.

## 4. The successor department's transition cost

Espen's decision asked for the transition cost (`DEC-2026-12-14-05`).

- **What a new department has cost.** CBO estimated that setting up the Department of Homeland Security, 170,000 people from 22 agencies, would cost about $3 billion over 2003-2007 as introduced [EV-EDU-060] and about $4.5 billion as reported, with a new headquarters [EV-EDU-061]; most of it was continuing administration, with about $150 million of one-time costs in the first year. The Education Department itself opened in 1980 with 8,002 positions and about 160 programs, and said its transition was paid from existing administrative money, with no added appropriation [EV-EDU-063] (the Department's own account).
- **The size of this one.** The successor gathers the Department (3,544 staff used in FY2025 [EV-EDU-069], which the floors rebuild to its 2025 level), Labor's training programs ($10.4B in FY2026 for all of the Employment and Training Administration, of which WIOA's adult, youth and dislocated-worker grants and Job Corps about $4.7B [EV-EDU-064]) and HHS's early-learning offices (Head Start $12.4B, the child care block grant $8.8B [EV-EDU-064]). It moves perhaps a few thousand federal staff, a few percent of DHS's.
- **Working assumption:** about $1B once over FY2030-31 (range $0.5-2B): systems for grants and payments joined, the re-designation's legal and signage work, office space for the returned programs, and the IT that the 2025 moves broke. It keeps the old department's identity (EDU-6.01) precisely so as not to pay DHS's price of new legal plumbing. The staff themselves are CAP-7's (booked). *Cost of being wrong:* at $2B, still under 0.05 point.
- **Cost to the goals** (quick estimate): `--estimate once:2030:0.5 --estimate once:2031:0.5`: about +0.0 points of FY2056 debt.
- **The larger cost is time, not money.** GAO found that productivity falls right after a merger and that a full transformation often takes at least 5 to 7 years [EV-EDU-062]. That is why the transfers wait until each program's own launch is past (EDU-6.05) and why the money rows run through offices that keep their formulas (`5-delivery.md`, part 2).

## 5. The student credit against a Pell living allowance (Espen's comparison)

Espen chose (b), the $500 credit for dependent students aged 19-23, and asked for (c), a Pell living allowance, to be estimated and compared (`DEC-2026-12-14-04`). Both are drafted in `4-specification.md` (EDU-5.05; the box under EDU-5).

| | (b) The $500 credit for dependent students (decided) | (c) A $1,000 Pell living allowance (for comparison) |
| --- | --- | --- |
| Who gets it | Families claiming a dependent aged 19-23 enrolled at least half time, through the child credit's income range (middle and upper-middle incomes; the credit phases out with the child credit) | Students who qualify for the maximum Pell Grant: an SAI of 0 or below or family income within 175-225% of poverty [EV-EDU-159]; nearly 60% of recipients had incomes of $30,000 or less in 2023-24, nearly all eligible for the maximum [EV-EDU-152] |
| How many | Not measured: IRS reports the $500 credit only with the child credit [EV-EDU-135] | About 3-4.5 million a year (project arithmetic on 7.3-7.6 million recipients [EV-EDU-150] and the 60% share); half independent adults [EV-EDU-151] |
| Amount | $500 a year | $1,000 a year, prorated by enrollment |
| What it covers | Anything; paid once a year at tax time | Housing, food and transport, where the gap is: after grants, community college students still need about $9,700 for housing and food [EV-EDU-154]; budgets show $11,260-$14,430 for housing and food [EV-EDU-153] |
| Cost | About $1-3B a year (judgment; at most the whole credit's $5-7B) | About $3-4.5B a year: CBO's figures put the $1,060 add-on at $5.3B a year [EV-EDU-155], about $500M for each $100 on the whole maximum [EV-EDU-156] [EV-EDU-157]; the allowance goes to about half the recipients |
| Cost to the goals | 0.005% of GDP from FY2030, about +0.1 points of FY2056 debt | 0.0097% of GDP from FY2031 (about $4B), about +0.3 points of FY2056 debt (96.6% → about 96.9%); FY2040 debt about +0.1 points |
| Paperwork | None new: the return families file, enrollment from Form 1098-T | None new: paid with the Pell disbursement |
| Evidence it works | None specific; a small cash credit to middle-income families | Grant aid raises persistence 1.5-2 points per $1,000 [EV-EDU-220]; Pell's extra aid raised completion and earnings in Texas [EV-EDU-219]; 23% of students were food insecure in 2020 [EV-EDU-130] |
| Overlap | Little: dependent students 19-23 in families above Pell's reach | With part 1: Pell recipients already gain from $9,500, and community college students from free tuition (last-dollar since `DEC-2026-12-16-03`, so Pell pays tuition first and the match the rest) |

**What the comparison shows.** They help different people. (b) restores what Espen's direction named, the credit families above Pell's reach lost (`DEC-2026-11-12-09`). (c) costs about twice as much and goes to the students with the least money and the strongest evidence of benefit, at the point where they drop out. They are not substitutes: (b) cannot reach independent students, and (c) cannot reach families above Pell. Espen chose (b) alone as decided (`DEC-2026-12-14-11`), over (c) as well (about +0.3 more, total about 99.8%) or (c) instead of (b) (about +0.2 net).

## 6. Toward IDEA's 40% share (the direction, not a cost)

Espen asked for cost-effective ways to keep IDEA's promise (`DEC-2026-12-14-01`). The gap is large: Part B grants to states paid about 10.2% of average per-pupil spending in FY2025, a quarter of the way to 40% [EV-EDU-070] (memo 1's "about 14%" in FY2030 is the fund's booked path for that year, on the project's own APPE growth, not a measured figure); the IDEA Full Funding Act would authorize $69.6B by FY2035 [EV-EDU-071]; no CBO score of it was found. As booked, the fund reaches about 28% by FY2040 (EDU-2.01). Memo 1 B, 40% by FY2036, stays the first claim on freed room: about +1.1 points of FY2056 debt, more than the 0.4 left.

What EDU-2.03 does now, at little or no cost:

| Route | What it buys | Cost | Evidence |
| --- | --- | --- | --- |
| 1. Close the local offset on the new money (sec. 613(a)(2)(C)) | After the 2009 Recovery Act's $11.3B IDEA increase, districts used this rule to cut almost $1.5B of their own spending in 2010; GAO found nearly a quarter of districts cut local special-education spending. Barring it on the fund's increase keeps every federal dollar additional | None to the rows | EV-EDU-074, EV-EDU-075, EV-EDU-076 |
| 2. Keep health coverage paying schools | Medicaid paid schools more than $5.98B for health services in 2021, against $14.1B of federal IDEA money; CMS's 2023 rules let schools bill for covered services even when free to others. The single health plan must keep paying schools for IEP services, or districts lose about two fifths of a federal share they now have | None to education; a health-flagship seam | EV-EDU-077 |
| 3. A high-cost pool first, when the share steps up | The 5% of students with the most significant needs cost states more than three times the average [EV-EDU-073]; IDEA already lets states reserve 10-10.5% of state-level money for a risk pool [EV-EDU-072]. Paying the first part of any step through such a pool puts the federal share where district budgets break. A student with a disability costs about 1.9 times a general student on average [EV-EDU-079] | Nothing until a step is taken; inside the step's cost | EV-EDU-072, EV-EDU-073, EV-EDU-079 |
| 4. The step itself (memo 1 B) | 40% by FY2036 | About +1.1 points | Memo 1 |

What is *not* a route: lowering identification. Federal funding is already counted by census, not by diagnosis, and the evidence that money raises identification is one study's view (Cullen, Texas) [EV-EDU-078].

## 7. If the total crossed 100%: sizing and phasing choices for Espen

The decided rows come to about 99.5% on quick estimates, under the goal by about 0.5 point. That margin is thin: other dossiers' bookings, a faster rise in per-pupil spending (EDU-2.01 states a share, not dollars) or the living allowance would take it. This section trims nothing Espen decided; these are the choices, should Espen want room back; Espen took none for now (`DEC-2026-12-14-14`). Each is a quick estimate against the full package.

| Choice | Saves (FY2056 debt) | What it gives up |
| --- | --- | --- |
| Memo 2 B sized to the memo's figure: $5,000 for teachers in the highest-poverty schools only (about 0.94 million by headcount, 0.8 million full-time), mental-health grants kept | about −0.3 | Rural and shortage-field teachers outside high-poverty schools |
| Memo 2 B at $2,500 for the full group | about −0.3 | Half the pay; Clotfelter's $1,800 bonus still cut turnover 12% [EV-EDU-210] |
| Community college phased in: 1/3, 2/3, full over FY2031-33 | under −0.1 | Two years of slower access |
| Community college limited to students with family income under $125,000 | about −0.3 (judgment: a third of the cost) | Universality, and the simple promise that moved enrollment [EV-EDU-221] |
| Pell kept whole through a 2027-28 appropriation (if one passes) | up to −0.9 | Nothing; it falls away by itself (EDU-5.02) |

## 8. The booking (stage I step I-4)

The decided rows booked on the full model, after the L2 milestone review's list ("What must happen before booking"), with Espen's OK (`DEC-2026-12-16-01`), the checkpoints reset to this path (`DEC-2026-12-16-02`) and free community college last-dollar (`DEC-2026-12-16-03`). Written by `models/bookings/education_booking.py`, which the inputs must equal (`test_fiscal_education.py`); the debt account carries two rows for PR #710.

**Cost to the goals** (the model, against main): FY2056 debt **99.07%** of GDP (96.64% before, +2.43 points), **under 100% by 0.93 point**. FY2040 debt **111.26%** (+0.89 points) and FY2050 **103.55%** (+1.84), now the checkpoints (`DEC-2026-12-16-02`; 110.38% and 101.71% before). FY2040 deficit +$67.8B. Social Security's 75-year test passes (+0.24% of payroll); A2 81.7% and B3 7.0% do not move; F2's thinnest year rises to +$237 (from +$181).

Espen was asked at the first-dollar figures (FY2040 111.47%, FY2050 103.98%, FY2056 99.65%, +3.01 points); last-dollar community college takes about 0.58 point off FY2056. The model's +2.43 is IDEA's re-estimate (+0.71) and the bookings (+1.73). The quick estimate in part 1 was +2.9 points without IDEA's growth (B-1); the bookings come in under it mainly because Pell's shortfall shrinks in dollars (item 4) and community college is last-dollar.

### What is booked

| Row | What | FY2030-39 | FY2040 | Where |
| --- | --- | --- | --- | --- |
| IDEA (EDU-2.01) | The booked share of APPE (about 14% FY2030, 21% FY2032, 27% FY2033, 28% FY2040, held after) on a base that grows with nominal GDP, never falling a year | $43.2B → $50.0B in FY2033 | $69.1B (was $54.8B); FY2056 $122.1B (was $93.4B) | The fund (`assumptions.json`, idea) |
| Title I (EDU-1.01) | The booked path, never below the prior year: $32.6B in FY2033 and FY2034 (was $30.9B, $31.9B) | +$2.4B | $38.5B | The fund (title_i) |
| Staff (EDU-4.01, 4.02) | $5,000 for 1.9 million FTE plus $1B, from FY2031, grown 3.5% a year; replaces the FY2030-32 grants ($11B, $13.6B, $18.2B) | $10.5B in FY2031 | $14.3B | The fund (staff; teacher and para_mental now zero) |
| EDU-5.02 | Pell's discretionary maximum kept whole: CBO's net shortfall by year [EV-EDU-314] | $90.3B ($10.3B FY2030 → $7.6B FY2039) | $7.2B; $3.2B in FY2050 | New row |
| EDU-5.04 | Free community college, last-dollar: 42% of the first-dollar match (0.035% of GDP) from FY2031 [EV-EDU-315] | $59.8B | $8.0B | New row |
| EDU-5.05 | The $500 credit, $2B a year, flat in dollars | $20.0B | $2.0B | New revenue row |
| EDU-5.06 | Workforce Pell's test, 0.001% of GDP from FY2031 | $4.1B | $0.5B | New row |
| EDU-6 | The transition, $1B over FY2030-35 (0.1, 0.25, 0.25, 0.1, 0.1, 0.2) | $1.0B | 0 | New row |
| EDU-8 | EDU-8.02 ($0.9B), 10.01 ($0.5B), 10.02 ($0.3B) from FY2030, grown with GDP | $20.2B | $2.5B | Its existing row (was held at zero) |
| EDU-10.03 | The evaluation set-aside, a fixed $300M a year from FY2031 grown with GDP, added on top of every row (memo 7 B, `DEC-2026-12-17-01`; was 0.5% of IDEA, meals, Pell's increment and the match, $6.8B and $0.9B) | $3.1B | $0.4B | New row |
| LAB-9 (work) | The service award at the Pell maximum ($9,500 from FY2031, indexed) | +$1.9B | +$0.3B | Work's path (`dossiers/work/tools/work_path.py`) |

The staff row books memo 2 B at the size Espen kept, about 1.9 million full-time equivalents at $5,000 plus $1B (`DEC-2026-12-14-10`). The debt account's #710 booking row cites memo 2's `DEC-2026-12-14-02` but not `-14-10`; rows on main are history and are never edited (`charter/STANDARDS.md`, "The debt goal"), and a correction row is for a figure, not a citation, so the link is recorded here (the #710 review's second note).

### The review's list, item by item

1. **IDEA's share, priced honestly** (B-1). *Working choice:* the base (average per-pupil spending times children served) grows with **nominal GDP**. Per-pupil spending is mostly pay and follows GDP per child over long periods; children served follow the child population at a steady identification rate; so the product follows GDP. The share path is the booked one to FY2040 (about 28%) and held there after, where the stated path ends. Beside it, run on the full model:

   | IDEA's base grows | FY2040 IDEA | FY2056 IDEA | FY2040 debt | FY2056 debt |
   | --- | --- | --- | --- | --- |
   | 2.5% a year (memo 1's assumption) | $54.8B | $81.4B | 111.06% | 98.25% |
   | **Nominal GDP (booked)** | **$69.1B** | **$122.1B** | **111.26%** | **99.07%** |
   | 4.5% a year (spending plus the rise in children served) | $74.7B | $151.1B | 111.32% | 99.48% |

   FY2056 stays under 100% on all three. The debt account records the change as a re-estimate of the decided share (+0.71 point), not a new booking.
2. **Payment mechanics** (L-3, A-1, M-3):
   - *Where EDU-10.03's 0.5% came from* (working choice of #710, replaced by memo 7 B's fixed $300M a year from FY2031, grown with GDP, added on top of every row, `DEC-2026-12-17-01`; booked by the December 17 bookings PR, about −0.02 point of FY2056 debt). For Title I and the staff supplement it is reserved inside the national amount, the mechanism ESEA's evaluation authority (sec. 8601) uses for its programs (whether it reaches Title I today is checked at L3; EDU-10.03 gives the authority either way): no added cost, and a district's formula share barely moves. For IDEA, meals, Pell's mandatory increment and the community-college match it is **added on top**: IDEA's statute states a share, meals' per-meal rates and Pell's award are set in law, and the match is set per student, so a reservation would cut a promise Espen decided. Cost about $0.9B in FY2040 (A-2's cap remains a cheaper choice if Espen wants one).
   - *First- or last-dollar* (A-1): **last-dollar, Espen's choice** (`DEC-2026-12-16-03`). The match pays 75% of the in-district tuition and fees each covered student still owes after Pell and other grant aid. Urban Institute analysts found that 52% of full-time community college students already had tuition covered by grants and that the rest paid $3,590 of $4,866 net, so grants leave about 42% of community college tuition unpaid [EV-EDU-315]; Georgetown CEW's figures for all public colleges give 48% [EV-EDU-316], the high end. The booking prices EDU-5.04 at 42% of the first-dollar working figure. EDU-5.01's $9,500 Pell would cover more tuition than in 2015-16, so the share is if anything lower. The 42% is measured on full-time students; part-time students and adults returning to retrain, whom the match also covers, apply for aid less often, so grants likely leave more of their tuition unpaid. That gap is why the range runs to 48%: priced there, the match would cost about 0.002% of GDP a year more, about +0.06 point of FY2056 debt, still under 100% (the #710 review).
   - *Who the match pays for* (M-3): last-dollar settles it. The match is worked out per student from the aid records the college already keeps, for the first-time and returning students the promise covers; no new count.
3. **The ledger without double counting** (D-2). EDU-8.02, 10.01 and 10.02 fill EDU-8's existing row ($1.7B a year); AI-1 keeps the rules and no money. New rows for EDU-5.02, 5.04, 5.05 (revenue) and 5.06; EDU-5's description now names the decided repayment design (no "SAVE-style"). EDU-4.01, 4.02 and the hold-harmless are in the fund's components.
4. **What the quick estimates flattened** (D-3, C-1). EDU-5.02 follows CBO's Pell baseline year by year [EV-EDU-314]: the net shortfall with 2026 funding grown with prices, CBO's convention, $10.3B in FY2030 to $8.6B in FY2036, then the table's own growth rates (cost +0.6% a year, funding +2.0%) to $3.2B in FY2050, after which the row grows with GDP. The flat-funding line, $12.3B to $13.7B, is the high end ($133.5B over FY2030-39). The transition is spread over FY2030-35 with the transfers.
5. **LAB-9's award** (D-1). Booked where work's cost reads it: `work_path.py`'s civic position cost now uses the Pell maximum (FY2030 $7,395, $9,500 from FY2031, indexed), so `work_booking.py` carries it in LAB-9's row: about +$1.9B over FY2030-39 and +$0.3B in FY2040, about +0.03 point. Work's `6-cost.md` text still says $7,395 flat; that is for work's owner.

### Other results that move

- The education fund's stress case (`mixed_downside`) now runs out of reserve in FY2037 (FY2075 before), and its debt ratio rises again over FY2045-56: the fund pays more at the same 1.65-point rate. The central case keeps a positive reserve.
- Without G24 B and PH-3 the general fund would be about $5B short in FY2040 (it closed every year from FY2040 before); the booked settlement still closes every test year (`booking-results.md`).
- D3 rises slightly in every fifth below the top: Q4 +$4,310 a household a year (from +$4,224), through the fund's larger benefits.

### If Espen wants room back

FY2056 is under 100% by 0.93 point, so no choice is needed for the goal. Two choices remain on the shelf, each against the booked line:

| Choice | FY2056 debt | FY2040 debt | What it gives up |
| --- | --- | --- | --- |
| IDEA's promise in dollars on the old booked path, the share a published target | −0.71 (to 98.36%, model) | −0.20 | The statute stating the share (`DEC-2026-12-14-01`); districts carry cost growth above the dollars |
| The supplement's rural leg narrowed to distant and remote districts (A-3) | about −0.1 (−0.13 with the rural-only leg out; quick estimate) | about 0 | Rural fringe teachers outside high-poverty schools and shortage fields |

## Items the model total leaves out

- **The ESEA reauthorization** (EDU-1.04): authorizations for appropriators; not booked, no estimate. The held mandates have small costs (the desegregation program).
- **Appropriations above the floors:** Title I above the fund's amount and IES's base are discretionary and not counted.
- **The step to 40%** (EDU-2.03 item 3, memo 1 B): about +1.1 points if taken; not counted.
- **CAP-7's staffing** for the department, booked under democratic renewal; the floors (EDU-6.03) bind how it is spent, not its size.
- **States' 25% share** of community college and their effort under EDU-1.03: state money, not federal.
- **Workforce Pell's base cost**, already in current law.

## Evidence still needed

- A CBO score of free community college and of EDU-5.03's repayment changes.
- The IRS count of student dependents claimed for the $500 credit (sizes (b)).
- A count of Pell recipients with an SAI of 0 or below for 2024-25 (sizes (c); now inferred from 2023-24).
- An NCES teacher count by school poverty and locale (memo 2 B now uses students as a stand-in).
- How many states use IDEA's risk-pool reserve, and the share of special-education spending in the highest-cost cases.
- The termination clauses of the interagency agreements signed since 2025 (EDU-6.02), which set how soon a new Secretary can end them if the organic act stalls (section 8; review O-2). Informs step 1's timing in section 5; blocks nothing now.
