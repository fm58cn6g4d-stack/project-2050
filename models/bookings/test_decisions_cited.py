"""Every decision the financing settlement names exists in the decision log (stage G step 7).

Role: the settlement booking's citation check, split from test_settlement_booking.py (item 25, December 4) because
it needs no rebuild: it reads `models/data/inputs/settlement.json` and `charter/decisions.md` only, in well under a
second. The fast checks run it (`bash .github/scripts/run-checks.sh --fast`), so a PR that only edits the decision
log does not need the 15-minute rebuild; the full checks run it too.
Run: python3 models/bookings/test_decisions_cited.py
"""
import json
import re
import unittest
from pathlib import Path

import settlement_booking as SB

ROOT = Path(__file__).resolve().parents[2]


class DecisionsCited(unittest.TestCase):
    def test_settlement_decisions_exist(self):
        text = (ROOT / 'charter/decisions.md').read_text()
        ids = set(re.findall(r'DEC-\d{4}-\d{2}-\d{2}-\d{2}', json.dumps(SB.doc())))
        self.assertTrue(ids)
        for d in ids:
            self.assertIn('| %s |' % d, text, d)


if __name__ == '__main__':
    unittest.main()
