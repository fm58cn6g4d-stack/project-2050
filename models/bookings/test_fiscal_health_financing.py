"""The health financing booking (stage E's financing checkpoint, DEC-2026-11-15-05 to -29) matches its derivation.

Role: protects the booking of package E with the unified household contribution (dossiers/foundations/
health-cost-review.md part 5; health-household-contribution.md). Run by run-all.sh after the budget model (it reads
build/ledger.json and build/recovery-budget-paths.csv). Checks that:
- HLT-7 is booked on the corrected path: the Medicare seam is CBO's (DEC-2026-11-15-28: about -$0.30T in FY2040 and
  -$1.28T over FY2030-39), the path with no correction reproduces the rebased model, and D1, D5 and D2 land at the
  decided figures (DEC-2026-11-15-06 to -08), D2 only from FY2037;
- the states pay 100% of their former Medicaid spending on the rebased base (DEC-2026-11-15-25): health_cost_review's
  $466B in FY2040;
- the package's rows equal health_cost_review.unified_package() in FY2040 (DEC-2026-11-15-09 to -24), the employer
  contribution follows the waves from FY2031, and nothing that depends on part 9, question 9 (the household
  contribution's transition path, not decided: DEC-2026-11-15-29) is booked before the January 2035 endpoint;
- the fiscal model books each row at its FY2040 figure;
- health's first call on booked revenue is about $516B in FY2040 and the plan-wide FY2040 gap about $586B
  (DEC-2026-11-15-11, -20), on the budget model's own run.
"""
import csv
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "models" / "tools"   # models/tools: this file moved to models/bookings/ in stage H step H4
BUILD = Path(os.environ.get("BUILD", ROOT / "build"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "household"))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


import health_booking as HB  # noqa: E402
import health_cost_review as CR  # noqa: E402
import health_financing as HF  # noqa: E402

fiscal = load("hfb_fiscal", HERE / "fiscal-model.py")
W = range(2030, 2040)
STREAM_IDS = ("HS1", "HS2", "HS3", "HS4", "H1a")
ENDPOINT_ROWS = ("HCU", "HCW", "HCA", "HCP", "HCH") + STREAM_IDS


