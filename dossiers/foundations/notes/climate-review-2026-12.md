# Climate review: the decision sheet

Role: the questions for Espen (they/them) from the climate policy review and the rearrangement of the climate schedule (board owed item 6; Espen, December 17-18, and December 22: "let's do climate next"). It turns `climate-recommendations-2026-12-17.md` into numbered questions in the form of `charter/decision-sheet.md`. The reasoning and sources are in that note and the three beside it: `climate-bills-analysis.md` (what the climate policy is and which bill carries it), `climate-bill-credit-r1-and-timing.md` (the timing problems) and `climate-inconsistencies-2026-12-17.md` (files that disagree). Status: for Espen, through the lead, December 22, 2026. **Nothing is decided, booked or fixed here.** All figures are from `main` at cce9dc6 (#747). The cost lines are quick estimates from `python3 models/tools/goal_cost.py --estimate`, not model runs. They are shown to two decimals, because at the tool's one decimal almost all of them round to 0.0.

## The whole federal budget first

From `python3 models/tools/goal_cost.py` and `models/data/whole-federal-budget.csv` (booked plan, main at cce9dc6):

| | FY2040 | FY2056 |
| --- | ---: | ---: |
| Overall federal deficit | $2,027B, 3.74% of GDP | $2,642B, 2.76% of GDP |
| Debt held by the public | 112.27% of GDP | **100.87% of GDP** |
| Against the 100% goal | | 0.87 point over |

FY2056 debt over 100% is accepted for now, up to about 100.9% (`DEC-2026-12-18-02`, `-19-03`, `-20-02`). That leaves about 0.03 point, and public broadcasting's +0.04 (AI-10) is already queued for it (board owed item 3). **So any cost below goes past the line you accepted.** If you take the recommendations, together they add about **+0.04 point** (FY2056 debt about 100.91%; about 100.95% with AI-10). Debt account: −9.37 points to offset. 75-year test: passes. Household tests: A2 81.7%, B3 7.0%, F2 thinnest +$202.

## The schedule at a glance

The plan passes three budget bills by majority vote: **R1** about February 2029, **R2** by about January 2030, **R3** by about summer 2030. The carbon fee starts January 1, 2031 (decided). Questions 1-4 move pieces between them:

| Piece | Now | Recommended | When people get help or pay |
| --- | --- | --- | --- |
| Automatic energy bill credit (CLI-5H) | R3 | **R1** | First credits winter 2029-30, a year earlier |
| Bill protection (CLI-5L) | R2 | **R1**, with the credit | It rides on the credit, so it can't come before it |
| Wind and solar credits (part of CLI-1A) | R2, "from tax year 2030" | **Enacted in R1**, still for projects finished from January 1, 2030 | Projects starting in 2029 know the credit is law |
| Worker transition guarantee (CLI-11) | R3, layoffs from January 1, 2030 | **R1**, layoffs from R1's enactment | Workers laid off in 2029 are covered |
| Methane fee (REV-C3) | R3, charged on 2030 emissions | **R2**, charged from January 1, 2031 | One start date with the carbon fee; nothing retroactive |

Unchanged: the carbon fee and the dividend (R2, fee from January 2031, first dividend October-December 2030), the border adjustment (R3, from January 2031), heat pumps through Weatherization, the grid money, the standards (the clean power and climate act, 2029-30).

## Shelf 1. Commitments: you decide each one

Questions 1-5 change when people get help or pay, or what the plan promises. Questions 6-8 set rules for programs you already decided and cost nothing; they are here because each changes what a program promises.

### 1. Should the automatic energy bill credit and bill protection be enacted in R1, so the first credits reach households in winter 2029-30 instead of 2030-31?

- **Recommended: yes.** Enact both in R1. States that can't match their records in time pay the first winter on applications, as LIHEAP does now, and switch to automatic payment in winter 2030-31.
- **Why:** bills are rising now, for reasons that have nothing to do with the plan (residential prices up about 31% from 2020 to 2025, EV-CLP-001). Today bill protection (R2) is paid through a credit that only arrives in R3, which is an ordering error. The credit never depended on the carbon fee: the general fund pays it in FY2030-39 either way. It also helps the "every fifth ahead from the first year" test (F2) in FY2030, where that test is thin.
- **Cost to the goals** (quick estimate): one extra winter, about $8B in FY2030 above today's LIHEAP: about **+0.02 point** of FY2056 debt (about +0.04 for the whole $12B).
- **Alternatives:**
  - (b) Enact both in R1 but start in winter 2030-31, as now: no cost; fixes the ordering error only.
  - (c) Keep the credit in R3 and move bill protection to R3 with it: no cost; fixes the ordering, but help comes a year later.
- **What to watch:** states' lead time (R1 about February 2029, state plans due September 1, 2029), so the 2027-28 dry-run match of SNAP and SSI records becomes essential.

### 2. Should R1 enact the wind and solar credits now, so projects that start building in 2029 know the credit is law?

- **The gap:** under the 2025 law, new wind and solar projects lose their credits unless they started by July 4, 2026 or finish by the end of 2027 (EV-CLP-220). R2 brings them back only from tax year 2030. Storage, nuclear and geothermal never lost theirs (EV-CLP-222).
- **Recommended: (a) R1 enacts R2's wind and solar restoration now, for projects placed in service from January 1, 2030.** A developer starting a project in 2029 can then finance it on a credit that is already law. This changes the bill, not the money: the booking already pays credits from FY2030.
- **Cost to the goals** (quick estimate): about **0.00 point**.
- **Alternatives:**
  - (b) Also credit projects started after R1 and finished during 2029 (mostly solar). Roughly $5-15B, about **+0.02 to +0.05 point** (central about +0.03). **This is rough, good to about a factor of two.** It scales two existing figures to one part-year of wind and solar: JCT's score of the 2025 law's cuts to these credits (about $152B over FY2026-33, EV-CLP-217) and the energy model's credit total (about $1.03T over FY2030-39). It is not a model run.
  - (c) Leave the credits in R2, as now: no cost; 2029 starts wait on R2.
- **Why not more:** the energy model finds grid access, not price, limits how fast wind and solar get built (`models/tools/energy/results.md`), so an extra year of credits adds less to the 2030 build goal than it first seemed. The December 17 note's earlier guess (+0.1 point) counted storage, which never lost its credit.

### 3. Should the worker transition guarantee be enacted in R1 and cover fossil-fuel workers laid off from R1's enactment, instead of from January 1, 2030?

- **Recommended: yes**, enacted whole in R1. The general fund pays until the carbon fee starts, as you decided for other transition help (`DEC-2026-12-02-06`).
- **Why:** coal closures are already scheduled before 2030 (172 GW of coal in May 2025, 145 GW by the end of 2028, EV-CLP-508). Workers laid off in 2029 shouldn't fall outside a guarantee meant for exactly them. R1 already writes the guarantee into wage insurance's rules (LAB-18.07); enacting both in one bill removes a reference to a law that doesn't exist yet.
- **Cost to the goals** (quick estimate): an extra year of coverage, under $1B: about **+0.003 point**.
- **Alternatives:**
  - (b) Keep it in a later bill but date coverage back to R1's enactment: about the same cost; workers wait for the payment.
  - (c) Keep January 1, 2030: no cost; 2029 layoffs get wage insurance only.

### 4. Should the methane fee be enacted in R2 and charged on emissions from January 1, 2031, the same day as the carbon fee?

- **The problem:** today R3 (summer 2030) charges methane emitted from January 2030, so the fee partly reaches back before the law. It also starts a year before the carbon fee.
- **Recommended: yes.** Nothing retroactive; one start date, so EPA and the IRS run one launch; and a full year's notice, which is the point of the fee: operators fix leaks to earn the exemption.
- **Cost to the goals** (quick estimate): gives up the 2030 charge, about $4B, about $3B after the tax offset: about **+0.01 point**.
- **Alternatives:**
  - (b) R2 enacted by October 2029 and charged from January 1, 2030: no cost, but it works only if R2 is on time.
  - (c) Keep it as now: no cost; partly retroactive.

### 5. LIHEAP's restored block grant stays in yearly appropriations, with the new $8B credit on top as mandatory money. Should the credit also make up any cut to that block grant?

- **Recommended: (a) keep the booked split and add a guard:** if Congress funds the block grant below its restored level, the mandatory credit's money rises by the shortfall. Correct the specification's wording to "a mandatory credit of about $8 billion a year on top of the restored block grant".
- **Why:** the money already agrees across the files (about $4.35B restored plus $8B new, about $12B in all; no double count). The risk is structural: the administration has proposed ending LIHEAP (EV-CLP-035), and a later cut would leave states without their application path and crisis money.
- **Cost to the goals:** **none** as booked; the guard pays only if Congress cuts.
- **Alternatives:**
  - (b) Make the whole $12B mandatory and stop appropriating the base: about the same money, but the restoration row moves to mandatory spending.
  - (c) Make the credit $12B and keep appropriating the base too: about $4B a year more, about **+0.34 point**. Not recommended.

### 6. Should one front door for home repair, Weatherization, LIHEAP and the bill credit let eligibility flow one way only?

- **The problem:** the housing specification says a household eligible for any of these is eligible for all (HOU-12.03). Home repair reaches owners up to 120% of area median income; LIHEAP and Weatherization stop far lower. As written, it would spread their fixed money over better-off households.
- **Recommended:** one application, one home assessment, one income record. A household that qualifies for LIHEAP, Weatherization or the bill credit qualifies for home repair automatically; not the reverse. The programs stay where they are (Weatherization at DOE, repair at HUD), joined at the front door.
- **Cost to the goals:** none.
- **Alternatives:** (b) the specification as written, eligibility both ways; (c) separate doors, as today.

### 7. When a charging site gets both the restored charger tax credit and a Charging Gap award, should total federal money be capped?

- **Recommended:** allow both, but total federal support may not exceed the program's 80% of the site's cost; the award is cut by the credit's value. The site states its expected credit when it bids. The overlap ends when the vehicle credits phase out after 2034.
- **Cost to the goals:** none, or a slight saving.
- **Alternatives:** (b) one or the other, not both; (c) no rule, so federal money could exceed a site's whole cost.

### 8. Should Buy Clean's embodied-carbon limits apply to federally funded highway projects, phased in?

- **Recommended: yes, phased.** Concrete, cement and steel first, where suppliers already publish the needed declarations; asphalt and glass once declarations are common. Small projects below a size threshold are exempt. Written once in the clean power and climate act; the Moving America Act's highway title refers to it. Highways are the largest public buyer of these materials, and Buy Clean is the demand side for the clean steel and cement the plan's contracts pay to build (CLI-9.01).
- **Cost to the goals:** none to the budget.
- **Alternatives:** (b) federal construction only, leaving highways out; (c) all materials at once.

## Shelf 2. Consent items: adopted as recommended unless you strike one

| # | Item | Recommendation | Cost to the goals |
| --- | --- | --- | --- |
| 9 | Five decision records that disagree | Record the later or booked choice in each: the credit hold is the booked $47B, not "about $52B" (`DEC-2026-11-25-03`); the larger carbon fee was dropped (`-11-25-05` changed by `-11-25-14`); B3 is measured every or nearly every year (`-12-04-07` changed by `-12-08-02`); the public builder's early credit is deferred (`-12-04-48` stands; correct RF-052 and the booking plan); the standard's payments stay booked on the model's 73% path while you plan on 70% (the cautious side for debt) until the demand-responsive model reconciles them | None |
| 10 | The clean-up after your answers | **Public pages first** (the public case and the site: the January 2031 fee start at about $36, "$405 an adult", the 2035 result as about 43% below 2005 in net greenhouse gases, a recomputed cost headline); then one routine PR per dossier (clean power with `provisions.json` rebuilt from the corrected specification, carrying your answers to 1-8; transportation; secure floor; fair financing); then the ledger and vote files | None |

## Shelf 3. For information

- The four climate notes are rechecked against main at cce9dc6 and added to main with this sheet. Since December 17, only part of one finding was fixed (#723 put the fuel-tax steps on January 1 in transportation's provisions and delivery table). The clean power specification, README and public case are unchanged.
- New since December 17: the Corps decisions (`DEC-2026-12-21-05`: clean power's large competitive projects open to Corps flood projects; the flood standard applies to Corps design) and FEMA's Disaster Relief Fund at CBO's baseline (`DEC-2026-12-19-01`) aren't in the clean power specification yet. They go into item 10's clean-up. The overlap of permitting staff (CLI-14P) with the consultation money booked in #740 stays with board owed item 4 (RF-561, RF-562).
- The December 17 note's methane wording is corrected: the fee isn't a booked row of its own; it enters the booked path through the add-ons' financing (CLI-5) and the tax offset.

## After your answers

- The lead records them in one decision PR.
- Questions 1-4 then need one booking PR: ledger rails, the one-time costs, the debt-account rows, and the household tests rerun.
- Item 10's clean-up follows, carrying the answers to 1-8 into the specifications in the same pass.

## Commands

```
python3 models/tools/goal_cost.py                                  # the whole-budget line
python3 models/tools/goal_cost.py --estimate once:2030:8           # Q1: +0.024 (two decimals from estimate())
python3 models/tools/goal_cost.py --estimate once:2030:12          # Q1, whole credit: +0.036
python3 models/tools/goal_cost.py --estimate once:2030:5           # Q2 (b), low: +0.015
python3 models/tools/goal_cost.py --estimate once:2030:15          # Q2 (b), high: +0.045
python3 models/tools/goal_cost.py --estimate once:2030:1           # Q3: +0.003
python3 models/tools/goal_cost.py --estimate once:2031:3           # Q4: +0.009
python3 models/tools/goal_cost.py --estimate yearly:2030:0.0116    # Q5 (c), $4.35B a year: +0.34
```

The tool prints one decimal; the two-decimal figures are its own `estimate()` function, read directly.
