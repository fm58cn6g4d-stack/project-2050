# Outside review: the FY2040 take-home test and the Medicaid transition cliff (Gemini, November 29–30, 2026)

Role: an independent, read-only review that Espen ran with Gemini against main, supplied to the lead on November 30. Status: **evidence, not adopted.** Nothing here changes a booked figure or a decision. Each finding has to be checked against the repository before it's used (`DEC-2026-11-13-15`).

The main report is [`handoff-report-take-home-2026-11-30.md`](handoff-report-take-home-2026-11-30.md). Its scripts and outputs sit alongside it. The interactive explorer it built (`take-home-explorer.html`, 3.2 MB) is not committed; `build_take_home_explorer.py` rebuilds it.

Where each finding goes on the board:
- **VAT scaling in `fiscal_revision.TakeHome`** (said to scale by GDP growth, 1.70×, rather than income growth, 1.41×): verify, and fix it if it's a defect (R05/R06). **Checked December 1, 2026: not a defect.** 1.70× is GDP from 2026 and 1.41× is GDP per household from 2029; on one base year they agree, and the 1.41/1.70 rescaling would cut the VAT by about 17%. Two smaller count errors were real and are fixed: the test now reads 55.2% of workers ahead, not 54.6% ([`../take-home-views.md`](../take-home-views.md) part 1).
- **Q1–Q4 and pass-through reporting:** report Q1–Q4 alongside all workers. Add companion views with employer-premium pass-through and the non-health transfers (R05/R06). **Done December 1, 2026** ([`../take-home-views.md`](../take-home-views.md) parts 2-3): Q1–Q4 is 67.9% ahead on the booked test and 80.2% with the plan's employer side. The review's 50% pass-through view counts the employer premiums that become pay but not the employer contribution that replaces about nine-tenths of them, so its 90.5% overstates; the plan's own rows give 80.2% (77.8% if employers pass only half of their savings).
- **The 200–250% FPL Medicaid/CHIP cliff** (78.6% to 27.8% of Medicaid workers ahead): price a 200% FPL floor with the ramp to 300% (about $23.7B in FY2040 with copays left alone) as an option in the R07–R17 decision batch. It's not adopted.
- **Public-case framing** (H8): don't rely only on quintile averages.
