"""Checks: the two outputs match the published files byte for byte, results.json is current, totals agree, and the 2020-24 look-back is recomputed.

    python3 models/tools/population/test_population.py [--sweep]

Needs data/states.csv: run etl/get_states.py first.
"""
import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import run

SHA = {"people.csv": "43840053", "grid_inputs.csv": "28624c12"}


def lookback(C):
    """How well each projection's 2020-30 growth matched real 2020-24 growth, relative to the nation. Yearly rates, weighted by people."""
    ok = C.usfs_2050.notna() & C.epa_2050.notna(); w = C.people_2020[ok]; a = np.log(C.people_2024 / C.people_2020)[ok] / 4; a = a - np.log(C.people_2024[ok].sum() / w.sum()) / 4
    g = {n: np.log(C[f"{n}_2030"]) for n in ("hauer", "usfs", "epa")}; g["average of hauer and usfs (used)"] = (g["hauer"].fillna(g["usfs"]) + g["usfs"].fillna(g["hauer"])) / 2
    r = {"no change in shares": (None, float(np.average(abs(a), weights=w) * 100))}
    for n, x in g.items():
        x = x[ok]; e = x / 10 - np.log((w * np.exp(x)).sum() / w.sum()) / 10; c = np.cov(e, a, aweights=w); r[n] = (float(c[0, 1] / np.sqrt(c[0, 0] * c[1, 1])), float(np.average(abs(e - a), weights=w) * 100))
    return r


def fit(e, a, w):
    c = np.cov(e, a, aweights=w); return float(c[0, 1] / np.sqrt(c[0, 0] * c[1, 1])), float(np.average(abs(e - a), weights=w) * 100)


def state_lookback(C, S):
    """The same test by state, with UVA's projections. UVA published in 2026, so it had already seen these years."""
    st = C.index.str[:2]; b, a = C.people_2020.groupby(st).sum(), C.people_2024.groupby(st).sum(); real = np.log(a / b) / 4 - np.log(a.sum() / b.sum()) / 4
    u = np.log(S["2030"] / S["2020"]) / 10 - np.log(S["2030"].sum() / S["2020"].sum()) / 10; r = {"no change in shares": (None, float(np.average(abs(real), weights=b) * 100)), "uva": fit(u, real, b)}
    for n in ("hauer", "usfs"):
        k = C[f"{n}_2030"].fillna(1); e = np.log((C.people_2020 * k).groupby(st).sum() / b); r[n] = fit(e / 10 - np.log(np.average(np.exp(e), weights=b)) / 10, real, b)
    return r


def without_uva(C, S, p):
    """People in a different state (millions) if state totals come from the county projections, and the states that change most."""
    st = C.index.str[:2]; name = C.state.groupby(st).first(); A, B = run.trend(C, S, p), run.trend(C, run.states_from_counties(C, p), p); d = {y: (B[y] - A[y]).groupby(st).sum() / 1e6 for y in run.YEARS}
    top = d[2050].reindex(d[2050].abs().sort_values(ascending=False).index)[:4]; return {y: float(v.abs().sum() / 2) for y, v in d.items()}, {name[k]: round(float(v), 1) for k, v in top.items()}


def main():
    O, I = run.build(); bad = []
    kept = json.loads((run.HERE / "results.json").read_text(encoding="utf-8")); same = run.results(O, I) == kept; print("results.json", "is current" if same else "IS STALE"); bad += [] if same else ["results.json"]
    for n, d in (("people.csv", O), ("grid_inputs.csv", I)):
        h = hashlib.sha256(d.to_csv(lineterminator="\n").encode()).hexdigest(); print(n, h[:8], "same as published" if h.startswith(SHA[n]) else "DIFFERENT"); bad += [] if h.startswith(SHA[n]) else [n]
    for y in run.YEARS:
        for k in ("expected", "lower", "higher"):
            t = [int(O[f"{k}_{s}_{y}"].sum()) for s in ("trend", "stations", "danger")]; bad += [(k, y)] if max(t) - min(t) > 1 else []
    # only future growth moves: no county ends below both today's people and its own trend, at any immigration level (one person of rounding)
    now = O.people_2024; checks = [(f"{k}_{s}_{y}", O[f"{k}_{s}_{y}"], O[f"{k}_trend_{y}"]) for k in ("expected", "lower", "higher") for s in ("stations", "danger") for y in run.YEARS]
    checks += [(c, I[c], O[f"expected_trend_{c[-4:]}"]) for c in I if c.startswith("expected_")]; short = {n: int((np.minimum(now, t) - v).max()) for n, v, t in checks}
    worst = max(short.values()); print(f"Most any county falls below today's people or its own trend, whichever is smaller: {max(worst, 0)} person(s), over {len(checks)} columns"); bad += [n for n, v in short.items() if v > 1]
    bad += ["negative"] if (O.iloc[:, 2:] < 0).any().any() else []
    C, M, S, H, p = run.load(); print("\nLook-back, 2020-24: match (1 is perfect), typical miss in points a year")
    for n, (c, e) in lookback(C).items(): print(f"  {n}: {'-' if c is None else round(c, 2)}, {e:.2f}")
    print("\nThe same by state (UVA had already seen these years)")
    for n, (c, e) in state_lookback(C, S).items(): print(f"  {n}: {'-' if c is None else round(c, 2)}, {e:.2f}")
    far, top = without_uva(C, S, p); print("\nWithout UVA's file, millions of people in a different state:", {y: round(v, 1) for y, v in far.items()}, "most in 2050:", top)
    if "--sweep" in sys.argv:
        R = pd.read_csv(run.HERE / "parameters.csv", dtype=str, keep_default_na=False); P0 = run.trend(C, S, p); st = C.index.str[:2]
        def moved(q):
            P = run.trend(C, S, q); hi, lo = run.danger(C, q); d = run.steer(C, M, P, q["receiving_limit", "none"], {y: lo for y in run.YEARS}, hi); s = run.steer(C, M, P, q["receiving_limit", "none"], run.served(C, "plan"), run.gives(C, "plan"))
            return P[2070].sum() / 1e6, (P[2070] - P0[2070]).abs().sum() / 2e6, s[2050].clip(lower=0).sum() / 1e6, d[2050].clip(lower=0).sum() / 1e6
        print("\nSweep: total 2070 M, people placed differently 2070 M, moved at 100% in 2050: stations M, danger M"); print("  as set", [round(float(x), 2) for x in moved(p)])
        print("  steered_share: people moved are that share of the last two figures, so 0.1 to 1 gives a tenth to all of them")
        for r in R.itertuples():
            if r.kind == "assumption" and r.low != r.high and r.id != "steered_share":
                for v in (r.low, r.high): print(" ", r.id, r.year, v, [round(float(x), 2) for x in moved({**p, (r.id, r.year): float(v)})])
    print("\nFAILED" if bad else "\nAll checks pass", bad or ""); return bool(bad)


if __name__ == "__main__": sys.exit(main())
