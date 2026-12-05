#!/usr/bin/env python3
"""mapping.py: checks a proposed row's account mapping file and promotes it into the policy layer when the row is booked.

Role: the coverage rule of the model-ledger contract (`CONTRACT.md` part 5; Espen, December 5: costs estimated now
must be "harmonized with the account record ... so we continue improving the amount of the projected budget costed
and covered in the scenario app and budget account model/explorer"). Every priced row, booked or proposed, names its
accounts, shares, program group and outcome. A proposed row's mapping lives in a companion file beside its memo,
named `*-accounts.csv`; `test_contract.py` checks every such file in `dossiers/`. Status: R24.3a, December 5, 2026.
Standard library only. It changes no adopted input and books nothing.

    python3 models/tools/budget/accounts/mapping.py check FILE [FILE ...]     # problems, or "ok"
    python3 models/tools/budget/accounts/mapping.py promote FILE              # the rows a booking PR adds

A mapping file has policy-accounts.csv's seven columns, then `group_id` and `outcome_id`:

    policy_id,kind,component,years,account_line,share,basis,group_id,outcome_id

- `account_line`: a CBO account line in the ledger (`CBO-...`, as `policy-accounts.csv` uses), a proposed new account
  in `new-accounts.csv` (`NEW-...`), a receipt category (`REC-REV_INDIVIDUAL` and the like), or `UNALLOCATED`, whose
  `basis` says why that part has no account yet;
- `share`: of the row (or of its `component`), in (0, 1]; the shares of one row add to at most 1, and a row whose
  shares add to less than 1 needs an `UNALLOCATED` line with its reason;
- `group_id`: a program group in `groups.csv`, or a new `PRG-` id that the booking PR adds to `groups.csv`;
- `outcome_id`: one or more outcomes from `charter/outcomes.md` (`OUT-01;OUT-05`). Both are required on every placed
  line and left blank on an `UNALLOCATED` one.

When the row is booked, the booking PR appends the file's first seven columns to `policy-accounts.csv` (with the
booked line's `policy_id`) and adds each account to its group in `groups.csv` where it is not a member yet
(`promote` prints both), and removes the companion file or marks it booked. The ledger then places the row's money.
"""
import collections, csv, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_ledger as BL   # noqa: E402
import ledger as L          # noqa: E402

COLUMNS = ["policy_id", "kind", "component", "years", "account_line", "share", "basis", "group_id", "outcome_id"]
POLICY_COLUMNS = COLUMNS[:7]
RECEIPT_CATEGORIES = {BL.REC_PREFIX + c.upper() for c in BL.D.CATS_REV}   # the adopted baseline's five


def outcomes():
    with open(os.path.join(L.ROOT, "charter", "outcomes.md")) as f:
        return set(re.findall(r"^\| (OUT-\d\d) \|", f.read(), re.M))


def targets():
    """{account_line: (agency account, BEA category)} for every CBO account line and proposed new account."""
    out = {}
    for ln in L.lines("outlay", "current_law_projection"):
        out[ln["line_id"][:-4]] = (ln["federal_account"], ln["bea_category"])
    for k, r in BL.read_new_accounts().items():
        out[k] = (k, r.get("bea_category", ""))
    return out


def files(root=None):
    """Every mapping file in dossiers/ (a `*-accounts.csv` whose header is the mapping header)."""
    out = []
    for p in sorted(glob.glob(os.path.join(root or os.path.join(L.ROOT, "dossiers"), "**", "*-accounts.csv"), recursive=True)):
        with open(p, newline="") as f:
            if next(csv.reader(f), None) == COLUMNS:
                out.append(p)
    return out


