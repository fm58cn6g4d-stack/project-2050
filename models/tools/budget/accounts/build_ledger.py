#!/usr/bin/env python3
"""build_ledger.py: the account-level federal budget ledger (R24.2, option B).

Role: writes the versioned, machine-readable ledger of federal spending by budget account, with
recorded history and CBO's current-law projection, the named bridges that tie it to the adopted
baseline (MOD-budget), and the Project 2050 policy layer. Status: first build (R24.2), December 2026.
Standard library only. Read the outputs with `ledger.py`; the method is in `README.md`.

Spine: CBO's *Spending Projections, by Budget Account*, February 2026 baseline (publication 51142),
FY2026-2036, one line per (account `tin`, discretionary or mandatory, CBO `category`). History:
OMB's public budget database (FY2027 Budget, April 2026), actual years FY2010-2025, outlays and
budget authority by account. Receipts: the adopted baseline's five receipt categories. Bridges:
FY2026 preliminary actuals, the tariff adjustments ADJ-T1 and ADJ-T2 (receipts), the farm bill's SNAP
cost-share delay ADJ-S1 and ADJ-S2 (other mandatory outlays), and the gap between OMB's
account history and CBO's historical categories. Every bridge is a named line with
`residual_flag` = 1; nothing is spread over accounts. The account crosswalk (`crosswalk.csv`, R24.3b) sets
`series_account` on OMB history lines where OMB and CBO number a program differently, splitting a line by
shares where one OMB account became several CBO accounts; it moves no money between years or categories.

  python3 models/tools/budget/accounts/build_ledger.py                    # write to models/data/budget/accounts/
  python3 models/tools/budget/accounts/build_ledger.py --out DIR          # write somewhere else
  python3 models/tools/budget/accounts/build_ledger.py --check            # compare with the committed files
  ... --audit FILE   the recovery-budget audit to itemize the plan from (default: the committed copy)
"""
import argparse, collections, csv, hashlib, io, json, os, re, sys
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, BUDGET)
import data as D            # noqa: E402  the budget data layer's loader (adopted baseline, categories)
import build_data as B      # noqa: E402  its stdlib xlsx reader

VERSION = "0.3.0"


COVERAGE_YEARS = (2030, 2035, 2040)


def coverage(plan):
    """The share of the booked plan placed by account (CONTRACT.md part 5), by year: each policy-layer piece counted
    at its absolute value, placed (on an existing or proposed account, or a receipt category) against all pieces.
    {"FY2030": {"outlays": share, "receipts": share}, ...}, to four places."""
    out = {}
    for y in COVERAGE_YEARS:
        got = collections.defaultdict(float)
        for l in plan:
            v = l.get("FY%d" % y) or "0"
            got[(l["kind"], l["residual_flag"] == "1")] += abs(float(v))
        out["FY%d" % y] = {k: round(got[(kind, False)] / max(got[(kind, False)] + got[(kind, True)], 1e-9), 4)
                           for k, kind in (("outlays", "policy_outlay"), ("receipts", "policy_receipt"))}
    return out


def unplaced(plan):
    """[(policy_id, kind)] of booked lines with no piece placed by account in any year FY2026-2056."""
    placed, seen = set(), set()
    for l in plan:
        k = (l["policy_id"], l["kind"].replace("policy_", ""))
        if l["line_id"].endswith(RECLASSIFIED):     # a credit shown as lower receipts is still the outlay line, placed
            k = (k[0], "outlay")
        seen.add(k)
        if l["residual_flag"] != "1":
            placed.add(k)
    return sorted(seen - placed)


def model_version():
    """MOD-budget's version, read from run.py without importing it: the manifest pins the model the ledger was
    built against (accounts/CONTRACT.md, part 2), so a version step without a rebuild fails test_contract.py."""
    with open(os.path.join(HERE, "..", "run.py"), encoding="utf-8") as f:
        m = re.search(r"MODEL_ID, VERSION, STATUS = '([^']+)', '([^']+)'", f.read())
    return {"id": m.group(1), "version": m.group(2)}
DATA = os.path.join(ROOT, "models", "data")
OUT_DEFAULT = os.path.join(DATA, "budget", "accounts")
CBO_FILE = os.path.join(DATA, "cbo", "budget_spending_detail_annual_fy_2026-02.csv")
OMB_OUTLAYS = os.path.join(DATA, "budget", "omb", "outlays_fy2027.xlsx")
OMB_BA = os.path.join(DATA, "budget", "omb", "budauth_fy2027.xlsx")
AUDIT = os.path.join(ROOT, "legacy", "sources", "recovery-budget-audit.csv")
POLICY_ACCOUNTS = os.path.join(OUT_DEFAULT, "policy-accounts.csv")
CROSSWALK = os.path.join(OUT_DEFAULT, "crosswalk.csv")
BREAK_FLOOR = 50.0                       # $ millions: the size at which an unmatched start or stop is listed
GROUPS = os.path.join(OUT_DEFAULT, "groups.csv")
# The OMB files as downloaded on 2026-12-01 from whitehouse.gov (supplemental materials, FY2027 Budget)
OMB_SHA256 = {
    "outlays_fy2027.xlsx": "d892f2247e6c1aed68414d3e4168f8b4ab97bcfc7acf82a6a449a3fcb1addb07",
    "budauth_fy2027.xlsx": "a8c0d0d93c70cac0d571194ba8a53aa8148ccdcc6eb4c78aa330ed94794e6d3f",
}

HIST_FIRST, HIST_LAST = 2010, 2025       # recorded actuals kept from OMB's database
PROJ_FIRST, PROJ_LAST = 2026, 2036       # CBO's account projection
PLAN_LAST = 2056                         # the plan's itemized changes run to the baseline's end
YEARS = list(range(HIST_FIRST, PROJ_LAST + 1))
UNIT = "USD_million_nominal"

CBO_CAT_CODE = {"Defense": "DEF", "Nondefense": "NDF", "Other Spending": "OTH", "Offsetting receipts": "OFR",
                "Net Interest": "NIN", "Medicare": "MCR", "Social Security": "SSC", "Medicaid": "MCD"}
