# Outside review: the FY2040 take-home test and the Medicaid transition cliff (Gemini, November 29–30, 2026)

Role: an independent, read-only review that Espen ran with Gemini against main, supplied to the lead on November 30. Status: **evidence, not adopted.** Nothing here changes a booked figure or a decision. Each finding has to be checked against the repository before it's used (`DEC-2026-11-13-15`).

The main report is [`handoff-report-take-home-2026-11-30.md`](handoff-report-take-home-2026-11-30.md). Its scripts and outputs sit alongside it. The interactive explorer it built (`take-home-explorer.html`, 3.2 MB) is not committed; `build_take_home_explorer.py` rebuilds it.

Where each finding goes on the board:
- **VAT scaling in `fiscal_revision.TakeHome`** (said to scale by GDP growth, 1.70×, rather than income growth, 1.41×): verify, and fix it if it's a defect (R05/R06).
- **Q1–Q4 and pass-through reporting:** report Q1–Q4 alongside all workers. Add companion views with employer-premium pass-through and the non-health transfers (R05/R06).
- **The 200–250% FPL Medicaid/CHIP cliff** (78.6% to 27.8% of workers ahead): price a 200% FPL floor with the ramp to 300% (about $23.7B in FY2040 with copays left alone) as an option in the R07–R17 decision batch. It's not adopted.
- **Public-case framing** (H8): don't rely only on quintile averages.
