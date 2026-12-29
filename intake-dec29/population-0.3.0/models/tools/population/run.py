"""Project 2050 population model: people in every U.S. county, 2030 to 2070.

    python3 models/tools/population/etl/get_states.py          # once: downloads UVA's state projections
    python3 models/tools/population/run.py [--out DIR] [--record]
    python3 models/tools/population/run.py --states counties   # without UVA's file: different numbers, a check only

Writes people.csv, grid_inputs.csv and results.json. Needs numpy and pandas. The numbers it assumes are rows
of parameters.csv; a few cutoffs are built into data/counties.csv (DATA-REGISTER.md). --record stamps the commit and adds a row to models/runs.csv.
"""
import argparse, hashlib, json, pathlib, sys
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import runlog  # noqa: E402
YEARS = [2030, 2040, 2050, 2060, 2070]
MODEL_ID, VERSION, STATUS = "MOD-population", "0.3.0", "exploratory"
INPUTS = [HERE / "parameters.csv"] + [HERE / "data" / f for f in ("counties.csv", "moves.csv", "people_per_home.csv", "states-source.json")]


def read_states(data):
    """UVA's state projections. The file isn't in the repository, so check that this copy is the one the model was built on."""
    f = data / "states.csv"
    if not f.exists(): sys.exit("data/states.csv is missing. Run: python3 models/tools/population/etl/get_states.py (or use --states counties, a check that gives different numbers)")
    if hashlib.sha256(f.read_bytes()).hexdigest() != json.loads((data / "states-source.json").read_text(encoding="utf-8"))["states_csv_sha256"]:
        sys.exit("data/states.csv isn't the copy the model was built on. Run etl/get_states.py again.")
    return pd.read_csv(f, dtype={"state_fips": str}).set_index("state_fips")


def growth(C, y, p):
    """Each source's growth from 2024 to a year, in logs. A set share of its 2020-30 growth is taken as already seen."""
    return [np.log(C[f"{n}_{y}"]) - np.log(C[f"{n}_2030"]) * p["growth_seen_by_2024", "none"] for n in ("hauer", "usfs")]


def states_from_counties(C, p):
    """State totals implied by the two county projections alone, to test how much rests on UVA's file."""
    now = C.people_2024; out = {}
    for y in (2030, 2040, 2050):
        g = [x - np.log(np.average(np.exp(x[x.notna()]), weights=now[x.notna()])) for x in growth(C, y, p)]   # against each source's own nation
        out[str(y)] = (now * np.exp(pd.concat(g, axis=1).mean(axis=1))).groupby(C.index.str[:2]).sum()
    return pd.DataFrame(out)


def load(data=HERE / "data", states="uva"):
    C = pd.read_csv(data / "counties.csv", dtype={"fips": str}, keep_default_na=False, na_values=[""], float_precision="round_trip").set_index("fips")
    M = pd.read_csv(data / "moves.csv", dtype={"from_state": str, "to_county": str}, float_precision="round_trip")
    M = M.pivot(index="from_state", columns="to_county", values="movers").reindex(columns=C.index).fillna(0)
    H = pd.read_csv(data / "people_per_home.csv", dtype={"fips": str}).set_index("fips")
    R = pd.read_csv(HERE / "parameters.csv", dtype=str, keep_default_na=False)
    p = {(r.id, r.year): float(r.value) for r in R.itertuples()}
    return C, M, read_states(data) if states == "uva" else states_from_counties(C, p), H, p


def whole(v, total):
    """Round to whole people and keep the total: round down, then add one to the largest remainders."""
    f = np.floor(v + 1e-9); k = int(round(total - f.sum())); f.iloc[np.argsort(-(v - f).values)[:k]] += 1
    return f.astype(int)


def nation(year, p):
    """National total: residents in July 2025 grown at CBO's rate for the wider Social Security area population."""
    t = [2026, 2035, 2055, 2070]; cbo = np.interp(year, t, [p["cbo_population", str(y)] for y in t])
    first, second = p["cbo_population", "2026"], p["cbo_population", "2035"]
    return p["residents", "2025"] * (1 + (second / first) ** (1 / 9) - 1) * cbo / first * 1e6


