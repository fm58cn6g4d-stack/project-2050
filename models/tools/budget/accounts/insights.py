#!/usr/bin/env python3
"""insights.py: account and program trajectories behind the account-trajectory insights note (R24).

Role: computes every figure in `dossiers/foundations/fair-financing/notes/account-trajectory-insights.md`
from the committed account ledger, the same way the explorer does (`build_explorer.explorer_data()`), and
writes them into that note's generated blocks. Status: analysis aid for R24 and board item 7; it changes no
model number, input, baseline or booked figure. Standard library only.

  python3 models/tools/budget/accounts/insights.py            # print every block
  python3 models/tools/budget/accounts/insights.py --write    # rewrite the note's generated blocks
  python3 models/tools/budget/accounts/insights.py --check    # exit 1 if the note is stale

Conventions:
- Years are federal fiscal years. FY2010-2025 are OMB's recorded actuals; FY2026-2036 are CBO's February 2026
  current-law projection by account (FY2026 by account is still CBO's projection: the FY2026 actuals exist only
  as category bridges, which this script leaves out, as the explorer's account rows do).
- "Real" is constant FY2026 dollars on the GDP price index; "% of GDP" uses each year's GDP. Both come from the
  budget data layer (`data.py`) through the explorer's own arrays.
- Discretionary funding levels are budget authority (what Congress provides); footprints and mandatory programs
  are outlays (what is spent). Each table says which.
- Accounts are joined across sources on federal account plus BEA category, as the explorer joins them. Where an
  agency's Treasury code differs between OMB and CBO (small independent agencies, NIH's institutes), the
  bureau-level tables are the reliable view; `series_breaks()` measures the problem.
"""
import argparse, collections, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build_explorer as BE   # noqa: E402
import ledger as L            # noqa: E402
import data as D              # noqa: E402

NOTE = os.path.join(L.ROOT, "dossiers", "foundations", "fair-financing", "notes", "account-trajectory-insights.md")
NOW = 2026

# Outcome footprints: an analyst's grouping of existing accounts that bear most directly on each outcome in
# charter/outcomes.md. Their members live in groups.csv as PRG-FOOTPRINT-<outcome> (one home per fact; R24.3b); they
# are not a claim of full coverage. Each entry: (outcome, label, the booked plan rows that act on it).
FOOTPRINTS = [
    ("OUT-01", "Child poverty: food, cash and early childhood", "FAM-1, FAM-2, INC-1 to INC-5, EDU-3, RST-HS, RST-TANF, RST-SSBG"),
    ("OUT-03", "Care: Medicaid, CHIP, marketplace credits, health access",
     "HLT-1 to HLT-11 (the single plan replaces most of this footprint)"),
    ("OUT-04", "A home: rental assistance and homelessness", "HOU-1, housing stage 2"),
    ("OUT-05", "Prepared country: energy aid, efficiency, disasters, water",
     "CLI-* (credits, contracts, the standard, the December 22 R1 rows), RST-LIHEAP, RST-CORPS, XP-CORPS-REG, XP-CORPS-BLD, XP-ESA-CONSULT, XP-NMFS-PERMIT; no row for FEMA"),
    ("OUT-06", "Work: training, UI, labor-standards agencies", "LAB-1, LAB-8, LAB-11, LAB-18"),
    ("OUT-07", "Immigration: adjudication against enforcement", "IMM-1 to IMM-6"),
    ("OUT-09", "Delivery: SSA, IRS and CMS administration, elections", "CAP-7, CAP-7S, DEM-11, APP-29"),
    ("OUT-10", "Connection: national service, libraries, public media, arts", "LAB-9, DEM-17, DEM-17.02, AI-9"),
    ("OUT-12", "Getting around: highways, transit, rail", "MOV-29, MOV-30, MOV-31"),
]

