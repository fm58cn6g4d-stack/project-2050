#!/usr/bin/env python3
"""Build "The state of the plan", the plain public brief, as a page of the public site.

Role: stage H, the plain public "state of the plan" brief (`DEC-2026-12-04-27`, item 24; review-findings ledger
RF-048; design note `dossiers/foundations/notes/fable-open-review.md`, section 6): what each flagship and foundation
commits to, what households gain and pay, the whole budget, and an honest box on what is unsettled. Status: a
research preview (step H11, `DEC-2026-12-12-02`), published with the site; a full public release still waits on
Espen's own review (`DEC-2026-11-25-19`). `--check` runs in the project's checks.

  python3 models/tools/public-product/brief/build_brief.py --check   # the brief traces and public/site/plan.html is current
  python3 models/tools/public-product/brief/build_brief.py --report  # as --check, but a stale page or drift only warns
  python3 models/tools/public-product/brief/build_brief.py --pin origin/main   # re-pin the brief's passages
  python3 models/tools/public-product/brief/build_brief.py          # rebuild the whole site (build_site.py)

The page is written by `../site/build_site.py` with the rest of the site, so it shares the site's design (direction
C), its navigation and one evidence register (`public/site/claims.html`, `claims.json`). This module holds the
brief's content checks and its rendering.

How the figures stay current. The brief types no figure of its own:
  - `{o:id}` marks are model outputs read when the page is built: the front door's (`../day/day.json`, the debt
    path and goal tests) and the brief's own (`plan.json`'s `outputs`, read by `figures.py`: the whole federal
    budget against current law, the household note's tables, the risk register's sizes, the agenda's levels);
  - `{c:id}` marks cite a claim traced to an exact passage: the front door's claims (dossier sections 1-8), or the
    brief's own (`plan.json`'s `claims`), which may also cite a dossier's notes and memos, the risk register and
    the charter's decision log, plan and standards, pinned in `anchors.lock.json`.
A booking that moves a figure changes the page at its next build, and `--check` (or `build_site.py --check`) fails
until `public/site/` is rebuilt. Every figure in the reading text must come from a mark in the same block.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT = HERE.parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(PRODUCT / 'day'))
sys.path.insert(0, str(HERE))
import build_day as day  # noqa: E402
import figures  # noqa: E402
import outputs as day_outputs  # noqa: E402

CONTENT = HERE / 'plan.json'
LOCK = HERE / 'anchors.lock.json'
PAGE = 'plan.html'
# The brief may cite any dossier file (sections, notes, memos, the risk register) and the charter's record.
SOURCE = re.compile(r'^(dossiers/[A-Za-z0-9/._-]+\.(md|csv)|charter/(decisions|PLAN|STANDARDS|rules-in-force)\.md)$')
ESTIMATE_KINDS = ('cell', 'table', 'derived', 'series', 'peak')
GROUPS = ('glance', 'table', 'middle', 'chart')   # read as one block: a figure may sit in one cell, its year in another
SKIP = ('id', 'scene', 'home', 'dossier', 'href', 'kind', 'series')
esc = html.escape


class BriefError(ValueError):
    pass


def load(path=CONTENT):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def read_lock():
    return json.loads(LOCK.read_text()) if LOCK.exists() else None


def page_keys(content):
    return [k for k in ('lead', 'reading_key', 'glance', 'promises', 'households', 'budget', 'open', 'closing') if k in content]


def blocks(content):
    """(where, text) for every piece of reading text, a table or tile group joined into one block."""
    out = []

    def strings(node):
        if isinstance(node, str):
            return [node]
        if isinstance(node, list):
            return [s for x in node for s in strings(x)]
        if isinstance(node, dict):
            return [s for k, v in node.items() if k not in SKIP for s in strings(v)]
        return []

    def walk(node, where):
        if isinstance(node, str):
            out.append((where, node))
        elif isinstance(node, list):
            for i, x in enumerate(node):
                walk(x, f'{where} {i+1}')
        elif isinstance(node, dict):
            for k, v in node.items():
                if k in SKIP:
                    continue
                if k in GROUPS:
                    out.append((f'{where} {k}', ' | '.join(strings(v))))
                else:
                    walk(v, f'{where} {k}')

    for k in page_keys(content):
        if k in GROUPS:
            out.append((k, ' | '.join(strings(content[k]))))
        else:
            walk(content[k], k)
    out += [('title', content['title']), ('description', content['description'])]
    return out


# ---------------------------------------------------------------- figures

def resolve(content, day_content, root=ROOT):
    """Every output the page may cite: the front door's and the brief's, by id; raises figures.OutputError."""
    day_outs = day_outputs.resolve(day_content, root)
    for v in day_outs.values():
        if v['value'] is None:
            v['value'] = figures.number(v['raw'])
    return dict(day_outs, **figures.resolve(content, root, known=day_outs))


# ---------------------------------------------------------------- validation

def validate(content, day_content, root=ROOT):
    """Content problems, each a string: empty when every figure traces and the structure holds."""
    p = []
    claims, day_claims = content.get('claims', {}), day_content['claims']
    if not re.fullmatch(r'[0-9a-f]{40}', content.get('source_commit', '')):
        p.append('source_commit must be a full commit SHA (run --pin)')
    for cid in set(claims) & set(day_claims):
        p.append(f'claim {cid}: the front door already has a claim with this id; cite that one or rename')
    for oid in set(content.get('outputs', {})) & set(day_content.get('outputs', {})):
        p.append(f'output {oid}: the front door already reads this output; cite it')
    for cid, c in claims.items():
        if c.get('basis') not in day.BASES:
            p.append(f'claim {cid}: basis must be one of {sorted(day.BASES)}')
        if not c.get('statement'):
            p.append(f'claim {cid}: needs a statement')
        if not c.get('sources'):
            p.append(f'claim {cid}: no source')
        for s in c.get('sources', []):
            if not SOURCE.match(s['path']):
                p.append(f'claim {cid}: {s["path"]} is not a dossier file or the charter\'s record')
            if '\n' in s['anchor'] or len(s['anchor']) < 12:
                p.append(f'claim {cid}: a passage must be one line of at least 12 characters')
        p += [f'claim {cid}: {x}' for x in day.claim_rules.figure_problems(
            [s['anchor'] for s in c.get('sources', [])], c.get('figures', []), c.get('rounded', []), (), day.FREE_NUMBERS)]
    try:
        outs = resolve(content, day_content, root)
    except figures.OutputError as e:
        p.append(f'model outputs: {e}')
        outs = {}
    specs = dict(day_content.get('outputs', {}), **content.get('outputs', {}))
    all_claims = dict(day_claims, **claims)
    used, used_out = set(), set()
    for where, text in blocks(content):
        cited, allowed = day.MARK.findall(text), set(day.FREE_NUMBERS)
        for cid in cited:
            if cid not in all_claims:
                p.append(f'{where}: unknown claim {cid}')
                continue
            used.add(cid)
            for f in all_claims[cid].get('figures', []):
                allowed |= day.numbers(f)
            for r in all_claims[cid].get('rounded', []):
                allowed |= day.numbers(r['figure'])
        oids = day.OMARK.findall(text)
        for oid in oids:
            if oid not in specs:
                p.append(f'{where}: unknown output {oid}')
                continue
            used_out.add(oid)
            if oid in outs:
                allowed |= day.numbers(outs[oid]['text'])
            for f in specs[oid].get('figures', []):
                allowed |= day.numbers(f)
        loose = day.numbers(day.strip_marks(text)) - allowed
        if loose:
            p.append(f'{where}: figures without a cited claim or output: {sorted(loose)}')
        if (any(all_claims.get(c, {}).get('basis') in ('estimate', 'model') for c in cited)
                or any(specs.get(o, {}).get('kind') in ESTIMATE_KINDS for o in oids)):
            if not any(w in day.strip_marks(text).lower() for w in day.ESTIMATE_WORDS):
                p.append(f'{where}: cites an estimate but does not say "on our estimates" or "about"')
        for hit in day.banned_hits(text):
            p.append(f'{where}: banned phrase {hit!r}')
    for item in content.get('promises', {}).get('items', []):
        if item.get('scene') and item['scene'] not in {s['id'] for s in day_content['scenes']}:
            p.append(f'promise {item["id"]}: no scene {item["scene"]} on the day page')
        if not (root / item['dossier']).is_file():
            p.append(f'promise {item["id"]}: {item["dossier"]} does not exist')
        if item.get('home') and 'levels' in outs and item['home'] not in outs['levels']['table']:
            p.append(f'promise {item["id"]}: no agenda items homed at {item["home"]}')
    for k in ('path-plan', 'path-law', 'levels'):
        if k in content.get('outputs', {}):
            used_out.add(k)
    unused = sorted(set(claims) - used)
    if unused:
        p.append(f'claims not used on the page: {unused}')
    unused_out = sorted(set(content.get('outputs', {})) - used_out)
    if unused_out:
        p.append(f'model outputs not used on the page: {unused_out}')
    return p


def lock_problems(content, lock):
    if lock is None:
        return ['brief/anchors.lock.json is missing: run build_brief.py --pin']
    out = []
    if lock.get('source_commit') != content['source_commit']:
        out.append('brief/anchors.lock.json is for another source_commit: run build_brief.py --pin')
    missing = set(day.wanted_anchors(content)) - set(lock.get('lines', {}))
    if missing:
        out.append(f'{len(missing)} passage(s) not in brief/anchors.lock.json (new or edited claims): run --pin')
    return out


# ---------------------------------------------------------------- rendering (called by build_site.py)

LEVEL_NAMES = (('L3', 'specified (L3)'), ('L2', 'designed (L2)'), ('L1', 'a direction (L1)'))
FIG = re.compile(r'<span class="fig">[^<]*</span>')


def cite_only(rendered):
    """An output's evidence link without its figure, for an output the page shows another way (a chart, a count)."""
    return FIG.sub('', rendered).strip()


