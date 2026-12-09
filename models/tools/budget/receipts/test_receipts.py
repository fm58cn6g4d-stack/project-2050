#!/usr/bin/env python3
"""test_receipts.py: the checks on receipts by source and the tax expenditure layer (R24.6).

Role: run-all.sh step 8h5 and the PR checks. Status: current, R24.6. Standard library only.

  * CBO's revenue file is the pinned copy, and it matches Espen's upload of the workbook (publication 51138) on every
    line this layer uses;
  * the lines add up to CBO's own subtotals and categories, and CBO's categories here equal the data layer's;
  * the stored lines add up **exactly** to the adopted baseline's five receipt categories (as fiscal-baseline.csv
    stores them) in every year FY2026-2056, and to total receipts within the baseline's own rounding;
  * the tax expenditure layer is JCT's Table 1, parsed whole, every item flagged never-in-totals, and no file here adds
    it to a receipt figure;
  * item 7's four tax candidates are each priced or closed with a reason;
  * the committed files are what build_receipts.py writes.
"""
import csv, hashlib, io, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, BUDGET)
import build_receipts as R  # noqa: E402
import build_data  # noqa: E402
import data  # noqa: E402

OUT = R.OUT


def read(name):
    with open(os.path.join(OUT, name), newline="") as f:
        return list(csv.DictReader(f))


def milli(s):
    """A stored three-decimal figure as an integer number of thousandths, exactly."""
    neg = s.startswith("-")
    a, b = s.lstrip("-").split(".")
    v = int(a) * 1000 + int(b.ljust(3, "0")[:3])
    return -v if neg else v


class Sources(unittest.TestCase):
    def test_pinned(self):
        self.assertEqual(R.sha256(R.CBO_REV), R.CBO_REV_SHA256)
        self.assertEqual(R.sha256(R.CBO_XLSX), R.CBO_XLSX_SHA256)
        with open(os.path.join(os.path.dirname(R.CBO_XLSX), "SHA256SUMS")) as f:
            sums = f.read()
        self.assertIn(R.CBO_XLSX_SHA256 + "  51138-2026-02-Revenue.xlsx", sums)

    def test_upload_agrees(self):
        """Every CBO figure a line uses equals the uploaded workbook's (tables 1, 4 and 5), FY2026-2036."""
        V = R.cbo_revenue()
        want = {  # (sheet, row label as CBO prints it, nth match) -> variable
            ("1. Revenue Projections", "Individual income taxes"): "rev_individual_income",
            ("1. Revenue Projections", "Corporate income taxes"): "rev_corporate_income",
            ("1. Revenue Projections", "Customs duties"): "rev_customs",
            ("1. Revenue Projections", "Federal Reserve remittances"): "rev_fed_reserve",
            ("1. Revenue Projections", "Estate and gift taxes"): "rev_estate_gift",
            ("1. Revenue Projections", "Miscellaneous fees and fines"): "rev_misc_fees",
            ("1. Revenue Projections", "Excise taxes"): "rev_excise",
            ("4. Payroll Tax Revenues", "Social Security"): "rev_payroll_ss",
            ("4. Payroll Tax Revenues", "Medicare"): "rev_payroll_medicare",
            ("4. Payroll Tax Revenues", "Unemployment insurance"): "rev_payroll_ui",
            ("4. Payroll Tax Revenues", "Railroad Retirement"): "rev_payroll_railroad",
            ("4. Payroll Tax Revenues", "Other retirement"): "rev_payroll_other_retire",
            ("5. Excise Tax Revenues", "Total highway taxes"): "rev_excise_hwy_total",
            ("5. Excise Tax Revenues", "Total aviation taxes"): "rev_excise_avn_total",
            ("5. Excise Tax Revenues", "Stock Buybacks"): "rev_excise_stock_buybacks",
            ("5. Excise Tax Revenues", "Tobacco"): "rev_excise_tobacco",
            ("5. Excise Tax Revenues", "Alcohol"): "rev_excise_alcohol",
            ("5. Excise Tax Revenues", "Other"): "rev_excise_other",
        }
        sheets = {}
        n = 0
        for (sheet, label), var in want.items():
            rows = sheets.setdefault(sheet, build_data.xlsx_rows(R.CBO_XLSX, sheet))
            hdr = next(r for r in rows if r and any(str(c).strip() == "2036" for c in r if c is not None))
            col = {int(str(c).strip()): i for i, c in enumerate(hdr) if c is not None and str(c).strip().isdigit()}
            row = next(r for r in rows if r and (r[0] or "").strip() == label)   # the first: dollars, not % of GDP
            for y in R.CBO_YEARS:
                self.assertAlmostEqual(float(row[col[y]]), V[var][y], places=6, msg="%s FY%d" % (var, y))
                n += 1
        self.assertEqual(n, len(want) * 11)


