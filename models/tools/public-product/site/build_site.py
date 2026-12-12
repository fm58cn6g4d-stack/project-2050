#!/usr/bin/env python3
"""Build the public site, "A day in 2050" and the toolkit page, into `public/site/`.

Role: stage H step H10 (`models/stage-h/1-audit.md`, part 3.1, row H10). It builds the pages from H8's content
(`../day/day.json`, checked by `../day/build_day.py`: every figure traced to a dossier passage, or read from a
model output) and H9's design (direction C, `../design/tokens.json`, the art briefs), with the illustrations drawn
by `art/build_art.js`. Status: a research preview (step H11, `DEC-2026-12-12-02`): published from main to GitHub Pages by
`.github/workflows/pages.yml`, with the research-preview label at the top of every page; a full public release
still waits on Espen's own review (`DEC-2026-11-25-19`). `--check` runs in the project's checks. Standard library only.

  python3 models/tools/public-product/site/build_site.py            # write public/site/
  python3 models/tools/public-product/site/build_site.py --check    # verify public/site/ is current and every claim traces
  python3 models/tools/public-product/site/build_site.py --report   # as --check, but stale pages and source drift only warn
  python3 models/tools/public-product/site/build_site.py --out DIR  # write elsewhere

What it writes (all generated; never edit by hand): `index.html` (the day), `plan.html` (the state of the plan,
the plain public brief, from `../brief/plan.json`), `toolkit.html` (the toolkit page for
professionals, from `models/toolkit.csv` and the model cards), `claims.html` and `claims.json` (the claim
register), `site.css`, `site.js`, `art/*.svg`, `fonts/*` and `manifest.json` (hashes of every file).

The figures. A `{c:id}` mark cites a claim traced to a passage in a dossier's sections 1-8, pinned in
`../day/anchors.lock.json`. An `{o:id}` mark is a model-output figure (`../day/outputs.py`): the builder reads it
from the committed output when it builds, so a booking that moves the debt path moves the page at its next
build, and `--check` fails until it is rebuilt.
"""
import argparse
import csv
import hashlib
import html
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT = HERE.parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(PRODUCT / 'day'))
import build_day as day  # noqa: E402
import outputs as model_outputs  # noqa: E402
sys.path.insert(0, str(PRODUCT / 'brief'))
import build_brief as brief  # noqa: E402  (the state of the plan: its content checks and its page body)

OUT = ROOT / 'public' / 'site'
TOKENS = PRODUCT / 'design' / 'tokens.json'
TOOLKIT = ROOT / 'models' / 'toolkit.csv'
CRITERIA = ROOT / 'models' / 'release-criteria.csv'
REPO = 'https://github.com/fm58cn6g4d-stack/project-2050/blob/'
ART = HERE / 'art'
FONTS = HERE / 'fonts'
GENERATED = ('index.html', 'plan.html', 'toolkit.html', 'claims.html', 'claims.json', 'site.css', 'site.js', 'manifest.json')
NEVER = ('This toolkit never produces official scores or individual benefit determinations. Its results are the '
         "project's own analysis of the evidence.")
# The label at the top of every page (H11, `DEC-2026-12-12-02`): what the site is, that the plan is still being
# built, and that the figures are the project's estimates, never official scores (PLAN 3.4, `DEC-2026-11-25-19`).
PREVIEW = ('<strong>Research preview.</strong> An early public look at Project 2050, a plan that is still being '
           "built. Every figure here is the project's own estimate on its own models, never an official score.")
esc = html.escape


class SiteError(ValueError):
    pass


# ---------------------------------------------------------------- inputs

def tokens():
    return json.loads(TOKENS.read_text(encoding='utf-8'))


