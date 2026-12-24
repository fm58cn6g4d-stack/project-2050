#!/usr/bin/env python3
"""test_ledger.py: reconciliation and identity tests for the account-level ledger (R24.2).

Role: the acceptance checks of the full-budget brief that the first build can meet
(`dossiers/foundations/fair-financing/notes/federal-budget-integration.md`, "Interface and
acceptance"): detailed lines reconcile to annual totals with named bridges; revenue/spending/deficit
identities hold; decade flows add up; the booked plan's itemized changes add to the plan's totals;
nothing is spread silently. Status: R24.3b (policy-to-account allocations; the OMB-to-CBO account crosswalk; outcome ids on groups). Standard library only.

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
ADJ_OUT = BL.adjustment_split(BASE)[1]   # {(outlay category, year): higher outlays}, ADJ-S1 and ADJ-S2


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
        whole-federal report uses: rev_total less the receipt adjustments (ADJ-T1, ADJ-T2)."""
        rec = L.total([l for l in L.lines("receipt")])
        adj_rec, _ = BL.adjustment_split(BASE)
        for y in range(BL.HIST_FIRST, BL.PROJ_LAST + 1):
            self.assertAlmostEqual(rec[y], (BASE[y]["rev_total"] - adj_rec.get(y, 0.0)) * 1000, delta=0.01,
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

    def test_snap_cost_share_bridges(self):
        """ADJ-S1 and ADJ-S2 (the farm bill's SNAP cost-share delay) are other mandatory outlays in FY2028 and FY2029."""
        t = {l["line_id"]: l["values"] for l in L.lines("outlay", "bridge")}
        for i, y, v in (("S1", 2028, 5640), ("S2", 2029, 5630)):
            line = t["BRIDGE-ADJ-%s-OUT_OTHER_MANDATORY" % i]
            self.assertEqual({yy for yy, x in line.items() if x}, {y})
            self.assertAlmostEqual(line[y], v, delta=0.01)


class Identities(unittest.TestCase):
    def test_deficit_identity_every_year(self):
        """Ledger outlays less ledger receipts = the adopted deficit plus the adjustment column, and
        outlays less net interest = primary outlays, every year FY2010-2036."""
        hist = by_cat_year(L.lines("outlay", "actual"))
        proj = by_cat_year(L.lines("outlay", "current_law_projection"))
        br = by_cat_year(L.lines("outlay", "bridge"))
        rec = L.total(L.lines("receipt"))
        _, adj_out = BL.adjustment_split(BASE)
        for y in range(BL.HIST_FIRST, BL.PROJ_LAST + 1):
            src = hist if y <= BL.HIST_LAST else proj
            by = {c: src.get((c, y), 0.0) + br.get((c, y), 0.0) for c in D.CATS_OUT}
            outlays = sum(by.values())
            self.assertAlmostEqual(outlays - rec[y], (BASE[y]["deficit"] + BASE[y]["adj_deficit"]) * 1000,
                                   delta=0.05, msg="FY%d" % y)
            self.assertAlmostEqual(outlays - by["out_net_interest"],
                                   (BASE[y]["out_primary"] + sum(v for (c, yy), v in adj_out.items() if yy == y)) * 1000,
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
        """Outlays as booked are the outlay lines plus the credits shown as lower receipts (DEC-2026-12-02-03, -04);
        receipts as booked are the other receipt lines. So the deficit is the booked deficit in every year."""
        out = L.total(L.plan_lines("policy_outlay"))
        recs = L.plan_lines("policy_receipt")
        moved = L.total([l for l in recs if L.reclassified(l)])
        rec = L.total([l for l in recs if not L.reclassified(l)])
        self.assertLess(moved.get(2035, 0), -10000)           # FAM-1's part offsetting tax liability, among others
        for y in range(BL.PROJ_FIRST, BL.PLAN_LAST + 1):
            p = self.paths[y]
            self.assertAlmostEqual(out.get(y, 0) - moved.get(y, 0), float(p["primary_outlay_change_bn"]) * 1000,
                                   delta=0.05, msg="FY%d" % y)
            self.assertAlmostEqual(rec.get(y, 0), float(p["revenue_change_bn"]) * 1000, delta=0.05, msg="FY%d" % y)

    def test_whole_federal_plan_minus_current_law(self):
        with open(os.path.join(ROOT, "models", "data", "whole-federal-budget.csv"), newline="") as f:
            wf = {int(r["year"]): r for r in csv.DictReader(f) if r["scenario"] == "plan_minus_current_law"}
        out = L.total(L.plan_lines("policy_outlay"))
        moved = L.total([l for l in L.plan_lines("policy_receipt") if L.reclassified(l)])
        for y in wf:
            self.assertAlmostEqual(out.get(y, 0) - moved.get(y, 0), float(wf[y]["primary_spending_bn"]) * 1000, delta=0.05)

    def test_allocations_explicit_and_bounded(self):
        """Every allocation row names a CBO account line, a proposed new account, a receipt category or UNALLOCATED,
        with a basis; every allocated plan row has an account (or category); every unallocated row carries its own
        reason, never the generic one."""
        stems = {l["line_id"][:-4] for l in L.lines("outlay", "current_law_projection")}
        new = BL.read_new_accounts()
        recs = {"REC-" + c.upper() for c in D.CATS_REV}
        for (pid, kind), rows in BL.read_policy_accounts().items():
            for r in rows:
                self.assertTrue(r["basis"].strip(), r)
                # an outlay row may name a receipt category: a credit shown as lower receipts (DEC-2026-12-02-03, -04)
                ok = {"outlay": stems | set(new) | recs, "receipt": recs}[kind] | {BL.UNALLOCATED}
                self.assertIn(r["account_line"], ok, r)
                if r["account_line"] != BL.UNALLOCATED:
                    self.assertTrue(0 < float(r["share"]) <= 1, r)
        for l in L.plan_lines():
            if l["residual_flag"] == "0":
                self.assertTrue(l["account_id"], l["line_id"])
                self.assertTrue(l["note"].strip(), l["line_id"])
            else:
                self.assertTrue(l["line_id"].endswith("-UNALLOCATED"), l["line_id"])
                self.assertTrue(l["note"].startswith("Not allocated: ") and len(l["note"]) > 40, l["line_id"])

    def test_every_line_adds_back_to_the_audit_line(self):
        """Per booked line and year, the allocated and unallocated parts add to the line in the audit exactly
        (to the $1,000 rounding of the files): nothing is dropped, doubled or spread."""
        vals = BL.audit_lines(BL.AUDIT)
        parts = collections.defaultdict(float)
        for l in L.plan_lines():
            for y, v in l["values"].items():
                if L.reclassified(l):     # a booked outlay shown as lower receipts: it adds back to the outlay line
                    parts[(l["policy_id"], "outlay", y)] -= v
                else:
                    parts[(l["policy_id"], l["kind"][7:], y)] += v
        n = 0
        for label, v in vals.items():
            pid = BL._policy_id(label)
            for kind, key in (("outlay", "out"), ("receipt", "rec")):
                for y in range(BL.PROJ_FIRST, BL.PLAN_LAST + 1):
                    self.assertAlmostEqual(parts.get((pid, kind, y), 0.0), v[key][y] * 1000, delta=0.01,
                                           msg="%s %s FY%d" % (pid, kind, y))
                    n += 1
        self.assertGreater(n, 5000)

    def test_savings_follow_their_programs_split(self):
        """A saving booked against a program's line (settlement S17 holds CLI-1 at its FY2037 level in FY2038-39) is
        allocated on that program's own split, so it never pushes one of the program's accounts below zero while
        another keeps money it should give up (Codex's P2 on #562): S17's rows name CLI-1's targets at CLI-1's shares,
        and on each target CLI-1 plus S17 keeps CLI-1's sign in every year."""
        rows = BL.read_policy_accounts()
        split = lambda pid: sorted((r["account_line"], r["share"]) for r in rows[(pid, "outlay")])  # noqa: E731
        self.assertEqual(split("SETTLEMENT-S17"), split("CLI-1"))
        net = collections.defaultdict(float)
        for l in L.plan_lines():
            if l["policy_id"] in ("CLI-1", "SETTLEMENT-S17"):
                for y, v in l["values"].items():
                    net[(l["account_id"], y)] += v
        cli1 = {(l["account_id"], y): v for l in L.plan_lines() if l["policy_id"] == "CLI-1" for y, v in l["values"].items()}
        bad = {k: (round(v), round(cli1.get(k, 0.0))) for k, v in net.items()
               if abs(v) > 1 and cli1.get(k, 0.0) * v < 0}
        self.assertEqual(bad, {})

    def test_component_allocations_follow_the_engine(self):
        """A line split by components lists every component of fiscal-components.csv, and each component's
        allocated part is the line times the component's share of the engine's path that year (HLT-7's states'
        payment, FY2040, as the check)."""
        comps = collections.defaultdict(set)
        for (pid, kind), rows in BL.read_policy_accounts().items():
            for r in rows:
                if r["component"] and not r["component"].startswith("line:"):
                    comps[pid].add(r["component"])
        for pid, cs in comps.items():
            self.assertEqual(cs, set(BL.component_paths(pid)), pid)
        paths = BL.component_paths("HLT-7")
        st = {l["account_id"]: l["values"] for l in L.plan_lines("policy_outlay") if l["policy_id"] == "HLT-7"}
        line = sum(p[2040] for p in paths.values())
        self.assertAlmostEqual(st["NEW-HHS-PLAN-STATE-PAYMENTS"][2040] / 1000, paths["states-payment"][2040], delta=0.01)
        self.assertLess(st["NEW-HHS-PLAN-STATE-PAYMENTS"][2040], 0)          # offsetting receipts: negative outlays
        self.assertGreater(line, 3000)

    def test_receipts_go_to_the_five_categories(self):
        """Receipt changes sit on the adopted baseline's receipt categories (or stay unallocated); outlay changes
        never do."""
        for l in L.plan_lines("policy_receipt"):
            if l["residual_flag"] == "0":
                self.assertIn(l["mod_category"], D.CATS_REV, l["line_id"])
                self.assertEqual(l["bea_category"], "receipts", l["line_id"])
        for l in L.plan_lines("policy_outlay"):
            self.assertNotIn(l["mod_category"], D.CATS_REV, l["line_id"])

    def test_new_accounts_are_labeled_and_used(self):
        """Each proposed new account has its kind, function, agency, category and basis; a new part of an existing
        account names a real federal account that CBO projects only as discretionary; every one is used."""
        new = BL.read_new_accounts()
        keys = {L.account_key(l) for l in L.lines("outlay", "current_law_projection")}
        used = {l["account_id"] for l in L.plan_lines() if l["account_id"].startswith("NEW-")}
        for k, a in new.items():
            self.assertTrue(k.startswith("NEW-"), k)
            self.assertIn(a["new_kind"], ("new_program", "new_mandatory_part"), k)
            for f in ("function", "subfunction", "agency", "title", "basis", "mod_category"):
                self.assertTrue(a[f].strip(), (k, f))
            self.assertIn(a["mod_category"], D.CATS_OUT, k)
            if a["new_kind"] == "new_mandatory_part":
                self.assertIn(a["federal_account"] + ":discretionary", keys, k)
                self.assertNotIn(a["federal_account"] + ":mandatory", keys, k)
            else:
                self.assertEqual(a["federal_account"], "", k)
            self.assertIn(k, used, k + " is never used")

    def test_coverage_floor(self):
        """R24.3's coverage, as a guard against a silent loss of allocations: share of the plan's gross outlay
        pieces on an account (existing or proposed), FY2035 and FY2040, and of its receipt pieces on a category."""
        for y, out_floor, rec_floor in ((2035, 0.85, 0.9), (2040, 0.85, 0.9)):
            got = collections.defaultdict(float)
            for l in L.plan_lines():
                got[(l["kind"], l["residual_flag"])] += abs(l["values"].get(y, 0.0))
            for kind, floor in (("policy_outlay", out_floor), ("policy_receipt", rec_floor)):
                share = got[(kind, "0")] / (got[(kind, "0")] + got[(kind, "1")])
                self.assertGreater(share, floor, "%s FY%d: %.3f" % (kind, y, share))


class Groups(unittest.TestCase):
    def test_multi_account_programs(self):
        """R24.3's program groups: the programs the plan changes most, several spanning accounts."""
        gs = collections.defaultdict(list)
        for g in L.groups():
            gs[g["group_id"]].append(g)
        for gid in ("PRG-MEDICAID", "PRG-MEDICARE", "PRG-ACA-PREMIUM-CREDITS", "PRG-SNAP", "PRG-CHILD-TAX-CREDIT",
                    "PRG-HOUSING-ASSISTANCE", "PRG-CHILD-CARE-EARLY-ED", "PRG-PELL", "PRG-UNEMPLOYMENT", "PRG-SSI",
                    "PRG-CLEAN-ENERGY", "PRG-IMMIGRATION", "PRG-NATIONAL-HEALTH-PLAN"):
            self.assertIn(gid, gs)
        self.assertGreater(sum(1 for v in gs.values() if len(v) > 1), 8)

    def test_medicare_group_is_cbos_category(self):
        """The Medicare group is CBO's Medicare category, every year FY2027-2036 (intragovernmental lines net)."""
        w = {"%s:%s" % (g["federal_account"], g["bea_category"]): float(g["share"]) for g in L.groups()
             if g["group_id"] == "PRG-MEDICARE"}
        tot = collections.defaultdict(float)
        for l in L.lines("outlay", "current_law_projection"):
            k = L.account_key(l)
            if k in w:
                for y, v in l["values"].items():
                    tot[y] += v * w[k]
        for y in range(2027, 2037):
            self.assertAlmostEqual(tot[y], BASE[y]["out_medicare_net"] * 1000, delta=0.01 * BASE[y]["out_medicare_net"] * 1000, msg="FY%d" % y)


    def test_medicare_group_history_nets_its_receipts(self):
        """The group's OMB history carries the trust funds' offsetting receipts (premiums, federal contributions), so
        FY2025, the last recorded year, matches the baseline's net Medicare and history is not shown gross."""
        import build_explorer as BE
        d = BE.explorer_data()
        yrs = d["meta"]["years"]
        by = {a[0]: a for a in d["accounts"]}
        g = [x for x in d["groups"] if x["id"] == "PRG-MEDICARE"][0]
        def tot(y):
            i = yrs.index(y)
            return sum(sh * (by[k][8][i] or 0) for k, sh in g["members"] if k in by)
        self.assertAlmostEqual(tot(2025), BASE[2025]["out_medicare_net"] * 1000, delta=0.01 * BASE[2025]["out_medicare_net"] * 1000)
        for y in range(2010, 2025):
            self.assertLess(tot(y), BASE[y]["out_medicare_net"] * 1000 * 1.05, msg="FY%d shown gross" % y)

    def test_allocations_keep_the_booked_category(self):
        """An allocated outlay keeps the category it is booked under: a row for one component of a line split into
        components (fiscal-components.csv) keeps that component's own category; a whole-line row keeps one of the
        policy's booked categories (fiscal-profiles.csv, or its components'). The target account's type must not move
        money between mandatory and discretionary without a booking change (#550; reviewer follow-up, R24.3b)."""
        booked, comp_cat = collections.defaultdict(set), {}
        for f, key in (("fiscal-profiles.csv", "id"), ("fiscal-components.csv", "owner")):
            with open(os.path.join(ROOT, "models", "data", "inputs", f)) as fh:
                for r in csv.DictReader(fh):
                    booked[r[key]].add(r["cat"])
                    if f == "fiscal-components.csv":
                        comp_cat[(r["owner"], r["component"])] = r["cat"]
        with open(os.path.join(ROOT, "models", "data", "budget", "accounts", "policy-layer.csv")) as fh:
            target = {r["line_id"]: r["mod_category"] for r in csv.DictReader(fh)
                      if r["kind"] == "policy_outlay" and r["residual_flag"] != "1"}
        checked, bad = 0, []
        for (pid, kind), rows in BL.read_policy_accounts().items():
            if kind != "outlay":
                continue
            for r in rows:
                cat = target.get("PLAN-%s-%s" % (pid, r["account_line"]))
                if r["account_line"] == BL.UNALLOCATED or cat is None:
                    continue
                want = {comp_cat[(pid, r["component"])]} if (pid, r["component"]) in comp_cat else booked.get(pid)
                if want:
                    checked += 1
                    if cat not in want:
                        bad.append((pid, r["component"], r["account_line"], cat, sorted(want)))
        self.assertEqual(bad, [])
        self.assertGreater(checked, 50)

    def test_outcome_ids(self):
        """outcome_id holds outcomes from charter/outcomes.md (several separated by ';', or blank); the programs and
        footprints the insights note names have groups."""
        import re
        with open(os.path.join(ROOT, "charter", "outcomes.md")) as f:
            ids = set(re.findall(r"^\| (OUT-\d\d) \|", f.read(), re.M))
        self.assertIn("OUT-01", ids)
        gs = collections.defaultdict(set)
        for g in L.groups():
            outs = [o for o in g["outcome_id"].split(";") if o]
            self.assertTrue(set(outs) <= ids, g)
            gs[g["group_id"]].add(g["outcome_id"])
        self.assertEqual({k: v for k, v in gs.items() if len(v) > 1}, {})      # one outcome set per group
        for gid in ("PRG-WIC", "PRG-LIHEAP", "PRG-HEAD-START", "PRG-TANF", "PRG-CDC", "PRG-NIH", "PRG-NSF", "PRG-FEMA-DRF",
                    "PRG-CORPS-CIVIL-WORKS", "PRG-PUBLIC-MEDIA", "PRG-USF", "PRG-EOIR"):
            self.assertIn(gid, gs)
        for oid in ("OUT-01", "OUT-03", "OUT-04", "OUT-05", "OUT-06", "OUT-07", "OUT-09", "OUT-10", "OUT-12"):
            self.assertEqual(gs["PRG-FOOTPRINT-" + oid], {oid})

    def test_out05_lines_map_each_account_once(self):
        """DEC-2026-12-01-19: disaster relief (FEMA's Disaster Relief Fund), the Corps of Engineers and LIHEAP have their
        own lines under OUT-05. The lines are the groups tagged OUT-05 other than its footprint: no account (with its
        BEA category) is in two of them, so nothing is counted twice when the lines are added, and every account of the
        OUT-05 footprint is in exactly one line, so tracking stays whole."""
        lines = collections.defaultdict(list)
        footprint = set()
        for g in L.groups():
            if "OUT-05" not in g["outcome_id"].split(";"):
                continue
            key = "%s:%s" % (g["federal_account"], g["bea_category"])
            if g["group_id"] == "PRG-FOOTPRINT-OUT-05":
                footprint.add(key)
            else:
                lines[key].append(g["group_id"])
        self.assertEqual({k: v for k, v in lines.items() if len(v) != 1}, {})
        self.assertEqual(sorted(footprint - set(lines)), [])
        named = {gid for v in lines.values() for gid in v}
        self.assertTrue({"PRG-FEMA-DRF", "PRG-CORPS-CIVIL-WORKS", "PRG-LIHEAP", "PRG-OUT05-OTHER"} <= named, named)
        self.assertEqual(lines["070-0702:discretionary"], ["PRG-FEMA-DRF"])
        self.assertEqual(lines["075-1502:discretionary"], ["PRG-LIHEAP"])

    def test_groups_name_real_accounts(self):
        """A group's members are ledger accounts or proposed new accounts the plan uses; shares below 1 split an
        account shared with other programs and must say so with a source."""
        keys = {L.account_key(l) for l in L.lines()} | {L.account_key(l) for l in L.plan_lines("policy_outlay")
                                                        if l["account_id"].startswith("NEW-")}
        for g in L.groups():
            if float(g["share"]) < 1:
                self.assertRegex(g["basis"], r"share", g)
            self.assertIn("%s:%s" % (g["federal_account"], g["bea_category"]), keys, g)
            self.assertTrue(0 < float(g["share"]) <= 1, g)
            self.assertTrue(g["basis"].strip(), g)


class Crosswalk(unittest.TestCase):
    """R24.3b: the OMB-to-CBO account crosswalk (crosswalk.csv) joins history to projection where the sources number a
    program differently. It only re-keys and splits OMB history lines; it moves no money between years or categories."""
    @classmethod
    def setUpClass(cls):
        cls.spine = BL.cbo_lines()
        cls.raw = BL.omb_lines(BL.OMB_OUTLAYS, "outlay") + BL.omb_lines(BL.OMB_BA, "budget_authority")
        cls.hist = BL.apply_crosswalk(cls.spine, cls.raw)
        cls.rows = L.crosswalk()

    def test_every_share_set_sums_to_one(self):
        from decimal import Decimal
        sets = collections.defaultdict(Decimal)
        for r in self.rows:
            self.assertTrue(Decimal(0) < Decimal(r["share"]) <= 1, r)
            sets[r["omb_account"]] += Decimal(r["share"])
        self.assertTrue(sets)
        self.assertEqual({k: v for k, v in sets.items() if v != 1}, {})

    def test_rows_are_sourced_and_keep_the_bea_category(self):
        cbo = {BL._key(l) for l in self.spine}
        omb = {BL._key(l) for l in self.raw}
        for r in self.rows:
            self.assertIn(r["rule"], {"same-main-account", "same-title", "merge", "split"}, r)
            self.assertTrue(r["basis"].strip() and "OMB-DB-FY2027" in r["source"] and "CBO-51142" in r["source"], r)
            self.assertEqual(r["omb_account"].split(":")[1], r["cbo_account"].split(":")[1], r)
            self.assertIn(r["omb_account"], omb, r)
            self.assertIn(r["cbo_account"], cbo, r)
            if r["rule"] == "same-main-account":
                self.assertEqual(r["omb_account"].split(":")[0][-4:], r["cbo_account"].split(":")[0][-4:], r)

    def test_moves_no_money_between_years_or_categories(self):
        """Totals by measure, baseline category, function and year are the same, to the $1,000, with the crosswalk and
        without it; every split line's parts add back to the line exactly."""
        from decimal import Decimal
        def tot(lines):
            t = collections.defaultdict(Decimal)
            for l in lines:
                for y in BL.YEARS:
                    v = l["FY%d" % y]
                    if v != "":
                        t[(l["kind"], l["mod_category"], l["function"], y)] += Decimal(v)
            return {k: v for k, v in t.items() if v}
        self.assertEqual(tot(self.hist), tot(self.raw))
        self.assertGreater(len(self.hist), len(self.raw))      # the NIH split adds lines

    def test_named_programs_run_unbroken(self):
        """NIH (the group, outlays and budget authority) within 5% from FY2025 to FY2026; and each named account,
        which OMB and CBO number differently, has both an FY2025 and an FY2026 amount within 25% of each other:
        NIH's largest institutes, AmeriCorps' operating expenses, the NLRB, IMLS's grants, VA's compensation and
        pensions."""
        import build_explorer as BE
        d = BE.explorer_data()
        Y, by = d["meta"]["years"], {a[0]: a for a in d["accounts"]}
        i25, i26 = Y.index(2025), Y.index(2026)
        g = [x for x in d["groups"] if x["id"] == "PRG-NIH"][0]
        for col in (8, 9):
            v25 = sum(sh * (by[k][col][i25] or 0) for k, sh in g["members"])
            v26 = sum(sh * (by[k][col][i26] or 0) for k, sh in g["members"])
            self.assertLess(abs(v26 / v25 - 1), 0.05, (col, v25, v26))
        for k in ("075-0849:discretionary", "075-0885:discretionary", "075-0843:discretionary", "075-0872:discretionary",
                  "485-2728:discretionary", "420-0100:discretionary", "474-0300:discretionary", "036-0102:mandatory"):
            v25, v26 = by[k][8][i25], by[k][8][i26]
            self.assertTrue(v25 and v26, k)
            self.assertTrue(0.75 <= v26 / v25 <= 1.25, (k, v25, v26))

    def test_unmatched_are_listed_and_not_crosswalked(self):
        un = L.unmatched()
        self.assertTrue(un)
        joined = {r["omb_account"] for r in self.rows} | {r["cbo_account"] for r in self.rows}
        for r in un:
            self.assertNotIn(r["account_key"], joined, r)
            self.assertIn(r["kind"], {"program_account", "receipt_or_pseudo_account", "net_interest"})
        # NIH's institutes all carry history now (the diabetes program's mandatory money, 075-0884, is a CBO line only)
        self.assertFalse([r for r in un if r["account_key"].startswith("075-08") and r["account_key"].endswith(":discretionary")])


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
            # the outlay adjustments (ADJ-S1, ADJ-S2) are bridges here and sit outside out_total
            target = (BASE[y]["out_total"] + sum(v for (c, yy), v in ADJ_OUT.items() if yy == y)) * 1000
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
        # with the interest change, the all-accounts plan is the whole-federal report's booked plan, once the credits
        # shown as lower receipts on CBO's convention (DEC-2026-12-02-03, -04) are counted back as the outlays the
        # budget model books
        with open(os.path.join(ROOT, "models", "data", "whole-federal-budget.csv"), newline="") as f:
            wf = {int(r["year"]): r for r in csv.DictReader(f) if r["scenario"] == "plan_minus_current_law"}
        moved = L.total([l for l in L.plan_lines("policy_receipt") if L.reclassified(l)])
        for i, y in enumerate(Y):
            if y in wf:
                s = sum((a[10][i] or 0) for a in d["accounts"] if a[10]) + d["unallocated_plan"][i] + d["plan_interest_change"][i]
                self.assertAlmostEqual(s - moved.get(y, 0), float(wf[y]["total_spending_bn"]) * 1000, delta=20, msg="FY%d" % y)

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

    def test_groups_filter_by_outcome(self):
        """The page carries each group's outcomes and the outcome list, so it can narrow groups to one outcome."""
        self.assertIn('id="outcome"', self.page)
        listed = {o[0] for o in self.data["outcomes"]}
        self.assertTrue({"OUT-01", "OUT-12"} <= listed)
        out05 = [g["id"] for g in self.data["groups"] if "OUT-05" in g["outcomes"]]
        self.assertIn("PRG-FEMA-DRF", out05)
        self.assertNotIn("PRG-NIH", out05)

    def test_crosswalked_history_is_shown_with_its_source(self):
        self.assertIn("075-9915:discretionary", [r[0] for r in self.data["crosswalk"]["075-0849:discretionary"]])


if __name__ == "__main__":
    unittest.main(verbosity=1)
