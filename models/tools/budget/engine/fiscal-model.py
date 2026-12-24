#!/usr/bin/env python3
"""fiscal-model.py: the Project 2050 long-term fiscal model.

Three layers, each usable alone:
  1. Baseline (all of government): models/data/fiscal-baseline.csv (from fiscal-data.py):
     CBO history FY1962-2025, FY2026 actuals, CBO's Feb 2026 baseline to 2036 and its
     long-term projection to 2056, plus post-February adjustments (tariff ruling).
  2. Program (the agenda, as increments over that baseline): every ledger row from
     ledger.json, spread across years with the profiles in fiscal-profiles.py and calibrated
     so each row's FY2030-39 sum equals its ledger midpoint.
  3. Debt dynamics: interest on the program's own borrowing at CBO's projected rates, total
     debt held by the public, net interest, deficits, the fiscal gap, and the D4 tests.

Run after ledger-build.py. Writes fiscal-model.json and fiscal-paths.csv next to it.
All amounts are billions of nominal dollars by fiscal year unless a column says % of GDP.
"""
import csv, json, os, importlib.util, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
# Moved to models/tools/budget/engine/ (stage H step H4); the shared scenario reader stays in models/tools/, and
# run-all.sh copies it beside this file in build/.
TOOLS = os.path.normpath(os.path.join(HERE, "..", ".."))


def _shared(name):
    return os.path.join(HERE, name) if os.path.exists(os.path.join(HERE, name)) else os.path.join(TOOLS, name)

# The post-February adjustments (fiscal-data.py ADJUSTMENTS): an adjustment whose kind is an outlay category
# (ADJ-S1, ADJ-S2: the farm bill's SNAP cost-share delay) raises primary outlays; the rest (the tariff
# adjustments) lower receipts. Both are in the baseline's adj_deficit column.
spec = importlib.util.spec_from_file_location("fiscal_data_adj", os.path.join(HERE, "fiscal-data.py"))
FDA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FDA)


def adj_outlays():
    """{year: billions of higher outlays} from the one-time outlay adjustments."""
    out = {}
    for a in FDA.ADJUSTMENTS:
        if a["kind"].startswith("out_"):
            if "one_time" not in a:
                raise ValueError(a["id"] + ": an outlay adjustment must be one_time")
            for y, v in a["one_time"].items():
                out[y] = out.get(y, 0.0) - v
    return out


spec = importlib.util.spec_from_file_location("profiles", os.path.join(HERE, "fiscal-profiles.py"))
PR = importlib.util.module_from_spec(spec); spec.loader.exec_module(PR)

spec = importlib.util.spec_from_file_location("climate_integration", os.path.join(HERE, "climate-integration.py"))
CL = importlib.util.module_from_spec(spec); spec.loader.exec_module(CL)

Y0, Y1 = 2026, 2056          # model years
W0, W1 = 2030, 2039          # ledger window
CPI = {y: 2.26 if y <= 2036 else 2.3 for y in range(2026, 2057)}   # CBO Feb 2026 CPI-U path (rounded)

spec = importlib.util.spec_from_file_location("scenarios", _shared("scenarios.py"))
SF = importlib.util.module_from_spec(spec); spec.loader.exec_module(SF)
# The scenarios and their packages live in models/data/inputs/scenarios.json, shared with the incidence model (B6).
_SD = SF.load()
PBS = SF.package("PB+S", _SD)
DEC = SF.package("DEC", _SD)       # decided in Decision Brief 2 (Oct 20): TS12, HP1, HP3; no trims; REV-SC1 (C43) adopted Oct 21
TRIMS = SF.package("TRIMS", _SD)   # declined in Decision Brief 2; kept for reference
SCENARIOS = SF.fiscal(_SD)         # id, label, cut options included, extra settings
# The adopted capacity and AI trims (Recovery and Solvency adoption, Oct 26; recovery-adoption.json "spending"): explicit
# smaller authorizations for CAP-7S, CAP-7 and AI-4, each row's path scaled by its adopted amount over the amount the
# adoption trimmed from ($T). The budget model (recovery-budget/model.py, the line "Smaller capacity and AI
# authorizations") and this model's program scenarios read this one table (financing audit part D, item 4)
CAPACITY_TRIMS = (("CAP-7S", "cap_surge_tn", .6), ("CAP-7", "cap_sustained_tn", .49), ("AI-4", "ai_transition_tn", .2))


def capacity_kept():
    """{row id: the share of its ledger path the adopted trims keep}."""
    with open(data_path("inputs", "recovery-adoption.json"), encoding="utf-8") as f:
        sp = json.load(f)["spending"]
    return {k: sp[key] / amt for k, key, amt in CAPACITY_TRIMS}
