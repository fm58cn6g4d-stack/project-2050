#!/usr/bin/env python3
"""full_run.py: run the scenarios the app flags with "Ask for a full run" through the models (round 3, phase 2, step 7).

Role: the scenario app's "Ask for a full run" (design `dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`,
part 2 screen E; `DEC-2026-12-11-16`: the lead's existing safety-net check picks the requests up, no new session). The page
saves a scenario in its store (the artifact's `scenarios` collection) with `full_run.status` "requested". A Claude session
reads the collection with the ArtifactData tool, saves it to a file, runs this script on it, and writes each result back
to its document's `full_run` field, where the page shows it beside its own figures with the run's date. The exact steps
for the lead are in this folder's README ("Ask for a full run"). Status: step 7, part 2. Books nothing and moves no booked
figure: each run is analysis of one scenario on the booked plan.

    python3 models/tools/budget/scenario-app/full_run.py REQUESTS.json --out build/full-run   # the flagged ones
    python3 models/tools/budget/scenario-app/full_run.py REQUESTS.json --out DIR --all        # every scenario in the file

REQUESTS.json is the collection as the ArtifactData tool lists it: a list of documents (or {"docs": [...]}), each either
the document itself with its `id`, or {"id": ..., "data": {...}}. The script writes DIR/updates.json, {document id:
{"full_run": {...}}}, the fields to write back, and keeps each run's files in DIR/<id>/.

What a full run gives, for each scenario:
  * **the budget model**: `run.py --reform` on the scenario (the same rows the page's "Copy as a run.py reform" gives, on
    the booked plan): debt held by the public in FY2040 and FY2056 and the change from the booked plan, the model's version;
  * **the household model**: B3 and F2 recomputed exactly as the booked figures are (`models/bookings/household_distribution.py`),
    with the scenario's keyed changes added as rows of their own: each changed booked line is spread over the D3 rows
    that key it (the page's own map, `Core.fifthPieces` and `Core.fifthKey`, step 5), each on its row's key, FY2030-39;
    a current-law tax line on its key. Changes no D3 row keys (an agency budget, defense, a fund's rate answering), the
    what-if cases and the package are listed as not in the household run;
  * **A2**, an estimate (the lead's choice, option (a)): each household's FY2040 change in cash channels (pay, direct
    taxes, cash benefits), spread over households as for B3, is split equally over the household's worker units in the
    take-home model (`models/bookings/take_home_views.py --scenario-hh`) and the share of Q1-Q4 worker units ahead is
    recounted; with no edits it is the booked A2 exactly. It leaves out noncash items and every year but FY2040 (`A2_NOTE`).
A request made on other inputs than the page's now is run on its stored changes and flagged, as the reform hand-off does.
Standard library only, plus Node.js for the page's Core (as the app's tests use it).
"""
import argparse, csv, datetime, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
RUN_PY = os.path.join(ROOT, "models", "tools", "budget", "run.py")
BOOKINGS = os.path.join(ROOT, "models", "bookings")
INCIDENCE_ROWS = os.path.join(ROOT, "models", "data", "inputs", "incidence-rows.csv")
GOALS_CSV = os.path.join(ROOT, "models", "data", "goals.csv")
WINDOW = range(2030, 2040)   # D3's window: B3 and F2 are FY2030-39 tests
A2_NOTE = ("A2 here is an estimate (the lead's method for a full run): each household's FY2040 change in cash (pay, direct "
           "taxes and cash benefits, spread as for B3) is split equally over its worker units and the share of Q1-Q4 "
           "workers ahead recounted on the take-home model. It leaves out noncash items (prices, services in kind, health "
           "costs), capital income, and every year but FY2040.")


def _app():
    sys.path.insert(0, HERE)
    import build_scenario_app as A   # noqa: E402
    return A


def core_js(A):
    with open(A.TEMPLATE) as f:
        t = f.read()
    return t[t.index("/*CORE-START*/"):t.index("/*CORE-END*/")]


def node(A, data, script):
    js = core_js(A) + "\nCore.init(" + json.dumps(data) + ");\n" + script
    r = subprocess.run(["node", "-"], input=js, capture_output=True, text=True, timeout=300)
    if r.returncode:
        raise RuntimeError("node: " + r.stderr.strip()[-2000:])
    return json.loads(r.stdout)


