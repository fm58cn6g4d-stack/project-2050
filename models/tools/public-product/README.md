# The public product: builders for the site

Role: the code and content behind `public/site/` (stage H, steps H8 to H10, and the state of the plan brief). Status: **draft for Espen's review; nothing is published or deployed** (`DEC-2026-11-25-19`). The October edition's builder that used to live here (`build.py`, `content.json` and the rest) was retired in step H10 with its pages; it is in Git history.

| Folder | Step | Role |
| --- | --- | --- |
| [`day/`](day/README.md) | H8 | The day's content (`day.json`: three families, eleven scenes, the claim register), its checks and pin (`build_day.py`), the model-output reader (`outputs.py`), and a plain preview |
| [`design/`](design/README.md) | H9 | Direction C: the tokens, the contrast check, the frames, the art briefs, the people |
| [`site/`](site/README.md) | H10 | The site builder, its styles and script, the illustrations, the fonts, the browser checks |
| [`brief/`](brief/README.md) | Brief (`DEC-2026-12-04-27`, item 24) | The state of the plan: its text and claims (`plan.json`), the extra output readers (`figures.py`), its checks and pin (`build_brief.py`) and tests |
| [`docs/`](docs/build_docs.py) | H8 | Per-model docs pages, generated at build time and never committed |
| [`story/`](story/README.md) | — | Retired: a check that the October story page stays retired |

Build and check everything:

```bash
python3 models/tools/public-product/day/build_day.py --check
python3 models/tools/public-product/day/test_day.py
node models/tools/public-product/site/art/build_art.js        # only after changing the pictures
python3 models/tools/public-product/site/build_site.py --check
python3 models/tools/public-product/site/test_site.py
python3 models/tools/public-product/brief/build_brief.py --check
python3 models/tools/public-product/brief/test_brief.py
node models/tools/public-product/site/browser_check.cjs
python3 models/tools/public-product/design/check_tokens.py
python3 models/tools/public-product/docs/build_docs.py --check
```