# DEC-CAUT (scenarios.json) is the cautious-end reading of budget choice 2 (DEC-2026-11-08-04,
# ASM-CALIB-CAUTIOUS): the midpoints decide the tests; this reading is reported beside them. Each row
# keeps its own profile, scaled from its midpoint to its ledger end (cautious_ratio). Options, climate
# rows and the dynamic table stay at their central values: the ledger gives them no range.


def read_baseline(path):
    B = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            y = int(r["year"])
            B[y] = {k: (float(v) if v not in ("", None) and k != "source" else v) for k, v in r.items()}
    return B


def growth_index(B, key):
    if ">" in key:
        # "a>b": index a through FY2040, then index b (the estimation-bias audit's C3 and C4, re-estimates booked in
        # R07-R17 stage 2's batch 3): a row keeps its own category's path through FY2040, so the window and FY2040 do
        # not move, and grows with b after it, e.g. "rev_individual>gdp" for a flat-rate tax on a base that grows with
        # the economy, or "out_medicare_net>lower(out_medicare_net;gdp+1.0)" for the health line held to its own cap
        a, b = key.split(">", 1)
        ga, gb = growth_index(B, a), growth_index(B, b)
        return {y: ga[y] if y <= 2040 else ga[2040] * gb[y] / gb[2040] for y in ga}
    if key.startswith("lower(") and key.endswith(")"):
        # "lower(a;b)": each year grows by the lower of a's and b's growth that year, from FY2026 (a cap: GDP + 1
        # caps CBO's Medicare category only in the years Medicare grows faster; C4, R07-R17 stage 2 batch 3)
        a, b = key[6:-1].split(";")
        ga, gb = growth_index(B, a), growth_index(B, b)
        ys = sorted(ga)
        idx = {ys[0]: 1.0}
        for p, y in zip(ys, ys[1:]):
            idx[y] = idx[p] * min(ga[y] / ga[p], gb[y] / gb[p])
        return idx
    if key == "gdp":
        return {y: B[y]["gdp"] for y in B if y >= Y0}
    if key == "cpi":
        idx, v = {}, 100.0
        for y in range(Y0, Y1 + 1):
            if y > Y0: v *= 1 + CPI[y] / 100
            idx[y] = v
        return idx
    if key in ("special_ss",):
        return {y: B[y]["rev_payroll"] for y in B if y >= Y0}
    if key.startswith("gdp+"):
        # GDP plus a fixed number of points a year, compounded from FY2026 (C35's frozen estate exemption)
        x = float(key[4:])
        return {y: B[y]["gdp"] * (1 + x / 100) ** (y - Y0) for y in B if y >= Y0}
    return {y: B[y][key] for y in B if y >= Y0}


def after_path(B, out, after, prof):
    """Replace a path's post-2039 years with fixed amounts (billions, fiscal-after.csv); after the last
    of them the row grows with its growth index. The window is untouched, so it still sums to the ledger."""
    out = dict(out)
    ys = sorted(after)
    for y in ys:
        out[y] = float(after[y])
    g = growth_index(B, prof.get("grow", "gdp"))
    for y in range(ys[-1] + 1, Y1 + 1):
        out[y] = out[ys[-1]] * g[y] / g[ys[-1]]
    return out


def row_path(B, mid10, prof, rid=None):
    """Annual path (billions) whose FY2030-39 sum equals mid10 (trillions); a row in fiscal-after.csv
    takes those amounts after 2039 (after_path)."""
    out = _row_path(B, mid10, prof, rid)
    if rid in PR.AFTER:
        out = after_path(B, out, PR.AFTER[rid], prof)
    return out