# Existing programs with an outcome link and no flagship row in the booked plan (fy2029-appropriations.md says
# so for WIC, LIHEAP and Head Start; the others were checked against agenda/agenda.csv and the dossiers). Each is a
# program group in groups.csv, whose outcome_id column gives the outcomes it bears on. Since DEC-2026-12-01-18, Head
# Start, LIHEAP, TANF and the Social Services Block Grant have restoration rows (RST-*, models/bookings/restorations.py),
# and since DEC-2026-12-19-01 and -03 NIH, NSF and the Corps' civil works do too (RST-NIH, RST-NSF, RST-CORPS),
# and since DEC-2026-12-20-02 the Corps' expansion beyond its restore (XP-CORPS-REG, XP-CORPS-BLD);
# the table stays current law, so the gap they close is visible.
NO_ROW = [
    ("WIC", "PRG-WIC"), ("Head Start", "PRG-HEAD-START"), ("TANF", "PRG-TANF"),
    ("Social Services Block Grant", "PRG-SSBG"), ("LIHEAP", "PRG-LIHEAP"), ("FEMA Disaster Relief Fund", "PRG-FEMA-DRF"),
    ("Corps of Engineers, civil works", "PRG-CORPS-CIVIL-WORKS"), ("CDC", "PRG-CDC"), ("NIH", "PRG-NIH"),
    ("National Science Foundation", "PRG-NSF"), ("Public broadcasting (CPB)", "PRG-PUBLIC-MEDIA"),
    ("FCC Universal Service Fund", "PRG-USF"), ("Immigration courts (EOIR)", "PRG-EOIR"),
]

FLAGGED_MANDATORY = [
    ("SNAP", "OUT-01", "012-3505:mandatory"), ("Medicaid", "OUT-03", "075-0512:mandatory"),
    ("CHIP", "OUT-01, OUT-03", "075-0515:mandatory"), ("Premium tax credit (refundable)", "OUT-03", "020-0949:mandatory"),
    ("EITC (refundable part)", "OUT-01, OUT-06", "020-0906:mandatory"), ("Child tax credit (refundable part)", "OUT-01", "020-0922:mandatory"),
    ("TANF", "OUT-01", "075-1552:mandatory"), ("SSI", "OUT-01, OUT-02", "028-0406:mandatory"),
    ("Child nutrition", "OUT-01", "012-3539:mandatory"), ("Unemployment trust fund", "OUT-02, OUT-06", "016-8042:mandatory"),
    ("Social Security (OASI)", "OUT-02, OUT-08", "028-8006:mandatory"), ("Medicare SMI (Parts B and D)", "OUT-03", "075-8004:mandatory"),
]


class Data:
    def __init__(self):
        d = BE.explorer_data()
        self.Y = d["meta"]["years"]
        self.I = {y: i for i, y in enumerate(self.Y)}
        self.defl = d["meta"]["deflator"]
        self.gdp = d["meta"]["gdp"]
        self.accounts = d["accounts"]
        self.by_key = {a[0]: a for a in self.accounts}
        self.base = D.adopted_baseline()
        self.plan = L.plan_lines()
        self.groups = collections.OrderedDict()
        for g in L.groups():
            e = self.groups.setdefault(g["group_id"], {"members": [], "outcomes": g["outcome_id"]})
            e["members"].append(("%s:%s" % (g["federal_account"], g["bea_category"]), float(g["share"])))

    # account rows: [key, title, agency, bureau, functions, bea, cats, src, out, ba, plan, policies, slices]
    def members(self, sel):
        if sel[0] == "group":
            return [self.by_key[k] for k, _ in self.groups[sel[1]]["members"] if k in self.by_key]
        if sel[0] == "acct":
            if sel[1] not in self.by_key:
                raise KeyError("no account %s on the explorer" % sel[1])
            return [self.by_key[sel[1]]]
        _, ag, bu, bea = sel
        rows = [a for a in self.accounts if a[2].startswith(ag) and a[3].startswith(bu) and bea in (None, a[5])]
        if not rows:
            raise KeyError("no accounts for %s / %s" % (ag, bu))
        return rows

    def series(self, sels, measure):
        idx = 8 if measure == "out" else 9
        out = [0.0] * len(self.Y)
        for sel in sels:
            if sel[0] == "group":
                pairs = [(self.by_key[k], sh) for k, sh in self.groups[sel[1]]["members"] if k in self.by_key]
            else:
                pairs = [(a, 1.0) for a in self.members(sel)]
            for a, sh in pairs:
                for i, v in enumerate(a[idx]):
                    if v is not None:
                        out[i] += v * sh
        return out

    def real(self, s, y):
        return s[self.I[y]] / self.defl[self.I[y]]

    def pct(self, s, y):
        return 100.0 * s[self.I[y]] / self.gdp[self.I[y]]


