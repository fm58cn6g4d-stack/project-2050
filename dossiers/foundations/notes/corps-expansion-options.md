# Stage I sheet: how far the Corps of Engineers grows beyond its restore

Role: the priced options for `DEC-2026-12-19-02`, the Corps of Engineers' growth beyond its FY2024 restore: more capacity in its Regulatory Program, so that permits under Clean Water Act section 404 and Rivers and Harbors Act section 10 are decided faster, and more civil works construction. Status: for Espen (they/them), through the lead, December 20, 2026 (stage I, board "Owed" item 1, part B). **Nothing is booked and nothing is decided here.** The restore itself is booked separately (RST-CORPS, #734, `DEC-2026-12-19-01`, `-03`). Every cost-to-the-goals line is a quick estimate from `goal_cost.py --estimate`, not a model run.

## The whole federal budget first

From `python3 models/tools/goal_cost.py` and `models/data/whole-federal-budget.csv`:

| | Main (after #730) | With #734 (NIH, NSF and the Corps restored), measured on the branch |
| --- | ---: | ---: |
| FY2040 deficit | $2,011B, 3.71% of GDP | $2,021B, 3.73% of GDP |
| FY2040 debt held by the public | 112.04% of GDP | 112.19% |
| **FY2056 debt held by the public** | **100.30%** | **100.65%** |
| Gap to under 100% | 0.30 point over | 0.65 point over |

`DEC-2026-12-19-03` accepts FY2056 up to about 100.7% for now. With #734 booked there is about **0.05 point** of that left. Public broadcasting's +0.04 (AI-10) is also expected to use it. Any expansion of the Corps above about $0.1B a year therefore goes past 100.7%. That is question 2 below.

## What the Corps has now

**Regulatory Program (account 096-3126).**
- *Funding.* About flat in dollars since FY2020: $210M in FY2020-21, $218M in FY2023 and $221M in FY2024-26. The FY2026 figure is enacted (P.L. 119-74, January 23, 2026). The 2021 infrastructure law added a one-time $160M [CRS R48599, Table 6; CRS R46320; CRS R48572] (data). In real terms that is about 10% below FY2019-21. CBO's baseline grows it with prices, to $256M in FY2030 (the account ledger).
- *Staff.* About 1,300 normally. An estimated 15-30% left in 2025, which leaves about 1,000. OPM cannot separate the program, so these are press-report estimates (`models/tools/delivery/baaja_agencies.csv`, row `corps`; `dossiers/foundations/notes/baaja-paths.md`). No published Corps count was found.
- *Workload in FY2025.* About 72,000 permit actions reviewed and 52,000 permits or verifications issued, 92% of them general permits; 15,000 jurisdictional determinations [USACE, FY2025 Civil Works Agency Financial Report] (agency data). Nationwide permits cover about 55,000 activities a year, about 31,700 of which need a pre-construction notice [91 FR, January 8, 2026] (agency data). That leaves roughly 4,000 decisions a year by individual permit. This is a subtraction, not a published number.
- *Speed.* In FY2024 a nationwide-permit verification took 55 days on average and a standard individual permit took **253 days**, both counted from a complete application [91 FR, January 8, 2026] (agency data). The Corps' own targets are 85% of general permits decided within 60 days and 70% of individual permits within 120 days. It met neither:

  | Decided on time | FY2022 | FY2023 | FY2024 | FY2025 |
  | --- | ---: | ---: | ---: | ---: |
  | General permits within 60 days (target 85%) | 75% | 75% | 81% | 83% |
  | Individual permits within 120 days (target 70%) | 49% | 50% | 56% | 60% |

  Source: the FY2025 Agency Financial Report (agency data). The Corps says the misses come from how districts prioritize work and from waiting on other agencies, chiefly Endangered Species Act consultations and section 401 state certifications (agency analysis, 2025, second Trump administration; read with the skepticism `DEC-2026-10-30-01` asks). The 2025-26 figures were reported while staff were falling, so they may flatter the trend. No national backlog of pending applications is published.

**Civil works construction (account 096-3122).**
- *Funding.* $2.68B in FY2020 and $2.69B in FY2021; $1.81-1.85B in FY2023-25; **$3.17B enacted in FY2026** [CRS R48599, R46320] (data). Total civil works was $10.4B in FY2026.
- *Against CBO.* CBO's February 2026 baseline predates the FY2026 act and carries construction at $1.61B in FY2026, $1.77B in FY2030 and $2.03B in FY2036 (the account ledger). In FY2024 dollars that is about half the FY2019-21 level of about $3.1B.
- *The restore (#734)* lifts the whole Corps group back to FY2024 in real terms. Placed pro rata, about $0.3B a year of it falls on construction.
- *Supplemental money.* The 2021 infrastructure law gave the Corps $17.1B, of which $11.6B was construction, mostly in FY2022 [CRS IN11723] (data). Disaster acts added $3.0B (2022), $0.56B (2023) and $0.7B (2025) of construction [CRS R48572] (data). As that money spends out, construction outlays run about $4.5-5.0B a year in FY2024-28 and fall after (the ledger's outlays). Contractors are working at that rate now.
- *Backlog.* About $110B of authorized construction plus rehabilitation, as the Chief estimated in June 2021, not updated since. The FY2020 figure was $96B [CRS R46320] (agency data). All construction and most design are contracted out. About 26,000 civilian staff work in civil works [FY2025 Agency Financial Report] (agency data).
- *Spend-out.* Construction money spends out slowly: in FY2025 only 36% of all available civil works funds were spent [FY2025 Agency Financial Report] (agency data). Outlays below use the budget model's nondefense spend-out (25%, 36%, 30%, 10% over four years; `spendout-discretionary-cbo.csv`).

**What the plan already books that touches this.**
- **CLI-14P,** permitting staff for the grid build: about $0.3B a year across FERC, Interior, the Corps, the Forest Service and the Permitting Council, not yet split by agency (`dossiers/clean-power/6-cost.md`, 6e). Its sizing assumed the Corps' regulatory staff return to about 1,300 plus 10%, about 1,430 (`baaja-paths.md`). **The options below are on top of that return, not a second payment for it.**
- **CLI-7K,** the mitigation fund, wildfire work and buyouts at $3-6B a year. Part of it goes to large competitive projects. Whether Corps projects may compete for it was left open by the stance sheet (`program-stances-sheet.md`, item 4).
- **BAAJA,** the 2026 permitting law (`dossiers/foundations/notes/baaja.md`). It caps section 401 review at one year, shortens ESA consultation, and excludes Corps water projects under $50M from NEPA review. That removes some of the outside waits the Corps blames, so staff are a larger share of what is left.

## What "faster" means: the measure

**The proposed measure, for every option:** the share of standard individual permits decided within 120 days of a complete application, district by district. This is the Corps' own target and its own published count, so it needs no new reporting.
- The commitment is **70% by FY2033** (60% in FY2025).
- It comes with a reading of the average for a standard individual permit, **under 150 days by FY2035** (253 in FY2024).
- General permits keep the Corps' 85%-within-60-days target (83% in FY2025).

These are **review triggers, not gates**, as the outcome targets are (`DEC-2026-12-04-07`). If a district misses them two years running, its counts and its outside waits (ESA, 401) are published side by side, and the next budget looks again.

The link from staff to days is a **working assumption**, not a measured relationship. Neither GAO nor CRS has estimated one, and the Corps publishes no figure for decisions per project manager. The basis for the assumption:
- about 4,000 individual decisions, 31,700 notices and 15,000 determinations a year;
- about 1,000 staff now and 1,300 before 2025;
- the outside waits that BAAJA shortens.

On that basis, getting back to 1,300-1,430 people (CLI-14P's path) should restore the FY2024-25 trend. Reaching 70% within 120 days, a level the Corps has never reached, needs people beyond that. The range is wide. If a pilot district shows that staff are not the binding limit, the permit half should be resized; that is the finding that would change this choice.

## The options

The building blocks, in FY2024 dollars and then grown with prices like the restores:
- **The permit half: the Regulatory Program up 50%,** +$110M a year, about 650 more staff (about $170,000 a person, the program's own ratio), phased in over FY2030-32. Hiring is slow. The Corps' fastest recorded pace, scaled to this program, is about 61 people a year (`baaja_agencies.csv`), and CLI-14P's return to about 1,430 already uses it until about FY2034. So 650 more by the mid-2030s needs the direct-hire and pay authorities `baaja-paths.md` names. Without them the money arrives before the people.
- **The construction half:** a yearly addition to the construction account from FY2030, on budget authority, with outlays following the spend-out.

| Option | Regulatory Program | Construction above CBO's baseline and the restore | Budget authority: FY2030 / FY2035 / FY2030-39 | Outlays: FY2030 / FY2035 / FY2030-39 | Cost to the goals (estimate) |
| --- | --- | --- | --- | --- | --- |
| **A. Permits only** | +50% | none | $0.04B / $0.14B / $1.3B | about the same (staff spend in the year) | `goal_cost.py --estimate yearly:2030:0.00011 --estimate yearly:2031:0.00011 --estimate yearly:2032:0.00012`: about **+0.01 point** of FY2056 debt (FY2040 +0.00) |
| **B. Permits and construction back to FY2020-21 (recommended)** | +50% | +$1.3B a year (FY2024 dollars), half in FY2030, all from FY2031 | $0.79B / $1.79B / $16.9B | $0.23B / $1.75B / $14.7B | `... the same three --estimate items ... --estimate yearly:2031:0.0040`: about **+0.12 point** (FY2040 +0.05) |
| **C. Permits and a larger build** | +50% | +$3.0B a year, phased FY2030-32 | $1.19B / $3.94B / $35.6B | $0.32B / $3.87B / $30.6B | `... the same three --estimate items ... --estimate yearly:2031:0.0046 --estimate yearly:2032:0.0046`: about **+0.26 point** (FY2040 +0.09) |

How to read the table:
- The estimates hold each option's FY2030-36 share of GDP every year. #734's measured run came in about a fifth below its quick estimate (+0.35 against +0.42), because a cost that grows with prices shrinks as a share of GDP. These likely overstate by about as much.
- **On top of #734's 100.65%:** A leaves FY2056 at about 100.66%, B takes it to about 100.75-100.77%, C to about 100.86-100.91%.

**A. Permits only.**
- *Buys:* the permit half alone. It is the cheapest way to the 120-day target and stays inside the 100.7% Espen accepted.
- *Leaves out:* more civil works, which `DEC-2026-12-19-02` asks for. Construction stays at CBO's baseline plus the restore, about $1.85B a year in FY2024 dollars. That is below FY2026's enacted $3.17B and the FY2019-21 level, so the backlog keeps growing.

**B. Permits, and construction back to its FY2020-21 level (recommended).**
- *Buys:* the permit half, plus construction held at about $3.1B a year in FY2024 dollars, roughly what Congress enacted for FY2026 and what it gave in FY2020-21. That is about $13-15B more federal construction over FY2030-39, plus sponsors' shares.
- *Why recommended:* it does what Espen asked for, at a level the Corps and its contractors have recently carried, so delivery risk is low. The work starts as the infrastructure law's money finishes spending out, so it keeps a working pipeline going rather than building a new one.
- *Cost to the debt goal:* it goes about 0.05-0.07 point past the 100.7% accepted for now (question 2).

**C. Permits and a larger build.**
- *Buys:* construction at about $4.8B a year in FY2024 dollars, close to the rate the Corps is spending infrastructure-law money now. That is about $30B more over FY2030-39, plus sponsors' shares; together they might come to roughly a third of the 2021 backlog estimate (rough).
- *Risks:* it needs sponsors to find their cost shares at that pace and keeps contractors at the infrastructure-law peak for a decade. Neither is tested. It roughly doubles B's debt cost, to about 100.9% in FY2056.

**Not chosen as options:**
- *Doubling the Regulatory Program.* The hiring record says it could not be staffed before the late 2030s.
- *A larger permit half with no construction.* It does not meet `-19-02`.
- *Growing section 214 agreements,* under which applicants (utilities, gas companies, railroads) fund the Corps staff who review their own permits; there were 23 agreements and more than 3,600 permits by July 2024 [GAO-25-107637] (data). It costs the government nothing, but GAO found the process not transparent, and it moves service toward applicants who can pay. Public staff serve every applicant in turn.

## Burden and delivery

Everything goes through existing machinery (`DEC-2026-11-09-13`, `DEC-2026-11-13-08`):
- **Permits.** The money goes to the existing Regulatory Program account and its district offices, through the existing request and tracking system. There is no new permit type, test or form, and applicants file nothing new.
- **The measure.** It is the Corps' own published count. The plan adds only a district-by-district publication of it beside the outside waits, the "published counts with a review trigger" the standards prefer.
- **Applicants' burden** goes down: a shorter wait is the whole point. The only burden added is on the Corps, which must hire. That is why the phasing and the hiring authorities matter.
- **Construction.** The money goes through the existing construction account and the annual work plan, on projects Congress has already authorized, with today's cost-sharing rules. There are no new eligibility tests.
- **The construction burden** falls on sponsors, who must find their shares. It is lightest under B, which keeps the recent pace.
- **Where the money is placed.** Construction outlays are purchases from contractors. The permit staff are public pay. Neither has a household key in the household tests, so A2, B3 and F2 do not move, as with RST-CORPS.

## Questions for Espen (for the lead to put)

All three are shelf 1, commitments.
1. **How far the Corps grows.** A, permits only (+0.01 point); **B, permits and construction back to its FY2020-21 level (recommended, +0.12 point estimate)**; or C, permits and a larger build (+0.26 point).
2. **The debt margin.** B or C takes FY2056 past the about 100.7% accepted for now (`DEC-2026-12-19-03`): to about 100.75-100.8% under B, about 100.9% under C, before AI-10's +0.04. Is booking it on your OK, with the overshoot brought back at the next tax or savings decision as `-19-03` says, acceptable? Or should the lead bring an offset with it? Recommended: book on OK, as `-19-03` did.
3. **The measure of "faster".** 70% of standard individual permits decided within 120 days by FY2033, and the average under 150 days by FY2035, as review triggers, not gates. Yes or no. Recommended: yes.

Also, for clean power's next pass, not for this sheet: should CLI-7K's large competitive projects be open to Corps flood projects? It costs nothing and could add civil works under any option.

## What stays open

- *Staff and days.* The link between staff and days is a working assumption. Study it in implementation: a first-year read of the district counts against hires.
- *The hiring authorities* (direct hire, pay flexibility) belong to the capacity foundation's design (CAP-7). This sheet assumes they exist from FY2030.
- *CLI-14P's split by agency.* It is unplaced, so the Corps' share of it is not yet fixed. Booking this option should place it first, so the two are not counted twice.
- *Investigations and O&M.* These accounts are untouched. O&M runs about 28% below FY2024 in real terms on CBO's baseline. The restore covers part of that, and the backlog's rehabilitation and repair part is not sized here.

## Sources and commands

- CRS R48599, *Energy and Water Development: FY2026 Appropriations*, March 25, 2026, Table 6, https://www.congress.gov/crs-product/R48599 (data).
- CRS R46320, *USACE: Annual Appropriations Process*, October 17, 2022, Table 1, https://www.congress.gov/crs-product/R46320 (data).
- CRS R48572, *USACE: Supplemental Appropriations*, June 16, 2025, https://www.congress.gov/crs-product/R48572 (data).
- CRS IN11723, *IIJA Funding for USACE Civil Works*, April 18, 2025, https://www.congress.gov/crs-product/IN11723 (data).
- USACE, *FY2025 Civil Works Agency Financial Report*, https://www.publications.usace.army.mil/Portals/76/FY25%20Civil%20Works%20Annual%20Financial%20Report%20FINAL.pdf (agency data and analysis, 2025).
- Army and USACE, *Reissuance and Modification of Nationwide Permits*, 91 FR, January 8, 2026, https://www.govinfo.gov/content/pkg/FR-2026-01-08/html/2026-00121.htm (agency data).
- GAO-25-107637, *Army Corps of Engineers: Expedited Permitting Process Would Benefit from More Transparency*, January 29, 2025, https://www.gao.gov/products/gao-25-107637 (data and analysis).
- Repository: the account ledger (`models/data/budget/accounts/ledger.csv`, accounts 096-3122, 096-3126, 096-3123); `models/tools/delivery/baaja_agencies.csv`; `dossiers/foundations/notes/baaja-paths.md`, `baaja.md`; `dossiers/clean-power/6-cost.md` (CLI-14P), `4-specification.md` (CLI-7K.01); `dossiers/foundations/notes/program-stances-sheet.md`, item 4; `dossiers/foundations/fair-financing/notes/account-trajectory-insights.md` (the Corps below FY2019, OUT-05); `dossiers/foundations/notes/outcomes-refresh-2026-12.md`.

The estimates, run from the repository root:

    python3 models/tools/goal_cost.py
    python3 models/tools/goal_cost.py --estimate yearly:2030:0.00011 --estimate yearly:2031:0.00011 --estimate yearly:2032:0.00012                                   # A
    python3 models/tools/goal_cost.py --estimate yearly:2030:0.00011 --estimate yearly:2031:0.00011 --estimate yearly:2032:0.00012 --estimate yearly:2031:0.0040       # B
    python3 models/tools/goal_cost.py --estimate yearly:2030:0.00011 --estimate yearly:2031:0.00011 --estimate yearly:2032:0.00012 --estimate yearly:2031:0.0046 --estimate yearly:2032:0.0046   # C

`goal_cost.py` prints the points to one decimal. The two-decimal figures above come from its `estimate()` function on the same specs.