def documents(obj):
    """The scenario documents in an ArtifactData listing: [(id, document)]."""
    if isinstance(obj, dict):
        obj = obj.get("docs") or obj.get("documents") or obj.get("items") or []
    out = []
    for d in obj:
        if "data" in d and isinstance(d["data"], dict) and "records" in d["data"]:
            out.append((d.get("id") or d["data"].get("id"), d["data"]))
        else:
            out.append((d.get("id"), d))
    return out


def pieces(A, data, sc):
    """Each record's pieces as the page keys them (Core.fifthPieces, Core.fifthKey): [{label, side, d, key, why}]."""
    return node(A, data, """
var sc=%s, out=[];
(sc.records||[]).forEach(function(r){
  var lk=Core.locked(r); if(lk){out.push({label:r.label, locked:lk}); return;}
  Core.fifthPieces(r).forEach(function(p){ out.push({label:r.label, line:p.line||null, tax:p.tax||null, none:p.none||null, side:p.side, d:p.d, key:Core.fifthKey(p)}); });
});
console.log(JSON.stringify(out));""" % json.dumps({"records": sc.get("records") or []}))


def key_parts(spec):
    return _app()._key_parts(spec)


def extra_rows(A, data, sc):
    """The scenario's keyed changes as household_distribution rows, and what is not in the household run."""
    with open(INCIDENCE_ROWS, newline="") as f:
        inc = {r["id"]: r for r in csv.DictReader(f)}
    BY = data["meta"]["budget_years"]
    rows, left_out = {}, []
    for n, p in enumerate(pieces(A, data, sc)):
        if p.get("locked"):
            left_out.append("%s: %s" % (p["label"], p["locked"]))
            continue
        sgn = 1.0 if p["side"] == "out" else -1.0
        gain = {y: sgn * float(v) / 1000 for y, v in zip(BY, p["d"]) if y in WINDOW}   # $B a year, + = households gain
        g40 = sgn * float(p["d"][BY.index(2040)]) / 1000 if 2040 in BY else 0.0      # FY2040, for A2
        if not any(abs(v) > 1e-9 for v in gain.values()) and abs(g40) <= 1e-9:
            continue
        k = p.get("key")
        if not k:
            left_out.append("%s (%s)" % (p["label"], "spending with no household key" if p.get("none") else
                                         (data.get("fifths", {}).get("why", {}) or {}).get(p.get("line")) or "no D3 row keys this line"))
            continue
        if p.get("tax"):
            spec = [("tax:" + p["tax"], 1.0, key_parts(k["key"]))]
        else:
            if k.get("conv"):
                continue   # a scoring convention: reaches no household beyond what D3 counts elsewhere
            spec = [(rid, w, key_parts(inc[rid]["parts"])) for rid, w in k["rw"]]
        for rid, w, fracs in spec:
            path = {y: v * w for y, v in gain.items()}
            tn = sum(path.values()) / 1000
            rows["SCN%d-%s" % (n, rid)] = {"side": "benefit", "parts": [(kk, c * tn) for kk, c in fracs], "fracs": fracs,
                                           "path": path, "y2040": g40 * w, "base": rid, "rec": p["side"] == "rec",
                                           "label": "Scenario: %s (%s)" % (p["label"], rid)}
    for c in sc.get("whatifs") or []:
        left_out.append("the what-if case %s (not a booked change; no household key)" % c)
    if (sc.get("pkg") or {}).get("on"):
        left_out.append("package P4 (its rows are not keyed here)")
    return rows, left_out


def booked_goals():
    with open(GOALS_CSV, newline="") as f:
        return {r["goal"]: float(r["value"]) for r in csv.DictReader(f)}


