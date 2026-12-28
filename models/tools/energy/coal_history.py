"""What closed coal plants in 2015-2025: the fit behind the owners' rule (`coal_owners.py`; MOD-energy 0.5.0).

Role: estimates a coal unit's yearly odds of closing from the units open in 2015 (`coal_history.csv`: 803 units, 267 GW, of which 101 GW
closed by the end of 2025), by its owner, size, age and earnings. Earnings are the engine's own prices on each year's real fleet, output
and fuel costs (`history.py`), less running and upkeep. Data: EIA-860M, November 2026 (sheets Operating and Retired), and the grid
simulator's unit list for heat rates and fuel costs; closed units take a heat rate fitted on size, age and fuel. Limits: one national
power price, so a unit's local earnings are missed and the effect of earnings is probably understated; units that switched to gas
before 2026 aren't in the list. Run: python3 models/tools/energy/coal_history.py (seconds; writes nothing).
"""
import csv, json, math, os, subprocess, tempfile
import history, model as m

HERE = os.path.dirname(os.path.abspath(__file__))
# GDP price index, 2017 = 1. Labeled assumption, rounded; 2025's is close to the rule's own 1.30
DEFL = {2015: .972, 2016: .981, 2017: 1, 2018: 1.023, 2019: 1.041, 2020: 1.054, 2021: 1.102, 2022: 1.18, 2023: 1.223, 2024: 1.253, 2025: 1.288}


def bands():
    """{year: (the engine's prices by load band, coal's cost that year)}"""
    rows = history.inputs()
    for i, r in enumerate(rows):
        pv = rows[max(0, i - 1)]["world"]
        r["world"].update({k: m.WORLD[k] for k in ("fuelSpread", "coalVom", "emCal")}, dampRef=dict(coalPower=pv["coalPower"], gasPower=pv["gasPower"]))
        r["S"]["nuc"] = r.pop("nuclear_twh") / (0.92 * 8.76)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(rows, fh)
    try:
        out = json.loads(subprocess.run(["node", os.path.join(HERE, "history.js"), fh.name], check=True, capture_output=True, text=True).stdout)
    finally:
        os.unlink(fh.name)
    return {o["year"]: (o["bands"], r["world"]["coalPower"]) for o, r in zip(out, rows)}


def panel():
    """One row per unit and year open: [weight, closed that year, 1, merchant, under 300 MW, age, earnings]."""
    B, v, out = bands(), m.a, []
    units = list(csv.DictReader(open(os.path.join(HERE, "coal_history.csv"), encoding="utf-8")))
    for u in units:
        mw, y0, hr, fgd = float(u["mw"]), int(u["opened"]), float(u["heat_rate"]), int(u["scrubber"])
        end, mg = int(u["closed"] or 9999), {}
        for y, (b, coal) in B.items():
            mc = hr * float(u["fuel_2025"]) * coal / v("coal_fuel_2025") + m.WORLD["coalVom"]
            earn = sum(max(0, p - mc) for p in b) * 8.76 / len(b) * v("coal_avail") / DEFL[y] * DEFL[2025]
            mg[y] = earn - (v("coal_fom_run") + v("coal_fom_capex") + v("coal_fom_age") * (y - y0) + v("coal_fom_scrubber") * fgd) * DEFL[2025]
        for y in B:
            if y <= end:
                past = [mg[k] for k in (y - 1, y - 2) if k in mg] or [mg[y]]   # owners decide on the last two years
                out.append([mw, float(y == end), 1.0, float(u["owner"] == "merchant"), float(mw < 300), float(y - y0), sum(past) / len(past), y])
    return out


def solve(A, b):
    n = len(b); M = [r[:] + [x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                f = M[k][i] / M[i][i]; M[k] = [x - f * z for x, z in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def fit(P, steps=12):
    """Logistic fit, weighted by capacity (Newton's method). Returns the coefficients: constant, merchant, small, age, earnings."""
    wbar, sc, b = sum(r[0] for r in P) / len(P), [1, 1, 1, 100, 100], [0.0] * 5
    X = [[x / s for x, s in zip(r[2:7], sc)] for r in P]
    for _ in range(steps):
        g, H = [0.0] * 5, [[0.0] * 5 for _ in range(5)]
        for r, x in zip(P, X):
            q = 1 / (1 + math.exp(-sum(i * j for i, j in zip(x, b)))); w = r[0] / wbar; d = w * (r[1] - q); h = w * q * (1 - q)
            for i in range(5):
                g[i] += d * x[i]
                for j in range(5):
                    H[i][j] += h * x[i] * x[j]
        b = [i + j for i, j in zip(b, solve(H, g))]
    return [i / s for i, s in zip(b, sc)]


if __name__ == "__main__":
    P = panel(); b = fit(P)
    print("log odds of closing in a year: constant {:.3f}, merchant {:+.3f}, under 300 MW {:+.3f}, each year of age {:+.4f}, each $/kW-yr earned {:+.4f}".format(*b))
    print("| Year | Closed, GW | Fitted, GW |\n| --- | ---: | ---: |")
    for y in range(2015, 2026):
        R = [r for r in P if r[7] == y]
        print(f"| {y} | {sum(r[0] * r[1] for r in R) / 1000:.1f} | {sum(r[0] / (1 + math.exp(-sum(i * j for i, j in zip(r[2:7], b)))) for r in R) / 1000:.1f} |")
    print("average earnings less upkeep, weighted, $/kW-yr:", round(sum(r[0] * r[6] for r in P if r[7] <= 2020) / sum(r[0] for r in P if r[7] <= 2020)))
