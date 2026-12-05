# Memo 8: Easing USCIS's load when filing opens

Role: decision memo for Espen, the follow-up `DEC-2026-12-04-21` asked for: the filing window for the registry, tier A and registration keeps opening to everyone on one date, and this memo gives options for (a) other agencies sharing USCIS's load and (b) a later opening date for the whole window. Status: **options for Espen, not decided; books nothing (`DEC-2026-12-04-27`).** Every cost is a quick estimate (`models/tools/goal_cost.py --estimate`), for the R07-R17 packages to book. Sources are named in plain text; bracketed tags point to `../evidence.json`. Where a point rests on judgment or a gap in the register, it says so.

**Settled, not reopened:** the window opens to all at once, not by group (`DEC-2026-12-04-21`: "this is about a right and not a benefit roll-out"). Everything below keeps that.

## The problem in four lines

- **The load.** About 9.3 million filings over the decade on the model's central case, 3.25 million of them in the first year (FY2031) and 2.8 million in the second (`immigration_model.uscis()`; take-up of 70% from the Penn Wharton Budget Model's reading of CBO [EV-IMM-609]). IRCA, the nearest precedent, took about three million applications in all (Rytina, U.S. Immigration and Naturalization Service, 2002) [EV-IMM-635].
- **The staff.** USCIS had 20,322 staff in September 2026 and the plan adds about 13,500 by October 2030. At its best sustained hiring pace (6.7% a year, FY2021-24) it has about a fifth of them (2,800) when filing opens and about a third (4,400) a year later; it reaches the plan's level in FY2036, or FY2039 read as staff added a year (`dossiers/foundations/delivery-capacity/findings.md`, part 3; `models/tools/delivery/results.json`, OPM records).
- **The backlog it already carries.** 12.8 million pending cases and a net backlog of 7.7 million in mid-2026 (Niskanen Center, from USCIS data, 2026) [EV-IMM-140].
- **What is already built in.** Records first (IMM-1.06, 6.06), known people on a notice (IMM-1.07), statements taken at SSA, USDA Rural Development, IRS and nonprofit front doors (IMM-6.04), and a work permit on the filing receipt (IMM-1.10). These cut the work per case; they do not cut the officer decisions.

**What a delay costs people.** The work permit is the receipt (IMM-1.10), and the single plan covers people with a receipt from January 2031 (IMM-1.21). A late window keeps people off the books and out of the single plan for longer; removal protection from signature runs to one year after filing opens, so no one loses that.

## Part (a): other agencies sharing the load

Each option moves work that is not a status decision away from USCIS officers. Decisions stay with USCIS: they are the government's to make, and the data firewall (IMM-1.36) keeps enforcement staff out of them.