def trend(C, S, p):
    """State shares from UVA, spread inside each state by the average of two county projections."""
    st = C.index.str[:2]; now = C.people_2024; P = {2024: now.copy()}
    share = np.log(S / S.sum()); step = (share["2050"] - share["2040"]) * p["state_shift_after_2050", "none"]
    sh = {2030: share["2030"], 2040: share["2040"], 2050: share["2050"]}; sh[2060] = sh[2050] + step; sh[2070] = sh[2060] + step
    for y in YEARS:
        mean = pd.concat(growth(C, y, p), axis=1).mean(axis=1)
        q = now * np.exp(mean); s = np.exp(sh[y]); s = s / s.sum() * nation(y, p)
        P[y] = q * (s.reindex(st).values / q.groupby(st).transform("sum").values)
    return pd.DataFrame(P)


def danger(C, p):
    """Counties that lose growth (high loss) and counties allowed to receive it (low loss, no guard tripped)."""
    loss, now = C.fema_loss_per_person, C.people_2024; avg = float((loss * now).sum() / now.sum())
    hot = C.days_over_95f >= p["heat_guard_days", "none"]
    return loss >= p["danger_ratio", "none"] * avg, (loss < avg) & (C.gulf_atlantic_coast == 0) & (C.wildfire_top_tenth == 0) & ~hot


def steer(C, M, P, cap, receive, source=None):
    """Move all growth out of source counties, along the paths that people leaving each state already take."""
    st = C.index.str[:2]; trib = C.tribal_or_small.values == 1; D = {}
    for y in YEARS:
        e = receive[y].values & ~trib; grow = (P[y] - P[2024]).clip(lower=0)
        src = grow.where((~e if source is None else source[y].values if isinstance(source, dict) else source.values) & ~trib, 0); by = src.groupby(st).sum(); d = -src.copy()
        for s, v in by.items():
            if v > 0: w = M.loc[s].values * e; d += v * w / w.sum()
        limit = (P[y] * cap).where(e, 0); add = d.clip(lower=0)
        for _ in range(200):   # hand anything over a county's limit to counties with room
            over = (add - limit).clip(lower=0)
            if over.sum() < 1: break
            add = add - over; room = (limit - add).clip(lower=0)
            for s, v in over.groupby(st).sum().items():
                if v > 0: w = M.loc[s].values * (room.values > 0); add += v * w / w.sum()
        D[y] = d.clip(upper=0) + add
    return pd.DataFrame(D)


def served(C, net):
    """Counties with local or at-least-hourly trains running by each year. The maximum network has only 2050 and 2070."""
    return {y: C[f"served_plan_{y}" if net == "plan" else f"served_{net}_{50 if y <= 2050 else 70}"] == 1 for y in YEARS}


def gives(C, net):
    """Counties that give up growth: not served, and without even a few trains a day."""
    s = served(C, net); return {y: ~s[y] & (C[f"few_plan_{y}" if net == "plan" else f"few_{net}_{50 if y <= 2050 else 70}"] == 0) for y in YEARS}


def build(data=HERE / "data", states="uva"):
    C, M, S, H, p = load(data, states); P = trend(C, S, p); cap = p["receiving_limit", "none"]; high, low = danger(C, p)
    T = pd.DataFrame({y: whole(P[y], round(P[y].sum())) for y in YEARS})
    source = {"stations": gives(C, "plan"), "maxnetwork": gives(C, "maximum"), "danger": high}
    net = {"stations": served(C, "plan"), "maxnetwork": served(C, "maximum"), "danger": {y: low for y in YEARS}}
    def moved(k, extra):   # moves are worked out from each immigration level's own growth
        d = steer(C, M, pd.DataFrame({2024: P[2024], **{y: P[y] + extra[y] for y in YEARS}}), cap, net[k], source[k]); return pd.DataFrame({y: whole(d[y], 0) for y in YEARS})
    share = p["steered_share", "none"]; O = C[["name"]].copy(); O["state_fips"] = C.index.str[:2]; O["people_2024"] = C.people_2024.round().astype(int)
    for level in ("expected", "lower", "higher"):
        extra = {y: p[f"immigration_{level}", "none"] * (y - 2026) * C.arrivals_per_10m.values / 1e7 for y in YEARS}
        for setting in ("trend", "stations", "danger"):
            m = None if setting == "trend" else moved(setting, extra)
            for y in YEARS:
                v = T[y] + extra[y] + (0 if m is None else share * m[y]); O[f"{level}_{setting}_{y}"] = whole(v, int(round(v.sum())))
    I = C[["name"]].copy(); moves = {k: moved(k, {y: 0 for y in YEARS}) for k in net}
    for c in H: I[c] = H[c]
    for name, k, x in (("stations_full", "stations", 1), ("stations_maxnetwork", "maxnetwork", share), ("stations_maxnetwork_full", "maxnetwork", 1), ("danger_full", "danger", 1)):
        for y in (2030, 2040, 2050): I[f"expected_{name}_{y}"] = whole(T[y] + x * moves[k][y], T[y].sum())
    return O, I


