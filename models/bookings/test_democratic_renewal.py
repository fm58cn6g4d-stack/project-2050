#!/usr/bin/env python3
"""Unit tests for democratic renewal's two model tools: democratic_renewal_cost.py (section 6) and
democratic_renewal_pace.py (section 7, part 1.3, and decision-sheet item D4).

Role: pins the figures dossiers/foundations/democratic-renewal/6-cost.md and 7-validation.md publish, so a change
to the budget model's audit lines or to either tool that moves a published figure fails here (milestone review C-6,
`review-milestone.md`). Status: current (milestone fix step 1). Run by models/tools/run-all.sh, and so by
`bash .github/scripts/run-checks.sh`.

    python3 models/tools/test_democratic_renewal.py
"""
import importlib.util
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cost = _load("democratic_renewal_cost", "democratic_renewal_cost.py")
pace = _load("democratic_renewal_pace", "democratic_renewal_pace.py")
YEARS = list(range(2030, 2040))


class CostTool(unittest.TestCase):
    """6-cost.md, parts 1, 3, 5 and 8."""

    @classmethod
    def setUpClass(cls):
        cls.s = cost.summary()
        cls.rows, cls.other = cost.booked()

    def test_booked_rows_by_year(self):
        # 6-cost.md part 1.1, rounded to one decimal as the table prints them.
        table = {
            "DEM-1": [0.8, 0.9, 0.9, 0.9, 1.0, 1.0, 1.1, 1.1, 1.1, 1.2],
            "DEM-11": [1.8, 1.8, 1.9, 1.9, 2.0, 2.0, 2.1, 2.1, 2.2, 2.2],
            "DEM-16": [0.8, 0.9, 0.9, 0.9, 1.0, 1.0, 1.1, 1.1, 1.1, 1.2],
            "DEM-17": [3.8, 4.0, 4.1, 4.3, 4.4, 4.6, 4.8, 0, 0, 0],
            "DEM-3": [0, 0, 0, 1.3, 1.3, 1.4, 1.4, 1.5, 1.5, 1.6],
            "CRT-P1": [0.3, 0.6, 1.0, 1.0, 1.1, 1.1, 1.1, 1.2, 1.2, 1.3],
            "CAP-8": [1.8, 3.6, 3.8, 3.9, 4.1, 4.2, 4.4, 4.6, 4.7, 4.9],
            "CAP-7S": [7.0, 12.0, 13.0, 12.0, 10.0, 6.0, 0, 0, 0, 0],   # 11.4, 19.6, 21.2, 19.6, 16.3, 9.8 before R07-R17 stage 2 batch 7 (P4 row 7)
            "CAP-7": [7.1, 14.8, 23.1, 23.9, 24.8, 25.8, 26.7, 27.7, 28.8, 29.9],   # 8.6, 17.8, 27.7, 28.7, 29.8, 30.9, 32.1, 33.3, 34.5, 35.8 before R07-R17 stage 2 batch 7 (P4 row 24)
            # The booking's rows (democratic_renewal_booking.py), at the ledger's $1B rounding (two decimals here).
            "DEM-17.02": [0.38, 0.78, 0.80, 0.81, 0.83, 0.84, 0.86, 0.88, 0.90, 0.92],
            "CRT-20.01": [0.11, 0.22, 0.33, 0.43, 0.54, 0.65, 0.66, 0.68, 0.69, 0.70],
            "CAP-7P": [-3.36, -4.88, -6.51, -2.25, 0, 0, 0, 0, 0, 0],
        }
        for row, values in table.items():
            for y, v in zip(YEARS, values):
                with self.subTest(row=row, year=y):
                    self.assertAlmostEqual(self.rows[row][y], v, delta=0.05 + 1e-9)  # one decimal, or two for the booking's rows

    def test_booked_totals(self):
        b = self.s["booked"]
        for row, (w, f) in {"DEM-1": (10.0, 1.22), "DEM-11": (20.0, 2.26), "DEM-16": (10.0, 1.22),
                            "DEM-17": (30.0, 0.0), "DEM-3": (10.0, 1.65), "CRT-P1": (10.0, 1.33),
                            "CAP-8": (40.0, 5.09), "CAP-7S": (59.8, 0.0), "CAP-7": (232.7, 31.00),   # 98.0; 279.2, 37.20 before R07-R17 stage 2 batch 7 (P4 rows 7, 24)
                            "DEM-17.02": (8.0, 0.91), "CRT-20.01": (5.0, 0.66), "CAP-7P": (-17.0, 0.0)}.items():
            with self.subTest(row=row):
                self.assertAlmostEqual(b[row]["fy2030_39"], w, delta=0.05)
                self.assertAlmostEqual(b[row]["fy2040"], f, delta=0.005)
        # 507.2 and 49.98 for the nine rows before the booking; +8.0 +5.0 -17.0 and +0.91 +0.66 with it
        self.assertAlmostEqual(self.s["booked_all"]["fy2030_39"], 418.5, delta=0.05)   # 503.2 before R07-R17 stage 2 batch 7 (CAP-7S and CAP-7 at their trimmed sizes)
        self.assertAlmostEqual(self.s["booked_all"]["fy2040"], 45.35, delta=0.005)   # 51.55 before R07-R17 stage 2 batch 7

    def test_booked_all_by_year(self):
        # the nine rows were 29.4, 49.2, 61.5, 62.6, 60.9, 56.1, 48.0, 44.8, 46.5, 48.2; with the booking's three rows:
        all_rows = [20.6, 34.7, 43.2, 49.2, 51.0, 48.6, 44.2, 40.8, 42.3, 43.8]   # 26.5, 45.3, 56.1, 61.6, 62.3, 57.6, 49.5, 46.4, 48.1, 49.8 before R07-R17 stage 2 batch 7 (P4 rows 7 and 24)
        for y, v in zip(YEARS, all_rows):
            with self.subTest(year=y):
                self.assertAlmostEqual(sum(r[y] for r in self.rows.values()), v, delta=0.05 + 1e-9)

    def test_contingency_and_gap(self):
        c = self.s["contingency"]
        self.assertAlmostEqual(c["surge"], 5.0, delta=0.05)   # 43.2 before R07-R17 stage 2 batch 7 (P4 row 7)
        self.assertAlmostEqual(c["sustained"], -16.8, delta=0.05)   # 29.7 before R07-R17 stage 2 batch 7 (P4 row 24): booked CAP-7 is now below part G's allocation
        self.assertAlmostEqual(c["fy2040"], -1.5, delta=0.05)   # 4.7 before R07-R17 stage 2 batch 7 ($31.0B booked against part G's $32.5B)
        self.assertAlmostEqual(self.s["gap_2040"], 570.12, delta=0.05)   # 566.13 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 563.37 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 558.78 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 557.83 before the worker guarantee moved to the coal closing years (memo 11); 557.1 before MOD-energy 0.5.0; 534.0 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 532.6 before the energy model's two fixes (MOD-energy 0.3.0); 532.3 before the consultation staff (DEC-2026-12-21-04); 528.0 before the Corps' expansion, option C (DEC-2026-12-20-02); 521.5 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 520.1 before GX and C35 were booked on their own annual paths; with #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 518.9 with D's pricing fixes alone, 518.0 before #730's review fixes; 496.3 before option D on G6 and its pay-fors (DEC-2026-12-18-01, -02); 483.6 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 482.3 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 482.7 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 452.8 before the education booking (stage I step I-4); 423.3 before R07-R17 stage 2 batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 735.1 before R07-R17 stage 2 batches 7-9 (P4's trims); 724.7 before R07-R17 stage 2 batch 5 (the decided items); 678.2 before R07-R17 stage 2 batch 4 (the states keep 10%, DEC-2026-12-04-09); 708.1 before R07-R17 stage 2 batch 3 (C7, the child benefit at the outside score, -$29.9B in FY2040; DEC-2026-12-05-05); 615.3 before M1 A put G1 and G5 at JCT's scores (DEC-2026-12-05-15); 606.7 before the queued bookings (DEC-2026-12-01-18: the FY2024 restorations, +$8.6B in FY2040); 606.6 before the model sync of December 2 (the carbon and energy models on the fee from 2031, its rows rebooked); before stage G's settlement; 606.5 before A3 moved the carbon fee to 2031 (DEC-2026-12-02-05: CLI-5 loses FY2030's transition share); 604.5 before I1 A rebooked IMM-1 (DEC-2026-11-25-27); 614.6 before CLI-1's step-down (memo G25); 615.6 before G14 C's duty-to-house removal, 602.7 before the work booking, 614.0 before this one
        sh = self.s["share_of_gap_2040"]
        self.assertAlmostEqual(100 * sh["booked"], 7.955, delta=0.005)   # 8.011 before MOD-energy 0.8.0; 8.050 before MOD-energy 0.7.0; 8.116 before MOD-energy 0.6.0; 8.127 before the worker guarantee moved to the coal closing years (memo 11); 8.14 before MOD-energy 0.5.0; 8.49 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 8.51 before the energy model's two fixes (MOD-energy 0.3.0); 8.52 before the December 22 climate answers (climate_r1_booking.py); 8.59 before the Corps' expansion, option C (DEC-2026-12-20-02); 8.70 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 8.72 on 520.1 (before GX and C35 were booked on their own annual paths); 8.74 on 518.9 (D's pricing fixes alone), 8.76 on 518.0 (before #730's review fixes, DEC-2026-12-18-01, -02); 9.14 before option D on G6 and its pay-fors (DEC-2026-12-18-01, -02); 9.38 on 483.6 (before the HS3-G6 joint re-estimate, DEC-2026-12-17-04); 9.40 on 482.3 (before the fuel-tax steps moved to January 1, DEC-2026-12-17-03); 9.39 on 482.7 (before EDU-10.03's fixed amount, DEC-2026-12-17-01); 10.02 on 452.8 (before the education booking, stage I step I-4; 9.18 on its first-dollar draft); 11.39 with CAP-7S and CAP-7 at the October 26 sizes (before this tool read the batch 7 trims, review of #658 item 2); 12.18 on 423.3 (before batch 10, the B3 guard); 7.01 on 735.1 (before batches 7-9); 7.11 on 724.7 (before batch 5); 7.60 on 678.2 (before batch 4); 7.28 on 708.1 (before batch 3's C7); 8.38 on 615.3 (before M1 A); 8.50 on 606.7 (before the queued bookings' restorations); 8.53 on 604.5 (before I1 A); 8.39 on 614.6 (before CLI-1's step-down); 8.37 on 615.6; 8.29 on the 602.7 gap and nine rows; 8.14 on 614.0
        self.assertAlmostEqual(100 * sh["unbooked"], 0.172, delta=0.005)  # 0.180 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 0.182 before the Corps' expansion, option C (DEC-2026-12-20-02); 0.185 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 0.19 before option D on G6 and its pay-fors (DEC-2026-12-18-01, -02); 0.20 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 0.21 before the education booking (stage I step I-4); 0.23 before batch 10 (the B3 guard); 0.13 before batches 7-9 (the smaller gap); 0.14 before batch 4; 0.16 before M1 A; the court's structure and statute tracking
        self.assertAlmostEqual(100 * sh["unbooked_hi"], 0.236, delta=0.005)  # 0.241 before MOD-energy 0.8.0; 0.253 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 0.255 before the Corps' expansion, option C (DEC-2026-12-20-02); 0.26 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 0.27 before option D on G6 and its pay-fors (DEC-2026-12-18-01, -02); 0.28 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 0.30 before the education booking (stage I step I-4); 0.32 before batch 10; 0.18 before batches 7-9; 0.19 before batch 5; 0.20 before batch 4; 0.19 before batch 3's C7; 0.22 before M1 A (DEC-2026-12-05-15)
        self.assertAlmostEqual(100 * sh["priced"], 0.448, delta=0.005)    # 0.455 before MOD-energy 0.7.0; 0.477 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 0.48 before the Corps' expansion, option C (DEC-2026-12-20-02); 0.49 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 0.51 before option D on G6 and its pay-fors (DEC-2026-12-18-01, -02); 0.52 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 0.53 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 0.56 before the education booking (stage I step I-4); 0.60 before batch 10; 0.35 before batches 7-9; 0.37 before batch 4; 0.36 before batch 3's C7; 0.41 before M1 A (DEC-2026-12-05-15); all four lines section 6 priced (0.42 before the queued bookings' restorations; 0.41 before CLI-1's step-down)

    def test_other_lines(self):
        o = self.s["other"]
        g8 = o[cost.OTHER_LINES["G8"]]
        allowance = o[cost.OTHER_LINES["IRS yield allowance with smaller capacity budget"]]
        self.assertAlmostEqual(g8["fy2030_39"], -400.0, delta=0.05)
        self.assertAlmostEqual(allowance["fy2030_39"], 250.0, delta=0.05)
        self.assertAlmostEqual(g8["fy2030_39"] + allowance["fy2030_39"], -150.0, delta=0.05)
        self.assertAlmostEqual(g8["fy2040"] + allowance["fy2040"], -20.54, delta=0.005)
        ssa = o[cost.OTHER_LINES["SSA OASDI capacity reclassification"]]
        self.assertAlmostEqual(ssa["fy2030_39"], -15.0, delta=0.05)

    def test_priced_lines(self):
        u = self.s["priced"]
        for line, (mid, lo, hi, f) in {
            "DEM-17.02, the permanent library line": (7.84, 5.22, 10.45, 0.91),
            "CRT-5.09, the immigration court's structure": (6.87, 3.22, 9.74, 0.95),
            "CAP-6.01, statute tracking": (0.09, 0.05, 0.13, 0.01),
            "CRT-20.01, civil legal aid through LSC": (4.62, 2.31, 8.47, 0.66),
        }.items():
            with self.subTest(line=line):
                self.assertAlmostEqual(u[line]["fy2030_39"], mid, delta=0.005)
                self.assertAlmostEqual(u[line]["lo_30_39"], lo, delta=0.005)
                self.assertAlmostEqual(u[line]["hi_30_39"], hi, delta=0.005)
                self.assertAlmostEqual(u[line]["fy2040"], f, delta=0.005)
        a = self.s["priced_all"]
        self.assertAlmostEqual(a["fy2030_39"], 19.4, delta=0.05)
        self.assertAlmostEqual(a["lo_30_39"], 10.8, delta=0.05)
        self.assertAlmostEqual(a["hi_30_39"], 28.8, delta=0.05)
        self.assertAlmostEqual(a["fy2040"], 2.54, delta=0.005)

    def test_unbooked_lines(self):
        # After the booking: the court's structure (inside CRT-P1's room) and statute tracking (inside CAP-8).
        u = self.s["unbooked"]
        self.assertEqual(sorted(u), ["CAP-6.01, statute tracking", "CRT-5.09, the immigration court's structure"])
        a = self.s["unbooked_all"]
        self.assertAlmostEqual(a["fy2030_39"], 7.0, delta=0.05)
        self.assertAlmostEqual(a["lo_30_39"], 3.3, delta=0.05)
        self.assertAlmostEqual(a["hi_30_39"], 9.9, delta=0.05)
        self.assertAlmostEqual(a["fy2040"], 0.96, delta=0.005)

    def test_d4_is_booked(self):
        d = self.s["d4_booked"]
        self.assertAlmostEqual(d["outlay_fy2030_39"], -17.0, delta=0.05)           # the ledger's $1B rounding of -16.6
        self.assertAlmostEqual(d["revenue_lag_fy2030_39"], 16.1, delta=0.05)
        self.assertAlmostEqual(d["net_fy2030_39"], -0.9, delta=0.05)               # -0.4 unrounded (7-validation.md part 1.3)
        self.assertAlmostEqual(d["fy2040"], 0.0, delta=0.005)

    def test_imm1_split_window(self):
        # 6-cost.md part 5: about -$4.3 billion over FY2036-39 (range -3.5 to -5.0), and in FY2040 78% of the
        # immigration model's -1.062, -0.83 (review C-6: the draft's hardcoded year shape gave -0.90).
        t = self.s["later_tier3"]["CRT-5.06, the judges' split, against IMM-1"]
        self.assertAlmostEqual(t["fy2040"], -0.83, delta=0.005)
        self.assertAlmostEqual(t["lo_2040"], -0.68, delta=0.005)
        self.assertAlmostEqual(t["hi_2040"], -0.97, delta=0.005)
        self.assertAlmostEqual(t["fy2030_39"], -4.3, delta=0.005)
        self.assertAlmostEqual(t["lo_30_39"], -3.5, delta=0.005)
        self.assertAlmostEqual(t["hi_30_39"], -5.0, delta=0.005)

    def test_self_check_passes(self):
        cost.check()


