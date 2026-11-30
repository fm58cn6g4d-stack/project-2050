# Outside-Review Report: FY2040 Worker Take-Home Test & Medicaid Transition Cliff

**Prepared for:** Espen Swanson & Project 2050 Lead Session (Claude)  
**Date:** November 30, 2026  
**Scope & Provenance:** Read-only analysis against `project-2050` main (committed CPS extract of 72,979 tax units / 48,388 worker units; `models/bookings/fiscal_revision.py`, `models/bookings/health_cost_review.py`, `models/tools/household/`). No files in `project-2050/` were modified; all scripts and outputs reside in `Gemini/`.

---

## 1. Executive Summary

We stress-tested the **54.6%** FY2040 worker take-home result (`dossiers/foundations/fair-financing/2-settlement.md`, Part 9) against the original **85–90%** target (`DEC-2026-11-15-02`) and built a standalone interactive microdata explorer (`take-home-explorer.html`) to isolate what drives the drop and who is affected.

Four core findings emerged:
1. **The health contribution hike (`R`: 2.25% → 3.80%) is the single largest driver**, dropping workers ahead by **19.7 points** (88.7% → 69.0%) before the VAT or top-end taxes enter.
2. **Q5 and 0% employer-premium pass-through pull down the headline rate:** Excluding Q5 (where only 16.7% pass), **Q1–Q4 combined** is **67.2%** under strict booked assumptions (**70.0%** with the known `1.70×` vs `1.41×` VAT scaling bias fixed), and reaches **90.5%** with 50% after-tax employer-premium pass-through (**91.8%** when also including the net `FAM-1` child benefit above current CTC).
3. **Uninsured (71.1%) and Medicaid (63.6%) workers are unaffected by employer pass-through:** Because they pay $0 in premiums today and have low baseline out-of-pocket spending, wage pass-through does not offset new contributions.
4. **The 200–250% FPL Medicaid cliff (`78.6% → 27.8%`) is caused by the contribution ramp, not copays:** `health_cost_review.visible()` already sets copays to `$0` for `kind == "medicaid"` at all incomes. The sharp drop occurs because working families with children on Medicaid/CHIP cross the `138%–250% FPL` contribution ramp (`R = 3.80%`) against a near-$0 current-law baseline.

---

## 2. Decomposition of the 54.6% Result (FY2040, 2026$)

### 2.1 Waterfall from Original Target to Booked Settlement

| Scenario | All Workers Ahead | Below 200% FPL |
| --- | ---: | ---: |
| 1. Original baseline (`R = 2.25%`, no VAT, no top-end) | 88.7% | 100.0% |
| 2. Base settlement without G24 B (`R = 3.80%`, no VAT, no top-end) | 69.0% | 99.5% |
| 3. G24 B without G30 limit (`R = 3.80%`, `VAT = 2.88%`, `$313B` top-end) | 56.0% | 95.4% |
| 4. **Booked G24 B + G30** (`$60K/$120K` rebate phase-out) | **54.6%** | **95.4%** |
| 5. Booked + fix VAT scaling bias (`1.41×` income vs `1.70×` GDP) | 57.0% | 97.0% |

### 2.2 Q1–Q4 Combined vs. All Workers (Sensitivity to Pass-Through & Child Benefit)

| Scenario | All Workers | **Q1–Q4 Combined** | Uninsured | Medicaid |
| --- | ---: | ---: | ---: | ---: |
| Booked (0% pass-through, no child benefit) | 54.6% | **67.2%** | 66.8% | 60.2% |
| + Fix VAT scaling bias | 57.0% | **70.0%** | 71.1% | 63.6% |
| + 50% employer-premium pass-through (after-tax, KFF 2026) | 79.4% | **90.5%** | 71.1% | 63.6% |
| + Net `FAM-1` child benefit above current CTC | 80.5% | **91.8%** | 72.0% | 71.8% |

*Note:* Under strict booked assumptions (0% pass-through), **Q4** is **48.7% ahead** (despite an average saving of `-$1,252/yr` in 2040$) and **employer-insured workers** (`job`, 66.5% of workers) are **46.8% ahead**.

---

## 3. Uninsured & Medicaid Workers by FPL Band

Under the booked plan with VAT scaling bias fixed (`R = 3.80%`, `VAT = 2.88%`, G30 `$60K/$120K` limit, 2026$):

