#!/usr/bin/env python3
"""build_scenario_app.py: the scenario app, first version (R24.4a, an Opus draft for Fable 2b's critique).

Role: writes `scenario-app.html`, one self-contained page where Espen edits federal spending by program group,
account or plan line over FY2029-2036, and receipts by tax line or the plan's own tax lines (version 3, R24.6), switches on what-if cases, and compares scenarios on the whole federal budget
(outlays, receipts, the deficit and debt held by the public). Status: R24.4a draft, December 3, 2026. Generated;
never edit the page by hand. It changes no adopted input, baseline or booked figure, and books nothing.

  python3 models/tools/budget/scenario-app/build_scenario_app.py            # rewrite the page
  python3 models/tools/budget/scenario-app/build_scenario_app.py --check    # fail if the page is stale
  python3 models/tools/budget/scenario-app/build_scenario_app.py --print    # print the what-if cases' effects
  ... --budget build/whole-federal-budget.csv --audit build/recovery-budget-audit.csv
                                                 # read the freshly rebuilt whole budget and audit, not the committed ones

What it reads (all committed files; nothing is fetched):
  * the account ledger through the explorer's own builder (`../accounts/build_explorer.py`): every account's
    outlays FY2010-2036 (OMB history, CBO's projection) and the booked plan's allocated change;
  * `models/data/budget/accounts/groups.csv` (program groups) and `policy-layer.csv` (the plan's lines by account);
  * `models/data/whole-federal-budget.csv` (or `--budget`'s copy): current law and the booked plan, FY2029-2056;
  * `legacy/sources/recovery-budget-audit.csv` (or `--audit`'s copy; case `mixed`): the booked lines the what-if
    cases take out, and the plan lines' labels;
  * the fiscal engine (`../engine/fiscal-model.py`): its marginal interest rate, its component paths (`row_path`)
    and its rate-shift rule (`rate_shift_interest`), read from `models/data/fiscal-baseline.csv`;
  * `models/bookings/health_booking.py`: the half pass-through ratio (review F-3);
  * `models/data/budget/receipts/` (R24.6): receipts by source (`by-source.csv`) and JCT's tax expenditures, which the
    page shows beside receipts and never adds to a total.

Debt arithmetic in the page is illustrative: an edit's primary change is rolled into debt at the engine's marginal
rate with half a year of interest on the year's own flow (`fiscal-model.py` `debt_roll`), on top of the booked path.
It leaves out the settlement's interactions, the trust funds and macroeconomic feedback. R24.4b's full recompute
(`run.py --reform`) is the version a memo may quote.
"""
import argparse, csv, json, os, re, sys, importlib.util, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(BUDGET, "..", "..", ".."))
sys.path.insert(0, os.path.join(BUDGET, "accounts"))
sys.path.insert(0, BUDGET)
import ledger as L            # noqa: E402
import build_explorer as BE   # noqa: E402
import build_ledger as BL     # noqa: E402

TEMPLATE = os.path.join(HERE, "scenario-template.html")
OUT = os.path.join(HERE, "scenario-app.html")
APP_VERSION = "0.6.8"   # 0.6.8: round 3 step 8, top-income thresholds (the surtax's line, C43's and HS3's, priced on IRS Statistics of Income data by top_income.py; people's response at the plan's rates a labeled range); 0.6.7: round 3 step 7 (part 2), threshold levers priced at stored household-model runs and "Ask for a full run"; 0.6.6: round 3 step 7 (part 1), the child benefit's amounts priced by one household-model run each; 0.6.5: step 5's follow-up, paid leave's contributions and the VAT spread gross as D3 counts them (Codex on #692); round 3 step 5: the six goals in one table, badged, and who gains and who pays by income fifth in FY2040 from the D3 keys, with what the year hides; step 6 (0.6.3): the balancer, "What else must give?" (pick another lever and the page sizes it to hold FY2056 debt at the booked figure or under the goal, then fills its card; nothing is applied); step 2: the lever card (the registry's policies as cards of their own numbers, linked lines moving together, one lever per line); step 4 (round 3): program groups by appropriation title for defense and the VA, built from the ledger's account names, with the share of the agency's outlays they cover; v6 (round 3) step 3: one search across everything, levers first, a browse list by plan area; v5 step 2: budget authority for groups, the economy's feedback and people's response as labeled ranges; step 1: every plan line named, the page reordered, charts that fit the screen and zoom; v4 step 4: the budget by category; step 3: fund-paid lines counted with the fund's rule; step 2: the trust funds (Social Security's reserves and 75-year balance), the payroll and excise offset, interest per edit
YB = list(range(2029, 2057))          # the whole-budget years the page shows
EDIT = list(range(2029, 2037))        # years an edit sets by account; after FY2036 it holds its FY2036 share of GDP
HIST_SHOWN = 2015                     # the page's charts start here (FY2015-2024 gives the pre-2025 reference)
GOAL_FY2056 = 100.0                   # DEC-2026-12-03-01: under 100% of GDP by FY2056
MILESTONE_FY2056 = 110.0              # DEC-2026-11-25-13, now a milestone on the way
# The programs the national health plan replaces (HLT-7): booked net, so their accounts show current law after the
# switch, labeled on the page (Espen's artifact comment, December 3; DEC-2026-12-01-25 decides the gross view later)
REPLACED_GROUPS = ("PRG-MEDICARE", "PRG-MEDICAID", "PRG-CHIP", "PRG-ACA-PREMIUM-CREDITS")


def _module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


F = _module("sa_fiscal", os.path.join(BUDGET, "engine", "fiscal-model.py"))
B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))


BUDGET_CSV = os.path.join(ROOT, "models", "data", "whole-federal-budget.csv")


def whole_budget(path=None):
    """Current law and the booked plan, FY2026-2056, from `whole-federal-budget.csv`: the committed copy, or `path`
    (run-all.sh passes the copy it has just rebuilt, so the page never reads a stale budget after a rebuild)."""
    out = {"current_law": {}, "booked_plan": {}}
    with open(path or BUDGET_CSV, newline="") as f:
        for r in csv.DictReader(f):
            if r["scenario"] in out:
                out[r["scenario"]][int(r["year"])] = {k: float(v) for k, v in r.items() if k.endswith("_bn")}
    return out


AUDIT_CSV = os.path.join(ROOT, "legacy", "sources", "recovery-budget-audit.csv")


def audit(path=None):
    """{line: {year: primary deficit change, $B}} for the booked case."""
    out = {}
    with open(path or AUDIT_CSV, newline="") as f:
        for r in csv.DictReader(f):
            if r["case"] == "mixed":
                d = out.setdefault(r["line"], {})
                d[int(r["year"])] = (float(r["revenue_change_bn"]), float(r["primary_outlay_change_bn"]))
    return {k: {y: v.get(y, (0.0, 0.0)) for y in range(2026, 2057)} for k, v in out.items()}


def component(owner, name):
    for n, amt, p in F.PR.COMPONENTS[owner]:
        if n == name:
            return F.row_path(B, amt, p, p.get("years"))
    raise KeyError(owner + "/" + name)


def half_passthrough_ratio():
    """Share of the exclusion's revenue lost if employers pass only half their premium savings into pay: the health
    booking's own low case, $370B of $1,042.5B in FY2040 (`health_booking.py`, care review F-3)."""
    sys.path.insert(0, os.path.join(ROOT, "models", "bookings"))
    sys.path.insert(0, os.path.join(ROOT, "models", "tools"))
    import health_booking as H   # noqa: E402
    return H.HALF_PASSTHROUGH_FY2040 / H.health_path()["excl"][2040]


def what_ifs(wfb, audit_csv=None):
    """The what-if cases of DEC-2026-12-03-05 and -12, each as yearly changes to the booked plan ($B):
    `rev` (receipts), `out` (primary outlays) and `int` (net interest added directly, the rate case only);
    the page rolls rev and out into interest and debt. Positive out or negative rev adds to the deficit."""
    A = audit(audit_csv)
    line = lambda pre: next(v for k, v in A.items() if k.startswith(pre))
    s15, s16, s05 = line("Settlement S15:"), line("Settlement S16:"), line("Settlement S05:")
    s20, s21 = line("Settlement S20:"), line("Settlement S21:")   # C5, the VAT's price step: it goes with the VAT
    hx, hex_ = A["HX"], A["HEX"]
    k = half_passthrough_ratio()
    s22 = line("Settlement S22:")   # the holdout states' gap (DEC-2026-12-04-12): a payment the plan already goes without
    # HLT-7/states-payment is the states' share beyond the 50% plan spending nets: at share S (0.9 since the states keep
    # 10%, DEC-2026-12-04-09; S05's share, the same rate for health and long-term care) the whole payment is S / (S - 0.5)
    # times it (2 at 100%)
    share = next(it for it in json.load(open(os.path.join(ROOT, "models", "data", "inputs", "settlement.json")))["items"]
                 if it["id"] == "S05")["params"]["share"]
    health = {y: -share / (share - 0.5) * component("HLT-7", "states-payment").get(y, 0.0) for y in YB}   # receipts, positive
    ltc = {y: -component("HLT-9", "states-payment").get(y, 0.0) - s05[y][1] - s22[y][1] for y in YB}
    cap = {y: -component("HLT-7", "national-budget").get(y, 0.0) for y in YB}                # the savings, positive
    debt = {y: wfb["booked_plan"][y]["debt_public_bn"] for y in YB}
    rate = F.rate_shift_interest(B, lambda y: debt[y], 1.0, 2035, F.read_rollover())
    r1 = lambda d: [round(d.get(y, 0.0), 3) for y in YB]
    cases = [
        dict(id="vat", label="The VAT fails",
             what="The 2.88% VAT from FY2035 (settlement S15) is never enacted, and neither is its rebate (S16) nor "
                  "its price step (S20, S21: no price rise lifts indexed benefits, and the offset stays).",
             basis="DEC-2026-12-03-05; the booked lines Settlement S15, S16, S20 and S21 in the recovery audit (case mixed)",
             rev=r1({y: -s15[y][0] - s21[y][0] for y in YB}), out=r1({y: -s16[y][1] - s20[y][1] for y in YB})),
        dict(id="passthrough", label="Employers pass through only half the health savings",
             what="Half of the premiums employers stop paying reaches workers as taxable pay, instead of all of it "
                  "(CBO's convention, which the booking uses). Income and payroll tax on the other half is lost.",
             basis="DEC-2026-12-03-05; the booked exclusion revenue net of the employer contribution (HX + HEX), "
                   "times the health booking's own low-case share, %.1f%% (Anand 2017, EV-CAR-299; care review F-3)" % (100 * k),
             rev=r1({y: -k * (hx[y][0] + hex_[y][0]) for y in YB}), out=r1({})),
        dict(id="states", label="The states' payment is struck",
             what="A court bars the states' payments into the plan (health from FY2031, long-term care from FY2035) "
                  "and nothing replaces them. About $680B in FY2040 at the states' 90% (about $771B at 100%).",
             basis="DEC-2026-12-03-05, -07, DEC-2026-12-04-09; the engine's components HLT-7/states-payment (scaled to "
                   "the whole payment: the rest is netted in plan spending), HLT-9/states-payment and Settlement S05, less "
                   "the holdout states' gap already booked (S22), as in PR #571's re-check",
             rev=r1({}), out=r1({y: health[y] + ltc[y] for y in YB})),
        dict(id="healthcap", label="Health's budget cap is missed",
             what="The national health budget's savings (D2) never arrive: the plan spends what the cap was to save.",
             basis="DEC-2026-12-03-05; the engine's component HLT-7/national-budget ($248.9B in FY2040); the "
                   "settlement's own risk row is +$243.4B (2-settlement.md part 5)",
             rev=r1({}), out=r1(cap)),
        dict(id="rates", label="Interest rates one point higher",   # Fable review small fix 5: interest only until the inflation half exists
             what="Every interest rate is 1 point higher from FY2035, reaching existing debt as it rolls over. Growth, "
                  "revenue and spending stay on their paths: this is the interest effect only. Higher inflation would also "
                  "raise nominal GDP and receipts; that half waits on the estimation-bias audit.",
             basis="DEC-2026-12-03-12; the debt-gap review's rate stress (debt-gap-results.md part 5, +100 bp from "
                   "FY2035) with the engine's rate_shift_interest and Treasury's maturity structure",
             rev=r1({}), out=r1({}), int=r1(rate), shift=1.0, shift_from=2035),
    ]
    return cases


