#!/usr/bin/env python3
"""scenario_reform.py: a scenario app scenario as a `rows` reform for the budget model's `run.py` (R24.4b).

Role: the hand-off from the scenario app to the full model (`accounts/CONTRACT.md`, part 3). It reads a scenario as
the app saves it (its store's `scenarios` document, or the JSON the page's "Copy as a run.py reform" button gives)
and writes the `rows` reform `run.py` recomputes on the booked plan. Status: R24.4b, December 5, 2026. Standard
library only. It changes no adopted input and books nothing: a reform is analysis, never a booking.

    python3 models/tools/budget/scenario-app/scenario_reform.py SCENARIO.json            # print the reform
    python3 models/tools/budget/scenario-app/scenario_reform.py SCENARIO.json --out R.json
    python3 models/tools/budget/run.py --reform SCENARIO.json --out DIR                  # run.py converts it itself

The arithmetic is the page's own (`scenario-template.html`, Core `fullDelta` and `reform`), so the rows are exactly
what the page summed: every edit is stored by account in $M; an account or group edit's FY2029-2036 changes are
kept, and after FY2036 it holds its FY2036 share of GDP (`DEC-2026-12-01-24`); a plan-line edit carries every year to
FY2056. Each edit becomes one outlay row ($B); a tax edit (R24.6: a tax line by source, or one of the plan's own tax
lines scaled) becomes one revenue row; a plan-line edit on a line that carries its own receipts also scales them
(a revenue row), and an edit the page locks (a line paid by a dedicated fund) is left out and listed under
`not_recomputed` (Espen's answer B, v2). A what-if case becomes its receipt and outlay rows; the rate case adds
interest directly, which a `rows` reform cannot express, so it is listed under `not_recomputed` and left out.
A policy lever (round 3, step 2) is stored like a plan-line edit, every year to FY2056 by account with its own receipts, and
becomes the same rows; it is never locked, and its conflicts (a lever and a percent edit on one line, or two levers) are flagged.
`scenario.flags` names what the recompute cannot fix: a plan-line edit scales outlays only, an edit and a what-if on the
same booked line count twice, a cut to an account the national health plan replaces counts twice, and a scenario
made on other inputs carries changes measured on another baseline (flagged, not refused).
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIND = {"group": "Program group", "account": "Account", "plan": "Plan line", "tax": "Tax line", "plantax": "The plan's tax line", "lever": "Policy lever"}
TAX_KINDS = ("tax", "plantax")   # R24.6: edits by tax source: a receipts change only, stored as `rev` ($M)
# The booked lines each what-if case takes out (build_scenario_app.what_ifs): an edit to the same line counts twice
WHATIF_LINES = {"vat": ("SETTLEMENT-S15", "SETTLEMENT-S16"), "states": ("HLT-7", "HLT-9", "SETTLEMENT-S05"), "healthcap": ("HLT-7",)}
TRUST_FUNCTIONS = ("650", "570")   # Social Security, Medicare: their trust funds are outside the recompute's rows
NOTE = ("Generated from a scenario app scenario (R24.4b). Analysis, not a booking: it changes no adopted input. "
        "run.py recomputes it on the booked plan (base plan, case mixed); only recomputed figures go into a memo.")


def slug(s):
    """The page's own slug (`slug` in the template)."""
    s = re.sub(r"[^a-z0-9]+", "-", (s or "scenario").lower()).strip("-")[:48]
    return s or "scenario"


def _data(budget=None):
    sys.path.insert(0, HERE)
    import build_scenario_app as A   # noqa: E402
    return A.page_data(budget)


def full_delta(part, rec, meta, gdp_plan):
    """Core.fullDelta: an edit part's change ($M) over the budget years."""
    BY, EY, YRS = meta["budget_years"], meta["edit_years"], meta["years"]
    if rec["kind"] in ("plan", "lever"):   # a lever stores every year to FY2056, like a plan line
        return [float(v) for v in part["d"]]
    gdp = lambda y: meta["gdp_m"][YRS.index(y)] if y in YRS else gdp_plan[BY.index(y)] * 1000
    last = EY[-1]
    stop = (rec.get("rule") or {}).get("after") is False   # a typed FY2036 value the reader chose not to continue
    return [float(part["d"][EY.index(y)]) if y <= last else 0.0 if stop else float(part["d"][-1]) / gdp(last) * gdp(y) for y in BY]


