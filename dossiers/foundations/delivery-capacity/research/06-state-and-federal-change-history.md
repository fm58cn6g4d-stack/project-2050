# How long big changes took in state and federal offices, and how often they slipped

Role: research note for the change-load calendar. Status: draft from one research pass on December 3, 2026. Not yet reviewed by a second reader. A helper agent's working paper for the delivery-capacity model's stage 3, kept as written (see this folder's README for how to read the markers).

The figures are in `data/state_change_history.csv` (105 rows). Each row has an ID in its note column, such as `[U07]`. This note cites those IDs.

## How to read the markers

- **[P]** I downloaded the primary file and read it directly. Only the Labor inspector general's CARES Act report qualifies (12 rows).
- **[Pt]** I read the original publisher's page or PDF through a fetch tool's text extraction (66 rows). Tables that were images did not come through.
- **[S]** A secondary source reports the figure (26 rows). This includes all paid-leave dates, which come from one advocacy group's table of statutory dates.
- **[M]** From memory, not checked (1 row, plus four dates flagged inside notes).

Each row's note also says whether it is **data** (a count or date) or **analysis** (someone's account of causes). Medians and counts marked "computed by me" are my arithmetic on the source's rows.

One warning applies to everything below. These episodes were chosen because they are well documented, and trouble gets documented. Nobody publishes a list of changes that went smoothly. So the note can show how long things took and how they failed. It cannot give a true failure rate.

## 1. State unemployment-insurance agencies

**CARES Act, 2020.** Congress passed three new programs on March 27, 2020. States had to run all three at once, during record claims.

- The flat $600 add-on (FPUC) was fastest. The median state paid in 17 days. Five of 47 reporting states took more than 30 days [U06] [U09] [P].
- The new program for the self-employed (PUA) took a median of 31 days. Twenty-six of 47 states took more than 30 days. Eight took more than 45 [U04] [U07] [P].
- The 13-week extension (PEUC) was slowest. The median was 46 days. Thirty-seven of 47 states took more than 30 days, 24 more than 45, and 12 more than 60 [U05] [U08] [P].
- The inspector general's own averages are 25, 38 and 50 days. They include territories, which were much slower [U01] to [U03] [P].
- States with finished computer upgrades started PEUC 15 days sooner than states still planning one. This is a comparison of averages, with no controls [U10] [P].
- Nine of 12 sampled states could not pay 87% of PUA claims within 21 days. The other three had no data [U11] [P]. The repository already holds this finding as EV-DEM-294.
- The Labor Department replied that a "swift rollout" of a new benefit program takes at least 30 months [U13] [Pt]. The department was defending itself. But state paid-leave history supports the number (section 3).

**The December 2020 extension.** The law was signed on December 27, 2020, one day after benefits lapsed. A month later, 11 states were still not paying PUA and 13 were not paying PEUC [U14] [Pt]. This is one think tank's scan of state websites. No auditor has confirmed it.

**Computer modernization.**

- The two finished projects in GAO's eight-state study each took about six years [U16] [Pt].
- Six projects still under way planned for two to seven years. Texas cancelled two projects after delays. Ohio had no end date [U17] [Pt].
- A four-state consortium paid $16.7 million for a system that never worked [U18] [Pt].
- The states' own association wrote in 2010 that only about one project in five came in on time, on budget and complete [U15] [Pt]. It gave no count. I found no newer rate.

**The 2021 American Rescue Plan money.**

- Congress gave $2 billion in March 2021. It took back $1 billion 27 months later [U19] [U20] [Pt].
- By 30 months, the department had awarded $783 million [U21] [Pt]. That is awards, not spending.
- The computer grants were not offered until month 28 [U22] [Pt].
- In 2024, one state team said it was running about 25 projects at once. Another said about 40. Grants with short deadlines pulled staff off the long rebuild [U23] [Pt].
- Two grant programs with similar goals were announced two months apart. Thirty-four of 36 states had to assess the same system twice [U24] [Pt].

**Lead time for a new state benefit formula or duration law.** Not found. No source gives a benchmark. The nearest evidence is rows [U13] and [U14], and a Maine agency slide that puts a typical system change at 9 to 12 months [X04] [Pt].

**What this says about load:** a state unemployment office can bolt a flat add-on onto existing payments in about two and a half weeks, needs a month or more for anything with new eligibility rules, and takes about six years to replace its system. Three new programs in one year meant most states missed a 30-day mark on two of them.