def household(A, data, sc, out):
    """B3 and F2 with the scenario's keyed rows added (household_distribution.py --scenario-rows, in its own process: the
    budget and household tools both have modules named `data`)."""
    rows, left_out = extra_rows(A, data, sc)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "household-rows.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f)
    hh = os.path.join(out, "household-2040.json")
    r = subprocess.run([sys.executable, "-W", "ignore", os.path.join(BOOKINGS, "household_distribution.py"), "--scenario-rows", path,
                        "--hh-out", hh], capture_output=True, text=True, cwd=ROOT, timeout=1800)
    if r.returncode:
        raise RuntimeError("household_distribution.py: " + (r.stderr or r.stdout).strip()[-2000:])
    g = json.loads(r.stdout.strip().splitlines()[-1])
    r = subprocess.run([sys.executable, "-W", "ignore", os.path.join(BOOKINGS, "take_home_views.py"), "--scenario-hh", hh],
                       capture_output=True, text=True, cwd=ROOT, timeout=1800)
    if r.returncode:
        raise RuntimeError("take_home_views.py: " + (r.stderr or r.stdout).strip()[-2000:])
    a2 = json.loads(r.stdout.strip().splitlines()[-1])
    with open(os.path.join(ROOT, "models", "tools", "household", "run.py")) as f:
        ver = __import__("re").search(r'^VERSION = "([^"]+)"', f.read(), __import__("re").M).group(1)
    b = booked_goals()
    return {"model": "MOD-household", "model_version": ver, "b3": round(g["b3"], 1), "b3_booked": b["b3"],
            "b3_passes": g["b3"] <= 10.0, "f2": round(g["f2"]), "f2_booked": b["f2"], "f2_passes": g["f2"] >= 0,
            "a2": round(a2["a2"], 1), "a2_booked": b["a2"], "a2_model": round(a2["a2_booked"], 1),
            "f2_where": "%s in FY%d" % tuple(g["f2_where"]), "rows_added": len(rows), "not_in_household_run": left_out,
            "basis": "household_distribution.py (B3, F2) with the scenario's keyed changes as rows of their own, FY2030-39"}


