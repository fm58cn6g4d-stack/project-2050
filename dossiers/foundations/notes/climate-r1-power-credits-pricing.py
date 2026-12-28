"""Price Espen's climate answer 3 (December 22, 2026) on the energy model: R1 restores the power and storage credits (45Y, 48E)
for projects that begin construction after R1's enactment (about February 2029), a year before the booked start.

Role: the one-off runs behind `climate-r1-power-credits-pricing.md`. Status: a pricing check, not a result of record; it books
nothing and changes no committed file. Usage, from the repository root:

    python3 dossiers/foundations/notes/climate-r1-power-credits-pricing.py

How it works. The energy model (`models/tools/energy/`, MOD-energy) credits wind, solar and storage built from 2030 on, on the
decided step-down (CLI-1A.02). This script copies the engine into a temporary folder and changes one thing: the first build
year the power credits reach, from 2030 to 2029, at a share `f` of their value for 2029's builds (1 = every 2029 build credited;
less stands for the part of 2029's building that begins after R1's enactment and is finished within the year). What else the
engine ties to its credit bill stays at 2030, as booked: the transmission credit (an R3 add-on), the extra lines it prompts (crTx)
and the faster growth of suppliers' capacity the manufacturing credits bring (crK). Storage built in 2029 already has a 30% credit
under current law (EV-CLP-222), so only the part of the plan's credit above that counts. Both cases are the decided set (the results of record, `decided` in `model.py`),
without its Monte Carlo draws. The committed engine and its results are untouched.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ENERGY = os.path.join(ROOT, "models", "tools", "energy")
sys.path.insert(0, ENERGY)
import model as m  # noqa: E402

CS_OLD = "const CS = pol.credits && y + 1 >= 2030 ? w.crPowSched : null, yy1 = y + 1;"
CRC_OLD = "const crC = CS ? (yy1 <= CS.full ? 1 : yy1 <= CS.partEnd ? CS.part : 0) : crF, crS = CS ? (yy1 <= CS.firm ? 1 : 0) : crF;"
TX_OLD = "if (crNext) credNext += 9 * crC; // transmission investment credit"
LINES_OLD = "(crNext ? w.crTx : 0)"
SUPPLY_OLD = "const kg = crNext ? w.crK : 0,"
STOR_OLD = "credNext = (mS * cS0 * crItcF + (mSt * cSt0 * durF + mL * lCx) * crItcS) / 1000;"


def patched_engine(tmp, f_wind_solar, f_storage):
    """A copy of the energy engine whose power credits reach 2029's builds at the given shares."""
    os.makedirs(os.path.join(tmp, "energy", "engine"))
    os.makedirs(os.path.join(tmp, "carbon"))
    shutil.copy(os.path.join(ENERGY, "engine.js"), os.path.join(tmp, "energy", "engine.js"))
    shutil.copy(os.path.join(ROOT, "models", "tools", "carbon", "cfd-cex-2024.json"), os.path.join(tmp, "carbon"))
    for name in os.listdir(os.path.join(ENERGY, "engine")):
        shutil.copy(os.path.join(ENERGY, "engine", name), os.path.join(tmp, "energy", "engine", name))
    p = os.path.join(tmp, "energy", "engine", "cfd-model.js")
    src = open(p).read()
    for old in (CS_OLD, CRC_OLD, TX_OLD, LINES_OLD, SUPPLY_OLD, STOR_OLD):
        assert src.count(old) == 1, f"the engine has changed; this script needs updating: {old[:50]}"
    src = src.replace(CS_OLD, "const CS = pol.credits && y + 1 >= 2029 ? w.crPowSched : null, yy1 = y + 1;")
    src = src.replace(CRC_OLD, "const crC = CS ? (yy1 === 2029 ? %r : yy1 <= CS.full ? 1 : yy1 <= CS.partEnd ? CS.part : 0) : crF, "
                               "crS = CS ? (yy1 === 2029 ? %r : yy1 <= CS.firm ? 1 : 0) : crF;" % (f_wind_solar, f_storage))
    src = src.replace(TX_OLD, "if (crNext && y + 1 >= 2030) credNext += 9 * crC; // transmission investment credit (an R3 add-on: 2030 as booked)")
    # The engine's credit bill also moves new lines (crTx: the transmission credit) and suppliers' capacity (crK: the manufacturing
    # credits); those credits stay with R2 and R3, so 2029 gets neither
    src = src.replace(LINES_OLD, "(crNext && y + 1 >= 2030 ? w.crTx : 0)")
    src = src.replace(SUPPLY_OLD, "const kg = crNext && y + 1 >= 2030 ? w.crK : 0,")
    # storage already has a 30% credit under current law for 2029 builds (EV-CLP-222; the engine's stItc): the plan's cost is only
    # the part above it
    src = src.replace(STOR_OLD, "credNext = (mS * cS0 * crItcF + (mSt * cSt0 * durF + mL * lCx) * (yy1 === 2029 ? Math.max(0, crItcS - 0.3) "
                                ": crItcS)) / 1000;")
    open(p, "w").write(src)
    return os.path.join(tmp, "energy", "engine.js")


