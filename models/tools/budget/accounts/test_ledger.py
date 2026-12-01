#!/usr/bin/env python3
"""test_ledger.py: reconciliation and identity tests for the account-level ledger (R24.2).

Role: the acceptance checks of the full-budget brief that the first build can meet
(`dossiers/foundations/fair-financing/notes/federal-budget-integration.md`, "Interface and
acceptance"): detailed lines reconcile to annual totals with named bridges; revenue/spending/deficit
identities hold; decade flows add up; the booked plan's itemized changes add to the plan's totals;
nothing is spread silently. Status: first build. Standard library only.

  python3 models/tools/budget/accounts/test_ledger.py
"""
import collections, csv, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build_ledger as BL   # noqa: E402
import ledger as L         # noqa: E402
import data as D           # noqa: E402

ROOT = BL.ROOT
MILLION = 1.0              # tolerance in $ millions where a match is exact up to the sources' rounding
BASE = D.adopted_baseline()


def by_cat_year(rows):
    return L.total(rows, by="mod_category")


class Build(unittest.TestCase):
    def test_committed_files_follow_from_inputs(self):
        files = BL.build()
        for name, text in files.items():
            with open(os.path.join(BL.OUT_DEFAULT, name)) as f:
                self.assertEqual(f.read(), text, name + " is stale: run build_ledger.py")

    def test_line_ids_unique_and_schema_columns(self):
        ls = L.lines()
        self.assertEqual(len({l["line_id"] for l in ls}), len(ls))
        self.assertEqual(list(ls[0].keys())[:len(BL.COLUMNS)], BL.COLUMNS)
        for l in ls:
            self.assertIn(l["status"], {"actual", "current_law_projection", "bridge"}, l["line_id"])
            self.assertEqual(l["unit"], "USD_million_nominal")
            self.assertEqual(l["residual_flag"] == "1", l["status"] == "bridge", l["line_id"])

    def test_source_key_needs_cbo_category(self):
        """Codex on #533: (date, tin, disc_or_mand) repeats 99 times in CBO's file; with category it is unique."""
        with open(BL.CBO_FILE, newline="") as f:
            rows = list(csv.DictReader(f))
        without = collections.Counter((r["date"], r["tin"], r["disc_or_mand"]) for r in rows)
        withcat = collections.Counter((r["date"], r["tin"], r["disc_or_mand"], r["category"]) for r in rows)
        self.assertEqual(sum(1 for n in without.values() if n > 1), 99)
        self.assertEqual(max(withcat.values()), 1)
        self.assertEqual(len(L.lines("outlay", "current_law_projection")), 1979)

    def test_receipt_pseudo_accounts_keep_their_own_key(self):
        """CBO's receipt and placeholder lines are keyed by their full code: unrelated programs that share
        an agency-and-account prefix never merge into one account (Codex on #544: 020-9992)."""
        by_key = collections.defaultdict(set)
        for l in L.lines("outlay", "current_law_projection"):
            by_key[L.account_key(l)].add(l["account_id"])
            parts = l["account_id"].split("-")
            if parts[2] != "0" or parts[1] == "9999":
                self.assertEqual(l["federal_account"], "", l["line_id"])
        merged = {k: v for k, v in by_key.items() if len({c[:8] + c[8:].split("-")[1] for c in v}) > 1}
        self.assertFalse(merged, merged)
        self.assertNotIn("020-9992:mandatory", by_key)

    def test_actuals_and_projections_never_share_a_line(self):
        for l in L.lines():
            ys = set(l["values"])
            if l["status"] == "actual":
                self.assertTrue(ys <= set(range(BL.HIST_FIRST, BL.HIST_LAST + 1)), l["line_id"])
            if l["status"] == "current_law_projection":
                self.assertTrue(ys <= set(range(BL.PROJ_FIRST, BL.PROJ_LAST + 1)), l["line_id"])