def bn(x):
    return "%.1f" % (x / 1000.0)


def pc(x, nd=0):
    return ("%+." + str(nd) + "f%%") % x


def chg(a, b):
    return 100.0 * (b / a - 1) if a else float("nan")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(" --- " if i == 0 else " ---: " for i in range(len(head))) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- blocks

def categories(X):
    yrs = [2010, 2019, 2024, 2025, 2026, 2030, 2036]
    labels = {c["category"]: c["label"] for c in D.categories("baseline")}
    rows = []
    def row(label, f):
        v = [f(y) for y in yrs]
        rows.append([label] + ["%.2f" % x for x in v] + ["%+.2f" % (v[-1] - v[2])])
    g = lambda y: X.base[y]["gdp"]
    for c in D.CATS_OUT:
        row(labels[c], lambda y, c=c: 100 * X.base[y][c] / g(y))
    row("Health, both categories (the FY2025 seam nets out)",
        lambda y: 100 * (X.base[y]["out_medicare_net"] + X.base[y]["out_health_other"]) / g(y))
    row("**Total outlays**", lambda y: 100 * X.base[y]["out_total"] / g(y))
    row("**Revenue**", lambda y: 100 * X.base[y]["rev_total"] / g(y))
    row("**Deficit**", lambda y: 100 * X.base[y]["deficit"] / g(y))
    return table(["% of GDP (adopted baseline)"] + ["FY%d" % y for y in yrs] + ["FY2024 to FY2036, points"], rows)


def nondefense(X):
    """Nondefense discretionary BA by bureau, FY2024 against FY2026 and FY2030, constant FY2026 dollars."""
    agg = collections.OrderedDict()
    for a in X.accounts:
        if a[5] != "discretionary" or "out_disc_nondefense" not in a[6]:
            continue
        # Accounts with both defense and nondefense slices keep their nondefense slices only.
        srcs = [sl[3] for sl in a[12] if sl[1] == "out_disc_nondefense"] if a[12] else [a[9]]
        s = agg.setdefault((a[2], a[3]), [0.0] * len(X.Y))
        for src in srcs:
            for i, v in enumerate(src):
                if v is not None:
                    s[i] += v
    res = []
    for (ag, bu), s in agg.items():
        if s[X.I[2024]] < 300:
            continue
        r = {y: X.real(s, y) for y in (2019, 2022, 2023, 2024, 2025, 2026, 2030)}
        spike = r[2024] > 1.25 * (r[2022] + r[2023]) / 2
        res.append(dict(agency=ag, bureau=bu, r=r, spike=spike, d26=r[2026] - r[2024],
                        c26=chg(r[2024], r[2026]), c30=chg(r[2024], r[2030]), c19=chg(r[2019], r[2026]) if r[2019] > 0 else None))
    return res


def nondefense_table(X, n=18):
    res = sorted(nondefense(X), key=lambda x: x["d26"])
    rows = []
    for x in res[:n]:
        r = x["r"]
        rows.append([x["bureau"][:48] + ("" if x["bureau"].startswith(x["agency"][:10]) else " (" + x["agency"][:22].rstrip() + ")"),
                     bn(r[2019]), bn(r[2024]), bn(r[2025]), bn(r[2026]), bn(r[2030]),
                     pc(x["c26"]), "n/a" if x["c19"] is None else pc(x["c19"]), "yes" if x["spike"] else ""])
    return table(["Bureau (nondefense discretionary BA, $B in FY2026 dollars)", "FY2019", "FY2024", "FY2025",
                  "FY2026", "FY2030", "FY2024 to FY2026", "FY2019 to FY2026", "FY2024 one-off?"], rows)