# Work's booking moved the plan-wide gap by these amounts ($B, case mixed; FY2040 602.7 to 614.0): lower in FY2030-36, where it
# replaces the booked legacy rows (LAB-5, LAB-8, LAB-9), higher after. Health's own first call is unchanged.
WORK_BOOKING = {2030: -0.3, 2031: -11.0, 2032: -9.0, 2033: -10.2, 2034: -8.4, 2035: -8.3, 2036: -8.2, 2037: 10.5, 2038: 10.8, 2039: 11.1, 2040: 11.3}
WORK_BOOKING_FY2040 = WORK_BOOKING[2040]
CLI1_STEPDOWN_FY2040 = -10.2    # CLI-1's tail on the decided step-down, FY2040 (cli1_tail.py; memo G25)
IMM1_ONBUDGET = dict(zip(range(2030, 2040), (0.0, 0.21, 0.41, 0.72, 1.02, 1.12, 1.33, 1.64, 1.84, 1.94)))  # I1 A's yearly change to IMM-1/status (fiscal-years.csv)
SS1_DONUT = {2031: 3.6, 2032: 2.4, 2033: 1.0}   # SS-1's donut closed from 2031 (DEC-2026-11-27-01): the general fund's income-tax offset on the newly taxed wages (recovery-budget/model.py wage_ss)
HLT1E = {2030: 98.4, 2031: 19.9}   # R22: the passage-effective health relief on the general fund (HLT-1E, DEC-2026-11-30-01; fiscal-years.csv)
# R22's tier-3 booking (DEC-2026-12-01-01 to -04) on the agenda's general fund before the settlement: FY2030 is G31P's
# 36.1 + FAM-1E's 13.5 + APP-29's 9.9, less the leave contribution's smaller income-tax offset (2.5); FY2031-35 add
# APP-29's tail and the education fund's bridge grant for the January steps (G31.2 B); FY2035's 41.7 is that grant on the
# pre-settlement 1.4-point fund, whose bridge now runs through FY2035
R22 = {2030: 56.8, 2031: 12.5, 2032: 11.4, 2033: 11.2, 2034: 11.6, 2035: 41.7}
# A3 (DEC-2026-12-02-05) on the same general fund: FY2030 loses CX's offset on the carbon fee (11.3 back) and the
# leave contribution's income-tax offset (7.5 back); CLI-5 loses the fee's transition share (its path, spread over
# the window); from FY2032 the leave rule's higher rate costs a larger offset. Derived from the inputs' changes.
# DEC-2026-12-02-06: CLI-5's FY2030 transition share ($9.27B) is paid in FY2030 by the general fund, not spread over the
# window, so FY2030 rises 9.0 and FY2031-39 fall 0.4-1.5 against #558 (was -18.5, -0.9, 2.3, 2.6, 2.9, 3.2, 1.3, 1.5, 1.6, 1.6)
A3 = {2030: -9.5, 2031: -1.3, 2032: 1.8, 2033: 1.9, 2034: 2.0, 2035: 2.2, 2036: 0.1, 2037: 0.1, 2038: 0.2, 2039: 0.1}
RESTORATIONS = {2030: 3.7, 2031: 4.1, 2032: 4.5, 2033: 4.9, 2034: 5.4, 2035: 5.8, 2036: 6.3, 2037: 6.9, 2038: 7.5, 2039: 8.1}
RESTORATIONS_FY2040 = 8.7       # DEC-2026-12-01-18: Head Start, LIHEAP, TANF and the block grant at FY2024 real funding, FY2040 (restorations.py)
M1A = {2030: 65.6, 2031: 67.8, 2032: 70.1, 2033: 72.2, 2034: 74.1, 2035: 75.8, 2036: 79.1, 2037: 81.8, 2038: 84.8, 2039: 88.8}
M1A_FY2040 = 92.8               # DEC-2026-12-05-15 (M1 A): G1 and G5's buyback half at JCT's scores on CBO's current-law corporate base, lower receipts by year (R07-R17 stage 2, batch 2)
# R07-R17 stage 2 batch 3 (the estimation-bias audit's corrections, re-estimates): before the settlement only C7 moves the
# gap in FY2030-40 (the child benefit at the outside score and the ended credit for other dependents; C3 and C4 start
# after FY2040, and C5 is settlement items S20 and S21)
B3C = {2030: -18.0, 2031: -24.4, 2032: -25.0, 2033: -25.6, 2034: -26.1, 2035: -26.7, 2036: -27.3, 2037: -28.0, 2038: -28.6, 2039: -29.3}
B3C_FY2040 = -29.9
# R07-R17 stage 2 batch 3b (DEC-2026-12-04-15, -16, -50): the child care and long-term care delays, read from the rebuilt
# case before the settlement: child care's places to 2037-38 (FAM-2; from FY2035 the general fund carries 30% of it in case
# mixed, the education fund the rest) and long-term care a year later, net of the bridge's extra year. FY2040 is unchanged
B3B = {2032: -33.0, 2033: -49.2, 2034: -60.5, 2035: -219.6, 2036: -84.7, 2037: -43.3, 2038: -25.2, 2039: -3.6}
# R07-R17 stage 2 batch 5 (the decided items: the care streams and filing window in IMM-1, care training from 2029 and
# the facilities fund front-loaded, the per-mile charges a year later, wage insurance from 2033, LAB-7P, LAB-8L, CLI-14P,
# HOU-ADM and HUD's staggered launches), read from the rebuilt case before the settlement as the rest of the gap
B5 = {2030: 3.6, 2031: 4.8, 2032: 7.8, 2033: -3.0, 2034: -1.7, 2035: 0.0, 2036: 6.0, 2037: 7.1, 2038: 8.0, 2039: 8.9}
B5_FY2040 = 11.2
# R07-R17 stage 2 batches 7 and 9 (P4's general-fund and education trims, DEC-2026-12-06-02) on the plan before the
# settlement in FY2040 ($B); the health trims (batch 8) are in first_call()
B79 = {2030: -36.3, 2031: -46.2, 2032: -53.7, 2033: -89.3, 2034: -101.5, 2035: -82.4, 2036: -84.5, 2037: -95.1, 2038: -100.4, 2039: -105.2}
B79_FY2040 = -108.8
# R07-R17 stage 2 batch 10 (the B3 guard, option B, DEC-2026-12-08-05): INC-1U on the general fund, tax years 2034-39
# paid in FY2035-40 (fiscal-years.csv, b3_guard_booking.py)
B10 = {2035: 24.48, 2036: 25.4, 2037: 26.36, 2038: 27.35, 2039: 28.39}
B10_FY2040 = 29.4
# the education booking (stage I step I-4, community college last-dollar): the agenda's general-fund gap in FY2040 rises by about $30.0B (the fund's
# IDEA, Title I and staff money through its general-fund grant, and the new ledger rows)
EDU_FY2040 = 30.0
# The December 17 bookings (#723): EDU-10.03's fixed amount and the fuel-tax steps on January 1 (DEC-2026-12-17-01, -03), about
# +$1.0B in FY2040 together, and the HS3-G6 joint re-estimate (DEC-2026-12-17-04), -$12.8B of revenue: +$13.8B on the gap
DEC17_FY2040 = 13.8
DEC17 = {2030: 22.15, 2031: 11.14, 2032: 10.44, 2033: 10.74, 2034: 11.04, 2035: 11.33, 2036: 11.64, 2037: 11.91, 2038: 12.17, 2039: 12.44}   # the re-estimate's rows by year (fiscal model); the two small bookings are inside the delta
# G6's option D and the estate tax at 50% (DEC-2026-12-18-01, -02; the surtax's quarter point is a settlement item, after
# this path): +$21.5B in FY2040 on the gap before the settlement, by year from the full model's run; +$25.0B with
# #730's review fixes (the estate step's deduction on the gains tax paid and on its own path, GX on G6's change by year)
DEC18_FY2040 = 25.0
DEC18 = {2030: 9.94, 2031: 26.62, 2032: 25.42, 2033: 24.49, 2034: 23.72, 2035: 23.10, 2036: 22.59, 2037: 22.23, 2038: 21.98, 2039: 21.80}
# The program stances' restores (DEC-2026-12-19-01, -03): NIH, NSF and the Corps' civil works at FY2024 real funding
# (restorations.py's RST-NIH, RST-NSF and RST-CORPS), +$6.5B in FY2040
DEC19_FY2040 = 6.5
DEC19 = {2030: 5.91, 2031: 5.90, 2032: 5.90, 2033: 5.93, 2034: 5.94, 2035: 5.96, 2036: 5.93, 2037: 6.06, 2038: 6.20, 2039: 6.35}
# The Corps' expansion, option C (DEC-2026-12-20-02): the Regulatory Program up 50% and $3.0B a year more construction
# (restorations.py's XP-CORPS-REG and XP-CORPS-BLD, construction's outlays on the nondefense spend-out), +$4.3B in FY2040
DEC20_FY2040 = 4.3
DEC20 = {2030: 0.32, 2031: 1.07, 2032: 2.19, 2033: 3.13, 2034: 3.67, 2035: 3.87, 2036: 3.94, 2037: 4.03, 2038: 4.11, 2039: 4.21}
# The consultation staff permits wait on (DEC-2026-12-21-04): BAAJA sec. 1307's $150M a year and NOAA Fisheries' other
# permitting staff (consultation_booking.py's XP-ESA-CONSULT and XP-NMFS-PERMIT), +$0.25B in FY2040
DEC21_FY2040 = 0.25
DEC21 = {2030: 0.17, 2031: 0.19, 2032: 0.21, 2033: 0.22, 2034: 0.22, 2035: 0.23, 2036: 0.23, 2037: 0.24, 2038: 0.24, 2039: 0.25}
# The December 22 climate answers (DEC-2026-12-22-03 to -07, -17, -19): climate_r1_booking.py's five rows (the bill
# credit's first winter, the R1 power credits, the guarantee's 2029 cohort, HHS's LIHEAP office, 25C for tax year 2029), +$0.02B in FY2040
DEC22_FY2040 = 0.02
# Option C (Espen, December 24, 2026; MOD-energy 0.4.0): BAAJA in every case and the clean standard on sales, so its payments
# (C3A, net of CXA) fall to about $15B over FY2030-39 and nothing from FY2035, and CLI-1's window takes BAAJA's added credits
# (+$128B; cli1_tail.py window_reestimate()); CLI-4R and CLI-1R1 a little lower. +$23.2B in FY2040
OPTC_FY2040 = 23.19
# MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees): more of the clean standard's payments (C3A, net of CXA, about $42B over
# FY2030-39), a little less CLI-1, and CLI-1R1's credits re-run; the change in the plan's primary balance, fiscal-paths.csv
E050_FY2040 = 0.92
E050 = {2030: -7.46, 2031: -0.08, 2032: -3.33, 2033: -5.09, 2034: -6.71, 2035: -5.09, 2036: -4.1, 2037: 0.96, 2038: -2.6, 2039: -2.01}
# MOD-energy 0.6.0 (solar is charged for the batteries built with it): a little less is built, so more of the standard's payments and fewer credits in the window, a slightly larger
# credit tail after it; the change in the plan's gap before the settlement, recovery-budget-paths.csv
E060_FY2040 = 4.59
E060 = {2030: 0.11, 2031: -0.31, 2032: -0.49, 2033: -8.51, 2034: -16.15, 2035: -12.59, 2036: -10.75, 2037: -7.79, 2038: 1.23, 2039: 1.59}
# MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet): more is built, so more credits and fewer of the standard's payments;
# the change in the plan's gap before the settlement, recovery-budget-paths.csv
E070_FY2040 = 2.76
E070 = {2030: 3.14, 2031: 0.17, 2032: 0.14, 2033: 7.8, 2034: 13.59, 2035: 12.28, 2036: 12.65, 2037: 4.64, 2038: 5.94, 2039: 4.36}
# MOD-energy 0.8.0 (line workers limit the grid) with the bigger training goal and the FY2029 apprentices: more credits, fewer of the
# standard's payments; the change in the plan's gap before the settlement, recovery-budget-paths.csv
E080_FY2040 = 3.99
E080 = {2030: 1.84, 2031: 1.36, 2032: 2.57, 2033: 1.61, 2034: 0.34, 2035: 1.68, 2036: 0.56, 2037: 0.53, 2038: 4.29, 2039: 3.96}
OPTC = {2030: 5.68, 2031: 6.84, 2032: 15.09, 2033: 24.23, 2034: 37.45, 2035: 34.0, 2036: 35.43, 2037: 32.99, 2038: 23.41, 2039: 26.99}
DEC22 = {2030: 18.31, 2031: 0.88, 2032: 0.81, 2033: 0.78, 2034: 0.77, 2035: 0.75, 2036: 0.74, 2037: 0.74, 2038: 0.05, 2039: 0.03}
EDU = {2030: 5.96, 2031: 21.01, 2032: 18.4, 2033: 40.64, 2034: 41.04, 2035: 27.38, 2036: 27.65, 2037: 28.19, 2038: 28.75, 2039: 29.35}   # by year (the fund's bridge grant carries its increase through FY2035)
IMM1_ONBUDGET_FY2040 = 2.1      # I1 A: IMM-1's status line on CBO's on-budget figure, FY2040 (DEC-2026-11-25-27; immigration_booking.py)


