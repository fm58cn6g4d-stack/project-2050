# Memo 7: The evaluation set-aside, a share or a fixed amount

Role: decision memo for Espen from the L3 close-out (stage I step I-5), on the L2 milestone review's finding A-2 (`../review-milestone.md`). Status: **decided: B** (`DEC-2026-12-17-01`, Espen, December 17: "Yes to all three"); EDU-10.03 is booked as B by the December 17 bookings PR (about −0.02 point of FY2056 debt, the model's run). Sources are named in plain text; bracketed tags point to the evidence register (`../evidence.json`).

**This memo decides how much the plan sets aside to evaluate its own education money** (EDU-10.03, part of memo 6 C, `DEC-2026-12-14-07`).

## Where it stands

- **What Espen chose:** memo 6 C includes "an independent, pre-registered evaluation of every major row of this dossier ... paid from 0.5% of each row" (`6-research-data-ai.md`). The reason is the legacy session's warning: the money arrives a decade before slower results can be measured, so only evaluation designed in advance can answer a "$2 trillion later, scores are flat" headline [EV-EDU-313].
- **As booked** (#710, `../6-cost.md` part 8): 0.5% of six rows (Title I, IDEA, meals, the staff supplement, Pell's increase and the community-college match). For Title I and the supplement it is taken out of the national amount, at no added cost. For the other four it is **added on top**, because their amounts are set in law per child, per meal or per student, and taking 0.5% out would cut a promise Espen decided. The added part is about $0.45B in FY2030, $0.85B in FY2040 and $1.4B in FY2056; with the part taken from Title I and the supplement, the whole set-aside is about $1.1B in FY2040 (project arithmetic from `models/bookings/education_booking.py`).
- **The review's point (A-2):** what an evaluation costs depends on how many studies are run and how large they are, not on how big the programs are. A share of growing rows buys more each year than the evaluations need. The review suggested a fixed amount, for example $250-300 million a year, indexed.

## The options

**A. Keep 0.5% of each row, as booked.**
- *Cost:* as booked; nothing changes.
- *For:* the money grows with the programs and needs no new number in law.
- *Against:* about $1.1B a year by FY2040 and rising with GDP, more than the studies need (judgment); and Title I and the staff supplement give up 0.5% to pay for it.

**B. A fixed amount: $300 million a year from FY2031, grown with GDP, added on top of every row (recommended).**
- No row gives up anything: Title I and the supplement keep their full amounts too. IES runs the same pre-registered evaluation of each of the six rows, with designs published before the money flows and results published whatever they show.
- *Cost:* about $0.42B in FY2040 and $0.74B in FY2056, against $0.85B and $1.43B added now: a saving of about 0.0008% of GDP a year.
- **Cost to the goals** (quick estimate, not a model run): 0.0008% of GDP saving every year from FY2031 (about $0B that year). About −0.0 points of FY2056 debt (99.1% → about 99.0%); gap to under 100%: about -1.0 points. FY2040 debt about −0.0 points. Household tests: not estimated here. (Unrounded, about −0.02 point of FY2056 debt on the rule of thumb, 2.7 points per 0.1% of GDP a year, `../6-cost.md` part 3.)
- *For:* enough for a randomized or strong quasi-experimental study of each row every year, with room to replicate (judgment; no outside costing of an evaluation program is in the register); simpler, since no program's formula is touched.
- *Against:* a fixed number has to be reset by law if the evaluation agenda grows; growing it with GDP covers ordinary cost growth.

**C. 0.5% taken out of every row, as memo 6's text read.**
- *Cost:* no added money: the added part goes away, about 0.0015% of GDP a year, about −0.04 point of FY2056 debt (rule of thumb).
- *Against:* IDEA's stated share, the per-meal rates, Pell's award and the match per student would each be 0.5% lower than the law promises; that undoes part of what Espen decided in memos 1 and 3 and point 1 (review L-3).

## Recommendation

**B.** It keeps memo 6's aim, an independent evaluation of every major row designed before the money flows, at about a third of the booked cost by FY2056, and it takes nothing from any promise. The saving is small (under 0.05 point), so this is not a money question. It is on the Commitments shelf only because it changes the 0.5% Espen decided in memo 6 C.

**What would change this:** IES finding, once its staff floors are met (EDU-10.04), that the six evaluations cannot be done well for $300 million; then the amount rises by law, not by a share.
