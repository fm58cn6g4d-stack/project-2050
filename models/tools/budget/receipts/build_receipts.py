#!/usr/bin/env python3
"""build_receipts.py: receipts by source, the tax expenditure layer and item 7's tax candidates (R24.6).

Role: the only writer of `models/data/budget/receipts/` (its README lists the files). Status: current, R24.6, December 9,
2026. Reporting only: it changes no adopted input, baseline or booked figure, and no file here enters a total the
budget model computes. Standard library only.

  python3 models/tools/budget/receipts/build_receipts.py           # write the files
  python3 models/tools/budget/receipts/build_receipts.py --check   # exit 1 if a committed file differs

What it reads (all committed; nothing is fetched):
  * CBO's revenue projections by source (publication 51138, February 2026), as CBO's standardized CSV
    `models/data/budget/receipts/cbo_budget_revenue_detail_annual_fy_2026-02.csv` (github.com/US-CBO/cbo-data, commit 284a956, the
    commit the data layer is pinned to); its sha256 is pinned below, and test_receipts.py checks it against Espen's
    upload of the workbook (`library/intake/2026-11-08/cbo/51138-2026-02-Revenue.xlsx`, in that folder's SHA256SUMS);
  * the adopted baseline's five receipt categories, through the data layer (`../data.py`, `adopted_baseline()`):
    lines below a category always add up to it, every year FY2026-2056;
  * JCT's tax expenditure estimates for FY2025-2029 (JCX-45-25, December 3, 2025; SRC-1266), Table 1 as `pdftotext
    -layout` wrote it from the PDF (`jcx-45-25-table1.txt`; the PDF's sha256 is pinned below);
  * the booked plan's lines (`legacy/sources/recovery-budget-audit.csv`, case `mixed`) for the item 7 candidates.

The split below a category: FY2026-2036 by CBO's own lines (each line's share of CBO's category that year, applied to
the adopted category, so the FY2026 actuals and any other bridge are spread over the lines in proportion and named in
`bridges.csv`); FY2037-2056, where CBO projects categories only, each line keeps its FY2036 share of its category,
labeled. Tax expenditures are revenue forgone against JCT's benchmark, one provision at a time with behavior held
fixed: they are not receipts, are never added to any total, and a repeal raises less than its tax expenditure.
"""
import argparse, collections, csv, hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(BUDGET, "..", "..", ".."))
sys.path.insert(0, BUDGET)
import data  # noqa: E402

OUT = os.path.join(ROOT, "models", "data", "budget", "receipts")
# beside the layer, not in models/data/cbo/, every file of which MOD-budget hashes as its own input
CBO_REV = os.path.join(OUT, "cbo_budget_revenue_detail_annual_fy_2026-02.csv")
CBO_REV_SHA256 = "86b5f5ec7142533875b2d69b69dfa5b259cb2b477c37c403a3414012fd04b241"
CBO_REV_URL = ("https://raw.githubusercontent.com/US-CBO/cbo-data/284a956/data/budget/revenue_detail/"
               "annual_fy_2026-02.csv")
CBO_XLSX = os.path.join(ROOT, "library", "intake", "2026-11-08", "cbo", "51138-2026-02-Revenue.xlsx")
CBO_XLSX_SHA256 = "8f5bf6db9b40b4d997ea3932a340515f92b08e035f69e5e603e15791f3ce258c"
JCT_TXT = os.path.join(OUT, "jcx-45-25-table1.txt")
JCT_PDF_URL = "https://www.jct.gov/getattachment/8c830c45-1680-4f7e-a649-2a0106f6b6e3/x-45-25.pdf"
JCT_PDF_SHA256 = "d1532ca4ee461292f206344f790a6869cf60b990d45c635e180a6a3c858c20ab"
AUDIT = os.path.join(ROOT, "legacy", "sources", "recovery-budget-audit.csv")

YEARS = list(range(2026, 2057))
CBO_YEARS = list(range(2026, 2037))   # CBO's lines; after FY2036 the FY2036 mix is held
CATS = data.CATS_REV