class Lines(unittest.TestCase):
    def test_cbo_subtotals(self):
        V = R.cbo_revenue()
        for tot, parts in R.SUBTOTALS.items():
            for y in R.CBO_YEARS:
                self.assertAlmostEqual(sum(V[p][y] for p in parts), V[tot][y], delta=0.001 * len(parts) + 1e-9,
                                       msg="%s FY%d" % (tot, y))
        # each line variable used once, and every category covered
        self.assertEqual(len({l[4] for l in R.LINES}), len(R.LINES))
        self.assertEqual({l[1] for l in R.LINES}, set(R.CATS))

    def test_cbo_categories_are_the_layers(self):
        """CBO's revenue file and the data layer's ten-year file give the same categories, FY2027-2036."""
        V = R.cbo_revenue()
        for cat, vars_ in R.CBO_CATEGORY.items():
            layer = data.cbo_series(cat)
            for y in range(2027, 2037):
                self.assertAlmostEqual(sum(V[v][y] for v in vars_), layer[y], delta=0.0025, msg="%s FY%d" % (cat, y))

    def test_unrounded_split_is_exact(self):
        vals, _, base = R.split()
        for cat in R.CATS:
            for y in R.YEARS:
                s = sum(vals[l[0]][y] for l in R.LINES if l[1] == cat)
                self.assertAlmostEqual(s, base[y][cat], delta=1e-9 * max(1.0, abs(base[y][cat])))

    def test_stored_lines_sum_exactly_to_the_five_categories(self):
        """The receipts by source add up to fiscal-baseline.csv's five receipt columns, to the last digit, every year."""
        rows = read("by-source.csv")
        with open(os.path.join(R.ROOT, "models", "data", "fiscal-baseline.csv"), newline="") as f:
            fb = {int(r["year"]): r for r in csv.DictReader(f)}
        for cat in R.CATS:
            for y in R.YEARS:
                s = sum(milli(r["FY%d" % y]) for r in rows if r["category"] == cat)
                self.assertEqual(s, milli("%.3f" % float(fb[y][cat])), msg="%s FY%d" % (cat, y))
        for y in R.YEARS:   # and total receipts, within the baseline's own rounding of five categories
            s = sum(milli(r["FY%d" % y]) for r in rows)
            self.assertLessEqual(abs(s - milli("%.3f" % float(fb[y]["rev_total"]))), 3, msg="total FY%d" % y)

    def test_after_fy2036_mix_held(self):
        rows = {r["line_id"]: r for r in read("by-source.csv")}
        base = data.adopted_baseline()
        for l in R.LINES:
            s36 = float(rows[l[0]]["FY2036"]) / base[2036][l[1]]
            s56 = float(rows[l[0]]["FY2056"]) / base[2056][l[1]]
            self.assertAlmostEqual(s36, s56, delta=2e-5 if abs(base[2056][l[1]]) > 100 else 1e-3, msg=l[0])

    def test_bridges_named(self):
        for b in read("bridges.csv"):
            y = int(b["year"])
            if y > 2036:
                self.assertEqual(b["kind"], "fy2036_mix_held")
            elif y == 2026:
                self.assertEqual(b["kind"], "fy2026_actuals")
            else:   # FY2027-2036 the adopted categories are CBO's own, less its detail lines' rounding
                n = sum(1 for l in R.LINES if l[1] == b["category"])
                self.assertIn(b["kind"], ("none", "cbo_detail_rounding"))
                self.assertLessEqual(abs(float(b["bridge"])), 0.001 * n + 1e-6, msg="%s FY%d" % (b["category"], y))


