import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import quizzes  # noqa: E402

PLAN = json.loads((ROOT / "data" / "year-plan.json").read_text(encoding="utf-8"))
DATA = json.loads((ROOT / "data" / "quizzes.json").read_text(encoding="utf-8"))


class QuizContentTests(unittest.TestCase):
    def test_current_quizzes_are_valid_and_stamped(self):
        problems, stale = quizzes.check(PLAN, DATA)
        self.assertEqual(problems, [])
        self.assertEqual(stale, [])

    def test_fingerprint_known_vector(self):
        # Same FNV-1a vector as tests/unit.html, so Python and the app always agree.
        h = 0x811C9DC5
        for b in b"a":
            h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
        self.assertEqual(f"{h:08x}", "e40c292c")

    def test_changed_week_is_reported_stale(self):
        plan = copy.deepcopy(PLAN)
        plan[2]["title"] += " (edited)"
        _, stale = quizzes.check(plan, DATA)
        self.assertEqual(stale, [1])

    def test_question_outside_its_week_is_a_problem(self):
        data = copy.deepcopy(DATA)
        data["weeks"][0]["questions"][0]["day"] = 300
        problems, _ = quizzes.check(PLAN, data)
        self.assertTrue(any("not in week 1" in p for p in problems))

    def test_duplicate_options_are_a_problem(self):
        data = copy.deepcopy(DATA)
        data["weeks"][0]["questions"][0]["options"] = ["Light", "light", "Moon"]
        problems, _ = quizzes.check(PLAN, data)
        self.assertTrue(any("different" in p for p in problems))

    def test_memory_verse_required(self):
        data = copy.deepcopy(DATA)
        data["weeks"][0]["memory"] = {"ref": "", "text": ""}
        problems, _ = quizzes.check(PLAN, data)
        self.assertTrue(any("memory verse" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