class Projection(unittest.TestCase):
    """CBO's account lines against the adopted baseline, FY2026-2036."""
    def test_accounts_alone_equal_the_baseline_fy2027_2036(self):
        acc = by_cat_year(L.lines("outlay", "current_law_projection"))
        for y in range(2027, 2037):
            for c in D.CATS_OUT:
                self.assertAlmostEqual(acc[(c, y)], BASE[y][c] * 1000, delta=MILLION, msg="%s FY%d" % (c, y))

    def test_no_outlay_bridge_after_fy2026(self):
        for l in L.lines("outlay", "bridge"):
            if l["line_id"].startswith("BRIDGE-FY2026"):
                self.assertEqual(set(l["values"]), {2026}, l["line_id"])

    def test_fy2026_bridge_is_the_monthly_budget_review(self):
        """FY2026: accounts plus the named bridge equal the preliminary actual; the bridge in total is
        the MBR's outlays ($7,395.986B) less CBO's February projection ($7,448.619B)."""
        acc = by_cat_year(L.lines("outlay", "current_law_projection"))
        br = by_cat_year(L.lines("outlay", "bridge"))
        for c in D.CATS_OUT:
            self.assertAlmostEqual(acc[(c, 2026)] + br[(c, 2026)], BASE[2026][c] * 1000, delta=0.01)
        total = sum(br[(c, 2026)] for c in D.CATS_OUT)
        self.assertAlmostEqual(total, (7395.986 - 7448.619) * 1000, delta=MILLION)

    def test_discretionary_budget_authority(self):
        T = D.by_year("cbo-ten-year")
        ba = L.total([l for l in L.lines("budget_authority", "current_law_projection")
                      if l["bea_category"] == "discretionary"], by="cbo_category")
        for y in range(2026, 2037):
            self.assertAlmostEqual(ba[("Defense", y)], T[y]["proj_disc_defense_ba_timing_adj"] * 1000, delta=2)
            self.assertAlmostEqual(ba[("Nondefense", y)], T[y]["proj_disc_nondefense_ba_timing_adj"] * 1000, delta=2)


class Receipts(unittest.TestCase):
    def test_receipts_with_bridges_equal_the_reports(self):
        """CBO's receipts, the FY2026 actuals bridge and the tariff bridges give the receipts the
        whole-federal report uses: rev_total less adj_deficit."""
        rec = L.total([l for l in L.lines("receipt")])
        for y in range(BL.HIST_FIRST, BL.PROJ_LAST + 1):
            self.assertAlmostEqual(rec[y], (BASE[y]["rev_total"] - BASE[y]["adj_deficit"]) * 1000, delta=0.01,
                                   msg="FY%d" % y)
        with open(os.path.join(ROOT, "models", "data", "whole-federal-budget.csv"), newline="") as f:
            wf = {int(r["year"]): float(r["revenue_bn"]) for r in csv.DictReader(f) if r["scenario"] == "current_law"}
        for y in range(2029, 2037):   # that report reads fiscal-baseline.csv, rounded to $1 million
            self.assertAlmostEqual(rec[y], wf[y] * 1000, delta=MILLION)

    def test_tariff_bridges(self):
        t = {l["line_id"]: l["values"] for l in L.lines("receipt", "bridge")}
        t1 = t["BRIDGE-ADJ-T1-REV_CUSTOMS"]
        self.assertAlmostEqual(sum(t1[y] for y in range(2027, 2037)), -650000, delta=MILLION)
        self.assertEqual({y for y, v in t["BRIDGE-ADJ-T2-REV_CUSTOMS"].items() if v}, {2027})
        self.assertAlmostEqual(t["BRIDGE-ADJ-T2-REV_CUSTOMS"][2027], -36000, delta=0.01)