def check(path, tg=None, outs=None, groups=None):
    """The file's problems, as sentences (empty: the file is sound)."""
    tg = tg if tg is not None else targets()
    outs = outs if outs is not None else outcomes()
    groups = groups if groups is not None else {g["group_id"] for g in L.groups()}
    errs = []
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != COLUMNS:
            return ["%s: the header must be %s" % (path, ",".join(COLUMNS))]
        rows = list(rd)
    if not rows:
        errs.append("%s: no rows" % path)
    shares = collections.defaultdict(float)
    reasons = set()
    for i, r in enumerate(rows, 2):
        at = "%s:%d (%s)" % (os.path.basename(path), i, r["policy_id"])
        if not r["policy_id"]:
            errs.append(at + ": policy_id is blank")
        if r["kind"] not in ("outlay", "receipt"):
            errs.append(at + ": kind must be outlay or receipt")
        if not r["basis"].strip():
            errs.append(at + ": every line needs a basis (a source, a decision or a labeled assumption)")
        key = (r["policy_id"], r["kind"], r["component"], r["years"])
        if r["account_line"] == BL.UNALLOCATED:
            reasons.add(key)
            if r["group_id"] or r["outcome_id"] or r["share"]:
                errs.append(at + ": an UNALLOCATED line leaves share, group_id and outcome_id blank")
            continue
        acct = r["account_line"]
        if acct.startswith(BL.REC_PREFIX):
            if acct not in RECEIPT_CATEGORIES:
                errs.append(at + ": %s is not a receipt category" % acct)
            elif r["kind"] != "receipt":
                errs.append(at + ": an outlay goes on an account, not a receipt category")
        elif acct not in tg:
            errs.append(at + ": %s is neither a CBO account line in the ledger nor a proposed account in new-accounts.csv" % acct)
        elif r["kind"] == "receipt":
            errs.append(at + ": a receipt change goes on a receipt category (REC-...)")
        try:
            s = float(r["share"])
            if not 0 < s <= 1:
                raise ValueError
            shares[key] += s
        except ValueError:
            errs.append(at + ": share must be a number in (0, 1]")
        if not r["group_id"]:
            errs.append(at + ": group_id is blank (a program group in groups.csv, or a new PRG- id)")
        elif r["group_id"] not in groups and not r["group_id"].startswith("PRG-"):
            errs.append(at + ": %s is not a program group (a new one starts with PRG-)" % r["group_id"])
        oid = [o for o in r["outcome_id"].split(";") if o]
        if not oid:
            errs.append(at + ": outcome_id is blank (outcomes from charter/outcomes.md)")
        elif not set(oid) <= outs:
            errs.append(at + ": %s is not an outcome in charter/outcomes.md" % ";".join(sorted(set(oid) - outs)))
    for key, s in shares.items():
        if s > 1 + 1e-9:
            errs.append("%s: %s %s: shares add to %.4f, more than 1" % (os.path.basename(path), key[0], key[1], s))
        elif s < 1 - 1e-9 and key not in reasons:
            errs.append("%s: %s %s: shares add to %.4f; the rest needs an UNALLOCATED line with its reason"
                        % (os.path.basename(path), key[0], key[1], s))
    return errs


def promote(path):
    """(policy-accounts.csv rows, groups.csv rows) a booking PR adds for this file. A group row is written for each
    placed account not yet in its group, with the mapping's share of the account left to the booking PR to set."""
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    tg = targets()
    members = {(g["group_id"], g["federal_account"], g["bea_category"]) for g in L.groups()}
    labels = {g["group_id"]: (g["label"], g["outcome_id"]) for g in L.groups()}
    pol = [{k: r[k] for k in POLICY_COLUMNS} for r in rows]
    grp = []
    for r in rows:
        if r["account_line"] == BL.UNALLOCATED or r["account_line"].startswith(BL.REC_PREFIX):
            continue
        fa, bea = tg[r["account_line"]]
        if (r["group_id"], fa, bea) not in members:
            label, oid = labels.get(r["group_id"], ("(new group: name it)", r["outcome_id"]))
            grp.append({"group_id": r["group_id"], "label": label, "federal_account": fa, "bea_category": bea,
                        "share": "1", "outcome_id": oid, "basis": "From %s on booking: %s" % (os.path.basename(path), r["basis"])})
            members.add((r["group_id"], fa, bea))
    return pol, grp


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    if len(a) < 2 or a[0] not in ("check", "promote"):
        print(__doc__.split("\n\n")[1])
        return 2
    if a[0] == "check":
        tg, outs, groups = targets(), outcomes(), {g["group_id"] for g in L.groups()}
        errs = [e for p in a[1:] for e in check(p, tg, outs, groups)]
        print("\n".join(errs) if errs else "ok: %d mapping file(s)" % len(a[1:]))
        return 1 if errs else 0
    errs = check(a[1])
    if errs:
        print("\n".join(errs))
        return 1
    pol, grp = promote(a[1])
    w = csv.DictWriter(sys.stdout, POLICY_COLUMNS, lineterminator="\n")
    print("# append to models/data/budget/accounts/policy-accounts.csv")
    w.writerows(pol)
    print("# add to models/data/budget/accounts/groups.csv (set each share from its source)")
    csv.DictWriter(sys.stdout, ["group_id", "label", "federal_account", "bea_category", "share", "outcome_id", "basis"],
                   lineterminator="\n").writerows(grp)
    return 0


if __name__ == "__main__":
    sys.exit(main())