# Accounts CBO counts in its marketplace and CHIP lines (cbo-ten-year: proj_mand_chip,
# proj_mand_premium_tax_credits): CHIP, the refundable premium tax credit and risk-adjustment payments.
HEALTH_OTHER_ACCOUNTS = {"075-0515", "020-0949", "075-5733"}

COLUMNS = ["line_id", "kind", "status", "legal_status", "source_id", "source_vintage", "basis", "unit",
           "price_basis", "sign", "account_id", "federal_account", "series_account", "bea_category", "cbo_category",
           "mod_category", "function", "subfunction", "agency", "bureau", "title", "on_off_budget",
           "policy_id", "allocation_share", "residual_flag", "note"] + ["FY%d" % y for y in YEARS]


def mod_category_cbo(r):
    """The adopted baseline's category for one line of CBO's account file (exact; tested every year)."""
    c, fa = r["category"], r["tin"][:8]
    if c == "Social Security":
        return "out_social_security"
    if c == "Medicare" or (c == "Offsetting receipts" and r["subfunction_code"] == "571"):
        return "out_medicare_net"
    if c == "Medicaid" or fa in HEALTH_OTHER_ACCOUNTS:
        return "out_health_other"
    if c == "Defense":
        return "out_disc_defense"
    if c == "Nondefense":
        return "out_disc_nondefense"
    if c == "Net Interest":
        return "out_net_interest"
    return "out_other_mandatory"


def mod_category_omb(bea, subfunction, fed_account):
    """An approximate category for an OMB history line. CBO's historical categories are not defined
    by account, so the gap per category and year is a named bridge line (BRIDGE-HIST-...)."""
    if bea == "net_interest":
        return "out_net_interest"
    if bea == "discretionary":
        return "out_disc_defense" if subfunction.startswith("05") else "out_disc_nondefense"
    if subfunction.startswith("65"):
        return "out_social_security"
    if subfunction == "571":
        return "out_medicare_net"
    if fed_account == "075-0512" or fed_account[:8] in HEALTH_OTHER_ACCOUNTS:
        return "out_health_other"
    return "out_other_mandatory"


def federal_account_of_cbo(tin):
    """Agency plus main account (e.g. 075-0512), the key that joins CBO's projection to OMB's history.
    CBO's receipt and placeholder lines (transmittal code 8 or 9, or main account 9999) reuse one prefix
    for unrelated programs (020-9992 holds EPA fees and Medicare Part D receipts), so they keep their
    full code and are never merged by prefix (Codex on #544)."""
    parts = tin.split("-")
    if parts[2] != "0" or parts[1] == "9999":
        return ""
    return tin[:8]


def bea_of_cbo(r):
    if r["category"] == "Net Interest":
        return "net_interest"
    return r["disc_or_mand"].lower()


def fmt(x):
    """Millions, at most three decimals (the nearest $1,000), no trailing zeros."""
    if x is None:
        return ""
    d = Decimal(repr(round(x, 3))).quantize(Decimal("0.001"))
    s = format(d.normalize(), "f")
    return "0" if s in ("-0", "0") else s


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def blank_line(**kw):
    r = {c: "" for c in COLUMNS}
    r.update(basis="fiscal_year", unit=UNIT, price_basis="nominal", residual_flag="0")
    r.update(kw)
    return r


# ---------------------------------------------------------------- CBO projection (the spine)
def cbo_lines():
    """Two lines (outlays, budget authority) per (tin, disc_or_mand, category), FY2026-2036."""
    acc = collections.OrderedDict()
    with open(CBO_FILE, newline="") as f:
        for r in csv.DictReader(f):
            y = int(r["date"][2:])
            code = "D" if r["disc_or_mand"] == "Discretionary" else "M"
            stem = "CBO-%s-%s-%s" % (r["tin"], code, CBO_CAT_CODE[r["category"]])
            a = acc.get(stem)
            if a is None:
                a = acc[stem] = {"r": r, "out": {}, "ba": {}}
            if y in a["out"]:
                raise SystemExit("duplicate CBO key %s FY%d" % (stem, y))
            a["out"][y] = float(r["outlays"])
            a["ba"][y] = float(r["budget_authority"])
    lines = []
    for stem, a in acc.items():
        r, bea = a["r"], bea_of_cbo(a["r"])
        legal = ("baseline_extrapolation" if bea == "discretionary" else "permanent_law")
        common = dict(status="current_law_projection", legal_status=legal, source_id="CBO-51142",
                      source_vintage="2026-02", account_id=r["tin"], federal_account=federal_account_of_cbo(r["tin"]),
                      bea_category=bea, cbo_category=r["category"], mod_category=mod_category_cbo(r),
                      function=r["function_code"], subfunction=r["subfunction_code"], agency=r["agency"],
                      bureau=r["bureau"], title=r["title"],
                      on_off_budget="off" if r["off_budget"] else "on")
        for kind, key, sfx in (("outlay", "out", "OUT"), ("budget_authority", "ba", "BA")):
            ln = blank_line(line_id="%s-%s" % (stem, sfx), kind=kind,
                            sign="outlay_positive" if kind == "outlay" else "authority_positive", **common)
            for y, v in a[key].items():
                ln["FY%d" % y] = fmt(v)
            lines.append(ln)
    return lines


# ---------------------------------------------------------------- OMB history
def _omb_rows(path):
    name = os.path.basename(path)
    if sha256(path) != OMB_SHA256[name]:
        raise SystemExit("%s differs from the copy this builder was written for; review before updating" % name)
    rows = B.xlsx_rows(path)
    hdr = rows[0]
    return hdr, [dict(zip(hdr, [(c or "").strip() for c in r] + [""] * (len(hdr) - len(r)))) for r in rows[1:]]


def _slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:40].upper()