class Identities(unittest.TestCase):
    def test_deficit_identity_every_year(self):
        """Ledger outlays less ledger receipts = the adopted deficit plus the adjustment column, and
        outlays less net interest = primary outlays, every year FY2010-2036."""
        hist = by_cat_year(L.lines("outlay", "actual"))
        proj = by_cat_year(L.lines("outlay", "current_law_projection"))
        br = by_cat_year(L.lines("outlay", "bridge"))
        rec = L.total(L.lines("receipt"))
        for y in range(BL.HIST_FIRST, BL.PROJ_LAST + 1):
            src = hist if y <= BL.HIST_LAST else proj
            by = {c: src.get((c, y), 0.0) + br.get((c, y), 0.0) for c in D.CATS_OUT}
            outlays = sum(by.values())
            self.assertAlmostEqual(outlays - rec[y], (BASE[y]["deficit"] + BASE[y]["adj_deficit"]) * 1000,
                                   delta=0.05, msg="FY%d" % y)
            self.assertAlmostEqual(outlays - by["out_net_interest"], BASE[y]["out_primary"] * 1000,
                                   delta=0.05, msg="FY%d" % y)

    def test_decade_flows_add(self):
        """A ten-year total is the sum of the years (FY2027-2036); stocks are never summed here."""
        proj = L.total(L.lines("outlay", "current_law_projection"))
        dec = sum(proj[y] for y in range(2027, 2037))
        self.assertAlmostEqual(dec, sum(BASE[y]["out_total"] for y in range(2027, 2037)) * 1000, delta=10 * MILLION)

    def test_reconciliation_table_closes(self):
        for r in L.reconciliation():
            self.assertLess(abs(float(r["difference"])), 0.01, r)


class History(unittest.TestCase):
    """OMB's account history against CBO's historical categories (the adopted baseline's history)."""
    def setUp(self):
        self.br = by_cat_year(L.lines("outlay", "bridge"))
        self.hist = by_cat_year(L.lines("outlay", "actual"))

    def share(self, cats, y, of=None):
        """The bridge on cats as a share of the baseline's outlays in cats (or in `of`)."""
        b = sum(self.br.get((c, y), 0.0) for c in cats)
        return abs(b) / sum(BASE[y][c] * 1000 for c in (of or cats))

    def test_total_gap_within_0_6_percent(self):
        for y in range(BL.HIST_FIRST, BL.HIST_LAST + 1):
            self.assertLess(self.share(D.CATS_OUT, y), 0.006, "FY%d" % y)

    def test_discretionary_social_security_interest_close(self):
        for y in range(BL.HIST_FIRST, BL.HIST_LAST + 1):
            for c in ("out_disc_defense", "out_disc_nondefense"):
                self.assertLess(self.share([c], y), 0.002, "%s FY%d" % (c, y))
            for c in ("out_social_security", "out_net_interest"):
                self.assertLess(self.share([c], y), 0.0005, "%s FY%d" % (c, y))

    def test_health_seam_nets_out(self):
        """Before FY2025 CBO's historical Medicare category holds CHIP and marketplace subsidies
        (categories.csv, the known seam): the two health bridges offset within 0.3% of total outlays."""
        for y in range(BL.HIST_FIRST, BL.HIST_LAST + 1):
            self.assertLess(self.share(["out_medicare_net", "out_health_other"], y, of=D.CATS_OUT), 0.003, "FY%d" % y)

    def test_omb_database_total(self):
        """OMB's account rows add to OMB's own total outlays (Historical Table 3.2), FY2010-2025,
        within $2 billion (the table and the database round separately)."""
        tot = L.total(L.lines("outlay", "actual"))
        t32 = {int(r["year"]): float(r["outlays"]) for r in D.table("omb-outlays-by-function") if r["level"] == "total"}
        for y in range(BL.HIST_FIRST, BL.HIST_LAST + 1):
            self.assertAlmostEqual(tot[y] / 1000, t32[y], delta=2.0, msg="FY%d" % y)