def nondefense_summary(X):
    res = nondefense(X)
    c = [x["c26"] for x in res]
    tot = lambda y: sum(x["r"][y] for x in res)
    falling = [x for x in res if x["c26"] <= -4]
    deep = [x for x in res if x["c26"] <= -15 and not x["spike"]]
    gd = lambda y: 100 * X.base[y]["out_disc_nondefense"] / X.base[y]["gdp"]
    dd = lambda y: 100 * X.base[y]["out_disc_defense"] / X.base[y]["gdp"]
    return "\n".join([
        "- Nondefense bureaus with at least $0.3B of FY2024 budget authority: **%d**. Median real change FY2024 to FY2026: **%s**; %d of them lose 4%% or more in real terms; %d lose 15%% or more without a one-off FY2024." % (
            len(res), pc(statistics.median(c), 1), len(falling), len(deep)),
        "- Their total budget authority, FY2026 dollars: FY2024 $%sB, FY2026 $%sB (%s), FY2030 $%sB (%s against FY2024)." % (
            bn(tot(2024)), bn(tot(2026)), pc(chg(tot(2024), tot(2026)), 1), bn(tot(2030)), pc(chg(tot(2024), tot(2030)), 1)),
        "- Nondefense discretionary outlays, %% of GDP: FY2010 %.2f, FY2019 %.2f, FY2024 %.2f, FY2030 %.2f, FY2036 %.2f. Defense: %.2f, %.2f, %.2f, %.2f, %.2f." % (
            gd(2010), gd(2019), gd(2024), gd(2030), gd(2036), dd(2010), dd(2019), dd(2024), dd(2030), dd(2036)),
    ])


def flat_nominal(X):
    hist, proj = [], []
    for a in X.accounts:
        ba, out = a[9], a[8]
        if a[5] == "discretionary":
            b10, b25 = ba[X.I[2010]], ba[X.I[2025]]
            if b10 and b25 and b10 >= 1000 and abs(b25 / b10 - 1) <= 0.10:
                hist.append((a, b10, b25, chg(X.real(ba, 2010), X.real(ba, 2025)), 100 * (X.pct(ba, 2025) / X.pct(ba, 2010) - 1)))
        if a[5] == "mandatory":
            o26, o36 = out[X.I[2026]], out[X.I[2036]]
            if o26 and o36 is not None and o26 >= 1000 and 0.85 <= o36 / o26 <= 1.02:
                proj.append((a, o26, o36, chg(X.real(out, 2026), X.real(out, 2036)), 100 * (X.pct(out, 2036) / X.pct(out, 2026) - 1)))
    hist.sort(key=lambda t: -t[1]); proj.sort(key=lambda t: -t[1])
    t1 = table(["Discretionary account, BA within 10% of its FY2010 nominal level in FY2025", "FY2010 $B", "FY2025 $B",
                "Real change", "Change in share of GDP"],
               [["%s (%s)" % (a[1][:60], a[0].split(":")[0]), bn(b10), bn(b25), pc(r), pc(g)] for a, b10, b25, r, g in hist[:15]])
    t2 = table(["Mandatory account, FY2036 outlays between 85% and 102% of FY2026 (CBO)", "FY2026 $B", "FY2036 $B",
                "Real change", "Change in share of GDP"],
               [["%s (%s)" % (a[1][:60], a[0].split(":")[0]), bn(o26), bn(o36), pc(r), pc(g)] for a, o26, o36, r, g in proj[:15]])
    return (t1 + "\n\n%d discretionary accounts of at least $1B in FY2010 meet the test (the largest 15 shown).\n\n" % len(hist) + t2 +
            "\n\n%d mandatory accounts of at least $1B in FY2026 meet the test." % len(proj))


def mandatory_table(X):
    rows = []
    for label, outs, key in FLAGGED_MANDATORY:
        s = X.series([("acct", key)], "out")
        plan = X.by_key[key][10]
        with_plan = "" if not plan or not plan[X.I[2036]] else "%.3f" % (100.0 * (s[X.I[2036]] + plan[X.I[2036]]) / X.gdp[X.I[2036]])
        rows.append([label, outs] + ["%.3f" % X.pct(s, y) for y in (2019, 2024, 2026, 2030, 2036)] + [with_plan] +
                    [bn(X.real(s, 2024)), bn(X.real(s, 2036)), pc(chg(X.real(s, 2024), X.real(s, 2036)))])
    return table(["Program (outlays)", "Outcomes", "FY2019 % GDP", "FY2024", "FY2026", "FY2030", "FY2036",
                  "FY2036 with the booked plan's allocated rows", "FY2024 $B (FY2026 $)", "FY2036 $B (FY2026 $)",
                  "Real change FY2024 to FY2036"], rows)