def package_parts(pk, data):
    """Core.pkgParts: package P4 (draft, not decided) as $B a year: the starting point, P2's top-end measures and the VAT
    step as receipts (positive raises them), and each trim netted for the fund that pays it unless its rate is held."""
    P, BY = data.get("p4"), data["meta"]["budget_years"]
    n = len(BY)
    out = {"foot": [0.0] * n, "rev": [0.0] * n, "trims": {}}
    if not pk or not pk.get("on") or not P:
        return out
    hold = pk.get("hold") or []

    def net(fund, s):
        nt = P["net"].get(fund)
        if not nt or fund in hold:
            return list(s)
        return [v * nt[1] if y >= nt[0] else v for y, v in zip(BY, s)]
    add = lambda a, s, k: [a.__setitem__(i, a[i] + k * s[i]) for i in range(n)]
    if pk.get("footing"):
        add(out["foot"], P["unbooked"], 1)
        add(out["foot"], P["corr"], 1)
        add(out["foot"], net("HF", P["c4"]), 1)
    if pk.get("top"):
        for t in P["top"]:
            add(out["rev"], t["s"], -1)
    if float(pk.get("vat") or 0):
        add(out["rev"], P["vat_point"], -float(pk["vat"]))
    trims = {t["id"]: t for t in P["trims"]}
    for i in pk.get("trims") or []:
        if i in trims:
            out["trims"][i] = (trims[i], net(trims[i]["fund"], trims[i]["s"]))
    return out


def package_rows(pk, data):
    """Core.pkgRows: the package as reform rows."""
    BY, pp, rows = data["meta"]["budget_years"], package_parts(pk, data), []
    if not pk or not pk.get("on"):
        return rows

    def put(rid, label, side, s):
        fy = {str(y): round(v, 6) for y, v in zip(BY, s) if abs(v) >= 5e-7}
        if fy:
            rows.append({"id": rid, "label": label, "side": side, "fy": fy})
    put("package:footing", "Package (draft): the unbooked list and the audit's corrections", "outlays", pp["foot"])
    put("package:receipts", "Package (draft): P2's top-end measures and the VAT step", "revenue", pp["rev"])
    for i in pk.get("trims") or []:
        if i in pp["trims"]:
            t, s = pp["trims"][i]
            put("package:trim:" + i, "Package (draft): trim %s %s" % (i, t.get("line") or ""), "outlays", s)
    return rows


def locked(r, data):
    """Core.locked: why an edit waits for the full model (Espen's answer B), or None. A locked edit is left out of the
    page's figures and of the reform, and listed under `not_recomputed`."""
    if r["kind"] == "lever":   # round 3, step 2: a lever moves its linked lines together; the builder checks none is locked on its own
        return None
    if r["kind"] == "plan":
        pl = {p["id"]: p for p in data["plan_lines"]}.get(r["id"])
        return pl.get("locked") if pl else None
    if r["kind"] == "plantax":
        pt = {p["id"]: p for p in (data.get("taxes") or {}).get("plan", [])}.get(r["id"])
        return pt.get("locked") if pt else None
    if r["kind"] == "tax":
        return None
    L = set(data.get("locked_accounts") or [])
    return "reaches a proposed account the plan pays from a dedicated fund" if any(pt["a"] in L for pt in r.get("parts") or []) else None