def omb_lines(path, kind):
    """One line per OMB account row (grant and nongrant parts summed), actual years FY2010-2025, in
    millions (OMB publishes thousands). Rows that are zero in every kept year are left out."""
    hdr, rows = _omb_rows(path)
    acc = collections.OrderedDict()
    for r in rows:
        bea = {"Discretionary": "discretionary", "Mandatory": "mandatory", "Net interest": "net_interest"}[r["BEA Category"]]
        tac = r["Treasury Agency Code"].zfill(3) if r["Treasury Agency Code"] else ""
        acct = r["Account Code"]
        ident = acct if acct else _slug(r["Account Name"])
        fed = "%s-%s" % (tac, acct) if tac and len(acct) == 4 else ""
        stem = "OMB-%s-%s-%s-%s-%s-%s" % (r["Agency Code"], r["Bureau Code"], ident, r["Subfunction Code"],
                                          {"discretionary": "D", "mandatory": "M", "net_interest": "I"}[bea],
                                          "OFF" if r["On- or Off- Budget"] == "Off-budget" else "ON")
        a = acc.get(stem)
        if a is None:
            a = acc[stem] = {"r": r, "bea": bea, "fed": fed, "v": collections.defaultdict(Decimal)}
        for y in range(HIST_FIRST, HIST_LAST + 1):
            raw = r.get(str(y), "")
            a["v"][y] += Decimal(raw) if raw not in ("", None) else Decimal(0)
    lines = []
    sfx = "OUT" if kind == "outlay" else "BA"
    for stem, a in acc.items():
        if all(v == 0 for v in a["v"].values()):
            continue
        r = a["r"]
        omb_id = "%s-%s-%s" % (r["Agency Code"], r["Bureau Code"], r["Account Code"]) if r["Account Code"] else ""
        ln = blank_line(line_id="%s-%s" % (stem, sfx), kind=kind, status="actual", legal_status="recorded_actual",
                        source_id="OMB-DB-FY2027-" + ("OUTLAYS" if kind == "outlay" else "BUDAUTH"),
                        source_vintage="2026-04", sign="outlay_positive" if kind == "outlay" else "authority_positive",
                        account_id=omb_id, federal_account=a["fed"], bea_category=a["bea"],
                        mod_category=mod_category_omb(a["bea"], r["Subfunction Code"], a["fed"]),
                        function=r["Subfunction Code"][:2] + "0", subfunction=r["Subfunction Code"],
                        agency=r["Agency Name"], bureau=r["Bureau Name"], title=r["Account Name"],
                        on_off_budget="off" if r["On- or Off- Budget"] == "Off-budget" else "on")
        for y, v in a["v"].items():
            ln["FY%d" % y] = format((v / 1000).normalize(), "f") if v else "0"
        lines.append(ln)
    return lines


# ---------------------------------------------------------------- the OMB-to-CBO account crosswalk
def _key(ln):
    """The explorer's account key: series (or federal) account plus BEA category (ledger.account_key)."""
    fa = ln["series_account"] or ln["federal_account"] or ln["account_id"] or ln["line_id"].rsplit("-", 1)[0]
    return "%s:%s" % (fa, ln["bea_category"])


def read_crosswalk(path=None):
    """crosswalk.csv as {omb key: [(cbo key, Decimal share, rule, basis, source)]}. Each OMB account's shares are in
    (0, 1] and add to exactly 1; a row never changes BEA category; every row has a basis and a source."""
    out = collections.OrderedDict()
    with open(path or CROSSWALK, newline="") as f:
        for r in csv.DictReader(f):
            sh = Decimal(r["share"])
            if not (0 < sh <= 1) or not r["basis"].strip() or not r["source"].strip():
                raise SystemExit("crosswalk.csv: bad share, basis or source: %s" % r)
            if r["omb_account"].split(":")[1] != r["cbo_account"].split(":")[1]:
                raise SystemExit("crosswalk.csv: a row changes BEA category: %s" % r)
            out.setdefault(r["omb_account"], []).append((r["cbo_account"], sh, r["rule"], r["basis"], r["source"]))
    for k, rows in out.items():
        if sum(x[1] for x in rows) != 1:
            raise SystemExit("crosswalk.csv: %s shares add to %s, not 1" % (k, sum(x[1] for x in rows)))
        if len({x[0] for x in rows}) != len(rows):
            raise SystemExit("crosswalk.csv: %s names a CBO account twice" % k)
    return out


def apply_crosswalk(spine, hist, xw=None):
    """OMB history lines, re-keyed by the crosswalk: a line of a crosswalked OMB account carries the CBO account it
    continues as in `series_account` (its own `federal_account` and `account_id` are kept); a split line becomes one
    line per CBO account, its amounts times the share, the last part taking the rounding so the parts add back to
    the line exactly. Category, function and years are the line's own, so no money moves between them."""
    xw = read_crosswalk() if xw is None else xw
    cbo_keys = {_key(l) for l in spine}
    hist_keys = {_key(l) for l in hist}
    bad = sorted({k for k in xw if k not in hist_keys} | {c for v in xw.values() for c, *_ in v if c not in cbo_keys})
    if bad:
        raise SystemExit("crosswalk.csv names accounts the ledger does not have: %s" % bad[:10])
    out = []
    for ln in hist:
        rows = xw.get(_key(ln))
        if not rows:
            out.append(ln)
            continue
        rows = sorted(rows, key=lambda x: (x[1], x[0]))         # the largest share last: it takes the rounding
        stem, sfx = ln["line_id"].rsplit("-", 1)
        done = {y: Decimal(0) for y in YEARS}
        for i, (cbo, sh, rule, basis, src) in enumerate(rows):
            part = dict(ln)
            acct = cbo.split(":")[0]
            part.update(series_account=acct, allocation_share=format(sh.normalize(), "f"),
                        note="Crosswalk (%s, share %s): continues as CBO's %s. %s. Source: %s"
                             % (rule, format(sh.normalize(), "f"), cbo, basis, src))
            if len(rows) > 1:
                part["line_id"] = "%s-XW-%s-%s" % (stem, acct, sfx)
            for y in YEARS:
                v = ln["FY%d" % y]
                if v == "":
                    continue
                if i == len(rows) - 1:
                    x = Decimal(v) - done[y]
                else:
                    x = (Decimal(v) * sh).quantize(Decimal("0.001"))
                    done[y] += x
                part["FY%d" % y] = fmt(float(x)) if x else "0"
            out.append(part)
    return out