def run(engine_js, case):
    cfg = dict(cases=[case], mcDraws=0, mcSeed=1, world=m.config()["world"], keep=["creditsPower", "build"])
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(cfg, fh)
    try:
        out = subprocess.run(["node", engine_js, fh.name], check=True, capture_output=True, text=True).stdout
    finally:
        os.unlink(fh.name)
    return {r["year"]: r for r in json.loads(out)["cases"][case["id"]]}


def main():
    case = next(c for c in m.config()["cases"] if c["id"] == "decided")
    case = {k: v for k, v in case.items() if k not in ("mc", "households")}
    base = run(os.path.join(ENERGY, "engine.js"), case)
    variants = [("all 2029 builds (outer bound)", 1.0, 1.0), ("half of 2029's builds", 0.5, 0.5),
                ("a quarter of 2029's builds (central)", 0.25, 0.25), ("storage only, all 2029 builds", 0.0, 1.0)]
    years = list(range(2029, 2051))
    print("Credits in nominal $B by calendar year (the engine's rows are 2025 dollars; deflated as model.accounts() does).")
    print("Calendar 2029's credits are claimed on tax-year 2029 returns, so they are paid in FY2030.\n")
    res = {}
    for label, fws, fst in variants:
        with tempfile.TemporaryDirectory() as tmp:
            alt = run(patched_engine(tmp, fws, fst), case)
        d = {y: (alt[y]["credits"] - base[y]["credits"]) * m.defl(y) for y in years}
        dp = {y: (alt[y]["creditsPower"] - base[y]["creditsPower"]) * m.defl(y) for y in years}
        win = sum(d[y] for y in range(2029, 2039))     # calendar 2029-38 = FY2030-39: calendar year y is paid in FY y+1
        res[label] = dict(by_year={y: round(d[y], 2) for y in years}, power_by_year={y: round(dp[y], 2) for y in years},
                          fy2030_39=round(win, 1), fy2040=round(d[2039], 2), fy2041_50=round(sum(d[y] for y in range(2040, 2050)), 1),
                          clean_2030=(round(base[2030]["cleanShare"], 4), round(alt[2030]["cleanShare"], 4)),
                          clean_2035=(round(base[2035]["cleanShare"], 4), round(alt[2035]["cleanShare"], 4)),
                          ghg_2035=(round(base[2035]["ghgBelow2005"], 4), round(alt[2035]["ghgBelow2005"], 4)),
                          gen_ws_2029_2031={y: (round(base[y]["gen"].get("solar", 0) + base[y]["gen"].get("wind", 0), 1),
                                                round(alt[y]["gen"].get("solar", 0) + alt[y]["gen"].get("wind", 0), 1))
                                            for y in (2029, 2030, 2031)} if isinstance(base[2029].get("gen"), dict) else None,
                          retail_2030=(round(base[2030]["retail"], 3), round(alt[2030]["retail"], 3)))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