# Receipt lines below the five categories: (id, category, CBO group, label, CBO variable). CBO's own subtotals
# (payroll total, excise total, the "other" subtotal) are checked against these, never stored as lines.
LINES = [
    ("iit", "rev_individual", "Individual income taxes", "Individual income taxes", "rev_individual_income"),
    ("pay_ss", "rev_payroll", "Payroll taxes", "Social Security payroll taxes (OASDI)", "rev_payroll_ss"),
    ("pay_medicare", "rev_payroll", "Payroll taxes", "Medicare payroll taxes (HI)", "rev_payroll_medicare"),
    ("pay_ui", "rev_payroll", "Payroll taxes", "Unemployment insurance payroll taxes", "rev_payroll_ui"),
    ("pay_railroad", "rev_payroll", "Payroll taxes", "Railroad Retirement payroll taxes", "rev_payroll_railroad"),
    ("pay_other_retire", "rev_payroll", "Payroll taxes", "Other retirement contributions (FERS, CSRS)", "rev_payroll_other_retire"),
    ("corp", "rev_corporate", "Corporate income taxes", "Corporate income taxes", "rev_corporate_income"),
    ("customs", "rev_customs", "Customs duties", "Customs duties", "rev_customs"),
    ("exc_highway", "rev_other", "Excise taxes", "Excise: highway (Highway Trust Fund and LUST fuel taxes, net of refunds)", "rev_excise_hwy_total"),
    ("exc_aviation", "rev_other", "Excise taxes", "Excise: aviation (Airport and Airway Trust Fund, net of refunds)", "rev_excise_avn_total"),
    ("exc_alcohol", "rev_other", "Excise taxes", "Excise: alcohol", "rev_excise_alcohol"),
    ("exc_tobacco", "rev_other", "Excise taxes", "Excise: tobacco", "rev_excise_tobacco"),
    ("exc_buybacks", "rev_other", "Excise taxes", "Excise: stock buybacks", "rev_excise_stock_buybacks"),
    ("exc_other", "rev_other", "Excise taxes", "Excise: other", "rev_excise_other"),
    ("fed_reserve", "rev_other", "Federal Reserve remittances", "Federal Reserve remittances", "rev_fed_reserve"),
    ("estate_gift", "rev_other", "Estate and gift taxes", "Estate and gift taxes", "rev_estate_gift"),
    ("misc_fees", "rev_other", "Miscellaneous fees and fines", "Miscellaneous fees and fines", "rev_misc_fees"),
]
# CBO's subtotals, each the sum of the lines named (checked to CBO's own rounding, $1 million a line)
SUBTOTALS = {
    "rev_payroll": ["rev_payroll_ss", "rev_payroll_medicare", "rev_payroll_ui", "rev_payroll_railroad", "rev_payroll_other_retire"],
    "rev_excise": ["rev_excise_hwy_total", "rev_excise_avn_total", "rev_excise_alcohol", "rev_excise_tobacco",
                   "rev_excise_stock_buybacks", "rev_excise_other"],
    "rev_other_subtotal": ["rev_excise", "rev_fed_reserve", "rev_estate_gift", "rev_misc_fees"],
}
# Each category from CBO's revenue file, as categories.csv builds it from the ten-year file
CBO_CATEGORY = {"rev_individual": ["rev_individual_income"], "rev_payroll": ["rev_payroll"],
                "rev_corporate": ["rev_corporate_income"], "rev_customs": ["rev_customs"],
                "rev_other": ["rev_excise", "rev_fed_reserve", "rev_estate_gift", "rev_misc_fees"]}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def cbo_revenue():
    """{variable: {fiscal year: billions}} from CBO's revenue file, values as floats of CBO's own figures."""
    out = collections.defaultdict(dict)
    with open(CBO_REV, newline="") as f:
        for r in csv.DictReader(f):
            if r["date"].startswith("FY") and r["value"] not in ("", None):
                out[r["variable"]][int(r["date"][2:])] = float(r["value"])
    return out