def read_csv(path):
    with Path(path).open(newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def card_section(text, heading):
    """The body of a `## heading` section of a Markdown card, up to the next `## ` heading."""
    m = re.search(r'^## ' + re.escape(heading) + r'\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1).strip() if m else ''


def card_status(text):
    m = re.search(r'^\*\*Status:?\*\*:?\s*(.+)$|^Status:\s*(.+)$', text, re.M)
    return (m.group(1) or m.group(2)).strip() if m else ''


def bullets(section, limit=4):
    """The first `limit` top-level bullets of a section, plain text with Markdown marks removed."""
    items = []
    for line in section.splitlines():
        if re.match(r'^[-*]\s+', line):
            items.append(line[2:].strip())
        elif items and line.startswith('  ') and line.strip() and not re.match(r'^\s+[-*]\s', line):
            items[-1] += ' ' + line.strip()
    return [inline_md(lead(x)) for x in items[:limit]]


def lead(item):
    """A card bullet's lead: its bold opening sentence where it has one, else its first sentence."""
    m = re.match(r'^\*\*(.+?)\*\*', item)
    if m:
        return '**' + m.group(1).rstrip(':') + '**'
    m = re.match(r'^(.+?[.!?])(\s|$)', item)
    return m.group(1) if m else item


def inline_md(text):
    """Card Markdown to safe HTML: code, bold, italics; links become their label."""
    s = esc(re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text), quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<em>\1</em>', s)


def first_paragraph(section):
    para = []
    for line in section.splitlines():
        if not line.strip():
            if para:
                break
            continue
        if line.startswith(('|', '#', '-', '*')) and not para:
            continue
        para.append(line.strip())
    text = ' '.join(para)
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z*`])', text)
    keep = []
    for x in sentences:
        if keep and (len(' '.join(keep + [x])) > 320 or x.rstrip().endswith(':')):
            break
        keep.append(x)
    return inline_md(' '.join(keep))


# ---------------------------------------------------------------- the release stage (DEC-2026-11-25-19)

def release_stage(row, criteria):
    """(label, css class, sentence) for a toolkit row: released needs Espen's review; a research preview needs all
    eleven criteria; anything short of that is in development, with what it lacks."""
    marks = {c['id']: row.get(c['id'], '') for c in criteria}
    met = sum(v == 'pass' for v in marks.values())
    if row.get('status') == 'released':
        return 'Released', 'released', 'Released after Espen\'s own review.'
    if met == len(criteria):
        return 'Research preview', 'preview', 'Meets all eleven release criteria; a full release still needs Espen\'s own review.'
    return ('In development', 'dev',
            f'Not yet a research preview: {met} of {len(criteria)} release criteria met. A research preview needs all '
            f'{len(criteria)}; a full release also needs Espen\'s own review.')


# ---------------------------------------------------------------- rendering helpers

def css(tok):
    c = tok['color']
    var = lambda mode: ';'.join(f'--{k}:{v}' for k, v in c[mode].items())  # noqa: E731
    base = (HERE / 'site.css').read_text(encoding='utf-8')
    head = (f'/* Generated by build_site.py from design/tokens.json (direction {tok["working_direction"]}) and site/site.css. */\n'
            f':root{{{var("light")}}}\n@media (prefers-color-scheme: dark){{:root{{{var("dark")}}}}}\n')
    return head + base


def page(title, description, body, active, extra_head=''):
    nav = [('index.html#day', 'The day', 'day'), ('index.html#money', 'The money', 'money'),
           ('plan.html', 'The state of the plan', 'plan'), ('toolkit.html', 'The toolkit', 'toolkit'),
           ('claims.html', 'The evidence', 'claims')]
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a></li>' for h, t, k in nav)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(description, quote=True)}">'
            '<meta name="robots" content="noindex"><meta name="color-scheme" content="light dark">'
            '<link rel="preload" href="fonts/space-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="stylesheet" href="site.css">{extra_head}</head><body>'
            '<a class="skip" href="#main">Skip to the content</a>'
            '<header class="bar"><div class="wrap bar-in"><a class="brand" href="index.html">A day in 2050</a>'
            f'<nav aria-label="Site"><ul>{links}</ul></nav></div></header>'
            f'<p class="preview" role="note"><span class="wrap">{PREVIEW}</span></p>'
            f'<main id="main">{body}</main>'
            '<footer class="foot"><div class="wrap">'
            '<p>Project 2050 is a plan for a government that would begin in January 2029. The scenes are imagined; the people '
            'are composites. Policy descriptions are proposals, not law, and no benefit is available through this site.</p>'
            f'<p>{esc(NEVER)}</p>'
            '<p><a href="index.html">The day</a> · <a href="plan.html">The state of the plan</a> · <a href="toolkit.html">The toolkit</a> · <a href="claims.html">The evidence</a> · '
            f'<a href="{REPO}main/public/README.md">About this site</a></p></div></footer>'
            '<script src="site.js" defer></script></body></html>\n')


class Cites:
    """Global evidence numbering: each claim or output gets one number, in order of first use on the day page."""

    def __init__(self, content, outs):
        self.content, self.outs, self.order, self.used_in = content, outs, [], {}

    def num(self, kind, key, where):
        k = (kind, key)
        if k not in self.order:
            self.order.append(k)
        self.used_in.setdefault(k, [])
        if where and where not in self.used_in[k]:
            self.used_in[k].append(where)
        return self.order.index(k) + 1


def safe_text(cites, raw, where):
    """Escape the prose, then let Cites add the marks: split on marks so prose is always escaped."""
    tokens_ = re.split(r'((?:\s*\{[co]:[a-z0-9-]+\})+)', raw)
    out = []
    for i, t in enumerate(tokens_):
        if i % 2 == 0:
            out.append(esc(t, quote=False))
            continue
        marks = re.findall(r'\{([co]):([a-z0-9-]+)\}', t)
        if marks and marks[0][0] == 'o':
            out.append(t[:len(t) - len(t.lstrip())])  # a figure inside a sentence keeps its space
        for kind, key in marks:
            n = cites.num(kind, key, where)
            if kind == 'o':
                out.append(f'<span class="fig">{esc(cites.outs[key]["text"])}</span>')
            out.append(f'<sup class="cite"><a href="claims.html#e{n}" aria-label="Evidence note {n}">{n}</a></sup>')
    return ''.join(out)


# ---------------------------------------------------------------- the day page

FAMILY_SHORT = {'jordan': 'Jordan', 'maya-sam': 'Maya & Sam', 'carol-dev': 'Carol & Dev'}
# The selector's longer labels (H9's frames), for screens wide enough to carry them.
FAMILY_LONG = {'jordan': 'Jordan, on his own', 'maya-sam': "Maya and Sam, two kids, Sam's parents nearby",
               'carol-dev': 'Carol and Dev, near retirement, their son Eli at home'}


def day_page(content, outs, cites):
    days, money, _ = day.arrange(content)
    by_id = {s['id']: s for s in content['scenes']}
    people = content['people']
    T = lambda raw, where: safe_text(cites, raw, where)  # noqa: E731

    intro = ''.join(f'<p>{T(t, "intro")}</p>' for t in content['intro'])
    key = ''.join(f'<li><strong>{esc(a)}</strong> {esc(b)}</li>' for a, b in content['reading_key'])
    chooser = ''.join(
        f'<li><a class="chip" href="#{f["id"]}" data-family="{f["id"]}" aria-controls="{f["id"]}">'
        f'<span class="check" aria-hidden="true">✓</span><span class="long">{esc(FAMILY_LONG.get(f["id"], f["name"]))}</span>'
        f'<span class="short">{esc(FAMILY_SHORT.get(f["id"], f["name"]))}</span></a></li>' for f, _ in days)

    articles = []
    for f, moments in days:
        strip = ''.join(f'<li><a href="#{f["id"]}-{m["scene"]}"><span class="dot" aria-hidden="true"></span>'
                        f'<span class="t">{esc(m["time"])}</span><span class="vh"> {esc(m["title"])}</span></a></li>' for m in moments)
        cast = ', '.join(esc(p['name']) for p in people.values() if p['family'] == f['id'])
        scenes_html = []
        for m in moments:
            s = by_id[m['scene']]
            d = s['detail']
            uid = f'{f["id"]}-{s["id"]}'
            beats = ''.join(f'<p>{T(b["text"], uid)}</p>' for b in m['beats'])
            begins = (f'<div class="box begins"><h4>When it begins</h4><p>{T(d["begins"][0], uid)}</p></div>'
                      if d.get('begins') else '')
            limit = f'<div class="box limit"><h4>The honest limit</h4><p>{T(d["limits"][0], uid)}</p></div>' if d.get('limits') else ''
            clock = m['time'].replace(' am', '').replace(' pm', '') if m['time'] != 'Night' else 'Night'
            optional = '<span class="opt">Optional scene</span>' if s.get('optional') else ''
            scenes_html.append(
                f'<section class="moment" id="{uid}" data-scene="{s["id"]}" aria-labelledby="{uid}-h">'
                f'<figure class="art"><img src="art/{uid}.svg" width="1200" height="800" loading="lazy" decoding="async" '
                f'alt="{esc(m["illustration"], quote=True)}"><p class="clock" aria-hidden="true">{esc(clock)}</p></figure>'
                f'<div class="copy"><p class="tag">Imagined scene</p>{optional}'
                f'<p class="when">{esc(m["time"])} · {esc(m["place"])}</p>'
                f'<h3 id="{uid}-h">{esc(m["title"])}</h3><p class="flagship">{esc(s["flagship"])}</p>'
                f'{beats}{begins}{limit}'
                f'<p><a class="button" href="#scene-{s["id"]}">Open the scene: what changed, what it costs</a></p></div></section>')
        articles.append(
            f'<article class="family" id="{f["id"]}" aria-labelledby="{f["id"]}-h" data-family="{f["id"]}">'
            f'<div class="wrap fam-head"><h2 id="{f["id"]}-h">{esc(f["name"])}</h2><p class="about">{esc(f["about"])}</p>'
            f'<p class="cast">In this day: {cast}.</p>'
            f'<nav class="strip" aria-label="{esc(f["name"], quote=True)}: the hours of the day"><ol>{strip}</ol></nav></div>'
            f'{"".join(scenes_html)}</article>')

    # The shared scenes: written once, opened from any family's moment.
    meets = {}
    for f, moments in days:
        for m in moments:
            meets.setdefault(m['scene'], []).append((f, m))
    scene_html = []
    order = [s['id'] for s in content['scenes'] if s['id'] in meets]
    for sid in order:
        s = by_id[sid]
        d = s['detail']
        where = f'scene-{sid}'
        parts = []
        for k, label in day.SECTIONS:
            if d.get(k):
                parts.append(f'<h4>{label}</h4><ul>' + ''.join(f'<li>{T(t, where)}</li>' for t in d[k]) + '</ul>')
        for ph in d.get('placeholders', []):
            link = f' <a href="{esc(ph["link"], quote=True)}">{esc(ph["link_text"])}</a>' if ph.get('link') else ''
            parts.append(f'<div class="box pending" data-placeholder="{esc(ph["id"])}"><h4>{esc(ph["title"])}</h4>'
                         f'<p>{esc(ph["text"])}{link}</p></div>')
        if d.get('questions'):
            parts.append('<h4>Hard questions</h4>' + ''.join(
                f'<details class="qa"><summary>{T(q["q"], where)}</summary>' + ''.join(f'<p>{T(a, where)}</p>' for a in q['a'])
                + '</details>' for q in d['questions']))
        deeper = [f'<li><a href="{REPO}main/{esc(d["brief"], quote=True)}">The brief behind this scene</a></li>',
                  f'<li><a href="{REPO}main/{esc(d["dossier"], quote=True)}">The full dossier</a></li>']
        deeper += [f'<li><a href="toolkit.html#{esc(x)}">The model: {esc(x)}</a> (our analysis, not an official score)</li>'
                   for x in d.get('models', [])]
        if not d.get('models'):
            deeper.append('<li>No model yet: this scene\'s costs are priced by hand in the dossier.</li>')
        back = ' · '.join(f'<a href="#{f["id"]}-{sid}">Back to {esc(f["name"])}\'s day</a>' for f, _ in meets[sid])
        scene_html.append(
            f'<section class="scene" id="scene-{sid}" aria-labelledby="scene-{sid}-h">'
            f'<details{" open" if sid == "money" else ""}><summary>'
            f'<h3 id="scene-{sid}-h">{esc(s["flagship"])}</h3></summary>'
            f'<div class="scene-body">{"".join(parts)}<h4>Go deeper</h4><ul>{"".join(deeper)}</ul>'
            f'<p class="back">{back}</p></div></details></section>')
    money_anchor = '<span id="money" class="anchor"></span>'
    principles = ''.join(f'<li><h3>{esc(x["title"])}</h3><p>{esc(x["body"])}</p></li>' for x in content['principles'])
    movement = ''.join(f'<li><h3>{esc(x["title"])}</h3><p>{esc(x["body"])}</p></li>' for x in content['movement'])
    later = content.get('later_links', [])
    later_html = ''.join(f'<li><strong>{esc(x["title"])}.</strong> {esc(x["text"])}</li>' for x in later)
    body = (
        f'<section class="hero"><div class="wrap"><h1>{esc(content["title"])}</h1>{intro}'
        f'<details class="key"><summary>How to read this page</summary><ul>{key}</ul></details></div></section>'
        f'<section class="principles"><div class="wrap"><h2>What it is for</h2><ul>{principles}</ul></div></section>'
        f'<nav class="chooser" id="day" aria-labelledby="chooser-h"><div class="wrap"><h2 id="chooser-h">Whose day are you following?</h2>'
        f'<ul>{chooser}</ul><p class="hint">Each family meets the same laws in its own way.</p></div></nav>'
        f'<div class="days">{"".join(articles)}</div>'
        f'<section class="scenes" aria-labelledby="scenes-h"><div class="wrap">{money_anchor}<h2 id="scenes-h">The laws behind the day</h2>'
        '<p>Each scene opens to what changed, when it begins, what it costs, where it falls short, and the hard questions. '
        'The money comes last: what it all buys and how it is paid for.</p>'
        f'{"".join(scene_html)}</div></section>'
        f'<section class="movement"><div class="wrap"><h2>How it happens</h2><ul>{movement}</ul>'
        + (f'<h2>Still to come</h2><ul class="later">{later_html}</ul>' if later_html else '')
        + f'<p class="closing">{esc(content["closing_site"] if content.get("closing_site") else content["closing"])}</p></div></section>')
    return page(content['title'], content['description'], body, 'day')


# ---------------------------------------------------------------- the toolkit page

def toolkit_page(rows, criteria):
    cards = []
    order = {'released': 0, 'working': 1, 'exploratory': 2}
    for row in sorted(rows, key=lambda r: (order.get(r['status'], 3), r['name'])):
        mid = row['model_id']
        card_path = ROOT / row['card'] if row.get('card') else None
        text = card_path.read_text(encoding='utf-8') if card_path and card_path.is_file() else ''
        label, cls_, sentence = release_stage(row, criteria)
        answers = first_paragraph(card_section(text, 'What it answers')) if text else ''
        limits = bullets(card_section(text, 'Limits'), 4) if text else []
        known = bullets(card_section(text, 'Known issues'), 3) if text else []
        cannot = first_paragraph(card_section(text, 'What it cannot answer')) if text else ''
        grid = ''.join(
            f'<li class="{esc(row.get(c["id"], "") or "fail")}"><span class="mark" aria-hidden="true">'
            f'{ {"pass": "✓", "partial": "◐"}.get(row.get(c["id"], ""), "✗") }</span> {esc(c["criterion"].split(" (")[0])}'
            f'<span class="vh">: {esc(row.get(c["id"], "") or "fail")}</span></li>' for c in criteria)
        version = f' · version {esc(row["assessed_version"])}' if row.get('assessed_version') else ''
        links = []
        if row.get('card'):
            links.append(f'<a href="{REPO}main/{esc(row["card"], quote=True)}">The model card</a>')
        links.append(f'<a href="{REPO}main/{esc(row["path"], quote=True)}">The code</a>')
        if row.get('results'):
            links.append(f'<a href="{REPO}main/{esc(row["results"].split(";")[0], quote=True)}">Results</a>')
        cards.append(
            f'<article class="model" id="{esc(mid)}" aria-labelledby="{esc(mid)}-h">'
            f'<p class="stage {cls_}">{label}</p><h2 id="{esc(mid)}-h">{esc(row["name"])}</h2>'
            f'<p class="meta"><code>{esc(mid)}</code> · card status: {esc(row["status"])}{version}</p>'
            f'<p>{esc(sentence)}</p>'
            + (f'<h3>What it answers</h3><p>{answers}</p>' if answers else '' if text else '<p>No model card yet.</p>')
            + (f'<h3>What it cannot answer</h3><p>{cannot}</p>' if cannot else '')
            + (f'<h3>Its limits</h3><ul>' + ''.join(f'<li>{x}</li>' for x in limits) + '</ul>' if limits else '')
            + (f'<h3>Known issues</h3><ul>' + ''.join(f'<li>{x}</li>' for x in known) + '</ul>' if known else '')
            + f'<details><summary>The release checklist</summary><ul class="grid">{grid}</ul></details>'
            f'<p class="links">{" · ".join(links)}</p></article>')
    n_prev = sum(release_stage(r, criteria)[1] == 'preview' for r in rows)
    n_rel = sum(release_stage(r, criteria)[1] == 'released' for r in rows)
    body = (
        '<section class="hero toolkit-hero"><div class="wrap"><h1>The toolkit</h1>'
        '<p>The models behind the day: for congressional staff, researchers and journalists who want to check the numbers '
        'or run their own. Each one is open code in the project\'s repository, with a model card that says what it '
        'answers, what it cannot, where its inputs come from and how it was checked.</p>'
        f'<p class="never"><strong>{esc(NEVER)}</strong></p>'
        '<h2>What the labels mean</h2><ul class="labels">'
        '<li><span class="stage released">Released</span> The model has passed the project\'s eleven-point checklist and '
        'Espen\'s own review, and possibly others\'.</li>'
        '<li><span class="stage preview">Research preview</span> The model meets all eleven points of the checklist, the '
        'project reviewer\'s attempt to break it included, but has not had that human review.</li>'
        '<li><span class="stage dev">In development</span> The model runs and the plan uses it, but it misses at least one '
        'point; its card lists which.</li></ul>'
        f'<p>Today: {len(rows)} models, {n_rel} released, {n_prev} research previews. This page is built from '
        f'<a href="{REPO}main/models/toolkit.csv"><code>models/toolkit.csv</code></a> and each model\'s card, so it '
        'changes when they do. Fuller docs pages (the parameter tables, validation and changelog) are generated from the same '
        'files with <code>models/tools/public-product/docs/build_docs.py</code>.</p></div></section>'
        f'<section class="models"><div class="wrap">{"".join(cards)}</div></section>'
        '<section class="movement"><div class="wrap"><h2>Still to come</h2><ul class="later">'
        '<li><strong><a href="plan.html">The state of the plan</a>.</strong> The plain public brief on where the plan stands: '
        'what it promises, what households gain and pay, the whole budget, and what is still open. Its figures are read '
        'from the same model outputs this page lists.</li>'
        '<li><strong>Running a model yourself.</strong> Each card has a "How to run" section; one command runs it from a '
        'fresh copy of the repository.</li></ul></div></section>')
    return page('The toolkit: A day in 2050', 'The models behind Project 2050: what each answers, its limits and its status.',
                body, 'toolkit')


# ---------------------------------------------------------------- the claim register

def register(content, outs, lock, cites, plan=None, plan_lock=None):
    claims, ref, lines = content['claims'], content['source_commit'], lock['lines']
    pins = {k: (ref, lines) for k in claims}
    if plan:
        claims = dict(claims, **plan['claims'])
        pins.update({k: (plan['source_commit'], plan_lock['lines']) for k in plan['claims']})
    rows, data = [], []
    for n, (kind, key) in enumerate(cites.order, start=1):
        used = ', '.join(cites.used_in.get((kind, key), []))
        if kind == 'c':
            c = claims[key]
            cref, clines = pins[key]
            srcs = [{'path': s['path'], 'line': clines[day.anchor_key(s['path'], s['anchor'])], 'passage': s['anchor']}
                    for s in c['sources']]
            src_html = ''.join(f'<li><a href="{REPO}{cref}/{esc(s["path"], quote=True)}#L{s["line"]}">{esc(s["path"])}, line '
                               f'{s["line"]}</a>: <q>{esc(s["passage"])}</q></li>' for s in srcs)
            basis, figs, statement = day.BASES[c['basis']], ', '.join(c.get('figures', [])), c['statement']
            data.append({'n': n, 'kind': 'claim', 'id': key, 'basis': c['basis'], 'figures': c.get('figures', []),
                         'statement': statement, 'sources': srcs, 'pinned_to': cref, 'used_in': cites.used_in[(kind, key)]})
        else:
            o = outs[key]
            spec = o['spec']
            if spec['kind'] == 'cell':
                where = ', '.join(f'{k} {v}' for k, v in spec['where'].items())
                src_html = (f'<li><a href="{REPO}main/{esc(spec["file"], quote=True)}">{esc(spec["file"])}</a>: '
                            f'{esc(where)}, column <code>{esc(spec["column"])}</code> = <code>{esc(o["raw"])}</code></li>')
                src = {'file': spec['file'], 'where': spec['where'], 'column': spec['column'], 'value': o['raw']}
            elif spec['kind'] == 'passage':
                src_html = (f'<li><a href="{REPO}main/{esc(spec["file"], quote=True)}#L{o["line"]}">{esc(spec["file"])}, line '
                            f'{o["line"]}</a>: <q>{esc(spec["anchor"])}</q></li>')
                src = {'file': spec['file'], 'line': o['line'], 'passage': spec['anchor']}
            elif spec['kind'] == 'derived':
                src_html = f'<li>Worked from the entries above: {esc(o["raw"])}</li>'
                src = {'derived': spec['of'], 'op': spec['op'], 'value': o['raw']}
            else:
                link = f'{REPO}main/{esc(spec["file"], quote=True)}' + (f'#L{o["line"]}' if o.get('line') else '')
                detail = {'table': lambda: (f'section "{spec["section"]}", row {spec["row"]}'
                                            + ''.join(f' ({k} {v})' for k, v in spec.get('match', {}).items())
                                            + f', column {spec["column"]} = {o["raw"]}'),
                          'peak': lambda: f'{spec["where"]}, column {spec["y"]}, highest in {spec["from"]}-{spec["to"]}: {o["raw"]}',
                          'count': lambda: f'rows where {spec["where"] or "any"}: {o["raw"]}',
                          'series': lambda: f'{spec["where"]}, column {spec["y"]}, {spec["from"]}-{spec["to"]}',
                          'levels': lambda: f'status in {spec["statuses"]}, by home dossier and level: {o["raw"]}'}[spec['kind']]()
                src_html = f'<li><a href="{link}">{esc(spec["file"])}</a>: {esc(detail)}</li>'
                src = {'file': spec['file'], 'kind': spec['kind'], 'detail': detail}
            basis, figs, statement = 'Model output, read when the page is built', o['text'], spec['statement']
            data.append({'n': n, 'kind': 'output', 'id': key, 'figure': o['text'], 'statement': statement, 'source': src,
                         'used_in': cites.used_in[(kind, key)]})
        rows.append(f'<tr id="e{n}"><th scope="row">{n}</th><td>{esc(basis)}</td><td>{esc(figs) or "none"}</td>'
                    f'<td>{esc(statement)}<ul>{src_html}</ul></td><td class="used">{esc(used)}</td></tr>')
    body = (
        '<section class="hero"><div class="wrap"><h1>The evidence</h1>'
        '<p>Every figure on the day page and on <a href="plan.html">the state of the plan</a>, numbered as it is there, '
        'with the passage it comes from. The day page\'s claims come from a passage in a dossier\'s sections 1 to 8; the '
        'brief\'s may also cite a dossier\'s notes and memos, the risk register and the decision log. Each passage is '
        'pinned to a commit, and the build fails if a figure is not in its passage. The headline figures are model '
        'outputs: the build reads them from the committed output files each time it runs, so they are always the plan '
        'as booked.</p>'
        f'<p>Passages pinned to <a href="{REPO}{ref}"><code>{ref[:12]}</code></a> ({esc(content["source_label"])}). '
        f'{len(data)} entries.</p></div></section>'
        '<section><div class="wrap"><div class="table-scroll" tabindex="0" role="region" aria-label="The evidence table">'
        '<table class="register"><caption class="vh">Every figure on the day page and its source</caption>'
        '<thead><tr><th scope="col">No.</th><th scope="col">Basis</th><th scope="col">Figures</th>'
        '<th scope="col">What it says, and where it comes from</th><th scope="col">On the page</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table></div></div></section>')
    return (page('The evidence: A day in 2050', 'Every figure on the day page and the state of the plan, and the passage or model output it comes from.', body, 'claims'),
            json.dumps({'title': content['title'], 'pinned_to': ref, 'entries': data}, indent=1, ensure_ascii=False) + '\n')


# ---------------------------------------------------------------- build, check, write

def assets():
    """{relative path: bytes} for the copied files: art and fonts."""
    out = {}
    for p in sorted(ART.glob('*.svg')):
        out[f'art/{p.name}'] = p.read_bytes()
    for p in sorted(FONTS.iterdir()):
        if p.suffix in ('.woff2', '.txt'):
            out[f'fonts/{p.name}'] = p.read_bytes()
    return out


def build(strict=True):
    content = day.load()
    lock = day.read_lock()
    problems = day.validate(content) + day.lock_problems(content, lock)
    if problems:
        raise SiteError('Content problems:\n  ' + '\n  '.join(problems))
    try:
        outs = model_outputs.resolve(content, ROOT)
    except model_outputs.OutputError as e:
        raise SiteError('Model-output figures:\n  ' + str(e))
    gone, changed = day.drift(content, lock)
    if gone and strict:
        raise SiteError('Source drift (cited passages gone; reread these claims, then build_day.py --pin):\n  ' + '\n  '.join(gone))
    files = assets()
    missing = [f'{f["id"]}-{m["scene"]}' for f in content['families'] for m in f['moments']
               if f'art/{f["id"]}-{m["scene"]}.svg' not in files]
    if missing:
        raise SiteError(f'pictures missing (run node site/art/build_art.js): {", ".join(missing)}')
    plan, plan_lock = brief.load(), brief.read_lock()
    problems = brief.validate(plan, content) + brief.lock_problems(plan, plan_lock)
    if problems:
        raise SiteError('The state of the plan:\n  ' + '\n  '.join(problems))
    plan_gone, plan_changed = day.drift(plan, plan_lock)
    if plan_gone and strict:
        raise SiteError('Source drift in the brief (reread these claims, then build_brief.py --pin):\n  ' + '\n  '.join(plan_gone))
    gone, changed = gone + plan_gone, sorted(set(changed) | set(plan_changed))
    outs = brief.resolve(plan, content, ROOT)
    cites = Cites(content, outs)
    text = {'index.html': day_page(content, outs, cites)}
    text['plan.html'] = page(plan['title'] + ': A day in 2050', plan['description'],
                             brief.render(plan, outs, lambda raw, where='plan': safe_text(cites, raw, 'plan ' + where), REPO), 'plan')
    text['claims.html'], text['claims.json'] = register(content, outs, lock, cites, plan, plan_lock)
    criteria = read_csv(CRITERIA)
    text['toolkit.html'] = toolkit_page(read_csv(TOOLKIT), criteria)
    text['site.css'] = css(tokens())
    text['site.js'] = (HERE / 'site.js').read_text(encoding='utf-8')
    for k, v in text.items():
        files[k] = v.encode('utf-8')
    manifest = {'role': 'Generated by models/tools/public-product/site/build_site.py; never edit by hand. Published as a research preview from main by .github/workflows/pages.yml.',
                'evidence_pinned_to': content['source_commit'],
                'brief_pinned_to': plan['source_commit'],
                'model_outputs': {k: {'figure': v['text'], 'file': v['spec'].get('file', 'derived')} for k, v in sorted(outs.items())},
                'files': {k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())}}
    files['manifest.json'] = (json.dumps(manifest, indent=1) + '\n').encode('utf-8')
    return files, gone, changed


def compare(files, out):
    """Paths that differ from `out`, and stale files in `out` the build no longer writes (review shots excepted)."""
    stale = [k for k, v in files.items() if not (out / k).is_file() or (out / k).read_bytes() != v]
    keep = set(files) | {'README.md'}
    extra = [str(p.relative_to(out)) for p in out.rglob('*') if p.is_file()
             and str(p.relative_to(out)) not in keep and not p.name.startswith('review-')]
    return stale, extra


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='fail if public/site/ is not what the build writes')
    mode.add_argument('--report', action='store_true', help='as --check, but a stale page or source drift only warns')
    ap.add_argument('--out', type=Path, default=OUT)
    a = ap.parse_args(argv)
    try:
        files, gone, changed = build(strict=not a.report)
    except (SiteError, day.ContentError) as e:
        print(e, file=sys.stderr)
        return 1
    if gone or changed:
        print('REVIEW the front door\'s claims (source drift since the pin; not an error in your change):')
        for g in gone:
            print('  ' + g)
        if changed:
            print(f'  cited files changed since the pin: {len(changed)}; claims citing them: '
                  f'{", ".join(day.claims_citing(day.load(), set(changed)) + day.claims_citing(brief.load(), set(changed)))}')
    if a.check or a.report:
        stale, extra = compare(files, a.out)
        if stale or extra:
            msg = (f'public/site/ is not current: {", ".join(stale + extra)}. Run build_site.py and commit '
                   '(a booking that moves a model output moves the money scene).')
            if a.check:
                print(msg, file=sys.stderr)
                return 1
            print('REVIEW: ' + msg)
        else:
            print(f'The site is current: {len(files)} files; every figure traces to a passage or a model output.')
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    _, extra = compare(files, a.out)
    for k, v in files.items():
        p = a.out / k
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(v)
    for k in extra:
        (a.out / k).unlink()
    print(f'Wrote {len(files)} files to {a.out}' + (f'; removed {len(extra)} the build no longer writes.' if extra else '.'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