## 2. State Medicaid agencies

**The Affordable Care Act start, October 2013 to January 2014.**

- In spring 2012, 35 of 45 states told the inspector general they expected to be ready [M06] [Pt].
- On October 1, 2013, none of the 36 states using the federal exchange could pass applications to or from it. A year later, four still could not [M01] [M02] [Pt].
- Thirty-four states were replacing their whole eligibility system at the same time. Seventeen were modifying one [M03] [Pt].
- Federal money paid 90% of the build. States had spent more than $1.8 billion by September 2014 [M04] [M05] [Pt].

**Replacing claims and eligibility systems.** I found no cross-state average. Examples run long. North Carolina's was 22 months late and $320 million over [M09] [Pt]. Montana ended its contract after 44 months [M10] [Pt]. A 2012 consultant report lists schedules that grew by 25% to 100% [M08] [S]. That report also quotes a "21 of 21 late or failed" line with no source. Treat it as unverified. GAO found $38.5 million in federal money spent on two projects that were then cancelled [M07] [Pt].

**The 2023-24 unwinding.**

- Renewals restarted in April 2023 after a three-year pause.
- By September 2023, 30 states reported the same system error. It dropped whole households when only one member needed to send paperwork. The federal agency made them pause and restore coverage for nearly 500,000 people [M11] [M12] [Pt].
- At the end, at least 25.2 million people had been disenrolled. Sixty-nine percent of those lost coverage for paperwork reasons, not because they were found ineligible [M13] [M14] [Pt]. The repository holds these totals as EV-CAR-210 and EV-CAR-211.

**Home and community-based settings rule, 2014.** States were given five years. They got nine, after extensions in 2017 and 2020 [M15] [S] [M16] [Pt]. Three and a half months before the last deadline, only 18 jurisdictions had an approved final plan [M17] [S]. Afterward, 37 states still needed corrective action plans, some running to 2026 [M18] [Pt].

**Electronic visit verification, 2016.** The law gave about two years. Congress added one. Then 49 states, the District and Guam each got one more year as a "good faith" exemption [M19] [M20] [Pt]. So two years became about four for nearly everyone.

**The 2024 access rule.** The federal agency set a six-year lead time for the rule that 80% of home-care payments reach workers. It had proposed four. Reporting steps come at years three and four [M21] [Pt]. I did not check whether the rule still stands.

**What this says about load:** Medicaid agencies missed every federal deadline of five years or less in this list. Typical slip was two to four years. The one case with a system rebuild and a new program start in the same year (2013-14) failed at the connection between systems in every state that depended on it.

## 3. State paid family and medical leave

All dates are from A Better Balance's table (April 2024) [S], except Maryland's latest dates, which are from the state's 2025 fiscal note [Pt]. Months are my arithmetic.

| State | Enacted | Contributions began | Benefits began | Months | Delay |
| --- | --- | --- | --- | --- | --- |
| California | Sept 26, 2002 | Jan 1, 2004 | July 1, 2004 | 21.2 | none found |
| New Jersey | May 2, 2008 | Jan 1, 2009 | June 30, 2009 | 13.9 | none found |
| Rhode Island | July 11, 2013 | no separate start | Jan 1, 2014 | 5.7 | none found |
| New York | April 1, 2016 | July 1, 2017 | Jan 1, 2018 | 21.0 | none found |
| D.C. | Feb 17, 2017 | July 1, 2019 | July 1, 2020 | 40.4 | none found |
| Washington | July 5, 2017 | Jan 1, 2019 | Jan 1, 2020 | 29.9 | on time; early backlog |
| Massachusetts | June 28, 2018 | Oct 1, 2019 | Jan 1, 2021 | 30.2 | contributions 3 months late |
| Connecticut | June 25, 2019 | Jan 1, 2021 | Jan 1, 2022 | 30.3 | none found |
| Oregon | Aug 9, 2019 | Jan 1, 2023 | Sept 3, 2023 | 48.8 | benefits 8 months late |
| Colorado | Nov 3, 2020 | Jan 1, 2023 | Jan 1, 2024 | 37.9 | none found |
| Maryland | April 9, 2022 | Jan 1, 2027 | by Jan 3, 2028 | 68.8 | delayed three times, 36 months in all |
| Delaware | May 10, 2022 | Jan 1, 2025 | Jan 1, 2026 | 43.8 | none found |
| Minnesota | May 25, 2023 | Jan 1, 2026 | Jan 1, 2026 | 31.3 | none found |
| Maine | July 11, 2023 | Jan 1, 2025 | May 1, 2026 | 33.7 | none found |

