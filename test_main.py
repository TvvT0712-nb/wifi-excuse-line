"""Tests for the Wi-Fi excuse one-liner entry."""

import os
import tempfile
import unittest

import main


class TestCandidates(unittest.TestCase):
    def test_pool_has_at_least_fifteen(self):
        self.assertGreaterEqual(len(main.CANDIDATES), 15)

    def test_every_candidate_single_line_within_limit(self):
        for candidate in main.CANDIDATES:
            line = candidate[0]
            self.assertTrue(line.strip())
            self.assertNotIn("\n", line)
            self.assertNotIn("\r", line)
            self.assertLessEqual(len(line), 200)

    def test_candidates_are_distinct(self):
        lines = [c[0] for c in main.CANDIDATES]
        self.assertEqual(len(lines), len(set(lines)))

    def test_scores_are_in_range(self):
        for candidate in main.CANDIDATES:
            for value in candidate[1:]:
                self.assertGreaterEqual(value, 1)
                self.assertLessEqual(value, 5)

    def test_unique_winner(self):
        totals = [main.score(c) for c in main.CANDIDATES]
        self.assertEqual(totals.count(max(totals)), 1)

    def test_winner_is_the_tiny_landlord_line(self):
        self.assertIn("tiny landlord", main.best_line())

    def test_write_entry_single_line_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            line = main.write_entry(path)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, line)
            self.assertNotIn("\n", content)
            self.assertLessEqual(len(content), 200)


if __name__ == "__main__":
    unittest.main()
