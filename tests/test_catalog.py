# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The resource catalog, the directory pages, the question guides and the preservation of counted assets."""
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
import catalog_data  # noqa: E402


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def target(href):
    """The repository file a site link opens, or None for an outside link."""
    if href.startswith("http"):
        return None
    if href.startswith("read.html?p="):
        return href[len("read.html?p="):].split("#")[0]
    return href.split("?")[0].split("#")[0]  # includes pages/<path>.html, the static pages


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_catalog.catalog()
        cls.counts = build_catalog.counts(cls.data)

    def test_generated_files_are_up_to_date(self):
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_catalog.py"), "--check"],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_every_counted_asset_is_still_there(self):
        """The preservation list of the repositioning (ecosystem/migration.md): nothing counted may disappear."""
        n = self.counts
        library = json.loads(read("09-methodology-library", "library.json"))
        expected = {"lesson": 28, "course": 4, "templates": 15, "calculator": 4, "agent": 12, "workflow": 5,
                    "labs": 8, "exercise": 18, "cases": 15, "saudi_cases": 8, "domains": 12, "question": 10,
                    "method": len(library["cards"])}
        for key, value in expected.items():
            self.assertGreaterEqual(n.get(key, 0), value, key)
        self.assertGreaterEqual(len(glob.glob(os.path.join(ROOT, "03-courses", "*", "quizzes", "*-quiz.md"))), 28)

    def test_every_item_points_to_a_file_that_exists(self):
        for it in self.data["items"]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, it["p"].split("#")[0])), it["p"])  # an external record names its hub card
            for key in ("href", "href_ar"):
                path = target(it.get(key, "http"))
                if path:
                    self.assertTrue(os.path.exists(os.path.join(ROOT, path)), "%s: %s" % (it["p"], it[key]))

    def test_every_item_uses_the_vocabulary(self):
        pillars = {p[0] for p in catalog_data.PILLARS} | {""}
        audiences = {a[0] for a in catalog_data.AUDIENCES}
        tasks = {t[0] for t in catalog_data.TASKS}
        stages = {s[0] for s in catalog_data.STAGES}
        ids = set()
        for it in self.data["items"]:
            self.assertIn(it["pillar"], pillars, it["p"])
            self.assertIn(it["type"], catalog_data.TYPES, it["p"])
            self.assertTrue(set(it["aud"]) <= audiences, it["p"])
            self.assertTrue(set(it["tasks"]) <= tasks, it["p"])
            self.assertTrue(set(it["stages"]) <= stages, it["p"])
            self.assertIn(it["nature"], ("", "illustrative", "simulated", "published"), it["p"])
            self.assertTrue(it["t_ar"] and it["t_en"], it["p"])
            self.assertNotIn(it["id"], ids, "duplicate id " + it["id"])
            ids.add(it["id"])

    def test_no_resource_claims_evidence_nothing_has_reached(self):
        """Raise catalog_data.REACHED only in the pull request that adds the evidence (ecosystem/governance.md)."""
        self.assertEqual(catalog_data.REACHED, {"documented", "tested"})
        for it in self.data["items"]:
            self.assertIn(it["ev"], catalog_data.REACHED, it["p"])
        invented = [it for it in self.data["items"] if it["type"] in ("venture", "lab")]
        self.assertTrue(all(it["nature"] in ("illustrative", "") for it in invented))

    def test_every_question_has_a_guide_and_every_audience_a_route(self):
        index = read("guides", "README.md")
        for tid, guide, _ar, _en in catalog_data.TASKS:
            self.assertTrue(os.path.exists(os.path.join(ROOT, guide)), guide)
            self.assertIn(os.path.basename(guide), index, guide)
            text = read(guide)
            self.assertIn("## In English", text, guide)
            self.assertRegex(text, r"\.\./explore\.html\?(task|aud|pillar)=", guide)  # every guide ends in a filtered directory view
            self.assertTrue(any(it["tasks"] and tid in it["tasks"] and it["type"] != "question" for it in self.data["items"]), tid)
        for aid, *_rest in catalog_data.AUDIENCES:
            self.assertIn("explore.html?aud=" + aid, index, aid)
            self.assertTrue(any(aid in it["aud"] for it in self.data["items"]), aid)

    def test_every_pillar_has_a_hub_and_resources(self):
        for pid, _ar, _en, hub, _d1, _d2 in catalog_data.PILLARS:
            self.assertTrue(os.path.exists(os.path.join(ROOT, hub)), hub)
            self.assertTrue(any(it["pillar"] == pid for it in self.data["items"]), pid)

    def test_knowledge_base_lists_every_lesson(self):
        page = read("knowledge", "README.md")
        for lesson in glob.glob(os.path.join(ROOT, "03-courses", "*", "lessons", "*.md")):
            self.assertIn(os.path.relpath(lesson, ROOT).replace(os.sep, "/"), page)


class Directory(unittest.TestCase):
    def test_both_pages_declare_their_language_and_load_no_outside_script(self):
        for name, lang, direction in (("explore.html", "ar", "rtl"), ("explore.en.html", "en", "ltr")):
            page = read(name)
            self.assertIn('<html lang="%s" dir="%s">' % (lang, direction), page, name)
            self.assertEqual(re.findall(r"<script[^>]+src=", page), [], name)
            for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage"):
                self.assertNotIn(call, page, name)
            blob = re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1)
            self.assertEqual(len(json.loads(blob.replace("<\\/", "</"))["items"]), len(build_catalog.catalog()["items"]))

    def test_the_landing_pages_lead_to_the_directory_and_every_guide(self):
        for name, explore in (("index.html", "explore.html"), ("index.en.html", "explore.en.html")):
            page = read(name)
            self.assertIn('href="%s"' % explore, page, name)
            for _tid, guide, _ar, _en in catalog_data.TASKS:
                self.assertIn("pages/%s.html" % guide[:-3], page, name)
            self.assertNotIn("{", re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S), name)

    def test_the_sitemap_lists_every_markdown_page(self):
        sitemap = read("sitemap.xml")
        for path in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            if not rel.startswith(".github/"):
                self.assertIn("pages/" + rel[:-3] + ".html", sitemap)
        self.assertIn("explore.en.html", sitemap)


if __name__ == "__main__":
    unittest.main()