class TaxExpenditures(unittest.TestCase):
    rows = read("tax-expenditures.csv")
    # JCT's own row whose total does not equal its years (Table 1 prints 0.8 for 2025-29 over FY2027-29 values of
    # [2], 0.2, 0.5 corporate and 0.8 individual in FY2026): kept as JCT printed it
    JCT_TOTAL_AS_PRINTED = {"Clean electricity production credit"}

    def test_parsed_whole(self):
        self.assertEqual(len(self.rows), 181)
        self.assertEqual(len({r["label"] for r in self.rows if r["function"] != "Commerce and Housing"}) > 100, True)
        funcs = {r["function"] for r in self.rows}
        self.assertEqual(funcs, set(R.FUNCTIONS))
        for r in self.rows:
            self.assertTrue(r["label"] and r["label"][0].isupper(), r["id"] + " " + r["label"])
            self.assertNotIn("...", r["label"])

    def test_rows_add_up(self):
        for r in self.rows:
            if r["label"] in self.JCT_TOTAL_AS_PRINTED or "negligible" in r["flags"] or "in_other_provisions" in r["flags"]:
                continue
            s = sum(float(r[k]) for k in r if k.startswith(("corp_fy", "ind_fy")))
            tol = 0.06 * 10 + (0.5 if "under_0.05" in r["flags"] else 0)
            self.assertAlmostEqual(s, float(r["total_fy2025_29"]), delta=tol, msg=r["id"] + " " + r["label"])

    def test_known_items(self):
        """The figures the budget scan quotes from the same table (3-budget-scan.md part A, FY2029)."""
        by = {r["label"]: r for r in self.rows}
        f29 = lambda lab: round(float(by[lab]["ind_fy2029"]) + float(by[lab]["corp_fy2029"]), 1)
        self.assertEqual(f29("Net exclusion of pension contributions and earnings: Defined contribution plans"), 301.9)
        self.assertEqual(f29("Reduced rates of tax on dividends and long-term capital gains"), 252.1)
        self.assertEqual(f29("Exclusion of capital gains at death"), 84.2)
        self.assertEqual(f29("Deduction for qualified business income"), 80.8)
        self.assertEqual(f29("Deduction for mortgage interest on owner-occupied residences"), 54.9)
        self.assertEqual(f29("Deferral of gain on like-kind exchanges"), 10.8)
        self.assertEqual(f29("Exclusion of gain from certain small business stock"), 5.9)
        self.assertEqual(float(by["Exclusion of employer contributions for health care, health insurance premiums, and "
                                   "long-term care insurance premiums"]["ind_fy2029"]), 281.1)

    def test_never_in_totals(self):
        self.assertTrue(all(r["never_in_totals"] == "yes" for r in self.rows))
        self.assertTrue(all(r["category"] in ("rev_individual", "rev_corporate", "rev_corporate+rev_individual", "none")
                            for r in self.rows))
        # the receipts file carries no tax expenditure line, and its total is the baseline's, not receipts plus forgone
        ids = {r["line_id"] for r in read("by-source.csv")}
        self.assertFalse(any(i.startswith("JCT") for i in ids))


class Item7(unittest.TestCase):
    def test_candidates(self):
        rows = {r["id"]: r for r in read("item7-tax-candidates.csv")}
        self.assertEqual(sorted(rows), ["C6", "C7", "C8", "C9"])
        for r in rows.values():
            self.assertTrue(r["status"] and r["basis"])
            self.assertGreaterEqual(float(r["residual_fy2040"]), 0.0)
            self.assertLessEqual(float(r["residual_fy2040_low"]), float(r["residual_fy2040"]))
        self.assertEqual(float(rows["C7"]["residual_fy2040"]), 0.0)
        self.assertAlmostEqual(R.QBI_BELOW_SHARE, 23.4 / 60.3, places=9)
        self.assertAlmostEqual(float(rows["C9"]["residual_fy2040"]),
                               round(R.QBI_BELOW_SHARE * float(rows["C9"]["te_fy2040"]), 1), delta=0.11)


    def test_readme_figures(self):
        """The README's table quotes the file (FY2040, $B)."""
        rows = {r["id"]: r for r in read("item7-tax-candidates.csv")}
        with open(os.path.join(OUT, "README.md")) as f:
            text = f.read()
        for cid, keys in (("C6", ("booked_fy2040", "residual_fy2040")), ("C8", ("booked_fy2040", "residual_fy2040")),
                          ("C9", ("residual_fy2040", "residual_fy2040_low"))):
            for k in keys:
                self.assertIn(rows[cid][k], text, "%s %s" % (cid, k))


class Current(unittest.TestCase):
    def test_committed_files_current(self):
        for name, text in R.build().items():
            with open(os.path.join(OUT, name)) as f:
                self.assertEqual(f.read(), text, name + " is stale: run build_receipts.py")


if __name__ == "__main__":
    unittest.main(verbosity=1)
