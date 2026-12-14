# Memo 3: Paying for college: Pell, loan repayment, and students' living costs

Role: decision memo for Espen, fork 3 of the education design (`../3-design.md`). Status: **decided December 14, 2026: part 1 B with free community college as well; part 2 (b), with (c) estimated and compared** (`DEC-2026-12-14-03`, `-04`); provisions EDU-5.01 to 5.05; the comparison is `../6-cost.md`, part 5. **Text below as sent** (`README.md`). Sources are named in plain text; bracketed tags point to the evidence register (`../evidence.json`). The booked figure is the ledger's EDU-5 row (`models/data/inputs/ledger-bills.csv`; by year in `models/data/inputs/fiscal-years.csv`), a project estimate. Option costs are this project's arithmetic, not official scores.

**This memo decides what EDU-5's money buys,** and answers Espen's direction that the education dossier address college students' costs, including those the dropped $500 credit for other dependents covered (`DEC-2026-11-12-09`).

## What is settled and what is booked

- EDU-5 is booked at about $0.20 trillion over FY2030-39: phased in, a third in FY2030 and two thirds in FY2031 (`DEC-2026-12-06-02`, row 33, with the F2 timing rule of `DEC-2026-12-06-16`), and its repayment piece at the low end of its range, about $0.10 trillion (row 3). That is $6.6 billion in FY2030, $20.8 billion in FY2032 and $24.3 billion in FY2039: roughly $12-14 billion a year for Pell and $10 billion for repayment once phased in (project arithmetic on the ledger's split).
- EDU-5 sits on the general fund, not the education fund (`models/data/inputs/education-adoption.json`).

## The baseline in 2029 has moved under the legacy design

The legacy design was "Pell to $9,500, indexed; SAVE-style repayment and PSLF fixes in statute" (legacy file, 2026) [EV-EDU-307]. Since it was written:
- **SAVE is gone, in fact and in law.** A March 10, 2026 court order ended it (Federal Student Aid, 2026) [EV-EDU-117]; the 2025 reconciliation law repeals the income-contingent authority SAVE rested on from July 1, 2028, leaving only income-based repayment and the new Repayment Assistance Plan (CRS, 2026) [EV-EDU-114].
- **The Repayment Assistance Plan** charges 1% to 10% of income by $10,000 bands, minus $50 a month per dependent, with a $10 minimum, and cancels what is left after 360 payments (P.L. 119-21) [EV-EDU-100] [EV-EDU-101]. For most borrowers it changes payments little against the old income-driven plans (CRS, 2026) [EV-EDU-115].
- **Graduate PLUS ends** for new borrowers from July 2026, with new graduate and professional limits [EV-EDU-102], and Parent PLUS is capped [EV-EDU-103].
- **Pell is flat at $7,395** [EV-EDU-106], covering 28% of tuition, fees, housing and food at a public four-year college, down from 32% in 2006-07 (College Board, 2026) [EV-EDU-126]. **And it is short of money:** reading CBO's February 2026 baseline, the Committee for a Responsible Federal Budget finds a $104-132 billion shortfall over the decade, with full awards at risk from the 2028-29 school year (CRFB, 2026) [EV-EDU-128], consistent with CRS's account of CBO's earlier figures [EV-EDU-129].
- **Debt and default:** 42.8 million borrowers owe more than $1.7 trillion [EV-EDU-119]; 9.8 million, owing more than $250 billion, were in default in September 2026 [EV-EDU-120].

So restoring "SAVE-style" repayment now means a new statute, and it is expensive: CBO scored the 2025 law's repayment changes at about $271 billion of savings over ten years, most of it from ending SAVE (CRS, 2026; Brookings, 2026) [EV-EDU-112] [EV-EDU-113]. The booked $10 billion a year buys about a third of that.

## Part 1: Pell and repayment

**A. The legacy design: Pell to $9,500, indexed, and a SAVE-style plan in statute.**
- *Cost:* the booked Pell money plus a SAVE-type plan at up to roughly $27 billion a year, about $17 billion a year more than booked. That is project arithmetic on CBO's $271 billion over ten years, undiscounted: it covers every repayment change in the 2025 law's section 82001, not only SAVE's end, and Brookings cautions it is inflated, so it is an upper reading.
- *For people:* lower payments for most borrowers, most in dollars for graduate borrowers with large balances.

**B. Pell first, and fix repayment at the bottom (recommended; as booked).**
- *Pell:* the maximum to $9,500 in 2030-31, indexed to inflation, with the increase mandatory.
- *Repayment, inside the booked $10 billion a year:* no payment for borrowers below 150% of the poverty line (in place of RAP's $10 minimum and its 1% band); cancellation after 20 years for borrowers with only undergraduate loans (in place of 30); automatic enrollment in the income-based plan and yearly recertification from tax records, with no forms for borrowers whose records suffice; the 2025 PSLF employer rule, vacated by two courts and on appeal, written out of the law [EV-EDU-124].
- *Why:* grant aid has the strongest evidence of raising completion and earnings, about 1.5-2 points of persistence per $1,000 (Nguyen, Kramer and Evans, 2019; Denning, Marx and Turner, 2019) [EV-EDU-220] [EV-EDU-219], and grants to low-income students show the least capture by tuition (Lucca, Nadauld and Shen, 2019) [EV-EDU-224]. Automatic income-driven repayment prevents delinquency (Herbst, 2023; Mueller and Yannelis, 2022) [EV-EDU-225] [EV-EDU-226], and the lowest-income borrowers are the ones who default.
- *Burden:* lower than today's: no recertification forms for most.

**C. Free community college in place of the repayment piece.**
- *What it is:* B's Pell, plus a federal-state match making community college tuition-free (EDU-5C); repayment stays as the 2025 law left it.
- *Cost:* about $13-15 billion a year (legacy file, 2026, scaled from the 2021 proposal's $109 billion, a White House figure, not a score) [EV-EDU-308] [EV-EDU-138], against the $10 billion booked for repayment: about $4 billion a year more.
- *Why one would:* a simple promise of free tuition moves enrollment strongly (Dynarski and others, 2021) [EV-EDU-221], and more than half the states already run promise programs (Upjohn Institute, 2026) [EV-EDU-137]. *Why not:* community college tuition, $4,210 a year [EV-EDU-127], is already covered by Pell for most low-income students; Tennessee's model raised associate's degrees but not earnings (Carruthers, Fox and Jepsen) [EV-EDU-222]; and nearly 10 million borrowers in default get nothing.

**D. Double Pell, to about $14,800.**
- *Cost:* about $30-40 billion a year more than booked (legacy file, 2026) [EV-EDU-308].

**Before any of these: keep the maximum whole.** Every option assumes the $7,395 maximum is paid in full in 2029; on CRFB's reading of CBO it is not, without about $10-13 billion a year more (section 3, point 9). That is a separate commitment.

## Part 2: students' living costs and the dropped $500 credit

From 2029 the secure floor's American Family Act ends the $500 credit for dependents who are not children under 18, which families claimed for college students aged 19-23 among others (26 U.S.C. 24(h)(4)) [EV-EDU-134]; the whole credit is worth about $5-7 billion a year (`DEC-2026-11-12-09`). IRS data report it only together with the child credit, so the student part is not measured (IRS Statistics of Income) [EV-EDU-135]. The American Opportunity credit remains: up to $2,500 a year, 40% refundable, phasing out at $80,000-$90,000 for a single filer [EV-EDU-132]. Students' needs are real: 23% of college students were food insecure in 2020 (GAO) [EV-EDU-130].

**(a) No new credit.** Part 1's Pell increase helps low-income students; the American Opportunity credit helps the middle. Families above Pell's reach lose up to $500 a year per student. *Cost:* none.

**(b) Reinstate the $500 credit for dependent students aged 19-23 enrolled at least half time (recommended).** *Cost:* not measured; at most the whole credit's $5-7 billion, and on judgment about $1-3 billion a year, since students are one of several groups the credit covered. *Why:* it restores exactly what Espen's direction named, for middle-income families Pell does not reach, through the tax return they already file.

**(c) Raise Pell's living-cost reach instead:** let Pell count a set living allowance for students with no expected family contribution. *Cost:* not estimated. *Why not now:* it helps the same students part 1 already helps.

**Cost to the goals** (quick estimates against the booking; marked as estimates until booked):
- Part 1 A: 0.045% of GDP every year from FY2031 (about $17B that year). About +1.3 points of FY2056 debt (96.6% → about 97.9%); gap to under 100%: about −2.1 points. FY2040 debt about +0.5 points.
- Part 1 B: as booked (no change).
- Part 1 C: 0.01% of GDP every year from FY2031 (about $4B that year). About +0.3 points of FY2056 debt (96.6% → about 96.9%); FY2040 debt about +0.1 points.
- Part 1 D: 0.09% of GDP every year from FY2031 (about $35B that year). About +2.5 points of FY2056 debt (96.6% → about 99.2%); gap to under 100%: about −0.8 points. FY2040 debt about +0.9 points.
- Part 2 (b), at $2B a year: 0.005% of GDP every year from FY2030. About +0.1 points of FY2056 debt (96.6% → about 96.8%); FY2040 debt about +0.1 points. At the $7B upper bound (0.019% of GDP) it would be about +0.6 points.
- Keeping the maximum whole (point 9), at about $12B a year: 0.032% of GDP every year from FY2030. About +0.9 points of FY2056 debt (96.6% → about 97.6%); FY2040 debt about +0.4 points.

Household tests: Pell and the student credit are cash to families; the household model does not yet carry EDU-5 by fifth, so A2, B3 and F2 effects are not estimated here. The student credit lands mostly on middle-income families (Q3-Q4), where F2 is thinnest.

## Recommendation

**Part 1: B.** It puts the money where the evidence is strongest (Pell), fixes the repayment plan where people default, and costs what is booked. **Part 2: (b),** restoring the student part of the $500 credit, small and aimed where Pell stops.

**What would change this:** a CBO score showing B's repayment changes cost more than $10 billion a year (then narrow the 150% line); a 2027-28 deal that funds the Pell shortfall (point 9 falls away); an SOI count of student dependents (sizes part 2).

## Questions for you

**Memo 3, part 1.** For Pell and repayment: A, the legacy design with a SAVE-style plan (about +1.3 points of FY2056 debt); B, Pell first and repayment fixed at the bottom (recommended, as booked); C, free community college in place of the repayment piece (about +0.3 points); or D, double Pell (about +2.5 points)?

**Memo 3, part 2.** For students' living costs: (a) no new credit; (b) the $500 credit restored for dependent students aged 19-23 (recommended, about +0.1 points); or (c) a Pell living allowance?