def unmatched(spine, hist):
    """Accounts of at least $50M that start in FY2026 (CBO only) or stop after FY2025 (OMB only) once the crosswalk
    is applied, outlays: what the crosswalk does not (yet) join, listed rather than guessed."""
    def agg(lines, y):
        d = collections.OrderedDict()
        for l in lines:
            if l["kind"] != "outlay":
                continue
            e = d.setdefault(_key(l), {"l": l, "v": Decimal(0), "y": collections.defaultdict(Decimal)})
            for yy in (2024, 2025, 2026):
                if l["FY%d" % yy] != "":
                    e["y"][yy] += Decimal(l["FY%d" % yy])
            e["v"] = e["y"][y]
        return d
    c, h = agg(spine, 2026), agg(hist, 2025)
    # an account with budget authority but no outlays on the other side (new money not yet spent) is not a break
    keys = {"c": {_key(l) for l in spine}, "h": {_key(l) for l in hist}}
    rows = []
    for side, mine, other in (("projection_only", c, keys["h"]), ("history_only", h, keys["c"])):
        for k, e in mine.items():
            if k in other or abs(e["v"]) < Decimal(BREAK_FLOOR):
                continue
            l = e["l"]
            kind = ("net_interest" if l["bea_category"] == "net_interest" else
                    "receipt_or_pseudo_account" if (k.split(":")[0].count("-") > 1 or l["title"].lower().startswith(("receipt", "rcpt"))) else
                    "program_account")
            rows.append([side, k, kind, l["agency"], l["bureau"], l["title"],
                         fmt(float(e["y"][2024])) if side == "history_only" else "",
                         fmt(float(e["y"][2025])) if side == "history_only" else "",
                         fmt(float(e["y"][2026])) if side == "projection_only" else ""])
    rows.sort(key=lambda r: (r[0], -abs(float(r[7] or r[8] or 0)), r[1]))
    return ["side", "account_key", "kind", "agency", "bureau", "title", "FY2024", "FY2025", "FY2026"], rows


# ---------------------------------------------------------------- receipts and bridges
def _col(lines, kind, status=None):
    """{(mod_category, year): millions} over lines of one kind (and status)."""
    s = collections.defaultdict(float)
    for ln in lines:
        if ln["kind"] != kind or (status and ln["status"] != status):
            continue
        for y in YEARS:
            v = ln["FY%d" % y]
            if v != "":
                s[(ln["mod_category"], y)] += float(v)
    return s


def receipt_and_bridge_lines(spine, hist):
    base = D.adopted_baseline()
    cbo = D._cbo_rows()
    cats_out = D.CATS_OUT
    lines = []
    labels = {c["category"]: c["label"] for c in D.categories("baseline")}
    # receipts by category: CBO's recorded history (FY2010-2025) and February projection (FY2026-2036)
    for cat in D.CATS_REV:
        for status, y0, y1, src in (("actual", HIST_FIRST, HIST_LAST, "CBO-51134"),
                                    ("current_law_projection", PROJ_FIRST, PROJ_LAST, "CBO-51118")):
            ln = blank_line(line_id="REC-%s-%s" % (cat.upper(), "HIST" if status == "actual" else "PROJ"),
                            kind="receipt", status=status,
                            legal_status="recorded_actual" if status == "actual" else "permanent_law",
                            source_id=src, source_vintage="2026-02", sign="receipt_positive",
                            bea_category="receipts", mod_category=cat, title=labels[cat],
                            note="Receipts by source at the adopted baseline's category level; account detail for receipts is a later step")
            for y in range(y0, y1 + 1):
                ln["FY%d" % y] = fmt(cbo[y][cat] * 1000)
            lines.append(ln)
    # FY2026 preliminary actuals: one bridge per category, outlays and receipts
    spine_out = _col(spine, "outlay")
    for cat in cats_out:
        v = base[2026][cat] * 1000 - spine_out[(cat, 2026)]
        ln = blank_line(line_id="BRIDGE-FY2026-ACTUAL-%s" % cat.upper(), kind="outlay", status="bridge",
                        legal_status="preliminary_actual", source_id="post-february.csv:FY26",
                        source_vintage="2026-10", sign="outlay_positive", bea_category="bridge",
                        mod_category=cat, title="FY2026 preliminary actual less CBO's February projection: " + labels[cat],
                        residual_flag="1",
                        note="The adopted baseline replaces FY2026 with CBO's Monthly Budget Review totals and scales the categories (data.adopted_baseline); account-level FY2026 actuals are not yet in the ledger")
        ln["FY2026"] = fmt(v)
        lines.append(ln)
    for cat in D.CATS_REV:
        v = (base[2026][cat] - cbo[2026][cat]) * 1000
        ln = blank_line(line_id="BRIDGE-FY2026-ACTUAL-%s" % cat.upper(), kind="receipt", status="bridge",
                        legal_status="preliminary_actual", source_id="post-february.csv:FY26",
                        source_vintage="2026-10", sign="receipt_positive", bea_category="bridge",
                        mod_category=cat, title="FY2026 preliminary actual less CBO's February projection: " + labels[cat],
                        residual_flag="1")
        ln["FY2026"] = fmt(v)
        lines.append(ln)
    # The post-February adjustments: the adopted baseline carries them in adj_deficit (+ raises the deficit).
    # The tariff adjustments are lower customs receipts; an adjustment to an outlay category (ADJ-S1, ADJ-S2:
    # the farm bill's SNAP cost-share delay) is higher outlays in that category.
    for a in D.post_february():
        if a["kind"] != "adjustment":
            continue
        if a["category"].startswith("out_"):
            ln = blank_line(line_id="BRIDGE-%s-%s" % (a["id"], a["category"].upper()), kind="outlay", status="bridge",
                            legal_status="analysis_estimate", source_id="post-february.csv:" + a["id"],
                            source_vintage="2026-12", sign="outlay_positive", bea_category="bridge",
                            mod_category=a["category"], title=a["label"], residual_flag="1", note=a["basis"])
            one = adjustment_path(a, base)
            for y in range(PROJ_FIRST, PROJ_LAST + 1):
                ln["FY%d" % y] = fmt(one.get(y, 0.0) * 1000)
            lines.append(ln)
            continue
        if a["category"] != "rev_customs":
            raise ValueError("post-february.csv %s: an adjustment to %s needs its bridge rule" % (a["id"], a["category"]))
        ln = blank_line(line_id="BRIDGE-%s-REV_CUSTOMS" % a["id"], kind="receipt", status="bridge",
                        legal_status="analysis_estimate", source_id="post-february.csv:" + a["id"],
                        source_vintage="2026-10" if a["id"] == "ADJ-T2" else "2026-07", sign="receipt_positive",
                        bea_category="bridge", mod_category="rev_customs", title=a["label"], residual_flag="1",
                        note=a["basis"])
        one = adjustment_path(a, base)
        for y in range(PROJ_FIRST, PROJ_LAST + 1):
            ln["FY%d" % y] = fmt(-one.get(y, 0.0) * 1000)
        lines.append(ln)
    # History: OMB's accounts against CBO's historical categories, one named residual per category
    hist_out = _col(hist, "outlay")
    for cat in cats_out:
        ln = blank_line(line_id="BRIDGE-HIST-OMB-CBO-%s" % cat.upper(), kind="outlay", status="bridge",
                        legal_status="recorded_actual", source_id="CBO-51134;OMB-DB-FY2027-OUTLAYS",
                        source_vintage="2026-02;2026-04", sign="outlay_positive", bea_category="bridge",
                        mod_category=cat, title="CBO's historical category less OMB's accounts as mapped here: " + labels[cat],
                        residual_flag="1",
                        note="Two sources of recorded outlays: OMB's account totals differ from CBO's by up to 0.6% a year in FY2020-2025 (data layer README), and the account-to-category map for history is approximate for mandatory programs")
        for y in range(HIST_FIRST, HIST_LAST + 1):
            ln["FY%d" % y] = fmt(base[y][cat] * 1000 - hist_out[(cat, y)])
        lines.append(ln)
    return lines


