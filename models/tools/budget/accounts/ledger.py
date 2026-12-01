#!/usr/bin/env python3
"""ledger.py: loader for the account-level federal budget ledger (R24.2).

Role: the one way other code reads models/data/budget/accounts/. Status: first build (R24.2).
Standard library only.

  lines(kind=None, status=None)   ledger.csv as dicts; values in line["values"] = {year: millions}
  plan_lines(kind=None)           policy-layer.csv the same way (the booked plan, itemized)
  long_rows(lines)                one record per line and fiscal year: the schema's long form
  total(lines, by=None)           {year: millions}, or {(key, year): millions} grouped by a column
  account_key(line)               "075-0512:mandatory": the federal account and BEA category, the key
                                  that joins OMB's history to CBO's projection
  groups()                        groups.csv: labeled groupings of accounts (program views, option C)

Units: millions of nominal dollars by federal fiscal year (the files' `unit` column). Outlays are
positive and offsetting receipts negative; receipts are positive. Bridges and unallocated plan
lines carry residual_flag "1" and are never spread over accounts.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
DIR = os.environ.get("P2050_LEDGER_DIR") or os.path.join(ROOT, "models", "data", "budget", "accounts")
# P2050_LEDGER_DIR: read a freshly built ledger (run-all.sh builds into build/accounts first).
# The hand-written files (groups.csv, policy-accounts.csv) are always read from the committed folder.
HAND = os.path.join(ROOT, "models", "data", "budget", "accounts")

_cache = {}


def _read(name, path=None):
    path = path or os.path.join(DIR, name)
    if path not in _cache:
        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            r["values"] = {int(k[2:]): float(v) for k, v in r.items()
                           if k.startswith("FY") and k[2:].isdigit() and v != ""}
        _cache[path] = rows
    return _cache[path]


def lines(kind=None, status=None, path=None):
    return [r for r in _read("ledger.csv", path) if kind in (None, r["kind"]) and status in (None, r["status"])]


def plan_lines(kind=None, path=None):
    return [r for r in _read("policy-layer.csv", path) if kind in (None, r["kind"])]


def reconciliation(path=None):
    with open(path or os.path.join(DIR, "reconciliation.csv"), newline="") as f:
        return list(csv.DictReader(f))


def groups(path=None):
    with open(path or os.path.join(HAND, "groups.csv"), newline="") as f:
        return list(csv.DictReader(f))


def long_rows(rows):
    """The schema's long form: one dict per line and year, with fiscal_year and value."""
    for r in rows:
        meta = {k: v for k, v in r.items() if not k.startswith("FY") and k != "values"}
        for y, v in sorted(r["values"].items()):
            yield dict(meta, fiscal_year=y, value=v)


def total(rows, by=None):
    out = {}
    for r in rows:
        for y, v in r["values"].items():
            k = y if by is None else (r[by], y)
            out[k] = out.get(k, 0.0) + v
    return out


def account_key(r):
    """Federal account plus BEA category; lines without a federal account (receipt pseudo-accounts,
    agency-level receipt rows) keep their own account id or line stem."""
    fa = r["federal_account"] or r["account_id"] or r["line_id"].rsplit("-", 1)[0]
    return "%s:%s" % (fa, r["bea_category"])