def budget(sc, out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "scenario.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(sc, f)
    r = subprocess.run([sys.executable, RUN_PY, "--reform", path, "--out", os.path.join(out, "budget")],
                       capture_output=True, text=True, cwd=ROOT, timeout=1800)
    if r.returncode:
        raise RuntimeError("run.py: " + (r.stderr or r.stdout).strip()[-2000:])
    with open(os.path.join(out, "budget", "results.json")) as f:
        res = json.load(f)
    h, s, c = res["header"], res["reform_result"], res["change_from_plan"]
    return {"model": h["model_id"], "model_version": h["model_version"],
            "debt_2040": s["2040"]["debt_gdp"], "debt_2056": s["2056"]["debt_gdp"],
            "change_2040": c["2040"]["debt_gdp"], "change_2056": c["2056"]["debt_gdp"],
            "deficit_2040_bn": s["2040"]["deficit_bn"], "change_deficit_2040_bn": c["2040"]["deficit_bn"],
            "not_recomputed": res["reform"].get("scenario", {}).get("not_recomputed", []),
            "flags": res["reform"].get("scenario", {}).get("flags", [])}


def exact_thresholds(A, data, sc):
    """The page prices a threshold at its nearest stored household-model run; a full run prices it at the value asked for
    (Codex on #697). For each lever edit with a threshold (`runs`) at a value between stored points, run the household
    rule at that value (household_runs.py --share) and remake the edit with it, so the budget run and the household run
    both see the exact change. Returns (scenario, notes)."""
    import copy
    recs, notes, over = list(sc.get("records") or []), [], {}
    levers = {lv["id"]: lv for lv in data["levers"]["levers"]}
    for r in recs:
        if r.get("kind") != "lever" or r.get("id") not in levers:
            continue
        for p in levers[r["id"]]["params"]:
            v = ((r.get("rule") or {}).get("values") or {}).get(p["id"])
            if p.get("response") != "runs" or v is None or any(abs(pt - float(v)) < 1e-9 for pt, _ in p["runs"] or []):
                continue
            q = subprocess.run([sys.executable, "-W", "ignore", os.path.join(HERE, "household_runs.py"), "--share", r["id"], p["id"], str(v)],
                               capture_output=True, text=True, cwd=ROOT, timeout=900)
            if q.returncode:
                raise RuntimeError("household_runs.py --share: " + (q.stderr or q.stdout).strip()[-1000:])
            share = float(q.stdout.strip().splitlines()[-1])
            over.setdefault(r["id"], {})[p["id"]] = [[float(p["plan"]), 0.0], [float(v), share]]
            notes.append("%s at %s: run at that value (%+.1f%% of the rule's total), not the nearest stored point" % (
                p["plain"], format(float(v), ",.0f"), 100 * share))
    if not over:
        return sc, notes
    d2 = copy.deepcopy(data)
    for lv in d2["levers"]["levers"]:
        for p in lv["params"]:
            if p["id"] in over.get(lv["id"], {}):
                p["runs"] = over[lv["id"]][p["id"]]
    new = node(A, d2, "var rs=%s; console.log(JSON.stringify(rs.map(function(r){ return r.kind==='lever' && %s.indexOf(r.id)>=0 ? Core.makeLever(r.id, r.rule.values) : r; })));" % (
        json.dumps(recs), json.dumps(sorted(over))))
    return dict(sc, records=new), notes


def run_dir(out, n, doc_id):
    """Each run's folder under `out`: its place in the listing and the document id reduced to safe characters, so a store
    document id ("../../models/data/x", "/tmp/x") can never name a path outside `out` (the reviewer on #697)."""
    safe = re.sub(r"[^A-Za-z0-9_-]+", "_", str(doc_id))[:60].strip("_") or "doc"
    path = os.path.abspath(os.path.join(out, "%03d-%s" % (n, safe)))
    if os.path.commonpath([path, os.path.abspath(out)]) != os.path.abspath(out):
        raise SystemExit("full_run: a run folder %r would leave %s" % (path, out))
    return path


def run_one(A, data, sc, out, today):
    fr = dict(sc.get("full_run") or {})
    res = {"status": "done", "requested_at": fr.get("requested_at"), "key": fr.get("key"), "run_date": today,
           "inputs_sha256": data["meta"]["inputs_sha256"], "app_version": data["meta"]["app_version"],
           "inputs_match": sc.get("inputs_sha256", data["meta"]["inputs_sha256"]) == data["meta"]["inputs_sha256"]}
    try:
        sc, res["exact"] = exact_thresholds(A, data, sc)
        res["budget"] = budget(sc, out)
        res["household"] = household(A, data, sc, out)
        res["a2"] = res["household"]["a2"]
        res["a2_note"] = A2_NOTE
    except Exception as e:   # a failed run is written back as failed, with the reason, and the next check tries again
        res = dict(res, status="failed", error=str(e)[-1500:])
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("requests", help="the app's scenarios collection as the ArtifactData tool lists it (JSON)")
    ap.add_argument("--out", default=os.path.join(ROOT, "build", "full-run"), help="where to write updates.json and each run")
    ap.add_argument("--all", action="store_true", help="run every scenario in the file, flagged or not")
    a = ap.parse_args(argv)
    with open(a.requests, encoding="utf-8") as f:
        docs = documents(json.load(f))
    if os.path.relpath(os.path.abspath(a.out), ROOT).startswith(".."):
        raise SystemExit("--out must be inside the repository (run.py names repository files only); the default is build/full-run")
    want = [(i, d) for i, d in docs if a.all or (d.get("full_run") or {}).get("status") == "requested"]
    os.makedirs(a.out, exist_ok=True)
    updates = {}
    if want:
        A = _app()
        _, data = A.render()
        today = datetime.date.today().isoformat()
        for n, (i, d) in enumerate(want):
            r = run_one(A, data, d, run_dir(a.out, n, i), today)
            updates[i] = {"full_run": r}
            if r["status"] == "done":
                b, h = r["budget"], r["household"]
                print("%s (%s): FY2056 debt %.1f%% of GDP (%+.2f points against the booked plan); B3 %.1f%% (booked %.1f%%); "
                      "F2 %+d dollars (booked %+d)" % (i, d.get("name") or "untitled", b["debt_2056"], b["change_2056"],
                                                      h["b3"], h["b3_booked"], h["f2"], h["f2_booked"]))
            else:
                print("%s (%s): failed: %s" % (i, d.get("name") or "untitled", r["error"][:300]))
    with open(os.path.join(a.out, "updates.json"), "w", encoding="utf-8") as f:
        json.dump(updates, f, indent=1)
    print("%d of %d scenarios run; write each document's full_run field back from %s" % (
        len(want), len(docs), os.path.relpath(os.path.join(a.out, "updates.json"), ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
