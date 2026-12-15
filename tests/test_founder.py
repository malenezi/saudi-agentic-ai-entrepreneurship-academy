# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The founder layer: Start here, Quick wins, Cases by problem, the unified library and the shared navigation.

What these tests hold: every page is current; every link resolves to a file, and every anchor to a heading; every
journey has all its parts; a quick win states a time only when a resource states it; the library carries the venture
tools and the hub's records; and every generated page shows the same navigation.
"""
import glob
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_catalog  # noqa: E402
import build_founder  # noqa: E402
import founder_data  # noqa: E402
import site_nav  # noqa: E402

PAGES = ["start.html", "start.en.html", "quick-wins.html", "quick-wins.en.html", "cases.html", "cases.en.html"]


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    return set(re.findall(r'\sid="([^"]+)"', read(path)))


class Pages(unittest.TestCase):
    def test_generated_pages_are_up_to_date(self):
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_founder.py"), "--check"], cwd=ROOT,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_each_page_declares_language_and_is_shareable(self):
        for name in PAGES:
            page = read(name)
            lang = "en" if ".en." in name else "ar"
            self.assertIn('<html lang="%s" dir="%s"' % (lang, "ltr" if lang == "en" else "rtl"), page, name)
            self.assertEqual(len(re.findall(r"<h1[ >]", page)), 1, name)
            for tag in ('rel="canonical"', 'hreflang="ar"', 'hreflang="en"', 'property="og:title"', 'property="og:description"',
                        'property="og:image"', 'name="twitter:card"', 'application/ld+json', 'class="skip"'):
                self.assertIn(tag, page, "%s: %s" % (name, tag))

    def test_every_link_resolves_and_every_anchor_exists(self):
        for name in PAGES:
            page = read(name)
            own = ids_of(name)
            for href in re.findall(r'href="([^"]+)"', page):
                if href.startswith(("http", "data:", "mailto:")):
                    continue
                path, _, anchor = href.partition("#")
                if not path:
                    self.assertIn(anchor, own, "%s: #%s" % (name, anchor))
                    continue
                path = path.split("?")[0]
                self.assertTrue(os.path.exists(os.path.join(ROOT, path)), "%s: %s" % (name, href))
                if anchor and path.endswith(".html"):
                    self.assertIn(anchor, ids_of(path), "%s: %s" % (name, href))

    def test_no_tracking_and_no_outside_script(self):
        for name in PAGES:
            page = read(name)
            for src in re.findall(r'<script[^>]+src="([^"]+)"', page):
                self.assertTrue(src.startswith("assets/site/"), "%s: %s" % (name, src))
        script = read("assets", "site", "finder.js")
        for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage", "document.cookie"):
            self.assertNotIn(call, script)


class Data(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.refs = build_founder.Refs()

    def test_six_journeys_each_complete(self):
        self.assertEqual([j["id"] for j in founder_data.JOURNEYS], ["idea", "problem", "opportunity", "build", "customer", "scale"])
        for j in founder_data.JOURNEYS:
            for key in ("ar", "en", "goal_ar", "goal_en", "start", "tools", "domains", "cases", "activity", "next", "learn"):
                self.assertTrue(j[key], "%s: %s" % (j["id"], key))
            for ref in j["start"] + j["tools"] + j["domains"] + j["cases"] + j["learn"] + [j["activity"]]:
                self.refs.get(ref)  # raises if it does not resolve
            self.assertTrue(all(self.refs.items[x]["type"] == "domain" for x in j["domains"]), j["id"])

    def test_six_quick_wins_with_steps_and_outputs(self):
        self.assertEqual(len(founder_data.QUICK_WINS), 6)
        for q in founder_data.QUICK_WINS:
            self.assertGreaterEqual(len(q["steps"]), 3, q["id"])
            self.assertTrue(q["out_ar"] and q["out_en"], q["id"])
            # A time only when a resource states it, and the resource is named on the page.
            self.assertEqual(bool(q["time_ar"]), bool(q["source"]), q["id"])
            self.assertEqual(bool(q["time_ar"]), bool(q["time_en"]), q["id"])
            for _ar, _en, refs in q["steps"]:
                for ref in refs:
                    self.refs.get(ref)

    def test_every_journey_next_step_points_to_a_quick_win(self):
        wins = {q["id"] for q in founder_data.QUICK_WINS}
        for j in founder_data.JOURNEYS:
            for href in (j["next"][0], j["next"][2]):
                page, anchor = href.split("#")
                self.assertIn(page, ("quick-wins.html", "quick-wins.en.html"))
                self.assertIn(anchor, wins)

    def test_operating_cases_carry_the_grade_of_the_case_index(self):
        grades = self.refs.grades
        self.assertGreaterEqual(len(grades), 15)
        for p in founder_data.PROBLEMS:
            self.assertGreaterEqual(len(p["refs"]), 3, p["id"])
            for ref in p["refs"]:
                r = self.refs.get(ref)
                self.assertTrue(r["badge"], "%s has no evidence label" % ref)

    def test_case_cards_take_sector_and_lesson_from_the_case_index(self):
        index = read("06-case-studies", "README.md")
        rows = self.refs.rows
        self.assertEqual(len(rows), len(self.refs.grades))
        for path, row in rows.items():
            self.assertIn(row["where"], index, path)
            self.assertIn(row["lesson"], index, path)
            self.assertEqual(row["saudi"], path.startswith("06-case-studies/saudi/"), path)
            if not row["saudi"]:
                self.assertIn(row["where"], build_founder.WHERE_EN, "no English label for " + row["where"])
        startups = read("06-case-studies", "saudi-agentic-startups.md").replace("**", "")
        self.assertEqual(len(self.refs.lessons), 12)
        for n, lesson in self.refs.lessons.items():
            self.assertIn(lesson, re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", startups), "startup %s" % n)

    def test_cases_page_keeps_market_cases_apart_from_practice_material(self):
        for name in ("cases.html", "cases.en.html"):
            page = read(name)
            for p in founder_data.PROBLEMS:
                section = page[page.index('<section class="journey problem" id="%s"' % p["id"]):]
                section = section[:section.index("</section>")]
                cards, practice = section.partition('<div class="practice">')[::2]
                market = [r for r in map(self.refs.get, p["refs"]) if r["badge"][2] != "x"]
                invented = [r for r in map(self.refs.get, p["refs"]) if r["badge"][2] == "x"]
                self.assertEqual(cards.count('<li class="case '), len(market), "%s %s" % (name, p["id"]))
                self.assertNotIn('class="case x"', cards)
                self.assertEqual(practice.count("<li>"), len(invented), "%s %s" % (name, p["id"]))
                for r in market:
                    if r["lesson"]:
                        self.assertIn(build_founder.e(r["lesson"]), cards)

    def test_cases_filter_script_sends_and_stores_nothing(self):
        script = read("assets", "site", "cases.js")
        for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage", "document.cookie"):
            self.assertNotIn(call, script)
        self.assertIn('id="casefilter" hidden', read("cases.html"), "the filter bar is hidden until the script runs")

    def test_arabic_case_counts_agree_in_number(self):
        self.assertEqual(build_founder.case_count(2, "ar"), "حالتان")
        self.assertIn("حالات", build_founder.case_count(4, "ar"))
        self.assertIn("حالة", build_founder.case_count(11, "ar"))
        self.assertEqual(build_founder.case_count(1, "en"), "1 case")

    def test_invented_material_is_never_labelled_as_evidence(self):
        for p in founder_data.PROBLEMS:
            for ref in p["refs"]:
                r = self.refs.get(ref)
                if ref.startswith(("scenario:", "challenge:")) or ref == founder_data.G["venture"]:
                    self.assertEqual(r["badge"][2], "x", ref)

    def test_the_finder_suggests_only_catalog_resources(self):
        blob = re.search(r'<script type="application/json" id="finder-data">(.*?)</script>', read("start.html"), re.S).group(1)
        data = json.loads(blob.replace("<\\/", "</"))
        catalog = {it["id"] for it in build_catalog.catalog()["items"]}
        self.assertEqual({row[0] for row in data["items"]}, catalog)


class Library(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_catalog.catalog()

    def test_the_library_carries_the_venture_tools_and_the_hub_records(self):
        items = self.data["items"]
        hub = json.loads(read("hub", "resources.json"))["resources"]
        self.assertEqual(sum(1 for it in items if it["type"] == "external"), len(hub))
        tools = [it for it in items if it["p"].startswith("venture/") and it["p"].endswith(".html")]
        self.assertEqual(len(tools), 12)
        for it in tools:
            self.assertTrue(it["problem_ar"] and it["time_ar"] and it["out_ar"], it["p"])
        for it in items:
            if it["type"] == "external":
                self.assertTrue(it["href_ar"].startswith("hub.html#SFH-") and it["href"].startswith("hub.en.html#SFH-"), it["p"])
                self.assertIn(it["href_ar"].split("#")[1], ids_of("hub.html"))
                self.assertIn(it["verified"], ("verified", "partial"))

    def test_every_resource_has_a_language(self):
        for it in self.data["items"]:
            self.assertTrue(set(it["lang"]) <= {"ar", "en"} and it["lang"], it["p"])

    def test_domain_tags_follow_the_rule(self):
        self.assertEqual([d["id"] for d in self.data["domains"]], ["%02d" % n for n in range(1, 13)])
        tagged = [it for it in self.data["items"] if it["dom"]]
        self.assertGreater(len(tagged), 50)
        for it in tagged:
            self.assertEqual(it["dom"], build_catalog.domains_of(it), it["p"])
            if it["type"] == "domain":
                self.assertIn(it["p"].split("/")[1][:2], it["dom"], it["p"])
        self.assertFalse(any(it["dom"] for it in self.data["items"] if it["type"] == "external"))  # no rule reaches them

    def test_the_hub_entry_counts_the_hub(self):
        hub = json.loads(read("hub", "resources.json"))["resources"]
        entry = [it for it in self.data["items"] if it["p"] == "hub.html"][0]
        self.assertTrue(entry["d_en"].startswith("%d external resources" % len(hub)))


class Navigation(unittest.TestCase):
    """One navigation on every generated page, in the same order."""

    def check(self, path, lang, prefix=""):
        page = read(path)
        found = [href for href in re.findall(r'<a href="([^"]+)"', page)]
        expected = [prefix + target for _label, target in site_nav.items(lang)]
        positions = [found.index(t) if t in found else -1 for t in expected]
        self.assertNotIn(-1, positions, "%s lacks %s" % (path, [t for t, p in zip(expected, positions) if p == -1]))
        self.assertEqual(positions, sorted(positions), "%s: navigation out of order" % path)

    def test_root_pages(self):
        for path, lang in [("index.html", "ar"), ("index.en.html", "en"), ("explore.html", "ar"), ("explore.en.html", "en"),
                           ("hub.html", "ar"), ("hub.en.html", "en"), ("diagnostic.html", "ar"), ("diagnostic.en.html", "en"),
                           ("library.html", "ar"), ("tools.html", "ar")] + [(p, "en" if ".en." in p else "ar") for p in PAGES]:
            self.check(path, lang)

    def test_venture_and_static_pages(self):
        self.check("venture/index.html", "ar", "../")
        self.check("venture/index.en.html", "en", "../")
        self.check("venture/pilot.html", "ar", "../")
        for path in ["pages/README.html", "pages/guides/01-discover-and-validate-an-opportunity.html",
                     "pages/06-case-studies/saudi/panda.html"]:
            depth = path.count("/")
            self.check(path, "ar", "../" * depth)

    def test_every_target_exists(self):
        for target in site_nav.targets():
            self.assertTrue(os.path.exists(os.path.join(ROOT, target)), target)

    def test_sitemap_lists_the_founder_pages(self):
        sitemap = read("sitemap.xml")
        for name in PAGES:
            self.assertIn("/" + name + "</loc>", sitemap, name)


if __name__ == "__main__":
    unittest.main()
