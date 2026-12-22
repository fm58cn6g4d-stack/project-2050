# The consultation staff that permits wait on: what is booked and why

Role: the sizing behind `models/bookings/consultation_booking.py`, which books `DEC-2026-12-21-04` (the Corps review's question 3, `dossiers/foundations/notes/corps-review.md`, #736, with Espen's addition on NOAA Fisheries). Status: **booked, December 21, 2026 (#740).** Project arithmetic on public budget documents, not an official score.

**Whole budget first:** booked FY2056 debt 100.87% of GDP (100.86% before this booking, +0.013 point); FY2040 112.27% (+0.006); FY2050 105.06% (+0.010). The two rows cost $0.17B in FY2030, $0.23B in FY2035 and $0.25B in FY2040, $2.19B over FY2030-39.

## What is booked

| Row | What | FY2030 | FY2035 | FY2040 | FY2056 debt |
| --- | --- | --- | --- | --- | --- |
| XP-ESA-CONSULT | BAAJA sec. 1307's $150M a year for Endangered Species Act consultation, appropriated from FY2030 and carried on after the authorization ends in FY2031 (settled, `DEC-2026-12-21-04`) | $150M | $162M | $181M | about +0.009 |
| XP-NMFS-PERMIT | NOAA Fisheries' other permitting staff: $50M a year in FY2024 dollars, phased in over FY2030-32 | $19M | $63M | $71M | about +0.004 |

Both are annual appropriations. Almost all of the money is staff pay (and, for sec. 1307, support to states that take on consultation), so it is spent in the year: outlays are booked equal to budget authority (`ASM-BA-EQUALS-OUTLAYS`, as the restores and XP-CORPS-REG). The $150M is the law's own nominal amount through FY2031; after that it grows with prices so its value holds. The NOAA Fisheries row grows with prices from FY2024 and phases in like option C, since option C's extra Corps permits are much of the added work.

## 1. What BAAJA already does for NOAA Fisheries

From CRS's section-by-section summary (R49506, SRC-6200):
- **Sec. 1302** shortens the deadline for formal ESA consultation, with the Fish and Wildlife Service (FWS) or NOAA Fisheries, from 90 days to 60, and lets an applicant sue over a late extension. This adds pressure on both services' staff and adds no money.
- **Sec. 1307** authorizes $150M a year for FY2027-31 "to carry out ESA Section 7 and support state participation in the consultation program". It appropriates nothing. The money covers ESA section 7 only.
- **Sec. 1304** lets states take over consultation, but only FWS's consultations, not NOAA Fisheries'.
- **Secs. 2251-2252** (offshore energy and offshore transmission) add consultation with the Secretary of Commerce on routes and marine sanctuary crossings, with no money.
- **Sec. 1133** authorizes a $20M a year Permitting Improvement Fund for FY2027-33, run by CEQ for all "key permitting agencies". The plan does not book it, so this booking does not rely on it.
- Nothing in BAAJA covers NOAA Fisheries' Marine Mammal Protection Act incidental take authorizations, essential fish habitat consultations under Magnuson-Stevens, Fish and Wildlife Coordination Act reviews or hydropower prescriptions.

Before BAAJA, the Inflation Reduction Act's sec. 40003 gave NOAA $20M for "efficient and effective reviews" (136 Stat. 2029). P.L. 119-21 sec. 40008 rescinded its unobligated balance in July 2025 (139 Stat. 136).

## 2. Item 1: splitting the $150M between the two services

The law does not split the $150M. The booking places it by each service's FY2024 consultation budget:
- **FWS:** Ecological Services' Planning and Consultation, **$118.2M** in FY2024 (FWS FY2026 budget justification, p. ES-5: https://www.doi.gov/sites/default/files/documents/2025-12/fws-2026-greenbook508.pdf). This is data. FWS expects about 790 formal and 8,730 informal section 7 consultations a year (FY2027 justification, agency estimate).
- **NOAA Fisheries:** about **$40.6M** for "ESA Consultations and MMPA Permitting" in FY2023 and FY2024 (NMFS budget update to its advisory committee, MAFAC, May 2024, slide 8: https://www.fisheries.noaa.gov/s3/2024-05/MAFAC-NMFS-Budget-Update-May-2024.pdf). This is an agency crosswalk, not an appropriations line, so it is weaker than FWS's figure. It also includes marine mammal permits, so NOAA Fisheries' ESA-only share is a little lower.

The split is 118.2 to 40.6, about **75% to FWS and 25% to NOAA Fisheries.** NOAA Fisheries' quarter is about $37M a year, which nearly doubles its ESA and marine mammal consultation money. The split moves no total; it only decides which account the money is reported under.

## 3. Item 2: sizing NOAA Fisheries' other permitting work

**What the plan already pays NOAA Fisheries for.** These are not counted again:
- **CAP-7's NOAA share** (democratic renewal's capacity rebuild; `policy-accounts.csv`, about 2.9% of CAP-7, net of the P4 trim about $0.9B in FY2040). It restores NOAA's 2025 staff losses (legacy `capacity-recovery-components.csv`: "Staff restored across NOAA, +2,500"). That includes NOAA Fisheries' roughly 570 lost staff (`models/tools/delivery/baaja_agencies.csv`: 2,931 in 2024, about 2,360 in 2025-26).
- **CLI-14P** (permitting staff from FY2029, about $0.3B a year). Its source, `baaja-paths.md` recommendation 6, funds "every reviewing agency at its record pace" toward September 2024 staff plus BAAJA's added work: +5% for NOAA Fisheries (about 150 people). Its account note names other agencies and not NOAA. This booking assumes CLI-14P covers NOAA Fisheries' +5%, the reading that avoids paying twice.
- **XP-ESA-CONSULT's NOAA quarter** (part 2): ESA section 7.
- **Option C and the Corps' rows** (#738): the Corps' own staff and construction, none of it at NOAA.

**What is left.** These are permitting duties that nothing above funds:
- marine mammal incidental take authorizations;
- essential fish habitat, Fish and Wildlife Coordination Act and hydropower reviews;
- the plan's added volume of federal actions: option C's 50% more Corps permit staff and $3B a year more construction, the grid and transmission build, CLI-7K flood projects, and offshore energy.

None of this is funded today at the level the plan's build will need:
- The base for this work in FY2024 is about **$52M** (a labeled estimate). It is made of three parts:
  - the marine mammal part of the $40.6M, about $15M, assumed;
  - about half of Habitat Conservation and Restoration's $56.2M (184 FTE, NOAA FY2026 justification, Exhibit 4B: https://www.commerce.gov/sites/default/files/2025-06/NOAA-FY2026-Congressional-Budget-Submission.pdf), about $28M, assumed, since the rest is restoration;
  - offshore wind's protected-species reviews, $8.7M (MAFAC, slide 7).
- NOAA Fisheries asked for more before 2025 and did not get it. Its FY2024 request asked for +$3.0M for ESA and MMPA permitting and +$32.4M for offshore wind. Its FY2025 request asked for +$24.6M for offshore wind. Congress held both at FY2023 levels (MAFAC, slides 7, 8 and 13). These are agency requests, so they show what the agency thought it needed, not an independent estimate.

**Options** (FY2024 dollars a year, grown with prices, phased in over FY2030-32):

| Option | Amount | What it buys | FY2056 debt (quick estimate, scaled from the booked run) |
| --- | --- | --- | --- |
| Low | $15M | About +25% on the $52M base: roughly option C's extra Corps permits in the districts that need NOAA Fisheries | about +0.001 |
| **Central (booked)** | **$50M** | About +50% on the base ($26M), for the plan's added federal actions, plus NOAA Fisheries' own unfunded offshore-energy review request ($24.6M) | **about +0.004** |
| High | $80M | Doubling the base, plus the offshore request and the unfunded ESA/MMPA request | about +0.006 |

Central is booked:
- It matches the scale of option C (the Corps' permit staff up half).
- It funds the one request NOAA Fisheries made for review work that is still relevant to the plan's build.
- It stays below the high option, which would assume consultation work grows faster than the Corps' own permit staff.

At NOAA Fisheries' FY2024 average cost (Operations, Research and Facilities, $1.15B for 2,936 FTE, about $390,000 per FTE with overhead), central is roughly 130 people.

**What would change it.** No agency publishes counts of NOAA Fisheries' consultations and authorizations or how long they take. GAO-04-93 (2004) found neither service's data could measure consultation length reliably, and nothing newer was found. The size is a working assumption under `charter/STANDARDS.md` ("What needs an answer now"):
- If the Corps' published district counts (`DEC-2026-12-21-08`) show NOAA Fisheries consultations as the outside wait that holds permits past 120 days, the high option is the next step.
- If the plan's offshore build is smaller than assumed, the low option is enough.

The booking is under 0.05 point at any option, so changing it later is small.

## 4. The limits checked

- **Together, +0.013 point of FY2056 debt**, under the 0.05-point limit in the task, so both items are booked (`DEC-2026-12-21-04`; `charter/STANDARDS.md`, "The debt goal").
- **FY2056 100.87%**, within the about 100.9% accepted for now (`DEC-2026-12-20-02`). Public broadcasting's +0.04 when AI-10 is booked would take it to about 100.91%, just above that line. That is a question for Espen when AI-10 is booked; this booking does not cross the line.
- **Checkpoints unchanged:**
  - FY2040 is booked at 112.273% against the 112.268% checkpoint, and FY2050 at 105.060% against 105.050%.
  - Both are under 0.05 point above, so `goal_cost.py --check` passes without a reset.

## Sources

The sources below are public U.S. government documents, now catalogued in `library/`. Those marked "citation only" refuse automated downloads, so they have a catalogue row and no saved text.
- CRS R49506, BAAJA summary of all sections (SRC-6200), pp. 13-17, 39-40.
- NOAA FY2026 Congressional Budget Submission (June 2025; SRC-6617, citation only), NMFS control table (Exhibit 4B), p. 24; pp. 95, 108, 396.
- FY2026 explanatory statement for P.L. 119-74, NMFS table, Congressional Record, January 8, 2026, p. H257 (SRC-6613).
- NMFS Budget Update to MAFAC, May 2024, slides 7, 8 and 13 (SRC-6616).
- FWS FY2026 and FY2027 budget justifications, Ecological Services tables (SRC-6614, SRC-6615).
- P.L. 117-169 sec. 40003 (136 Stat. 2029); P.L. 119-21 sec. 40008 (139 Stat. 136).
- GAO-04-93 (2004; SRC-6618, citation only).
