import unittest
from unittest.mock import patch

import context_eval as cv


class ContextTest(unittest.TestCase):
    def setUp(self):
        self.profiles = cv.load_profiles()
        self.data = cv.template(self.profiles)
        self.data.update(model="fixture", trial="offline")
        self.rows = self.data["responses"]
        for key, picks in zip(cv.VIEWS, ("A B C D", "G F C B", "A D E H")):
            self.rows[key]["answer"] = picks + "\nTest explanation"

    def test_only_requested_columns(self):
        with patch.object(cv, "read_csv", side_effect=AssertionError):
            prompts = cv.prompts(self.profiles)
        for key, columns in cv.VIEWS.items():
            lines = prompts[key].splitlines()
            self.assertEqual(lines[-9].split(), ["ID", *map(str.upper, columns)])
            for line, (team, row) in zip(lines[-8:], self.profiles.items()):
                self.assertEqual(line.split(), [team] + [row[c] for c in columns])
            for outcome in cv.read_csv("outcomes.csv"):
                self.assertNotIn(outcome["team"], prompts[key])

    def test_paired(self):
        result = cv.evaluate(self.data, self.profiles)
        self.assertEqual(result["net_sort"]["matches"], 2)
        rows = result["responses"]
        self.assertEqual([r["matches"] for r in rows.values()], [2, 4, 0])
        self.assertEqual(rows["quadrants"]["added"], ["F", "G"])
        self.assertEqual(rows["quadrants"]["dropped"], ["A", "D"])

    def test_invalid_response(self):
        for bad in ("", "A B C D", "A A B C\nwhy", "A B C X\nwhy"):
            self.rows["combined"]["answer"] = bad
            with self.assertRaises(ValueError):
                cv.evaluate(self.data, self.profiles)

    def test_modified_or_missing_condition(self):
        self.rows["net"]["prompt"] += " extra evidence"
        with self.assertRaises(ValueError):
            cv.evaluate(self.data, self.profiles)
        del self.rows["net"]
        with self.assertRaises(ValueError):
            cv.evaluate(self.data, self.profiles)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            cv.unique([("net", {}), ("net", {})])
