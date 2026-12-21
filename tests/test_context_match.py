"""Context matching between a provision and a requirement.

A verification requirement that names a register jurisdiction and a governing
authority is met for certain only by a provision that states both with the
same values. A provision that omits one is a candidate supplier, one that
states a different value is no supplier.
"""

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

from model import Model   # noqa: E402

REQUIRED = "jurisdiction=CH; governing-authority=municipality"


class ContextMatch(unittest.TestCase):
    def setUp(self):
        self.m = Model.__new__(Model)

    def test_both_values_match_is_confirmed(self):
        self.assertEqual(self.m.context_match("jurisdiction=CH; governing-authority=municipality", REQUIRED),
                         "confirmed")
        self.assertTrue(self.m.context_compatible("jurisdiction=CH; governing-authority=municipality", REQUIRED))

    def test_conflicting_value_is_no_match(self):
        self.assertEqual(self.m.context_match("jurisdiction=CH; governing-authority=canton", REQUIRED), "conflict")
        self.assertFalse(self.m.context_compatible("jurisdiction=DE; governing-authority=municipality", REQUIRED))

    def test_omitted_value_is_only_a_candidate(self):
        self.assertEqual(self.m.context_match("jurisdiction=CH", REQUIRED), "candidate")
        self.assertEqual(self.m.context_match("", REQUIRED), "candidate")
        self.assertTrue(self.m.context_compatible("jurisdiction=CH", REQUIRED))

    def test_requirement_without_context_is_met_by_anything(self):
        self.assertEqual(self.m.context_match("jurisdiction=CH", ""), "confirmed")
        self.assertEqual(self.m.context_match("", ""), "confirmed")

    def test_no_freshness_key(self):
        import validate
        self.assertNotIn("freshness", validate.CONTEXT_KEYS)


if __name__ == "__main__":
    unittest.main()
