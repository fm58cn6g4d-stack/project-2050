"""The coal fleet, unit by unit, and its owners' rule (engine options `lawYear`, `coalUnits`, `coalRefi`; MOD-energy 0.5.0).

Role: turns the grid simulator's coal unit list (`models/tools/grid/data/coal_units.csv`, from EIA-860M and EIA-923) and the `coal_*`
rows of `assumptions.csv` into the engine's settings. The rule itself is `coalOwners` in `engine/cfd-model.js`: each year each owner
compares earnings, at the carbon price it expects, with running and upkeep costs. `coal_history.py` fits the odds. Status: working.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
UNITS = os.path.normpath(os.path.join(HERE, "..", "grid", "data", "coal_units.csv"))
FLEET_2025 = 170.0   # GW, the engine's own 2025 coal fleet; the unit list is scaled to it so the 2025 calibration holds
MERCHANT = ("Independent power producer", "Industrial", "Commercial")
OFF_GRID = ("Industrial CHP", "Commercial CHP", "Industrial Non-CHP", "Commercial Non-CHP")


def units():
    """Units able to run, with their owner's kind. Factories' and campuses' own plants are left out, as in the grid simulator."""
    line = {(r["pid"], r["gid"]): r for r in csv.DictReader(open(os.path.join(HERE, "coal_gas_line.csv"), encoding="utf-8"))}   # EPA table 5-22, as the grid simulator prepared it
    out = []
    for r in csv.DictReader(open(UNITS, encoding="utf-8")):
        if r["Status"].startswith("(OS)") or r["sector"] in OFF_GRID:
            continue
        kind = "merchant" if r["owner"] in MERCHANT or r["sector"].startswith("IPP") else "iou" if r["owner"] == "Investor-owned utility" else "public"
        g = line.get((r["pid"], r["gid"]))
        out.append(dict(pipe=float(g["pipe_usd22_kw"]) if g and g["pipe_usd22_kw"] else None, canSwitch=not g or g["can_switch"] != "0", mw=float(r["mw"]), hr=float(r["hr"]), fuel=float(r["fuel_usd"]), ef=float(r["co2r"]), y0=int(float(r["y0"])), fgd=r["fgd"] == "True", kind=kind,
                        close=int(float(r["yr"])) if r["yr"] else None))
    f = FLEET_2025 * 1000 / sum(u["mw"] for u in out)
    return [dict(u, mw=round(u["mw"] * f, 3)) for u in out]


def rules(A, col="value", **over):
    """The rule's settings from `assumptions.csv` (A: key to value, low, high)."""
    v = lambda k: A["coal_" + k][col if col != "value" else "value"]
    return dict(dict(fomA=v("fom_run"), fomCapex=v("fom_capex"), fomAge=v("fom_age"), fomFgd=v("fom_scrubber"), infl=v("infl_2017"), infl22=v("infl_2022"),
                     avail=v("avail"), coalPower0=v("fuel_2025"), notice=int(v("notice")), holdUntil=int(v("hold_until")), annEarly=v("announced_early"), annDelay=int(v("announced_delay")), annKept=v("announced_kept"), tight=v("tight"),
                     capMax=v("cap_max"), capSlope=v("cap_slope"), capNorm=v("cap_norm"), marginNorm=v("margin_norm"), taper=v("taper"), b0=v("b0"),
                     bMerchant=v("b_merchant"), bSmall=v("b_small"), bAge=v("b_age"), bMargin=v("b_margin"), trend=v("trend"), most=v("most"), ramp=v("ramp"),
                     refiShift=v("refi_shift"), refiSwitch=True, convert=True, convCapex=v("conv_capex"), convPipe=v("conv_pipe"), convLife=v("conv_life"),
                     convRate=v("conv_rate"), ruleYear=2040), **over)


def world(A, col="value", **over):
    return dict(units=units(), rules=rules(A, col, **over))