def _row_path(B, mid10, prof, rid=None):
    if rid in PR.COMPONENTS:
        components=PR.COMPONENTS[rid]
        if abs(sum(amount for _,amount,_ in components)-mid10)>1e-9:
            raise ValueError("Fiscal component totals differ from ledger: "+rid)
        paths=[row_path(B,amount,p,p.get("years")) for _,amount,p in components]
        return {y:sum(path[y] for path in paths) for y in range(Y0,Y1+1)}
    if rid in PR.YEARS:
        vals = PR.YEARS[rid]; s = sum(vals)
        out = {y: 0.0 for y in range(Y0, Y1 + 1)}
        for i, y in enumerate(range(W0, W1 + 1)): out[y] = vals[i] * (mid10 * 1000 / s if s else 0)
        g = growth_index(B, prof.get("grow", "gdp"))
        for y in range(W1 + 1, Y1 + 1): out[y] = out[W1] * prof.get("perm", 1.0) * g[y] / g[W1]
        return out
    start, ramp = prof.get("start", W0), prof.get("ramp", 1)
    end, perm, fade = prof.get("end"), prof.get("perm", 1.0), prof.get("fade", 0.0)
    g = growth_index(B, prof.get("grow", "gdp"))
    raw = {}
    for y in range(Y0, Y1 + 1):
        ph = 0.0 if y < start else min(1.0, (y - start + 1) / ramp)
        if end and y > end: ph = 0.0
        raw[y] = ph * g[y] / g[W0]
    s = sum(raw[y] for y in range(W0, W1 + 1))
    scale = (mid10 * 1000 / s) if s else 0.0
    out = {}
    for y in range(Y0, Y1 + 1):
        if y < W0:
            out[y] = 0.0
        elif y <= W1:
            out[y] = raw[y] * scale
        else:
            if prof.get("grow") == "special_ss":
                gg = growth_index(B, "gdp")
                out[y] = out[W1] * gg[y] / gg[W1] * (1 - 0.015) ** (y - W1)
            else:
                # A ramp still running in 2039 keeps rising, and an end year after 2039 closes
                # a tail; every row fully phased in by 2040 with no such end gets ph = 1.0 exactly.
                ph = 0.0 if y < start else min(1.0, (y - start + 1) / ramp)
                if end and end > W1 and y > end: ph = 0.0
                out[y] = perm * scale * ph * (g[y] / g[W0]) * (1 - fade) ** (y - W1)
    return out


def marginal_rate(B, y, shift=0.0):
    """Rate on the program's incremental debt: the higher of CBO's average rate on debt and a
    40/60 bill/10-year-note blend through 2036 (new borrowing is at market rates), then the
    long-term baseline's implied average rate."""
    r = B[y]
    if y <= 2036:
        blend = 0.4 * r["bill3m"] + 0.6 * r["note10"]
        base = max(r["cbo_avg_rate"], blend)
    else:
        base = r["implied_rate"]
    return (base + (shift if y >= W0 else 0.0)) / 100


def debt_roll(B, primary, shift=0.0, start_balance=0.0, start_year=Y0):
    """Accumulate an increment to debt with interest (half a year of interest on the current
    year's flow). Returns (interest, balance) dicts."""
    D, I, prev = {}, {}, start_balance
    for y in range(start_year, Y1 + 1):
        r = marginal_rate(B, y, shift)
        I[y] = r * prev + r * primary.get(y, 0.0) / 2
        prev = prev + primary.get(y, 0.0) + I[y]
        D[y] = prev
    return I, D


def read_fy2029(path=None):
    """FY2029 amounts (budget choice 3, DEC-2026-11-08-05; ASM-FY2029-LINE): {id: row}. A priced
    row adds fy2029_bn to the program's FY2029 deficit; shift_from_2030 takes the same amount out
    of FY2030, so the row's lifetime is unchanged. Unpriced rows carry no number (unpriced, not
    zero) and are listed in the output."""
    out = {}
    with open(path or data_path("inputs", "fiscal-fy2029.csv")) as f:
        for r in csv.DictReader(f):
            if r["status"] not in ("priced", "unpriced") or r["treatment"] not in ("added", "shift_from_2030"):
                raise ValueError("fiscal-fy2029.csv: bad status or treatment for " + r["id"])
            if (r["status"] == "priced") != bool(r["fy2029_bn"].strip()):
                raise ValueError("fiscal-fy2029.csv: a priced row needs an amount and an unpriced row none: " + r["id"])
            r["fy2029_bn"] = float(r["fy2029_bn"]) if r["fy2029_bn"].strip() else None
            out[r["id"]] = r
    return out


def fy2029_line(F29):
    """{year: billions} added to the program's deficit by the priced FY2029 rows."""
    d = {}
    for r in F29.values():
        if r["status"] != "priced":
            continue
        d[2029] = d.get(2029, 0.0) + r["fy2029_bn"]
        if r["treatment"] == "shift_from_2030":
            d[2030] = d.get(2030, 0.0) - r["fy2029_bn"]
    return d


def cautious_ratio(mid, end):
    """The factor that takes a row's midpoint path to its cautious end, on the same profile."""
    return end / mid if mid else 1.0