def chart(spec, outs, T):
    """The debt path, the plan against current law, as an inline SVG with a table view. Two lines, one axis."""
    plan, law = outs['path-plan']['points'], outs['path-law']['points']
    goal, aim = outs['goal-100']['value'], outs['aim-95']['value']
    x0, x1 = plan[0][0], plan[-1][0]
    vals = [v for _, v in plan + law] + [aim]
    lo, hi = 20 * int(min(vals) // 20), 20 * (int(max(vals) // 20) + 1)
    W, H, L, R, TP, B = 520, 320, 50, 128, 14, 34
    X = lambda yr: L + (yr - x0) / (x1 - x0) * (W - L - R)  # noqa: E731
    Y = lambda v: TP + (hi - v) / (hi - lo) * (H - TP - B)  # noqa: E731
    path = lambda pts: 'M' + ' L'.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts)  # noqa: E731
    grid = ''.join(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>'
                   f'<text class="tick" x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}%</text>'
                   for v in range(lo, hi + 1, 20))
    years = [y for y in range(x0, x1) if y % 10 == 0] + [x1]
    xt = ''.join(f'<text class="tick" x="{X(y):.1f}" y="{H - B + 22}" text-anchor="middle">{y}</text>' for y in years)
    refs = ''.join(f'<line class="ref" x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>'
                   f'<text class="ref-l" x="{L + 6}" y="{Y(v) + dy:.1f}">{esc(lbl)}</text>'
                   for v, lbl, dy in ((goal, f'Goal: under {outs["goal-100"]["text"]}', -5),
                                      (aim, f'Tighter target: under {outs["aim-95"]["text"]}', 14)))
    end_p, end_l = plan[-1][1], law[-1][1]
    labels = (f'<text class="lab plan-l" x="{W - R + 6}" y="{Y(end_p) - 4:.1f}">The plan,</text>'
              f'<text class="lab plan-l" x="{W - R + 6}" y="{Y(end_p) + 14:.1f}">{end_p:.1f}%</text>'
              f'<text class="lab law-l" x="{W - R + 6}" y="{Y(end_l) - 4:.1f}">Today\'s law,</text>'
              f'<text class="lab law-l" x="{W - R + 6}" y="{Y(end_l) + 14:.1f}">{end_l:.1f}%</text>')
    hits = ''.join(f'<circle class="hit" cx="{X(a):.1f}" cy="{Y(b):.1f}" r="9"><title>{a}: the plan {b:.1f}%, '
                   f'today\'s law {c:.1f}%</title></circle>' for (a, b), (_, c) in zip(plan, law))
    svg = (f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="debt-chart-t debt-chart-d">'
           f'<title id="debt-chart-t">{esc(day.strip_marks(spec["title"]))}</title>'
           f'<desc id="debt-chart-d">{esc(day.strip_marks(spec["desc"]))}</desc>'
           f'{grid}{refs}{xt}<path class="law" d="{path(law)}"/><path class="plan" d="{path(plan)}"/>{labels}{hits}</svg>')
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b:.1f}%</td><td>{c:.1f}%</td></tr>' for (a, b), (_, c) in zip(plan, law))
    legend = ('<ul class="legend" aria-hidden="true"><li><span class="key plan"></span>The plan, as booked</li>'
              '<li><span class="key law"></span>Today\'s law</li><li><span class="key ref"></span>The goal and the tighter target</li></ul>')
    return (f'<figure class="chart-fig"><figcaption>{cite_only(T(spec["caption"]))}</figcaption>{legend}{svg}'
            '<details class="data"><summary>The figures behind the chart</summary>'
            '<div class="table-scroll" tabindex="0" role="region" aria-label="Debt held by the public, by year">'
            '<table class="figs"><thead><tr><th scope="col">Fiscal year</th><th scope="col">The plan</th>'
            f'<th scope="col">Today\'s law</th></tr></thead><tbody>{rows}</tbody></table></div></details></figure>')