class Plan(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "models", "data", "recovery-budget-paths.csv"), newline="") as f:
            self.paths = {int(r["year"]): r for r in csv.DictReader(f) if r["case"] == "mixed"}

    def test_itemized_plan_adds_to_the_booked_plan(self):
        out = L.total(L.plan_lines("policy_outlay"))
        rec = L.total(L.plan_lines("policy_receipt"))
        for y in range(BL.PROJ_FIRST, BL.PLAN_LAST + 1):
            p = self.paths[y]
            self.assertAlmostEqual(out.get(y, 0), float(p["primary_outlay_change_bn"]) * 1000, delta=0.05, msg="FY%d" % y)
            self.assertAlmostEqual(rec.get(y, 0), float(p["revenue_change_bn"]) * 1000, delta=0.05, msg="FY%d" % y)

    def test_whole_federal_plan_minus_current_law(self):
        with open(os.path.join(ROOT, "models", "data", "whole-federal-budget.csv"), newline="") as f:
            wf = {int(r["year"]): r for r in csv.DictReader(f) if r["scenario"] == "plan_minus_current_law"}
        out = L.total(L.plan_lines("policy_outlay"))
        for y in wf:
            self.assertAlmostEqual(out.get(y, 0), float(wf[y]["primary_spending_bn"]) * 1000, delta=0.05)

    def test_allocations_explicit_and_bounded(self):
        stems = {l["line_id"][:-4]: l for l in L.lines("outlay", "current_law_projection")}
        share = collections.defaultdict(float)
        with open(BL.POLICY_ACCOUNTS, newline="") as f:
            for r in csv.DictReader(f):
                self.assertIn(r["account_line"], stems, r)
                self.assertTrue(r["basis"].strip(), r)
                share[r["policy_id"]] += float(r["share"])
        self.assertTrue(all(0 < s <= 1 + 1e-12 for s in share.values()), share)
        for l in L.plan_lines():
            if l["residual_flag"] == "0":
                self.assertTrue(l["account_id"], l["line_id"])
            else:
                self.assertTrue(l["line_id"].endswith("-UNALLOCATED"), l["line_id"])
        # every line's parts add back to the line: allocated + unallocated shares = 1
        parts = collections.defaultdict(float)
        for l in L.plan_lines("policy_outlay"):
            parts[l["policy_id"]] += float(l["allocation_share"])
        self.assertTrue(all(abs(s - 1) < 1e-9 for s in parts.values()))


class Groups(unittest.TestCase):
    def test_groups_name_real_accounts(self):
        keys = {L.account_key(l) for l in L.lines()}
        for g in L.groups():
            self.assertIn("%s:%s" % (g["federal_account"], g["bea_category"]), keys, g)
            self.assertTrue(0 < float(g["share"]) <= 1, g)
            self.assertTrue(g["basis"].strip(), g)