def build(ledger_path, baseline_path):
    L = json.load(open(ledger_path))
    B = read_baseline(baseline_path)
    bills = {b["id"]: b for b in L["bills"]}
    rev = {r["id"]: r for r in L["revenue"]}
    cuts = {c["id"]: c for c in L["cuts"]}
    checks = []

    # ---- program rows ----
    rows = []  # each: id, label, group, cat, gf path, unified path
    for bid, b in bills.items():
        prof = PR.BILLS.get(bid)
        if prof is None:
            checks.append(f"MISSING PROFILE for bill {bid}; defaulted to ramp 1, GDP growth")
            prof = dict(cat="out_other_mandatory", ramp=1, grow="gdp")
        gf = b["gf_mid"]
        uni = b["net_mid"] if bid == "SS-1" else (0.0 if prof.get("unified_zero") else gf)
        gp, up = row_path(B, gf, prof, bid), row_path(B, uni, prof, bid)
        if gf:
            k = cautious_ratio(gf, b["gf_hi"])
            gc = {y: v * k for y, v in gp.items()}
            uc = {y: v * k for y, v in up.items()}
        else:   # a $0 midpoint with a cost at the high end: spread that end on the row's own profile
            gc = row_path(B, b["gf_hi"], prof, bid)
            uc = {y: 0.0 for y in gc} if prof.get("unified_zero") else gc
        # SS-1 is booked net in the unified budget: its trust-fund side has no ledger range
        rows.append(dict(id=bid, label=b["bill"], group="spending", cat=prof["cat"], gf=gp, uni=up,
                         gf_c=gc, uni_c=up if bid == "SS-1" else uc, basis=prof.get("basis", "")))
    for rid, r in rev.items():
        if r["in_base"] != "Yes" or r["channel"] != "General fund":
            continue
        prof = PR.REVENUE.get(rid)
        if prof is None:
            checks.append(f"MISSING PROFILE for base revenue {rid}"); prof = dict(cat="rev_individual", ramp=1, grow="rev_individual")
        p = row_path(B, -r["mid"], prof, rid)
        pc = {y: v * cautious_ratio(r["mid"], r["lo"]) for y, v in p.items()}
        rows.append(dict(id=rid, label=r["option"], group="base revenue", cat=prof["cat"], gf=p, uni=p, gf_c=pc, uni_c=pc, basis=prof.get("basis", "")))
    CL.apply(rows, B, row_path, PR.BILLS)
    opt_rows = {}
    for cid, c in cuts.items():
        prof = PR.CUTS.get(cid)
        if prof is None:
            checks.append(f"MISSING PROFILE for option {cid}"); continue
        if prof["kind"] == "borrow":
            continue
        p = row_path(B, -c["saves_tn"], prof, cid)
        opt_rows[cid] = dict(id=cid, label=c["change"], group=prof["kind"], cat=prof["cat"], gf=p, uni=p, basis=prof.get("basis", ""))
    # borrowing the D4-B envelope already holds (accepted borrow lines: C21, C30-C32, C37, C42)
    borrow_used = sum(c["saves_tn"] for c in L["cuts"] if c["kind"].startswith("Borrow (accepted"))
    # dynamic sensitivity (not in any ledger total)
    dyn_mid = -sum(d["mid"] for d in L["dynamic"])       # + raises the deficit
    dyn = row_path(B, dyn_mid, dict(cat="rev_individual", start=W0, ramp=10, grow="gdp"))
    # the adopted capacity and AI trims (CAPACITY_TRIMS), in every program scenario, as the gap model books them; at
    # the cautious end the trimmed amount is still the adopted one, so the trim takes the row's high end down to it
    kept = capacity_kept()
    byid = {r["id"]: r for r in rows}
    trim = {y: -sum(byid[k]["gf"][y] * (1 - f) for k, f in kept.items()) for y in range(Y0, Y1 + 1)}
    trim_c = {y: -sum(byid[k]["gf_c"][y] - byid[k]["gf"][y] * f for k, f in kept.items()) for y in range(Y0, Y1 + 1)}

    # calibration check against the ledger
    s = lambda p: sum(p[y] for y in range(W0, W1 + 1)) / 1000
    gf_claims = sum(s(r["gf"]) for r in rows if r["group"] == "spending")
    base_rev = -sum(s(r["gf"]) for r in rows if r["group"] == "base revenue")
    later = sum(b["gf_mid"] for b in L["bills"] if b["rail"] in ("LATER", "T2"))
    checks.append(f"Calibration: program claims {gf_claims:.3f}T = ledger {L['summary']['gf_claims']['mid']}T + {later:.3f}T of later-Congress rows the ledger leaves out of first-Congress claims (MOV-31, DEM-3), which the long-term model includes; base revenue {base_rev:.3f}T before headline rounding (ledger {L['summary']['base_revenue']['mid']}T)")

    # ---- baseline (adjusted) ----
    cbo_debt_2026 = 32095.165  # CBO Feb 2026 end-FY2026 projection
    adj_primary = {y: B[y]["adj_deficit"] for y in range(Y0, Y1 + 1)}
    ADJ_OUT = adj_outlays()
    E_I, E_D = debt_roll(B, adj_primary, 0.0, start_balance=B[2026]["debt_public"] - cbo_debt_2026, start_year=2027)

    core_debt = lambda y: B[y]["debt_public"] + (E_D.get(y, B[2026]["debt_public"] - cbo_debt_2026) if y >= 2026 else 0.0)
    def baseline(shift=0.0):
        """Adjusted current-law path. A rate shift (points, from 2030) phases in as the debt outstanding
        in 2029 rolls over (rate_shift_interest, ASM-RATE-ROLLOVER); the extra interest compounds."""
        out, sD = {}, 0.0
        shifted = rate_shift_interest(B, core_debt, shift, W0, read_rollover()) if shift else {}
        for y in range(Y0, Y1 + 1):
            b = B[y]
            if y == Y0:
                out[y] = dict(gdp=b["gdp"], rev=b["rev_total"], prim_out=b["out_primary"], interest=b["out_net_interest"], debt=b["debt_public"])
                continue
            sI = shifted.get(y, 0.0)
            sD = sD + sI
            out[y] = dict(gdp=b["gdp"], rev=b["rev_total"] - (adj_primary[y] - ADJ_OUT.get(y, 0.0)),
                          prim_out=b["out_primary"] + ADJ_OUT.get(y, 0.0),
                          interest=b["out_net_interest"] + E_I.get(y, 0.0) + sI,
                          debt=b["debt_public"] + E_D.get(y, 0.0) + sD)
        for y in out:
            o = out[y]; o["deficit"] = o["prim_out"] + o["interest"] - o["rev"]; o["primary_deficit"] = o["prim_out"] - o["rev"]
        return out

    # ---- the FY2029 line (disclosure: scenario DEC+FY29) ----
    F29 = read_fy2029()
    unknown = sorted(set(F29) - set(bills) - set(rev))
    if unknown:
        raise ValueError("fiscal-fy2029.csv: rows not in the ledger: %s" % unknown)
    line29 = fy2029_line(F29)

    # ---- scenarios ----
    results = {}
    for sid, label, opts, cfg in SCENARIOS:
        shift = cfg.get("rate_shift", 0.0)
        base = apply_growth(B, baseline(shift), cfg.get("growth"))
        res = dict(id=sid, label=label, options=opts, years={})
        if opts is None:
            prog_uni = {y: 0.0 for y in range(Y0, Y1 + 1)}; prog_gf = dict(prog_uni)
        else:
            use = rows + [opt_rows[o] for o in opts if o in opt_rows]
            ku, kg = ("uni_c", "gf_c") if cfg.get("cautious") else ("uni", "gf")
            prog_uni = {y: sum(r.get(ku, r["uni"])[y] for r in use) for y in range(Y0, Y1 + 1)}
            prog_gf = {y: sum(r.get(kg, r["gf"])[y] for r in use) for y in range(Y0, Y1 + 1)}
            tr = trim_c if cfg.get("cautious") else trim
            for y in prog_uni: prog_uni[y] += tr[y]; prog_gf[y] += tr[y]
            if cfg.get("dynamic"):
                for y in prog_uni: prog_uni[y] += dyn[y]; prog_gf[y] += dyn[y]
            if cfg.get("fy2029"):
                for y, v in line29.items(): prog_uni[y] += v; prog_gf[y] += v
            if cfg.get("envelope"):
                env = {y: cfg["envelope"] / 100 * (1.0 if y <= 2034 else max(0.0, (2040 - y) / 6)) * B[y]["gdp"] for y in range(W0, 2041)}
                scale = 1.0
                if cfg.get("net_of_borrow"):  # fill only the room the ledger's borrowing lines leave
                    tot = sum(env[y] for y in range(W0, W1 + 1)) / 1000
                    scale = max(0.0, (tot - borrow_used) / tot)
                for y, v in env.items():
                    prog_uni[y] += v * scale; prog_gf[y] += v * scale
        PI, PD = debt_roll(B, prog_uni, shift)
        GI, GD = debt_roll(B, prog_gf, shift)
        for y in range(Y0, Y1 + 1):
            b = base[y]; g = b["gdp"]
            tot_def = b["deficit"] + prog_uni[y] + PI[y]
            tot_debt = b["debt"] + PD[y]
            res["years"][y] = dict(
                gdp=g, base_deficit=b["deficit"], base_debt=b["debt"], base_interest=b["interest"],
                prog_primary=prog_uni[y], prog_interest=PI[y], prog_debt=PD[y],
                gf_primary=prog_gf[y], gf_interest=GI[y], gf_debt=GD[y],
                deficit=tot_def, debt=tot_debt, interest=b["interest"] + PI[y],
                rev=b["rev"], out=b["prim_out"] + b["interest"] + prog_uni[y] + PI[y],
                deficit_pct=100 * tot_def / g, debt_pct=100 * tot_debt / g,
                interest_pct=100 * (b["interest"] + PI[y]) / g,
                base_debt_pct=100 * b["debt"] / g, prog_debt_pct=100 * PD[y] / g,
                gf_debt_pct=100 * GD[y] / g, prog_primary_pct=100 * prog_uni[y] / g,
                gf_primary_pct=100 * prog_gf[y] / g)
        results[sid] = res

    # ---- fiscal gap: constant primary improvement from 2030 that brings 2056 debt/GDP to a target ----
    def fiscal_gap(res, target_pct, shift=0.0):
        unit = {y: 0.01 * res["years"][y]["gdp"] for y in range(W0, Y1 + 1)}
        _, UD = debt_roll(B, unit, shift)
        eff = UD[Y1]
        need = res["years"][Y1]["debt"] - target_pct / 100 * res["years"][Y1]["gdp"]
        return need / eff
    for sid, label, opts, cfg in SCENARIOS:
        r = results[sid]; sh = cfg.get("rate_shift", 0.0)
        r["fiscal_gap_hold_2029"] = fiscal_gap(r, r["years"][2029]["debt_pct"], sh)
        r["fiscal_gap_100"] = fiscal_gap(r, 100.0, sh)

    # ---- D4 tests (D4-B as decided in Decision Brief 2, Oct 20) ----
    env10 = sum(0.005 * (1.0 if y <= 2034 else max(0.0, (2040 - y) / 6)) * B[y]["gdp"] for y in range(W0, W1 + 1)) / 1000
    def tests(r):
        Yd = r["years"]
        win = lambda k: sum(Yd[y][k] for y in range(W0, W1 + 1))
        t = CL.disclosure()
        t["gf_10yr_primary"] = win("gf_primary") / 1000
        t["unified_10yr_primary"] = win("prog_primary") / 1000
        t["unified_10yr_with_interest"] = (win("prog_primary") + win("prog_interest")) / 1000
        # 1. permanent programs paid for at maturity: GF balance in FY2040 and every later year at or below zero
        t["gf_2039_pct"] = Yd[2039]["gf_primary_pct"]; t["gf_2040_pct"] = Yd[2040]["gf_primary_pct"]
        t["gf_2045_pct"] = Yd[2045]["gf_primary_pct"]
        t["gf_worst_2040_56_pct"] = max(Yd[y]["gf_primary_pct"] for y in range(2040, Y1 + 1))
        t["maturity_pass"] = t["gf_worst_2040_56_pct"] <= 1e-9
        # 2. investment envelope: 0.5% of GDP to 2034, tapering to zero by 2040; holds the accepted borrowing lines
        t["envelope_10yr"] = env10; t["envelope_used"] = borrow_used; t["envelope_room"] = env10 - borrow_used
        # 3. guardrails against the real (CBO, adjusted) baseline
        t["below_baseline_every_year"] = all(Yd[y]["prog_debt"] <= 1e-9 for y in range(W0, Y1 + 1))
        t["margin_pts"] = {y: Yd[y]["base_debt_pct"] - Yd[y]["debt_pct"] for y in (2035, 2045, 2056)}
        t["margin_widening"] = t["margin_pts"][2045] > t["margin_pts"][2035] and t["margin_pts"][2056] > t["margin_pts"][2045]
        t["interest_pct"] = {y: Yd[y]["interest_pct"] for y in (2035, 2045, 2056)}
        t["base_interest_pct"] = {y: 100 * Yd[y]["base_interest"] / Yd[y]["gdp"] for y in (2035, 2045, 2056)}
        t["interest_below_baseline"] = all(t["interest_pct"][y] <= t["base_interest_pct"][y] + 1e-9 for y in (2035, 2045, 2056))
        # information only (not guardrails under the decided rule)
        t["prog_debt_pct"] = {y: Yd[y]["prog_debt_pct"] for y in (2034, 2039, 2045, 2050, 2056)}
        t["gf_debt_pct"] = {y: Yd[y]["gf_debt_pct"] for y in (2034, 2039, 2045, 2050, 2056)}
        pk2 = max(range(W0, Y1 + 1), key=lambda y: Yd[y]["debt_pct"])
        t["total_debt_peak_year"] = pk2
        return t
    for r in results.values():
        if r["options"] is not None: r["tests"] = tests(r)

    # ---- composition (all of government, % of GDP) for the planning picture ----
    def comp(sid, y):
        use = rows + ([opt_rows[o] for o in results[sid]["options"] if o in opt_rows] if results[sid]["options"] else [])
        cats = ["rev_individual", "rev_payroll", "rev_corporate", "rev_customs", "rev_other",
                "out_social_security", "out_medicare_net", "out_health_other", "out_other_mandatory",
                "out_disc_defense", "out_disc_nondefense"]
        g = B[y]["gdp"]; c = {}
        for k in cats:
            base_v = B[y][k]
            add = sum(r["uni"][y] for r in use if r["cat"] == k) if results[sid]["options"] is not None else 0.0
            # revenue rows carry negative signs (deficit convention): flip for revenue categories
            v = base_v - add if k.startswith("rev_") else base_v + add
            c[k] = 100 * v / g
        return c
    composition = {sid: {y: comp(sid, y) for y in (2026, 2034, 2039, 2045, 2056)} for sid in ("BASE", "DEC")}

    fy2029 = dict(line=line29, priced={i: r["fy2029_bn"] for i, r in F29.items() if r["status"] == "priced"},
                  unpriced=sorted(i for i, r in F29.items() if r["status"] == "unpriced"))
    return dict(results=results, rows=rows, opt_rows=opt_rows, dyn=dyn, trim=trim, checks=checks, composition=composition, B=B,
                ledger_summary=L["summary"], fy2029=fy2029)