def adjustment_split(base):
    """({year: billions of lower receipts}, {(outlay category, year): billions of higher outlays}) over all
    post-February adjustments."""
    rec, out = {}, {}
    for a in D.post_february():
        if a["kind"] != "adjustment":
            continue
        for y, v in adjustment_path(a, base).items():
            if a["category"].startswith("out_"):
                out[(a["category"], y)] = out.get((a["category"], y), 0.0) + v
            else:
                rec[y] = rec.get(y, 0.0) + v
    return rec, out


def adjustment_path(a, base):
    """{year: billions raising the deficit} for one post-February adjustment, by data.adopted_baseline's rule:
    lower receipts for a receipt adjustment, higher outlays for an outlay one."""
    amt, y0, y1 = float(a["base"]), int(a["year"]), int(a["year_end"])
    if a["rule"] == "one_time":
        return {y0: -amt}
    gsum = sum(base[y]["gdp"] for y in range(y0, y1 + 1))
    share = amt / gsum
    out = {}
    for y in range(y0, 2057):
        f = 1.0 if y <= y1 else (max(0.5, 1 - 0.5 * (y - y1) / 10) if a["after"] == "fade_half_2046" else 1.0)
        out[y] = -share * f * base[y]["gdp"]
    return out


# ---------------------------------------------------------------- the policy layer
def _policy_id(label):
    m = re.match(r"Settlement (S\d+):", label)
    if m:
        return "SETTLEMENT-" + m.group(1)
    if re.fullmatch(r"[A-Z][A-Z0-9]*(-[A-Z0-9.]+)*", label):
        return label
    return "LINE-" + _slug(label)


NEW_ACCOUNTS = os.path.join(OUT_DEFAULT, "new-accounts.csv")
ENGINE = os.path.join(BUDGET, "engine", "fiscal-model.py")
UNALLOCATED = "UNALLOCATED"
REC_PREFIX = "REC-"          # a receipt category of the adopted baseline: REC-REV_INDIVIDUAL and so on
RECLASSIFIED = "-AS-RECEIPT"  # line_id suffix: a booked outlay (a credit) shown as lower receipts (DEC-2026-12-02-03, -04)
_ENG = {}


def _engine():
    """The long-term model (models/tools/budget/engine/fiscal-model.py): the one place a booked line's components
    (models/data/inputs/fiscal-components.csv, read only) become year-by-year amounts."""
    if not _ENG:
        import importlib.util
        spec = importlib.util.spec_from_file_location("p2050_fiscal_model", ENGINE)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _ENG["m"], _ENG["B"] = m, m.read_baseline(os.path.join(DATA, "fiscal-baseline.csv"))
    return _ENG["m"], _ENG["B"]


def component_paths(pid):
    """{component: {year: $ billion}} for a booked line split into components, on the engine's own paths."""
    m, B = _engine()
    comps = m.PR.COMPONENTS.get(pid)
    if not comps:
        raise SystemExit("policy-accounts.csv: %s has no components in fiscal-components.csv" % pid)
    return {c: m.row_path(B, amt, p, p.get("years")) for c, amt, p in comps}


def read_policy_accounts(path=None):
    """policy-accounts.csv as {(policy_id, kind): [rows]}. A row puts a share of a booked line (or of one of its
    components) on a CBO account line, on a proposed new account (new-accounts.csv) or, for a receipt change, on a
    receipt category (REC-...); an UNALLOCATED row says why the rest of the line stays unallocated."""
    out = collections.defaultdict(list)
    with open(path or POLICY_ACCOUNTS, newline="") as f:
        for r in csv.DictReader(f):
            if r["kind"] not in ("outlay", "receipt"):
                raise SystemExit("policy-accounts.csv: kind must be outlay or receipt: %s" % r)
            if not r["basis"].strip():
                raise SystemExit("policy-accounts.csv: every row needs a basis: %s" % r)
            out[(r["policy_id"], r["kind"])].append(r)
    return out