def flags(sc, data):
    """What the recompute cannot fix and the reader must see (Fable's scenario-app review, points for the recompute
    worker 4, 6 and 7). The page's Core `flags` gives the same list, less the inputs check (the page is always current)."""
    out, replaced = [], set(data.get("replaced") or [])
    if (sc.get("pkg") or {}).get("on"):
        out.append("package (draft, not decided): its rows are the memo's quick estimates, each trim already netted for the fund that pays it; the recompute adds them as general-fund rows")
    funds = {a[0] for a in data["accounts"] if a[4] in TRUST_FUNCTIONS}
    pls = {p["id"]: p for p in data["plan_lines"]}
    for r in sc.get("records") or []:
        rid, lk = "%s:%s" % (r["kind"], r["id"]), locked(r, data)
        if r["kind"] == "lever":
            lever_flags(r, sc, data, out)
            continue
        if lk:
            out.append(rid + ": locked until the full model recomputes it (" + lk + "); not added to the page's figures or the reform")
        if r["kind"] == "tax":
            out.append(rid + ": a tax-line change is static: people and the economy are assumed not to respond, so a real rate change would raise (or lose) less than shown")
            if ({l["id"]: l for l in (d_taxes(data)["lines"])}.get(r["id"]) or {}).get("trust"):
                out.append(rid + ": changes receipts credited to Social Security's or Medicare's trust funds; the recompute moves unified deficits and debt, not the trust fund's balance or its tests")
            continue
        if r["kind"] == "plantax":
            out.append(rid + ": scales the booked line's receipts; what the line pays for, or pays back, stays as booked")
            if not lk:
                lines = {c["id"]: c.get("lines") or [] for c in data["whatifs"]}
                for cid in sc.get("whatifs") or []:
                    if r["id"] in tuple(WHATIF_LINES.get(cid, ())) + tuple(lines.get(cid, ())):
                        out.append(rid + " and the what-if " + cid + " both change " + r["id"] + ": counted twice")
                if (pls.get(r["id"]) or {}).get("rec") and any(x["kind"] == "plan" and x["id"] == r["id"] and not locked(x, data)
                                                                for x in sc.get("records") or []):
                    out.append(rid + " and the plan-line edit plan:" + r["id"] + " both change " + r["id"] + "'s receipts: counted twice")
            continue
        if r.get("fund"):
            out.append(rid + ": paid by the " + r["fund"] + ("; the fund's rate is held, as decided (DEC-2026-12-06-03, -04), so the whole change reaches the general fund" if (r.get("rule") or {}).get("hold") is not False
                       else "; with the fund's rule answering part of it, as package P4's memo nets it, not the decided hold") + "; the recompute adds it as rows, not through the fund")
        if r["kind"] == "plan":
            if not (pls.get(r["id"]) or {}).get("rec") and not r.get("fund"):
                out.append(rid + ": a plan-line edit scales the line's outlays; the line carries no receipts of its own, so whatever pays for it stays as booked")
            lines = {c["id"]: c.get("lines") or [] for c in data["whatifs"]}
            for cid in ([] if lk else sc.get("whatifs") or []):   # a locked edit is not counted, so not twice
                if r["id"] in tuple(WHATIF_LINES.get(cid, ())) + tuple(lines.get(cid, ())):
                    out.append(rid + " and the what-if " + cid + " both change " + r["id"] + ": counted twice")
        elif any(pt["a"] in replaced for pt in r.get("parts") or []):
            out.append(rid + ": edits an account the national health plan replaces; a cut after the switch counts the saving twice")
        if r["kind"] != "plan" and any(pt["a"] in funds for pt in r.get("parts") or []):
            out.append(rid + ": edits Social Security or Medicare spending; the recompute moves unified deficits and debt, not the trust fund's balance or its tests")
    out.extend(lever_conflicts(sc.get("records") or [], data))
    if sc.get("inputs_sha256") and sc["inputs_sha256"] != data["meta"]["inputs_sha256"]:
        out.append("made on other inputs (%s, now %s): its changes were measured on another baseline; reopen and remake its edits"
                   % (sc["inputs_sha256"], data["meta"]["inputs_sha256"]))
    return out


EDIT_NAME = {"plan": "plan-line", "plantax": "plan-tax-line", "tax": "tax-line", "group": "program-group", "account": "account"}


def lever_flags(r, sc, data, out):
    """Core.leverFlags: what the recompute cannot fix for a policy lever (round 3, step 2)."""
    rid = "lever:" + r["id"]
    lv = next((l for l in (data.get("levers") or {}).get("levers", []) if l["id"] == r["id"]), None) or {"params": []}
    values = (r.get("rule") or {}).get("values") or {}
    trust = {l["id"]: l.get("trust") for l in d_taxes(data)["lines"]}
    if r.get("taxline"):
        out.append(rid + ": a payroll-tax rate change is static: people and the economy are assumed not to respond, so a real rate change would raise (or lose) less than shown")
        if trust.get(r["taxline"]):
            out.append(rid + ": changes receipts credited to Social Security's or Medicare's trust funds; the recompute moves unified deficits and debt, not the trust fund's balance or its tests")
    if r.get("fund"):
        out.append(rid + ": paid by the " + r["fund"] + "; the fund's rate is held, as decided (DEC-2026-12-06-03, -04), so the whole change reaches the general fund; the recompute adds it as rows, not through the fund")
    if any(p["id"] in values and p["badge"] != "live-exact" for p in lv["params"]):
        out.append(rid + ": a labeled estimate: the booked path scaled or moved in time, not a new run of the budget or household model")
    mine = [x[0] for x in r.get("rows") or []]
    lines = {c["id"]: c.get("lines") or [] for c in data["whatifs"]}
    for cid in sc.get("whatifs") or []:
        for l in tuple(WHATIF_LINES.get(cid, ())) + tuple(lines.get(cid, ())):
            if l in mine:
                out.append(rid + " and the what-if " + cid + " both change " + l + ": counted twice")