**A1. A records-first fast lane (recommended, with A2 and A3).**
- *What it is:* where the IRS-SSA match (IMM-6.06) confirms every year a route needs and biometrics come back clean, the case is approved on a short officer review of a generated file, with a sample re-checked by a second officer and the yearly fraud audit (IMM-6.06) as the trigger. Cases with gaps go to the full queue.
- *What it relieves:* officer time per case in the share of cases the records cover. That share is not in the register (`5-delivery.md`, part 2, "What it cannot reach"); as a working assumption, if half of tier B's filings qualify and take a third of the usual time, officer need in FY2031-32 falls by about a fifth (judgment).
- *Cost:* systems on top of the match USCIS already builds (memo 2's line): about $0.3-0.5 billion once, FY2030-31 (judgment).
- *Burden:* none new on people; it removes the document step for those whose records are whole. The risk is approving someone a record misread; the sample check and the audit answer it.

**A2. Intake, biometrics and data entry shared out.**
- *What it is:* SSA field offices, IRS assistance centers and USDA Rural Development's state and area offices already take statements and confirmations (IMM-6.04). This widens them to take complete filings, check identity documents and capture biometrics, sent to USCIS the same day. USCIS's biometrics sites and its intake work are largely contractor-run today, so expanding those contracts adds capacity without federal hiring (that the sites are contractor-run is not yet in the register: evidence still needed, USCIS's contract records or an OIG report).
- *Where tried:* IRCA used community organizations, "qualified designated entities", to take applications (not yet in the register: evidence still needed, a CRS or INS account of the QDE program).
- *Cost:* about $1-2 billion over FY2030-33 in reimbursements to SSA, IRS and USDA and in contract costs (judgment). Much of it does work memo 7's hiring line already funds, so the net addition is smaller.
- *Burden:* on the lending agencies, at the same time as their own 2030-31 launches: SSA builds paid leave and the IRS keeps most of its 2030 launches (`DEC-2026-12-04-19`: only the per-mile charges move, and the IRS's residence answers for this window stay in 2030; `findings.md`, part 3). So the share each takes should be sized after `DEC-2026-12-04-19`'s IRS move and `-17`'s paid leave roll-out; Rural Development's field staff is the thinnest (`5-delivery.md`, part 6).

**A3. Trained non-enforcement officers on detail, and rehired annuitants.**
- *What it is:* State Department consular officers (who already decide visas on similar records), retired USCIS adjudicators rehired with a dual-pay waiver, and other agencies' adjudicators detailed for two years, trained on the act's narrow rules. Not ICE or CBP officers: that would break the firewall's promise and the trust filing depends on.
- *Cost:* about $0.5-1 billion over FY2030-33 for salary reimbursements, training and waivers (judgment); it replaces some hires rather than adding to them.
- *Burden:* training and supervision for USCIS; consular capacity is drawn from visa processing abroad, so it is limited to the lightest years abroad.
- *Evidence:* none in the register on how fast detailees reach full output; study it in implementation.

**A4. Accredited community organizations as filing partners.**
- *What it is:* grants to DOJ-recognized organizations and their accredited representatives (already front doors under IMM-6.04) to prepare complete filings, so fewer cases come back for more evidence.
- *Cost:* about $0.5-1 billion over FY2030-33 in grants (judgment); none of it in memo 7's line today.
- *Burden:* a grant program for USCIS to run; the organizations' capacity is uneven by region (not in the register).

**Quick estimate for the recommended set (A1, A2, A3), net of hires it replaces, about $2 billion once (up to $4 billion gross):**

> **Cost to the goals** (quick estimate, not a model run): $2B cost once in FY2031. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here.

> At the gross figure: **Cost to the goals** (quick estimate, not a model run): $4B cost once in FY2031. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here.

A4 adds about $0.5-1 billion if taken too.

## Part (b): a later opening date for the whole window

The act sets filing at no later than 270 days after signature (IMM-1.05), about October 1, 2030 on the working timeline. Any later date is a change to that number.

**B1. Keep October 1, 2030, with part (a) (recommended).**
- *Why:* a later date gives USCIS few extra staff. Three months adds about 400 at its best pace, a year about 1,600 (`results.json`); the gap at opening is about 10,700 either way. Part (a) moves more work than a year of hiring does.
- *Cost:* none beyond part (a).

**B2. January 1, 2031 (about 360 days after signature).**
- *What it buys:* three more months of hiring and testing, and one start date for the window and the single plan's first wave (IMM-1.21).
- *What it costs people:* filers who would have had a receipt by January 2031 wait up to three months longer for a work permit and for coverage.
- *Budget:* the single plan covers fewer people with status in FY2031, a saving of roughly a quarter of B3's (judgment, scaled from B3's model run):

> **Cost to the goals** (quick estimate, not a model run): $30B saving once in FY2031. About −0.1 points of FY2056 debt (113.5% → about 113.4%); gap to under 100%: about 13.4 points. FY2040 debt about −0.1 points. Household tests: not estimated here.

**B3. October 1, 2031 (about 21 months after signature).**
- *What it buys:* a year more of hiring (about a third of the added staff on board at opening instead of a fifth), the IRS-SSA match tested on a full year's data, and a filing peak that no longer lands in the same year as the IRS's and SSA's 2030-31 launches.
- *What it costs people:* about 3 million people who would have filed in FY2031 wait a year for a work permit and for the single plan; removal protection from signature extends with it (IMM-1.10).
- *Other dates move with it:* E-Verify's first check is tied to filing (IMM-4.13), so the mandate's first tranche slips about a year; ICE's replacement date (October 2031) would fall in the filing peak, so it would likely move too.
- *Budget:* the model, with filing moved one fiscal year later and nothing else changed, shows the single plan's coverage of people with no status yet about $121 billion lower over FY2030-39, mostly FY2031-33 (`immigration_model.care_base_correction()`, run in memory; memo 1's status line and E-Verify's dates were not moved in the run, so this is the health part only):

> **Cost to the goals** (quick estimate, not a model run): $120B saving once in FY2032. About −0.3 points of FY2056 debt (113.5% → about 113.2%); gap to under 100%: about 13.2 points. FY2040 debt about −0.3 points. Household tests: not estimated here.

The saving is coverage people do not get, not efficiency.

## Consequences at a glance

| | **A1-A3 with B1 (recommended)** | B2, January 2031 | B3, October 2031 |
| --- | --- | --- | --- |
| Opens | October 1, 2030, to all | January 1, 2031, to all | October 1, 2031, to all |
| USCIS added staff on board at opening (best pace) | About a fifth, with work moved off officers | About a fifth to a quarter | About a third |
| Wait for work permits and coverage | None added | Up to 3 months | About a year |
| Statute change | None (or a fast-lane clause) | 270 days becomes about 360 | 270 days becomes about 640 |
| Quick estimate | About +$2B (to $4B gross) once | About −$30B once | About −$120B once |

## Recommendation: A1, A2 and A3, keeping October 1, 2030

- **A later date buys little capacity.** Each year of waiting adds about 1,600 staff against a gap near 10,700; the people who wait pay for it in work permits and coverage.
- **Most of the load is not decisions.** Intake, identity checks, biometrics and records are work other agencies and contractors already do; moving it keeps officers on decisions.
- **It keeps the right and the date Espen chose,** and is consistent with "use existing machinery first" (`DEC-2026-11-13-08`).
- **Burden:** none new on people; the lending agencies carry more in 2030-31, so their share is sized with the IRS and paid leave follow-ups.
- **If part (a) cannot be staffed in time,** B2 is the fallback: it lines the window up with the single plan's first wave at a cost of three months' wait.

**What would change this:** the 2027-28 test match showing that few filers' records cover their years (the fast lane then relieves less, and B2 gains); or the IRS and SSA follow-ups leaving them no room to lend staff.

## Evidence still needed

- USCIS's contracted share of biometrics and intake work (contract records or a DHS OIG report).
- IRCA's qualified designated entities: how many applications they took and how fast (a CRS or INS report).
- The share of eligible people whose IRS and SSA records cover their years (the 2027-28 test match; `5-delivery.md`, part 2).

## Questions for you

1. Share USCIS's load: A1, A2 and A3 (recommended); add A4; or a different set?
2. Opening date: keep October 1, 2030 (recommended), January 1, 2031, or October 1, 2031?
