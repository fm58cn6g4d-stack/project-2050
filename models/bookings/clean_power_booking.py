#!/usr/bin/env python3
"""clean_power_booking.py: the clean power dossier's booking in the adopted inputs, derived from the dossier's path.

Role: the one place the clean power rows, year-by-year shapes and ten-year amounts are computed (clean power's
L3 close-out; dossiers/clean-power/6-cost.md part 6; review-m4.md, "What the booking (tier 3) must use"). Status:
current. It reads the dossier's fiscal-year path (dossiers/clean-power/tools/clean_power_path.py, on the climate
rows as booked before this booking, frozen in booked-before.csv) and the energy model's results.json for the clean
standard's payments, and returns the numbers that models/data/inputs/ (ledger-bills.csv, ledger-revenue.csv,
fiscal-years.csv, fiscal-after.csv, fiscal-profiles.csv, climate-adoption.json) hold. test_fiscal_clean_power.py
checks that the inputs equal them, so a change to the dossier's path shows up as a failing test, not a silent drift.

    python3 models/tools/clean_power_booking.py           # the rows and the totals
    python3 models/tools/clean_power_booking.py --json    # the same as JSON

What is booked (central path, $ billion by federal fiscal year; a cost positive):
- Memo 1 B (DEC-2026-11-13-06): REV-C1 (C1) on power plants and large industry only, each year's booked receipts
  times the covered share; CX, JCT's 24.4% offset, falls with it; CLI-2, the dividend, stays 80% of C1. CLI-5's
  add-ons lose 20% of the receipts no longer charged as financing through FY2039: CLI-5 takes a year shape (its
  booked base path plus that loss) and keeps its booked FY2040, since the add-ons end with the window.
- Memo 4 B: CLI-10, the second grid tranche and the builder of last resort at subsidy cost, time-limited capital (D4-B).
- Memo 5 B: CLI-5H, the bill credit, inside CLI-5's energy line through FY2039 and permanent from FY2040.
- Memo 7 B: CLI-11, the transition guarantee, on the energy model's closure timing (memo 11: coal plants close plant by plant, not all by 2035).
- DEC-2026-11-13-13 (option A): from FY2040 the 20% transition share is general-fund revenue (C1T); its waterfall's
  draws are CLI-5H and CLI-11, booked on the general fund.
- Memo 8 D (DEC-2026-11-14-01): CLI-4R, the retrofit credit, on the energy model's case retro1_rcredit (high end
  retro_hi_rcredit, the ledger's high), nominal fiscal years as for the standard's payments.
- The clean standard's capped payments (CLI-3A.02; DEC-2026-11-14-02, amending memo 9 B): Treasury's receipts (C3A)
  and JCT's 24.4% offset on them (CXA), since the payment is a new fee (DEC-2026-11-12-08, part 4). All of the
  payments are general-fund receipts: CLI-3A pays out nothing (no bill top-up, no grid account), and grid build-out
  is CLI-10's, from the general fund.
"""
import csv
import importlib.util
import json
import os
import sys

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))   # models/tools: this file moved to models/bookings/ in stage H step H4
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
W = list(range(2030, 2040))
FY = list(range(2030, 2041))
OFFSET = 0.244            # excise-offset.csv (DEC-2026-11-12-08)
C1_BOOKED = (1.65, 1.9, 2.1)
CLI2_BOOKED = (1.3438334774729577, 1.5311296000407166, 1.6184)   # cost lo/mid/hi before: 80% of C1 plus O5's increment
CLI5_LEGACY_GF = 0.168     # climate-adoption.json legacy_gf_tn before this booking
ACP_PERMIT_WINDOW = None   # read from results.json (the decided set with the permitting package): the low end
GRID2_RANGE = (0.0, 0.08)  # 6-cost.md part 5
GUARANTEE_RANGE = (0.006, 0.040)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def path_module():
    tools = os.path.join(ROOT, "dossiers", "clean-power", "tools")
    if tools not in sys.path:
        sys.path.insert(0, tools)
    return _load("clean_power_path", os.path.join(tools, "clean_power_path.py"))


def fiscal():
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    return _load("cpb_fiscal", os.path.join(HERE, "fiscal-model.py"))