- **Median, all 14: 30.8 months** [L15].
- **Median, the 10 built from scratch: 35.8 months.** Range 30 to 69. Without Maryland, 33.7 [L16].
- **Median, the 4 added to an existing disability program: 17.5 months.** Range 6 to 21 [L17].
- Two of the 10 from-scratch programs moved their benefit date. None of the four add-ons did [L21].
- No from-scratch program has paid benefits in under 29.9 months.

Two episodes bear on load.

- **Washington** opened on time. It got three times the applications it planned for. Waits reached 10 weeks by March 2020 and were back to two weeks by June [L18] [S] [L19] [Pt]. The same agency then took the pandemic unemployment surge.
- **Maryland's** third delay, in 2025, added 18 months. The agency said its staff had to turn to unemployment claims from federal layoffs, and it had lost its federal technology partner [L20] [Pt]. This is the clearest case found of one office dropping a build because a second demand arrived.

"None found" means the source table shows no change to the statutory dates. It does not prove a smooth launch. I did not check each state for early backlogs.

**What this says about load:** a new state benefit built from nothing takes about three years when nothing else goes wrong, and half as long when it rides on a system that already pays people.

## 4. Child care and pre-K

**The 2014 child care law: background checks.**

- No state met the first deadline in 2017. All 51 took a one-year extension [C01] [Pt].
- At the extended 2018 deadline, two states met all eight checks. Thirty-five got another waiver. Ten went on corrective plans. Four got penalty notices [C02] [Pt].
- In January 2022, seven years after the law, 34 states ran all the checks [C03] [S].
- Other parts of the same law went faster. By October 2019, 43 states had the health and safety standards in place [C04] [Pt].

**The 2024 child care rule.** It took effect April 30, 2024, with no lead time. All 51 jurisdictions asked for a waiver of up to two years on at least one piece. Forty-five could not switch to paying providers in advance [C05] [C06] [Pt]. Nineteen later asked for two more years [C07] [Pt]. That last count comes from the 2026 rule that repealed parts of the 2024 rule, so its authors had a stake. GAO's count supports the first one.

**Pre-K.**

- New York City went from about 19,300 full-day seats to more than 53,000 in about five months after state money arrived, and to 68,647 a year later [C08] [Pt]. It added seats in existing schools and centers. Evaluators named the rushed site selection as the main strain.
- Vermont's 2023 law changed an existing subsidy program in four steps over 16 months. Every eligibility step landed on time, while the same division also wrote its three-year federal plan. One piece slipped: the online application came 10 weeks late [C09] [Pt].
- New Mexico: not researched in this pass.

**What this says about load:** a rule that needs state legislation, budget action and system changes was not met by any state without at least a year's grace, and by almost none in two. Expanding an existing service with money and a single owner went fast.

## 5. Housing agencies

**Emergency rental assistance, first round.** Money reached about 400 state and local grantees in January 2021. Most had to build a program.

| Time after funds arrived | Share spent |
| --- | --- |
| 3 months | 1% |
| 6 months | 14% |
| 9 months | 46% |
| 12 months | 69% |
| 18 months | 88% |

Source: GAO-23-105410, from Treasury data [H01] to [H05] [Pt].

- At five months, 22% of grantees had paid nothing [H06] [Pt]. The count with no program at three months was not found.
- After eight months, state grantees had spent 23% on average. Local grantees had spent 47% [H07] [Pt].
- Of 21 grantees GAO interviewed, 13 named staffing, 8 named technology, 17 hired a vendor, and 8 waited on a legislature or council [H08] [Pt].
- Treasury changed its guidance six times in eight months [H08] [Pt].

**Emergency housing vouchers.** About 17.5% were leased after 12 months from the law, about 37% after 16 months, and 67% after 23 months [H09] [S] [H10] [Pt] [H11] [S]. These come from secondary readings of HUD's dashboard. HUD blocks downloads, so I did not read it.

**What this says about load:** a brand-new program handed to agencies with no system for it spends almost nothing for three months and is about half done at nine. States were slower than localities.

