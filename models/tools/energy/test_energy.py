"""Tests for MOD-energy: accounting identities, boundary cases, data traced to its source, the driver against the legacy one,
and the benchmarks the model's status rests on. Run from the repository root: python3 models/tools/energy/test_energy.py"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data  # noqa: E402
import model as m  # noqa: E402
import run  # noqa: E402

fails = []


def ok(name, cond, note=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  [{note}]" if note else ""))
    if not cond:
        fails.append(name)


# --- data: every hand-typed value is in the saved source text; parsed tables add up
eia = open(os.path.join(data.TEXT, data.EIA_2025_SRC[0]), encoding="utf-8").read()
for k, v in data.EIA_2025.items():
    ok(f"EIA 2025 {k} ({v:,}) is in the saved EIA text", f"{v:,}" in eia)
for case in data.AEO:
    t = data.aeo_table18(case)
    gap = max(abs(t["total"][y] - sum(t[s][y] for s in ("residential", "commercial", "industry", "transport", "power"))) for y in range(2025, 2051))
    ok(f"AEO2026 {case}: sectors add to the total every year", gap < 1.0, f"largest gap {gap:.2f} Mt")
ok("NOAA degree days parse, 1896-2026", min(data.degree_days("heating")) == 1896 and max(data.degree_days("cooling")) == 2026)

# --- one engine run for everything below
cfg = m.config()
cfg["mcDraws"] = 3
cfg["cases"] += run.bench_cases()
R = m.run_engine(cfg)
E = {c: {r["year"]: r for r in rows} for c, rows in R["cases"].items()}
ACC = {c: m.accounts(rows) for c, rows in R["cases"].items()}

# --- accounting identities
for c in ("price", "decided", "opt_1a"):
    worst = max(abs(a["dividend"] + a["transition"] - a["c1"]) for a in ACC[c].values())
    ok(f"{c}: dividend plus transition share equal combustion receipts (80/20)", worst < 1e-9)
    worst = max(abs(a["offset"] + m.OFFSET * (a["c1"] + a["c1p"] + a["c2"] + a["c3"])) for a in ACC[c].values())
    ok(f"{c}: the offset is {m.OFFSET} of the four fees", worst < 1e-9)
ok("the offset rate is the adopted one (excise-offset.csv)", abs(m.OFFSET - 0.244) < 1e-12, str(m.OFFSET))

# --- boundary cases
ok("current law raises nothing", all(abs(a[k]) < 1e-12 for a in ACC["cl"].values() for k in ("c1", "c1p", "c2", "c3", "dividend")))
ok("memo 1 C (no price) raises no carbon-price receipts", all(abs(a["c1"]) < 1e-12 for a in ACC["opt_1c"].values()))
first = int(m.P["c1_first_year"])
ok(f"no price before the first charge (January {first}, DEC-2026-12-02-05)",
   first == 2031 and all(m.price_nominal(y) == 0 and abs(ACC["decided"][y]["c1"]) < 1e-12 for y in range(2025, first)))
ok("D7's prices from the first charge are unchanged (D7's path anchored on 2030: $25, equal steps to about $46 in 2032, $150 in 2037)",
   abs(m.price_nominal(2031) - (25 + 75 / 7)) < 1e-9 and abs(m.price_nominal(2032) - (25 + 150 / 7)) < 1e-9 and abs(m.price_nominal(2037) - 150) < 1e-9)
ok("memo 1 B: homes and commercial buildings pay nothing", all(r["rev"]["buildings"] == 0 and r["feeHeat"] == 0 for r in E["decided"].values()))
ok("memo 1 A raises more than memo 1 B", m.window(ACC["opt_1a"], "c1") > m.window(ACC["decided"], "c1"))
ok("the decided set cuts emissions against current law every year from 2031",
   all(E["decided"][y]["ghgNet"] < E["cl"][y]["ghgNet"] for y in range(2031, 2051)))
ok("the methane fee's receipts stay out of the dividend", all(abs(a["dividend"] - 0.8 * a["c1"]) < 1e-9 for a in ACC["decided"].values()))
ok("industry coverage moves receipts the right way", m.window(ACC["ind_lo"], "c1") < m.window(ACC["decided"], "c1") < m.window(ACC["ind_hi"], "c1"))

# --- the driver against the carbon model's own driver, on the legacy package
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    leg = next(c for c in cfg["cases"] if c["id"] == "b_legacy")
    json.dump(dict(cases=[dict(id="x", policy=leg["policy"], price=leg["price"])], world={k: v for k, v in cfg["world"].items() if k in ("cesAcp", "gsTx", "wxHomes")}, mcDraws=0, mcSeed=7), f)
old = json.loads(subprocess.run(["node", os.path.join(HERE, "..", "carbon", "p2050-run.js"), f.name], check=True, capture_output=True, text=True).stdout)["cases"]["x"]
os.unlink(f.name)
ok("engine.js and p2050-run.js agree on the legacy package", all(abs(a["energy"] - E["b_legacy"][a["year"]]["energy"]) < 1e-9 and abs(a["gross"] - E["b_legacy"][a["year"]]["gross"]) < 1e-9 for a in old))

# --- the engine copy: its own regression checks, and identical to the legacy original when no M4 option is set
r = subprocess.run(["node", os.path.join(HERE, "engine", "cfd-tests.js")], capture_output=True, text=True)
ok("the engine copy passes the carbon model's regression checks and the M4 additions", r.returncode == 0, r.stdout.strip().splitlines()[-1])
same = subprocess.run(["node", "-e", """
const A = require(process.argv[1]), B = require(process.argv[2]), w = A.world();
const pols = [{}, { permitYear: 2027 }, { permitYear: null, startPrice: 0, step: 0, ratchet: false }, { permitYear: 2027, credits: true, standards: true, grid: true, nuclear: true }];
let bad = 0; for (const p of pols) { const a = A.simulate(p, A.world()), b = B.simulate(p, B.world());
  a.forEach((r, i) => { if (r.energy !== b[i].energy || r.gross !== b[i].gross || r.retail !== b[i].retail || r.ghgNet !== b[i].ghgNet) bad++; }); }