class PaceTool(unittest.TestCase):
    """7-validation.md part 1.3; 6-cost.md part 7 (D4)."""

    @classmethod
    def setUpClass(cls):
        cls.s = pace.summary()

    def test_ramp_mean(self):
        self.assertAlmostEqual(pace.ramp_mean(0.25, 0), 0.125)
        self.assertAlmostEqual(pace.ramp_mean(0.25, 3), 0.875)
        self.assertAlmostEqual(pace.ramp_mean(0.25, 4), 1.0)
        self.assertAlmostEqual(pace.ramp_mean(0.5, 1), 0.75)
        self.assertAlmostEqual(pace.ramp_mean(1 / 3, 2), 5 / 6)

    def test_full_strength_year(self):
        # 7-validation.md part 1.3: the fifth-a-year runs reach full strength in FY2035, not FY2034 (review C-6).
        self.assertEqual(pace.full_staff_year(0.20), 2035)
        self.assertEqual(pace.full_staff_year(0.25), 2034)
        self.assertEqual(pace.full_staff_year(1 / 3), 2033)

    def test_booked_path(self):
        for y, v in zip(range(2030, 2034), (7.13, 14.81, 23.05, 23.92)):   # 8.56, 17.77, 27.66, 28.71 before R07-R17 stage 2 batch 7 (P4 row 24)
            self.assertAlmostEqual(self.s["booked"][y], v, delta=0.005)
        self.assertAlmostEqual(self.s["booked_window"], 232.7, delta=0.05)   # 279.2 before R07-R17 stage 2 batch 7 (P4 row 24)
        for y, v in zip(range(2030, 2033), (0.33, 0.67, 1.00)):
            self.assertAlmostEqual(self.s["booked_share_of_full"][y], v, delta=0.005)
        self.assertAlmostEqual(self.s["booked_implied_rate"], 0.50, delta=0.005)

    def test_the_three_bases(self):
        self.assertAlmostEqual(self.s["allocation_on_booked_ramp_window"], 243.9, delta=0.05)
        self.assertAlmostEqual(self.s["contingency_on_booked_ramp_window"], -11.2, delta=0.05)   # 35.3 before R07-R17 stage 2 batch 7 (P4 row 24): booked CAP-7 is now below the allocation
        self.assertAlmostEqual(self.s["full_allocation_window"], 266.6, delta=0.05)
        self.assertAlmostEqual(self.s["part_g_own_path_window"], 250.7, delta=0.05)
        # Laid on the booked ramp, the allocation and the contingency add back to the booking.
        self.assertAlmostEqual(self.s["allocation_on_booked_ramp_window"] + self.s["contingency_on_booked_ramp_window"],
                               self.s["booked_window"], delta=0.11)

    def test_working_run(self):
        w = self.s["runs"][pace.WORKING]
        self.assertAlmostEqual(w["window"], 227.3, delta=0.05)
        self.assertAlmostEqual(w["fy2030_33"], 55.7, delta=0.05)
        self.assertAlmostEqual(w["short_of_booked"], 5.4, delta=0.05)   # 51.9 before R07-R17 stage 2 batch 7 (P4 row 24)
        self.assertAlmostEqual(w["outlay_effect"], 16.6, delta=0.05)
        self.assertAlmostEqual(w["outlay_effect_part_g_own_path"], 19.6, delta=0.05)
        self.assertAlmostEqual(w["outlay_effect_no_ramp"], 39.3, delta=0.05)
        self.assertAlmostEqual(w["irs_outlay_effect"], 6.3, delta=0.05)
        self.assertEqual(w["g8_lag"], {"0": 14.0, "1": 16.1, "2": 18.9})
        self.assertAlmostEqual(w["net_deficit_change"], -0.4, delta=0.05)

    def test_d4_ranges(self):
        d = self.s["d4"]
        self.assertEqual(d["outlay_range"], (7.0, 36.0))
        self.assertEqual(d["g8_lag_range"], (7.7, 28.9))
        self.assertEqual(d["net_range"], (-11.2, 3.1))
        self.assertEqual(d["own_path_range"], (9.4, 40.5))
        self.assertEqual(d["no_ramp_range"], (29.7, 58.7))
        self.assertAlmostEqual(d["superseded_draft_figure"], 22.2, delta=0.05)

    def test_paced_window_range(self):
        windows = [v["window"] for v in self.s["runs"].values()]
        self.assertEqual((min(windows), max(windows)), (207.9, 236.9))
        early = [v["fy2030_33"] for v in self.s["runs"].values()]
        self.assertEqual((min(early), max(early)), (38.9, 65.2))
        short = [v["short_of_booked"] for v in self.s["runs"].values()]
        self.assertEqual((min(short), max(short)), (-4.2, 24.8))   # (42.3, 71.3) before R07-R17 stage 2 batch 7 (P4 row 24)

    def test_one_basis_identity(self):
        # On the booking's basis the paced allocation plus the pace effect is the allocation on the booked ramp,
        # and the pace effect plus the contingency is what the booking does not spend.
        for k, v in self.s["runs"].items():
            with self.subTest(run=k):
                self.assertAlmostEqual(v["window"] + v["outlay_effect"], self.s["allocation_on_booked_ramp_window"],
                                       delta=0.11)
                self.assertAlmostEqual(v["outlay_effect"] + self.s["contingency_on_booked_ramp_window"],
                                       v["short_of_booked"], delta=0.11)

    def test_fy2040_unchanged(self):
        for k, v in self.s["runs"].items():
            with self.subTest(run=k):
                self.assertAlmostEqual(v["fy2040_change"], 0.0, places=6)
                self.assertAlmostEqual(v["path"][2040], pace.ALLOC_2040, delta=0.005)

    def test_irs_yield_lag_exceeds_irs_outlay_saving(self):
        # 6-cost.md part 1.3: for the IRS, a slow path delays the yield more than it saves outlays.
        for k, v in self.s["runs"].items():
            with self.subTest(run=k):
                self.assertGreater(v["g8_lag"]["1"], v["irs_outlay_effect"])

    def test_g8_lag_zero_when_pace_matches_booking(self):
        # If staff came on as fast as the booked ramp assumes, no yield would be lost.
        self.assertAlmostEqual(self.s["g8_net_booked_window"], 150.0, delta=0.05)
        self.assertLess(pace.g8_lag(0.5, 1), 1.0)

    def test_hiring(self):
        h = self.s["hiring"]
        self.assertEqual(h["a quarter a year (working)"]["net_added_a_year_six_agencies"], 13500)
        self.assertEqual(h["a fifth a year"]["net_added_a_year_six_agencies"], 10800)
        self.assertEqual(h["a third a year"]["net_added_a_year_six_agencies"], 18000)
        self.assertEqual(h["a quarter a year (working)"]["irs_net_added_a_year"], 7500)

    def test_self_check_passes(self):
        pace.check()


if __name__ == "__main__":
    unittest.main(verbosity=1)
