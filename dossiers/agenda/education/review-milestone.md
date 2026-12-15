# Education: L2 milestone review

Role: the independent L2 milestone review of the education dossier (`charter/PLAN.md` 3.2; `charter/STANDARDS.md`, "Milestone review"), stage I step I-3. The reviewer wrote none of the dossier. It tries to break the work on four fronts (weak evidence, missing populations, optimistic assumptions, cheaper alternatives), applies the design lens (`DEC-2026-11-09-13`), checks every cost figure against the models and the debt account, checks statuses and levels against `agenda/agenda.csv` and `charter/decisions.md`, and looks for double counting with care, work, health and democratic renewal. Status: current, as of main at `a3d9402` (December 14, 2026, after #707 and #708); line numbers are at that commit. Reviewer: Claude Code, `session_01UQzgBvS3h8XXJKjzPMAYt5`. Nothing is booked in this step.

Espen's education answers (`DEC-2026-12-14-01` to `-14`) are settled. Where a decided choice has a consequence the dossier does not show, this review says so; it does not argue the choice. Under `DEC-2026-11-10-07`, a clearly bounded uncertainty is not a defect, and every investigation asked for below names the decision it informs and whether it blocks that decision now.

**Severities.** *Blocking* blocks booking (and L3) until handled. *Record fix* corrects the record; those inside this dossier that change no decided choice or booked figure are made in this PR ("Fixed here"); the rest go to the lead. *Note* is for information or a later step.

## Verdicts

| Level | What it needs (`charter/PLAN.md` 3.2) | Verdict |
| --- | --- | --- |
| **L2, design** | Key parameters chosen (who, what, how much, who administers), with the main alternatives weighed | **Pass.** Record fixes only |
| **L3, specified** | Provisions section by section; evidence for each load-bearing claim; a cost range validated by models with stated limits; a delivery plan | **Not yet; near.** One blocker (B-1) and the booking run itself |

**Why L2 passes.** Six memos each weigh two to four options, with the legacy designs as options (`DEC-2026-10-30-02`); twelve points are put as yes-or-no; every fork and point is decided and recorded (`DEC-2026-12-14-01` to `-14`), and the agenda rows match (EDU-1 to EDU-10 at L2, `decided`; the option rows `decided`, `alternative` or `declined` as the decisions say, apart from the four legacy rows the checker holds at `decided`, C-6). Section 4 writes 31 provisions with parameters, vehicle, agency and evidence; section 5 is a real delivery plan; section 6 reproduces (below). The memos are honest about what rests on judgment.

**Why L3 is not yet.**
1. **IDEA's share is priced on a growth rate the dossier's own evidence contradicts** (B-1). The statute promises a share of average per-pupil spending times children served; the booked dollars assume that base grows 2.5% a year. At nominal GDP's pace the same promise costs about +0.5 point of FY2056 debt more, the whole margin left; at a rate nearer recent history, about +1.1, which would put FY2056 debt above 100%. This is a decided choice's consequence that sections 6 and 9 did not show in debt points.
2. **No model run yet.** L3 needs a cost range validated by the models; every new figure here is a quick estimate. The booking is that run (the list at the end).

**What is close to L3 once those land.** Every provision except the few whose specification gaps are listed (A-1's payment base, L-3's evaluation money, M-2's defaulted borrowers, M-4's Indian education schools). None is held back by an undecided fork.

## How this review was done

- Read the charter (standards, rules in force, the board's December 14 picture and "From #707's For the board"), plan 3.2, the transportation review as the model, the whole dossier (sections 1-9, the six memos, `provisions.json`, the evidence register), PRs #701, #707 and #708 with their reviews, `models/tools/goal_cost.py`, `models/data/debt-account.csv`, `models/data/recovery-budget.json` (`education_components`), `models/data/debt-rules-of-thumb.csv` and the legacy domain file.
- Checked against other dossiers for seams: `dossiers/work/4-specification.md` (LAB-8, LAB-9), `dossiers/work/6-cost.md`, `dossiers/work/restatement-log.md`, `dossiers/care/4bcd-specification.md`, `dossiers/foundations/democratic-renewal/3-design.md` and `4-specification.md`, the health financing files, `legacy/domains/domain-ai.md` and `models/data/budget/provisions.csv`.
- **IDs.** Every EV-EDU ID cited exists. Four entries are cited nowhere (EV-EDU-047, 116, 121, 311; a note, C-9). All 31 provisions in `provisions.json` match section 4 and cite known evidence and decisions.
- **Sums.** Section 6's run (`6-cost.md:31-37`) reproduces exactly: about +2.9 points of FY2056 debt (96.6% → about 99.5%), FY2040 about +1.0. Part 2's fund outlays add to $394.9B; the FY2033 yearly cost (0.1035% of $41.8T, about $43B) and FY2040 permanent cost (0.104%, about $56B) re-add. The staffing savings ($11B, $3B, $7B) are the booked grants less the decided line. Memo 2 B's 1.9 million FTE is 2.25 million times 3.23/3.76.
- **Debt account.** No row yet for education; the last row (#658) leaves FY2040 debt at 110.377%, exactly the checkpoint, and FY2056 at 96.635%.
- **Earlier review items verified fixed.** #701's memo 4 run-on sentence (`memos/4-education-department.md:15` now two sentences; the board's owed nit can be cleared); #707's FTE pricing and right-to-sue scope; #708's four stale "open" lines.
- `bash .github/scripts/run-checks.sh` passes on this branch (PR description).

## Findings

### 1. Cost and the debt goal

**B-1. IDEA's promised share is priced on 2.5% a year growth in its base.** Blocking (for booking).
- **What the dossier says.** EDU-2.01 states the share in statute, "so the money follows actual costs" (`4-specification.md:37`; memo 1, `memos/1-title-i-and-idea.md:34`; `DEC-2026-12-14-01`: "IDEA written as 'hereby appropriated' on the booked path (about 21% ... 27% ... 28%)"). The share path is the booked dollars divided by FY2024's base ($14.2B at 10.9%) grown 2.5% a year (`memos/1-title-i-and-idea.md:24`), a rate taken from the legacy session's "2-3%" [EV-EDU-301], grade D, with no source.
- **What breaks it.** The base is average per-pupil spending times children served. The register's own data show it growing faster: per-pupil spending rose 3.1% *after* inflation in FY2024 [EV-EDU-002], and the federal share fell from 10.9% in FY2024 to 10.2% in FY2025 on a flat grant [EV-EDU-010] [EV-EDU-070], about 7% base growth in a year. Children served rose to 8.15 million, 16.5% of students [EV-EDU-009]. Per-pupil spending is mostly pay, which over long periods grows about as fast as nominal GDP (judgment; 3.6-3.8% a year in the budget model, `debt-rules-of-thumb.csv`).
- **How much** (project arithmetic: the share path of `recovery-budget.json` held, the base grown at each rate, valued with the rules of thumb):

| Base grows | FY2033 | FY2040 | FY2056 | FY2056 debt | FY2040 debt |
| --- | --- | --- | --- | --- | --- |
| 2.5% (as booked) | $43.2B | $54.8B | $81.4B (booked $93.4B) | −0.1 | 0.0 |
| 3.0% | $45.1B | $59.3B | $95.1B | +0.1 | +0.1 |
| 3.6% (nominal GDP) | $47.6B | $65.1B | $114.6B | **+0.5** | +0.1 |
| 4.5% (spending plus the rise in children served) | $51.4B | $74.7B | $151.1B | **+1.1** | +0.3 |

  At 3.6% the decided rows reach about 100.0% of GDP in FY2056; at 4.5%, about 100.6%. Memo 1 B's step to 40% (+1.1 as priced, `6-cost.md:106`) rests on the same base and would cost more too.
- **Why blocking.** Sections 7 and 8 name the risk in words (`7-validation.md:27`; `8-change-our-minds.md:8`) but never in debt points, and section 9 told the public the goal is met. With 0.5 point of room, the growth rate decides whether the goal passes. Booking on 2.5% would book a statute whose cost the plan already expects to exceed.
- **Fix** (for the lead, then Espen; it touches a decided choice, so it is not made here):
  1. *Booking:* price EDU-2.01 on a defensible base growth (CBO's per-pupil or wage path, or nominal GDP per child), not 2.5%, and show 2.5% and 4.5% beside it.
  2. *For Espen, only if the honest booking crosses 100%:* keep the share and take room from `6-cost.md` part 7; or write IDEA in dollars on the booked path with the share as a published target (which changes "the statute states the share" in `DEC-2026-12-14-01`); or index the base to something slower by statute. The dossier recommends none here; the lead puts it.
- **Fixed here:** the sensitivity is now stated in `6-cost.md` part 1 and `7-validation.md` part 3, and section 9 no longer says the goal is met (C-4).

**C-1. The department's transition cost is timed before the transfers it pays for.** Record fix; fixed here.
- `4-specification.md:87` said "about $1B once over FY2030-32"; `6-cost.md:23` and `:83` price $0.5B in each of FY2030 and FY2031. The transfers land in FY2032 and FY2035 (EDU-6.05).
- Under 0.05 point either way. Section 4 now says the quick estimate pulls the cost forward; the booking should spread it over FY2030-35. The duplicated citation in that sentence is gone.

**C-2. "Espen's OK by decision ID, which the decisions themselves supply" is not what the checker requires.** Record fix; fixed here.
- `6-cost.md:41`. `goal_cost.py` (`:38-43`, `check_checkpoints`) says that while booked debt runs 0.05 point or more above a checkpoint, a new booking row needs Espen's OK under *its own* decision ID (`DEC-2026-12-05-14`). FY2040 debt sits exactly at the checkpoint (110.377%), so the education booking (+1.0) needs that OK. The memo decisions chose designs at quick-estimate costs; they are not that OK.
- The FY2050 checkpoint (101.71%) is crossed too, and the section now says so.

**D-1. The national service award follows the maximum Pell grant, and the plan raises it.** Note; for work's owner and the booking.
- LAB-9.02 pays "an education award equal to the maximum Pell grant" (`dossiers/work/4-specification.md:242`); work's cost holds it at $7,395, "which the January 2029 law holds flat" (`dossiers/work/6-cost.md:82`). EDU-5.01 makes it $9,500 in 2030-31, indexed.
- At up to 150,000 positions (fewer if P4's halving of LAB-9 binds), the award rises about $2,100 in 2030-31 and about $4,500 by FY2040 per completion: roughly $0.3-0.7B a year, about 0.001% of GDP, about +0.03 point of FY2056 debt. Unpriced in either dossier.
- Fix: book it with the education booking (it follows from EDU-5.01), or have LAB-9.02 name $7,395 indexed to prices; work's owner chooses.

**D-2. EDU-8 and EDU-10's money already has a ledger row.** Note; for the booking.
- `models/data/budget/provisions.csv:68` books EDU-8 as one discretionary row covering "AI literacy and educator grants ... and a new education research center", held at zero by P4 row 8. The legacy AI file confirms "EDU-8's money sits in the education file's ledger row" (`legacy/domains/domain-ai.md:26`); AI-1's row (`provisions.csv:124`) carries the rules, not the grants.
- So there is no double count with AI-1, provided the booking fills EDU-8's existing row with EDU-8.02, 10.01 and 10.02 ($1.7B) and adds no second row. Its new-program spend-out (10% in the first year) will book less early than the quick estimate.
- `provisions.csv:66`'s EDU-5 description still reads "SAVE-style"; the booking should update it, and add rows for EDU-5.02, 5.04, 5.05 and 5.06, which the ledger does not carry.

**D-3. Pell kept whole is a flat share of GDP to FY2056 on a ten-year source.** Note; for the booking.
- `6-cost.md:19`: 0.032% of GDP every year from FY2030, from CRFB's reading of CBO's ten-year baseline, $104-132B over the decade [EV-EDU-128] (analysis, C). Nothing in the register says what the shortfall does after FY2036. With the $7,395 base flat in dollars and the increment above it mandatory (EDU-5.01), the shortfall could shrink or grow.
- Fix at booking: model EDU-5.02 from CBO's Pell baseline by year rather than a flat share, and state the range.

### 2. Weak evidence

**W-1. The base growth for IDEA** (B-1): grade D, unsourced, contradicted by A-grade entries in the same register.

**W-2. The largest new row rests on a proposal price.** Note.
- Free community college, +1.0 point, is the legacy file's scaling [EV-EDU-308] (D) of the 2021 White House figure [EV-EDU-138] (C, a proposal price). No CBO score exists (`7-validation.md:16`).
- A cross-check from the register holds roughly: 75% of $4,210 [EV-EDU-127] is about $3,160 per FTE, so $14B in FY2031 dollars implies about 3.5-4 million FTE, near all public two-year enrollment. That makes $14B an upper case for eligibility (first-time and returning students only) but a lower case for take-up, since free tuition raises enrollment [EV-EDU-221] and the estimate adds none.
- Investigation: an FTE count by state for public two-year colleges and an enrollment response, at booking. It informs the booked figure, not the design; it does not block L2.

**W-3. Memo 2 B's group is sized from students, not teachers.** Disclosed (`6-cost.md:72`), with bounds of 42-73%. Two further points: EDU-4.01 also pays "certified instructional specialists" (`4-specification.md:52`), whom the 3.76 million teacher count does not include, so the cost is somewhat higher unless the term is defined narrowly; and EV-EDU-052's note said to "use headcount for a per-teacher payment", contradicting the FTE pricing #707 settled (fixed here: the note now says FTE). The NCES teacher count by poverty and locale stays on "evidence still needed".

**W-4. Handled well.** Executive-branch analysis is labeled and corroborated or contested (Treasury's projection [EV-EDU-142] against JCT; the Department's regulatory analysis [EV-EDU-164] beside North Carolina's [EV-EDU-167]); the teacher-pay gap gives both views with dates; vouchers give both views; "60-70% of nominal" is flagged as unsourced (`2-what-works.md:14`); the Department's 1980 transition is labeled as its own account.

### 3. Missing populations

**M-1. Paraprofessionals.** Record fix; fixed here (section 7). About 1.5 million teaching assistants, median $36,780 [EV-EDU-036], many in special education, lose the raises booked for FY2030-32 when memo 2 B ends those grants; EDU-4.01 pays teachers and specialists only. A consequence of a decided choice that sections 7 and 9 did not state. No design change proposed.

**M-2. Borrowers already in default.** Note for L3.
- Section 9 cites 9.8 million borrowers in default [EV-EDU-120] beside "help with repayment prevents default" (`9-public-case.md:24`). EDU-5.03's automatic enrollment and zero payment below 150% of poverty reach borrowers in repayment; a defaulted loan must leave default before it can enter an income-driven plan, and section 4 does not say how.
- Fix at L3: say what happens to defaulted borrowers, for example that a borrower whose tax records put income below 150% of poverty is returned to good standing at a $0 payment (the 2022 Fresh Start precedent), or say plainly that EDU-5.03 does not reach them. Cost: inside the booked $10B, or the 150% line narrows first (`4-specification.md:64`). Fixed here only as a disclosure in section 7.

**M-3. Students already enrolled when free community college starts, and who the payment counts.** Note for L3 (with A-1). EDU-5.04 covers "first-time students and adults returning to retrain, for up to three years" (`4-specification.md:65`): a student in the second year in 2030-31 gets nothing. Separately, the federal payment is "for each full-time-equivalent student" and section 5 counts "all students, not only Pell recipients" (`5-delivery.md:20`), which reads as all FTE, wider than the students who get free tuition. Decide whether the payment is per eligible FTE (needs a first-time and returning count colleges do not now report) or per all FTE (simpler, the lens's choice, and the cost basis W-2 implies).

**M-4. Bureau of Indian Education schools.** Note for L3. The dossier never mentions them. EDU-4.01 and 4.02 are paid "through the district on its staff roster" (`4-specification.md:52-53`); BIE-operated and tribally controlled schools are not in a district, so their teachers get no supplement unless the provision names a channel (Interior, as Title I's and IDEA's set-asides already do). One line; no estimate needed. Tribal colleges are covered (EDU-5.04).

**M-5. Already bounded or owned elsewhere.** Undocumented and DACA students follow the HEA rule for Pell and EDU-5.04 (shared rule 3, immigration's owner), so in states that give them in-state tuition they are outside the federal match; the dossier says so through the shared rule, and section 7 could name it. Students in prison education programs (Pell restored in 2023) are not mentioned for EDU-5.04. Territories' community colleges are not mentioned. None changes a choice now.

**M-6. Who loses if a district keeps paddling.** Note. EDU-6.06 ties the whole increase, including the teacher supplement and mental-health grants, to no corporal punishment (`4-specification.md:85`). A district that declines loses money aimed at its poorest pupils and its teachers. Point 4 decided the condition; section 7 should say who bears a refusal. Most districts in the 15 states can comply on their own, since the condition binds the district.

### 4. Optimistic assumptions

**O-1. IDEA's base growth** (B-1).

**O-2. The successor department's statute passes in 2029.** Note.
- Section 5 voids the interagency agreements "on enactment" of a regular bill riding CAP-8 (`5-delivery.md:31`, `:51`), and returns programs "before the fund's first dollar flows". If that bill stalls, the fund's IDEA increase flows through HHS under an agreement.
- The cheaper and faster path is in the dossier's own step 1: the agreements are the Department's own, signed by the Secretary, so a new Secretary can likely end them in January 2029 on their termination terms, with the statute then barring new ones. Investigation: read the agreements' termination clauses (informs step 1's timing; does not block L2). Section 8 should add the bill stalling as a trigger, with executive termination as the backup.

**O-3. Free community college's take-up and enrollment response** (W-2). The cost assumes no added enrollment; the reach assumes most states join. Disclosed as a risk (`8-change-our-minds.md:15`); bounded.

**O-4. Hiring about 2,000 staff in FY2030-32** (`5-delivery.md:90`). Named as the main first-years risk and proposed for the register. Bounded.

### 5. Cheaper alternatives

**A-1. Last-dollar community college.** Note; for `6-cost.md` part 7's shelf.
- First-dollar was step I-2's choice, not Espen's: `DEC-2026-12-14-03` says "the federal-state match making community college tuition-free" and nothing on first- or last-dollar. Section 4 did not label it (fixed here: it is now marked a working choice).
- A last-dollar match pays tuition after Pell and state grants, as Tennessee Promise does. Because Pell already covers community college tuition for most low-income students (memo 3, `memos/3-college-costs.md:38`), it would cost materially less (judgment: a third to a half less, about −0.3 to −0.5 point) and reach the same students' tuition. What it gives up is the living-cost money first-dollar leaves Pell students, the gap (c) would have filled and Espen declined to fund for now (`DEC-2026-12-14-11`).
- This is a design that reaches the same people's tuition at very different cost, so under `DEC-2026-11-10-05` it is a choice for Espen if room is needed, not one this review makes.

**A-2. Cap the evaluation set-aside.** Note. 0.5% of the six major rows (EDU-10.03) is about $1.1B a year by FY2040 (rows of about $220B), more than the Institute of Education Sciences' whole budget today. A fixed amount (for example $250-300M a year, indexed) would buy the pre-registered evaluations memo 6 asked for. See L-3 for the mechanism.

**A-3. The rural leg of the supplement.** Note; for part 7's shelf only. Rural districts not in high-poverty schools or shortage fields are about 0.4 million FTE (16.9% of students in rural schools that are not above 75% low-income, times 69% outside the four fields), about $1.9B a year, about 0.13 point. The targeted-pay evidence is for shortage, not for rurality as such [EV-EDU-210] [EV-EDU-213]. Narrowing to distant and remote locales (42-43) is the cheaper variant. Espen kept the whole group (`DEC-2026-12-14-10`); this is listed only in case room is needed.

**A-4. Already the cheaper path, and kept.** Memo 1 A on the booked amounts; memo 2 B against a floor; memo 3 B's repayment inside the booked $10B; memo 4's transition kept to the old department's legal identity ($1B against DHS's $3-4.5B); the IDEA routes that cost nothing (closing sec. 613(a)(2)(C), keeping health coverage paying schools, a high-cost pool first). The review found nothing cheaper that reaches the same people for these.

### 6. Design lens (`DEC-2026-11-09-13`)

What holds: every money row runs through a formula, a payment system or a tax return that already exists (`5-delivery.md` part 1); no new application for families, students or teachers; conditions attach to states and districts on new money only; direct certification replaces meal applications. Five corrections:

**L-1. The effort check's data lag.** Note for L3. EDU-1.03 checks "once a year from the per-pupil spending data states already report to NCES" (`4-specification.md:30`). Those files lag about two years, so "the prior year's level" can only be judged two years late. Say which year's data is used and that a failing state loses the increase in the year the finding lands.

**L-2. Restraint reporting.** Note for L3. EDU-2.02 has "every incident reported to the Civil Rights Data Collection" (`4-specification.md:38`). The collection takes school counts every two years, not incidents; incident reporting would be a new filing, which the lens asks to price. Say counts in the existing collection (yearly for districts taking the increase, if wanted), with incident records kept locally and checked.

**L-3. The evaluation money comes "out of the rows they evaluate"** (memo 6, `memos/6-research-data-ai.md:20`; EDU-10.03, `4-specification.md:110`). Record fix before booking (for the lead). For formula grants (Title I, IDEA, the supplement) a reservation from the national amount works, though IDEA's 0.5% lowers the share the statute promises. For per-meal reimbursements (EDU-3.01), Pell awards (EDU-5.01) and the community-college match, a reservation means lower rates or awards, or an added cost (about $0.5B a year, about +0.03 point). The provision should say which. Not fixed here: it sets how a decided design is paid.

**L-4. The supplement's penalty falls on teachers.** Note for L3. "A district that lowers its schedule loses the supplement" (`4-specification.md:52`) takes the money from the teachers it is meant to keep. EDU-1.03's effort rule already covers a district that offsets; let the consequence fall on the district's increase instead.

**L-5. Workforce Pell's looser test.** Holds. EDU-5.06's four routes use state wage records states already hold for WIOA, and they loosen a gate rather than add one.

### 7. Double counting with other dossiers

| Seam | Finding | Severity |
| --- | --- | --- |
| **Work, LAB-8** | EDU-4.03 said teaching apprenticeships run "through LAB-8's employer-built line" (`4-specification.md:54`; `5-delivery.md:17`), but LAB-8.01 pays four sectors only (construction, energy, care, advanced manufacturing; `dossiers/work/4-specification.md:229`), and work's restatement log counts teaching apprenticeships in EDU-4, not LAB-8 (`dossiers/work/restatement-log.md:28`). No money counted twice; the routing text was wrong | Record fix; fixed here |
| **Care, early educators** | EDU-4.03 aims at "early-childhood teaching". Care pays a credential pathway for lead teachers (FAM-2G.02, agency "HHS (ACF); Education (EDU-4)") and entry-level training for child care staff (HLT-10.06, $1-2B a year), and LAB-8.01 has a care line for child care staff. Four lines can pay for one early-educator trainee | Record fix: a one-payer rule added to EDU-4.03 here; care's owner should name EDU-4.03's share of pre-K hiring (care says part D coordinates with EDU-4's pipeline, `dossiers/care/3c-design-child-care.md:164`) |
| **Care, the transfer** | Early-learning offices move October 1, 2034 (EDU-6.05). Care's delivery names ACF throughout; no money moves twice. The fund already pays care's share ($218.5B in FY2040), booked once | Note for care's owner (already on the board) |
| **Work, the transfer and Workforce Pell** | WIOA title I, Job Corps and Apprenticeship move October 1, 2031 with their money unchanged; work's memo 8 keeps Workforce Pell as "a separate student-aid route". No double count. LAB-9's award (D-1) is an unpriced cross-cost | Note; D-1 for work's owner |
| **Health, IEP services** | EDU-2.03 item 4 counts on the single plan paying schools for IEP health services, as Medicaid's roughly $6B a year does [EV-EDU-077]. The health financing files never mention schools. Either health's cost base already includes Medicaid's school payments (then nothing is missing) or districts lose about two fifths of a federal share they have | Note for health's owner: confirm the cost base includes it |
| **Democratic renewal, CAP-7, CAP-8, CAP-10** | The floors (EDU-6.03) are paid from CAP-7's pooled "other entities" line, which names Education among a dozen agencies with no settled share (`dossiers/foundations/democratic-renewal/3-design.md:126`). Rebuilding toward 4,133 staff, OCR to 575 and NCES to 102 is roughly 2,000 people, about $0.4-0.5B a year (judgment), well inside that line; not counted twice. CAP-10's text there still says "nothing is specified here" (`4-specification.md:420` of that dossier), and the organic act rides CAP-8 | Note for democratic renewal's owner: name education's share of the pooled line and update CAP-10's line |
| **AI-1, DEM-16** | EDU-8's money sits in its own ledger row, not AI-1's (D-2); the civics grants fold into DEM-16 with no cost here | None |

### 8. Statuses, levels and internal consistency

**C-3. Small number and wording fixes.** Fixed here. `1-problem.md:56` printed "5821688 returns" (now 5,821,688). `1-problem.md:3` said "the lead maps them to OUT- IDs at the L2 review"; section 7 already maps OUT-01, OUT-09 and OUT-11, and the line now says so. The README and section 4 status lines now point to this review.

**C-4. Section 9 stated the goal as met.** Record fix; fixed here. "The plan still meets its goal of debt under 100% of GDP in 2056" (`9-public-case.md:7`) was a quick estimate with 0.5 point to spare and B-1 unpriced. It now says the dossier uses about 2.9 of 3.4 points on quick estimates, checked at booking.

**C-5. First-dollar was unlabeled** (A-1). Fixed here in section 4 and `provisions.json`.

**C-6. Statuses and levels against the sources.** Checked: EDU-1 to EDU-10 at L2, `decided`, each citing the right `DEC-` entries; EDU-5D, 5H and the memo options as `alternative` or `declined` per `DEC-2026-12-14-01` to `-12`. Three items for the lead (agenda is outside this dossier):
  - EDU-1B, EDU-4B, EDU-4C and EDU-4D stay `decided` though replaced (the checker's legacy-marks rule; already on the board).
  - EDU-1's note still says "L3 after sections 5-9 and the milestone review"; sections 5-9 and this review are done.
  - EDU-8B is `alternative` with the note "inside the chosen C"; `decided` or `chosen` fits better, as for EDU-6A.

**C-7. Section 6 against the debt account.** The 96.6% base is the last row of `debt-account.csv` (96.635%); the room (3.4 points) and the 95% aim's miss (1.6 points) follow. Every quick estimate in sections 3, 6 and the memos reproduces with `goal_cost.py --estimate`.

**C-8. Section 9 against sections 1-8.** Each figure traces to its section and evidence ID (the source table at `9-public-case.md:31-47`). Apart from C-4 and M-2, nothing runs ahead.

**C-9. Uncited evidence.** EV-EDU-047, 116, 121 and 311 are cited nowhere. Note: cite or leave; the checks pass.

## For Espen

Nothing now. B-1 may become a question: if the booking, priced on an honest growth rate, puts FY2056 debt over 100%, Espen chooses between room from `6-cost.md` part 7 (including A-1 and A-3 if wanted) and writing IDEA's promise in dollars. The lead puts it with the booking's numbers. The booking itself needs Espen's OK under its own decision ID (C-2).

## What must happen before booking (for the lead)

In order. Booking is the next step and needs Espen's OK by decision ID: FY2040 debt rises about 1.0 point above its checkpoint, and FY2050 rises too.

1. **Price IDEA's share honestly** (B-1). Book EDU-2.01 on a defensible base growth, with 2.5% and 4.5% shown; report FY2056 debt against 100%. If it crosses, take the B-1 question to Espen before booking.
2. **Settle the payment mechanics the booking needs** (L-3, A-1 and M-3). Where EDU-10.03's 0.5% comes from for meals, Pell and the community-college match; whether the match pays per eligible FTE or per all FTE.
3. **Fill the ledger without double counting** (D-2). EDU-8.02, 10.01 and 10.02 in EDU-8's existing row; new rows for EDU-5.02, 5.04, 5.05 and 5.06; EDU-5's description updated; EDU-4.01 and 4.02 and the hold-harmless in the fund's components.
4. **Model what the quick estimates flatten** (D-3, C-1). EDU-5.02 by year from CBO's Pell baseline; the transition cost spread over FY2030-35.
5. **Decide where LAB-9's award goes** (D-1): booked with education, or LAB-9.02 rewritten; work's owner agrees.
6. **Ask Espen for the booking OK under a new decision ID** (C-2), with the model's FY2040, FY2050 and FY2056 figures, then book once and add the debt-account row.
7. **After booking, the L3 close-out** (fresh or standing reviewer): B-1 as booked; M-2, M-3, M-4, L-1, L-2, L-4, O-2's section 8 line and A-2 in sections 4, 5 and 8; then the lead moves the EDU rows to L3.