## 6. Federal offices

**IRS, 2021.**

- It sent the first monthly child credit payment four months after the law, to 35 million families [F01] [Pt].
- Ninety-eight percent of payments were right. But 8.3 million payments worth $3.7 billion did not go to 4.1 million eligible taxpayers, and 3.3 million went to people who were not eligible [F02] [F03] [Pt].
- In the same season the backlog of returns needing hand processing stood at 35.3 million. Two years earlier it was 7.4 million [F04] [F05] [Pt].
- More than 11 million returns needed manual review because stimulus payments did not match what filers claimed [F06] [Pt].
- The Taxpayer Advocate blames the pandemic, a decade of budget cuts and the new payments together. Nobody has measured the split.

**Social Security, 2025.** The agency says it finished 3.1 million benefit changes under the Social Security Fairness Act in six months, against its own first estimate of a year or more. It handled 83,000 cases by hand [F07] [Pt]. This is the agency's own claim, made under the second Trump administration. I found no inspector general check and no figure on what other work waited. Treat it as unconfirmed.

**CMS: Healthcare.gov, 2013.** GAO found the main cause was requirements that kept changing after work began. Key rules came six months after the contracts. The marketplace contract grew from $56 million to more than $209 million. The final readiness review slipped six months, to the weeks before launch [F08] to [F10] [Pt].

**CMS: Medicare drug benefit, 2006.** There were about 25 months between law and launch [F11] [M]. More than six million people moved from Medicaid to Medicare drug coverage on one day. Thirty-seven states set up temporary coverage in the first month [F12] [F13] [Pt]. GAO counts 29 states and the District; the two sources differ.

**What this says about load:** federal offices that own one national system can move in months, but 2021 and 2013 both show the cost landing somewhere else: in the backlog, or at the join with state systems.

## 7. Studies of capacity and overload

No study was found that sets a number for how many changes a state office can take in a year. What exists:

- **Recovery Act, 2009.** GAO visited 16 states and the District. It reported that most said they lacked staff to manage and oversee the new money, amid furloughs and hiring freezes [X01] [Pt]. This is from interviews, not a count.
- **Weatherization, 2009.** A program was scaled from $225 million a year to $5 billion and given a new wage rule. Seven and a half months in, 2% was spent [X02] [Pt].
- **Vacancies.** A consultancy survey with the governors' association put average state vacancies near 13% in 2023, and 30% to 40% in frontline agencies [X03] [S].
- **Medicaid, 2025.** State Medicaid directors told KFF that a few of them must add work-requirement systems on top of multiyear rebuilds already under way [X04] [Pt].
- **Unemployment offices, 2024.** Teams reported 25 to 40 projects at once [U23] [Pt].
- **Academic work.** One cross-country study measures the gap between policies adopted and capacity to carry them out, across 21 countries. It is not about U.S. states [X05] [S].

**What this says about load:** the literature describes overload well and does not measure a threshold. Any limit in the calendar will be the project's own judgment, built from cases like these.

## Rules of thumb the evidence supports

These are my readings of the rows. They are analysis, not findings from any one source.

1. **A new benefit built from scratch takes about three years.** Median 35.8 months across 10 state paid-leave programs; none under 29.9 [L16] [S]. The Labor Department's own benchmark is "at least 30 months" [U13] [Pt].
2. **Adding a benefit to a system that already pays people takes about half that.** Median 17.5 months across four states [L17] [S].
3. **An emergency add-on to an existing payment takes weeks, and the time grows with new eligibility rules.** Median 17 days for a flat add-on, 31 for a new group of claimants, 46 for an extension with new rules [U04] to [U06] [P].
4. **A new program given to offices with no system for it is about 1% delivered at three months, 14% at six, and half at nine.** [H01] to [H03] [Pt]. Vouchers were slower: about one-sixth leased at a year [H09] [S].
5. **Federal deadlines of five years or less for a rule that needs state systems and provider changes were missed by nearly every state. Add two to four years.** Visit verification: 51 jurisdictions needed the extra year after Congress had already added one [M20] [Pt]. Background checks: 2 of 51 on time after a first extension [C02] [Pt]. Settings rule: five years became nine [M16] [Pt]. 2024 child care rule: 51 of 51 needed waivers [C05] [Pt].
6. **Replacing a core state system takes about six years and often fails.** Two finished unemployment systems took six years each [U16] [Pt]. About one in five such projects landed on time and on budget, by a 2010 estimate [U15] [Pt]. No new program should depend on a rebuild finishing first.
7. **When two or more big changes hit one office in a year, the one with a hard date or cash going out gets done, and something else gives.** The evidence is a set of cases, not a rate:
   - 2020 unemployment offices: three programs at once; most states over 30 days on two of them [U07] [U08] [P].
   - 2013 Medicaid: a rebuild plus a new program; 0 of 36 states could exchange applications on day one [M01] [M03] [Pt].
   - 2021 IRS: the child credit went out in four months; the backlog was 4.8 times normal, and 4.1 million eligible families were missed [F01] [F03] to [F05] [Pt].
   - 2025 Maryland: paid leave pushed 18 months so staff could handle unemployment claims [L20] [Pt].
   - 2024 Vermont: every dated step on time; the undated piece slipped [C09] [Pt].
   - 2024 unemployment grants: short-deadline grants crowded out the long rebuild [U23] [Pt].
