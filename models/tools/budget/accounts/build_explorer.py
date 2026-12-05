#!/usr/bin/env python3
"""build_explorer.py: the account explorer page (R24.2's minimal explorer).

Role: writes `account-explorer.html`, one self-contained page that shows federal funding by budget
account and by program group over time: recorded history FY2010-2025, CBO's current-law projection
FY2026-2036, and the booked Project 2050 plan where a change is allocated to an account. It exports
what it shows as CSV and JSON. Status: R24.3b (the OMB-to-CBO account crosswalk; groups filtered by outcome). Generated; never edit the page by hand.

  python3 models/tools/budget/accounts/build_explorer.py [--out FILE]

Reads the ledger through `ledger.py` and GDP and the GDP price index through the budget data layer
(`data.py`, the only place nominal figures become real dollars or shares of GDP). Values on the page
are rounded to $1 million; the ledger CSV keeps $1,000.
"""
import argparse, collections, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import ledger as L          # noqa: E402
import data as D            # noqa: E402
import build_ledger as BL   # noqa: E402

TEMPLATE = os.path.join(HERE, "explorer-template.html")
OUT = os.path.join(HERE, "account-explorer.html")
USASPENDING = os.path.join(L.HAND, "usaspending-accounts.csv")   # committed copy (fetch_usaspending.py)
YEARS = BL.YEARS
BEA_LABEL = {"discretionary": "Discretionary", "mandatory": "Mandatory", "net_interest": "Net interest"}


def _arr(vals):
    return [None if y not in vals else int(round(vals[y])) for y in YEARS]