def read_new_accounts(path=None):
    with open(path or NEW_ACCOUNTS, newline="") as f:
        return {r["account_line"]: r for r in csv.DictReader(f)}


def _years(spec):
    """'' every year; '2035-' from FY2035 on; '2031-2034' those years; '2029' one year."""
    if not spec:
        return None
    a, dash, b = spec.partition("-")
    return range(int(a), (int(b) if b else PLAN_LAST) + 1) if dash else range(int(a), int(a) + 1)


def _target(account_line, stems, new):
    """The classification fields of an allocation target, and what kind of target it is."""
    if account_line in stems:
        a = stems[account_line]
        return {k: a[k] for k in ("account_id", "federal_account", "bea_category", "cbo_category", "mod_category",
                                  "function", "subfunction", "agency", "bureau", "on_off_budget")}, "account"
    if account_line in new:
        a = new[account_line]
        return dict(account_id=account_line, federal_account=a["federal_account"], bea_category=a["bea_category"],
                    mod_category=a["mod_category"], function=a["function"], subfunction=a["subfunction"],
                    agency=a["agency"], bureau=a["bureau"], on_off_budget="on"), "new"
    cat = account_line[len(REC_PREFIX):].lower()
    if account_line.startswith(REC_PREFIX) and cat in D.CATS_REV:
        return dict(account_id=account_line, bea_category="receipts", mod_category=cat), "receipt_category"
    raise SystemExit("policy-accounts.csv: %s is not a CBO account line, a new account or a receipt category" % account_line)


def allocate(pid, kind, v, rows, audit, years):
    """Split one booked line (v: {year: $ billion}) by its rows in policy-accounts.csv. Returns {account_line:
    {year: $ billion}}, {account_line: [basis]} and the unallocated rest by component, {component: ({year:
    $ billion}, reason)} ("" for the whole line), so that components of opposite sign never net out of sight.
    Component rows weight the line year by year: a component named in fiscal-components.csv by its engine path,
    'line:ID*F' by another booked line's path times F. Weights only divide the line, so the parts add back to it
    exactly; the components must be listed in full and must add to the line (within 0.2%)."""
    reasons = [r for r in rows if r["account_line"] == UNALLOCATED]
    why = {}
    for r in reasons:
        if r["component"] in why:
            raise SystemExit("policy-accounts.csv: %s %s has two UNALLOCATED reasons for %r" % (pid, kind, r["component"]))
        why[r["component"]] = r["basis"]
    parts_rows = [r for r in rows if r["account_line"] != UNALLOCATED]
    # a component may be named on an UNALLOCATED row only, so that the line's components are listed in full
    comps = sorted({r["component"] for r in parts_rows} | {r["component"] for r in reasons if r["component"]})
    weights = None
    if comps and comps != [""]:
        if "" in comps:
            raise SystemExit("policy-accounts.csv: %s %s mixes whole-line rows and component rows" % (pid, kind))
        weights = {}
        eng = [c for c in comps if not c.startswith("line:")]
        if eng:
            paths = component_paths(pid)
            if set(eng) != set(paths):
                raise SystemExit("policy-accounts.csv: %s lists components %s; fiscal-components.csv has %s"
                                 % (pid, sorted(eng), sorted(paths)))
            weights.update({c: paths[c] for c in eng})
        for c in comps:
            if c.startswith("line:"):
                ref, _, fac = c[5:].partition("*")
                weights[c] = {y: audit[ref][y] * float(fac or 1) for y in years}
        for y in years:
            w = sum(weights[c].get(y, 0.0) for c in weights)
            if abs(w - v[y]) > max(0.002 * abs(v[y]), 0.0005):
                raise SystemExit("policy-accounts.csv: %s %s components add to %.4f in FY%d; the line is %.4f"
                                 % (pid, kind, w, y, v[y]))
    amounts = collections.OrderedDict((r["account_line"], {y: 0.0 for y in years}) for r in parts_rows)
    bases = collections.OrderedDict()
    for r in parts_rows:
        bases.setdefault(r["account_line"], [])
        if r["basis"] not in bases[r["account_line"]]:
            bases[r["account_line"]].append(r["basis"])
    rest = collections.OrderedDict((c, {y: 0.0 for y in years}) for c in (comps if weights is not None else [""]))
    for y in years:
        if weights is None:
            part = {"": v[y]}
        else:
            w = sum(weights[c].get(y, 0.0) for c in weights)
            if abs(w) > 1e-12:
                part = {c: v[y] * weights[c].get(y, 0.0) / w for c in weights}
            else:      # components add to nothing in a year the line is not zero: the line stays unallocated
                part = {c: 0.0 for c in weights}
                rest.setdefault("", {yy: 0.0 for yy in years})[y] += v[y]
        for c, x in part.items():
            rest[c][y] += x
        used = collections.defaultdict(float)
        for r in parts_rows:
            ys = _years(r["years"])
            if ys is not None and y not in ys:
                continue
            share = float(r["share"])
            used[r["component"]] += share
            amounts[r["account_line"]][y] += part.get(r["component"], 0.0) * share
            rest[r["component"]][y] -= part.get(r["component"], 0.0) * share
        bad = {c: s for c, s in used.items() if not 0 < s <= 1 + 1e-9}
        if bad:
            raise SystemExit("policy-accounts.csv: %s %s shares outside (0, 1] in FY%d: %s" % (pid, kind, y, bad))
    out = collections.OrderedDict()
    for c, r in rest.items():
        if any(abs(x) > 1e-9 for x in r.values()):
            reason = why.get(c) or why.get("")
            if not reason:
                raise SystemExit("policy-accounts.csv: %s %s leaves %s unallocated with no reason"
                                 % (pid, kind, c or "a remainder"))
            out[c] = (r, reason)
    stale = set(why) - set(out) - ({""} if out else set())
    if stale:
        raise SystemExit("policy-accounts.csv: %s %s keeps UNALLOCATED reasons for %s, which is allocated"
                         % (pid, kind, sorted(stale)))
    return amounts, bases, out