console.log(bad);""", os.path.join(HERE, "..", "carbon", "cfd-model.js"), os.path.join(HERE, "engine", "cfd-model.js")], capture_output=True, text=True).stdout.strip()
ok("the engine copy with default options equals the legacy original, four designs, every year", same == "0", same + " rows differ")

same = subprocess.run(["node", "-e", """
const M = require(process.argv[1]); const pol = { permitYear: null, ces: { start: 2030, target: 0.8, year: 2035, target2: 1.0, year2: 2040 } };
const off = M.simulate(pol, M.world()), w = M.world(); w.retailAcp = true; const on = M.simulate(pol, w);
const y = on.findIndex(r => r.year === 2041), r = on[y];
console.log(JSON.stringify({ acp: on[y - 1].cesAcp, d: r.retail - off[y].retail }));""", os.path.join(HERE, "engine", "cfd-model.js")], capture_output=True, text=True).stdout.strip()
v = json.loads(same)
ok("the standard's capped payments reach the retail price (retailAcp; review R-2)", v["acp"] > 0 and v["d"] > 0, f"payments ${v['acp']:.0f}B in 2040, retail +{v['d']:.2f} cents in 2041")

# --- benchmarks the status rests on
B = {b["id"]: b for b in run.benchmarks(E, ACC, R["households"]) if "id" in b}
for bid in ("DA-1", "DA-2", "BL-1m", "PR-1", "BK-1"):   # BL-1 itself is reported, pass or fail; BL-1m matches EIA's coal closing dates (0.5.0)
    ok(f"benchmark {bid} passes", B[bid]["result"].startswith("pass"), B[bid]["model"])

# --- coal owners (0.5.0): the fit is the one in assumptions.csv; no one acts on the plan before it can be law; the rule answers in the right direction
import coal_history  # noqa: E402
fitted = coal_history.fit(coal_history.panel())
ok("coal owners: assumptions.csv carries the fit to 2015-2025's closures", all(abs(x - m.a(k)) < 6e-4 for x, k in zip(fitted, ("coal_b0", "coal_b_merchant", "coal_b_small", "coal_b_age"))) and abs(-fitted[4] - m.a("coal_b_margin")) < 6e-5,
   ", ".join(f"{x:.4f}" for x in fitted))
coal = lambda c, y: E[c][y]["cap"]["coal"]   # noqa: E731
ok("coal owners: the plan closes no more coal than current law before it can be law", all(abs(coal("decided", y) - coal("cl", y)) < 1e-6 for y in range(2025, int(m.a("law_year")) + 1)))
ok("investors: the plan builds no more wind and solar than current law before it can be law", all(abs(E["decided"][y]["cap"][k] - E["cl"][y]["cap"][k]) < 1e-6 for y in range(2025, int(m.a("law_year")) + 1) for k in ("solar", "wind", "stor")))
ok("coal owners: the carbon price closes coal sooner, and none runs uncaptured from 2040", all(coal("decided", y) <= coal("cl", y) + 0.5 for y in range(2030, 2051)) and coal("decided", 2040) < 1e-6)
ok("coal owners: the loans bring closings forward", coal("decided", 2039) < coal("coal_noloan", 2039))
ok("coal owners: cheaper firm capacity closes more coal", coal("coal_lowcap", 2036) < coal("decided", 2036))

# --- the history check (HI-1): inputs traced to the saved EIA text; it runs every year and the gap is reported, not tuned away
import history  # noqa: E402
gen, cap = history.annual(*history.SRC["gen"]), history.annual(*history.SRC["cap"])
gtxt = open(os.path.join(data.TEXT, history.SRC["gen"][0]), encoding="utf-8").read()
ctxt = open(os.path.join(data.TEXT, history.SRC["cap"][0]), encoding="utf-8").read()
ok("history: every year 2015-2025 parsed from each EIA table", all(sorted(history.annual(*v)) == list(range(2015, 2026)) for v in history.SRC.values()))
ok("history: 2024 coal generation is in the saved EIA text", f"{gen[2024][0]:,.0f}" in gtxt or f"{gen[2024][0]:,.1f}" in gtxt, f"{gen[2024][0]:,.0f} GWh")
ok("history: 2024 coal capacity is in the saved EIA text", f"{cap[2024][0]:,.1f}" in ctxt, f"{cap[2024][0]:,.0f} MW")
co2 = history.measured_co2()
ok("history: measured 2025 coal + gas power CO2 near 1,460 Mt", 1400 < sum(co2[2025]) < 1520, f"{sum(co2[2025]):,.0f} Mt")
H = run.history.run()
ok("history: runs 11 years, total fossil generation within 2% of measured each year",
   len(H) == 11 and all(abs((h["model_coal_twh"] + h["model_gas_twh"]) / (h["measured_coal_twh"] + h["measured_gas_twh"]) - 1) < 0.02 for h in H))
ok("HI-1 is computed, not pending", B["HI-1"]["result"].split(" ")[0] in ("pass", "fail"), B["HI-1"]["model"])

# --- the regional fuel price spread: traced to EIA's state tables; the 2025 calibration holds with it
sp = data.fuel_spread()
ctab = data._state_col(data.FUEL_SPREAD_SRC["coal"][0])
ok("fuel spread: Nebraska's and Virginia's 2025 coal prices read from the saved EIA table", ctab.get("Nebraska") == 1.29 and ctab.get("Virginia") == 4.54, str((ctab.get("Nebraska"), ctab.get("Virginia"))))
ok("fuel spread: coal 20-40% and gas 10-30% of the average price, and the model uses it", 0.2 <= sp["coal"] <= 0.4 and 0.1 <= sp["gas"] <= 0.3 and all(abs(m.WORLD["fuelSpread"][k] - sp[k] * m.a("fuel_spread_mult")) < 1e-3 for k in sp), str(sp))
cal = json.loads(subprocess.run(["node", "-e", """
const M = require(process.argv[1]); const w = Object.assign(M.world(), JSON.parse(process.argv[2])); const r = M.simulate({ permitYear: null }, w)[0];
console.log(JSON.stringify({ coal: r.gen.coal, power: r.power }));""", os.path.join(HERE, "engine", "cfd-model.js"),
    json.dumps({k: m.WORLD[k] for k in ("fuelSpread", "coalVom", "emCal")})], capture_output=True, text=True).stdout)
ok("2025 calibration with the spread: coal output 750 TWh and power CO2 1,485 Mt, within 0.5%", abs(cal["coal"] / 749.8 - 1) < 0.005 and abs(cal["power"] / 1484.6 - 1) < 0.005, f"{cal['coal']:.0f} TWh, {cal['power']:.0f} Mt")
ok("HI-1: the spread narrows the history gap against one national price", B["HI-1"]["result"].startswith("pass") or float(B["HI-1"]["model"].split("average gap ")[1].split("%")[0]) < 9.1, B["HI-1"]["model"])

# --- the power credits follow the decided step-down (CLI-1A.02), not the IRA's emissions trigger
step = json.loads(subprocess.run(["node", "-e", """
const M = require(process.argv[1]); const sched = JSON.parse(process.argv[2]); const pol = { permitYear: null, credits: true };
const on = M.simulate(pol, Object.assign(M.world(), { crPowSched: sched })), trig = M.simulate(pol, M.world());
const cr = rows => Object.fromEntries(rows.filter(r => r.year >= 2034 && r.year <= 2042).map(r => [r.year, r.credits]));
console.log(JSON.stringify({ on: cr(on), trig: cr(trig) }));""", os.path.join(HERE, "engine", "cfd-model.js"), json.dumps(m.WORLD["crPowSched"])], capture_output=True, text=True).stdout)
ok("power credits: the model uses CLI-1A.02's dates (full through 2034, 60% through 2037, storage through 2039)",
   m.WORLD["crPowSched"] == {"full": 2034, "part": 0.6, "partEnd": 2037, "firm": 2039}, str(m.WORLD["crPowSched"]))
ok("power credits: the decided step-down costs less in 2036-39 than the trigger rule", sum(step["on"][str(y)] for y in range(2036, 2040)) < sum(step["trig"][str(y)] for y in range(2036, 2040)),
   f"{sum(step['on'][str(y)] for y in range(2036, 2040)):.0f} vs {sum(step['trig'][str(y)] for y in range(2036, 2040)):.0f} $B")
ret = json.loads(subprocess.run(["node", "-e", """
const M = require(process.argv[1]); const w = Object.assign(M.world(), JSON.parse(process.argv[2]));
const rows = M.simulate({ permitYear: null, credits: true, ces: { start: 2030, target: 0.8, year: 2035, target2: 1.0, year2: 2040 } }, w);
console.log(JSON.stringify(rows.filter(r => r.year >= 2030).map(r => r.retail)));""", os.path.join(HERE, "engine", "cfd-model.js"),
    json.dumps({k: m.WORLD[k] for k in ("fuelSpread", "coalVom", "emCal", "crPhase", "crPowSched", "retailNetCredits", "retailAcp")})], capture_output=True, text=True).stdout)
ok("retail price moves under 0.75 cents in any one year (no credit cliff)", max(abs(b - a) for a, b in zip(ret, ret[1:])) < 0.75, f"largest step {max(abs(b - a) for a, b in zip(ret, ret[1:])):.2f}")

# --- HI-2, the monthly history run
MO = run.history.monthly({k: m.WORLD[k] for k in ("fuelSpread", "coalVom", "emCal")})
ok("HI-2: 72 months, 2019-2024, each with measured CO2 and prices", len(MO) == 72 and all(r["measured_co2"] > 0 and r["gas_coal_ratio"] > 0 for r in MO))
co2 = run.history.mer_series(run.history.MER_MONTHLY["co2"], "CLEIEUS")
ok("HI-2: January 2021 coal power CO2 read from the saved EIA text (82.018 Mt)", co2[(2021, 1)] == 82.018)
ok("HI-2 is reported and HI-1 scores every year", B["HI-2"]["result"] == "reported" and "leaving out" in B["HI-1"]["model"], B["HI-1"]["model"])

# --- carbon-capture retrofits (engine option retro): off in the plan's runs; traced inputs; the sensitivities behave
ipm = open(os.path.join(data.TEXT, "m4-epa-ipm-2023-ch6-ccs-retrofit.txt"), encoding="utf-8").read()
ok("retrofits: EPA's coal capital ($2,506/kW) and heat-rate penalty (44.25%) are in the saved IPM text", "2,506" in ipm and "44.25" in ipm)
ok("retrofits: off in the decided set's runs (scale 0) and in the legacy reproduction", m.WORLD["retro"] is None and run.LEGACY_WORLD["retro"] is None)
ok("retrofits: at the research-based limits none pays under the plan's price, so retro1 equals the decided set",
   E["retro1"][2050]["retroStarted"] == 0 and abs(E["retro1"][2050]["ghgNet"] - E["decided"][2050]["ghgNet"]) < 1e-6)
ok("retrofits: at design capture and twice the limits, gas retrofits come online by 2050 and capture CO2",
   E["retro_hi"][2050]["retroGas"] > 0 and E["retro_hi"][2050]["retroCapt"] > 0, f"{E['retro_hi'][2050]['retroGas']:.0f} GW, {E['retro_hi'][2050]['retroCapt']:.0f} Mt")
ok("retrofits: on EPS's terms the price-only run cuts more by 2035 than without them (EP-3)",
   E["b_eps1_retro"][2035]["ghgNet"] < E["b_eps1"][2035]["ghgNet"])

# --- Espen's EPS runs of the plan's settings (EP-1, EP-2)
ep = data.eps_p2050()
ok("EPS runs: both runs start at the current-policies 2025 total", ep["run1_price"][2025] == ep["run2_package"][2025] == data.eps_runs()["current_policies"][2025])
ok("EPS runs: the package cuts more than the price alone from 2030", all(ep["run2_package"][y] < ep["run1_price"][y] for y in range(2030, 2051)))
ok("EP-1 and EP-2 are reported", B["EP-1"]["result"] == B["EP-2"]["result"] == "reported")
eg = data.eps_generation()
ok("EPS generation: three runs, 2025-2050, the same 2025 total", sorted(eg) == ["current_policies", "run1_price", "run2_package"] and all(len(eg[r]) == 26 for r in eg)
   and abs(eg["run1_price"][2025]["total"] - eg["current_policies"][2025]["total"]) < 0.01)
ok("EPS generation: types add up to the total", all(abs(sum(v for k, v in eg[r][y].items() if k != "total") - eg[r][y]["total"]) < 0.05 for r in eg for y in eg[r]))
ok("EP-3 is reported", B["EP-3"]["result"] == "reported", B["EP-3"]["model"][:60])

# --- the design menu (menu.py): one-off runs start from a committed case and reproduce the named runs
import menu  # noqa: E402
mz = menu.main([], show=False)
ok("menu: no changes reproduces the decided set", mz["run"] == mz["base_run"])
m75 = menu.main(["--builder", "0.75"], show=False)["run"]
rs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")))["scenarios"]["bld_75"]
ok("menu: --builder 0.75 reproduces the committed bld_75 run", round(m75["co2_below_2005"][2035] / 100, 3) == round(rs["years"]["2035"]["below2005"], 3)
   and abs(m75["fy2030_39_bn"]["acp"] - rs["window_2030_39"]["acp"]) < 1)

tr = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "text", "m4-treasury-ota-wp115-carbon-tax-2017.txt")).read()
ok("PR-3: Treasury's figures are in the saved text", all(x in tr for x in ("$2,962 billion", "$2,221 billion", "6,261", "4,930", "non-compliance")))
ok("PR-3 is reported as a convention comparison", B["PR-3"]["result"] == "reported", B["PR-3"]["model"])

# --- 0.2.0: the demand world (demand_response.csv; engine options txDemand, dcLoad, dcElast, icCong, stCurt, vreCap). Off by default:
# the results of record above do not use them. Each mechanism is tested for direction, and the calibrated ones against their source.
import baaja_run as BR  # noqa: E402
csv_rows = list(__import__("csv").DictReader(open(os.path.join(HERE, "demand_response.csv"), encoding="utf-8")))
ok("demand_response.csv: every row has a basis, and low <= value <= high (or the reverse for negative elasticities)",
   all(r["basis"].strip() and (float(r["low"]) <= float(r["value"]) <= float(r["high"]) or float(r["low"]) >= float(r["value"]) >= float(r["high"])) for r in csv_rows))
dc = BR.dc_load()
ok("data centers: 2024, 2028 and 2030 are LBNL's 2025 update (192 TWh; reference 464 and 649)", abs(dc["2024"] - 192) < 0.01 and abs(dc["2028"] - 464) < 0.01 and abs(dc["2030"] - 649) < 0.01)
ok("data centers: 2030 adds 30-65 GW of average load over 2025 (Grid Strategies: analysts about 65 GW by 2030, utilities' 90 GW likely overstated)",
   30 <= (dc["2030"] - dc["2025"]) / 8.76 <= 65, f"{(dc['2030'] - dc['2025']) / 8.76:.0f} GW")
ok("data centers: the low and high paths bracket the central one in every year", all(BR.dc_load("low")[y] <= dc[y] <= BR.dc_load("high")[y] for y in dc))
L_, _o = m.scenarios()
_base, _dec = L_[0][2], L_[-1][2]
_stat = {str(y): v for y, v in BR.B.statutory_path().items()}
def _run(cases, world):
    cfg = m.config()
    return {k: {r["year"]: r for r in v} for k, v in m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=cfg["mcSeed"], world=dict(cfg["world"], **world), keep=["build"]))["cases"].items()}
W = dict(txDemand=BR.tx_demand(), **BR.demand_world())
o = _run([dict(id="a", policy=dict(_dec, permitPath=_stat), price=m.PRICE)], W)["a"]
o_hi = _run([dict(id="a", policy=dict(_dec, permitPath=_stat), price=m.PRICE)], dict(W, dcLoad={k: v * 1.5 for k, v in W["dcLoad"].items()}))["a"]
ok("data centers: more data-center load means more electricity and a lower clean share in 2035", o_hi[2035]["G"] > o[2035]["G"] and o_hi[2035]["cleanShare"] < o[2035]["cleanShare"])
o_cap = _run([dict(id="a", policy=dict(_dec, permitPath=_stat), price=m.PRICE)], dict(W, vreCap={k: v * 0.8 for k, v in W["vreCap"].items()}))["a"]
ok("build ceiling: a lower ceiling never builds more wind and solar, and lowers clean power in 2035",
   all(o_cap[y]["build"]["built"] <= W["vreCap"][str(y)] * 0.8 + 1e-6 for y in range(2026, 2050)) and o_cap[2035]["cleanShare"] < o[2035]["cleanShare"])
o_tx = _run([dict(id="a", policy=dict(_dec, permitPath=_stat), price=m.PRICE)], dict(W, txDemand=dict(W["txDemand"], r1=W["txDemand"]["r1"] * 1.5, capTx=None)))["a"]
ok("transmission: a higher response ceiling means no slower growth, and growth never passes the line ceiling in the central case",
   all(o_tx[y]["build"]["tx"] >= o[y]["build"]["tx"] - 1e-9 for y in range(2026, 2051)) and all(o[y]["build"]["tx"] <= W["txDemand"]["capTx"][str(y)] + 1e-9 for y in range(2027, 2051)))
oc = _run([dict(id="a", policy=dict(_base), price=None)], W)["a"]
oc_k = _run([dict(id="a", policy=dict(_base), price=None)], dict(W, icCong=dict(W["icCong"], k=0.0)))["a"]
ok("queue congestion: slower studies never connect more projects from the queue (current law, where the queue binds)",
   all(oc[y]["build"]["ready"] <= oc_k[y]["build"]["ready"] + 1e-6 for y in range(2027, 2051)))
# --- 0.2.1 (the Fable review): the ceiling against the measured 2026 build; siting on the pool of ready projects; the builder's new-line
# terms waiting for its first lines; next year's peak with data centers
cap26, m26 = BR.vre_cap()["2026"], BR.dv("ws_2026_jan_oct")
ok("build ceiling: 2026's ceiling is not below the measured 2026 build (EIA-860M: 28.8 GW in January-October, 59-70% of a year) and not far above it",
   m26 / BR.dv("ws_jan_oct_share", "high") <= cap26 <= 1.1 * m26 / BR.dv("ws_jan_oct_share", "low"), f"{cap26:.1f} GW against {m26 / BR.dv('ws_jan_oct_share', 'high'):.1f}-{m26 / BR.dv('ws_jan_oct_share', 'low'):.1f}")
ok("build ceiling: 0.2.0's form (cut by the siting share) sat below the measured 2026 pace", BR.vre_cap("value", 0, True, 0.07)["2026"] < m26 / BR.dv("ws_jan_oct_share", "high"))
ok("build ceiling: the siting share is not in the ceiling", BR.vre_cap()["2026"] == round(min(BR.dv("cap_equip_2025") * (1 + BR.dv("cap_equip_growth_2026_28")), BR.dv("cap_work_2025") * (1 + BR.dv("cap_work_growth_2026_29"))), 3))
ok("build ceiling: the central case never builds more than the ceiling", all(o[y]["build"]["built"] <= W["vreCap"][str(y)] + 1e-6 for y in range(2026, 2051)))
oc_s = _run([dict(id="a", policy=dict(_base), price=None)], dict(W, siteShare=None))["a"]
ok("siting: a rising siting share never leaves fewer ready projects (current law), and the first year is unchanged",
   all(oc[y]["build"]["ready"] >= oc_s[y]["build"]["ready"] - 1e-6 for y in range(2027, 2051)) and abs(oc[2026]["build"]["ready"] - oc_s[2026]["build"]["ready"]) / oc_s[2026]["build"]["ready"] < 0.02)
_hand = dict(BR.OFF, pmTx=2.0)
h_a = _run([dict(id="a", policy=dict(_dec, permitPath=_stat, gridStart=2031), price=m.PRICE)], _hand)["a"]
h_b = _run([dict(id="a", policy=dict(_dec, permitPath=_stat, gridStart=2031, gridLines=2038), price=m.PRICE)], _hand)["a"]
ok("builder's lines: with gridLines, transmission growth before the lines arrive is never higher, and converges once they are in (hand-set run)",
   all(h_b[y]["build"]["tx"] <= h_a[y]["build"]["tx"] + 1e-9 for y in range(2026, 2051)) and h_b[2033]["build"]["tx"] < h_a[2033]["build"]["tx"] and abs(h_b[2050]["build"]["tx"] - h_a[2050]["build"]["tx"]) < 0.05)
ok("builder's lines: the builder's connection access in existing rights-of-way still starts with the builder", h_b[2033]["build"]["grid"] > _run([dict(id="a", policy=dict({k: v for k, v in _dec.items() if k != "grid"}, permitPath=_stat), price=m.PRICE)], _hand)["a"][2033]["build"]["grid"])
o_dc0 = _run([dict(id="a", policy=dict(_dec, permitPath=_stat), price=m.PRICE)], dict(W, dcLoad=None))["a"]
ok("peak: with data-center growth the model plans at least as much firm capacity (turbines and storage) by 2030", o[2030]["cap"]["ct"] + o[2030]["cap"]["stor"] >= o_dc0[2030]["cap"]["ct"] + o_dc0[2030]["cap"]["stor"])
R = json.load(open(os.path.join(HERE, "baaja_results.json")))
c = R["checks"]
ok("results: the plan's 2035 clean power lies inside its own build-constraint range, and the 0.2.0 reference is below it",
   R["cases"]["decided_L_caplow"]["clean_share"]["2035"] < R["cases"]["decided_L"]["clean_share"]["2035"] < R["cases"]["decided_L_caphigh"]["clean_share"]["2035"]
   and R["cases"]["decided_L_sited"]["clean_share"]["2035"] < R["cases"]["decided_L_noprod"]["clean_share"]["2035"] < R["cases"]["decided_L"]["clean_share"]["2035"])
ok("RFF check: BAAJA at full strength adds 25-40% to transmission by 2041 at RFF-like high demand (RFF: about 30%)", 0.25 <= c["rff_2041"]["model_high_demand"] <= 0.40, f"{c['rff_2041']['model_high_demand']:+.0%}")
ok("NTP check: current law with BAAJA at high load reaches 1.8-2.8 times the 2020 transmission system by 2050 (NTP, mid demand: 2.1-2.6; NTP's mid demand grows faster than this model's central, which reaches about 1.7: see the design note)",
   1.8 <= c["ntp_2050"]["model_current_law_high_demand"] <= 2.8, f"{c['ntp_2050']['model_current_law_high_demand']:.2f}; central {c['ntp_2050']['model_current_law_with_baaja']:.2f}")
ok("history check: the plan's peak line build never passes the 2013 record (3,980 miles)", max(c["build_2013_15"]["model_plan_peak_E"], c["build_2013_15"]["model_plan_peak_L"]) <= 3980 + 1)
ok("baaja_results are current (python3 models/tools/energy/baaja_run.py --check)", subprocess.run([sys.executable, os.path.join(HERE, "baaja_run.py"), "--check"], capture_output=True).returncode == 0)

# 0.2.2: the builder's spending follows gridStart (Codex on #588); without gridStart it runs 2030-39 as in the results of record.
# Isolated by running each case again with the builder's spending set to zero; other credits move by up to about $0.1B through small knock-on effects.
_cases = [dict(id="a", policy=dict(_dec), price=m.PRICE), dict(id="a0", policy=dict(_dec), price=m.PRICE, world={"gpCost": 0}),
          dict(id="b", policy=dict(_dec, gridStart=2031), price=m.PRICE), dict(id="b0", policy=dict(_dec, gridStart=2031), price=m.PRICE, world={"gpCost": 0})]
_gs = _run(_cases, {})
_sp = lambda k, y: _gs[k][y]["credits"] - _gs[k + "0"][y]["credits"]
_c = m.config()["world"]["gpCost"]
ok("builder spending: default paid 2030-39; with gridStart=2031 paid 2031-40 (the engine's $%.0fB a year in 2025 dollars)" % _c,
   abs(_sp("a", 2030) - _c) < 0.2 and abs(_sp("a", 2039) - _c) < 0.2 and abs(_sp("a", 2040)) < 0.2
   and abs(_sp("b", 2030)) < 0.2 and abs(_sp("b", 2031) - _c) < 0.2 and abs(_sp("b", 2040) - _c) < 0.2 and abs(_sp("b", 2041)) < 0.2,
   f"default 2030 {_sp('a', 2030):.1f}, 2040 {_sp('a', 2040):.1f}; gridStart 2031: 2030 {_sp('b', 2030):.1f}, 2031 {_sp('b', 2031):.1f}, 2041 {_sp('b', 2041):.1f}")

# 0.3.0: the plant credits come off the retail price once, and existing plants count toward the reserve (RF-053).
_v3 = _run([dict(id=k, policy=dict(_dec), price=m.PRICE, world=w) for k, w in
            [("on", {}), ("on_nogp", {"gpCost": 0}), ("off", {"creditsOnce": False}), ("off_nogp", {"creditsOnce": False, "gpCost": 0}), ("nobase", {"firmBase": 0})]], {})
_dp = lambda a, b, y: _v3[a][y]["retail"] - _v3[b][y]["retail"]
ok("credits once: the grid program's money, whose cost is in no retail price, no longer lowers the price (it did before 0.3.0)",
   abs(_dp("on", "on_nogp", 2035)) < 0.01 and _dp("off", "off_nogp", 2035) < -0.05, f"2035: now {_dp('on', 'on_nogp', 2035):+.3f}, before {_dp('off', 'off_nogp', 2035):+.3f} cents")
ok("credits once: the plan's price is higher than with the credits taken twice while plant credits are paid, and the same after they end",
   all(_dp("on", "off", y) > 0.2 for y in (2031, 2035)) and abs(_dp("on", "off", 2050)) < 0.05, ", ".join(f"{y} {_dp('on', 'off', y):+.2f}" for y in (2031, 2035, 2050)))
_b26 = {k: _v3[k][2026]["cap"]["stor"] for k in ("on", "nobase")}
ok("existing plants counted: batteries at the end of 2026 stay below the 63 GW due in fact; without them the engine built about twice that",
   _b26["on"] < 63 < 100 < _b26["nobase"], f"{_b26['on']:.0f} GW against {_b26['nobase']:.0f}")

# 0.4.0: BAAJA is in every case of the results of record, and the clean standard is charged on sales, not generation.
_cfg, _rec = m.config(), json.load(open(os.path.join(HERE, "results.json")))
ok("BAAJA: every case carries it, except the benchmark runs matched to outside models",
   all(c["policy"].get("permitPath") for c in _cfg["cases"] if not c["id"].startswith("b_")), str([c["id"] for c in _cfg["cases"] if not c["policy"].get("permitPath")]))
ok("clean standard: the law's 80% and 100% of sales are 73.7% and 92.1% of generation",
   abs(m.CES["target"] - 0.8 * m.a("ces_sales_ratio")) < 1e-9 and abs(m.CES["target2"] - m.a("ces_sales_ratio")) < 1e-9 and m.CES_LAW["target"] == 0.8 and m.CES_LAW["target2"] == 1.0)
_acp = {k: _rec["scenarios"][k]["window_2030_39"]["acp"] for k in ("decided_fast", "decided", "decided_slow")}
ok("clean standard: slower building means higher payments (fast, central, slow)", _acp["decided_fast"] <= _acp["decided"] < _acp["decided_slow"], str(_acp))
ok("clean standard: no payment in a year when clean power meets the target", all(v == 0 for y, v in _rec["provisions"]["CLI-3A.02"]["by_year"].items() if int(y) >= 2040))

# --- factories grow by degrees (0.5.0, kSmooth): a small change elsewhere can't move wind building onto another track
import coal_owners as co  # noqa: E402
_dcase = {k: v for k, v in next(c for c in m.config()["cases"] if c["id"] == "decided").items() if k not in ("mc", "households")}
def _kept(share):   # the decided set if owners kept this share of announced coal closings under the hold orders
    w = dict(m.config()["world"], coalUnits=co.world(m.A, annEarly=share))
    r = {x["year"]: x for x in m.run_engine(dict(cases=[_dcase], mcDraws=0, mcSeed=1, world=w))["cases"]["decided"]}
    return r[2040]["cap"]["wind"]
_w = [_kept(x / 10) for x in range(5, 10)]
ok("factories: wind built by 2040 moves smoothly with the coal closings kept", max(abs(b - a) for a, b in zip(_w, _w[1:])) < 0.01 * _w[0], str([round(x, 1) for x in _w]))

# --- solar is charged for the batteries built with it (0.6.0, battShare)
def _brun(**w):
    return {x["year"]: x for x in m.run_engine(dict(cases=[_dcase], mcDraws=0, mcSeed=1, world=dict(m.config()["world"], **w)))["cases"]["decided"]}
_cx = {"solar": 1350, "wind": 1900, "cc": 1400, "ct": 1000, "ccs": 3450, "stor": 1, "nuc": 8500}   # the engine's costs, with batteries nearly free
_b = {k: _brun(**w) for k, w in dict(off=dict(battShare=0), half=dict(battShare=0.5), on={}, cheap=dict(capex=_cx), cheapoff=dict(capex=_cx, battShare=0)).items()}
ok("batteries: the more of their cost solar is charged, the less solar is built", _b["off"][2050]["cap"]["solar"] > _b["half"][2050]["cap"]["solar"] > _b["on"][2050]["cap"]["solar"],
   str([round(_b[k][2050]["cap"]["solar"]) for k in ("off", "half", "on")]))
ok("batteries: when they cost less than the backup they give, solar is charged nothing", all(abs(_b["cheap"][y]["cap"]["solar"] - _b["cheapoff"][y]["cap"]["solar"]) < 1e-6 for y in (2035, 2050)))

# --- turbine factories and wind developers grow with demand (0.7.0, makers), and solar can take up demand wind can't meet (fillIn)
import makers as mk  # noqa: E402
_ids = {c["id"]: {k: v for k, v in c.items() if k not in ("mc", "households")} for c in m.config()["cases"]}
def _mrun(**cs):   # name=(case, world settings)
    todo = [dict(_ids[c], id=n, world=dict(_ids[c].get("world", {}), **w)) for n, (c, w) in cs.items()]
    return {k: {x["year"]: x for x in v} for k, v in m.run_engine(dict(cases=todo, mcDraws=0, mcSeed=1, world=m.config()["world"], keep=["build"]))["cases"].items()}
_mw = m.config()["world"]["makers"]
def _mset(**ch):   # the makers' settings with some rows changed, as chain__key=value
    w = json.loads(json.dumps(_mw))
    for k, v in ch.items(): c, r = k.split("__"); w[c][r] = v
    return dict(makers=w)
_mr = _mrun(on=("decided", {"fillIn": 0}), fixed=("decided", {"makers": None, "fillIn": 0}), slow=("decided", {"makers": mk.world(m.A, slow=True), "fillIn": 0}), late=("decided", dict(_mset(wind__lead=3), fillIn=0)), none=("decided", dict(_mset(wind__response=0), fillIn=0)),
            cl=("cl", {}), clf=("cl", {"makers": None}), clb=("cl", {"fillIn": 0}), fill=("decided", {"fillIn": 1}), slowfill=("decided", {"makers": mk.world(m.A, slow=True), "fillIn": 1}))
_wd = lambda k, y: _mr[k][y]["build"]["wind"]
_mkrows = m.run_engine(dict(cases=[dict([c for c in m.config()["cases"] if c["id"] == "decided"][0], mc=None, households=None)], mcDraws=0, mcSeed=1, world=m.config()["world"]))["cases"]["decided"]
_mk = {int(r["year"]): r["cap"]["mk"]["wind"]["K"] for r in _mkrows if "mk" in r["cap"]}   # 2025, the start, has none
ok("factories: each year records its own factory capacity (Codex on #824)", len({round(v, 3) for v in _mk.values()}) > 10 and _mk[2035] > 1.5 * _mk[2027], str({y: round(_mk[y], 1) for y in (2027, 2035, 2050)}))
ok("factories: under the plan, more wind is built when makers answer demand than at a fixed rate, and less when they are slow", _wd("slow", 2035) < _wd("fixed", 2035) < _wd("on", 2035), str([round(_wd(k, 2035), 1) for k in ("slow", "fixed", "on")]))
ok("factories: a longer wait for new plants, or no response at all, means less wind in 2035", _wd("none", 2035) < _wd("late", 2035) < _wd("on", 2035), str([round(_wd(k, 2035), 1) for k in ("none", "late", "on")]))
ok("factories: with no response, wind never passes what today's plants make when stretched", all(_wd("none", y) <= _mw["wind"]["start"] / 1000 * (1 + _mw["wind"]["stretch"]) + 1e-6 for y in range(2030, 2051)))
ok("factories: current law doesn't move, because investors there want less wind than can be built", all(abs(_mr["cl"][y][k] - _mr[o][y][k]) < 1e-9 for o in ("clf", "clb") for y in range(2026, 2051) for k in ("cleanShare", "ghgNet")))
ok("solar fills in: when factories are slow, solar takes up demand wind can't meet, and total building rises", all(_mr["slowfill"][y]["build"]["built"] > _mr["slow"][y]["build"]["built"] + 5 for y in (2033, 2035)) and _wd("slowfill", 2035) <= _wd("slow", 2035) + 0.1,
   str([round(_mr[k][2035]["build"]["built"], 1) for k in ("slow", "slowfill")]))

# --- line workers limit the grid, and building crews train from 2029 (0.8.0, memo 14)
import line_workers as lw  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "delivery"))
import delivery_model as _DM, demand_world as _DW  # noqa: E402
_ad = lw.added(m.A); _lc = lw.world(m.A)
ok("line workers: the training path reaches the goal in the goal year and holds there", abs(_ad[2036] - m.a("line_worker_goal")) < 1e-9 and abs(_ad[2045] - _ad[2036]) < 1e-9 and all(_ad[y] < _ad[y + 1] for y in range(2029, 2036)))
_pt = 100 * (((lw.trend(2036) + _ad[2036]) / lw.trend(2028)) ** (1 / 8) - (145.5 / 131.9) ** 0.1)
with _DW._Swap(_DM, params={"ceiling_pts_line_workers": ("value", _pt), "supply_start_line_workers": ("value", 2029)}):
    _dmf = {y: _DM.feasible("line_workers", y, "central") for y in range(2029, 2037)}
ok("line workers: the path is the delivery model's own at the same yearly growth", all(abs(_dmf[y] - _ad[y]) < 0.01 for y in _dmf), f"{_pt:.2f} points a year above trend")
ok("line workers: today's grid spending is the delivery model's", m.a("line_worker_grid_bn") == _DW.TX_BASE_CAPEX_BN)
_lr = _mrun(on=("decided", {}), free=("lines_free", {}), less=("lines_45", {}), late=("crews_2030", {}), cl=("cl", {}), cll=("cl", {"lineCrew": _lc}))
ok("line workers: the grid never grows faster than they can build", all(_lr["on"][y]["build"]["tx"] <= _lc[str(y)] * _lr["on"][2026]["build"]["tx"] + 1e-6 for y in range(2030, 2051)))
ok("line workers: fewer of them means less wind and solar and less clean power in 2035", _lr["less"][2035]["build"]["built"] < _lr["on"][2035]["build"]["built"] < _lr["free"][2035]["build"]["built"] and _lr["less"][2035]["cleanShare"] < _lr["on"][2035]["cleanShare"],
   str([round(_lr[k][2035]["build"]["built"]) for k in ("less", "on", "free")]))
ok("line workers: current law builds no more grid than the plan's workers could, so leaving the limit off it changes nothing", all(abs(_lr["cl"][y]["cleanShare"] - _lr["cll"][y]["cleanShare"]) < 1e-9 for y in range(2026, 2051)))
ok("building crews: training from 2029 builds more by 2030 than training from 2030, and nothing changes before 2029", _lr["on"][2030]["build"]["built"] > _lr["late"][2030]["build"]["built"] + 1 and all(abs(_lr["on"][y]["build"]["built"] - _lr["late"][y]["build"]["built"]) < 1e-9 for y in range(2026, 2029)))

# --- switching coal units to gas: its costs reach the owner's decision and yearly power costs (Codex on #798)
def _drun(**w):
    return {x["year"]: x for x in m.run_engine(dict(cases=[_dcase], mcDraws=0, mcSeed=1, world=dict(m.config()["world"], **w), keep=["coalOwners"]))["cases"]["decided"]}
def _sw(r): return sum((r[y].get("coalOwners") or {}).get("converted", 0) for y in r)
def _dcost(a, b, y): return (b[y]["retail"] - a[y]["retail"]) * a[y]["G"] / 100   # $ billion a year: cents times TWh
_cu = co.world(m.A); _b0 = _drun(coalUnits=_cu); _gw = _sw(_b0)
# $1,000 more a kW for every gas line, with a grant to the owner of the same amount: the same switches, dearer by a known capital cost
_pp = lambda d: [dict(u, pipe=(u["pipe"] if u["pipe"] is not None else m.a("coal_conv_pipe")) + d) for u in _cu["units"]]
_p0, _p1 = _drun(coalUnits=dict(units=_pp(0), rules=_cu["rules"])), _drun(coalUnits=dict(units=_pp(1000), rules=dict(_cu["rules"], convSubsidy=1000 * m.a("coal_infl_2022"))))
_sh = _dcost(_p0, _p1, 2041) / (_sw(_p0) * 1.1)
ok("gas switching: its capital reaches yearly power costs at 5-12% a year, not all at once", abs(_sw(_p0) - _sw(_p1)) < 1 and 0.05 < _sh < 0.12, f"{_sh:.3f}, {_sw(_p0):.1f} and {_sw(_p1):.1f} GW")
# $100 more coal upkeep a kW: with all coal gone, the only plants still paying it are those that switched, at two thirds
_fom = dict(solar=19, wind=33, cc=15, ct=9, ccs=34, stor=46, nuc=150, coal=50); _f1 = _drun(coalUnits=_cu, fom=dict(_fom, coal=150)); _nc = dict(_cu, rules=dict(_cu["rules"], convert=False))
_up = (_dcost(_b0, _f1, 2041) - _dcost(_drun(coalUnits=_nc), _drun(coalUnits=_nc, fom=dict(_fom, coal=150)), 2041)) / (_gw * 0.1)
ok("gas switching: a switched plant keeps two thirds of its upkeep in power costs", 0.45 < _up < 0.9, f"{_up:.2f}")
# one 500 MW unit, power at $60 whenever it runs: the clean standard's price lowers what a switched plant earns
_js = """const M=require(process.argv[1]),R=JSON.parse(process.argv[2]),w=Object.assign({},M.WORLD);const f=lam=>{const U=[{mw:500,hr:10.5,fuel:2.4,ef:0.095,y0:1980,fgd:1,kind:'utility',pipe:50}];
M.coalOwners(U,R,{y:2033,d:{firm:1000,bands:Array(40).fill(60)},P5:0,lam,w,need:1000,firmBase:0,kNew:100,rule:null,refi:false,room:1});return U[0].convNet};console.log(JSON.stringify([f(0),f(10)]))"""
_n = json.loads(subprocess.run(["node", "-e", _js, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine", "cfd-model.js"), json.dumps(_cu["rules"])], check=True, capture_output=True, text=True).stdout)
ok("gas switching: the owner counts the clean standard's price on the plant's gas power", _n[0] - _n[1] > 50, f"{_n}")
# the same unit with firm capacity worth $0 and $100 a kW: coal and a switched plant both earn it on the share that counts as firm
_js2 = _js.replace("const f=lam=>", "const f=kNew=>").replace("lam,w,", "lam:0,w,").replace("kNew:100", "kNew").replace("return U[0].convNet", "return [U[0].margin,U[0].convNet]").replace("f(0),f(10)", "f(0),f(100)")
_c = json.loads(subprocess.run(["node", "-e", _js2, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine", "cfd-model.js"), json.dumps(_cu["rules"])], check=True, capture_output=True, text=True).stdout)
_dc, _dg = _c[1][0] - _c[0][0], _c[1][1] - _c[0][1]
ok("firm capacity's value: a coal unit and a switched one are paid on the same share", abs(_dc - _dg) < 0.01 and abs(_dc - 100 * m.a("coal_avail")) < 0.01, f"{_dc:.1f} and {_dg:.1f} of $100")

# a switched unit runs as the plant its owner weighed, not as a new turbine (Codex on #798)
_js3 = """const M=require(process.argv[1]),w=Object.assign({},M.WORLD),S=g=>Object.assign({},w.cap,{coal:0,cg:g,cgHr:11,windE:w.cap.wind*w.cf.wind*8.76,solE:w.cap.solar*w.cf.solar*8.76});
const a=M.dispatch(S(0),4400,50,w,2033),b=M.dispatch(S(10),4400,50,w,2033),t=b.T.filter(x=>x.k==='cg');
console.log(JSON.stringify({firm:b.firm-a.firm,gw:t.reduce((q,x)=>q+x.gw,0),hr:t[0].hr,vc:t.reduce((q,x)=>q+x.vc,0)/t.length,want:11*(w.gasPower+50*t[0].ef/11)+w.coalVom*0.75}))"""
_d = json.loads(subprocess.run(["node", "-e", _js3, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine", "cfd-model.js")], check=True, capture_output=True, text=True).stdout)
ok("gas switching: 10 GW switched adds 8 GW of firm capacity and runs at its own heat rate and cost", abs(_d["firm"] - 8) < 1e-6 and abs(_d["gw"] - 8) < 1e-6 and _d["hr"] == 11 and abs(_d["vc"] - _d["want"]) < 0.01, f"{_d}")
ok("gas switching: every switched unit stays on the books as its own plant type", abs(_b0[2041]["cap"]["cg"] - _gw) < 0.01 and 10 < _b0[2041]["cap"]["cgHr"] < 13, f"{_b0[2041]['cap']['cg']:.1f} GW, heat rate {_b0[2041]['cap']['cgHr']:.2f}")
_ge = {x["year"]: x for x in m.run_engine(dict(cases=[dict(_dcase, policy=dict(_dcase["policy"], gasEnd=2045))], mcDraws=0, mcSeed=1, world=dict(m.config()["world"], coalUnits=_cu)))["cases"]["decided"]}
ok("gas switching: where a policy ends their gas in 2045, they close then", _ge[2044]["cap"]["cg"] > 1 and _ge[2045]["cap"]["cg"] == 0, f"{_ge[2044]['cap']['cg']:.1f} GW in 2044")

# an owner's announced closing date holds for capacity already under notice for a later year (Codex on #798)
_js4 = """const M=require(process.argv[1]),R=Object.assign(JSON.parse(process.argv[2]),{annEarly:1,annKept:1}),w=Object.assign({},M.WORLD);
const U=[{mw:500,hr:10.5,fuel:2.4,ef:0.095,y0:1960,fgd:1,kind:'utility',pipe:50,close:2034,due:[[2034,250]]}];
const o=M.coalOwners(U,R,{y:2033,d:{firm:1000,bands:Array(40).fill(20)},P5:0,lam:0,w,need:1000,firmBase:0,kNew:100,rule:null,refi:false,room:1});console.log(JSON.stringify([o.closed,U[0].mw]))"""
_a = json.loads(subprocess.run(["node", "-e", _js4, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine", "cfd-model.js"), json.dumps(_cu["rules"])], check=True, capture_output=True, text=True).stdout)
ok("coal owners: a unit whose owner keeps the announced date closes whole on it, notices for later years included", abs(_a[0] - 0.5) < 1e-9 and _a[1] < 1e-6, f"{_a}")
# the owners' list and the fleet total are the same coal, in every year and in the case with the most retrofits
_all = dict(json.loads(json.dumps(m.config())), mcDraws=0, keep=["coalOwners"])
_all["cases"] = [{k: v for k, v in c.items() if k not in ("mc", "households")} for c in _all["cases"] if c["id"] in ("cl", "decided", "retro_hi_rcredit")]
_gap = {i: max(abs(q["coalOwners"]["open"] - q["cap"]["coal"]) for q in v if q.get("coalOwners")) for i, v in m.run_engine(_all)["cases"].items()}
ok("coal owners: their units add up to the fleet every year", len(_gap) == 3 and max(_gap.values()) < 1e-6, f"{_gap}")

print(f"{len(fails)} FAILED: {fails}" if fails else "energy model: all passed")
sys.exit(1 if fails else 0)