def lever_keys(r):
    """Core.leverKeys: the edits on the same booked line that a lever's rows would meet."""
    k = {}
    for rid, side, src in r.get("rows") or []:
        if src == "tax":
            k["tax:" + rid[4:]] = rid
        elif src == "net":
            k["plantax:SETTLEMENT-S04"] = k["plan:SETTLEMENT-S04"] = "SETTLEMENT-S04"
        else:
            k["plan:" + rid] = rid
            if side == "rec":
                k["plantax:" + rid] = rid
    return k


def lever_conflicts(records, data):
    """Core.leverConflicts: one lever per line. A lever and a plan-line, plan-tax or tax-line edit on one line, or two levers
    on one line, count it twice; both are named."""
    out = []
    ls = [r for r in records if r["kind"] == "lever" and r.get("rows")]
    for lr in ls:
        keys = lever_keys(lr)
        for r in records:
            if r["kind"] == "lever" or "%s:%s" % (r["kind"], r["id"]) not in keys or locked(r, data):
                continue
            out.append("Conflict: the lever \u201c" + lr["label"] + "\u201d and the " + EDIT_NAME[r["kind"]] + " edit " + r["kind"] + ":" + r["id"] +
                       " both change " + keys["%s:%s" % (r["kind"], r["id"])] + ": counted twice; keep one of them")
    lev = {lv["id"]: lv for lv in (data.get("levers") or {}).get("levers", [])}
    for lr in ls:   # two parameters of one lever that price the same line from different models
        sl, v = (lev.get(lr["id"]) or {}).get("same_line"), (lr.get("rule") or {}).get("values") or {}
        if sl and sl[0] in v and sl[1] in v:
            out.append("Conflict: the lever \u201c" + lr["label"] + "\u201d sets both " + " and ".join(sl) +
                       ", two prices of the same line from different models: counted twice; keep one of them")
    for i in range(len(ls)):
        for j in range(i + 1, len(ls)):
            a = [x[0] for x in ls[i]["rows"]]
            b = [x[0] for x in ls[j]["rows"]]
            shared = [x for q, x in enumerate(b) if x in a and b.index(x) == q]
            if shared:
                out.append("Conflict: the levers \u201c" + ls[i]["label"] + "\u201d and \u201c" + ls[j]["label"] + "\u201d both change " +
                           ", ".join(shared) + ": counted twice; keep one lever per line")
    return out


def d_taxes(data):
    return data.get("taxes") or {"lines": [], "plan": []}


