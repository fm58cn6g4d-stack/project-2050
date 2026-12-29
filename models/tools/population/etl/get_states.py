"""Download UVA's state projections and write data/states.csv, which this repository doesn't carry.

    python3 models/tools/population/etl/get_states.py [--from FILE.xlsx]

The Weldon Cooper Center publishes the file with a citation but no license to pass it on, so each person
gets their own copy. data/states.csv is git-ignored: don't commit it. Plain Python, no packages.
"""
import argparse, hashlib, io, json, pathlib, re, sys, urllib.request, zipfile
import xml.etree.ElementTree as ET

DATA = pathlib.Path(__file__).resolve().parents[1] / "data"
PIN = json.loads((DATA / "states-source.json").read_text(encoding="utf-8"))
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def sha(b): return hashlib.sha256(b).hexdigest()


def table(blob):
    """The workbook's one sheet as rows of text."""
    z = zipfile.ZipFile(io.BytesIO(blob))
    words = ["".join(t.text or "" for t in si.iterfind(".//m:t", NS)) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iterfind(".//m:row", NS):
        out = {}
        for c in row.iterfind("m:c", NS):
            v = c.find("m:v", NS)
            if v is not None: out[re.match("[A-Z]+", c.get("r"))[0]] = words[int(v.text)] if c.get("t") == "s" else v.text
        yield out


def states(blob):
    rows = list(table(blob)); head = next(i for i, r in enumerate(rows) if r.get("A") == "FIPS"); cols = [k for k in rows[head] if k not in "AB"]
    lines = [",".join(["state_fips"] + [rows[head][k] for k in cols])]
    lines += [",".join([r["A"]] + [str(round(float(r[k]))) for k in cols]) for r in rows[head + 1:] if re.fullmatch(r"\d\d", r.get("A", "")) and r["A"] != "00"]
    return "\n".join(lines) + "\n"


def main():
    a = argparse.ArgumentParser(); a.add_argument("--from", dest="file", help="a copy already downloaded"); a = a.parse_args()
    if a.file: blob = pathlib.Path(a.file).read_bytes()
    else:
        with urllib.request.urlopen(PIN["url"], timeout=60) as r: blob = r.read()
    text = states(blob)
    if sha(text.encode()) != PIN["states_csv_sha256"]:
        print(f"The numbers in this file aren't the ones the model was built on (workbook {sha(blob)[:8]}, expected {PIN['workbook_sha256'][:8]}).\n"
              f"UVA may have revised it. Nothing was written. See {PIN['page']}"); return 1
    (DATA / "states.csv").write_text(text, encoding="utf-8", newline="\n"); print("data/states.csv written, the same numbers the model was built on"); return 0


if __name__ == "__main__": sys.exit(main())