def new_money_2025(X):
    """Accounts carrying new FY2025 mandatory authority, each with the yearly outlays of that new money.

    New: an account with at most $0.1B of FY2024 mandatory BA, or a Homeland Security or Defense account whose
    authority at least doubled by $0.5B or more (ICE and CBP operations), where only the increase counts. For a grown
    account the new money's outlays are what the account spends beyond that year's own authority (its ongoing baseline,
    such as CBP's user fees; FY2024's level stands in for it in FY2025). For every non-'Reconciliation' account, cumulative new-money outlays from
    FY2025 are capped at the new authority: money cannot spend out twice. Other agencies' doublings are left out: they
    mix in unrelated swings (the CCC, pandemic credits). CBO's 'Reconciliation' defense accounts count whole (they hold
    only the 2025 law's money, and CBO gives them no FY2025 authority). Returns (account, new BA, outlays by year)."""
    res = []
    for a in X.accounts:
        if a[5] != "mandatory":
            continue
        b24, b25 = a[9][X.I[2024]] or 0, a[9][X.I[2025]] or 0
        outs = [v or 0 for v in a[8]]
        if "Reconciliation" in a[1]:
            res.append((a, b25, outs))
            continue
        added = b25 - b24
        # Positive new funding only: FY2025 authority of $0.5B or more on an FY2024 base that is not negative (a
        # smaller negative balance, such as an offsetting-receipt or reestimate swing, is not new money).
        if b25 < 500 or b24 < -100:
            continue
        if not (added >= 500 and b25 >= 2 * b24 and (b24 <= 100 or a[2].startswith(("Department of Homeland", "Department of Defense")))):
            continue
        if b24 > 100:
            outs = [0.0 if y < 2025 else max(0.0, outs[i] - (b24 if y == 2025 else (a[9][i] or 0)))
                    for i, y in enumerate(X.Y)]
        left, capped = float(added), []
        for i, y in enumerate(X.Y):
            v = 0.0 if y < 2025 else max(0.0, min(outs[i], left))
            left -= v
            capped.append(v)
        res.append((a, added, capped))
    return res


def mandatory_2025(X):
    """New FY2025 mandatory authority (new_money_2025) and CBO's projected outlays of that new money."""
    rows, tot_ba, tot_out, tot_late = [], 0.0, 0.0, 0.0
    for a, added, outs in new_money_2025(X):
        o = sum(outs[X.I[y]] for y in range(2026, 2036))
        late = sum(outs[X.I[y]] for y in range(2029, 2036))
        rows.append((a, added, o, late))
        tot_ba += added; tot_out += o; tot_late += late
    rows.sort(key=lambda t: -(t[1] or t[2]))
    eoir = X.series([("acct", "015-0339:discretionary"), ("acct", "015-0339:mandatory")], "ba")
    eoir_out = sum(X.series([("acct", "015-0339:discretionary"), ("acct", "015-0339:mandatory")], "out")[X.I[y]] for y in range(2026, 2036))
    ice = [r for r in rows if r[0][2].startswith("Department of Homeland")]
    ice_ba = sum(r[1] for r in ice); ice_out = sum(r[2] for r in ice); ice_late = sum(r[3] for r in ice)
    dod = [r for r in rows if r[0][2].startswith("Department of Defense")]
    dod_ba = sum(r[1] for r in dod); dod_out = sum(r[2] for r in dod); dod_late = sum(r[3] for r in dod)
    t = table(["Account (mandatory)", "Agency", "New FY2025 BA $B (increase over FY2024)", "FY2026-35 outlays of the new money $B (CBO)", "of which FY2029-35"],
              [[a[1][:60], a[2][:32], bn(b25), bn(o), bn(l)] for a, b25, o, l in rows[:16]])
    return t + "\n\n" + "\n".join([
        "- All such accounts: new FY2025 budget authority $%sB; CBO's outlays from them FY2026-35 $%sB (%d accounts), of which $%sB (%.0f%%) falls in FY2029-35, after the plan starts. CBO's outlay timing is a projection; the obligation schedule is separately uncertain." % (bn(tot_ba), bn(tot_out), len(rows), bn(tot_late), 100 * tot_late / tot_out),
        "- Homeland Security's share: $%sB of new FY2025 authority, $%sB of FY2026-35 outlays ($%sB in FY2029-35). Defense's: $%sB and $%sB ($%sB in FY2029-35) (OMB records defense's FY2025 authority in the regular accounts; CBO projects its spend-out in separate 'Reconciliation' accounts, so the two columns do not pair row by row)." % (bn(ice_ba), bn(ice_out), bn(ice_late), bn(dod_ba), bn(dod_out), bn(dod_late)),
        "- The immigration courts (EOIR, discretionary and mandatory): FY2024 BA $%sB, FY2025 $%sB, FY2026 $%sB; FY2026-35 outlays $%sB." % (
            bn(eoir[X.I[2024]]), bn(eoir[X.I[2025]]), bn(eoir[X.I[2026]]), bn(eoir_out)),
        "- New FY2025 mandatory authority for Homeland Security per dollar of new FY2025 mandatory authority for the immigration courts: **%.0f to 1**." % (
            ice_ba / X.by_key["015-0339:mandatory"][9][X.I[2025]]),
    ])