class HealthFinancingBooking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = HB.booking()
        cls.cor = HB.corrected()
        cls.fin = HB.financing()
        cls.ledger = json.load(open(BUILD / "ledger.json"))
        cls.bills = {r["id"]: r for r in cls.ledger["bills"]}
        cls.rev = {r["id"]: r for r in cls.ledger["revenue"]}
        cls.base = fiscal.read_baseline(ROOT / "models/data/fiscal-baseline.csv")

    def part(self, name):
        amount, p = next((a, p) for n, a, p in fiscal.PR.COMPONENTS["HLT-7"] if n == name)
        return fiscal.row_path(self.base, amount, p, p.get("years"))

    def revenue(self, rid):
        return {y: -v for y, v in fiscal.row_path(self.base, -self.rev[rid]["mid"], fiscal.PR.REVENUE[rid], rid).items()}

    def test_seam_and_corrections(self):
        f40 = self.b["fy2040"]
        self.assertAlmostEqual(f40["seam"], -288.6, delta=5)   # -300 before R07-R17 stage 2 batch 8 (hospitals 1.10);                      # DEC-2026-11-15-28
        self.assertAlmostEqual(self.b["totals"]["seam_window"], -1.235, delta=0.005)   # -1.28 before R07-R17 stage 2 batch 8 (hospitals 1.10)
        # the rebased model with no correction is health_financing's rebased path (rebuild() reproduces groups())
        sm = HF.seam()
        for y in W:
            self.assertAlmostEqual(self.cor["model"][y], sm["rebased"][y], delta=1e-6, msg=y)
        self.assertTrue(all(abs(v) < 1e-6 for v in CR.check_reproduces().values()))
        # the nine corrections: the cost review's errors-only net federal change, about -$650B in FY2040
        self.assertAlmostEqual(f40["corrections"], -520.3, delta=10)   # -650 before R07-R17 stage 2 batch 8 (the corrections priced from 1.10 and 1.025)

    def test_design_memos(self):
        f40 = self.b["fy2040"]
        self.assertAlmostEqual(f40["admin-4pct"], -82.8, delta=1.0)   # -85.1 before R07-R17 stage 2 batch 8;     # D1, DEC-2026-11-15-07
        self.assertAlmostEqual(f40["drug-prices"], -115.3, delta=2.0)     # D5, DEC-2026-11-15-06
        self.assertAlmostEqual(f40["national-budget"], -242.6, delta=2.0)  # D2, DEC-2026-11-15-08; -249.5 before R07-R17 stage 2 batch 8 (D2 on the lower gross, hold fraction unchanged)
        d2 = self.b["hlt7_fy"]["national-budget"]
        self.assertTrue(all(d2[y] == 0 for y in range(2030, 2037)))
        self.assertTrue(all(d2[y] < d2[y - 1] for y in range(2038, 2041)))
        # the ledger's high end leaves D2 out (never achieved, EV-CAR-742)
        lo, mid, hi = self.b["ledger"]["HLT-7"]
        self.assertGreater(hi - mid, -sum(d2[y] for y in W) / 1000)

    def test_states_at_90_percent(self):
        # DEC-2026-12-04-09: the states keep 10%, so they pay 90% of health_cost_review's $465.6B in FY2040 (100% before
        # R07-R17 stage 2 batch 4)
        self.assertEqual(HB.STATES_SHARE, 0.9)
        st = self.b["hlt7_fy"]["states-payment"]
        g40 = st[2040] / -(HB.STATES_SHARE * self.cor["state_former_full"] - self.cor["states_netted_full"])
        total = -st[2040] + self.cor["states_netted_full"] * g40
        self.assertAlmostEqual(total, 0.9 * 465.6, delta=2)               # 90% of health_cost_review's states, FY2040
        self.assertEqual(st[2030], 0)
        self.assertTrue(all(st[y] < 0 for y in range(2031, 2041)))

    def test_rows_equal_the_package_in_fy2040(self):
        o, r = self.fin["package"], self.b["fy2040"]["revenue"]
        lost = o["lost"]
        self.assertAlmostEqual(r["HCU"], o["household_collected"], places=6)
        self.assertAlmostEqual(r["HCU"], 770.3, delta=0.5)
        for k, v in (("HCW", lost["W"]), ("HCA", lost["A"]), ("HCP", lost["hxp"]), ("HCH", lost["H1b"])):
            self.assertAlmostEqual(r[k], -v, places=6, msg=k)
        self.assertAlmostEqual(r["HEC"], o["employer_gross"], delta=0.01)
        self.assertAlmostEqual(r["HEC"], 1945.3, delta=0.5)
        self.assertAlmostEqual(r["HEX"], -self.fin["tau"] * r["HEC"], places=6)
        self.assertAlmostEqual(self.b["fy2040"]["worker-credit"], o["credit_bn"], delta=0.01)
        for k, (_, v, _, _) in zip(STREAM_IDS, CR.NEW_STREAMS):
            self.assertAlmostEqual(r[k], v, places=6, msg=k)
        # the decided design: R 2.25%, S = 5 + H1b's fold-in (5.96), the steady exemption from 138% to 250%
        u = self.fin["spec"]
        self.assertEqual((u["R"], u["lo"], u["hi"], u["form"]), (2.25, 1.38, 2.5, "linear"))
        self.assertAlmostEqual(u["S"], 5.96, delta=0.005)
        self.assertAlmostEqual(o["reassigned"], 653.2, delta=0.5)   # 515.7 before R07-R17 stage 2 batches 7-9 (P4's trims)

    def test_timing(self):
        """DEC-2026-11-16-01 to -03: the fold-in starts with the January 2035 endpoint; the household contribution steps
        with the waves from 2031 (5-point surcharge, no fold-in); the streams start in FY2030; the employer contribution
        follows the moved coverage from 2031, with the allowance."""
        rf = self.b["revenue_fy"]
        for k in ("HCW", "HCA", "HCP", "HCH"):
            self.assertTrue(all(rf[k][y] == 0 for y in range(2030, 2035)), k)
            self.assertTrue(0.6 < rf[k][2035] / rf[k][2036] < 0.75, k)     # FY2035: three quarters of a year
        hcu = rf["HCU"]
        self.assertEqual(hcu[2030], 0)
        self.assertEqual(HB.WAVE_STEPS, {2031: 0.6, 2032: 0.6, 2033: 1.0, 2034: 1.4})
        f = self.fin
        self.assertTrue(all(hcu[y] > 0 for y in range(2031, 2041)))
        # FY2032 is calendar 2031-32's 0.6% and the 5-point surcharge, at FY2032's income growth
        per = {y: HF.per_point(HF.plan_gap(), y)["high_income"] for y in (2032, 2040)}
        want = (f["base_2040"] * 0.6 / 2.25 + f["surcharge5_2040"]) * per[2032] / per[2040]
        self.assertAlmostEqual(hcu[2032], want, places=6)
        self.assertLess(hcu[2034], hcu[2035])
        g30 = HF.per_point(HF.plan_gap(), 2030)["high_income"] / per[2040]
        for k, (_, v, _, _) in zip(STREAM_IDS, CR.NEW_STREAMS):     # in full from FY2030, grown with GDP
            full = self.fin["rows"][k]
            self.assertAlmostEqual(full[2030], v * g30, places=6, msg=k)
            self.assertTrue(all(full[y] < full[y + 1] for y in range(2030, 2040)), k)
            if k != "H1a":
                self.assertEqual(rf[k], full, k)
        # H1a's FY2030-34 and FY2035's first quarter are Medicare HI's (DEC-2026-11-16-02): the general-fund row
        # starts at the endpoint (financing audit part D, item 1)
        self.assertTrue(all(rf["H1a"][y] == 0 for y in range(2030, 2035)))
        self.assertAlmostEqual(rf["H1a"][2035], 0.75 * self.fin["rows"]["H1a"][2035], places=6)
        self.assertEqual(rf["H1a"][2040], self.fin["rows"]["H1a"][2040])
        cr = self.b["hlt7_fy"]["worker-credit"]
        self.assertTrue(all(cr[y] == 0 for y in range(2030, 2035)))
        hec = rf["HEC"]
        self.assertEqual(hec[2030], 0)
        self.assertTrue(all(hec[y] > 0 for y in range(2031, 2041)))     # on the premiums of the coverage moved
        self.assertTrue(hec[2033] > 2.5 * hec[2032])
        self.assertAlmostEqual(f["allowance_share"], HF.band_share() and CR.SMALL_FIRM_ALLOWANCE_SHARE / HF.band_share())

    def test_fiscal_model_books_the_rows(self):
        for k, v in self.b["fy2040"]["revenue"].items():
            p = self.revenue(k)
            self.assertAlmostEqual(p[2040], v, delta=0.5, msg=k)
            self.assertAlmostEqual(sum(p[y] for y in W) / 1000, self.b["revenue"][k][1], delta=0.0005, msg=k)
        for k in HB.NEW_HLT7:
            self.assertAlmostEqual(self.part(k)[2040], self.b["fy2040"][k], delta=0.5, msg=k)
        self.assertAlmostEqual(self.part("plan-spending")[2040], self.b["fy2040"]["spending"], delta=0.5)
        self.assertEqual((self.rev["H1a"]["channel"], self.rev["H1a"]["in_base"]), ("General fund", "Yes"))

    def test_credit_ends_after_the_window(self):
        """DEC-2026-11-15-24: in full through 2044, none from 2049. Both the fiscal model and the provisions library
        (whose long-run path to 2056 is the debt model's) book fiscal-after.csv's phase-down, not the 2039 level grown."""
        want = self.b["after"]["HLT-7/worker-credit"]
        rows = {r["id"]: r for r in csv.DictReader(open(ROOT / "models/data/inputs/fiscal-after.csv", newline=""))}
        r = rows["HLT-7/worker-credit"]
        self.assertEqual({y: float(r["y%d" % y]) for y in HB.AFTER_YEARS}, want)
        fm = self.part("worker-credit")
        # the budget library's provisions.py and data.py, not the household model's modules of the same names
        keep = sys.modules.get("data")
        sys.modules["data"] = load("data", HERE / "budget" / "data.py")
        try:
            P = load("hfb_provisions", HERE / "budget" / "provisions.py")
        finally:
            if keep is not None:
                sys.modules["data"] = keep
            else:
                del sys.modules["data"]
        S = P.specs()
        pv = P.deficit_path(S["HLT-7"], self.bills["HLT-7"]["gf_mid"])
        full = fiscal.row_path(self.base, self.bills["HLT-7"]["gf_mid"], fiscal.PR.BILLS["HLT-7"], "HLT-7")
        for y in range(2040, 2057):
            self.assertAlmostEqual(fm[y], want.get(y, 0.0), places=6, msg=y)
            self.assertAlmostEqual(pv[y], full[y], places=6, msg=y)      # the two agree, credit included
        self.assertTrue(all(fm[y] == 0 for y in range(2050, 2057)))
        self.assertLess(fm[2049], 0.1 * fm[2044])
        self.assertGreater(fm[2044], fm[2040])

    def test_employer_contribution_after_the_window(self):
        """DEC-2026-11-15-23 (b): the no-offer phase-in is full in 2044, so HEC's after-window path adds its last
        steps (FY2041-45) instead of growing FY2040's partly phased-in level; HEX follows at the exclusion's rate."""
        rows = {r["id"]: r for r in csv.DictReader(open(ROOT / "models/data/inputs/fiscal-after.csv", newline=""))}
        g = fiscal.growth_index(self.base, "rev_payroll")
        for k in ("HEC", "HEX"):
            want = self.b["after"][k]
            self.assertEqual({y: float(rows[k]["y%d" % y]) for y in HB.HEC_AFTER_YEARS}, want, k)
            p = self.revenue(k)
            for y in HB.HEC_AFTER_YEARS:     # fiscal-after.csv keeps a revenue row's gain negative
                self.assertAlmostEqual(p[y], -want[y], delta=0.01, msg=(k, y))
            self.assertAlmostEqual(p[2046] / p[2045], fiscal.growth_index(self.base, fiscal.PR.REVENUE[k]["grow"])[2046]
                                   / fiscal.growth_index(self.base, fiscal.PR.REVENUE[k]["grow"])[2045], places=9)
        hec = {y: -v for y, v in self.b["after"]["HEC"].items()}
        self.assertAlmostEqual(hec[2040], self.b["fy2040"]["revenue"]["HEC"], delta=0.01)
        for y in range(2041, 2046):     # above FY2040 grown with pay, by the steps no longer uncharged
            self.assertGreater(hec[y], hec[2040] * g[y] / g[2040], y)
        self.assertAlmostEqual(hec[2045] / g[2045], (hec[2040] + self.fin["path"][2040]["phase_in"]) / g[2040], delta=0.01)

    def test_first_call_and_the_plan_wide_gap(self):
        calls, need, own = HB.first_call(self.b)
        # DEC-2026-11-15-20's about $516B, plus the status rule priced on the corrected base (about $15B in FY2040)
        # and the states at 90% (R07-R17 stage 2 batch 4, DEC-2026-12-04-09): about $47B more; 532.1 before it
        self.assertAlmostEqual(calls[2040], 376.1, delta=3)   # 578.7 before R07-R17 stage 2 batches 7-9 (P4's trims)
        paths = {int(r["year"]): float(r["agenda_gf_primary_bn"]) for r in csv.DictReader(open(BUILD / "recovery-budget-paths.csv"))
                 if r["case"] == "mixed_before_settlement"}   # stage G's settlement (step 7) closes FY2040 on; this is the plan before it
        self.assertAlmostEqual(paths[2040], CR.GAP_BEFORE_REASSIGN + calls[2040] + WORK_BOOKING_FY2040 + CLI1_STEPDOWN_FY2040
                               + IMM1_ONBUDGET_FY2040 + RESTORATIONS_FY2040 + M1A_FY2040 + B3C_FY2040 + B5_FY2040 + B79_FY2040 + B10_FY2040 + EDU_FY2040 + DEC17_FY2040 + DEC18_FY2040 + DEC19_FY2040 + DEC20_FY2040 + DEC21_FY2040 + DEC22_FY2040 + OPTC_FY2040 + E050_FY2040 + E060_FY2040 + E070_FY2040 + E080_FY2040, delta=3)
        self.assertAlmostEqual(paths[2040], 570.1, delta=5)        # 566.1 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 563.4 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 555.96 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 557.1 before MOD-energy 0.5.0; 5 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 532.3 before the consultation staff (DEC-2026-12-21-04); 528.0 before the Corps' expansion, option C (DEC-2026-12-20-02); 521.5 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 496.2 before G6's option D and the estate step (DEC-2026-12-18-01, -02); 482.7 before the December 17 bookings (#723: DEC-2026-12-17-01, -03, -04); 452.8 before the education booking (stage I step I-4); 423.3 before batch 10 (the B3 guard, option B, DEC-2026-12-08-05); 734.7 before R07-R17 stage 2 batches 7-9 (P4's trims); 724.7 before batch 5 (the decided items); 678.2 before batch 4 (the states at 90%, DEC-2026-12-04-09); 708.1 before batch 3's C7 (R07-R17 stage 2); 615.3 before M1 A (DEC-2026-12-05-15); 606.7 before the queued bookings' restorations (DEC-2026-12-01-18); DEC-2026-11-15-11's $586B, plus the status rule, plus work's booking (602.7 before it), less CLI-1's step-down (614.0 before it), plus I1 A (604.5 before it)
        before = HF.paths()
        for y in W:     # the rest of the plan's gap before the booking, plus health's first call
            rest = float(before[y]["agenda_gf_primary_bn"]) - HF.need_path(HF.seam())[y]["booked"]
            self.assertAlmostEqual(paths[y], rest + calls[y] + WORK_BOOKING[y] + IMM1_ONBUDGET[y] + SS1_DONUT.get(y, 0.0) + HLT1E.get(y, 0.0) + R22.get(y, 0.0) + A3[y] + RESTORATIONS[y] + M1A[y] + B3C[y] + B3B.get(y, 0.0) + B5[y] + B79[y] + B10.get(y, 0.0) + EDU[y] + DEC17[y] + DEC18[y] + DEC19[y] + DEC20[y] + DEC21[y] + DEC22[y] + OPTC[y] + E050[y] + E060[y] + E070[y] + E080[y], delta=6, msg=y)
        # with the streams from FY2030 and the steps from 2031, health's own sources exceed its need before 2035
        self.assertTrue(all(calls[y] < 0 for y in range(2030, 2035)))

    def test_transition_options(self):
        t = HB.transition_options()
        o = t["options"]
        self.assertEqual(o["endpoint"]["collected_window"], 0)
        booked = sum(self.fin["before_endpoint"][y] for y in range(2031, 2036))      # 'waves', at the rounded steps
        self.assertAlmostEqual(booked, o["waves"]["collected_window"], delta=0.1 * booked)
        self.assertLess(o["waves"]["collected_window"], o["full"]["collected_window"])
        self.assertGreater(o["waves"]["collected_window"], 0)
        for y in range(2031, 2035):
            self.assertLess(t["moved_share"][y], 1)
        self.assertEqual(t["moved_share"][2035], 1)


if __name__ == "__main__":
    unittest.main()