def csv_text(d): return d.to_csv(lineterminator="\n")


def summary(O, I):
    """National figures for results.json. No state totals: those would pass on UVA's numbers (DATA-REGISTER.md)."""
    now = O.people_2024; m = lambda x: round(float(x) / 1e6, 2); T = {y: O[f"expected_trend_{y}"] for y in YEARS}
    moved = lambda d, y: m((d - T[y]).clip(lower=0).sum())
    placed = {"stations": {"share_0.25": {str(y): moved(O[f"expected_stations_{y}"], y) for y in YEARS}, "share_1": {str(y): moved(I[f"expected_stations_full_{y}"], y) for y in (2030, 2040, 2050)}},
              "danger": {"share_0.25": {str(y): moved(O[f"expected_danger_{y}"], y) for y in YEARS}, "share_1": {str(y): moved(I[f"expected_danger_full_{y}"], y) for y in (2030, 2040, 2050)}}}
    return {"people_million": {"2024": m(now.sum()), **{k: {str(y): m(O[f"{k}_trend_{y}"].sum()) for y in YEARS} for k in ("expected", "lower", "higher")}},
            "counties": {"all": len(O), "smaller_than_2024_on_trend": {str(y): int((T[y] < now).sum()) for y in YEARS}},
            "placed_differently_from_trend_million": placed,
            "placed_differently_by_immigration_million": {k: {s: {str(y): m((O[f"{k}_{s}_{y}"] - O[f"{k}_trend_{y}"]).clip(lower=0).sum()) for y in YEARS} for s in ("stations", "danger")} for k in ("lower", "expected", "higher")},
            "output_sha256": {"people.csv": hashlib.sha256(csv_text(O).encode()).hexdigest(), "grid_inputs.csv": hashlib.sha256(csv_text(I).encode()).hexdigest()}}


def results(O, I, commit=None):
    h = runlog.header(MODEL_ID, VERSION, STATUS, code=[HERE / "run.py"], inputs=INPUTS, units="millions of people; counts of counties", price_basis="none: no money in this model", year_type="calendar",
                      baseline_vintage="Census: counties July 2024, nation July 2025; CBO, Demographic Outlook, January 2026; UVA Weldon Cooper Center, July 2026",
                      scoring_convention="none: a population projection, not a score", scenarios=["trend", "stations", "danger"],
                      uncertainty="not quantified; test_population.py --sweep runs each assumption that has a range. The share of growth moved is invented", commit=commit)
    return runlog.stamp(summary(O, I), h)


def main():
    a = argparse.ArgumentParser(); a.add_argument("--out", default=str(HERE / "results")); a.add_argument("--states", choices=("uva", "counties"), default="uva"); a.add_argument("--record", action="store_true"); a = a.parse_args()
    if a.states == "counties" and a.record: sys.exit("a run without UVA's file is a check, not a run to record")
    out = pathlib.Path(a.out).resolve(); commit = runlog.commit_for([HERE / "run.py"] + INPUTS) if a.record else None
    O, I = build(states=a.states); out.mkdir(parents=True, exist_ok=True); tag = "" if a.states == "uva" else "-without-uva"
    for n, d in (("people", O), ("grid_inputs", I)): (out / f"{n}{tag}.csv").write_text(csv_text(d), encoding="utf-8", newline="\n")
    if a.states == "uva":
        runlog.write_json(out / "results.json", results(O, I, commit))
        if a.record: print(runlog.record(out / "results.json", "python3 models/tools/population/run.py --record --out " + runlog.rel(out)))
    print("2050 on trend:", f"{O.expected_trend_2050.sum():,} people;", "2070:", f"{O.expected_trend_2070.sum():,}", "(without UVA's state file)" if tag else "")


if __name__ == "__main__": main()