class Explorer(unittest.TestCase):
    """The page shows the ledger: committed page = generator output; the all-accounts total is the
    baseline; nothing is fetched from outside the page."""
    @classmethod
    def setUpClass(cls):
        import build_explorer as BE, tempfile
        cls.BE = BE
        with tempfile.TemporaryDirectory() as d:
            cls.data = BE.build(os.path.join(d, "x.html"))
            with open(os.path.join(d, "x.html")) as f:
                cls.page = f.read()

    def test_committed_page_is_current(self):
        with open(self.BE.OUT) as f:
            self.assertEqual(f.read(), self.page, "account-explorer.html is stale: run build_explorer.py")

    def test_no_external_requests(self):
        import re
        self.assertFalse(re.search(r'(src|href)="(https?:)?//', self.page))
        self.assertNotIn("fetch(", self.page)

    def test_all_accounts_total_is_the_baseline(self):
        d, Y = self.data, self.data["meta"]["years"]
        for i, y in enumerate(Y):
            s = sum(a[8][i] or 0 for a in d["accounts"]) + sum(b["v"][i] or 0 for b in d["bridges"])
            target = BASE[y]["out_total"] * 1000
            self.assertLess(abs(s - target), 2e-4 * target, "FY%d: %s against %s" % (y, s, target))

    def test_category_and_function_slices_match_the_ledger(self):
        """A category or function filter on the page sums slices, never whole split accounts (Codex on
        #544): the page's slices by category and by function equal the ledger's lines, every year."""
        d, Y = self.data, self.data["meta"]["years"]
        page = collections.defaultdict(float)
        for a in d["accounts"]:
            sl = a[12] or [[a[4][0], a[6][0], a[8], a[9], a[10]]]
            for f, c, out, ba, plan in sl:
                for i, y in enumerate(Y):
                    page[("cat", c, y)] += out[i] or 0
                    page[("fn", f, y)] += out[i] or 0
        for key, by in (("cat", "mod_category"), ("fn", "function")):
            for status in ("actual", "current_law_projection"):
                led = L.total(L.lines("outlay", status), by=by)
                for (k, y), v in led.items():
                    self.assertLess(abs(page[(key, k, y)] - v), 300, "%s %s FY%d" % (key, k, y))
        # Codex's example: Medicare's category in FY2030 is $1.356T, not the $2.28T of whole split accounts
        self.assertAlmostEqual(page[("cat", "out_medicare_net", 2030)], BASE[2030]["out_medicare_net"] * 1000, delta=300)

    def test_agency_is_the_accounts_own(self):
        """Every account CBO projects carries CBO's agency for that account, not one guessed from the
        Treasury agency code (Codex on #544: 020-0501, the LSC payment, is not Treasury's)."""
        own = {}
        for l in L.lines("outlay", "current_law_projection"):
            own.setdefault(L.account_key(l), l["agency"])
        for a in self.data["accounts"]:
            if a[0] in own:
                self.assertEqual(a[2], own[a[0]], a[0])

    def test_plan_on_page_is_the_booked_plan(self):
        d, Y = self.data, self.data["meta"]["years"]
        out = L.total(L.plan_lines("policy_outlay"))
        for i, y in enumerate(Y):
            if y < BL.PROJ_FIRST:
                continue
            s = sum((a[10][i] or 0) for a in d["accounts"] if a[10]) + (d["unallocated_plan"][i] or 0)
            self.assertAlmostEqual(s, out.get(y, 0), delta=20, msg="FY%d" % y)
        # with the interest change, the all-accounts plan is the whole-federal report's booked plan
        with open(os.path.join(ROOT, "models", "data", "whole-federal-budget.csv"), newline="") as f:
            wf = {int(r["year"]): r for r in csv.DictReader(f) if r["scenario"] == "plan_minus_current_law"}
        for i, y in enumerate(Y):
            if y in wf:
                s = sum((a[10][i] or 0) for a in d["accounts"] if a[10]) + d["unallocated_plan"][i] + d["plan_interest_change"][i]
                self.assertAlmostEqual(s, float(wf[y]["total_spending_bn"]) * 1000, delta=20, msg="FY%d" % y)

    def test_usaspending_is_detail_only(self):
        """USASpending's gross figures sit beside the accounts, never in a ledger line or a total:
        no ledger or plan line cites it, and the page keeps it in its own block."""
        for l in L.lines() + L.plan_lines():
            self.assertNotIn("USASPENDING", l["source_id"].upper(), l["line_id"])
        usa = self.data["usaspending"]
        self.assertTrue(usa)
        for fa, rows in usa.items():
            self.assertTrue(all(2017 <= r[0] <= 2026 for r in rows), fa)
        # gross exceeds net: USASpending's FY2025 gross outlays are above OMB's FY2025 budget outlays
        with open(self.BE.USASPENDING, newline="") as f:
            gross25 = sum(float(r["gross_outlays"]) for r in csv.DictReader(f) if r["fiscal_year"] == "2025")
        self.assertGreater(gross25, L.total(L.lines("outlay", "actual"))[2025])

    def test_every_group_member_is_on_the_page(self):
        keys = {a[0] for a in self.data["accounts"]}
        for g in self.data["groups"]:
            for k, _ in g["members"]:
                self.assertIn(k, keys)


if __name__ == "__main__":
    unittest.main(verbosity=1)
