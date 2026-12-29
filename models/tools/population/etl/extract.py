"""Write data/ from the working files of the session that built the model.

This is a record of how data/ was made, not a rebuild from raw downloads: SRC holds that
session's intermediate files, which are not in the repository. DATA-REGISTER.md names the raw sources.
Usage: python3 etl/extract.py SRC
"""
import pathlib, pickle, sys
import numpy as np
import pandas as pd

SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parents[1] / "data"
m = pickle.load(open(SRC / "out/model.pkl", "rb")); o = pickle.load(open(SRC / "out/official.pkl", "rb"))
B = pd.read_pickle(SRC / "out/B.pkl"); _, NM, ST = pickle.load(open(SRC / "out/geo.pkl", "rb"))
F = B.index; w = lambda d, n: d.to_csv(OUT / n, lineterminator="\n")
C = pd.DataFrame({"name": [NM[f] for f in F], "state": [ST[f[:2]] for f in F], "people_2020": B.p20.astype(float), "people_2024": B.p24.astype(float)}, index=F)
for k, n in ((0, "hauer"), (1, "usfs"), (2, "epa")):
    for y in (2030, 2040, 2050, 2060, 2070): C[f"{n}_{y}"] = np.exp(m["L"][k][y])
C["fema_loss_per_person"] = m["loss"]["d"]; C["gulf_atlantic_coast"] = m["coast"].astype(int); C["wildfire_top_tenth"] = m["fire"].astype(int)
C["days_over_95f"] = m["heat"].h1; C["tribal_or_small"] = m["trib"].astype(int)
for n in (50, 70):
    C[f"served_official_draft_{n}"] = [int(f in o[n, "served"]) for f in F]
    C[f"served_maximum_{n}"] = m["srv"][2050 if n == 50 else 2070].astype(int)
L = pd.read_csv(SRC / "page/counties.csv", dtype={"fips": str}).set_index("fips")
C["arrivals_per_10m"] = L.im.reindex(F); C.index.name = "fips"; w(C, "counties.csv")
for y in (24, 30, 40, 50): assert L[f"ph{y}"].notna().all()
H = L[[f"ph{y}" for y in (24, 30, 40, 50)]].copy(); H.columns = [f"people_per_home_20{y}" for y in (24, 30, 40, 50)]; w(H, "people_per_home.csv")
M = m["M"].stack(); M = M[M > 0].rename("movers").rename_axis(["from_state", "to_county"]); w(M, "moves.csv")
u = pd.read_csv(SRC / "src/uva26.csv", dtype={"f": str}).set_index("f"); u.index.name = "state_fips"; w(u, "states.csv")
S = o["Q"][["station", "lat", "lon", "service", "opens", "part", "f"]].rename(columns={"part": "source_line", "f": "fips"}); S.to_csv(OUT / "official_draft_stations.csv", index=False, lineterminator="\n")