def table(spec, T, cls='figs'):
    head = ''.join(f'<th scope="col">{T(c)}</th>' for c in spec['columns'])
    body = ''.join('<tr><th scope="row">' + T(r['label']) + '</th>' + ''.join(f'<td>{T(c)}</td>' for c in r['cells'])
                   + '</tr>' for r in spec['rows'])
    return (f'<div class="table-scroll" tabindex="0" role="region" aria-label="{esc(day.strip_marks(spec["caption"]), quote=True)}">'
            f'<table class="{cls}"><caption>{T(spec["caption"])}</caption><thead><tr>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table></div>')


def render(content, outs, T, repo):
    """The page body. `T(text, where)` escapes the prose and turns marks into figures and evidence links."""
    paras = lambda xs, w: ''.join(f'<p>{T(x, w)}</p>' for x in xs)  # noqa: E731
    g = content['glance']
    tiles = ''.join('<li><span class="big">{}</span><span class="lbl">{}</span></li>'.format(
        *(T(part.strip(), 'glance') for part in t.split('|', 1))) for t in g['tiles'])
    hero = (f'<section class="hero plan-hero"><div class="wrap"><p class="tag">{esc(content["edition_label"])}</p>'
            f'<h1>{esc(content["title"])}</h1>{paras(content["lead"], "lead")}'
            f'<nav class="toc" aria-label="On this page"><ol>'
            + ''.join(f'<li><a href="#{k}">{esc(content[k]["title"])}</a></li>' for k in ('promises', 'households', 'budget', 'open'))
            + '</ol></nav></div></section>'
            f'<section class="glance" aria-labelledby="glance-h"><div class="wrap"><h2 id="glance-h">{esc(g["title"])}</h2>'
            f'<p>{T(g["intro"], "glance")}</p><ul class="tiles">{tiles}</ul>'
            '<details class="key"><summary>How to read the numbers</summary><ul>'
            + ''.join(f'<li>{T(x, "reading key")}</li>' for x in content.get('reading_key', []))
            + '</ul></details></div></section>')

    pr = content['promises']
    lv = outs['levels']
    items = []
    for it in pr['items']:
        w = f'promise-{it["id"]}'
        counts = lv['table'].get(it.get('home'), {})
        level = ''
        if it.get('home'):
            parts = [f'{counts[k]} {name}' for k, name in LEVEL_NAMES if counts.get(k)]
            parts[0] = parts[0].replace(' ', ' item ' if parts[0].startswith('1 ') else ' items ', 1)
            level = (f'<p class="level"><strong>How far along:</strong> {esc(", ".join(parts))}'
                     f'{cite_only(T("{o:levels}", w))}.' + (f' {T(it["level_note"], w)}' if it.get('level_note') else '') + '</p>')
        links = []
        if it.get('scene'):
            links.append(f'<a href="index.html#scene-{esc(it["scene"])}">In the day</a>')
        links.append(f'<a href="{repo}main/{esc(it["dossier"], quote=True)}">The dossier</a>')
        items.append(f'<li class="promise" id="{esc(it["id"])}"><h3>{T(it["name"], w)}</h3><p>{T(it["text"], w)}</p>'
                     f'{level}<p class="links">{" · ".join(links)}</p></li>')
    promises = (f'<section class="promises" id="promises" aria-labelledby="promises-h"><div class="wrap">'
                f'<h2 id="promises-h">{esc(pr["title"])}</h2>{paras(pr["intro"], "promises")}'
                f'<ul class="promise-list">{"".join(items)}</ul>{paras(pr.get("after", []), "promises")}</div></section>')

    hh = content['households']
    mid = hh['middle']
    side = lambda xs: ''.join(f'<li><span class="amt">{T(x["cell"], "households")}</span> {T(x["label"], "households")}</li>' for x in xs)  # noqa: E731
    middle = (f'<figure class="ledger"><figcaption>{T(mid["caption"], "households")}</figcaption>'
              f'<div class="sides"><div><h3>{esc(mid["gains_title"])}</h3><ul>{side(mid["gains"])}</ul></div>'
              f'<div><h3>{esc(mid["pays_title"])}</h3><ul>{side(mid["pays"])}</ul></div></div>'
              f'<p class="net">{T(mid["net"]["label"], "households")} <span class="amt">{T(mid["net"]["cell"], "households")}</span></p></figure>')
    households = (f'<section class="households" id="households" aria-labelledby="households-h"><div class="wrap">'
                  f'<h2 id="households-h">{esc(hh["title"])}</h2>{paras(hh["intro"], "households")}'
                  f'{table(hh["table"], lambda x: T(x, "households"))}{middle}{paras(hh["after"], "households")}</div></section>')

    bd = content['budget']
    budget = (f'<section class="budget" id="budget" aria-labelledby="budget-h"><div class="wrap">'
              f'<h2 id="budget-h">{esc(bd["title"])}</h2>{paras(bd["intro"], "budget")}'
              f'{chart(bd["chart"], outs, lambda x: T(x, "budget"))}{table(bd["table"], lambda x: T(x, "budget"))}'
              f'{paras(bd["after"], "budget")}</div></section>')

    op = content['open']
    parts = []
    for it in op['items']:
        w = f'open-{it["id"]}'
        extra = table(it['table'], lambda x, w=w: T(x, w), 'figs risks') if it.get('table') else ''
        parts.append(f'<li id="open-{esc(it["id"])}"><h3>{T(it["title"], w)}</h3>{paras(it["text"], w)}{extra}'
                     f'{paras(it.get("after", []), w)}</li>')
    opened = (f'<section class="open" id="open" aria-labelledby="open-h"><div class="wrap"><div class="open-box">'
              f'<h2 id="open-h">{esc(op["title"])}</h2>{paras(op["intro"], "open")}<ol class="open-list">{"".join(parts)}</ol>'
              f'</div></div></section>')

    cl = content['closing']
    closing = (f'<section class="plan-close" aria-labelledby="closing-h"><div class="wrap"><h2 id="closing-h">{esc(cl["title"])}</h2>'
               f'{paras(cl["text"], "closing")}<p class="closing">{esc(content["source_label"])}</p></div></section>')
    return hero + promises + households + budget + opened + closing


