# The story page: retired

Role: a marker. The October story page (`public/site/story.html`, seven illustrated essays with a claim register; PR #39) was retired in stage H step H10, as memo H4 A (`DEC-2026-11-25-21`) and the stage H audit (part 2.2) set out: its essays are replaced by the day's scenes in `../day/`, and its two stale claims (`q4`, `downside`) go with it. Status: retired, December 9, 2026.

The page, its essays, art, register and builder are in Git history (the parent of the H10 commit). `build_story.py` and `test_story.py` stay only because `models/tools/run-all.sh` and `.github/scripts/run-checks.sh` still call them; they now check that the page stays retired. A tier-3 change can drop those two lines and this folder together.
