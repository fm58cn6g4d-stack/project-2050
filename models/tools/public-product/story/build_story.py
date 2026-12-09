#!/usr/bin/env python3
"""The October story page is retired (stage H step H10); this script now only checks that it stays retired.

Role: the story page (`public/site/story.html`, seven illustrated essays, and its claim register) was the
October 27 working edition (PR #39). Memo H4 A (`DEC-2026-11-25-21`) retires the essays into the day's scenes, and
step H10 removed the page, its register and its builder; they are in Git history (the last version is the parent
of the H10 commit). Its two stale claims, `q4` and `downside` (board, "Known gaps", "Public pages"), are retired
with it. `run-all.sh` and `.github/scripts/run-checks.sh` still call `build_story.py --report`; until a tier-3
change drops those lines, the call checks that no story page has come back and that the new site's builder
(`../site/build_site.py`) is in place. Status: retired, December 9, 2026. Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
GONE = ('public/site/story.html', 'public/site/story-claims.html', 'public/site/story-claims.json',
        'public/site/analysis.html', 'public/site/directions.html', 'public/site/public-map.json')
NEW = 'models/tools/public-product/site/build_site.py'


def problems(root=ROOT):
    p = [f'{g} is back: the October edition was retired in stage H step H10' for g in GONE if (root / g).exists()]
    if not (root / NEW).is_file():
        p.append(f'{NEW} is missing: the site has no builder')
    return p


def main():
    p = problems()
    if p:
        print('\n'.join(p), file=sys.stderr)
        return 1
    print('The October story page is retired (stage H step H10); the site is built by site/build_site.py.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