def split():
    """{line id: {year: billions, unrounded}}, the bridges, and each line's basis by year.

    The lines in a category add up to the adopted category in every year (up to floating-point rounding; the stored
    file adds up exactly, see `rounded`)."""
    V = cbo_revenue()
    base = data.adopted_baseline()
    by_cat = collections.defaultdict(list)
    for ln in LINES:
        by_cat[ln[1]].append(ln)
    vals, bridges = {}, []
    for cat, lines in by_cat.items():
        for y in YEARS:
            yy = min(y, CBO_YEARS[-1])
            cbo = {ln[0]: V[ln[4]][yy] for ln in lines}
            s = sum(cbo.values())
            adopted = base[y][cat]
            for ln in lines:
                vals.setdefault(ln[0], {})[y] = adopted * cbo[ln[0]] / s
            cbo_cat = sum(V[v][yy] for v in CBO_CATEGORY[cat]) if y <= CBO_YEARS[-1] else None
            if y <= CBO_YEARS[-1]:
                # FY2026: the preliminary actuals (data.py scales the categories); later, CBO's detail lines can miss
                # its own category by its rounding ($1 million a line), spread over the lines like any bridge
                kind = "fy2026_actuals" if y == 2026 else "none" if abs(adopted - s) < 5e-7 else "cbo_detail_rounding"
                bridges.append({"category": cat, "year": y, "cbo_lines": s, "cbo_category": cbo_cat, "adopted": adopted,
                                "bridge": adopted - s, "kind": kind})
            else:
                bridges.append({"category": cat, "year": y, "cbo_lines": None, "cbo_category": None, "adopted": adopted,
                                "bridge": None, "kind": "fy2036_mix_held"})
    return vals, bridges, base


