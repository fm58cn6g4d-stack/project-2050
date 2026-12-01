# Memo 8: The child benefit's first tax year: the months before passage

Role: decision memo for Espen. It covers the one open choice in the child benefit's 2029 start, which FAM-1.01 and FAM-1.07 leave unspecified ("pre-passage months and the first-year cash/reconciliation path must be specified and priced separately"). Status: **decided December 1, 2026: A** (`DEC-2026-12-01-01`), **booked in the R22 tier-3 booking** as the general-fund row FAM-1E ($201.4B in FY2029, $13.5B in FY2030). The figures below are as drafted. Benefit design, eligibility, amounts and the passage-effective start (`DEC-2026-11-28-03`) are decided and unchanged. The component costs are in [the crosswalk](../../foundations/fair-financing/notes/fy2029-child-crosswalk.md).

**Decision line.** Recommended: **A**. The new monthly benefit starts in the month R1 passes. Families keep the old credit for the months before passage, prorated, on their 2029 return. For February 2029 passage this adds about **$201B of primary spending in FY2029 and $14B in FY2030**. With interest, the overall federal deficit rises by $205B and $22B, to $2,385.8B and $2,050.2B, and FY2056 debt rises from 110.8% to 111.5% of GDP. Evidence: project arithmetic on the household model and the booked envelope; the 2021 advance-payment record.

## The question

R1 is targeted for February 2029. The new benefit starts that month, but tax year 2029 began on January 1. What do families get for January, and how is the old credit settled when they file in 2030?

## The options

All three keep the decided benefit and its start, and pay monthly from the passage month. "Deficit" means the overall federal deficit, interest included, on top of the booked plan ($2,180.5B in FY2029, $2,028.5B in FY2030, 110.8% debt in FY2056). None is financed by a tax change.

| | **A. Prorate (recommended)** | **B. Whole year** | **C. Keep the old credit too** |
| --- | --- | --- | --- |
| January 2029 | Old credit, 1/12 of the year, on the 2029 return | New benefit, paid as a catch-up with the first payment; January births get the newborn month | Old credit, full year |
| Old credit for 2029 | 11/12 replaced at filing in 2030 | All of it replaced | None replaced: families get the full old credit plus the new monthly payments |
| FY2029 deficit | 2,385.8 (+205.3) | 2,410.8 (+230.3) | 2,385.8 (+205.3) |
| FY2030 deficit | 2,050.2 (+21.7) | 2,040.0 (+11.5) | 2,174.0 (+145.5) |
| FY2056 debt, % of GDP | 111.50 | 111.55 | 111.87 |
| Two-year primary cost | 214.9 | 228.4 | 336.3 |
| What families see | Monthly payments from the passage month (the first run may pay a catch-up); a 2029 return like today's, with the credit scaled to one month | The same, plus about $330–400 a child for January in the first payment | The 2029 return pays the old credit as if nothing had changed, on top of 11 monthly payments |
| Administration | One proration on the 2029 return, by months, as the premium tax credit is already computed month by month | A catch-up run and the January newborn months to verify | Simplest return, no proration |

The deficit increases include interest; the primary-cost row does not. The table holds for February. Later passage scales A's January line to every pre-passage month: April passage prorates three months.

## Consequences

- **A** follows the decision as written: passage-effective, no backdating. It treats a family the same whether its child was born before or after passage, except for the month count. Its one complexity is the proration on the 2029 return. The safe harbor (FAM-1.06) still protects families below 200% of poverty from repaying good-faith advances.
- **B** costs about $13.5B more over the two years ($24.5B more in FY2029, $11.0B less in FY2030). It reads as a full-year 2029 benefit, which may be simpler to explain. But it is retroactive: the decision makes the benefit start on passage, and `fy2029-implementation.md` warns against presuming January retroactivity. Choosing B extends the decided start, so it needs Espen's word, not an accounting choice.
- **A gap (not offered):** paying neither the old credit nor the new benefit for the months before passage would cost less. But it would take away part of the credit families already have under the 2029 law, for months the decision does not cover. It cuts an existing benefit rather than choosing how the new one starts, so it is outside this choice.
- **C** costs about **$121B more** than A, almost all in FY2030. It pays two benefits for the same eleven months, which no design document proposes. It is listed only because it needs no proration. Not recommended.

## What this memo does not change

- **The $1.85T planning envelope stays.** The crosswalk shows a **$35.2B a year residual** (reach beyond the survey, the child's own ID, under-coverage) as a named planning allowance, not a saving.
- **Payment operations.** The first payment run, catch-up months and Treasury's schedule move cash between months, not entitlements.
- **The refundable/nonrefundable split** of the displaced credit is reported beside the net figures, not substituted for them.

## Recommendation: A

A matches the decided start without making the benefit retroactive. It costs the least that does not leave a gap or a double benefit, and the IRS can administer it. B is a reasonable choice if Espen wants a full-year 2029 story for families, at about $13.5B more.

## If you decide

The next R22 PR books FAM-1's 2029 cash on the chosen option, the same way #529 booked the health relief. That means `fiscal-fy2029.csv`, FAM-1's FY2030 carryover in both fiscal engines, the household snapshot and the whole-budget report. It is tier 3 and needs your label. A `DEC-` entry records the answer with your words.