8. **A change that restarts a dormant process is itself a major change.** The unwinding only resumed renewals. Thirty states had the same system error within five months, and 69% of losses were procedural [M11] [M14] [Pt].
9. **States with modern systems move faster, by about two weeks in a crisis.** [U10] [P]. This is a correlation.
10. **Federal single-system offices move in months, not years, but with a visible error tail.** Four months for the child credit at 98% accuracy [F01] [F02] [Pt]. Day-one failures for six million people in 2006 [F12] [F13] [Pt].
11. **Late or shifting federal guidance is a repeated cause of delay.** Named by auditors for 2013 [F10], 2020 [P, in the same report as U01], and 2021 rental aid [H08] [Pt]. A calendar should count guidance dates, not only law dates.
12. **Longer federal lead times are now the norm for hard rules.** The 2024 access rule gave six years, with reports due at years three and four [M21] [Pt].

## Gaps

- **No denominator.** No source lists changes that went well. Failure rates here cannot be generalized.
- **Lead time for a state benefit-formula or duration law** (item 1d): not found.
- **Election offices:** not in the brief's numbered items and not researched. The calendar has no history for them from this pass.
- **Labor Department OIG Table 2** (its own day-count buckets) is an image. My counts from Exhibit 2 stand in for it.
- **GAO-22-104251** was read only in excerpts. Its fuller account of 2020-21 unemployment programs was not mined.
- **Spending, as opposed to awards, of the 2021 unemployment modernization money:** not found.
- **Medicaid system replacement:** no cross-state duration or failure rate. Only cases.
- **How many states were ready for the new Medicaid eligibility rules on January 1, 2014,** beyond application transfers: not found as a single count. KFF and MACPAC describe "mitigation plans" without a number in what I read.
- **Rental aid at exactly three months:** number of grantees with no program not found. The nearest is 22% with no payments at five months.
- **Emergency housing vouchers:** HUD's dashboard was not read. All three points are secondary.
- **Paid leave:** dates rest on one advocacy table plus one fiscal note. D.C.'s and others' early backlogs were not checked. Maryland's start is a legal latest date, not an event. Virginia (enacted 2026) is left out.
- **Social Security:** only the agency's own account. The brief asked for "any" example; this one is weak.
- **Part D:** the enactment date is from memory. Two sources differ on how many states stepped in (37 or 30).
- **Dates from memory** inside notes: Cures Act (December 13, 2016), Recovery Act (February 17, 2009), first rental-aid law (December 27, 2020), voucher start (July 1, 2021).
- **New Mexico child care and pre-K:** not researched.
- **Whether the 2024 access rule and the 80% requirement are still in force:** not checked.
- **Recovery Act capacity:** GAO's finding is from interviews in 17 jurisdictions. NASBO and Volcker Alliance material was not found to add numbers.
- **Corroboration.** Under the project's standards an analysis needs an independent second source before it is relied on. Rows marked "analysis" in the CSV mostly have one source each. The Century Foundation row [U14], the consultant rows [M08] [X03], and the two administration self-reports [C07] [F07] need it most.
- **Nothing here has been entered in the repository's library or evidence files.** Three items overlap entries already there: EV-DEM-294, EV-CAR-210 and EV-CAR-211, and EV-SEC-118.
