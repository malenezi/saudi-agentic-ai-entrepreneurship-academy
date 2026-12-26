# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The Arabic twins of framework pages agree with their main pages, and check dates reach the reader."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_twins  # noqa: E402
import build_catalog  # noqa: E402


class Twins(unittest.TestCase):
    def test_every_twin_pair_agrees(self):
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check_twins.py")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("14 twin pair(s) checked", result.stdout)

    def test_the_checker_catches_a_figure_changed_in_one_language(self):
        with tempfile.TemporaryDirectory() as d:
            main, twin = os.path.join(d, "p.md"), os.path.join(d, "p.ar.md")
            with open(main, "w", encoding="utf-8") as f:
                f.write("Last reviewed: 20 November 2026\n\n| a | b |\n|---|---|\n| VAT | SAR 375,000 (A53) [x](y.md) |\n")
            with open(twin, "w", encoding="utf-8") as f:
                f.write("آخر مراجعة: ١٦ نوفمبر 2026\n\n| أ | ب |\n|---|---|\n| الضريبة | 357,000 ريال (A53) |\n")
            from pathlib import Path
            problems = check_twins.compare(Path(main), Path(twin))
        self.assertTrue(any("figures" in p for p in problems), problems)
        self.assertTrue(any("review date" in p for p in problems), problems)
        self.assertTrue(any("links" in p for p in problems), problems)


class CheckDates(unittest.TestCase):
    def test_framework_pages_carry_their_check_date_into_the_catalogue_and_the_page(self):
        data = json.loads(open(os.path.join(ROOT, "catalog", "catalog.json"), encoding="utf-8").read())
        dated = {it["p"]: it["checked"] for it in data["items"] if it.get("checked")}
        self.assertEqual(dated.get("02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md"), "2026-11-20")
        self.assertGreaterEqual(sum(1 for p in dated if p.startswith("02-")), 30)
        self.assertFalse(any(p.startswith("guides/") for p in dated))  # a guide's review date is not a source check
        with open(os.path.join(ROOT, "pages", "02-saudi-market-knowledge-framework", "06-funding-investment", "funding-directory.html"), encoding="utf-8") as f:
            # The page is written in English, so its status line is in English (tools/build_pages.py, 26 December 2026).
            self.assertIn("Sources last checked in full: 20 November 2026", f.read())

    def test_the_directory_can_filter_by_check_age(self):
        for name in ("explore.html", "explore.en.html"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                page = f.read()
            self.assertIn('id="checked"', page)
            self.assertIn("days <= 90", page)

    def test_date_parsing(self):
        self.assertEqual(build_catalog.checked("02-saudi-market-knowledge-framework/regulatory-register.md"), "2026-11-16")
        self.assertEqual(build_catalog.checked("guides/README.md"), "")


if __name__ == "__main__":
    unittest.main()
