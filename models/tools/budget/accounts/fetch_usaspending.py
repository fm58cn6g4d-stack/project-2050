#!/usr/bin/env python3
"""fetch_usaspending.py: USASpending's account-level actuals, FY2017-2026, as a committed copy.

Role: downloads obligations and gross outlays by federal account (USASpending File A, rolled up from
Treasury Account Symbols by USASpending's API) and writes `usaspending-accounts.csv` beside the
ledger. Status: R24.2. Run by hand when a newer copy is wanted; nothing in the build calls it, so
builds never depend on a live host. Standard library only.

  python3 models/tools/budget/accounts/fetch_usaspending.py [--out FILE] [--years 2017-2026]

**These are not budget outlays.** USASpending's outlays are gross: they include intragovernmental
payments and are not net of offsetting collections or receipts (R24.1, "Risks": HHS FY2026 is
$2,954.9B gross against $2,003.8B net). The file is within-account detail and the most recent
recorded year; it never enters a ledger total. Source: `https://api.usaspending.gov/api/v2/`,
endpoints `references/toptier_agencies/` and `agency/{code}/federal_account/?fiscal_year=Y`
(US government work). Amounts in $ millions, to the $1,000.
"""
import argparse, concurrent.futures as cf, csv, datetime, io, json, os, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
OUT = os.path.join(ROOT, "models", "data", "budget", "accounts", "usaspending-accounts.csv")
API = "https://api.usaspending.gov/api/v2/"


def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "budget-ledger-fetch"}),
                                        timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001 - retried, then raised
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def agency_year(code, fy):
    rows, page = [], 1
    while True:
        d = get("%sagency/%s/federal_account/?fiscal_year=%d&limit=100&page=%d" % (API, code, fy, page))
        for r in d["results"]:
            rows.append((r["code"], r["name"], code, fy, r.get("obligated_amount") or 0.0,
                         r.get("gross_outlay_amount") or 0.0))
        if not d["page_metadata"].get("hasNext"):
            return rows
        page += 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--years", default="2017-2026")
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    agencies = [x["toptier_code"] for x in get(API + "references/toptier_agencies/")["results"]]
    jobs = [(c, y) for c in agencies for y in range(y0, y1 + 1)]
    out = {}
    with cf.ThreadPoolExecutor(4) as ex:
        for rows in ex.map(lambda j: agency_year(*j), jobs):
            for code, name, ag, fy, ob, go in rows:
                k = (code, fy)
                if k in out:   # one account listed under two agencies: keep one copy, never add
                    if (round(out[k][3], 2), round(out[k][4], 2)) != (round(ob, 2), round(go, 2)):
                        raise SystemExit("%s FY%d listed twice with different amounts" % k)
                    continue
                out[k] = (name, ag, fy, ob, go)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["federal_account", "fiscal_year", "obligations", "gross_outlays", "toptier_code", "name"])
    for (code, fy), (name, ag, _, ob, go) in sorted(out.items()):
        if abs(ob) < 500 and abs(go) < 500:     # under $1,000 both ways: nothing to show
            continue
        w.writerow([code, fy, "%.3f" % (ob / 1e6), "%.3f" % (go / 1e6), ag, name])
    with open(a.out, "w", newline="") as f:
        f.write(buf.getvalue())
    print("wrote %d account-years to %s (%s)" % (buf.getvalue().count("\n") - 1, a.out,
                                                  datetime.date.today().isoformat()))


if __name__ == "__main__":
    main()
