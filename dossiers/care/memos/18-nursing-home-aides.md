# Memo 18: How many nursing-home aides the staffing standard needs

Role: decision memo for Espen, the care dossier's sizing of nursing-home aides under the staffing standard (HLT-11), asked for by `DEC-2026-12-04-39` ("the care dossier sizes nursing-home aides (HLT-11)") after the delivery-capacity findings found the standard "not sized for aides" (`dossiers/foundations/delivery-capacity/findings.md`, part 3). Status: **options for Espen, not decided; books nothing (`DEC-2026-12-04-27`).** It changes no part of the decided standard (memo 16 C, `DEC-2026-11-11-04`); it sets the planning number the delivery model and the workforce plan use. Sources are named in plain text; bracketed tags point to `../evidence.json`. Where a point rests on judgment or a gap in the register, it says so.

## The question

- **The standard as decided.** A registered nurse around the clock and 0.55 registered-nurse hours per resident day from January 2031 (HLT-11.01); 3.48 total nurse hours from January 2035, with licensed practical nurse hours counting and no separate aide minimum (HLT-11.02).
- **Where homes stand.** In May 2024, 59% of 14,413 homes met the 3.48 total and 30% met the 2024 rule's 2.45 aide minimum (HHS's planning office, ASPE, 2024) [EV-CAR-604]. About 1.2 million people lived in nursing homes (KFF, 2025) [EV-CAR-438].
- **Who fills the hours.** Homes below the total fill the gap mostly with aides, the cheapest staff; state minimums that counted all hours alike shifted the mix toward aides (Chen and Grabowski, 2015) [EV-CAR-607]. CMS costed the 2024 rule on the same assumption: "we assumed that they would hire NAs to fulfill any remaining hours" (CMS final rule, 2024, regulatory impact analysis) [SRC-3124].
- **The workforce.** About 1.51 million nursing assistant jobs in 2025, projected to grow 2.6% by 2035, with about 196,000 openings a year (Bureau of Labor Statistics, 2026) [EV-CAR-609]. Immigrants are 25% of nursing-facility direct care workers (KFF, 2024) [EV-CAR-614].

## How the number is built

