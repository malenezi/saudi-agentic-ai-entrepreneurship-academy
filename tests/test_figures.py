# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The counts written as text in the READMEs, the identity page and the infographic match the repository."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_figures  # noqa: E402


class Numbers(unittest.TestCase):
    def test_digits_english_and_arabic_words_are_read(self):
        cases = {"87": 87, "Eighty-seven": 87, "twenty-two": 22, "Fifteen": 15, "four": 4,
                 "سبع وثمانون": 87, "اثنا عشر": 12, "خمسة عشر": 15, "خمس عشرة": 15, "الثمانية والعشرون": 28,
                 "الاثنا عشر": 12, "الأربع": 4, "ثمانٍ": 8, "اثنتان وعشرون": 22, "الثمانية عشر": 18}
        for text, value in cases.items():
            self.assertEqual(check_figures.number(text), value, text)

    def test_an_unknown_word_is_an_error_not_a_zero(self):
        with self.assertRaises(KeyError):
            check_figures.number("many")


class Claims(unittest.TestCase):
    def test_every_written_count_matches_the_repository(self):
        self.assertEqual(check_figures.problems(), [])

    def test_a_stale_count_is_caught(self):
        counts = check_figures.truth()
        counts["method"] += 1
        found = check_figures.problems(counts=counts)
        self.assertTrue(found)
        self.assertTrue(all("method" in line for line in found))

    def test_a_reworded_sentence_is_reported_rather_than_skipped(self):
        found = check_figures.problems(claims=[("README.md", r"no such sentence (?P<n>\d+)", "method")])
        self.assertEqual(len(found), 1)
        self.assertIn("not found", found[0])

    def test_the_landing_pages_and_infographic_cover_the_main_counts(self):
        keys = {key for rel, _, key in check_figures.CLAIMS if rel.startswith("assets/infographics/saaea-")}
        self.assertTrue({"domains", "agent", "templates", "calculator", "labs", "hub", "method", "lesson", "hours"} <= keys)


if __name__ == "__main__":
    unittest.main()