# ---------------------------------------------------------------- the command line

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='fail if the brief does not trace or plan.html is stale')
    mode.add_argument('--report', action='store_true', help='as --check, but a stale page or drift only warns')
    mode.add_argument('--pin', metavar='REF', help="pin the brief's passages to a commit on main")
    a = ap.parse_args(argv)
    content = load()
    if a.pin:
        try:
            lock = day.pin(content, a.pin)
        except day.ContentError as e:
            print(e, file=sys.stderr)
            return 1
        LOCK.write_text(json.dumps(lock, indent=1) + '\n')
        CONTENT.write_text(json.dumps(content, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        print(f'Pinned {len(lock["lines"])} passages in {len(lock["blobs"])} files to {lock["source_commit"][:12]}.')
        return 0
    sys.path.insert(0, str(PRODUCT / 'site'))
    import build_site as site  # noqa: E402  (the site writes the page; this checks it)
    if not (a.check or a.report):
        return site.main([])
    problems = validate(content, day.load()) + lock_problems(content, read_lock())
    if problems:
        print('The brief does not trace:\n  ' + '\n  '.join(problems), file=sys.stderr)
        return 1
    gone, changed = day.drift(content, read_lock())
    if gone or changed:
        print('REVIEW the brief\'s claims (source drift since the pin; not an error in your change):')
        for x in gone:
            print('  ' + x)
        if changed:
            print(f'  cited files changed since the pin: {len(changed)}; claims citing them: '
                  f'{", ".join(day.claims_citing(content, set(changed)))}')
        if gone and a.check:
            return 1
    try:
        files, _, _ = site.build(strict=not a.report)
    except (site.SiteError, day.ContentError) as e:
        print(e, file=sys.stderr)
        return 1
    stale, extra = site.compare(files, site.OUT)
    if stale or extra:
        msg = (f'public/site/ is not current: {", ".join(stale + extra)}. Run build_site.py and commit '
               '(a booking that moves a model output moves the brief).')
        if a.check:
            print(msg, file=sys.stderr)
            return 1
        print('REVIEW: ' + msg)
        return 0
    print(f'The brief is current: every figure on {PAGE} traces to a passage or a model output.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