- CMS put the 3.48 total, after the registered nurses hired for round-the-clock coverage, at about $1.36 billion a year, filled with aides (CMS final rule, 2024, regulatory impact analysis) [SRC-3124]. At the aide wage in CMS's own worked example ($21 an hour) and about 2,080 hours a year, that is about **31,000 full-time aides** (project arithmetic; CMS used each facility's own wage, so this is approximate).
- **The plan's order differs from the rule's, and that lowers the number.** CMS added the 0.55 registered-nurse minimum after filling the 3.48 total with aides; under the plan the 0.55 minimum comes first, in January 2031 (HLT-11.01), four years before the 3.48 total (HLT-11.02). Registered-nurse hours count toward the 3.48 total, so in a home below both standards the nurses hired for the 0.55 minimum fill part of the gap CMS gave to aides (CMS final rule, 2024, regulatory impact analysis, sections c, which subtract the round-the-clock nurses but not the 0.55 ones) [SRC-3124]. How many hours that is turns on how many homes are below both: half of homes were below the 0.55 minimum and 41% below the 3.48 total in May 2024 (ASPE, 2024) [EV-CAR-604]. CMS put the registered nurses the rule needs, round-the-clock and 0.55 together, at about 16,000 [EV-CAR-601]. The round-the-clock ones are already netted: CMS costed that requirement at $349 million a year at $44 an hour, about 3,800 full-time nurses [SRC-3124]. So the 0.55 minimum's share is about 12,000, which caps how far the aide figure can fall: HLT-11's aide need is the 31,000 less up to about 12,000 (project arithmetic from the saved text; the rule's image tables give the exact split).
- What moves it: more residents by 2035 (the BLS baseline already counts the jobs that follow them); the shortage-area exemptions (HLT-11.03; CMS found 22% of facilities met the workforce test for the total, though not all would qualify) [SRC-3124]; homes that hire licensed nurses instead; and part-time work, which makes the headcount larger than the full-time figure.
- Evidence gap: CMS's national counts of aides and nurses to be hired, by requirement, are in the rule's tables 20, 21, 25 and 26, which are images in the saved text; the register needs them as an entry (evidence still needed). With them the range below narrows.

## The options for the planning number

**A. About 23,000 full-time aides by January 2035 (range 19,000-31,000) (recommended).**
- *Basis:* CMS's costing of the 3.48 total (about 31,000 aides), less the hours the earlier 0.55 registered-nurse minimum supplies in homes below both standards, taken as about two-thirds of the 0.55 minimum's roughly 12,000 nurse hires (judgment; most homes short of nurses are short overall). The low end assumes every 0.55 hire lands in such a home; the high end, none does. Exemptions (HLT-11.03) pull it down and part-time headcount up.
- *Against the workforce:* about 1.5% of today's nursing assistants, phased over 2031-34 as homes prepare. The delivery model's ceiling for nursing assistants is 1.5 points a year above trend (`models/tools/delivery/parameters.csv`); this needs well under half a point a year. On time, but it draws on the same pool as home care, which is short in 2036-37 (`findings.md`, part 3).
- *Cost:* none added. The aides' pay is inside HLT-11's priced line (memo 16 C: about $1-2 billion a year in 2031-34 and $5-7 billion from 2035, from CMS's $4.30 billion a year [EV-CAR-601]). No quick estimate is needed because no money moves.
- *Burden:* none new; compliance is read from the payroll data homes already submit (HLT-11.05).

**B. About 31,000 (CMS's figure as it stands).**
- *Basis:* the rule's own aide-filled gap, without netting the earlier registered-nurse hours.
- *Risk:* it overstates the plan's need, because it counts as aide hours the nurse hours the plan already requires from 2031 (Codex review of #606, checked against the rule's text). Homes do lean on aides when all hours count [EV-CAR-607], which is why A keeps 31,000 as its top.
- *Cost and burden:* as A.

**C. About 60,000 (sized as if the 2024 rule's 2.45 aide minimum applied).**
- *Basis:* CMS's 2024 rule needed more aides than the total alone in the 30% of homes below 2.45 [EV-CAR-604]; the plan chose not to set that minimum, because aide hours show no significant effect on quality in the strongest study (Lin, 2014) [EV-CAR-608]. The figure is a rough doubling (judgment); CMS's split between the two minimums is in the image tables (evidence still needed).
- *Use:* a stress case for the workforce plan, not the plan's own need.
- *Cost:* the aide minimum is not in the plan, so none; adopting it would be a change to memo 16 C.

## Consequences at a glance

| | **A. About 23,000** | B. About 31,000 | C. About 60,000 |
| --- | --- | --- | --- |
| Basis | CMS's method, less the earlier 0.55 nurse hours | CMS's figure as it stands | As if the 2.45 aide minimum applied |
| Share of today's nursing assistants | About 1.5% | About 2% | About 4% |
| Inside the model's growth ceiling | Yes | Yes | Yes |
| Added cost | None (inside HLT-11's line) | None | None in the plan |

## Recommendation: A, about 23,000 full-time aides by January 2035

- **It uses the standard's own costing, in the plan's order.** It takes CMS's assumption about who fills the hours, and nets the registered-nurse hours the plan requires four years earlier.
- **It fits the workforce,** but adds to the pool home care draws on in 2035-37, so the free care-workforce training money from FY2029 (`DEC-2026-12-04-39`) should count nursing assistants as well as home care aides.
- **It changes nothing in law or cost.** The delivery model takes the number as HLT-11's aide need from 2031, ramping to full in 2035 (a model step for its owner; nothing here edits it).

**What would change this:** CMS's image tables showing how the 16,000 nurses split between the two nurse rules, and how many aides each requirement needs; or exemptions taken up far more widely than the workforce test suggests.

## Questions for you

1. A (recommended), B or C as the planning number?
