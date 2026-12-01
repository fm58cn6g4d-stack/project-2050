# Memo G32: Raising existing programs in the FY2029 appropriation

Role: decision memo for Espen (R22 step 4). It covers which existing programs, if any, the incoming government raises in the full-year FY2029 appropriation that replaces the CR in early 2029. Status: **decided December 1, 2026: D, as a placeholder** (`DEC-2026-12-01-04`): "g32 D as a placeholder but we'll revisit the FY2029 appropriations once we're able to use the R24 engine". **Booked in the R22 tier-3 booking** as the general-fund row APP-29 ($5.6B in FY2029; $9.9B, $2.2B and $0.6B in FY2030-32). The figures below are as drafted. Figures and the account list come from [the FY2029 appropriations note](../notes/fy2029-appropriations.md) (`models/bookings/fy2029_appropriations.py`), on the booked plan with HLT-1E (#529). These are project figures on exploratory models, not official scores. Nominal $B; "debt" means debt held by the public.

**Decision line.** Recommended: **C**, for FY2029 only. Raise benefit delivery and administration (SSA, IRS taxpayer services, CMS, state unemployment offices) by 15%, and housing assistance and health access by 10%. That is **$14.4B of added funding**. It adds $5.3B to the overall deficit in FY2029 and $8.4B in FY2030, interest included, and moves FY2056 debt from 110.83% to 110.88% of GDP. From FY2030, whether to keep the increases is decided with the FY2030 budget, inside the flagships that take over these programs. Evidence: CBO's February 2026 account-level baseline and project arithmetic.

## The question

Fall 2028's CR keeps agencies running at last year's rate into early 2029. The new government then passes a full-year FY2029 bill. CBO's baseline already assumes a full-year bill at its projected level, so passing one at that level costs nothing extra. The choice is how much to add **above** it, and where, in the months before the plan's own programs start in FY2030. The plan prioritizes delivering benefits, housing and health access first (`fy2029-implementation.md`).

## The options

"Deficit" is the overall federal deficit, interest included, on top of the booked plan. The booked plan already runs a deficit above $2T in both years; no option creates a surplus. The central case enacts the bill in April 2029. Each increase lasts one year.

| | **A. No increases** | **B. Delivery first** | **C. Delivery, housing, health (recommended)** | **D. C, plus families** |
| --- | --- | --- | --- | --- |
| What rises | Nothing: the CR becomes a full-year bill at CBO's baseline | Benefit delivery and administration +15% (SSA, IRS taxpayer services and systems, CMS, state unemployment offices, USDA nutrition administration; base $32.6B) | B, plus housing assistance +10% (vouchers, project-based rental assistance, public housing, homeless grants, elderly and disability housing, rural rental assistance; base $73.5B) and health access +10% (health centers, maternal and child health, the Indian Health Service, SAMHSA; base $21.8B) | C, plus WIC, LIHEAP, the child care block grant and Head Start +10% (base $38.3B) |
| Added FY2029 funding | 0 | 4.9 | 14.4 | 18.3 |
| FY2029 deficit (booked 2,180.5) | 2,180.5 | 2,182.5 | 2,185.8 | 2,186.2 |
| FY2030 deficit (booked 2,028.5) | 2,028.5 | 2,031.4 | 2,036.9 | 2,038.8 |
| FY2040 / FY2056 deficit (booked 2,226.4 / 3,504.1) | as booked | 2,226.7 / 3,504.7 | 2,227.3 / 3,505.8 | 2,227.5 / 3,506.2 |
| Debt FY2029 / FY2030, % of GDP (booked 107.60 / 108.99) | as booked | 107.60 / 109.00 | 107.61 / 109.02 | 107.61 / 109.03 |
| Debt FY2040 / FY2056 (booked 115.05 / 110.83) | as booked | 115.06 / 110.85 | 115.09 / 110.88 | 115.10 / 110.89 |
| If kept every year to FY2038 (FY2056 debt) | | 110.98 | 111.25 | 111.35 |

A February bill moves a little more of the cash into FY2029 (C: $6.9B instead of $5.2B); the totals are the same.

## Consequences

- **A** costs nothing and keeps every program at CBO's projected level. People see the plan's new benefits (the child benefit and premium credits on passage) arrive through the same SSA, IRS and CMS offices, with no added staff to carry the load until the capacity surge's hiring lands.
- **B** is the cheapest way to make the passage-effective relief work in practice: more people answering phones and processing claims in the offices that deliver it. About $5B. It sits beside the capacity surge (CAP-7S, already funded and partly booked in FY2029), which builds systems and does one-time hiring. B pays for day-to-day operations. Before booking, each agency's hires are checked so none is counted twice.
- **C** adds a year of more housing help and health access before the housing and care flagships begin in FY2030: about 10% more on vouchers, rental assistance, public housing, homeless grants, health centers, the Indian Health Service and mental health and addiction services. In FY2030 the flagships take these programs over, so the FY2029 increase doesn't double count them. Keeping it after FY2029 is a choice to make inside the flagships' rows, not on top of them.
- **D** adds families' nutrition (WIC), heating help (LIHEAP), child care and Head Start. Only the child care block grant overlaps a flagship from FY2030 (care parts B-D, FAM-2), so the same rule applies to it. Head Start keeps its own grant by appropriation (FAM-2.07; `dossiers/care/6bcd-cost.md` books it nowhere), so, like WIC and LIHEAP, continuing its increase would be a new commitment. (Corrected after Codex's note on #536; no figure changes.)

## What this memo does not decide

- **The percentages are sizing choices**, not measured needs. A program-by-program case (staff, waiting lists, unserved households) comes with the FY2030 budget, through R24's account engine. Choosing C means "about this much, in these places", not each account's final number.
- **Defense** stays at CBO's February 2026 path, as decided (G10.2 B, `DEC-2026-11-24-02`).
- **No tax pays for it.** No rate is retuned.

## Recommendation: C, one year

C reaches the three priorities the plan set for the first year for about $14B, which is about 1.5% of FY2029's nondefense appropriations. Its effect on long-run debt is a few hundredths of a point. B is the minimum if you want to hold the line on new spending. D is reasonable if you want families' programs in the first-year story too, at about $4B more.

**The choice is Espen's.**

## If you decide

The next R22 PR books the chosen increase on the general fund as FY2029 budget authority with its spend-out into FY2029–31: `fiscal-fy2029.csv`, `fiscal-years.csv`, both fiscal engines and the whole-budget report. It nets CAP-7S's hires and any memo 8 delivery lines first. It is tier 3 and needs your label. A `DEC-` entry records the answer with your words.
