"""Regression checks for decimal headline precision and the unchanged revenue inputs."""
import unittest
import os as _os, sys as _sys
# Moved to models/tools/budget/engine/ (stage H step H4). The shared input readers (inputs.py, scenarios.py) stay in
# models/tools/, which the household model also reads; run-all.sh copies them beside this file in build/.
_TOOLS = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
if not _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "inputs.py")) and _TOOLS not in _sys.path:
    _sys.path.append(_TOOLS)
from inputs import money_sum, read


class LedgerPrecision(unittest.TestCase):
    def test_decimal_boundaries(self):
        self.assertEqual(money_sum([5.98, .005]), 5.99)
        self.assertEqual(money_sum([-5.98, -.005]), -5.99)
        self.assertEqual(money_sum([.1, .2, -.3]), 0)

    def test_input_order_does_not_change_headline(self):
        rows = [r for r in read('ledger-revenue.csv')
                if r['in_base'].lower() == 'yes' and r['channel'] == 'General fund' and r['id'] != 'CXP']
        # MR6's figure comes from the transportation model (model:MR6, -0.1253 trillion, each act's window:
        # JCT's 24.4% of $513.4B gross; -0.1283 at 25% until DEC-2026-11-12-08).
        self.assertEqual([r['id'] for r in rows if r['mid'].startswith('model:')], ['MR6'])
        values = [r['mid'] if r['id'] != 'MR6' else -0.1253 for r in rows]
        # 5.99 until Oct 26; the $150-by-2037 carbon price (Espen, Oct 26) raises the CX offset from -0.38 to -0.49;
        # 5.88 until MR6, Moving America's 25% offset, was booked on the general fund as CX (transportation review F-1);
        # 5.75 until HX, the health plan's exclusion revenue ($5.22T), was booked (care review F-4);
        # 10.97 until part 6's federal-coverage correction took HX to $4.84T (budget B6 item 7);
        # 10.58 until the CX and MR6 offsets took JCT's 24.4% rate in place of 25% (DEC-2026-11-12-08);
        # 10.6 until the immigration booking added E-Verify's on-budget revenue (IMM-EV, +0.0233) and the H-1B
        # fee's tax offset (IF1T, -0.0037) as base-revenue rows (immigration review step 5);
        # 10.91 until the health financing booking added package E's rows (HCU, the fold-in's HCW to HCH, HEC and HEX,
        # HS1 to HS4) and moved H1a into the base (DEC-2026-11-15-09 to -24): +9.73;
        # 20.64 until the streams started in FY2030 and the household contribution stepped with the waves from 2031
        # (DEC-2026-11-16-01, -02): +2.83;
        # 23.44 after the work booking added the UI tax offset (LAB-11T, a loss), income tax on wage insurance (LAB-18T)
        # and civil penalties (LAB-2P) as base-revenue rows: -0.027 + 0.0016 + 0.0004 = -0.025;
        # 23.42 after the democratic renewal booking added G8P, the IRS yield lagged with the hiring pace
        # (DEC-2026-11-18-14), a base-revenue row of -0.0161;
        # 23.19 after H1a's row kept only the general fund's share, its FY2030-35 years going to Medicare's HI fund
        # (DEC-2026-11-16-02; financing audit part D, item 1): 0.492 to 0.256;
        # 23.15 after R22 booked G31P, the decided taxes' FY2030 first-year timing (DEC-2026-12-01-02), a base-revenue row of -0.0361;
        # 23.16 after the carbon fee moved to January 2031 (DEC-2026-12-02-05): CX loses FY2030's offset, -0.306 to -0.295;
        # 22.40 after M1 A (DEC-2026-12-05-15) put G1 at JCT's score on CBO's current-law corporate base (1.65 to 1.02)
        # and G5's buyback half at JCT's (0.40 to 0.27): -0.76;
        # 22.38 after the education booking's revenue row, the $500 credit for dependent students (EDU-5.05, -0.02);
        # 22.25 after the HS3-G6 joint re-estimate (DEC-2026-12-17-04): G6 restated (+0.0036), GX (-0.0005), the rates
        # at death (G6D, +0.2203) and HS3 on gains realized in life (HS3L, -0.3484): -0.125;
        # 22.12 with a flat $150,000 per-person floor (DEC-2026-12-18-01 as first recorded): G6 0.7036 to 0.5728, GX (+0.0196), G6D 0.2203 to
        # 0.1995: -0.130 (that floor never merged);
        # 21.97 with option D in its place (DEC-2026-12-18-01): G6 0.444, GX -0.4566, G6D 0.1546, the spouse's deferral
        # and the home cap included: -0.28 against the re-estimate;
        # 21.96 after #730's review fixed D's pricing (DEC-2026-12-18-01: the home cap portable as the floor is, the
        # $1M band read on the phased-out exemption): G6 0.4397, GX -0.456, G6D 0.152: -0.006 (21.97 before)
        # 21.97 with C3A's payments and their offset rebooked on MOD-energy 0.3.0: C3A 0.167, CXA -0.0407
        # 21.87 with MOD-energy 0.5.0 (C3A 0.041, CXA -0.01: +0.02)
        # 21.86 with MOD-energy 0.7.0 (C3A 0.029, CXA -0.0071: -0.03)
        # 21.89 with MOD-energy 0.6.0 (C3A 0.062, CXA -0.0151: +0.02)
        # 21.85 with option C (Espen, December 24, 2026; MOD-energy 0.4.0, BAAJA in every case, the standard on sales):
        # C3A 0.015, CXA -0.0037: -0.115
        self.assertEqual(money_sum(values), 21.86)
        self.assertEqual(money_sum(reversed(values)), 21.86)


if __name__ == '__main__':
    unittest.main()