| FPL Band | Uninsured: Share / % Ahead | Medicaid: Share / % Ahead | Medicaid (+ Child Benefit) |
| --- | --- | --- | --- |
| `<138% FPL` (exempt) | 18.8% / **100.0%** | 39.5% / **96.1%** | 96.3% |
| `138–200% FPL` | 14.3% / **99.9%** | 20.2% / **78.6%** | 84.4% |
| `200–250% FPL` | 11.3% / **97.9%** | 10.8% / **27.8%** | 53.9% |
| `250–400% FPL` | 24.9% / **73.6%** | 18.0% / **23.9%** | 41.7% |
| `400% FPL–$100K/$200K` | 17.8% / **34.3%** | 8.1% / **25.6%** | 34.5% |
| `>$100K/$200K` (surtax) | 13.0% / **19.7%** | 3.4% / **12.5%** | 18.5% |
| **Total** | **100.0% / 71.1%** | **100.0% / 63.6%** | **71.8%** |

- **Uninsured losses** are concentrated above **400% FPL**, where higher-income uninsured units pay `$0` in premiums and low out-of-pocket costs today.
- **Medicaid losses** hit a cliff right at **200–250% FPL** (`78.6% → 27.8%`), reflecting working households with children on CHIP/Medicaid (often extending to 200–300%+ FPL) who begin paying the full `3.80%` contribution by `250% FPL`.

---

## 4. Simulated Options for the Medicaid Transition Cliff

Evaluated on the same CPS microdata and `health_cost_review` cost engine (FY2040 nominal $B, VAT scaling bias fixed):

| Option | FY2040 Cost ($B) | Medicaid: All | Medicaid: 200–250% | Medicaid: 250–400% | Uninsured | Q1–Q4 | All Workers |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Baseline** (ramp 138–250%, copays ≥200%) | — | **63.6%** | **27.8%** | 23.9% | 71.1% | 70.0% | 57.0% |
| **A. S. 1506 copay line** (copays ≥250% FPL) | $11.6B | **63.6%** | **27.8%** | 23.9% | 71.3% | 70.4% | 57.4% |
| **B. No copays** (D4 B: $0 for everyone) | $160.5B | **63.6%** | **27.8%** | 23.9% | **80.4%** | **78.8%** | 64.7% |
| **C. Widen ramp** (138–300% FPL) | **$6.3B** | **66.2%** | **35.1%** | 24.4% | 71.7% | 70.9% | 57.8% |
| **D. Combined** (ramp 138–300% + copays ≥250%) | $17.9B | **66.2%** | **35.1%** | 24.4% | 71.7% | 71.1% | 57.9% |
| **E. 200% floor + ramp to 300%** (copays ≥250%) | **$35.3B** | **73.6%** | **79.8%** | 25.5% | 72.3% | 72.3% | 58.9% |

*Key insight:* Moving the contribution exemption floor from **138% to 200% FPL** (Option E) is what eliminates the 200–250% Medicaid cliff (`27.8% → 79.8%`). Keeping copays at 200% FPL would reduce Option E's FY2040 cost from `$35.3B` to **`~$23.7B`**.

---

## 5. Next-Step Options for the Lead Session

1. **Refine `TakeHome` Reporting & Metric Scope (`R05` / `R06`):**
   - Report **Q1–Q4 combined** alongside the all-worker metric so top-quintile tax increases do not obscure middle- and lower-income outcomes.
   - Fix the `1.70×` GDP vs `1.41×` income VAT scaling bias in `fiscal_revision.TakeHome.run()`.
   - Show a companion cash-flow view alongside the health-only test that models **employer-premium wage pass-through** (e.g., 50% sensitivity) and **non-health cash transfers** (`FAM-1` child benefit, clean-power dividend).
2. **Evaluate a 200% FPL Contribution Floor (`lo = 2.00, hi = 3.00`) under `R07` / `R10`:**
   - If Espen wants to protect CHIP/Medicaid transition families in the 200–250% FPL band, price `lo = 2.00, hi = 3.00` (~$23.7B in FY2040 without changing copays) against the strategic alternatives in `R07` (and check whether any offset is needed under the `110%` debt goal).
3. **Align Stage H Public-Case Framing (`H8` / `9-public-case.md`):**
   - Avoid relying solely on `D3` quintile averages when communicating with employer-insured (Q3/Q4) and 200–400% FPL Medicaid/uninsured workers; explain clearly how coverage value, elimination of medical-debt/churn risk, and employer-premium savings interact with paycheck deductions.

---

## 6. Reference Artifacts in `Gemini/`

- `take-home-explorer.html` (`build_take_home_explorer.py`) — Standalone offline HTML/JS microdata explorer.
- `take-home-diagnostic.md` (`take_home_diagnostic.py`) — Waterfall and quintile/FPL/insurance breakdown.
- `uninsured-medicaid-breakdown.md` (`uninsured_medicaid_breakdown.py`) — FPL breakdown for uninsured and Medicaid workers.
- `medicaid-cliff-options.md` (`medicaid_cliff_options.py`) — Simulation of Options A–E with FY2040 costs.
- `session-notes.md` — Running session log.