def rounded(vals, base):
    """Lines in thousandths of a billion ($1 million), by largest remainder within each category and year, so each
    category's stored lines add up exactly to the category as fiscal-baseline.csv stores it (three decimals)."""
    out = {ln[0]: {} for ln in LINES}
    for cat in CATS:
        ids = [ln[0] for ln in LINES if ln[1] == cat]
        for y in YEARS:
            target = int(round(round(base[y][cat], 3) * 1000))
            exact = {i: vals[i][y] * 1000 for i in ids}
            fl = {i: int(exact[i] // 1) for i in ids}
            rest = target - sum(fl.values())
            for i in sorted(ids, key=lambda i: -(exact[i] - fl[i]))[:max(rest, 0)]:
                fl[i] += 1
            if rest < 0 or rest > len(ids):
                raise SystemExit("rounding: %s FY%d off by %d" % (cat, y, rest))
            for i in ids:
                out[i][y] = fl[i]
    return out


def fmt(m):
    """Thousandths of a billion as a three-decimal string."""
    s = "-" if m < 0 else ""
    m = abs(m)
    return "%s%d.%03d" % (s, m // 1000, m % 1000)


# ---------------- JCT tax expenditures (JCX-45-25, Table 1) ----------------
NUM = r"(?:---|\[2\]|-?[\d,]*\d\.\d)"
ROW = re.compile(r"^(?P<label>.*?\S)\s+(?P<vals>" + NUM + r"(?:\s+" + NUM + r"){10})\s*$")
NEGLIGIBLE = re.compile(r"- - (Negligible Revenue Effect|Estimate Contained in Other Provisions) -")
# JCT's budget functions, the table's section heads (an item line can sit at the same indent, so heads are named)
FUNCTIONS = ("National Defense", "International Affairs", "General Science, Space, and Technology", "Energy",
             "Natural Resources and Environment", "Agriculture", "Commerce and Housing", "Transportation",
             "Community and Regional Development", "Education, Training, Employment, and Social Services", "Health",
             "Income Security", "Social Security and Railroad Retirement", "Veterans' Benefits and Services",
             "General Government", "Interest")
SKIP = re.compile(r"^\s*(Table 1\.--|\[Billions|Corporations|Function|\d{1,3}\s*$|Joint Committee on Taxation|-{10,})")
# Which receipt category a tax expenditure reduces: corporations' columns the corporate income tax, individuals' the
# individual income tax (JCT's table covers the income taxes only; payroll and excise preferences are not in it)


def jct_items():
    """Table 1's items: [{id, function, label, notes, corp: [5], ind: [5], total, flags}], billions; '---' is 0 and
    '[2]' (a positive amount under $50 million) is stored as 0 with the flag `under_0.05`."""
    items, func, group, pending = [], None, None, []
    with open(JCT_TXT) as f:
        lines = f.read().split("\n")
    for raw in lines:
        if not raw.strip() or SKIP.match(raw):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        text = raw.strip()
        m = ROW.match(raw)
        neg = NEGLIGIBLE.search(raw)
        if m or neg:
            lab = (" ".join(pending + [(m.group("label") if m else raw[:neg.start()]).strip()])).strip()
            pending = []
            if group and indent > group[1]:
                lab = group[0] + ": " + lab
            elif group:
                group = None
            notes = re.findall(r"\[(\d+)\]", lab)
            lab = re.sub(r"\s*\[\d+\]", "", lab)
            negative = "*" in lab
            lab = re.sub(r"[.…]{2,}.*$", "", lab).replace("*", "").replace("…", "").strip().rstrip(".").strip()
            flags = []
            if neg:
                corp, ind, total = [0.0] * 5, [0.0] * 5, 0.0
                flags.append("negligible" if neg.group(1).startswith("Negligible") else "in_other_provisions")
            else:
                tok = m.group("vals").split()
                conv = []
                for t in tok:
                    if t == "---":
                        conv.append(0.0)
                    elif t == "[2]":
                        conv.append(0.0)
                        if "under_0.05" not in flags:
                            flags.append("under_0.05")
                    else:
                        conv.append(float(t.replace(",", "")))
                corp, ind, total = conv[:5], conv[5:10], conv[10]
            if negative:
                flags.append("negative_2025_29")
            items.append({"id": "JCT-%03d" % (len(items) + 1), "function": func, "label": lab, "notes": notes,
                          "corp": corp, "ind": ind, "total": total, "flags": flags})
            continue
        if text in FUNCTIONS:
            func, group, pending = text, None, []
            continue
        if text.endswith(":") and not pending:
            group = (re.sub(r"\s*\[\d+\]", "", text[:-1]).strip(), indent)
            continue
        if group and indent <= group[1]:
            group = None
        pending.append(text)
    return items


def te_rows(items):
    cols = (["id", "function", "label", "category", "never_in_totals"] + ["corp_fy%d" % y for y in range(2025, 2030)] +
            ["ind_fy%d" % y for y in range(2025, 2030)] + ["total_fy2025_29", "jct_notes", "flags"])
    rows = []
    for it in items:
        side = ("rev_corporate" if any(it["corp"]) else "") + ("+" if any(it["corp"]) and any(it["ind"]) else "") + \
               ("rev_individual" if any(it["ind"]) else "")
        r = {"id": it["id"], "function": it["function"], "label": it["label"], "category": side or "none",
             "never_in_totals": "yes", "total_fy2025_29": "%.1f" % it["total"], "jct_notes": " ".join(it["notes"]),
             "flags": " ".join(it["flags"])}
        for i, y in enumerate(range(2025, 2030)):
            r["corp_fy%d" % y] = "%.1f" % it["corp"][i]
            r["ind_fy%d" % y] = "%.1f" % it["ind"][i]
        rows.append(r)
    return cols, rows


# ---------------- Item 7's tax candidates (DEC-2026-12-01-21) ----------------
# JCT's distribution of the 199A deduction's benefit in 2024 (JCX-32-18, April 23, 2018, Table 3): $60.3B in all,
# $36.9B of it to filers with $500,000 or more ($5.3B at $500K-1M, $31.6B at $1M and over). G9 reverses the 2025 law's
# tax cuts above $450K, the law that made 199A permanent; the rest of the deduction falls below. JCT's own count of
# claims for 2022 (letter to Senator Warren, June 20, 2025) puts 55% above $1M, against 52% in the 2018 projection, so
# the share below is likely a little smaller than 38.8%: the low end uses 33%.
QBI_BELOW_SHARE = (60.3 - 5.3 - 31.6) / 60.3
QBI_BELOW_LOW = 0.33


def audit_line(prefix):
    out = {y: 0.0 for y in YEARS}
    with open(AUDIT, newline="") as f:
        for r in csv.DictReader(f):
            if r["case"] == "mixed" and (r["line"] == prefix or r["line"].startswith(prefix + ":")):
                y = int(r["year"])
                if y in out:
                    out[y] += float(r["revenue_change_bn"])
    return out


def te_path(te2029, base, cat="rev_individual"):
    """A tax expenditure's FY2029 size carried over FY2026-2056 with its receipt category (the adopted baseline), the
    way the booked revenue rows on the same base grow (b3-corrections C3). A size, not a score."""
    return {y: te2029 * base[y][cat] / base[2029][cat] for y in YEARS}


def candidates(items, base):
    by = {it["label"]: it for it in items}
    death = by["Exclusion of capital gains at death"]
    lke = by["Deferral of gain on like-kind exchanges"]
    qbi = by["Deduction for qualified business income"]
    g6, c38, s10, g9 = audit_line("G6"), audit_line("C38"), audit_line("Settlement S10"), audit_line("G9")
    gdp = data.gdp()
    tdeath = te_path(death["ind"][4] + death["corp"][4], base)
    tlke = te_path(lke["ind"][4] + lke["corp"][4], base)
    tqbi = te_path(qbi["ind"][4], base)
    d10 = lambda s: sum(s[y] for y in range(2030, 2040))
    rows = []

    def row(cid, label, te_item, te, booked, booked_lines, residual, residual_low, status, basis):
        rows.append({
            "id": cid, "candidate": label, "jct_item": te_item["id"] + " " + te_item["label"],
            "jct_fy2029": "%.1f" % (te_item["ind"][4] + te_item["corp"][4]),
            "te_fy2040": "%.1f" % te[2040], "te_fy2030_39": "%.1f" % d10(te),
            "booked_lines": booked_lines,
            "booked_fy2040": "" if booked is None else "%.1f" % booked[2040],
            "booked_fy2030_39": "" if booked is None else "%.1f" % d10(booked),
            "residual_fy2040": "%.1f" % residual[2040], "residual_fy2030_39": "%.1f" % d10(residual),
            "residual_fy2040_low": "%.1f" % residual_low[2040],
            "residual_fy2040_pct_gdp": "%.3f" % (100 * residual[2040] / gdp[2040]),
            "status": status, "basis": basis})

    res = {y: max(0.0, tdeath[y] - g6[y]) for y in YEARS}
    row("C6", "Stepped-up basis at death, beyond row G6", death, tdeath, g6, "G6 (gains at death above an exemption)",
        res, {y: 0.0 for y in YEARS},
        "booked in G6; what is left is the exemption, an upper bound; close, no booking proposed",
        "JCT's whole tax expenditure, grown with individual income tax receipts, less G6 as booked. A tax expenditure holds "
        "behavior fixed and G6 is a revenue estimate, so the difference bounds the exemption's value from above; GX's "
        "interaction allowance already counts the overlap with G11 and G9. Low end 0: the exemption is a design choice")
    row("C7", "Carried interest taxed as ordinary income", by["Reduced rates of tax on dividends and long-term capital gains"],
        {y: 0.0 for y in YEARS}, None, "C38 (REV-TS1 to TS11; carried interest is one of its items)",
        {y: 0.0 for y in YEARS}, {y: 0.0 for y in YEARS},
        "already booked inside C38; close",
        "JCT counts carried interest inside the lower rates on gains and dividends, not as an item of its own, so no tax "
        "expenditure is shown for it here; C38 books it as ordinary income (ledger-cuts.csv), and HS3 taxes gains at "
        "ordinary rates above $1M besides. Nothing is left to price")
    res = {y: max(0.0, tlke[y] - s10[y]) for y in YEARS}
    row("C8", "Like-kind exchanges beyond settlement S10", lke, tlke, s10,
        "S10 (ended beyond the $500K cap) and C38's REV-TS9 (the $500K cap)", res, {y: 0.0 for y in YEARS},
        "booked; what is left is the deferral under the $500K cap, kept by design (G12.2); close",
        "JCT's tax expenditure grown with individual income tax receipts, less S10 as booked; C38's cap (REV-TS9) is "
        "inside C38 and not separated, so the residual shown is an upper bound on the deferral kept under the cap")
    below = {y: QBI_BELOW_SHARE * tqbi[y] for y in YEARS}
    low = {y: QBI_BELOW_LOW * tqbi[y] for y in YEARS}
    row("C9", "The pass-through deduction (199A) below $450K", qbi, tqbi, None,
        "G9 above $450K (the 2025 law made 199A permanent; G9 reverses it above $450K, its share not separated)",
        below, low,
        "priced, not recommended: below $450K it falls on small business, which Espen asked the plan to spare "
        "(DEC-2026-11-15-03); a candidate only if the packages fall short",
        "JCT's tax expenditure (individuals) grown with individual income tax receipts, times the share of the benefit "
        "below $500,000 of income in JCT's distribution (JCX-32-18, Table 3, 2024: 38.8%), an upper bound for the part "
        "below $450K, since filers between $450K and $500K count in it; low end 33% (JCT's 2022 count of claims, June 20, "
        "2025, puts more above $1M). The deduction has little behavioral response, so a "
        "repeal's score would be close to its tax expenditure; not a JCT score")
    cols = ["id", "candidate", "jct_item", "jct_fy2029", "te_fy2030_39", "te_fy2040", "booked_lines", "booked_fy2030_39",
            "booked_fy2040", "residual_fy2030_39", "residual_fy2040", "residual_fy2040_low", "residual_fy2040_pct_gdp",
            "status", "basis"]
    return cols, rows


def render(cols, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n", extrasaction="raise")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in cols})
    return buf.getvalue()


def build():
    if sha256(CBO_REV) != CBO_REV_SHA256:
        raise SystemExit("CBO's revenue file differs from the pinned copy (sha256)")
    vals, bridges, base = split()
    R = rounded(vals, base)
    cols = ["line_id", "category", "cbo_group", "label", "cbo_variable", "basis"] + ["FY%d" % y for y in YEARS]
    rows = []
    for lid, cat, grp, lab, var in LINES:
        r = {"line_id": lid, "category": cat, "cbo_group": grp, "label": lab, "cbo_variable": var,
             "basis": "CBO 51138 share of its category FY2026-2036, applied to the adopted category; FY2036 share held after"}
        for y in YEARS:
            r["FY%d" % y] = fmt(R[lid][y])
        rows.append(r)
    files = {"by-source.csv": render(cols, rows)}
    f6 = lambda v: "" if v is None else "%.6f" % v
    bcols = ["category", "year", "cbo_lines", "cbo_category", "adopted", "bridge", "kind"]
    files["bridges.csv"] = render(bcols, [{k: (f6(b[k]) if k not in ("category", "year", "kind") else b[k]) for k in bcols}
                                          for b in bridges])
    items = jct_items()
    files["tax-expenditures.csv"] = render(*te_rows(items))
    files["item7-tax-candidates.csv"] = render(*candidates(items, base))
    files["manifest.json"] = json.dumps({
        "role": "receipts by source and the tax expenditure layer (R24.6); reporting only, never in totals",
        "cbo_revenue": {"file": os.path.relpath(CBO_REV, ROOT), "sha256": CBO_REV_SHA256, "source": CBO_REV_URL,
                        "publication": "CBO 51138, Revenue Projections, by Category (February 2026; reposted February 26, 2026)",
                        "upload": os.path.relpath(CBO_XLSX, ROOT), "upload_sha256": CBO_XLSX_SHA256},
        "jct": {"file": os.path.relpath(JCT_TXT, ROOT), "sha256": sha256(JCT_TXT), "pdf": JCT_PDF_URL,
                "pdf_sha256": JCT_PDF_SHA256, "extracted_with": "pdftotext -layout (poppler 24.02.0), Table 1 pages",
                "publication": "JCT, Estimates of Federal Tax Expenditures for Fiscal Years 2025-2029 (JCX-45-25, December 3, 2025)",
                "source_id": "SRC-1266"},
        "baseline": {"file": "models/data/fiscal-baseline.csv", "sha256": sha256(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))},
        "audit": {"file": os.path.relpath(AUDIT, ROOT), "used_for": "item7-tax-candidates.csv only"},
        "lines": len(LINES), "tax_expenditures": len(items), "years": [YEARS[0], YEARS[-1]],
    }, indent=1) + "\n"
    return files


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="compare with the committed files; write nothing")
    a = ap.parse_args()
    bad = 0
    for name, text in build().items():
        path = os.path.join(OUT, name)
        if a.check:
            old = open(path).read() if os.path.exists(path) else None
            if old != text:
                print("  CHANGED" if old else "  NEW", os.path.relpath(path, ROOT)); bad += 1
        else:
            with open(path, "w") as f:
                f.write(text)
            print("wrote", os.path.relpath(path, ROOT))
    if a.check and not bad:
        print("receipts layer is current")
    sys.exit(1 if bad else 0)