def _policy_out(X, ids, y):
    s = 0.0
    for p in X.plan:
        if p["kind"] == "policy_outlay" and p["policy_id"] in ids:
            s += p["values"].get(y, 0.0)
    return s


def footprints(X):
    rows = []
    for oid, label, plan in FOOTPRINTS:
        s = X.series([("group", "PRG-FOOTPRINT-" + oid)], "out")
        rows.append([oid, label, bn(X.real(s, 2019)), bn(X.real(s, 2024)), bn(X.real(s, 2026)), bn(X.real(s, 2036)),
                     pc(chg(X.real(s, 2024), X.real(s, 2036))), "%.2f" % X.pct(s, 2024), "%.2f" % X.pct(s, 2036), plan])
    s1 = X.series([("group", "PRG-FOOTPRINT-" + FOOTPRINTS[0][0])], "out")
    fall = (X.pct(s1, 2024) - X.pct(s1, 2036)) / 100.0 * X.gdp[X.I[2036]]
    fam1 = _policy_out(X, {"FAM-1"}, 2036)
    return table(["Outcome", "Footprint (outlays)", "FY2019 $B", "FY2024", "FY2026", "FY2036", "Real FY2024 to FY2036",
                  "% GDP FY2024", "% GDP FY2036", "Booked plan rows that act on it"], rows) + (
        "\n\nOUT-01's fall in share of GDP, FY2024 to FY2036, is $%sB at FY2036's GDP; the booked child benefit (FAM-1) is $%sB in FY2036 (nominal)." % (bn(fall), bn(fam1)))


def no_row(X):
    rows = []
    for label, gid in NO_ROW:
        s = X.series([("group", gid)], "out")
        outs = ", ".join(X.groups[gid]["outcomes"].split(";")) or "none (research)"
        rows.append([label, outs, bn(X.real(s, 2019)), bn(X.real(s, 2024)), bn(X.real(s, 2026)), bn(X.real(s, 2036)),
                     pc(chg(X.real(s, 2024), X.real(s, 2036)))])
    return table(["Existing program (outlays, FY2026 dollars)", "Outcomes it bears on", "FY2019 $B", "FY2024", "FY2026",
                  "FY2036", "Real FY2024 to FY2036"], rows)


def candidates(X):
    def acct(keys, measure="out"):
        return X.series([("acct", k) for k in keys], measure)
    rows = []
    def add(label, s, basis):
        rows.append([label, bn(s[X.I[2024]]), bn(s[X.I[2026]]), bn(s[X.I[2036]]),
                     bn(sum(s[X.I[y]] for y in range(2027, 2037))), basis])
    add("Farm commodity payments (Commodity Credit Corporation fund)", acct(["012-4336:mandatory"]),
        "No outcome in outcomes.md; the plan touches crop insurance (settlement S09) but not commodity payments")
    add("Crop insurance (Federal Crop Insurance Corporation fund)", acct(["012-4085:mandatory"]),
        "Settlement S09 already books a reform; a deeper one is a candidate")
    dhs = [0.0] * len(X.Y)
    for a, _, outs in new_money_2025(X):
        if a[2].startswith("Department of Homeland"):
            for i, v in enumerate(outs):
                dhs[i] += v
    add("FY2025 mandatory Homeland Security funds still spending out", dhs,
        "New-money outlays of the accounts in the block below (ICE and CBP operations included, their baseline netted out). IMM-3.07 redirects unobligated wall money (booked at zero); the rest of the FY2025 balances are not addressed")
    dod = [a[0] for a in X.accounts if a[5] == "mandatory" and "Reconciliation" in a[1]]
    add("Defense 'Reconciliation' accounts (FY2025 mandatory defense money)", acct(dod),
        "Settlement S07/S08 restructure defense from FY2036; these balances spend out earlier")
    defense = [0.0] * len(X.Y)
    for y in X.Y:
        defense[X.I[y]] = X.base[y]["out_disc_defense"] * 1000
    add("Discretionary defense (whole category)", defense,
        "Already the largest booked saving (S07, S08); listed for scale")
    return table(["Candidate (outlays, nominal $B)", "FY2024", "FY2026", "FY2036", "FY2027-36", "Where the plan stands"], rows)


