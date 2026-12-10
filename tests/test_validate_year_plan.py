"""Unit tests for scripts/validate_year_plan.py.  Run: py -m unittest discover tests"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_year_plan import validate  # noqa: E402

PLAN = json.loads((ROOT / "data" / "year-plan.json").read_text(encoding="utf-8"))
WEEKS = json.loads((ROOT / "data" / "weeks.json").read_text(encoding="utf-8"))


class ValidatorTests(unittest.TestCase):
    def plan(self):
        return copy.deepcopy(PLAN)

    def assertProblem(self, plan, fragment, weeks=None):
        problems = validate(plan, weeks)
        self.assertTrue(any(fragment in p for p in problems), f"expected {fragment!r} in {problems}")

    def test_canonical_plan_is_valid(self):
        self.assertEqual(validate(self.plan(), WEEKS), [])

    def test_wrong_count(self):
        self.assertProblem(self.plan()[:-1], "Expected exactly 365")

    def test_duplicate_day(self):
        p = self.plan(); p[9]["day"] = 9
        self.assertProblem(p, "Day 9 appears 2 times")

    def test_out_of_sequence(self):
        p = self.plan(); p[3], p[4] = p[4], p[3]
        self.assertProblem(p, "out of sequence")

    def test_missing_field(self):
        p = self.plan(); del p[20]["pray"]
        self.assertProblem(p, "missing 'pray'")

    def test_blank_field(self):
        p = self.plan(); p[20]["do"] = "   "
        self.assertProblem(p, "blank 'do'")

    def test_bad_week(self):
        p = self.plan(); p[30]["week"] = 9
        self.assertProblem(p, "should be in week 5")

    def test_empty_scripture(self):
        p = self.plan(); p[40]["scripture"] = ""
        self.assertProblem(p, "blank 'scripture'")

    def test_placeholder(self):
        p = self.plan(); p[50]["discover"] = "TODO write this"
        self.assertProblem(p, "placeholder")

    def test_finale_week(self):
        p = self.plan(); p[364]["week"] = 52
        self.assertProblem(p, "Day 365 must be stored as week 53")

    def test_duplicate_title(self):
        p = self.plan(); p[100]["title"] = p[101]["title"]
        self.assertProblem(p, "Duplicate daily title")

    def test_duplicate_prompt(self):
        p = self.plan(); p[100]["familyPrompt"] = p[200]["familyPrompt"]
        self.assertProblem(p, "Duplicate 'familyPrompt'")

    def test_weeks_theme_mismatch(self):
        w = copy.deepcopy(WEEKS); w[4]["theme"] = "Something else"
        self.assertProblem(self.plan(), "weeks.json week 5 theme", w)

    def test_references_with_verse_lists_are_valid(self):
        p = self.plan(); p[0]["scripture"] = "John 9:1-12,35-41"
        self.assertEqual(validate(p), [])


if __name__ == "__main__":
    unittest.main()
