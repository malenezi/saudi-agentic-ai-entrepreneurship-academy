# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Tests that keep the Venture Challenge documents consistent with each other and with the journey.

They prove the rubric adds up, the step table is complete and the cohort size agrees with the impact ledger.
They prove nothing about whether the rubric selects well: it has been applied to no one.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Rubric(unittest.TestCase):
    TEXT = read("challenge", "selection-rubric.md")

    def rows(self):
        found = []
        for line in self.TEXT.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 7 and cells[1].isdigit() and cells[2].isdigit():
                found.append((cells[0], int(cells[1]), int(cells[2])))
        return found

    def test_five_criteria_and_each_maximum_is_weight_times_three(self):
        rows = self.rows()
        self.assertEqual(len(rows), 5)
        for name, weight, maximum in rows:
            self.assertEqual(maximum, weight * 3, name)

    def test_stated_total_and_threshold_agree_with_the_table(self):
        total = sum(maximum for _, _, maximum in self.rows())
        self.assertIn("**المجموع الأعلى: %d.**" % total, self.TEXT)
        self.assertIn("**the highest total is %d.**" % total, self.TEXT)
        threshold = int(re.search(r"بلغ \*\*(\d+) درجات فأكثر", self.TEXT).group(1))
        self.assertIn("scoring **%d or more**" % threshold, self.TEXT)
        self.assertTrue(0 < threshold <= total)

    def test_cohort_size_matches_the_impact_ledger_target(self):
        cohort = int(re.search(r"اثني عشر مشاركاً", self.TEXT) is not None) * 12
        self.assertEqual(cohort, 12)
        self.assertIn("(12 مشاركاً)", read("impact", "README.md"))
        self.assertIn("up to twelve", self.TEXT)

    def test_application_form_asks_the_question_the_rubric_scores(self):
        form = read(".github", "ISSUE_TEMPLATE", "challenge-application.md")
        self.assertIn("ثماني مقابلات", form)
        self.assertIn("Eight interviews", form)
        self.assertIn("minimum 9", form)


class StepTable(unittest.TestCase):
    TEXT = read("challenge", "README.md")

    def test_sixteen_steps_numbered_once_and_in_order(self):
        numbers = [int(m.group(1)) for m in re.finditer(r"^\| (\d+) \|", self.TEXT, re.M)]
        self.assertEqual(numbers, list(range(1, 17)))

    def test_steps_that_sit_on_gates_link_to_the_journey_gates(self):
        gates = read("journey", "gates.md")
        for number, anchor in ((1, "بوابة-الاجتياز-1-دليل-مثبت-على-المشكلة"), (2, "بوابة-الاجتياز-2-تشغيل-الوكيل-في-وضع-الظل-داخل-منشأة-حقيقية"),
                               (3, "بوابة-الاجتياز-3-إثبات-سداد-المنشأة-مقابل-التجربة")):
            self.assertTrue(("../journey/gates.md#" + anchor) in self.TEXT, anchor)
            self.assertTrue(("## بوابة الاجتياز %d:" % number) in gates, number)

    def test_the_completion_is_declared_as_such_in_both_languages(self):
        self.assertIn("استكمال لم يرد في النص المتاح", self.TEXT)
        self.assertIn("Steps 14 to 16 are a completion", self.TEXT)

    def test_it_is_stated_that_nothing_is_open(self):
        self.assertIn("Not open", self.TEXT)
        self.assertIn("no one has applied", self.TEXT)


if __name__ == "__main__":
    unittest.main()