def _share_text(part, v, years):
    """The part's constant share of the line, or 'by_year' when it moves with components or years."""
    s = None
    for y in years:
        if abs(v[y]) < 1e-9:
            if abs(part[y]) > 1e-9:
                return "by_year"
            continue
        x = part[y] / v[y]
        if s is None:
            s = x
        elif abs(x - s) > 1e-9:
            return "by_year"
    return fmt(s or 0.0)


def audit_lines(audit_path):
    """{audit line label: {"out": {year: bn}, "rec": {year: bn}}}, case "mixed", in the audit's order."""
    vals = collections.OrderedDict()
    with open(audit_path, newline="") as f:
        for r in csv.DictReader(f):
            if r["case"] != "mixed":
                continue
            v = vals.setdefault(r["line"], {"out": collections.defaultdict(float), "rec": collections.defaultdict(float)})
            y = int(r["year"])
            v["out"][y] += float(r["primary_outlay_change_bn"])
            v["rec"][y] += float(r["revenue_change_bn"])
    return vals


def policy_lines(spine, audit_path):
    """The booked plan, itemized as the recovery-budget audit reconciles it (case "mixed"), FY2026-2056. Each line
    is split as policy-accounts.csv says: over CBO account lines, proposed new accounts (new-accounts.csv) or, for a
    receipt change, the adopted baseline's five receipt categories. What is left stays unallocated (residual_flag 1),
    one line per component left (or one for the line), each with its reason. The parts add back to the line in
    every year."""
    alloc = read_policy_accounts()
    new = read_new_accounts()
    stems = {ln["line_id"][:-4]: ln for ln in spine if ln["kind"] == "outlay"}
    vals = audit_lines(audit_path)
    years = range(PROJ_FIRST, PLAN_LAST + 1)
    audit = {key: {_policy_id(label): v[key] for label, v in vals.items()} for key in ("out", "rec")}
    lines, seen = [], set()
    for label, v in vals.items():
        pid = _policy_id(label)
        if pid in seen:
            raise SystemExit("two audit lines give policy id %s" % pid)
        seen.add(pid)
        for kind, key in (("outlay", "out"), ("receipt", "rec")):
            if all(abs(v[key][y]) < 1e-12 for y in years):
                if alloc.get((pid, kind)):
                    raise SystemExit("policy-accounts.csv: %s has %s rows but no %s change" % (pid, kind, kind))
                continue
            line = {y: v[key][y] for y in years}
            amounts, bases, rest = allocate(pid, kind, line, alloc.get((pid, kind), []), audit[key], years)
            for acct, part in amounts.items():
                if all(abs(x) < 1e-12 for x in part.values()):
                    continue
                fields, what = _target(acct, stems, new)
                as_receipt = kind == "outlay" and what == "receipt_category"
                if kind == "receipt" and what != "receipt_category":
                    raise SystemExit("policy-accounts.csv: %s puts a %s change on %s" % (pid, kind, acct))
                note = " | ".join(bases[acct])
                if as_receipt:
                    # A credit the budget model books as an outlay, shown on CBO's convention as lower receipts
                    # (DEC-2026-12-02-03, -04): presentation only, so the line keeps its sign against the deficit.
                    ln = blank_line(line_id="PLAN-%s-%s%s" % (pid, acct, RECLASSIFIED), kind="policy_receipt",
                                    status="booked_plan", legal_status="proposed",
                                    source_id="recovery-budget-audit:mixed", source_vintage="booked",
                                    sign="receipt_positive", title=label, policy_id=pid,
                                    allocation_share=_share_text(part, line, years),
                                    note="Booked as an outlay; shown as lower receipts on CBO's convention. " + note,
                                    **fields)
                    for y in years:
                        ln["FY%d" % y] = fmt(-part[y] * 1000)
                    lines.append(ln)
                    continue
                if what == "new":
                    note = "Proposed %s: %s. %s" % ("new account" if new[acct]["new_kind"] == "new_program"
                                                    else "new mandatory part of an existing account",
                                                    new[acct]["title"], note)
                ln = blank_line(line_id="PLAN-%s-%s" % (pid, acct), kind="policy_" + kind, status="booked_plan",
                                legal_status="proposed", source_id="recovery-budget-audit:mixed", source_vintage="booked",
                                sign="outlay_positive" if kind == "outlay" else "receipt_positive", title=label,
                                policy_id=pid, allocation_share=_share_text(part, line, years), note=note, **fields)
                for y in years:
                    ln["FY%d" % y] = fmt(part[y] * 1000)
                lines.append(ln)
            for comp, (part, reason) in rest.items():
                tag = "%s-%s" % (re.sub(r"[^A-Za-z0-9]+", "-", comp.replace("line:", "")).strip("-").upper(),
                                 "OUT" if kind == "outlay" else "REC") if comp else ("OUT" if kind == "outlay" else "REC")
                ln = blank_line(line_id="PLAN-%s-%s-UNALLOCATED" % (pid, tag),
                                kind="policy_" + kind, status="booked_plan", legal_status="proposed",
                                source_id="recovery-budget-audit:mixed", source_vintage="booked",
                                sign="outlay_positive" if kind == "outlay" else "receipt_positive",
                                bea_category="unallocated", title=label + (" (%s)" % comp if comp else ""),
                                policy_id=pid, allocation_share=_share_text(part, line, years), residual_flag="1",
                                note="Not allocated: " + reason)
                for y in years:
                    ln["FY%d" % y] = fmt(part[y] * 1000)
                lines.append(ln)
    # A ledger line held at nothing to the general fund (R07-R17 stage 2 batch 7: NSC-10 and P4 row 8's lines held until
    # designed, SAF-10 held to its own sources) books no audit line; its placement stays for when it is designed.
    held = set()
    with open(os.path.join(ROOT, "models", "data", "inputs", "ledger-bills.csv"), newline="", encoding="utf-8") as f:
        for b in csv.DictReader(f):
            try:
                if float(b["cost_mid"]) - float(b["own_revenue_mid"] or 0) <= 1e-12:
                    held.add(b["id"])
            except ValueError:
                pass
    stale = sorted({pid for pid, _ in alloc} - seen - held)
    if stale:
        raise SystemExit("policy-accounts.csv names lines the audit does not have: %s" % stale)
    return lines