def data_path(*parts):
    """A file in models/data, from models/tools/budget/engine or from the build/ copy run-all.sh makes."""
    for base in (os.path.join(HERE, "..", "data"), os.path.join(HERE, "..", "models", "data"), os.path.join(HERE, "..", "..", "..", "data")):
        p = os.path.join(base, *parts)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(os.path.join("models", "data", *parts))


def read_rollover(path=None):
    """Share of the marketable debt outstanding when a rate shock starts that is still at its old rate,
    averaged over each year of the shock: {1: first year, 2: second year, ...}. From Treasury's maturity
    structure at the end of FY2026 (models/data/budget/treasury-maturity.csv, ASM-RATE-ROLLOVER), read
    quarter by quarter, straight lines between quarter-ends; floating-rate notes reprice at once."""
    with open(path or data_path("budget", "treasury-maturity.csv")) as f:
        S = [float(r["share_unrepriced"]) for r in csv.DictReader(f)]
    return {k: sum((S[q] + S[q + 1]) / 2 for q in range(4 * (k - 1), 4 * k)) / 4 for k in range(1, (len(S) - 1) // 4 + 1)}


def rate_shift_interest(B, core_debt, shift, start, rollover):
    """Added net interest on the baseline's own debt when every rate is `shift` points higher from
    fiscal year `start` (ASM-RATE-SHIFT, ASM-RATE-ROLLOVER). As in CBO's rules of thumb (publication
    62257), the higher rate reaches the debt outstanding when the shock starts only as that debt
    matures and is refinanced; debt borrowed after it starts pays the higher rate in full. core_debt(y)
    is the baseline's debt at the end of year y. The added interest is itself borrowed, at the
    program's rate plus the shift (ASM-RATE-MARGINAL). Returns {year: added interest}, start to Y1."""
    out, sD, s_ = {}, 0.0, shift / 100
    D0 = core_debt(start - 1)
    for y in range(start, Y1 + 1):
        repriced = max(0.0, core_debt(y - 1) - D0 * rollover.get(y - start + 1, 0.0))
        sI = s_ * repriced + (marginal_rate(B, y) + s_) * sD
        sD += sI
        out[y] = sI
    return out


GROWTH_GDP_2036 = {"productivity": -1.3, "labor_force": -0.8}   # % gap in GDP in 2036, 62257 Table 1


def growth_shares(B, path=None):
    """CBO's rules of thumb for slower growth (publication 62257, April 2026, Table 2: productivity or
    labor force growth 0.1 point slower each year from FY2026), as shares of CBO's February 2026 GDP by
    year of the shock: {factor: {k: dict(rev, man, rate, gap)}}, k = 1 for the first year. rev is the
    change in revenue, man in mandatory outlays, rate the change in net interest from lower interest
    rates on baseline debt; gap is the GDP level gap, growing in a straight line to Table 1's 2036
    figure (ASM-GROWTH-LINK)."""
    out = {}
    with open(path or data_path("budget", "cbo-rules-of-thumb.csv")) as f:
        for r in csv.DictReader(f):
            y = int(r["year"]); k = y - 2025; g = B[y]["gdp"]
            out.setdefault(r["scenario"], {})[k] = dict(
                rev=float(r["revenues"]) / g, man=float(r["mandatory"]) / g, rate=float(r["net_interest_rates"]) / g,
                gap=GROWTH_GDP_2036[r["scenario"]] / 100 * k / 11)
    return out


def growth_path(B, factor, shift, start, shares=None):
    """The budget effects of growth `shift` points a year different from CBO's (negative = slower) in
    productivity or the labor force, from fiscal year `start` (ASM-GROWTH-LINK). CBO's 0.1-point effects,
    as shares of GDP by year of the shock, are scaled in proportion to the shift (CBO: roughly symmetrical
    and scalable within half a point) and applied to the baseline's GDP. After CBO's eleventh year they
    continue on the straight line through its seventh and eleventh years. The added deficits are
    borrowed at the program's rate (ASM-RATE-MARGINAL, ASM-RATE-HALFYEAR). Returns {year: dict(rev, man,
    rate, debt_service, deficit, debt, gap)} from start to Y1, in billions (gap as a fraction of GDP);
    deficit is the increase in the deficit."""
    sh = (shares or growth_shares(B))[factor]
    scale = shift / -0.1
    def at(k, key):
        if k in sh:
            return sh[k][key]
        return sh[11][key] + (sh[11][key] - sh[7][key]) / 4 * (k - 11)
    out, D = {}, 0.0
    for y in range(start, Y1 + 1):
        k, G, r = y - start + 1, B[y]["gdp"], marginal_rate(B, y)
        rev, man, rate = (scale * at(k, key) * G for key in ("rev", "man", "rate"))
        flow = -rev + man + rate
        ds = r * D + r * flow / 2
        D += flow + ds
        out[y] = dict(rev=rev, man=man, rate=rate, debt_service=ds, deficit=flow + ds, debt=D, gap=scale * at(k, "gap"))
    return out


def apply_growth(B, base, cfg):
    """A baseline path with a growth change (cfg = dict(factor, shift, start)) applied; unchanged when
    cfg is None. GDP, revenue, mandatory spending, interest and debt all move; the program's rows do not
    (they stay as calibrated in dollars, ASM-GROWTH-LINK)."""
    if not cfg:
        return base
    gp = growth_path(B, cfg["factor"], cfg["shift"], cfg.get("start", W0))
    out = {}
    for y, o in base.items():
        o = dict(o)
        if y in gp:
            e = gp[y]
            o["gdp"] *= 1 + e["gap"]; o["rev"] += e["rev"]; o["prim_out"] += e["man"]
            o["interest"] += e["rate"] + e["debt_service"]; o["debt"] += e["debt"]
            o["deficit"] = o["prim_out"] + o["interest"] - o["rev"]; o["primary_deficit"] = o["prim_out"] - o["rev"]
        out[y] = o
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", default="ledger.json")
    ap.add_argument("--baseline", default=os.path.join(HERE, "..", "..", "..", "data", "fiscal-baseline.csv"))
    ap.add_argument("--out-dir", default=HERE, help="where fiscal-model.json and fiscal-paths.csv go (default: beside this file)")
    a = ap.parse_args()
    M = build(a.ledger, a.baseline)
    out = {k: v for k, v in M.items() if k not in ("B",)}
    for r in out["rows"] + list(out["opt_rows"].values()):
        r["gf"] = {y: round(v, 3) for y, v in r["gf"].items()}; r["uni"] = {y: round(v, 3) for y, v in r["uni"].items()}
        r.pop("gf_c", None); r.pop("uni_c", None)   # cautious-end paths: their totals are in scenario DEC-CAUT
    json.dump(out, open(os.path.join(a.out_dir, "fiscal-model.json"), "w"), indent=1, default=float)
    with open(os.path.join(a.out_dir, "fiscal-paths.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        cols = ["gdp", "base_deficit", "base_debt", "prog_primary", "prog_interest", "prog_debt", "gf_primary", "gf_debt",
                "deficit", "debt", "interest", "deficit_pct", "debt_pct", "interest_pct", "base_debt_pct", "prog_debt_pct", "gf_debt_pct"]
        w.writerow(["scenario", "year"] + cols)
        for sid, r in M["results"].items():
            for y, v in r["years"].items():
                w.writerow([sid, y] + [round(v[c], 3) for c in cols])
    for c in M["checks"]: print(c)
    for sid, r in M["results"].items():
        Yd = r["years"]
        print(f"{sid:8s} debt% 2029 {Yd[2029]['debt_pct']:.1f} 2034 {Yd[2034]['debt_pct']:.1f} 2039 {Yd[2039]['debt_pct']:.1f} 2045 {Yd[2045]['debt_pct']:.1f} 2056 {Yd[2056]['debt_pct']:.1f} | prog debt% 2039 {Yd[2039]['prog_debt_pct']:.2f} 2056 {Yd[2056]['prog_debt_pct']:.2f} | gap(hold) {r['fiscal_gap_hold_2029']:.2f}")


if __name__ == "__main__":
    main()