def explorer_data():
    lines = L.lines()
    accounts = collections.OrderedDict()
    # Agency names: an account's own CBO agency when CBO projects it (a Treasury agency code is not unique
    # to one agency: 020 holds Treasury and the Legal Services Corporation payment; Codex on #544). An
    # account only in OMB's history takes the CBO name that OMB's agency name maps to on the accounts both
    # sources share, when that mapping is unanimous; otherwise OMB's own name.
    cbo_agency = {}
    for l in lines:
        if l["status"] == "current_law_projection":
            cbo_agency.setdefault(L.account_key(l), l["agency"])
    pair = collections.defaultdict(set)
    for l in lines:
        if l["status"] == "actual" and L.account_key(l) in cbo_agency:
            pair[l["agency"]].add(cbo_agency[L.account_key(l)])
    omb_to_cbo = {k: next(iter(v)) for k, v in pair.items() if len(v) == 1}
    def slice_of(a, func, cat):
        k = (func, cat)
        if k not in a["slices"]:
            a["slices"][k] = {"out": collections.defaultdict(float), "ba": collections.defaultdict(float),
                              "plan": collections.defaultdict(float)}
        return a["slices"][k]

    for l in lines:
        if l["status"] == "bridge" or l["kind"] == "receipt":
            continue
        key = L.account_key(l)
        a = accounts.get(key)
        if a is None:
            a = accounts[key] = {"key": key, "title": "", "agency": "", "bureau": "", "bea": l["bea_category"],
                                 "src": set(), "slices": collections.OrderedDict(), "policies": set()}
        proj = l["status"] == "current_law_projection"
        if proj or not a["title"]:
            a["title"], a["bureau"] = l["title"], l["bureau"]
            a["agency"] = cbo_agency.get(key) or omb_to_cbo.get(l["agency"], l["agency"])
        a["src"].add("CBO" if proj else "OMB")
        # An account can span budget functions and baseline categories (CBO splits it into lines; OMB by
        # subfunction): each (function, category) slice keeps its own amounts, so filters never move money
        # between classifications (Codex on #544).
        tgt = slice_of(a, l["function"], l["mod_category"])["out" if l["kind"] == "outlay" else "ba"]
        for y, v in l["values"].items():
            tgt[y] += v
    stems = {l["line_id"][:-4]: l for l in lines if l["status"] == "current_law_projection" and l["kind"] == "outlay"}
    unalloc = collections.defaultdict(float)
    plan_lines = []
    new_accounts = BL.read_new_accounts()
    for p in L.plan_lines("policy_outlay"):
        if p["residual_flag"] == "1":
            for y, v in p["values"].items():
                if y <= BL.PROJ_LAST:
                    unalloc[y] += v
            continue
        st = stems.get(p["line_id"][len("PLAN-%s-" % p["policy_id"]):])
        if st is None:
            # A proposed new account (new-accounts.csv): a new program, or a new mandatory part of an existing
            # account. Current law has nothing on it, so its projection is zero and it has no history.
            st = p
            key = L.account_key(p)
            if key not in accounts:
                na = new_accounts[p["account_id"]]
                accounts[key] = {"key": key, "title": na["title"], "agency": na["agency"], "bureau": na["bureau"],
                                 "bea": p["bea_category"], "src": set(), "slices": collections.OrderedDict(),
                                 "policies": set()}
            accounts[key]["src"].add("NEW")
            zero = slice_of(accounts[key], st["function"], st["mod_category"])
            for y in range(BL.PROJ_FIRST, BL.PROJ_LAST + 1):
                zero["out"].setdefault(y, 0.0)
                zero["ba"].setdefault(y, 0.0)
        a = accounts[L.account_key(st)]
        a["policies"].add(p["policy_id"])
        tgt = slice_of(a, st["function"], st["mod_category"])["plan"]
        for y, v in p["values"].items():
            if y <= BL.PROJ_LAST:
                tgt[y] += v
        plan_lines.append(p["policy_id"])
    bridges = []
    for l in lines:
        if l["status"] == "bridge" and l["kind"] == "outlay":
            bridges.append({"id": l["line_id"], "title": l["title"], "cat": l["mod_category"], "v": _arr(l["values"])})

    def summed(sl, m):
        out = collections.defaultdict(float)
        for x in sl:
            for y, v in x[m].items():
                out[y] += v
        return out

    rows = []
    for a in accounts.values():
        sl = list(a["slices"].values())
        out, ba, plan = summed(sl, "out"), summed(sl, "ba"), summed(sl, "plan")
        if not any(abs(v) >= 0.5 for v in list(out.values()) + list(ba.values()) + list(plan.values())):
            continue
        keys = list(a["slices"])
        slices = None
        if len(keys) > 1:
            slices = [[f, c, _arr(x["out"]), _arr(x["ba"]), _arr(x["plan"]) if x["plan"] else None]
                      for (f, c), x in a["slices"].items()]
        rows.append([a["key"], a["title"], a["agency"], a["bureau"], sorted({f for f, _ in keys}), a["bea"],
                     sorted({c for _, c in keys}), "+".join(sorted(a["src"])), _arr(out), _arr(ba),
                     _arr(plan) if plan else None, sorted(a["policies"]), slices])
    rows.sort(key=lambda r: -abs(r[8][YEARS.index(2026)] or r[8][YEARS.index(2025)] or 0))
    groups = collections.OrderedDict()
    for g in L.groups():
        e = groups.setdefault(g["group_id"], {"id": g["group_id"], "label": g["label"], "members": [], "basis": [],
                                              "outcomes": [o for o in g["outcome_id"].split(";") if o]})
        e["members"].append(["%s:%s" % (g["federal_account"], g["bea_category"]), float(g["share"])])
        e["basis"].append(g["basis"])
    # The OMB-to-CBO crosswalk: for each account that carries crosswalked history, where that history comes from
    xw = collections.defaultdict(list)
    for r in L.crosswalk():
        xw[r["cbo_account"]].append([r["omb_account"], float(r["share"]), r["rule"]])
    outcomes = []
    with open(os.path.join(L.ROOT, "charter", "outcomes.md")) as f:
        for line in f:
            m = re.match(r"\| (OUT-\d\d) \| ([^|]+?) \|", line)
            if m:
                outcomes.append([m.group(1), m.group(2)])
    gdp, defl = D.gdp(), D.deflator("gdp_price_index")
    base = D.adopted_baseline()
    labels = {c["category"]: c["label"] for c in D.categories("baseline")}
    receipts = L.total(L.lines("receipt"))
    m = json.load(open(os.path.join(L.DIR, "manifest.json")))
    usa = collections.defaultdict(list)       # gross, within-account detail: never added to a total
    if os.path.exists(USASPENDING):
        with open(USASPENDING, newline="") as f:
            for r in csv.DictReader(f):
                usa[r["federal_account"]].append([int(r["fiscal_year"]), int(round(float(r["obligations"]))),
                                                  int(round(float(r["gross_outlays"])))])
    shown = {a[0].split(":")[0] for a in rows}
    shown_keys = {a[0] for a in rows}
    # The booked plan's change in net interest (the debt engine's interest on the plan's path less its
    # interest on current law; recovery-budget-paths.csv, case "mixed"): a named line in the all-accounts
    # view, so "with the plan" is the whole plan, not primary changes with interest held at current law.
    interest_change = {}
    with open(os.path.join(L.ROOT, "models", "data", "recovery-budget-paths.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["case"] == "mixed" and BL.PROJ_FIRST <= int(r["year"]) <= BL.PROJ_LAST:
                interest_change[int(r["year"])] = (float(r["interest_bn"]) - float(r["baseline_interest_bn"])) * 1000
    return {
        "meta": {"years": YEARS, "hist_last": BL.HIST_LAST, "proj_last": BL.PROJ_LAST, "version": m["version"],
                 "baseline": m["baseline"], "unit": "USD million, nominal", "coverage": m.get("coverage", {}),
                 "gdp": [round(gdp[y] * 1000) for y in YEARS],
                 "deflator": [round(defl[y] / defl[2026], 6) for y in YEARS]},
        "categories": [[c, labels[c]] for c in D.CATS_OUT],
        "accounts": rows, "bridges": bridges, "groups": list(groups.values()), "outcomes": outcomes,
        "crosswalk": {k: v for k, v in sorted(xw.items()) if k in shown_keys},
        "unallocated_plan": _arr(unalloc),
        "plan_interest_change": _arr(interest_change),
        "totals": {"outlays": _arr({y: base[y]["out_total"] * 1000 for y in YEARS}),
                   "receipts": _arr(receipts)},
        "plan_policies_allocated": sorted(set(plan_lines)),
        "usaspending": {k: sorted(v) for k, v in sorted(usa.items()) if k in shown},
    }


def build(out=OUT):
    d = explorer_data()
    with open(TEMPLATE) as f:
        t = f.read()
    blob = json.dumps(d, separators=(",", ":")).replace("</", "<\\/")
    page = t.replace("/*__DATA__*/null", blob)
    if page == t:
        raise SystemExit("template has no /*__DATA__*/null slot")
    with open(out, "w") as f:
        f.write(page)
    return d


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=OUT)
    build(ap.parse_args().out)
