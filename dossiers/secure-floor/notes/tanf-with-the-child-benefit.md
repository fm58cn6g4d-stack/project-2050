# TANF beside the child benefit: kept and refocused

Role: the short design memo `DEC-2026-12-02-01` asks for ("A short memo drafts the design for the next booking"): how TANF works once the child benefit (FAM-1) starts. Status: drafted for the queued bookings (December 2026). It books only what the decision row decides: the block grant at its FY2024 real level (row `RST-TANF`, `models/bookings/restorations.py`, under `DEC-2026-12-01-18`). Everything else here is a design to carry into the secure floor's specification at its next revision; nothing in it is a new decision.

## What is decided

`DEC-2026-12-02-01` (Espen, December 2: "keep TANF and refocus it as recommended (B5)"):
1. **The block grant is held at its FY2024 real level** (`DEC-2026-12-01-18`, base year `DEC-2026-12-01-15`). Not a cut.
2. **States may not count the child benefit as income** to reduce TANF help.
3. **States keep up their own spending** (maintenance of effort).
4. **The grant is pointed at what FAM-1 does not do:** short-term emergency help when income drops, work supports and case management, and child-welfare prevention.

## What the grant funds today, and what changes

- **Today.** TANF is a fixed block grant to states, $16.5 billion a year since 1996, which has lost about half its value [EV-SEC-052]; it reached 21 of every 100 poor families with children in 2023, against 68 in 1996 [EV-SEC-050] [EV-SEC-051]. States spend it, and their own matching money, on monthly cash help and on a wide range of other uses the law allows: work activities, child care, child welfare, refundable state tax credits and more (`1-problem.md`, B.3).
- **With FAM-1.** The child benefit gives every child a monthly payment with no earnings test (FAM-1.01, 1.03), through records the government already holds (FAM-1.08). So TANF no longer has to be the main source of cash for a poor family with children. What families still need, and what FAM-1 cannot give, is help that responds to a sudden drop in income, help into work and a caseworker when things go wrong.
- **The refocus, as designed:**
  - *Short-term emergency help* when a family's income drops: diversion payments, rent or utility arrears, a car repair that keeps a job. Paid fast, on the family's own account of the emergency (the design lens, `DEC-2026-11-09-13`).
  - *Work supports and case management:* job search, training and transport, and a caseworker who can connect the family to SNAP, Medicaid, child care (FAM-2) and paid leave.
  - *Child-welfare prevention:* help that keeps children safely at home, for families that child-welfare agencies would otherwise take into care.
  - Monthly cash help stays allowed. States choose the mix within these purposes; the plan publishes each state's spending by purpose rather than adding a cap (guide, don't police).

## The income-counting rule

- **The rule.** A state may not count the child benefit as income, or as a resource, when it decides whether a family qualifies for TANF help or how much it gets.
- **Where it already sits.** INC-5.01 (`4-specification.md`, decided, memo 7 part 1 B, in R1) already says the child benefit, the Climate Dividend and the plan's refundable credits "are not income" for any federal or federally funded program; TANF is federally funded, so the rule is in place by that section. This memo names TANF so the state plans say it plainly.
- **Why it matters.** Without it, a state could cut cash help dollar for dollar against the benefit, and the money FAM-1 adds would be taken back from the poorest families.

## Maintenance of effort

- **Today's rule.** Each state must spend its own money on TANF purposes, at least 80% of what it spent on the old programs in FY1994, or 75% if it meets the work participation rates (42 U.S.C. 609(a)(7)).
- **The rule kept.** States keep that level. The child benefit must not become a reason for a state to pull its own money out: the federal grant is restored to its FY2024 real level on the condition that state effort holds.
- **Not changed here.** The FY1994 base is not re-set or indexed, and no new reporting is added; the existing maintenance-of-effort reporting is enough to check it.

## How it overlaps with FAM-1, and how it doesn't

| | FAM-1, the child benefit | TANF, refocused |
| --- | --- | --- |
| Who | Every child under 18, through the parent the child lives with (FAM-1.05) | Low-income families with children in each state, on state rules |
| What | A fixed monthly payment, indexed to prices | Help sized to a need: an emergency, a route into work, a family in crisis |
| How | Treasury, from records, no claim (FAM-1.07, 1.08) | State agencies and caseworkers |
| Overlap | Both put money in the hands of poor families with children | TANF's monthly cash help, where a state keeps it, adds to the benefit; it is not reduced by it (the income rule) |

The two are not doubled on the budget: FAM-1 is booked on its own row, and TANF's row is only the restoration above CBO's baseline, which already carries the fixed grant.

## What is booked

- **`RST-TANF`**: the gap between TANF's FY2024 budget authority in real terms ($17.66 billion in FY2026 dollars) and CBO's February 2026 baseline, which holds the grant flat in dollars: **$2.5 billion in FY2030, $43.6 billion over FY2030-39 and $7.0 billion in FY2040** (`models/bookings/restorations.py`). It is on the general fund, as mandatory spending on TANF's account (075-1552).
- **Nothing else is booked.** The income rule and maintenance of effort cost the federal budget nothing; the refocus moves money within the grant.
- **Not in the household tests.** The restoration is listed, not distributed, in D3 (no TANF key yet; `models/bookings/household_reconciliation.py`).

## Left for the secure floor's next revision

- Whether to write the refocused purposes into TANF's statute or leave them to state plans with published spending by purpose.
- Whether the work participation rates, which push states toward paperwork rather than help, should give way to an outcome measure. *Since decided:* option C, a yearly state scorecard with no sanction mandate (`DEC-2026-12-04-51`, `DEC-2026-12-05-02`), written as INC-6 in `4-specification.md`, part F.
