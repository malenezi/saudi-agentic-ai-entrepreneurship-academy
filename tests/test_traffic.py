# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The traffic recorder keeps old days, takes newer figures for a day seen again, and leaves the files well formed."""
import csv
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import record_traffic as rt  # noqa: E402


class Merge(unittest.TestCase):
    def test_old_days_are_kept_and_a_repeated_day_takes_the_newer_figure(self):
        old = [{"date": "2026-11-01", "views": "5", "unique_views": "2", "clones": "1", "unique_clones": "1"},
               {"date": "2026-11-15", "views": "3", "unique_views": "1", "clones": "0", "unique_clones": "0"}]
        views = {"views": [{"timestamp": "2026-11-15T00:00:00Z", "count": 9, "uniques": 4},
                           {"timestamp": "2026-11-16T00:00:00Z", "count": 2, "uniques": 1}]}
        clones = {"clones": [{"timestamp": "2026-11-16T00:00:00Z", "count": 7, "uniques": 3}]}
        rows = rt.merge_daily(old, views, clones)
        self.assertEqual([r["date"] for r in rows], ["2026-11-01", "2026-11-15", "2026-11-16"])
        self.assertEqual(rows[0]["views"], "5")
        self.assertEqual((rows[1]["views"], rows[1]["unique_views"]), ("9", "4"))
        self.assertEqual((rows[2]["clones"], rows[2]["views"]), ("7", "2"))

    def test_a_second_recording_on_the_same_day_replaces_the_first(self):
        first = rt.merge_referrers([], [{"referrer": "a", "count": 1, "uniques": 1}], "2026-12-01")
        again = rt.merge_referrers(first, [{"referrer": "a", "count": 3, "uniques": 2}, {"referrer": "b", "count": 5, "uniques": 1}], "2026-12-01")
        self.assertEqual([(r["referrer"], r["views_14d"]) for r in again], [("b", "5"), ("a", "3")])
        later = rt.merge_referrers(again, [], "2026-12-15")
        self.assertEqual(len(later), 2)


class RecordedFiles(unittest.TestCase):
    def test_recorded_files_have_the_expected_columns_and_sorted_unique_days(self):
        with open(os.path.join(ROOT, "impact", "traffic.csv"), encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            self.assertEqual(reader.fieldnames, rt.DAILY_FIELDS)
            dates = [r["date"] for r in reader]
        self.assertEqual(dates, sorted(set(dates)))
        with open(os.path.join(ROOT, "impact", "referrers.csv"), encoding="utf-8", newline="") as f:
            self.assertEqual(csv.DictReader(f).fieldnames, rt.REF_FIELDS)


if __name__ == "__main__":
    unittest.main()
