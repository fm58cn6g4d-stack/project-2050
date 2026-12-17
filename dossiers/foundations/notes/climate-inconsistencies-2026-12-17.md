# Climate provisions: changes not yet carried into the files, and files that disagree

Role: an audit note for Espen's discussion of the climate analysis (`climate-bills-analysis.md`, `climate-bill-credit-r1-and-timing.md`). Status: findings only; nothing here is fixed or decided. Checked against `main` at 83937fe, December 17, 2026. I spot-checked the main findings against the files; the rest come from two read-only audits run in this session and are cited by file and line so they can be checked.

**The short version.** The clean power dossier was written November 13-14. Since then, about fifteen of your decisions have changed climate provisions. The budget model and some of the money sections (`6-cost.md`, `5-delivery.md`) were updated as each one was booked. But the **specification** (`4-specification.md` and `provisions.json`), the **README**, the **public case** (`9-public-case.md`) and the **transportation dossier** mostly were not. So a reader of the specification or the public case sees an older plan than the one that is booked.

## Part 1. Your decisions that the files don't yet show

Ordered by how much it matters to a reader.

| # | Your decision | What changed | Still says the old thing |
| --- | --- | --- | --- |
| 1 | `DEC-2026-12-02-05` (Dec 2) | The carbon fee starts **January 1, 2031**, at about $36 a ton; the first dividend goes out October-December 2030 | `4-specification.md:40` ("$25 a ton of CO2 in 2030"), `:46` (CLI-2A.03: "the price begins July 1, 2030 and the first dividend goes out in April-June 2030"), `:165`; `provisions.json`; `README.md:13`; **`9-public-case.md:11`** ("starting at $25 a ton in 2030"); `6-cost.md:49`, `:55` ($1.20T raised, "$133 an adult in 2030": pre-A3 figures); `agenda.csv` REV-C1G; the energy model's prose (`results.md:232`, written by `run.py:139`). The delivery timeline is already right. |
| 2 | `DEC-2026-12-05-22` (Dec 5, replacing `-12-04-23`) | Clean-heat standard: **45% of heating sales in 2032, 60% in 2034**, with four supporting levers; booked, energy model rerun | `4-specification.md:78`, `:173` and `provisions.json` (CLI-4H.01: "60% in 2032"); `8-change-our-minds.md:32`; `memos/10-clean-heat-levers.md:3` (still "options for Espen, not decided"); `5-delivery.md:84` cites the replaced decision; `climate-bills-analysis.md` (my note) |
| 3 | `DEC-2026-11-25-03`, `-18` (G17 B, G25.2) | Clean-energy credits **held at their FY2037 level in FY2038-39, written into law as a ceiling**; booked | `4-specification.md:59-60` (CLI-1A.02, .03: no ceiling); `6-cost.md:19` (credits still rise to $88.8B and $91.7B); no mention anywhere in the clean power dossier |
| 4 | `DEC-2026-12-04-22` (Dec 4) | **The national grid project list and the public builder's start move into 2029-30** (with line-crew training) | `5-delivery.md:77` ("About 2031: DOE publishes the first national-interest list"), `:78` ("By 2032 … the builder of last resort can start"), `:124`; `8-change-our-minds.md:20`; `models/tools/delivery/change_events.csv:110`. Only the training part was carried in (CLI-14.03). |
| 5 | `DEC-2026-12-04-19` (Dec 4; booked in stage 2) | Clean-vehicle per-mile charge, truck weight-distance charge and rail diesel tax move from **October 2030 to October 1, 2031** | Transportation `4-specification.md:21`, `:42`, `:57`, `:58`; `5-delivery.md:30`, `:81` |
| 6 | `DEC-2026-12-17-03` (today) | Fuel-tax steps take effect **each January 1, not October 1** (not yet booked) | Transportation `4-specification.md:20`, `:40`; `3-design.md:85`; `5-delivery.md:27`; `provisions.json` (MOV-29.01) |
| 7 | `DEC-2026-12-11-09` (Dec 11) | The 2035 goal is measured as **net greenhouse gases**; the decided set reaches **about 43%** below 2005 (`results.md:56`) | **`9-public-case.md:42` and the public site** compare "about 41% below 2005" (energy CO2 only) with the 61-66% net-GHG goal, a different measure; `4-specification.md:79` (CLI-14.01) still gives the legacy 48% |
| 8 | `DEC-2026-11-25-17` (G25.1) and the stage 2 bookings | The credits' tail after FY2039 was corrected, and several clean power rows were rebooked | The headline **"$1.73 trillion over FY2030-39 and $84 billion in FY2040"** (`README.md:3`, **`9-public-case.md:61`**, `6-cost.md` part 6) predates the January 2031 start, the credit hold, clean heat, permitting staff and line-worker training. Not recomputed; it is likely lower now. |
| 9 | `DEC-2026-11-25-14` (G24 B) | The "larger carbon fee" no longer counts as a later revenue step | `fair-financing/5-budget-process.md:24`, `:93`; `4-fiscal-path.md:325`. `decision-status.csv` doesn't mark `DEC-2026-11-25-05` (which added the step) as changed. |
| 10 | `DEC-2026-12-04-32` (Dec 4) | The child benefit starts on enactment in 2029 | `secure-floor/4-specification.md:216` ("No later than July 2030"); `:44` (FAM-1.09 still "when clean power designs it", although the dividend's rail was decided November 13) |
| 11 | `DEC-2026-12-04-47`, `-12-05-01`, `-03` | Line-worker training (LAB-8L) and permitting staff (CLI-14P) are booked | `4-specification.md:81` still says "Not booked"; neither has a provision in the specification or a row in `agenda.csv`; `dossiers/work/` doesn't mention LAB-8L |
| 12 | `DEC-2026-12-01-18`, `-12-01-04` | LIHEAP's block grant restored to its FY2024 real level, plus 10% in FY2029 | `4-specification.md:24` still lists LIHEAP funding as a 2027-28 attempt. See Part 2, row 1, for how this meets the bill credit. |

## Part 2. Files that disagree with each other

| # | Provision | The disagreement | Which looks right | Matters for |
| --- | --- | --- | --- | --- |
| 1 | CLI-5H.01 and LIHEAP | The specification (`4-specification.md:103`) describes **LIHEAP's block grant made mandatory at about $12B a year**. The ledger books the credit as **$8B a year on top of LIHEAP** and separately restores the discretionary block grant (RST-LIHEAP). My R1 note assumed "on top". | *Checked December 17:* the money agrees: about $4.35B of restored, appropriated LIHEAP (RST-LIHEAP) plus about $8B of new mandatory money, about $12B in all, with no double count. What differs is the structure: whether the $4B base becomes mandatory too. See the recommendations note. | Structure (how protected the base is) |
| 2 | HOU-12.03 and the clean power programs | Housing's spec says anyone eligible for home repair, Weatherization, LIHEAP or the clean power retrofits is eligible for all of them (`home/4-specification.md:762`), and leaves the merger to clean power (`:765`). The clean power spec never mentions HOU-12. Its bill credit is a records match (SNAP, SSI, LIHEAP, FDPIR), and Weatherization stays "as today". | Unclear: the housing rule widens LIHEAP and the retrofits beyond clean power's rules, and the merger question was never answered | Eligibility |
| 3 | Dividend size in 2035 | `9-public-case.md:11` says "**about $440 a person**"; the same file's `:57` and `:76` say $410; the spec says **$405 an adult**; the model check says $403 | $405 an adult (the energy model). "A person" is wrong, since children are covered by the child benefit, not a share. | Public |
| 4 | Clean power in 2040; the standard's payments | `4-specification.md:72`, `7-validation.md:13` and the site say 87%; `results.md` says 88%. `README.md:48` says $163B of payments; `results.md` and the ledger say $157B. | `results.md`, the current run | Public (minor) |
| 5 | Where the standard's payments go | `6-cost.md:99` says they are paid to the bill credit and net to zero; `results.md:54` calls them "a source of bill-protection money" | `DEC-2026-11-14-02`: all general-fund receipts, no pay-out | Internal |
| 6 | When the credits start | `5-delivery.md`: "from the tax year of enactment"; the spec: "from tax year 2030". These differ if R2 passes in late 2029. | Unclear; relevant to the credit-gap question in the R1 note | Timing |
| 7 | Who the bill credit reaches | Public pages and `agenda.csv` say "SNAP, SSI or energy help" and leave out FDPIR | The spec (FDPIR included, for tribal households) | Public (minor) |
| 8 | Charging money | The restored charger credit (30C, CLI-1A.01) and the Charging Gap Program's awards of up to 80% of cost (MOV-31.30) have no rule on whether one project can get both | Unaddressed | Design gap |
| 9 | Buy Clean | CLI-9.02 covers "federally funded highway projects", but the transportation dossier never mentions embodied-carbon limits | Unaddressed in transportation | Design gap |
| 10 | When R1 passes | `work/4-specification.md:27` (and immigration and democratic renewal) say "R1 by about mid-2029"; `DEC-2026-11-28-02` says early 2029 (about February) | The decision. It affects the bill credit's lead time. | Timing |
| 11 | Ledger rails, beyond the known five rows | `ledger-bills.csv` puts **CLI-3A** (the standard's payments) on R2, where the spec puts it in the clean power and climate act. It puts **CLI-7** (including premium help) on the floor act, where milestone fix B-2 moved premium help into R2 (also in `votes-bills.csv:49`). | The spec | Internal |
| 12 | Small numbers in clean power | `agenda.csv:118`: CLI-11 about $0.012T and $1.7B in FY2040, against $13.6B and $0.7B in `6-cost.md`. `agenda.csv:65`: $439 an adult, against $405. `6-cost.md:138`: "$234 billion in FY2039", against its own table's $199.9B. Retrofit credit $2.6B, against $2.5B after the rerun. `README.md`: "53 provisions" (there are 55), section 6 "not booked" (it is), and "Next: #372" (long done). `7-validation.md:31` and `6-cost.md:162`: the dividend at $0.97T before A3 (now $0.936T). `7-validation.md:77`: 66% in 2050 (now 67%). | The later or computed figure in each case | Internal |

## Part 3. Decisions that conflict with each other, or whose status record is incomplete

1. **How big the credit hold is.** `DEC-2026-11-25-03` says about $52B; memo G25 and G25.2 say about $47B.
2. **The larger carbon fee.** `DEC-2026-11-25-05` (G19 B) includes it; `DEC-2026-11-25-14` drops it; `decision-status.csv` doesn't record the change.
3. **How B3 is measured.** `DEC-2026-12-04-07` says "the FY2030-39 average"; `DEC-2026-12-08-02` changed it to every or nearly every year. The status file records only `-12-04-08` as changed.
4. **The public builder's early credit.** `DEC-2026-12-04-48` defers it until the demand-responsive model exists, but the stage 2 booking plan's batch 5 row and ledger item RF-052 say it was "booked with R07-R17". The stage 2 close memo notes this and leaves it open.
5. **The plan's 2035 clean power figure vs. the money.** You decided to plan on 70% clean power in 2035 (`DEC-2026-12-04-46`), but the booked standard payments and the results of record are on the model's 73% path. They now rest on different assumptions until the demand-responsive model reconciles them (`DEC-2026-12-04-48`).

## Part 4. Corrections to my own notes

- The R1 note said the clean power delivery timeline still started the fee in 2030. It doesn't; only the specification, README and public case do. It also gave the 2031 price as about $35; the dossier says about $36. Both are corrected in that note.
- The R1 note listed transportation's fuel-tax steps (October 2029) and per-mile charge (October 2030) as "fine". Both dates have since changed (Part 1, rows 5 and 6). Corrected in that note.
- `climate-bills-analysis.md` still carries the old carbon price start, the old clean-heat schedule and the $1.73T headline. I've left it unchanged, as the lead asked, and this list supersedes it on those points.

## What I'd suggest, for discussion

- **Decide first** (only you can):
  - Part 2 rows 1-2 (LIHEAP and the bill credit; the front-door eligibility);
  - Part 2 rows 8-9 (charging stacking; Buy Clean on highways);
  - Part 3 items 1-5 (which record stands).
- **Then one routine clean-up PR per dossier:** clean power (Part 1 rows 1-4, 7, 8, 11; Part 2 rows 3-7 and 12), transportation (Part 1 rows 5-6), secure floor (row 10) and fair financing (row 9). Plus a ledger fix (Part 2 row 11 and the five known rails), with `provisions.json` rebuilt from the corrected specification.
- **The public case** (`9-public-case.md`) and the site's clean power text need the January 2031 start, $405 an adult, the net-GHG 43% figure and an updated cost headline. Those are public-facing and should go first in the clean-up.