RISKS_CSV = os.path.join(ROOT, "dossiers", "foundations", "risk", "risks.csv")
RISK_REGISTER = os.path.join(ROOT, "models", "tools", "risk_register.py")
# Which side of the budget a register risk sized in $B lands on: a tax struck down or yielding less is lost receipts;
# a cost is added outlays (the register's `kind`)
RISK_REVENUE_KINDS = ("legal", "revenue yield")
# A backup the register describes as covering the risk in full through receipts (the base rate's steps, G13, G23):
# switched on, the page offsets the case's whole first-round cost with receipts. A backup that is "None", undecided,
# a later start or a plan to Congress has no switch.
RISK_BACKUP_COVERS = ("The base rate", "A deferral charge, then a surcharge, then the base rate")


def risk_rows():
    with open(RISKS_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def risk_cases(cases):
    """Espen's answer D (v2): every sized register risk as a what-if, with a switch for its backup.

    A risk the app already carries (`app:CASE`) gets its register id and backup on that case; a risk sized from booked
    lines (`items:`) or from its source's figures (`anchors:`) becomes a case of its own, its yearly cost computed by
    the register's own code (`models/tools/risk_register.py`, imported by path; it imports this file only inside
    `app_cases`, so there is no cycle). A backup that covers the risk through receipts becomes a case `backup-ID`
    with `backup_of`, counted only while its risk is on. Returns the cases, the existing ones updated in place."""
    spec = importlib.util.spec_from_file_location("risk_register", RISK_REGISTER)
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    rules = list(csv.DictReader(R.G.read(R.G.RULES).splitlines()))
    paths = R.G.read(R.PATHS)
    by = {c["id"]: c for c in cases}
    out = list(cases)
    for r in risk_rows():
        sz = R.parse_size(r["size"])
        if sz[0] == "not_sized":
            continue
        if sz[0] == "app":
            c = by[sz[1]]
        else:
            path = R.items_path(sz[1], paths) if sz[0] == "items" else R.anchors_path(sz[1], sz[2], rules)
            cost = {y: path.get(y, 0.0) for y in YB}
            rev = r["kind"] in RISK_REVENUE_KINDS
            c = dict(id="risk-" + r["id"].lower(), label=r["risk"].split(":")[0],
                     what=r["risk"] + ". " + ("Lost receipts" if rev else "Added outlays") + " as the risk register sizes it; GDP and rates unchanged.",
                     basis="the risk register (%s, %s): %s" % (r["id"], r["size"], r["size_source"]),
                     rev=[round(-cost[y], 3) if rev else 0.0 for y in YB], out=[0.0 if rev else round(cost[y], 3) for y in YB])
            if sz[0] == "items":
                c["lines"] = ["SETTLEMENT-" + n for n in sz[1]]
            out.append(c)
        c["risk"] = r["id"]
        c["backup"] = r["backup"]
        c["backup_standing"] = r["standing"]
        if r["backup"].startswith(RISK_BACKUP_COVERS) and not (c.get("int") or c.get("shift")):
            out.append(dict(id="backup-" + c["id"], backup_of=c["id"], label="Its backup: " + r["backup"].split(" (")[0],
                            what="The register's backup for %s (%s; %s): receipts rise by the case's first-round cost each year, "
                                 "so the case's deficit effect is offset in full, an upper bound on what the backup does. Who pays "
                                 "is in the register (%s)." % (r["id"], r["backup"], r["standing"], r["households"]),
                            basis="the risk register (%s, backup)" % r["id"],
                            rev=[round(c["out"][i] - c["rev"][i], 3) for i in range(len(YB))], out=[0.0] * len(YB)))
    return out


def roll(primary, shift=0.0, shift_from=9999):
    """The page's debt arithmetic in Python (for --print and the tests): fiscal-model.py debt_roll from FY2029."""
    prev, I, D = 0.0, {}, {}
    for y in YB:
        r = F.marginal_rate(B, y) + (shift / 100 if y >= shift_from else 0.0)
        I[y] = r * prev + r * primary.get(y, 0.0) / 2
        prev += primary.get(y, 0.0) + I[y]
        D[y] = prev
    return I, D


def case_path(wfb, c):
    prim = {y: c["out"][i] - c["rev"][i] for i, y in enumerate(YB)}
    I, D = roll(prim, c.get("shift", 0.0), c.get("shift_from", 9999))
    cum, res = 0.0, {}
    for i, y in enumerate(YB):
        b = wfb["booked_plan"][y]
        add = c.get("int", [0.0] * len(YB))[i]
        cum += add
        deficit = b["deficit_bn"] + prim[y] + I[y] + add
        res[y] = dict(deficit_pct=100 * deficit / b["gdp_bn"], debt_pct=100 * (b["debt_public_bn"] + D[y] + cum) / b["gdp_bn"])
    return res


P4_MEMO = os.path.join(ROOT, "dossiers", "foundations", "fair-financing", "memos", "R07-R17-P4-trims.md")
P4_PRICING = os.path.join(ROOT, "dossiers", "foundations", "fair-financing", "memos", "R07-R17-P4-trims-pricing.py")
# Espen's own trims (the lead, December 6, from Espen's P4 page): meals kept universal (row 4 out). The page shows the
# set at the booked VAT with both rates held until the lead names the ceiling and holds that go with it.
ESPEN_P4 = ["1", "2", "3", "5", "24", "7", "8", "10", "32", "34", "33", "17", "17h", "9", "12", "13"]
# Row 30 (the DHS rescission) is Espen's too, but marked uncertain ("if there's any left"): its own switch, off in the set
UNCERTAIN_P4 = ("30",)
# The lead's recommended way on to 95% (December 6): physicians at 1.00 (17b in place of 17h) and reserve row 21
RECOMMENDED_P4 = [i for i in ESPEN_P4 if i != "17h"] + ["17b", "21"]


def _p4_module():
    """The P4 memo's own pricing script, imported (it prints only when run as a script)."""
    argv = sys.argv[:]
    try:
        spec = importlib.util.spec_from_file_location("p4_pricing", P4_PRICING)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
    finally:
        sys.argv = argv
    # The audit's corrections already booked leave the memo's starting point there (its BOOKED_CORRECTIONS), so the
    # page does not count them twice.
    return m




def p4_data():
    """Package P4 (memo R07-R17-P4-trims, draft, not decided) as yearly series the page can add up: the starting
    point (the unbooked list and the audit's corrections), P2's top-end measures, the VAT step per point above the
    booked 2.88%, and every row of the trim menu, each with the fund that pays for it. Every item is the memo's own
    quick-estimate item ('yearly:FY:% of GDP' or 'once:FY:$B'), turned into $B a year on goal_cost.py's GDP path, so
    the page's debt rule reproduces the memo's figures (test_scenario_app.py checks every ready-made set)."""
    P = _p4_module()
    gdp = {int(r["year"]): float(r["gdp_bn"]) for r in P.RULES}

    def series(items):
        s = {y: 0.0 for y in YB}
        for it in items:
            k, yr, a = it.split(":")
            yr, a = int(yr), float(a)
            if k == "once":
                s[yr] += a
            else:
                for y in YB:
                    if y >= yr:
                        s[y] += a / 100 * gdp[y]
        return [round(s[y], 4) for y in YB]

    names = dict(re.findall(r'^\("(\S+) ([^"]+)",\[', open(P4_PRICING).read(), re.M))
    memo = {}
    for line in open(P4_MEMO):
        m = re.match(r"^\| (\d+[a-z]?) \| ([^|]+) \| ([^|]+) \|", line)
        if m and m.group(1) in P.C:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            memo[m.group(1)] = {"line": cells[1], "change": cells[2], "who": cells[6] if len(cells) > 6 else ""}
    group = {}
    for g, ids in (("fewer", P.FEWER), ("providers", P.PROVIDERS), ("services", P.SERVICES), ("cash", P.CASH)):
        for i in ids:
            group[i] = g
    trims = []
    for i, items in P.C.items():
        m = memo.get(i, {})
        trims.append({"id": i, "line": m.get("line", ""), "label": m.get("change") or names.get(i, i),
                      "who": m.get("who", ""), "fund": P.FUND.get(i, "GF"), "group": group.get(i, "other"),
                      "not_recommended": i in P.NOT_RECOMMENDED, "illustrative": i == "30", "uncertain": i in UNCERTAIN_P4,
                      "replaces": P.REPLACES.get(i), "s": series(items)})
    nocash = [i for i in P.ORDER if i not in P.CASH]
    sets = []

    def add(sid, label, step, hold, ids, solved=None):
        items = P.base(hold) + (P.vat(step) if step else []) + P.trims(ids, hold)
        sets.append({"id": sid, "label": label, "footing": True, "top": True, "vat": step, "hold": list(hold),
                     "trims": list(ids), "check": round(P.run(items)[0], 3)})

    for lab, st in P.CEIL.items():
        ok, (_, ids, _, _) = P.solve(st)
        add("p4-" + str(st), "P4 at a VAT of %s, every fund netted%s" % (lab, "" if ok else " (short of 95%)"), st, (), ids)
    ok, (_, ids, _, _) = P.solve(0.0, hold=("HF", "EF"), order=nocash)
    add("p4-held", "P4 at the booked VAT, both fund rates held, no cash cut", 0.0, ("HF", "EF"), ids)
    add("p4-espen", "Espen's choices (meals kept universal), booked VAT, both fund rates held; row 30 (uncertain) off", 0.0, ("HF", "EF"), ESPEN_P4)
    add("p4-recommended", "Espen's choices with physicians at 1.00 (17b for 17h) and reserve row 21, booked VAT, both held; row 30 off",
        0.0, ("HF", "EF"), RECOMMENDED_P4)
    hf_keep, ef_keep, lf_keep = P.NET["HF"], P.NET["EF"], P.NET["LF"]
    return {
        "status": "draft, not decided",
        "source": "memo R07-R17-P4-trims and its pricing script (quick estimates, not model runs)",
        "unbooked": series(P.UNBOOKED),
        "corr": series(P.scaled(sum((v for k, v in P.CORRECTIONS.items() if k != "C4"), []), P.SCALE)),
        "c4": series(P.scaled(P.CORRECTIONS.get("C4", []), P.SCALE)),   # empty once C4 is booked (batch 3)
        "top": [{"id": k, "label": lab, "s": series(P.LEVERS[k])} for k, lab in (
            ("SURMOVE", "The AGI surtax from FY2037, not FY2040"), ("SUR3", "A third surtax point from FY2037"),
            ("G11L", "The G11 band ($10-50M)"))],
        "vat_point": series(P.vat(1.0)), "vat_booked": 2.88,
        "ceilings": [{"label": lab, "step": st} for lab, st in P.CEIL.items()],
        "net": {"HF": [hf_keep[0], round(hf_keep[1], 6)], "EF": [ef_keep[0], round(ef_keep[1], 6)],
                "LF": [lf_keep[0], round(lf_keep[1], 6)]},
        "trims": trims, "sets": sets,
        "households": [[c.strip().replace("**", "") for c in l.strip().strip("|").split("|")]
                       for l in open(P4_MEMO) if re.match(r"^\| \*\*(2\.88%|about [45]%)", l)],
    }


# Espen's answer B (December 6, the Fable review's question 2): a plan-line edit scales the line's own receipts where
# the line carries both; a line paid by a dedicated fund, or whose payment answers to another booked line, is locked
# until the full model recomputes it: its edit is shown, never added to the page's debt figure, and left out of the
# run.py reform (the recompute does not model the funds until R24.5).
EF_LINES = ("EDU-1", "EDU-3", "FAM-2")            # the education fund's lines (memo R07-R17-P4-trims, the fund column)
LOCK_OTHER = {"SETTLEMENT-S16": "the VAT rebate, paid by the VAT (S15)",
              "SETTLEMENT-S05": "the states' payment toward long-term care, which the plan's line nets"}


# Version 4 (diagnosis F2): a line a dedicated fund pays for is counted with the fund's own rule, as package P4's memo
# nets its trims (`p4_data()["net"]`): from the rule's first year the fund's rate answers part of a change and only the
# rest reaches the general fund, unless the reader holds the fund's rate. Lines whose payment answers to another booked
# line (LOCK_OTHER) stay locked until the full model takes them.
FUND_OF = {"paid by the health fund": "HF", "paid by the education fund": "EF"}


def locked_lines():
    """{plan line id: why it is locked}: the health fund's spending (settlement.json), the education fund's lines,
    and the lines whose payment answers to another booked line."""
    with open(os.path.join(ROOT, "models", "data", "inputs", "settlement.json")) as f:
        hf = json.load(f)["health_fund"]["spending"]
    out = {BL._policy_id(x if not x.startswith("Settlement ") else x + ":"): "paid by the health fund" for x in hf}
    out.update({x: "paid by the education fund" for x in EF_LINES})
    out.update(LOCK_OTHER)
    return out


# Program groups by budget function (Fable review small fix 10), for the big programs the explorer's groups leave out
FUNCTION_GROUPS = (("050", "Defense (budget function 050)"), ("650", "Social Security (budget function 650)"),
                   ("700", "Veterans' benefits and services (budget function 700)"), ("150", "International affairs and aid (budget function 150)"))
RECEIPT_ACCOUNT = re.compile(r"^\d{3}-\d{2}-\d{6}:")   # a receipt account (offsetting receipts), not a spending account


def is_offset_or_interest(key, func):
    """An account that is not program spending: net interest, or an offsetting receipt (hidden from the list unless
    searched for, Fable review small fix 9, and left out of the function groups)."""
    return key.endswith(":net_interest") or func in ("900", "950") or bool(RECEIPT_ACCOUNT.match(key))


def function_groups(accounts):
    out = []
    for f, label in FUNCTION_GROUPS:
        members = [[a[0], 1] for a in accounts if a[4] == f and not is_offset_or_interest(a[0], a[4])]
        if members:
            out.append({"id": "FN-" + f, "label": label, "outcomes": [], "members": members,
                        "basis": ["every spending account in budget function %s (OMB), offsetting receipts left out" % f]})
    return out


# Version 5.2 (round 3, step 4): program groups by appropriation title, built from the ledger's own account names.
# A title group is every spending account of one agency (in the ledger's agency name) whose title matches a pattern;
# the first matching title wins, so titles in one agency never overlap. Offsetting receipts and interest are left out,
# as in the function groups. HHS discretionary is not built: its titles are institute and program names (NIH's
# institutes, CDC, HRSA), not appropriation titles, so they do not sort cleanly.
TITLE_BASIS_YEAR = 2026
TITLE_AGENCIES = (
    ("DOD", "Department of Defense--Military Programs", "defense (budget function 050)", (
        ("MILCON", "Defense military construction and family housing",
         r"^(military construction|family housing|department of defense family housing)"),
        ("RDTE", "Defense research, development, test and evaluation (RDT&E)",
         r"^(research, development, test|operational test and evaluation)"),
        ("MILPERS", "Defense military personnel", r"^(military personnel|reserve personnel|national guard personnel)"),
        ("PROC", "Defense procurement", r"procurement|^shipbuilding and conversion"),
        ("OM", "Defense operation and maintenance", r"^(operation and maintenance|operation & maintenance|dod operation & maintenance)"),
    )),
    ("VA", "Department of Veterans Affairs", "the Department of Veterans Affairs", (
        ("MED", "VA medical care", r"^(medical services|medical community care|medical support and compliance|medical facilities)"),
        ("CONSTR", "VA construction", r"^construction, (major|minor) projects"),
        ("BENEFITS", "VA compensation, pensions and readjustment benefits", r"^(compensation and pensions|readjustment benefits)"),
    )),
)


def title_groups(accounts, years):
    """Title groups by agency (see above). Each group's basis says how it was built and the share of the agency's
    FY2026 outlays that its titles cover; `title_coverage` reports the share and what is left over."""
    i = years.index(TITLE_BASIS_YEAR)
    groups, coverage = [], []
    for code, agency, nm, titles in TITLE_AGENCIES:
        pool = [a for a in accounts if a[2] == agency and not is_offset_or_interest(a[0], a[4])]
        total = sum(a[5][i] or 0 for a in pool)
        taken, covered = set(), 0.0
        for tid, label, pat in titles:
            rx = re.compile(pat, re.I)
            mem = [a for a in pool if a[0] not in taken and rx.search(a[1])]
            taken |= {a[0] for a in mem}
            out = sum(a[5][i] or 0 for a in mem)
            covered += out
            if mem:
                groups.append({"id": "TT-%s-%s" % (code, tid), "label": label, "outcomes": [], "members": [[a[0], 1] for a in mem],
                               "basis": ["every spending account of %s whose ledger account name is an appropriation title of this kind (rule: TITLE_AGENCIES in build_scenario_app.py), "
                                         "offsetting receipts and interest left out; FY%d outlays $%.1fB, %.1f%% of the agency's spending accounts" % (agency, TITLE_BASIS_YEAR, out / 1000, 100 * out / total if total else 0)]})
        coverage.append({"agency": agency, "year": TITLE_BASIS_YEAR, "outlays_bn": round(total / 1000, 2), "covered_bn": round(covered / 1000, 2),
                         "covered_share": round(covered / total, 4) if total else 0, "left_over_bn": round((total - covered) / 1000, 2),
                         "left_over": "spending accounts of %s whose names are none of these titles" % nm})
    return groups, coverage


PROVISIONS_CSV = os.path.join(ROOT, "models", "data", "budget", "provisions.csv")


DYN_PARAMS = os.path.join(ROOT, "models", "bookings", "fiscal_dynamic_params.json")
DYN_AMEND = os.path.join(ROOT, "models", "bookings", "fiscal_dynamic_amendments.json")


def dynamic_feedback():
    """Version 5 (diagnosis F5): the economy's feedback on debt, the symmetric half of the pre-registered dynamic layer
    (`models/bookings/fiscal_dynamic.py`, `run`, reading A; `dynamic-preregistration.md`): the rate and output
    coefficients at their low, central and high ends. The page applies them to the booked plan and to the scenario
    alike and shows the difference beside the conventional figure, never in it. The plan's own channels are not used:
    they belong to the booked plan, not to an edit. No amendment touches this half (checked)."""
    with open(DYN_PARAMS) as f:
        reg = json.load(f)
    with open(DYN_AMEND) as f:
        for a in json.load(f)["amendments"]:
            if any(k.startswith("symmetric") for k in a.get("set", {})):
                raise SystemExit("fiscal_dynamic_amendments.json amends the symmetric feedback (%s); the page reads the registration" % a["id"])
    sym = reg["symmetric"]
    return {"rate_bp": {e: sym["rate_bp_per_point"][e] for e in ("low", "central", "high")},
            "crowd_pct": {e: sym["crowd_gdp_pct_per_point"][e] for e in ("low", "central", "high")},
            "adjust_years": sym["rate_bp_per_point"]["adjust_years"], "adjust_share": sym["crowd_gdp_pct_per_point"]["adjust_share_per_year"],
            "budget_share": sym["budget_share_of_gdp_change"], "start": 2030, "ref_year": 2029, "registered": reg["registered"]}


# Version 5 (diagnosis F5): people's response to a static tax edit, as a labeled range beside the figures, never in them.
# A tax rise shrinks its base by e x (the rise) / (1 - tau), and every tax on that base loses with it, so the share of the
# static change that the response takes back is about e x tau / (1 - tau).
#  * tau: CBO's effective marginal tax rate on labor income, individual income and payroll taxes combined, 28.0% in tax
#    year 2030 (CBO, supplemental data to The Budget and Economic Outlook: 2026 to 2036, publication 61882, table 2;
#    SRC-1151, library/intake/2026-11-08/cbo/53724-2026-02-Tax-Parameters.xlsx: 27.996).
#  * payroll taxes: the earnings elasticity, about 0.1 to 0.3 (CBO working paper 2012-12, SRC-6169), the range the
#    dynamic layer's registration uses for N-CONTRIB (dynamic-preregistration.md); the midpoint as the central.
#  * individual income taxes: the elasticity of taxable income, 0.12 to 0.40 (Saez, Slemrod and Giertz 2012), 0.25 the
#    project's working figure (Diamond and Saez; TOP1_ELASTICITY), as dossiers/foundations/notes/stack-2026-11-16.md,
#    part 3.1, sets them out. A rise that falls only at the top meets a far larger response (that note: the stack's top
#    tier yields 60-64% of its statutory change at 0.25, 19-26% at Gruber and Saez's 0.57, EV-CAR-720).
#  * corporate taxes: a rate-points edit already counts companies' response (CBO's conventional score, option 64);
#    a percent edit is left unsized and the page points to the rate. Other taxes and the plan's own lines: no range
#    (the plan's lines are booked on scores that already count the response).
RESPONSE = {"tau": 0.280, "tau_source": "CBO's effective marginal tax rate on labor income, 2030 (publication 61882, SRC-1151)",
            "payroll": {"low": 0.1, "central": 0.2, "high": 0.3,
                        "source": "the earnings elasticity, 0.1 to 0.3 (CBO working paper 2012-12, SRC-6169)"},
            "individual": {"low": 0.12, "central": 0.25, "high": 0.40,
                           "source": "the elasticity of taxable income, 0.12 to 0.40, 0.25 the project's working figure (stack note, part 3.1; EV-CAR-720)"}}


def provision_titles():
    """{policy id: its title} from the model's provisions (Fable review small fix 2: a plain name beside every ID).
    Every table, not only the bills: the base revenue rows, options and revenue options (G1, HEC, C38 ...) were shown
    as bare codes until version 5 (diagnosis N1)."""
    with open(PROVISIONS_CSV, newline="", encoding="utf-8") as f:
        return {r["id"]: r["label"] for r in csv.DictReader(f) if r["label"].strip()}


def plain_name(pid, label, titles):
    """A plan line's name: its audit label, or for a bare policy ID the provision's title beside it, trimmed to a
    readable length at a clause boundary."""
    if label != pid or pid not in titles:
        return label
    t = titles[pid].strip().rstrip(",;")
    if len(t) >= 88 or t.count("(") > t.count(")"):   # provisions.csv cuts its labels at 90 characters
        cut = t.rfind(" (") if t.count("(") > t.count(")") else max(t.rfind(", "), t.rfind(": "))
        t = (t[:cut] if cut > 20 else t).rstrip(",;: ") + "…"
    return "%s: %s" % (pid, t)


def plan_lines(audit_csv=None):
    """The booked plan's outlay lines by account: [{id, label, parts: [[account key or UNALLOC:id, [$M FY2029-2056]]],
    rec: [$M FY2029-2056] the line's own receipts (positive raises them) or None, locked: why, or None}]."""
    labels = {BL._policy_id(l): l for l in audit(audit_csv)}
    titles = provision_titles()
    lock = locked_lines()
    by, rec = {}, {}
    for p in L.plan_lines("policy_outlay"):
        key = ("UNALLOC:" + p["policy_id"]) if p["residual_flag"] == "1" else L.account_key(p)
        e = by.setdefault(p["policy_id"], {"id": p["policy_id"], "label": labels.get(p["policy_id"], p["policy_id"]), "parts": {}})
        vals = e["parts"].setdefault(key, [0.0] * len(YB))
        for i, y in enumerate(YB):
            vals[i] += p["values"].get(y, 0.0)
    for p in L.plan_lines("policy_receipt"):   # a credit shown as lower receipts (FAM-1, CLI-1) scales with its line too
        r = rec.setdefault(p["policy_id"], [0.0] * len(YB))
        for i, y in enumerate(YB):
            r[i] += p["values"].get(y, 0.0)
    out = []
    for e in by.values():
        parts = [[k, [round(v) for v in vals]] for k, vals in e["parts"].items() if any(abs(v) >= 0.5 for v in vals)]
        if parts:
            r = rec.get(e["id"])
            out.append({"id": e["id"], "label": plain_name(e["id"], e["label"], titles), "parts": parts,
                        "rec": [round(v) for v in r] if r and any(abs(v) >= 500 for v in r) else None,
                        "locked": None if lock.get(e["id"]) in FUND_OF else lock.get(e["id"]),
                        "fund": FUND_OF.get(lock.get(e["id"]))})
    out.sort(key=lambda e: -abs(sum(v[YB.index(2040)] for _, v in e["parts"])))
    return out


RECEIPTS = os.path.join(ROOT, "models", "data", "budget", "receipts")
TAX_YEARS = list(range(2026, 2057))   # the receipts layer's years: a tax line's path, current law
CAT_LABEL = {"rev_individual": "Individual income taxes", "rev_payroll": "Payroll taxes", "rev_corporate": "Corporate income taxes",
             "rev_customs": "Customs duties", "rev_other": "Excise, estate and gift, Federal Reserve and other receipts"}
# The health contribution's rate is set by the health fund's rule (G27 A, DEC-2026-11-25-31: from FY2040 it pays a fixed
# share of the fund's spending), so an edit to its lines would be undone by the rule: locked like the fund's spending
# (Espen's answer B), until the full model takes fund lines (R24.5)
TAX_LOCKED = {"HCU": "the health contribution, whose rate the health fund's rule sets",
              "SETTLEMENT-S06": "the health contribution's base rate, which the health fund's rule sets",
              "SETTLEMENT-S03": "the health contribution's avoidance allowance, part of the rate the fund's rule sets",
              "SETTLEMENT-S18": "the health contribution's exemption, part of the rate the fund's rule sets"}
# Receipt lines whose money is credited to Social Security's or Medicare's trust funds: an edit moves unified deficits
# and debt, not the trust fund's balance (the same flag as a Social Security or Medicare spending edit)
TAX_TRUST = ("pay_ss", "pay_medicare", "pay_railroad")
# Version 4 (diagnosis U2): the lines with one main statutory rate can be changed "by points of the rate". `share` is the
# fraction of the line's current-law receipts one point of the rate brings in; `cbo` calibrates it to a published score
# in its own year (CBO's FY2034 value, $B), otherwise receipts move in proportion to the rate.
# CBO, Options for Reducing the Deficit 2025-2034, option 64 (https://www.cbo.gov/budget-options/60956): $136B over
# 2025-34, $15.7B in FY2034, as the repository already records it (dossiers/foundations/fair-financing/notes/
# outside-proposals.md, the "CBO opt 64" row, read from the fetched source per fy2029-receipt-timing.md line 71)
CBO_CORP_POINT_FY2034 = 15.7
TAX_RATES = {
    "corp": {"rate": 21.0, "plan_rate": 28.0, "cbo": CBO_CORP_POINT_FY2034, "basis":
             "the 21% corporate rate. CBO scores a 1-point rise at $15.7B in FY2034 (Options for Reducing the Deficit 2025-2034, "
             "option 64); that is a conventional score, so it already counts how companies respond. The page uses the same share "
             "of the line's receipts every year. The plan's own line G1 already takes the rate to 28% (under \u201cThe plan's taxes\u201d), "
             "so a change here is on top of 28%; a point measured at 21% and applied above 28% is an approximation, so the result is about"},
    "pay_ss": {"rate": 12.4, "basis":
               "the 12.4% Social Security tax (6.2% each from workers and employers) on earnings up to the taxable maximum. Receipts "
               "move in proportion to the rate (static). CBO and JCT count about a quarter of a payroll-tax rise as coming back in "
               "lower income taxes; the page counts receipts net of that offset, and the trust fund keeps the gross"},
    "pay_medicare": {"rate": 2.9, "basis":
                     "the 2.9% Medicare tax (1.45% each from workers and employers) on all earnings. Receipts move in proportion to "
                     "the rate (static); the line also holds the 0.9% additional tax on high earners. CBO and JCT count about a quarter "
                     "of a payroll-tax rise as coming back in lower income taxes; the page counts receipts net of that offset, and the trust fund keeps the gross"},
}


def tax_rate(line_id, law):
    """The rate-points rule's data for one line, or None: its rate, the share of receipts a point brings in, its basis."""
    t = TAX_RATES.get(line_id)
    if not t:
        return None
    share = t["cbo"] * 1000 / law[TAX_YEARS.index(2034)] if t.get("cbo") else 1 / t["rate"]
    return {"rate": t["rate"], "plan_rate": t.get("plan_rate"), "share": round(share, 6), "basis": t["basis"]}


# Version 4 (diagnosis F1, F6): the trust funds. The booked plan's Social Security (OASDI) path is the recovery budget's
# case `mixed` (the booked plan; models/data/recovery-budget.json, written by the full rebuild from the funds model's own
# arithmetic), on the 2026 Trustees economics the funds model reads (funds-ss-economics.csv); the page adds a scenario's
# change in OASDI income and cost to it and redoes the funds model's reserve roll and 75-year balance.
RECOVERY_JSON = os.path.join(ROOT, "models", "data", "recovery-budget.json")
FUNDS_ECON = os.path.join(ROOT, "models", "data", "inputs", "funds-ss-economics.csv")
FUNDS_PARAMS = os.path.join(ROOT, "models", "data", "inputs", "funds-parameters.csv")
SETTLEMENT_JSON = os.path.join(ROOT, "models", "data", "inputs", "settlement.json")
# The accounts that are Social Security's two trust funds (OASI and DI, benefits and administration): a spending edit
# reaching them changes the funds' cost. Other function-650 accounts are transfers into the funds or receipts.
OASDI_ACCOUNTS = ("028-8006:", "028-8007:")
# CBO's and JCT's income and payroll tax offset: a change in an indirect tax (excise, customs) or a payroll tax changes
# income-tax receipts the other way, so the net change is about three quarters of the gross (CBO, "CBO's Use of the
# Income and Payroll Tax Offset in Its Budget Projections and Cost Estimates", 2022, publication 58549: 21-25% in
# recent years; the long-standing constant was 25%, CBO publication 20110, 2009). The trust fund keeps the gross.
TAX_OFFSET = 0.25
TAX_OFFSET_LINES = ("pay_ss", "pay_medicare", "pay_ui", "pay_railroad", "customs", "exc_highway", "exc_aviation",
                    "exc_alcohol", "exc_tobacco", "exc_buybacks", "exc_other")


def budget_categories(pl, totals):
    """Version 4 (diagnosis F3): the budget by the categories CBO and OMB report, over the budget years ($B).
    Outlays under current law: mandatory (Social Security, Medicare net of premiums, other health, other mandatory) and
    discretionary (defense, nondefense), from CBO's projections in `fiscal-baseline.csv` (they add up exactly to the
    whole-budget report's current-law primary spending). The plan's change in outlays by mandatory and discretionary,
    from its lines' accounts; what is not yet placed on an account (unallocated parts and booked rows outside the
    lines) is its own row, never guessed. Receipts by category are `tax_data()["cats"]`."""
    with open(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"), newline="") as f:
        fb = {int(r["year"]): r for r in csv.DictReader(f)}
    v = lambda y, k: float(fb[y][k] or 0)
    law = {k: [round(v(y, c), 3) for y in YB] for k, c in (("ss", "out_social_security"), ("medicare", "out_medicare_net"),
           ("health", "out_health_other"), ("other_mand", "out_other_mandatory"), ("defense", "out_disc_defense"), ("nondefense", "out_disc_nondefense"))}
    # the post-February outlay adjustments (ADJ-S1, ADJ-S2: the farm bill's SNAP cost-share delay) are current-law
    # outlays the baseline keeps beside its categories, in adj_deficit; the whole-budget report counts them
    keys = {"out_social_security": "ss", "out_medicare_net": "medicare", "out_health_other": "health",
            "out_other_mandatory": "other_mand", "out_disc_defense": "defense", "out_disc_nondefense": "nondefense"}
    for (c, y), amt in BL.adjustment_split(BL.D.adopted_baseline())[1].items():
        if y in YB:
            i = list(YB).index(y)
            law[keys[c]][i] = round(law[keys[c]][i] + amt, 3)
    for i, y in enumerate(YB):
        s_ = sum(law[k][i] for k in law)
        if abs(s_ - totals["current_law"]["primary_spending"][i]) > 0.5:
            raise SystemExit("fiscal-baseline.csv: FY%d categories %.1f do not add up to current-law primary spending %.1f" % (y, s_, totals["current_law"]["primary_spending"][i]))
    m, d = [0.0] * len(YB), [0.0] * len(YB)
    for p in pl:
        for k, vals in p["parts"]:
            tgt = m if k.endswith(":mandatory") and not k.startswith("UNALLOC:") else d if k.endswith(":discretionary") else None
            if tgt is not None:
                for i, x in enumerate(vals):
                    tgt[i] += x / 1000
    return {"law": law, "plan_mand": [round(x, 3) for x in m], "plan_disc": [round(x, 3) for x in d]}


def trust_funds():
    """The booked plan's Social Security trust funds by calendar year, 2026-2100, and what the page needs to redo the
    funds model's arithmetic (engine/funds-model.py run_ss): income and cost rates (% of taxable payroll), reserves ($B),
    taxable payroll ($B), the trust-fund interest rate and the discount factor, and the Medicare HI fund's fold-in year."""
    with open(RECOVERY_JSON) as f:
        case = json.load(f)["cases"]["mixed"]
    ss = case["ss"]
    with open(FUNDS_ECON, newline="") as f:
        econ = {int(r["year"]): (float(r["taxable_payroll_bn"]), float(r["interest_factor"])) for r in csv.DictReader(f)}
    with open(FUNDS_PARAMS, newline="") as f:
        prm = {r["key"]: r["value"] for r in csv.DictReader(f)}
    econ[2025] = (econ[2026][0] / (econ[2027][0] / econ[2026][0]), 1.0)

    def geo(t, k):   # the funds model's geometric interpolation (funds-model.py _geo)
        ys = sorted(econ)
        if t in econ:
            return econ[t][k]
        if t > ys[-1]:
            a, b = ys[-2], ys[-1]
            return econ[b][k] * (econ[b][k] / econ[a][k]) ** ((t - b) / (b - a))
        a = max(y for y in ys if y < t)
        b = min(y for y in ys if y > t)
        return econ[a][k] * (econ[b][k] / econ[a][k]) ** ((t - a) / (b - a))
    rows = ss["rows"]
    years = [r["year"] for r in rows]
    with open(SETTLEMENT_JSON) as f:
        fold = json.load(f)["health_fund"]["fold_in_year"]
    return {"years": years, "income": [round(r["income"], 6) for r in rows], "cost": [round(r["cost"], 6) for r in rows],
            "reserve": [round(r["reserve"], 3) for r in rows], "pay": [round(geo(t, 0), 4) for t in years],
            "pay_2101": round(geo(2101, 0), 4), "rate": [round(geo(t, 1) / geo(t - 1, 1) - 1, 8) for t in years],
            "pv": [round(1 / geo(t, 1), 8) for t in years], "reserve_2025": float(prm["ss_reserve_2025"]),
            "balance": round(ss["balance"], 6), "depletion": ss["depletion"], "accounts": list(OASDI_ACCOUNTS),
            "hi_fold_in": fold, "offset": TAX_OFFSET}


def tax_data(audit_csv=None):
    """R24.6: what the page needs to edit receipts by tax source (DEC-2026-12-04-11, DEC-2026-12-06-08).

    `lines`: the receipts layer's 17 lines (`models/data/budget/receipts/by-source.csv`), current law, $M over
    TAX_YEARS; they add up exactly to the five categories. `plan`: the booked plan's receipt lines by policy
    (`policy-layer.csv`, policy_receipt), $M over the budget years, with the category each one books to. `te`: JCT's tax
    expenditures (FY2029, $B), shown beside receipts and never added to any total. `cats`: each category's label, its
    current law and the booked plan's change, $M over the budget years."""
    with open(os.path.join(RECEIPTS, "by-source.csv"), newline="") as f:
        src = list(csv.DictReader(f))
    # The tariff adjustments ADJ-T1 and ADJ-T2 (post-february.csv) sit beside the baseline's categories, in its
    # adj_deficit column, and are all customs: the whole-budget report counts them as lower receipts, so the page's
    # customs line takes them off and current law by source adds up to the report's current-law receipts. The
    # outlay adjustments there (ADJ-S1, ADJ-S2: the farm bill's SNAP cost-share delay) are outlays, not tax lines.
    with open(os.path.join(ROOT, "models", "data", "budget", "post-february.csv"), newline="") as f:
        adj_cats = {r["category"] for r in csv.DictReader(f) if r["kind"] == "adjustment"}
    if {c for c in adj_cats if not c.startswith("out_")} != {"rev_customs"}:
        raise SystemExit("post-february.csv: an adjustment outside customs (%s); the page's tax lines need its rule" % sorted(adj_cats))
    _, adj_out = BL.adjustment_split(BL.D.adopted_baseline())
    with open(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"), newline="") as f:
        adj = {int(r["year"]): float(r["adj_deficit"] or 0) - sum(v for (c, y), v in adj_out.items() if y == int(r["year"]))
               for r in csv.DictReader(f)}
    lines = [{"id": r["line_id"], "cat": r["category"], "group": r["cbo_group"],
              "label": r["label"] + (" (after the tariff ruling: ADJ-T1, ADJ-T2)" if r["line_id"] == "customs" else ""),
              "trust": r["line_id"] in TAX_TRUST,
              "law": [int(round((float(r["FY%d" % y]) - (adj.get(y, 0.0) if r["line_id"] == "customs" else 0.0)) * 1000)) for y in TAX_YEARS]}
             for r in src]
    for l in lines:
        l["rate"] = tax_rate(l["id"], l["law"])
        l["offset"] = l["id"] in TAX_OFFSET_LINES
    labels = {BL._policy_id(l): l for l in audit(audit_csv)}
    titles = provision_titles()
    outlay_ids = {p["policy_id"] for p in L.plan_lines("policy_outlay")}
    by, cat_amt, plan_cat = {}, {}, {}
    for p in L.plan_lines("policy_receipt"):
        e = by.setdefault(p["policy_id"], [0.0] * len(YB))
        c = p.get("mod_category") or ""
        for i, y in enumerate(YB):
            v = p["values"].get(y, 0.0)
            e[i] += v
            if c:
                cat_amt.setdefault((p["policy_id"], c), 0.0)
                cat_amt[(p["policy_id"], c)] += abs(v)
                plan_cat.setdefault(c, [0.0] * len(YB))[i] += v
    plan = []
    for pid, vals in by.items():
        if not any(abs(v) >= 500 for v in vals):
            continue
        cats = sorted((c for (q, c) in cat_amt if q == pid), key=lambda c: -cat_amt[(pid, c)])
        plan.append({"id": pid, "label": plain_name(pid, labels.get(pid, pid), titles), "cat": cats[0] if cats else "",
                     "cats": cats, "rec": [round(v) for v in vals], "locked": TAX_LOCKED.get(pid),
                     "outlays": pid in outlay_ids})
    plan.sort(key=lambda e: -abs(e["rec"][YB.index(2040)]))
    with open(os.path.join(RECEIPTS, "tax-expenditures.csv"), newline="") as f:
        te = [[r["id"], r["label"], r["function"], r["category"],
               round(float(r["corp_fy2029"]) + float(r["ind_fy2029"]), 1), float(r["total_fy2025_29"]), r["flags"]]
              for r in csv.DictReader(f)]
    te.sort(key=lambda t: -t[4])
    law = {c: [sum(l["law"][TAX_YEARS.index(y)] for l in lines if l["cat"] == c) for y in YB] for c in CAT_LABEL}
    d = data_module()
    defl = d.deflator("gdp_price_index")
    return {"years": TAX_YEARS, "lines": lines, "plan": plan, "te": te, "edit_from": EDIT[0],
            "defl": [defl[y] for y in TAX_YEARS],
            "cats": [{"id": c, "label": CAT_LABEL[c], "law": law[c], "plan": [round(v) for v in plan_cat.get(c, [0.0] * len(YB))]}
                     for c in CAT_LABEL]}


# ---------------------------------------------------------------- round 3, step 2: the lever card
# The page reads the lever registry (`levers.py`, `models/data/budget/scenario-app/levers.csv`) and opens a lever as a
# card of its own numbers. Here: the registry as page data, with one plain sentence per lever (built from the registry's
# own plan values, so it cannot drift) and the one booked row the page's own data does not carry, S04's surtax-netting
# part. The page's arithmetic for each response kind is in the template's Core (`makeLever`).
LEVERS_PY = os.path.join(HERE, "levers.py")
LEVERS_CSV = os.path.join(ROOT, "models", "data", "budget", "scenario-app", "levers.csv")
LIVE_RESPONSES = ("shift", "stretch", "per_unit", "scale_booked", "runs", "threshold")   # what the page computes now (`runs` at the nearest stored household-model run, step 7; `threshold` on IRS data, step 8); `none` only shows its badge
TOP_INCOME_PY = os.path.join(HERE, "top_income.py")                  # step 8: income above a line, IRS Statistics of Income
TOP_INCOME_CSV = os.path.join(ROOT, "models", "data", "budget", "scenario-app", "top-income.csv")
LOCK_PAID_WITH = {"SETTLEMENT-S16": "SETTLEMENT-S15"}                # a locked line a lever may move: it moves together with the line that pays it


def _fmt(v):
    v = float(v)
    return ("%d" % v) if v == int(v) else ("%g" % v)


def lever_sentences(by_id):
    """One plain sentence per policy lever, from the registry's plan values: what the policy is, as the plan books it."""
    g = lambda lid, pid: _fmt(by_id[lid][pid]["plan_value"])
    return {
        "VAT": "The plan's VAT: %s%% from FY%s (phased in over two years), a rebate of $%s an adult for each point of rate, and the price step on indexed outlays that goes with it." % (g("VAT", "rate"), g("VAT", "start"), g("VAT", "rebate")),
        "SURTAX": "A surtax of %s points on adjusted gross income above $100,000 (single) or $200,000 (joint), from FY%s, with the stack cap's netting of it." % (g("SURTAX", "points"), g("SURTAX", "start")),
        "CORP-RATE": "The corporate income tax rate: %s%% in the plan (current law's is %s%%)." % (g("CORP-RATE", "rate"), _fmt(by_id["CORP-RATE"]["rate"]["current_law_value"])),
        "SS-PAYROLL": "The Social Security payroll tax on earnings up to the taxable maximum, workers and employers together: %s%%, which the plan leaves at current law." % g("SS-PAYROLL", "rate"),
        "MEDICARE-PAYROLL": "The Medicare payroll tax on all earnings, workers and employers together: %s%%, which the plan leaves at current law." % g("MEDICARE-PAYROLL", "rate"),
        "G11-TIERS": "G11's mark-to-market tax on unrealized gains below the billionaires: %s%% of GDP a year from the $10-50M band and %s%% from the $50M-$1B tier, from FY%s." % (g("G11-TIERS", "band"), g("G11-TIERS", "tier"), g("G11-TIERS", "start")),
        "EDU-FUND-RATE": "The education fund's contribution: %s points of uncapped payroll, which pays the education fund's lines." % g("EDU-FUND-RATE", "rate"),
        "CHILD-BENEFIT": "The child benefit (FAM-1): $%s a month for each child 6-17 and $%s under 6, in place of the child tax credit (about $%s a month), from FY%s." % (g("CHILD-BENEFIT", "amount_6_17"), g("CHILD-BENEFIT", "amount_under_6"), _fmt(by_id["CHILD-BENEFIT"]["amount_6_17"]["current_law_value"]), g("CHILD-BENEFIT", "FAM-1.start")),
        "PELL": "The maximum Pell grant: $%s a year (today's is $%s), from FY%s." % (g("PELL", "maximum"), _fmt(by_id["PELL"]["maximum"]["current_law_value"]), g("PELL", "EDU-5.start")),
        "SNAP-DEDUCTION": "SNAP's earned income deduction: the share of earnings SNAP does not count is %s%% (today %s%%), from FY%s." % (g("SNAP-DEDUCTION", "deduction"), _fmt(by_id["SNAP-DEDUCTION"]["deduction"]["current_law_value"]), g("SNAP-DEDUCTION", "INC-2B.start")),
        "PAID-LEAVE": "Paid family and medical leave (FAM-3) starts paying in FY%s; its booked line pays for itself with its own contribution." % g("PAID-LEAVE", "FAM-3.start"),
        "INC1-UPPER": "INC-1's upper tier, the B3 guard: a credit of %s%% of each worker's pay between $70,000 and $100,000, from FY%s." % (g("INC1-UPPER", "rate"), g("INC1-UPPER", "INC-1U.start")),
        "C43-BRACKET": "C43: a 45%% income tax rate on taxable income above $%s (in 2026 dollars, kept level with prices), on top of the plan's 40.6%% top rate." % format(int(float(by_id["C43-BRACKET"]["line"]["plan_value"])), ","),
        "HS3-GAINS": "HS3: capital gains and dividends taxed at ordinary income rates on the part of income above $%s (in 2026 dollars, kept level with prices), in place of the 20%% rate and C18's 2 points." % format(int(float(by_id["HS3-GAINS"]["line"]["plan_value"])), ","),
    }


def threshold_data(LV):
    """Step 8: for each threshold parameter, the model's table (`top-income.csv`) as page data: the grid of lines `t`,
    and for each line the base's share of the booked line's base in every page year (`s`, 1 before FY2029, where the
    table starts); FY2040's band and slab ($B, `top_income.split`) for the response range; and the line's FY2040 figures
    (`top_income.card_figures`): `k`, the booked revenue per dollar of static revenue at the booked line, `ret`, the
    share kept after people's response at the plan's own rates at e 0.12 / 0.25 / 0.40, `points`, the booked rate, and
    `t0` and `e`, so the page can redo `ret` for another rate (the surtax's points card, Codex on #695)."""
    TI = _module("sa_top_income", TOP_INCOME_PY)
    rows = {}
    with open(TOP_INCOME_CSV, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.setdefault(r["line"], {}).setdefault(float(r["threshold"]), {})[int(r["year"])] = r
    cf = TI.card_figures()
    out = {}
    for key, line in LV.THRESHOLD_LINE.items():
        g = rows[line]
        ts = sorted(g)
        out[key] = {"t": ts, "s": [[round(float(g[t][y]["share_of_booked_line"]), 6) if y in g[t] else 1.0 for y in YB] for t in ts],
                    "band40": [round(float(g[t][2040]["band_bn"]), 3) for t in ts], "slab40": [round(float(g[t][2040]["slab_bn"]), 3) for t in ts],
                    "k": round(cf[line]["k"], 4), "ret": [round(x, 4) for x in cf[line]["ret"]], "points": TI.LINES[line]["points"],
                    "t0": TI.LINES[line]["t0_plan"], "e": [TI.E_LOW, TI.E_CENTRAL, TI.E_HIGH]}
    return out


def lever_data(pl, tx):
    """The lever registry as page data: {levers: [{id, name, area, synonyms, source, sentence, params: [...]}], netting}.
    Each parameter keeps the registry's columns the card shows or computes with; `moves` are [booked row, side, share].
    The builder fails if a move does not resolve against the page's own plan lines, plan taxes or tax lines, or if a
    lever would move a line the page locks on its own (S16, the rebate, may move with the VAT that pays it)."""
    LV = _module("sa_levers", LEVERS_PY)
    reg = LV.read(LEVERS_CSV)
    by_id, order, meta = {}, [], {}
    for r in reg:
        by_id.setdefault(r["lever_id"], {})[r["param_id"]] = r
        if r["lever_id"] not in meta:
            meta[r["lever_id"]] = r
            order.append(r["lever_id"])
    sent = lever_sentences(by_id)
    th = threshold_data(LV)
    plan = {p["id"]: p for p in pl}
    ptx = {p["id"]: p for p in tx["plan"]}
    taxl = {l["id"] for l in tx["lines"]}
    num = lambda v: None if v == "" else float(v)
    out = []
    for lid in order:
        first = meta[lid]
        lever_rows = {m[0] for r in by_id[lid].values() for m in LV.parse_moves(r["moves"])}   # a lever's linked lines move together
        params = []
        for r in by_id[lid].values():
            moves = LV.parse_moves(r["moves"])
            for rid, side, share in moves:
                if rid.startswith("tax:"):
                    ok = rid[4:] in taxl
                elif rid == LV.NETTING:
                    ok = True
                elif side == "out":
                    ok = rid in plan
                else:
                    ok = bool((plan.get(rid) or {}).get("rec")) or rid in ptx
                if not ok:
                    raise SystemExit("lever %s.%s moves %s:%s, which is not a line of the page's data" % (lid, r["param_id"], rid, side))
                lk = (plan.get(rid) or {}).get("locked") if side == "out" else (ptx.get(rid) or {}).get("locked")
                if lk and LOCK_PAID_WITH.get(rid) not in lever_rows:
                    raise SystemExit("lever %s.%s moves %s, which the page locks (%s), and the lever does not move the line that pays it" % (lid, r["param_id"], rid, lk))
            params.append({"id": r["param_id"], "plain": r["plain"], "unit": r["unit"], "plan": num(r["plan_value"]), "law": num(r["current_law_value"]),
                           "min": num(r["min"]), "max": num(r["max"]), "step": num(r["step"]), "indexed": r["indexed"],
                           "moves": [[a, b, c] for a, b, c in moves], "response": r["response"], "per_unit": num(r["per_unit_fy2040"]),
                           "pu_share": num(r["per_unit_share"]), "basis": r["per_unit_basis"],
                           "runs": [[a, b] for a, b in LV.parse_runs(r["runs"])] if r.get("runs") else None,
                           "run_date": (re.search(r"run (\d{4}-\d{2}-\d{2})", r["per_unit_basis"]) or [None, None])[1] if r.get("runs") else None, "badge": r["badge"], "key": r["incidence_key"]})
            if r["response"] == "threshold":
                params[-1]["curve"] = th[(lid, r["param_id"])]
        timing = first["lever_id"].startswith("T-")
        sentence = sent.get(lid) or "Holds the first year and the years to phase in of %d bill line%s in %s: when they start paying." % (
            len(params) // 2, "" if len(params) == 2 else "s", first["area"])
        out.append({"id": lid, "name": first["name"], "area": first["area"], "synonyms": first["synonyms"], "source": first["source"],
                    "sentence": sentence, "timing": timing, "params": params,
                    "same_line": list(LV.SAME_LINE[lid]) if lid in LV.SAME_LINE else None})
    book = LV.booked_rows()
    net = book[(LV.NETTING, "rec")]
    return {"levers": out, "netting": {"path": [round(net[y] * 1000, 3) for y in YB], "points": [LV.surtax_netting_points(y) for y in YB]}}

# ------------------------------------------------------------------ one search across everything (round 3, step 3)
# The plan areas in the design's order (screen A); an area the registry has no lever for yet is left out of the browse
# list, and an area the registry adds shows after these.
SEARCH_AREAS = ["health", "families and children", "work and pay", "housing", "education", "climate and energy",
                "defense and security", "taxes on top incomes", "taxes on everyone", "Social Security",
                "the financing settlement"]


def search_data(pl, tax):
    """What the page's one search reads besides the lists it already has (DEC-2026-12-11-13; design part 2, screen A):
    {areas, levers, fold}. `levers`: the registry's levers, one entry each however many lines they reach: [{id, name, area,
    syn (the synonyms), plains (its parameters' plain names), lines: [[view, id]] the editor lines it moves, in the
    registry's order, each once}]. `fold`: a row that is shown behind another and never on its own: a timing row (FAM-1E,
    HLT-1E, the "FY2029 line: X" rows) behind its policy, a presentation line behind the lever that moves it, as
    {row id: "plan:ID" or "lever:ID"}. Display only: nothing here reaches a figure."""
    LV = _module("sa_levers", os.path.join(HERE, "levers.py"))
    plan_ids = {p["id"] for p in pl}
    ptax_ids = {p["id"] for p in tax["plan"]}
    tax_ids = {t["id"] for t in tax["lines"]}

    def line_of(rid, side):
        if rid.startswith("tax:"):
            return ["tax", rid[4:]] if rid[4:] in tax_ids else None
        if rid in plan_ids:
            return ["plan", rid]
        if rid in ptax_ids:
            return ["plantax", rid]
        return None
    rows = {}
    for r in LV.read():
        lv = rows.setdefault(r["lever_id"], {"id": r["lever_id"], "name": r["name"], "area": r["area"],
                                              "syn": [s.strip() for s in r["synonyms"].split(";") if s.strip()],
                                              "plains": [], "lines": []})
        if r["plain"] not in lv["plains"]:
            lv["plains"].append(r["plain"])
        for rid, side, _ in LV.parse_moves(r["moves"]):
            ln = line_of(rid, side)
            if ln and ln not in lv["lines"]:
                lv["lines"].append(ln)
    levers = list(rows.values())
    by_line = {}
    for lv in levers:
        for ln in lv["lines"]:
            by_line.setdefault(tuple(ln), lv["id"])
    fold = {}
    for p in pl:
        pid = p["id"]
        m = re.match(r"FY2029 line: (\S+) ", p["label"]) if pid.startswith("LINE-FY2029-LINE-") else None
        base = m.group(1) if m else pid
        if base.endswith("E") and base[:-1] in plan_ids:   # FAM-1E, HLT-1E: the February 2029 start of FAM-1, HLT-1
            base = base[:-1]
        if base != pid and base in plan_ids:
            fold[pid] = "plan:" + base
        elif pid.startswith("LINE-") and ("plan", pid) in by_line:   # a presentation line: behind the lever that moves it
            fold[pid] = "lever:" + by_line[("plan", pid)]
        elif base != pid and ("plan", base) in by_line:
            fold[pid] = "lever:" + by_line[("plan", base)]
    for p in tax["plan"]:   # the same line in the plan's taxes
        if p["id"].startswith("LINE-") and p["id"] not in fold and ("plantax", p["id"]) in by_line:
            fold[p["id"]] = "lever:" + by_line[("plantax", p["id"])]
    have = {lv["area"] for lv in levers}
    areas = [a for a in SEARCH_AREAS if a in have] + sorted(have - set(SEARCH_AREAS))
    return {"areas": areas, "levers": levers, "fold": fold}


# ------------------------------------------------------------------ who gains and who pays, and the goals (round 3, step 5)
# The result's goals table and the change by income fifth (design part 2, screen C). Display only: nothing here reaches a
# figure. Each booked line the page can edit is keyed to the D3 rows (`incidence-rows.csv`) that carry it: a row whose
# amount names the line's ledger ID ([FAM-1], 0.28*[HLT-2]) keys it with that coefficient, and the settlement's items and
# the presentation lines, which no row names, are keyed by INCIDENCE_LINES below, from the rows' own basis text and D3's own map of lines to rows
# (`models/bookings/household_reconciliation.py`, D3_GROUPS and the added rows). A row's
# key mix (`wages 0.25*x; capital 0.75*x`) is read on the household model's keys as `results.json` holds them: measured on
# the 2029 CPS where `keys.csv` says `micro`, the typed legacy key otherwise (`provisions.model_keys`).
INCIDENCE_ROWS = os.path.join(ROOT, "models", "data", "inputs", "incidence-rows.csv")
HH_RESULTS = os.path.join(ROOT, "models", "tools", "household", "results.json")
HH_LEDGER = os.path.join(ROOT, "models", "tools", "household", "snapshot", "ledger.json")
GOALS_CSV = os.path.join(ROOT, "models", "data", "goals.csv")
FIFTHS_YEAR = 2040
RECONCILIATION = os.path.join(ROOT, "models", "bookings", "household_reconciliation.py")
RECONCILIATION_NOTE = os.path.join(ROOT, "dossiers", "foundations", "fair-financing", "notes", "household-reconciliation.md")
# {booked line: {side: [[D3 row, weight], ...]}}: a household's gain on a side is the line's outlays (out) or minus its
# receipts (rec); the weight is the share of that gain the row keys. A row list with weight None splits the gain over the
# rows in proportion to their D3 amounts (an estimate, said on the page).
INCIDENCE_LINES = {
    "SETTLEMENT-S01": {"rec": [["GXg", 1]]},
    "SETTLEMENT-S02": {"rec": [["HCAg", 1]]},
    "SETTLEMENT-S04": {"rec": [["HS2g", 1]]},                 # the stack cap nets the wealth tax: HS2g's key
    "SETTLEMENT-S04-SURTAX-NETTING": {"rec": [["HS2g", 1]]},  # its netting of added surtax points: the same payers
    "SETTLEMENT-S05": {"out": [["LTCs", 1]]},
    "SETTLEMENT-S09": {"out": [["CROP", 1]]},
    "SETTLEMENT-S10": {"rec": [["LKE", 1]]},
    "SETTLEMENT-S11": {"out": [["HOU2c", 1]]},
    "SETTLEMENT-S12": {"rec": [["OUTg", 1]]},
    "SETTLEMENT-S13": {"rec": [["DEDg", 1]]},
    "SETTLEMENT-S14": {"rec": [["SURg", 1]]},
    "SETTLEMENT-S15": {"rec": [["VATg", round(1 / 0.75, 6)]]},   # booked net of the 25% offset; D3 counts the VAT gross (S15 gross)
    "SETTLEMENT-S16": {"out": [["VATRg", 1]]},
    "SETTLEMENT-S17": {"out": [["PH3", 0.3]]},               # PH3 is the household 30% of the credits held (household_reconciliation.py)
    "SETTLEMENT-S18": {"rec": [["HXMg", 1]]},
    "SETTLEMENT-S19": {"out": [["H7cm", 1]]},
    "SETTLEMENT-S20": {"out": [["VATPs", None], ["VATPi", None], ["VATPn", None], ["VATPc", None]]},
    "SETTLEMENT-S22": {"out": [["LTCs", 1]]},                 # LTCs' basis: the holdout states' part, relief they keep
    "SETTLEMENT-S23": {"rec": [["SUR3g", 1]]},
    "SETTLEMENT-S24": {"rec": [["G11Tg", 1]]},
    "LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE": {"out": [["LVb", "benefits"]], "rec": [["LVc", round(1 / 0.875, 6)]]},   # contributions gross of their 12.5% offset; benefits without the fund's administration (leave_split(); the share from the note)
    "LINE-EDU-REPLACEMENT-NET-OF-EXISTING-LAW-AND-": {"out": [["EDUB", 1]], "rec": [["EDUPg", round(1 / 0.875, 6)]]},   # booked net of its 12.5% offset; D3 counts it gross (household_reconciliation.py)
    "LINE-NEW-INDEXED-INCOME-CONTRIBUTIONS": {"rec": [["ICH", 1]]},   # the high part only, as household_reconciliation.py keys the line
    "LINE-SS-ACTUAL-2031-START-HIGH-BASE-PACKAGE-A": {"out": [["F5", 1]], "rec": [["O1", None], ["O2", None], ["SSF", None]]},
    "LINE-H1A": {"rec": [["H1a", 1]]},
    "LINE-H1B": {"rec": [["H1b", 1]]},
    "LINE-HOUSING-EXTRA": {"out": [["HOU2", 1]]},
    "LINE-PARTICIPATION-LAB-10-PAID-ON-RAMPS": {"out": [["LAB10", 1]]},
    "LINE-IRS-YIELD-ALLOWANCE-WITH-SMALLER-CAPACIT": {"rec": [["IRSa", 1]]},
    "HLT-10": {"out": [["HLT10", 1]]},
    "CLI-11": {"out": [["CLI11", 1]]},
    "CLI-11R1": {"out": [["CLI11", 1]]},   # the guarantee's 2029 cohort, keyed with CLI-11 (DEC-2026-12-22-06)
    "CLI-5H1": {"out": [["CLI5H1", 1]]},   # the bill credit's first winter (DEC-2026-12-22-03)
    "CLI-1HC": {"out": [["CLI1HC", 1]], "rec": [["CLI1HC", 1]]},   # 25C for tax year 2029: 0.05 paid out, 0.95 lower receipts (Codex's P2 on #753); a bill, so its cost is the households' gain (DEC-2026-12-22-19)
    "G8P": {"rec": [["IRSa", 1]]},
    "LINE-HI-H1A-AND-PART-A-HLT-6-SHARE": {"rec": [["H1a", 1]]},   # HI's share of H1a, which H1a's row counts (+0.2358)
    "INC-1U": {"out": [["INC1U", 1]]},
    "C3A": {"rec": [["CES", 1]]},
}
# Current-law tax lines with a D3 key of their own (the keys' conventions: incidence-keys.csv); the rest are not modeled
INCIDENCE_TAX = {"pay_ss": "wages_cap", "pay_medicare": "wages", "corp": "wages 0.25*x; capital 0.75*x",
                 "customs": "consumption", "exc_highway": "gasoline", "exc_alcohol": "alcohol", "estate_gift": "estate"}


def _key_parts(spec):
    """'wages 0.25*x; capital 0.75*x' or 'alcohol 0.07; consumption 0.021' or 'ctc' -> [(key, fraction)], fractions summing to 1."""
    out = []
    for item in spec.split(";"):
        bits = item.strip().split(None, 1)
        if not bits:
            continue
        c = 1.0 if len(bits) == 1 else float(eval(bits[1].replace("*x", "").replace("x", "1"), {"__builtins__": {}}))
        out.append((bits[0], c))
    s = sum(c for _, c in out)
    if abs(s) < 1e-12:
        raise SystemExit("incidence-rows.csv: key mix %r adds to zero" % spec)
    return [(k, c / s) for k, c in out]


def reconciliation_classes():
    """D3's own classification of every booked line (`household_reconciliation.py`, read as data: its module constants, no
    model run): {line name: [(class, rows, factor)]}, a line named by its audit label or its ID. Classes: D3 (a group of D3
    rows, with the group's factor), ADDED (an added analysis row), G24 (S12, S13, S15 gross, S16, in D3 as a group),
    BOUNDED, PUBLIC, CONVENTION, TIMING."""
    R = _module("sa_reconciliation", RECONCILIATION)
    out = {}
    add = lambda ln, c: out.setdefault(ln, []).append(c)   # noqa: E731
    for g in R.D3_GROUPS:
        for ln in g[2]:
            add(ln, ("D3", [r.lstrip("-") for r in g[3]], g[4] if len(g) > 4 else 1.0))
    for a in R.ADDED:
        for ln in (a[5] if isinstance(a[5], list) else ([a[5]] if a[5] else [])):
            add(ln, ("ADDED", [a[0]], None))
    for ln in R.TIMING:
        if any(ln.startswith(x) for x in ("Settlement S12:", "Settlement S13:", "Settlement S15:", "Settlement S16:")):
            add(ln, ("G24", list(R.G24_GROUP[1]), None))
        else:
            add(ln, ("TIMING", [], None))
    for b in R.BOUNDED:
        add(b[0], ("BOUNDED", [], None))
    for ln in R.PUBLIC:
        add(ln, ("PUBLIC", [], None))
    for ln in R.CONVENTION:
        add(ln, ("CONVENTION", [], None))
    return out


def line_class_key(pid, label):
    """How household_reconciliation.py names a page line: its audit label for a settlement item or presentation line, its ID
    otherwise; the reconciliation cuts a few long labels, so a label matches the start of the page's."""
    return label if pid.startswith(("LINE-", "SETTLEMENT-")) else pid


def leave_benefit_share():
    """Paid leave's benefits without the fund's administration, as a share of the line's outlays over FY2030-39, from the
    reconciliation note (`leave_split()`): its "Paid leave benefits (FAM-3)" row over the line's booked outlays."""
    with open(RECONCILIATION_NOTE) as f:
        t = f.read()
    num = lambda x: float(x.replace(",", ""))   # noqa: E731
    m1 = re.search(r"^\| Paid leave benefits \(FAM-3\) \| benefit \| ([\d,.]+) \|", t, re.M)
    m2 = re.search(r"^\| Paid leave actual contributions and benefits \| D3 \| [\d,.]+ \| ([\d,.]+) \|", t, re.M)
    if not (m1 and m2):
        raise SystemExit("fifths: household-reconciliation.md no longer has paid leave's benefits and the line's outlays")
    return num(m1.group(1)) / num(m2.group(1))


def fifths_data(pl, tx, levers):
    """{year, households_m, keys, rows, lines, tax, goals}: what the page needs to show who gains and who pays by income
    fifth in FY2040 and the six goals, booked. `lines`: {line id: {out|rec: {v: [5 shares], w: the weight's sum, rows:
    [D3 ids], split: true where the gain is split over rows by their D3 amounts}}}; a household's gain on a side times v[q]
    is fifth q's share. The builder fails if a keyed line or row is missing, or if a lever's registry incidence key is not
    among the rows of the lines it moves."""
    with open(HH_RESULTS) as f:
        hk = json.load(f)["provisions"]
    keys = {}
    for k, r in hk["keys"].items():
        s = [float(x) for x in r["shares"]]
        t = sum(s)
        keys[k] = {"v": [x / t for x in s], "src": r["source"]}
    with open(INCIDENCE_ROWS, newline="") as f:
        rows = {r["id"]: r for r in csv.DictReader(f)}
    with open(HH_LEDGER) as f:
        L = json.load(f)
    led, kind = {}, {}
    for sec, fld in (("bills", "cost_mid"), ("revenue", "mid"), ("cuts", "saves_tn")):
        for b in L[sec]:
            led[b["id"]] = b[fld]
            kind[b["id"]] = sec

    def amount(formula, at=None):
        def val(m):
            if at is not None and m.group(1) == at[0]:
                return repr(at[1])
            return repr(led[m.group(1)])
        return float(eval(re.sub(r"\[([^\]]+)\]", val, formula), {"__builtins__": {}}))

    def row_v(rid):
        if rid not in rows:
            raise SystemExit("fifths: D3 row %s is not in incidence-rows.csv" % rid)
        v = [0.0] * 5
        for k, c in _key_parts(rows[rid]["parts"]):
            if k not in keys:
                raise SystemExit("fifths: key %s (row %s) is not among the household model's keys" % (k, rid))
            for q in range(5):
                v[q] += c * keys[k]["v"][q]
        return v
    page_out = {p["id"] for p in pl}
    page_rec = {p["id"] for p in pl if p["rec"]} | {p["id"] for p in tx["plan"]} | {"SETTLEMENT-S04-SURTAX-NETTING"}
    spec = {}
    # a row scenario Q-G replaces ("replaces HCU in Q-G") keys a line through its replacement, the row D3 counts
    repl = {}
    for rid, r in rows.items():
        for old in re.findall(r"replaces (\w+) in Q-G", r["basis"]):
            repl[old] = rid
    # a line a D3 row's amount names: the coefficient on [ID], signed so it multiplies the household's gain
    for rid0, r in rows.items():
        rid = repl.get(rid0, rid0)
        for lid in sorted(set(re.findall(r"\[([^\]]+)\]", r["amount"]))):
            if lid not in page_out and lid not in page_rec:
                continue
            c = amount(r["amount"], (lid, 1.0)) - amount(r["amount"], (lid, 0.0))
            if abs(c) < 1e-12:
                continue
            nat = 1 if (kind.get(lid) == "bills") == (r["side"] == "benefit") else -1   # a bill's cost is a benefit; a revenue row's yield a cost
            for side in ("out", "rec"):
                if (side == "out" and lid in page_out) or (side == "rec" and lid in page_rec):
                    spec.setdefault(lid, {}).setdefault(side, []).append([rid, round(c * nat, 6)])
    leave = leave_benefit_share()
    classes = reconciliation_classes()
    names = {p["id"]: line_class_key(p["id"], p["label"]) for p in pl}
    for p in tx["plan"]:
        names.setdefault(p["id"], line_class_key(p["id"], p["label"]))

    def class_of(lid):
        n = names.get(lid, lid)
        for k, v in classes.items():
            if n == k or (len(k) > 40 and n.startswith(k)):
                return v
        return None
    for lid, sides in INCIDENCE_LINES.items():
        sides = {sd: [[r, round(leave, 6) if w == "benefits" else w] for r, w in lst] for sd, lst in sides.items()}
        if lid in spec:
            raise SystemExit("fifths: %s is keyed both by a row's formula and by INCIDENCE_LINES" % lid)
        for side, lst in sides.items():
            if (side == "out" and lid not in page_out) or (side == "rec" and lid not in page_rec):
                raise SystemExit("fifths: INCIDENCE_LINES keys %s:%s, which is not a line of the page's data" % (lid, side))
            if any(w is None for _, w in lst):
                amt = {rid: amount(rows[rid]["amount"]) if rid in rows else None for rid, _ in lst}
                if any(a is None for a in amt.values()):
                    raise SystemExit("fifths: %s names a row not in incidence-rows.csv" % lid)
                t = sum(amt.values())
                lst = [[rid, round(amt[rid] / t, 6), True] for rid, _ in lst]
            spec.setdefault(lid, {})[side] = [list(x) for x in lst]
    # a scoring convention (CONVENTION in the reconciliation: offsets, matched gross-ups) reaches no household beyond what
    # D3 counts elsewhere: keyed at nothing, so it is not "not modeled"; the other unkeyed lines carry D3's reason
    why = {}
    for lid in names:
        c = class_of(lid)
        kinds = {x[0] for x in (c or [])}
        if "CONVENTION" in kinds and lid not in spec:
            spec[lid] = {sd: [] for sd in ("out", "rec") if (sd == "out" and lid in page_out) or (sd == "rec" and lid in page_rec)}
        elif lid not in spec and kinds & {"PUBLIC", "BOUNDED", "TIMING"}:
            why[lid] = ("public goods, agency capacity or payments to firms and governments, which D3 leaves out" if "PUBLIC" in kinds else
                        "D3 bounds it without a key" if "BOUNDED" in kinds else "outside D3's FY2030-39 window")
    lines = {}
    for lid, sides in spec.items():
        e = {}
        for side, lst in sides.items():
            v = [0.0] * 5
            for x in lst:
                rv = row_v(x[0])
                for q in range(5):
                    v[q] += x[1] * rv[q]
            e[side] = {"v": [round(a, 8) for a in v], "w": round(sum(x[1] for x in lst), 6), "rows": [x[0] for x in lst],
                       "rw": [[x[0], x[1]] for x in lst],   # each row's weight (step 7's full run spreads each row on its own key)
                       "split": any(len(x) > 2 for x in lst), "conv": not lst}
        lines[lid] = e
    tax = {}
    for tid, k in INCIDENCE_TAX.items():
        if tid not in {l["id"] for l in tx["lines"]}:
            raise SystemExit("fifths: INCIDENCE_TAX keys %s, which is not a tax line" % tid)
        v = [0.0] * 5
        for kk, c in _key_parts(k):
            for q in range(5):
                v[q] += c * keys[kk]["v"][q]
        tax[tid] = {"v": [round(a, 8) for a in v], "key": k}
    # a lever's registry incidence key must be among the rows that key the lines it moves
    for lv in levers["levers"]:
        for p in lv["params"]:
            want = {k.strip() for k in (p["key"] or "").split(";") if k.strip()}
            have = set()
            for rid, side, _ in p["moves"]:
                for s in lines.get(rid, {}).values():
                    have |= set(s["rows"])
            if want - have:
                raise SystemExit("fifths: lever %s.%s's incidence key %s is not among the rows keying its lines (%s)" % (
                    lv["id"], p["id"], sorted(want - have), sorted(have)))
    with open(GOALS_CSV, newline="") as f:
        goals = {r["goal"]: {"value": float(r["value"]), "unit": r["unit"], "passes": r["passes"], "what": r["what"], "source": r["source"]}
                 for r in csv.DictReader(f)}
    labels = {rid: rows[rid]["label"] for e in lines.values() for s in e.values() for rid in s["rows"]}
    return {"year": FIFTHS_YEAR, "households_m": hk["households_mid_window_m"],
            "keys_note": "the household model's keys (models/tools/household/results.json): measured on the 2029 CPS where keys.csv says so, the typed legacy key otherwise",
            "rows": labels, "lines": lines, "tax": tax, "goals": goals, "why": why}


def data_module():
    """The budget data layer (`models/tools/budget/data.py`), imported by path: other folders on sys.path could hold a
    module of the same name."""
    return _module("sa_budget_data", os.path.join(BUDGET, "data.py"))


def page_data(budget=None, audit_csv=None):
    ex = BE.explorer_data()
    years = ex["meta"]["years"]
    i0 = years.index(HIST_SHOWN)
    keep = years[i0:]
    wfb = whole_budget(budget)
    accounts = []
    for r in ex["accounts"]:
        key, title, agency, bureau, funcs, bea, cats, src, out, ba, plan, policies, slices = r
        o = out[i0:]
        p = plan[i0:] if plan else None
        if not any(v for v in o if v) and not (p and any(v for v in p if v)):
            continue
        f0 = (funcs or [""])[0]
        # [8] 1 for net interest or an offsetting receipt (hidden unless searched); [9] budget authority ($M, same years)
        # for a discretionary account, where it differs from outlays (Fable review small fixes 9 and 11)
        bav = ba[i0:] if ba and key.endswith(":discretionary") and any(v for v in ba[i0:]) else None
        accounts.append([key, title, agency, bea, f0, o, p, policies, 1 if is_offset_or_interest(key, f0) else 0, bav])
    known = {a[0] for a in accounts}
    groups = []
    for g in ex["groups"]:
        members = [m for m in g["members"] if m[0] in known]
        if members:
            groups.append({"id": g["id"], "label": g["label"], "outcomes": g["outcomes"], "members": members,
                           "basis": sorted(set(g["basis"]))[:3]})
    groups += function_groups(accounts)
    tgroups, title_cov = title_groups(accounts, keep)
    groups += tgroups
    pl = plan_lines(audit_csv)
    tx = tax_data(audit_csv)
    lock = {p["id"] for p in pl if p["locked"]}
    fund_line = {p["id"]: p["fund"] for p in pl if p["fund"]}
    locked_accounts = sorted(a[0] for a in accounts if a[0].startswith("NEW-") and set(a[7] or []) & lock)
    fund_accounts = {a[0]: sorted(fund_line[x] for x in (a[7] or []) if x in fund_line)[0] for a in accounts
                     if a[0].startswith("NEW-") and a[0] not in locked_accounts and set(a[7] or []) & set(fund_line)}
    replaced = sorted({m[0] for g in groups if g["id"] in REPLACED_GROUPS for m in g["members"]})
    totals = {s: {k: [round(wfb[s][y][k + "_bn"], 3) for y in YB] for k in
                  ("gdp", "revenue", "primary_spending", "interest", "deficit", "debt_public")} for s in wfb}
    tx = tax_data(audit_csv)
    cases = risk_cases(what_ifs(wfb, audit_csv))
    for c in cases:
        if c.get("backup_of"):   # its effect with its risk on
            base = next(x for x in cases if x["id"] == c["backup_of"])
            p = case_path(wfb, dict(c, rev=[a + b for a, b in zip(c["rev"], base["rev"])], out=base["out"]))
        else:
            p = case_path(wfb, c)
        c["check"] = {"deficit_pct_2040": round(p[2040]["deficit_pct"], 2), "debt_pct_2056": round(p[2056]["debt_pct"], 1)}
    levers = lever_data(pl, tx)
    m = ex["meta"]
    gdp_all = {y: m["gdp"][i] for i, y in enumerate(years)}
    defl = {y: m["deflator"][i] for i, y in enumerate(years)}
    for y in YB:   # the two GDP series must be one denominator
        if y in gdp_all and abs(gdp_all[y] / 1000 - wfb["booked_plan"][y]["gdp_bn"]) > 1.0:
            raise SystemExit("GDP differs between the ledger and the whole-budget report in FY%d" % y)
    srcs = [budget or BUDGET_CSV, audit_csv or AUDIT_CSV] + [os.path.join(ROOT, p) for p in (
        "models/data/budget/accounts/policy-layer.csv",
        "models/data/budget/accounts/groups.csv", "models/data/budget/accounts/manifest.json", "models/data/fiscal-baseline.csv")] + [
        P4_MEMO, P4_PRICING, P4_PRICING.replace("P4-trims-pricing", "packages-pricing"), RISKS_CSV, RISK_REGISTER, PROVISIONS_CSV,
        os.path.join(ROOT, "models", "data", "inputs", "settlement-paths.csv"), os.path.join(ROOT, "models", "data", "debt-rules-of-thumb.csv"), LEVERS_CSV, TOP_INCOME_CSV, TOP_INCOME_PY,
        os.path.join(RECEIPTS, "by-source.csv"), os.path.join(RECEIPTS, "tax-expenditures.csv"),
        os.path.join(ROOT, "models", "data", "budget", "post-february.csv"), RECOVERY_JSON, FUNDS_ECON, FUNDS_PARAMS, SETTLEMENT_JSON, DYN_PARAMS, DYN_AMEND,
        INCIDENCE_ROWS, HH_RESULTS, HH_LEDGER, GOALS_CSV, RECONCILIATION, RECONCILIATION_NOTE]
    h = hashlib.sha256()
    for s in srcs:
        with open(s, "rb") as f:
            h.update(f.read())
    return {
        "meta": {"app_version": APP_VERSION, "ledger_version": m["version"], "inputs_sha256": h.hexdigest()[:16],
                 "years": keep, "hist_last": m["hist_last"], "budget_years": YB, "edit_years": EDIT,
                 "gdp_m": [gdp_all[y] for y in keep], "deflator": [defl[y] for y in keep],
                 "goal_fy2056": GOAL_FY2056, "milestone_fy2056": MILESTONE_FY2056,
                 "booked_debt_fy2056": round(wfb["booked_plan"][2056]["debt_public_bn"] / wfb["booked_plan"][2056]["gdp_bn"] * 100, 2),
                 "rate": [round(F.marginal_rate(B, y), 6) for y in YB],
                 "coverage": m.get("coverage", {}), "title_coverage": title_cov},
        "accounts": accounts, "groups": groups, "plan_lines": pl, "totals": totals, "whatifs": cases,
        "outcomes": ex["outcomes"], "replaced": replaced, "locked_accounts": locked_accounts, "fund_accounts": fund_accounts, "p4": p4_data(),
        "taxes": tx,
        "search": search_data(pl, tx),
        "funds": trust_funds(),
        "categories": budget_categories(pl, totals),
        "dyn": dynamic_feedback(),
        "response": RESPONSE,
        "levers": levers,
        "fifths": fifths_data(pl, tx, levers),
    }


def render(budget=None, audit_csv=None):
    d = page_data(budget, audit_csv)
    with open(TEMPLATE) as f:
        t = f.read()
    blob = json.dumps(d, separators=(",", ":")).replace("<", "\\u003c")
    page = t.replace("/*__DATA__*/null", blob)
    if page == t:
        raise SystemExit("template has no /*__DATA__*/null slot")
    return page, d


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--check", action="store_true", help="fail if the committed page differs from a fresh build")
    ap.add_argument("--print", action="store_true", help="print each what-if case's effect")
    ap.add_argument("--budget", help="a freshly rebuilt whole-federal-budget.csv (run-all.sh passes build/'s)")
    ap.add_argument("--audit", help="a freshly rebuilt recovery-budget-audit.csv, for the what-ifs and plan lines (run-all.sh passes build/'s)")
    a = ap.parse_args()
    page, d = render(a.budget, a.audit)
    if a.print:
        for c in d["whatifs"]:
            print("%-55s deficit FY2040 %5.2f%%  debt FY2056 %6.1f%%" % (c["label"], c["check"]["deficit_pct_2040"], c["check"]["debt_pct_2056"]))
        print("page %.0f KB, %d accounts, %d groups, %d plan lines" % (len(page) / 1024, len(d["accounts"]), len(d["groups"]), len(d["plan_lines"])))
    elif a.check:
        cur = ""
        if os.path.exists(a.out):
            with open(a.out) as f:
                cur = f.read()
        if cur != page:
            raise SystemExit("scenario-app.html is stale: run build_scenario_app.py and commit it")
        print("scenario-app.html is current")
    else:
        with open(a.out, "w") as f:
            f.write(page)