def _breaks(spine, hist):
    """Accounts with lines from one source only and at least $50M of outlays (FY2026 for CBO only, FY2025 for OMB
    only), keyed as the explorer keys them: (CBO-only list, OMB-only list) of (key, outlays)."""
    import build_ledger as BL
    def agg(lines, y):
        keys, v = set(), collections.defaultdict(float)
        for l in lines:
            k = BL._key(l)
            keys.add(k)
            if l["kind"] == "outlay" and l["FY%d" % y] != "":
                v[k] += float(l["FY%d" % y])
        return keys, v
    ck, cv = agg(spine, 2026)
    hk, hv = agg(hist, 2025)
    return ([(k, cv[k]) for k in ck - hk if abs(cv[k]) >= 50], [(k, hv[k]) for k in hk - ck if abs(hv[k]) >= 50])


def series_breaks(X):
    import build_ledger as BL
    spine = BL.cbo_lines()
    raw = BL.omb_lines(BL.OMB_OUTLAYS, "outlay") + BL.omb_lines(BL.OMB_BA, "budget_authority")
    c0, h0 = _breaks(spine, raw)
    c1, h1 = _breaks(spine, BL.apply_crosswalk(spine, raw))
    pos = lambda rows: sum(max(v, 0) for _, v in rows)
    xw = L.crosswalk()
    rules = collections.Counter(r["rule"] for r in xw)
    un = L.unmatched()
    kinds = collections.Counter((r["side"], r["kind"]) for r in un)
    prog = sorted((r for r in un if r["kind"] == "program_account"), key=lambda r: -abs(float(r["FY2025"] or r["FY2026"] or 0)))
    t = table(["Still unjoined: largest program accounts (outlays, $B)", "Account", "Agency", "Stops after FY2025 (FY2025)", "Starts in FY2026 (FY2026)"],
              [[r["title"][:58], r["account_key"], r["agency"][:34], bn(float(r["FY2025"])) if r["FY2025"] else "", bn(float(r["FY2026"])) if r["FY2026"] else ""]
               for r in prog[:14]])
    return "\n".join([
        "- Before the crosswalk, accounts the explorer showed only from FY2026 (CBO, no OMB history), at least $50M: **%d**, $%sB of positive FY2026 outlays; accounts that stopped after FY2025 (OMB only): **%d**, $%sB of positive FY2025 outlays." % (
            len(c0), bn(pos(c0)), len(h0), bn(pos(h0))),
        "- The crosswalk (`models/data/budget/accounts/crosswalk.csv`, %d rows for %d OMB accounts: %s) joins history to projection where the two sources number a program differently. After it: **%d** start in FY2026 ($%sB) and **%d** stop after FY2025 ($%sB)." % (
            len(xw), len({r["omb_account"] for r in xw}), ", ".join("%s %d" % kv for kv in sorted(rules.items())), len(c1), bn(pos(c1)), len(h1), bn(pos(h1))),
        "- What is left is listed in `crosswalk-unmatched.csv`, by kind: program accounts %d stopping, %d starting; receipt and pseudo-accounts %d stopping, %d starting; net interest %d stopping, %d starting. Receipt and interest lines are offsetting entries that net within their category; the program accounts are mostly real starts and stops (the 2025 law's new defense and homeland security accounts, loan program accounts that hold only reestimates, programs that ended)." % (
            kinds[("history_only", "program_account")], kinds[("projection_only", "program_account")],
            kinds[("history_only", "receipt_or_pseudo_account")], kinds[("projection_only", "receipt_or_pseudo_account")],
            kinds[("history_only", "net_interest")], kinds[("projection_only", "net_interest")]),
        "", t])


