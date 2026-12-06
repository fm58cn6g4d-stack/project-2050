#!/usr/bin/env python3
"""The indexation list: every dollar amount in the specified provisions, and whether the text ties it to prices.

Role: small fix 9 of Fable review 2b (`dossiers/foundations/notes/fable-2b-design.md`, 3.5 and part 5), the
first sizing step for risk RSK-11 (fixed-dollar promises lose value, or fixed thresholds reach more people than
intended). Status: current; a first pass by reading the text, not a legal review.

It reads the `parameters` text of every provision in `dossiers/**/provisions.json`, finds each dollar amount, and
classes it by the words nearest to it in the same sentence:

  indexed        the sentence ties the amount to prices, wages or another index
  not indexed    the sentence says the amount is fixed
  not stated     the sentence says neither; this is the list to review

Amounts in millions or billions are kept apart as "appropriation or total": a fixed appropriation also loses
value, but most such figures are cost estimates, not sums written into law.

Usage (from the repository root):
  python3 models/tools/indexation_list.py --csv FILE --page FILE     (the common rebuild does this)
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_OUT = 'dossiers/foundations/risk/indexation-list.csv'
PAGE_OUT = 'dossiers/foundations/risk/indexation-list.md'
COLUMNS = ['provision', 'dossier', 'amount', 'scale', 'class', 'sentence']
# a range such as "$1.5-3 billion" is one amount, so its shared magnitude is kept
AMOUNT = re.compile(r'\$\d[\d,]*(?:\.\d+)?(?:[-–]\d[\d,]*(?:\.\d+)?)?(?:\s?(?:million|billion|trillion)\b|[MBT]\b)?')
BIG = re.compile(r'(million|billion|trillion|[MBT])$')
LEAD = re.compile(r'\$(\d[\d,]*(?:\.\d+)?)')
TOTAL_FROM = 1_000_000  # an amount written in full ("$80,971,000,000") is a total from a million up
INDEXED = re.compile(r'\b(index(?:ed|ing|ation)?|adjusted (?:each year |annually )?for (?:inflation|prices)|CPI|chained|'
                     r'cost-of-living|(?:rises?|rising) with (?:prices|wages|inflation)|grows? with (?:prices|wages|inflation)|'
                     r'in (?:19|20)\d\d dollars|real terms|inflation-adjusted)\b', re.I)
FIXED = re.compile(r'\b(not indexed|unindexed|not adjusted|fixed in nominal|nominal dollars|nominal terms|stays? fixed)\b', re.I)
CLASSES = ('indexed', 'not indexed', 'not stated')


def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.;])\s+(?=[A-Z(])', text or '') if s.strip()]


def classify(sentence, start, end=None, nxt=None):
    """The class of the amount at sentence[start:end].

    Words after the amount, up to the next amount (`nxt`), speak about it first: "$50 not indexed, $70
    indexed from 2031". If that stretch says nothing, the nearest words in the whole sentence decide.
    """
    if end is not None:
        part = sentence[:nxt] if nxt is not None else sentence
        own = part[end:]
        if FIXED.search(own) or INDEXED.search(own):
            return classify(own, 0)
    best, cls = None, 'not stated'
    for pattern, name in ((FIXED, 'not indexed'), (INDEXED, 'indexed')):
        for m in pattern.finditer(sentence):
            # "not indexed" also matches INDEXED; the FIXED match starts earlier and wins a tie
            d = min(abs(m.start() - start), abs(m.end() - start))
            if best is None or d < best:
                best, cls = d, name
    if cls == 'not indexed' and planned_indexing_beyond(sentence, start):
        cls = 'indexed'
    return cls


PLANNED = re.compile(r'[^.;]{0,30}?\bfrom (?:\w+ )?(?:19|20)\d\d')


def planned_indexing_beyond(sentence, start):
    """True when a fixing phrase after the amount describes current law and a later phrase indexes it from a year.

    "The $20 and $65 exclusions, which are not indexed, indexed to prices from January 2030": the
    reform, not the description of today's law, decides the class.
    """
    fixed = [m for m in FIXED.finditer(sentence) if m.start() >= start]
    if not fixed:
        return False
    first_fixed = min(fixed, key=lambda m: m.start())
    for m in INDEXED.finditer(sentence):
        inside = any(f.start() <= m.start() < f.end() for f in FIXED.finditer(sentence))
        if not inside and m.start() > first_fixed.end() and PLANNED.match(sentence, m.end()):
            return True
    return False


# Words around an amount that make it a line people or projects cross, not a sum of money spent (RSK-11 is about
# thresholds): "above $50 million", "a project of $100,000,000 or more", "the 2025 law's $1,000,000 home equity
# limit". "not more than" and "up to" cap an appropriation, so they are not threshold words.
THRESHOLD_STRONG = re.compile(r'(?:\b(?:above|exceeding)|\b(?:threshold|limit|project|projects) of)\s+(?:about\s+)?$', re.I)
# weaker words also introduce estimates ("more than $4.1 billion", "under $1 billion a year"); they mark a threshold
# only for an amount written in full, the way a statute writes a line ("no project under $1,000,000,000")
THRESHOLD_WEAK = re.compile(r'(?<!not )\b(?:over|below|under|at least|not less than|more than|less than)\s+$', re.I)
THRESHOLD_AFTER = re.compile(r'\s*(?:or more|or less|and above|and up|home[- ]equity)\b', re.I)


def scale(amt, before='', after=''):
    """Thresholds stay with per-person amounts at any size; other amounts in millions and up are totals, whether
    written with a magnitude word or in full."""
    in_full = not BIG.search(amt)
    if (THRESHOLD_STRONG.search(before[-40:]) or THRESHOLD_AFTER.match(after)
            or (in_full and THRESHOLD_WEAK.search(before[-40:]))):
        return 'per person or threshold'
    if not in_full or float(LEAD.match(amt).group(1).replace(',', '')) >= TOTAL_FROM:
        return 'appropriation or total'
    return 'per person or threshold'


def rows_for(provision, dossier):
    out = []
    for s in sentences(provision.get('parameters')):
        found = list(AMOUNT.finditer(s))
        for k, m in enumerate(found):
            amt = m.group(0)
            nxt = found[k + 1].start() if k + 1 < len(found) else None
            out.append({'provision': provision['id'], 'dossier': dossier, 'amount': amt,
                        'scale': scale(amt, s[:m.start()], s[m.end():]),
                        'class': classify(s, m.start(), m.end(), nxt), 'sentence': s if len(s) <= 300 else s[:297] + '...'})
    return out


def collect(root=ROOT):
    rows = []
    for path in sorted((root / 'dossiers').rglob('provisions.json')):
        dossier = path.parent.relative_to(root / 'dossiers').as_posix()
        for p in json.loads(path.read_text(encoding='utf-8')):
            rows += rows_for(p, dossier)
    return rows


def csv_text(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, COLUMNS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def page(rows):
    small = [r for r in rows if r['scale'] == 'per person or threshold']
    big = [r for r in rows if r['scale'] != 'per person or threshold']
    count = lambda rs, c: sum(1 for r in rs if r['class'] == c)
    L = ['# The indexation list', '',
         'Role: every dollar amount in the specified provisions and whether its text ties it to prices; the first '
         'sizing step for risk `RSK-11` in the whole-plan risk register (`risk-register.md`). Status: current; '
         'generated by `models/tools/indexation_list.py` from the `parameters` text of each `provisions.json`. Do '
         'not edit it. It is a first pass by reading the words near each amount, not a legal review: "not stated" '
         'means the sentence does not say, not that the amount is fixed. The full list is `indexation-list.csv`.', '',
         '## The count', '',
         '| | Indexed | Not indexed | Not stated | All |', '| --- | ---: | ---: | ---: | ---: |',
         f'| Amounts per person, and thresholds | {count(small, "indexed")} | {count(small, "not indexed")} | '
         f'{count(small, "not stated")} | {len(small)} |',
         f'| Appropriations and totals (millions and up) | {count(big, "indexed")} | {count(big, "not indexed")} | '
         f'{count(big, "not stated")} | {len(big)} |', '',
         '## By dossier: amounts per person, and thresholds', '',
         '| Dossier | Indexed | Not indexed | Not stated |', '| --- | ---: | ---: | ---: |']
    for d in sorted({r['dossier'] for r in small}):
        rs = [r for r in small if r['dossier'] == d]
        L.append(f'| {d} | {count(rs, "indexed")} | {count(rs, "not indexed")} | {count(rs, "not stated")} |')
    L += ['', '## Said to be fixed', '',
          'Amounts per person and thresholds whose text says they are not indexed. Each one loses value, or reaches '
          'more people, as prices rise. Whether that is intended is a design question for its dossier.', '',
          '| Provision | Amount | The sentence |', '| --- | --- | --- |']
    for r in small:
        if r['class'] == 'not indexed':
            L.append(f'| `{r["provision"]}` | {r["amount"]} | {r["sentence"].replace("|", "/")} |')
    unstated = {}
    for r in small:
        if r['class'] == 'not stated':
            unstated.setdefault(r['provision'], []).append(r['amount'])
    L += ['', '## Not stated: the list to review', '',
          f'{len(unstated)} provisions carry an amount per person or a threshold with no word on indexing in its '
          f'sentence. Some are indexed elsewhere in the provision or by the law they amend; the review settles each.', '',
          '| Provision | Amounts |', '| --- | --- |']
    for pid in sorted(unstated):
        seen = list(dict.fromkeys(unstated[pid]))
        L.append(f'| `{pid}` | {", ".join(seen[:8])}{" and more" if len(seen) > 8 else ""} |')
    L.append('')
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--csv', type=Path)
    ap.add_argument('--page', type=Path)
    a = ap.parse_args()
    rows = collect()
    if a.csv:
        a.csv.write_text(csv_text(rows), encoding='utf-8')
    if a.page:
        a.page.write_text(page(rows), encoding='utf-8')
    c = lambda name: sum(1 for r in rows if r['class'] == name and r['scale'] == 'per person or threshold')
    print(f'Indexation list: {len(rows)} dollar amounts; per person and thresholds: {c("indexed")} indexed, '
          f'{c("not indexed")} not indexed, {c("not stated")} not stated')
    return 0


if __name__ == '__main__':
    sys.exit(main())