def climate_delta():
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    return _load("cpb_climate", os.path.join(HERE, "climate-integration.py"))


def r(x, n=4):
    return round(x + 0.0, n)


def window(d):
    return [round(d.get(y, 0.0) + 0.0, 2) for y in W]


def perm_for(F, B, v2039, v2040, grow):
    """The perm that makes a years row's FY2040 equal v2040 (row_path: FY2039 x perm x growth)."""
    if abs(v2039) < 1e-12:
        return 0.0
    g = F.growth_index(B, grow)
    return v2040 / (v2039 * g[2040] / g[2039])


def ledger_row(path, rid):
    with open(path) as f:
        for row in csv.reader(f):
            if row and row[0] == rid:
                return row
    raise KeyError(rid)


def energy_acp():
    res = json.load(open(os.path.join(ROOT, "models", "tools", "energy", "results.json")))
    p = res["provisions"]["CLI-3A.02"]["by_year"]
    # The range is how fast plants are built (BAAJA is in every case): fast building leaves suppliers short of nothing
    fast, slow = (res["scenarios"][k]["window_2030_39"]["acp"] for k in ("decided_fast", "decided_slow"))
    return {y: abs(float(p[str(y)])) for y in range(FY[0], 2051)}, fast, slow


def energy_retrofit():
    """Memo 8 D (DEC-2026-11-14-01): the retrofit credit's path, nominal $ billion by fiscal year (a cost positive).
    results.json's CLI-4R.01 (case retro1_rcredit, the central case) and CLI-4R.01-hi (retro_hi_rcredit, the high end)
    are the engine's 45Q on retrofits in 2025 dollars times the carbon parameters' inflation, calendar year y booked
    as fiscal year y: the convention energy_acp() already uses for CLI-3A.02."""
    p = json.load(open(os.path.join(ROOT, "models", "tools", "energy", "results.json")))["provisions"]
    return ({y: float(p["CLI-4R.01"]["by_year"][str(y)]) for y in FY},
            {y: float(p["CLI-4R.01-hi"]["by_year"][str(y)]) for y in FY})