def reform_from_scenario(sc, data=None):
    """The `rows` reform for scenario `sc` (a dict with `records` and `whatifs`), on the page's data `data`."""
    d = data or _data()
    meta, BY = d["meta"], d["meta"]["budget_years"]
    gdp_plan = d["totals"]["booked_plan"]["gdp"]
    rows, skipped = [], []
    for r in sc.get("records") or []:
        if locked(r, d):
            skipped.append("locked:%s:%s" % (r["kind"], r["id"]))
            continue
        tot = [0.0] * len(BY)
        for pt in r.get("parts") or []:
            for i, v in enumerate(full_delta(pt, r, meta, gdp_plan)):
                tot[i] += v
        fy = {str(y): round(v / 1000, 6) for y, v in zip(BY, tot) if abs(v) >= 5e-4}
        if fy:
            rows.append({"id": "%s:%s" % (r["kind"], r["id"]), "label": "%s: %s" % (KIND.get(r["kind"], r["kind"]), r.get("label") or r["id"]),
                         "side": "outlays", "fy": fy})
        fr = {str(y): round(float(v) / 1000, 6) for y, v in zip(BY, r.get("rev") or []) if abs(float(v)) >= 5e-4}
        if fr and r["kind"] in TAX_KINDS:
            rows.append({"id": "%s:%s" % (r["kind"], r["id"]), "label": "%s: %s" % (KIND[r["kind"]], r.get("label") or r["id"]),
                         "side": "revenue", "fy": fr})
        elif fr:
            rows.append({"id": "%s:%s:receipts" % (r["kind"], r["id"]),
                         "label": "%s: %s (its own receipts)" % (KIND.get(r["kind"], r["kind"]), r.get("label") or r["id"]),
                         "side": "revenue", "fy": fr})
        # v4 (diagnosis F2): a fund-paid edit's rate response (Core.fundResponse), as package P4's memo nets it
        ff = {str(y): round(float(v) / 1000, 6) for y, v in zip(BY, r.get("fundrev") or []) if abs(float(v)) >= 5e-4}
        if ff:
            rows.append({"id": "%s:%s:fund" % (r["kind"], r["id"]),
                         "label": "%s: %s (the %s's rate response, as package P4 nets it)" % (KIND.get(r["kind"], r["kind"]), r.get("label") or r["id"], r.get("fund")),
                         "side": "revenue", "fy": ff})
    cases = {c["id"]: c for c in d["whatifs"]}
    for cid in sc.get("whatifs") or []:
        c = cases.get(cid)
        if c is None:
            raise SystemExit("scenario: unknown what-if case %r" % cid)
        if c.get("backup_of") and c["backup_of"] not in (sc.get("whatifs") or []):
            continue   # Core.caseOn: a backup counts only while its risk is on
        if c.get("int") or c.get("shift"):
            skipped.append(cid)
            continue
        for side, key in (("revenue", "rev"), ("outlays", "out")):
            fy = {str(y): round(v, 6) for y, v in zip(BY, c[key]) if abs(v) >= 5e-7}
            if fy:
                rows.append({"id": "whatif:%s:%s" % (cid, side), "label": "What-if (not a booking): %s" % c["label"], "side": side, "fy": fy})
    rows += package_rows(sc.get("pkg"), d)
    name = sc.get("name") or "Untitled scenario"
    return {
        "id": "scenario-" + slug(name), "label": "Scenario app: " + name, "kind": "rows", "base": "plan", "case": "mixed",
        "source": "scenario app v%s on account ledger v%s (inputs %s)" % (sc.get("app_version", meta["app_version"]),
                                                                          sc.get("ledger_version", meta["ledger_version"]),
                                                                          sc.get("inputs_sha256", meta["inputs_sha256"])),
        "scenario": {"name": name, "description": sc.get("description") or "", "app_version": sc.get("app_version", meta["app_version"]),
                     "ledger_version": sc.get("ledger_version", meta["ledger_version"]),
                     "inputs_sha256": sc.get("inputs_sha256", meta["inputs_sha256"]),
                     "inputs_match": sc.get("inputs_sha256", meta["inputs_sha256"]) == meta["inputs_sha256"],
                     "whatifs": list(sc.get("whatifs") or []), "not_recomputed": skipped, "flags": flags(sc, d)},
        "rows": rows, "note": NOTE,
    }


def load(path, data=None):
    """A scenario file (the app's saved document or a reform the page copied) as a reform; a reform file as itself."""
    with open(path, encoding="utf-8") as f:
        sc = json.load(f)
    if "kind" in sc:
        return sc
    if "records" not in sc:
        raise SystemExit("%s: neither a reform (no \"kind\") nor a scenario app scenario (no \"records\")" % path)
    return reform_from_scenario(sc, data)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scenario", help="a scenario as the app saves it (JSON)")
    ap.add_argument("--out", help="write the reform here (default: print it)")
    ap.add_argument("--budget", help="a freshly rebuilt whole-federal-budget.csv for the page's data")
    a = ap.parse_args(argv)
    r = load(a.scenario, _data(a.budget))
    if not r.get("scenario", {}).get("inputs_match", True):
        print("warning: the scenario was made on other inputs (%s); its stored changes are used as they are" %
              r["scenario"]["inputs_sha256"], file=sys.stderr)
    text = json.dumps(r, indent=1) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
