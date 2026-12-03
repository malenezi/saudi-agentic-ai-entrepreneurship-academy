# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The Founder Resource Hub: its records, its rules and its pages."""
import copy
import datetime
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_hub  # noqa: E402


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Records(unittest.TestCase):
    def setUp(self):
        self.res, self.jour = build_hub.load()

    def test_the_hub_is_valid_and_its_pages_are_current(self):
        self.assertEqual(build_hub.validate(self.res, self.jour), [])
        out = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_hub.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_every_category_and_every_journey_from_the_brief_is_covered(self):
        cats = {r["category"] for r in self.res["resources"]}
        self.assertEqual(cats, {c[0] for c in build_hub.CATEGORIES})
        self.assertEqual({j["id"] for j in self.jour["journeys"]},
                         {"start", "validate", "funding", "regulation", "customers", "build-ai", "support", "expand"})
        self.assertTrue(any(r["geography"] == "global" for r in self.res["resources"]))

    def test_no_record_says_a_programme_is_open(self):
        for r in self.res["resources"]:
            self.assertEqual(r["applications"], "not-stated", r["id"])

    def test_carried_records_keep_the_funding_directory_date(self):
        fd = {e["name"]: e for e in json.loads(read("02-saudi-market-knowledge-framework", "06-funding-investment", "funding-directory.json"))["entries"]}
        carried = [r for r in self.res["resources"] if r["verification"]["method"] == "directory"]
        self.assertTrue(carried)
        for r in carried:
            self.assertEqual(r["verification"]["date"], fd[r["funding_directory"]]["last_checked"], r["id"])
            self.assertNotEqual(fd[r["funding_directory"]]["status"], "inactive", r["id"])

    def test_dates_are_not_in_the_future_and_partial_records_explain_themselves(self):
        for r in self.res["resources"]:
            v = r["verification"]
            self.assertLessEqual(datetime.date.fromisoformat(v["date"]), datetime.date.today(), r["id"])
            if v["status"] != "verified":
                self.assertTrue(v["note"], r["id"])

    def test_the_validator_catches_broken_records(self):
        cases = [
            ("applications", "open"), ("url", "http://example.com"), ("category", "misc"), ("related", ["no/such/file.md"]),
            ("score", {"credibility": 4}), ("desc_ar", "التقديم مفتوح الآن"),
        ]
        for key, value in cases:
            broken = copy.deepcopy(self.res)
            broken["resources"][0][key] = value
            self.assertTrue(build_hub.validate(broken, self.jour), key)
        broken = copy.deepcopy(self.res)
        broken["resources"].append(copy.deepcopy(broken["resources"][0]))
        self.assertTrue(any("duplicate" in p for p in build_hub.validate(broken, self.jour)))
        carried = next(i for i, r in enumerate(self.res["resources"]) if r["verification"]["method"] == "directory")
        broken = copy.deepcopy(self.res)
        broken["resources"][carried]["verification"]["date"] = "2026-12-01"
        self.assertTrue(any("funding directory" in p for p in build_hub.validate(broken, self.jour)))

    def test_tiers_follow_the_published_thresholds(self):
        rec = {"score": dict.fromkeys(["credibility", "usefulness", "relevance", "accessibility", "freshness", "ease", "impact"], 3)}
        self.assertEqual(build_hub.tier(rec), "A")
        rec["score"].update(ease=1, impact=1)  # 17
        self.assertEqual(build_hub.tier(rec), "B")
        rec["score"].update(credibility=1, usefulness=1)  # 13
        self.assertEqual(build_hub.tier(rec), "C")
        self.assertIn("19", read("hub", "README.md"))
        shortlist = [r for r in self.res["resources"] if build_hub.tier(r) == "A"]
        self.assertLess(len(shortlist), len(self.res["resources"]) / 2, "the shortlist must stay selective")

    def test_due_lists_old_records(self):
        rows = build_hub.due(self.res, today=datetime.date(2027, 6, 1))
        self.assertEqual(len(rows), len(self.res["resources"]))
        self.assertTrue(all(row[0] > 90 for row in rows))


class Pages(unittest.TestCase):
    def test_both_pages_carry_every_record_journey_and_filter(self):
        res, jour = build_hub.load()
        for name, lang in (("hub.html", "ar"), ("hub.en.html", "en")):
            page = read(name)
            self.assertIn('lang="%s"' % lang, page)
            for r in res["resources"]:
                self.assertIn('id="%s"' % r["id"], page)
                self.assertIn('href="%s"' % r["url"].replace("&", "&amp;"), page)
            for j in jour["journeys"]:
                self.assertIn('id="j-%s"' % j["id"], page)
            for f in ("f-q", "f-cat", "f-stage", "f-aud", "f-cost", "f-geo", "f-fresh", "f-tier"):
                self.assertIn('id="%s"' % f, page)
            for href in re.findall(r'href="(pages/[^"#]+)', page):
                self.assertTrue(os.path.exists(os.path.join(ROOT, href)), href)

    def test_the_script_sends_nothing_and_stores_nothing(self):
        js = read("assets", "site", "hub.js")
        for word in ("fetch(", "XMLHttpRequest", "localStorage", "sessionStorage", "sendBeacon", "document.cookie"):
            self.assertNotIn(word, js)

    def test_the_hub_is_linked_from_the_site(self):
        for name in ("index.html", "index.en.html", "sitemap.xml", "README.md", "README.en.md", "START-HERE.md"):
            self.assertIn("hub.", read(name), name)
        self.assertIn("hub.html", read("guides", "README.md"))
        self.assertIn("(catalogue.md)", read("hub", "README.md"))


if __name__ == "__main__":
    unittest.main()