# ---------------------------------------------------------------- reconciliation table
def reconciliation(spine, hist, other):
    """One row per year and category: account or receipt lines, bridges, the adopted baseline as the
    project's reports use it, and the difference. Customs receipts are shown net of ADJ-T1 and ADJ-T2, and other
    mandatory outlays include ADJ-S1 and ADJ-S2: the adopted baseline carries all four in adj_deficit, and the
    whole-federal report subtracts the first two from receipts and adds the last two to outlays."""
    base = D.adopted_baseline()
    adj_rec, adj_out = adjustment_split(base)
    bridges = [l for l in other if l["status"] == "bridge"]
    receipts = [l for l in other if l["kind"] == "receipt" and l["status"] != "bridge"]
    br_out, br_rec = _col(bridges, "outlay"), _col(bridges, "receipt")
    rec = _col(receipts, "receipt")
    rows = []
    for y in YEARS:
        acc = _col(spine if y >= PROJ_FIRST else hist, "outlay")
        for cat in D.CATS_OUT:
            a, b = acc[(cat, y)], br_out[(cat, y)]
            target = (base[y][cat] + adj_out.get((cat, y), 0.0)) * 1000
            rows.append([str(y), cat, "outlays", fmt(a), fmt(b), fmt(a + b), fmt(target), fmt(a + b - target)])
        for cat in D.CATS_REV:
            a, b = rec[(cat, y)], br_rec[(cat, y)]
            target = (base[y][cat] - (adj_rec.get(y, 0.0) if cat == "rev_customs" else 0.0)) * 1000
            rows.append([str(y), cat, "receipts", fmt(a), fmt(b), fmt(a + b), fmt(target), fmt(a + b - target)])
    return ["year", "category", "measure", "lines", "bridges", "ledger_total", "adopted_baseline", "difference"], rows


def render(cols, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols] if isinstance(r, dict) else r)
    return buf.getvalue()


def build(audit_path=AUDIT):
    spine = cbo_lines()
    hist = apply_crosswalk(spine, omb_lines(OMB_OUTLAYS, "outlay") + omb_lines(OMB_BA, "budget_authority"))
    other = receipt_and_bridge_lines(spine, hist)
    ledger = spine + hist + other
    ids = [l["line_id"] for l in ledger]
    if len(ids) != len(set(ids)):
        raise SystemExit("line_id is not unique: %s" % [k for k, n in collections.Counter(ids).items() if n > 1][:5])
    plan_cols = COLUMNS[:COLUMNS.index("FY%d" % HIST_FIRST)] + ["FY%d" % y for y in range(PROJ_FIRST, PLAN_LAST + 1)]
    plan = policy_lines(spine, audit_path)
    files = {
        "ledger.csv": render(COLUMNS, ledger),
        "reconciliation.csv": render(*reconciliation(spine, hist, other)),
        "policy-layer.csv": render(plan_cols, plan),
        "crosswalk-unmatched.csv": render(*unmatched(spine, hist)),
    }
    inputs = [CBO_FILE, OMB_OUTLAYS, OMB_BA, CROSSWALK, POLICY_ACCOUNTS, NEW_ACCOUNTS, GROUPS,
              os.path.join(DATA, "budget", "post-february.csv"), os.path.join(DATA, "budget", "categories.csv"),
              os.path.join(DATA, "fiscal-baseline.csv")] + [
              os.path.join(DATA, "inputs", n) for n in ("fiscal-components.csv", "fiscal-years.csv", "fiscal-after.csv",
                                                        "fiscal-profiles.csv")]
    manifest = {
        "ledger": "MOD-budget account ledger (R24.2; policy-to-account allocations, R24.3; account crosswalk, R24.3b)", "version": VERSION, "unit": UNIT,
        "years": {"history": [HIST_FIRST, HIST_LAST], "projection": [PROJ_FIRST, PROJ_LAST], "plan": [PROJ_FIRST, PLAN_LAST]},
        "baseline": "adopted: CBO February 2026, FY2026 preliminary actuals, ADJ-T1 and ADJ-T2 (models/data/fiscal-baseline.csv)",
        "model": model_version(),
        "coverage": coverage(plan),
        "lines": dict(collections.Counter("%s:%s" % (l["kind"], l["status"]) for l in ledger + plan)),
        "inputs": {os.path.relpath(p, ROOT): sha256(p) for p in inputs},
    }
    # the audit is hashed under its committed path, whichever copy (committed or this run's) was read
    manifest["inputs"]["legacy/sources/recovery-budget-audit.csv"] = sha256(audit_path)
    files["manifest.json"] = json.dumps(manifest, indent=1, sort_keys=True) + "\n"
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--audit", default=AUDIT)
    a = ap.parse_args()
    files = build(a.audit)
    if not a.check:
        cov = json.loads(files["manifest.json"])["coverage"]
        print("plan placed by account (CONTRACT.md part 5): outlays %s, receipts %s" % (
            " / ".join("%.1f%%" % (100 * cov[k]["outlays"]) for k in sorted(cov)),
            " / ".join("%.1f%%" % (100 * cov[k]["receipts"]) for k in sorted(cov))) + " in " + ", ".join(sorted(cov)))
    bad = 0
    for name, text in files.items():
        path = os.path.join(a.out if not a.check else OUT_DEFAULT, name)
        if a.check:
            old = open(path).read() if os.path.exists(path) else None
            if old != text:
                print("CHANGED " + os.path.relpath(path, ROOT))
                bad += 1
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="") as f:
            f.write(text)
    if a.check:
        print("account ledger: %s" % ("matches its inputs" if not bad else "%d file(s) differ" % bad))
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
