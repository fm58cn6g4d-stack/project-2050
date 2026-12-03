# The lead's views, sealed (December 3, 2026)

**Fable session 1: do not open this file until your ranked findings are drafted.** Then add a section to your report, "Where I differ from the lead".

Written by the lead `session_01UQzgBuUdwPQcHRttN1FE4N` before session 1 started. These are opinions, not facts.

## What I think is going well

- **The bookkeeping discipline holds.** Every decision is a quoted `DEC-` row. Every booking moves the whole-budget CSV through one pipeline. Versions, RUN rows and CI catch most mechanical drift; #561 and #562 each caught real ones.
- **Reporting leads with the whole budget,** which keeps the general-fund margin from being mistaken for balance.
- **Review catches real errors.** The standing reviewer and Codex together found presentation bugs in #558, #561 and #562 before merge.

## What I think is going badly or is at risk

1. **The deficit path drifts with each booking.** Debt in FY2056 went from about 110-111% to 113.5% across the late-November and December bookings, against a 110% goal. No booking was large, and no rule stops their sum. I expect R07-R17 will need either new revenue or a restated goal, and I am not sure Espen has seen the cumulative drift as one number.
2. **Many dossiers, few cross-checks.** Each dossier has been reviewed alone. Nobody has checked that the dossiers don't claim the same top-end tax base, the same state money or the same workers twice. I suspect at least one real overlap exists, most likely state maintenance-of-effort requirements.
3. **The general fund is short in FY2035-39 with no booked fix.** It is parked in R07-R17.
4. **B3 fails badly:** 18.1% against a 10% goal, with no lever booked. Working households without children are the plan's weakest group.
5. **The process is heavy.** A small presentation fix took four review rounds and two relabels on #562. Frozen-PR rules and per-PR versioning cost Espen attention. Some of this is necessary, but the ratio of ceremony to substance has grown.
6. **The outcomes ledger can't be tested.** `charter/outcomes.md` has no numerical targets, so "does the plan deliver the 2050s" can't be checked.
7. **Legacy dependence.** Many figures restate legacy estimates, some from before the 2025 tax law. I have not checked how many headline numbers rest on them.

## Decisions I would reopen first, if any

- **The 110% debt goal,** or what bookings may do to it: a rule that each booking reports its debt cost and that the cumulative cost is shown to Espen.
- **None of the program decisions;** I lack the evidence to say any is wrong.