def headlines(X):
    b = X.base
    g = lambda y, c: 100 * b[y][c] / b[y]["gdp"]
    h = lambda y: g(y, "out_medicare_net") + g(y, "out_health_other")
    d_tot = g(2036, "out_total") - g(2024, "out_total")
    parts = [("net interest", g(2036, "out_net_interest") - g(2024, "out_net_interest")),
             ("health", h(2036) - h(2024)),
             ("Social Security", g(2036, "out_social_security") - g(2024, "out_social_security")),
             ("defense discretionary", g(2036, "out_disc_defense") - g(2024, "out_disc_defense")),
             ("nondefense discretionary", g(2036, "out_disc_nondefense") - g(2024, "out_disc_nondefense")),
             ("other mandatory", g(2036, "out_other_mandatory") - g(2024, "out_other_mandatory"))]
    snap = X.series([("acct", "012-3505:mandatory")], "out")
    tanf = X.series([("acct", "075-1552:mandatory")], "out")
    nd = sorted(x["c26"] for x in nondefense(X))
    return "\n".join([
        "- Outlays rise from %.2f%% of GDP in FY2024 to %.2f%% in FY2036 (%+.2f points): %s." % (
            g(2024, "out_total"), g(2036, "out_total"), d_tot, "; ".join("%s %+.2f" % p for p in parts)),
        "- Net interest passes defense in FY2024 (%.2f%% against %.2f%%) and passes Medicare net of premiums by FY2036 (%.2f%% against %.2f%%)." % (
            g(2024, "out_net_interest"), g(2024, "out_disc_defense"), g(2036, "out_net_interest"), g(2036, "out_medicare_net")),
        "- The median nondefense bureau changes by %s in real budget authority from FY2024 to FY2026; CBO's baseline then holds it about level in real terms while GDP grows, so nondefense discretionary outlays fall from %.2f%% of GDP (FY2024) to %.2f%% (FY2036)." % (
            pc(statistics.median(nd), 1), g(2024, "out_disc_nondefense"), g(2036, "out_disc_nondefense")),
        "- SNAP falls from %.3f%% of GDP (FY2024) to %.3f%% (FY2036), %s in real terms; TANF stays at $%sB nominal through FY2036, %s in real terms from FY2024." % (
            X.pct(snap, 2024), X.pct(snap, 2036), pc(chg(X.real(snap, 2024), X.real(snap, 2036))),
            bn(tanf[X.I[2036]]), pc(chg(X.real(tanf, 2024), X.real(tanf, 2036)))),
    ])


BLOCKS = collections.OrderedDict([
    ("headlines", headlines), ("categories", categories), ("nondefense-summary", nondefense_summary),
    ("nondefense", nondefense_table), ("flat", flat_nominal), ("mandatory", mandatory_table),
    ("fy2025-mandatory", mandatory_2025), ("footprints", footprints), ("no-row", no_row),
    ("candidates", candidates), ("breaks", series_breaks),
])


def render_all(X=None):
    X = X or Data()
    return collections.OrderedDict((k, f(X)) for k, f in BLOCKS.items())


def apply(text, blocks):
    for k, body in blocks.items():
        pat = re.compile(r"(<!-- insights:%s:start -->\n).*?(\n<!-- insights:%s:end -->)" % (re.escape(k), re.escape(k)), re.S)
        if not pat.search(text):
            raise SystemExit("the note has no block %s" % k)
        text = pat.sub(lambda m: m.group(1) + body + m.group(2), text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--note", default=NOTE)
    a = ap.parse_args()
    blocks = render_all()
    if not (a.write or a.check):
        for k, v in blocks.items():
            print("## %s\n\n%s\n" % (k, v))
        return
    with open(a.note) as f:
        old = f.read()
    new = apply(old, blocks)
    if a.check:
        if new != old:
            raise SystemExit("%s is stale: run insights.py --write" % a.note)
        print("insights note is current")
        return
    with open(a.note, "w") as f:
        f.write(new)


if __name__ == "__main__":
    main()