def booking():
    P = path_module().compute()
    # DEC-2026-12-02-05 (A3; Espen, December 2: "go with 2 and 3 together for A3/F2"): the carbon fee starts January
    # 2031, with D7's prices from 2031 unchanged. FY2030 has no REV-C1 receipts, so CX loses its offset on them; CLI-2
    # (80% of C1) and the transition share's financing of CLI-5 (20%) follow C1 below.
    a3 = P["c1"][2030]
    P["c1"][2030] = 0.0
    P["cx"][2030] -= OFFSET * a3
    F = fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    D = climate_delta()
    rows, years, after, perms, ledger, revenue = P["rows"], {}, {}, {}, {}, {}
    inputs = os.path.join(ROOT, "models", "data", "inputs")
    rv = {k: tuple(float(x) for x in ledger_row(os.path.join(inputs, "ledger-revenue.csv"), k)[3:6])
          for k in ("C2", "C3")}

    # Memo 1 B: C1, CX and CLI-2
    k = sum(P["c1"][y] for y in W) / 1000 / C1_BOOKED[1]
    c1 = tuple(r(x * k) for x in C1_BOOKED)
    revenue["C1"] = c1
    cx = {y: rows["CX"][y] + P["cx"][y] for y in FY}            # a cost (the offset), $B
    years["CX"] = [-v for v in window(cx)]                       # the row's own sign: revenue lost
    perms["CX"] = perm_for(F, B, cx[2039], cx[2040], "gdp")
    # The ledger keeps JCT's rate times the three fees at each end, to $1 billion (test_fiscal_counting.py); the
    # path's shape carries the year-by-year detail (it sums to within $0.1 billion of the rounded midpoint)
    fees = lambda i: c1[i] + rv["C2"][i] + rv["C3"][i]  # noqa: E731
    revenue["CX"] = tuple(round(-OFFSET * fees(i), 3) for i in (2, 1, 0))   # lo: the most revenue lost
    ledger["CLI-2"] = tuple(r(0.8 * c + (b - 0.8 * c0)) for c, b, c0 in zip(c1, CLI2_BOOKED, C1_BOOKED))

    # CLI-5: its booked base path plus the lost transition share, ending with the window
    # ledger-build.py rounds CLI-5's own financing to three decimals (_c5), so the loss the ledger books is the
    # rounded difference; the path's year shape takes that rounding (about $0.2 billion over the ten years)
    delta = {y: D.delta_rows(y)["CLI-5"] for y in FY}
    base = {y: rows["CLI-5"][y] - delta[y] for y in FY}
    own = lambda c: round(0.2 * c + rv["C2"][1] + rv["C3"][1], 3)  # noqa: E731
    lost = own(C1_BOOKED[1]) - own(c1[1])
    lost_before = own(C1_BOOKED[1]) - own(r((sum(P["c1"][y] for y in W) + a3) / 1000))   # with FY2030's fee
    # DEC-2026-12-02-06 (Espen, December 2): the general fund pays CLI-5's FY2030 transition help before the fee starts,
    # sized to what the program needs that year, not one-for-one with the fee revenue lost. On the booking's split the
    # transition share finances CLI-5 on C1's year shape (memo 1 B's loss above follows the same shape), and CLI-5's
    # general-fund residual is positive in every year, so the program used all of FY2030's share: 20% of FY2030's REV-C1
    # on the booked basis. That is the need, booked in FY2030 itself (Codex's P2 on #558: not spread over the window).
    # The ledger keeps CLI-5's own financing to $1 billion, so its ten-year change is $10.0B; the $0.7B difference is
    # rounding, spread on memo 1 B's shape as the booking already does for memo 1 B's own rounding.
    need = 0.2 * a3
    s = (lost * 1000 - need) / sum(P["c5"][y] for y in W)
    c5 = {y: base[y] + P["c5"][y] * s + (need if y == 2030 else 0.0) for y in FY}
    years["CLI-5"] = window(c5)
    perms["CLI-5"] = perm_for(F, B, c5[2039], base[2040], "gdp")
    legacy_gf = r(CLI5_LEGACY_GF + lost, 6)

    # Memo 4 B, memo 5 B, memo 7 B
    years["CLI-10"] = window(P["grid2"])
    perms["CLI-10"] = 0.0
    ledger["CLI-10"] = (GRID2_RANGE[0], r(sum(years["CLI-10"]) / 1000), GRID2_RANGE[1])
    after["CLI-5H"] = {2040: round(P["bills"][2040], 2)}
    ledger["CLI-5H"] = (0.0, 0.0, 0.0)
    years["CLI-11"] = window(P["g7"])
    perms["CLI-11"] = perm_for(F, B, P["g7"][2039], P["g7"][2040], "gdp")
    # Memo 11: FY2040-41 pay for the coal plants that close at the end of 2039. That is a one-time cost, so it must not grow with GDP
    # for good. From FY2042 the row returns to the amount booked before (FY2040's $0.7B grown with GDP), which stands for refineries
    # and gas plants that close later.
    C = path_module()
    g7, gdp = C.memo7(years=range(2030, 2043)), F.growth_index(B, "gdp")
    before = C.memo7(C.PROFILE_BEFORE, refi_total=0.25)[2040]
    after["CLI-11"] = {y: round(max(g7[y], before * gdp[y] / gdp[2040]), 2) for y in (2040, 2041, 2042)}
    # ledger-build.py keeps a bill's general-fund amount to $1 billion: $12.0B for the path's $11.8B
    ledger["CLI-11"] = (GUARANTEE_RANGE[0], r(sum(years["CLI-11"]) / 1000, 3), GUARANTEE_RANGE[1])

    # DEC-2026-11-13-13 A: the transition share is general-fund revenue from FY2040
    after["C1T"] = {2040: -round(P["ts"][2040], 2)}           # a revenue row's path: a gain is negative
    revenue["C1T"] = (0.0, 0.0, 0.0)

    # The clean standard's payments, their pay-out and the offset on them
    acp, fast, slow = energy_acp()
    years["C3A"] = window(acp)
    years["CXA"] = [round(-OFFSET * v, 2) for v in window(acp)]
    for rid, grow in (("C3A", "gdp"), ("CXA", "gdp")):
        perms[rid] = perm_for(F, B, acp[2039], acp[2040], grow) if acp[2039] else 0.0
    # After FY2039 both rows follow the energy model year by year to FY2050 (fiscal-after.csv): the payments fall as the grid
    # gets cleaner. Before, FY2040's amount grew with GDP for good (option C, Espen, December 24, 2026).
    after["C3A"] = {y: -round(acp[y], 2) + 0.0 for y in range(2040, 2051)}
    after["CXA"] = {y: round(OFFSET * acp[y], 2) for y in range(2040, 2051)}
    mid = r(sum(years["C3A"]) / 1000, 3)
    low, high = r(fast / 1000, 3), r(slow / 1000, 3)
    revenue["C3A"] = (low, mid, high)
    revenue["CXA"] = (r(-OFFSET * high), r(-OFFSET * mid), r(-OFFSET * low))
    # DEC-2026-11-14-02: CLI-3A pays out nothing; every payment stays as a general-fund receipt
    years["CLI-3A"] = [0.0] * len(W)
    perms["CLI-3A"] = 0.0
    ledger["CLI-3A"] = (0.0, 0.0, 0.0)
    kept = {y: acp[y] for y in FY}

    # Memo 8 D: the retrofit credit, central case with the high case as the disclosed range. The small dip in the
    # carbon price's receipts (about $1-2B over 2030-39) is not booked: C1 here is the dossier's path, not a model case
    rq, rq_hi = energy_retrofit()
    years["CLI-4R"] = window(rq)
    mid4 = r(sum(years["CLI-4R"]) / 1000, 3)
    # the ledger keeps a bill to $1 billion ($3B for the path's $2.6B), and the model scales the year shape to it;
    # the perm is fitted on the scaled FY2039 so that FY2040 is the model path's own $1.6B
    perms["CLI-4R"] = perm_for(F, B, rq[2039] * mid4 * 1000 / sum(years["CLI-4R"]), rq[2040], "gdp")
    ledger["CLI-4R"] = (mid4, mid4, r(sum(window(rq_hi)) / 1000, 3))

    tn = lambda d: sum(d.get(y, 0.0) for y in W) / 1000  # noqa: E731
    totals = dict(change_window=tn(P["change"]), change_fy2040=P["change"][2040],
                  acp_offset_window=OFFSET * mid, acp_offset_fy2040=OFFSET * acp[2040],
                  acp_kept_window=mid, acp_kept_fy2040=kept[2040],
                  cli4r_window=sum(rq[y] for y in W), cli4r_ledger_window=mid4 * 1000, cli4r_fy2040=rq[2040], cli4r_hi_window=sum(rq_hi[y] for y in W),
                  cli4r_hi_fy2040=rq_hi[2040], c1_window=c1[1], cx_window=revenue["CX"][1], transition_fy2040=P["ts"][2040],
                  a3_c1_fy2030=a3, a3_cli5_fy2030=need, a3_rounding_window=(lost - lost_before) * 1000 - need,
                  a3_change_window=(-OFFSET * a3 + (lost - lost_before) * 1000))
    fy2040 = dict(CX=cx[2040], **{"CLI-5": base[2040] + delta[2040]}, **{"CLI-10": 0.0},
                  **{"CLI-5H": P["bills"][2040], "CLI-11": P["g7"][2040], "C1T": P["ts"][2040],
                     "C3A": acp[2040], "CLI-3A": 0.0, "CXA": -OFFSET * acp[2040], "CLI-4R": rq[2040]})
    return dict(years=years, after=after, perms=perms, ledger=ledger, revenue=revenue,
                legacy_gf_cli5=legacy_gf, fy2040=fy2040, totals=totals)


if __name__ == "__main__":
    b = booking()
    if "--json" in sys.argv:
        print(json.dumps(b, indent=1, default=str))
    else:
        for k, v in b["years"].items():
            print(f"{k:8s} {sum(v)/1000:8.4f}T  perm {b['perms'].get(k, 1.0):.6f}  {v}")
        print("after", b["after"])
        print("ledger", b["ledger"])
        print("revenue", b["revenue"])
        print("legacy_gf CLI-5", b["legacy_gf_cli5"])
        print("fy2040", {k: round(v, 2) for k, v in b["fy2040"].items()})
        print("totals", {k: round(v, 4) for k, v in b["totals"].items()})
