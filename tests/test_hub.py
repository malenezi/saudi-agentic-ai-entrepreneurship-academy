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

    def test_arabic_pages_are_linked_on_the_arabic_hub_only(self):
        with_ar = [r for r in self.res["resources"] if "url_ar" in r]
        self.assertTrue(with_ar)
        ar, en = read("hub.html"), read("hub.en.html")
        for r in with_ar:
            self.assertIn("ar", r["language"])
            self.assertIn('href="%s"' % r["url_ar"].replace("&", "&amp;"), ar)
            self.assertIn('href="%s"' % r["url"].replace("&", "&amp;"), en)
        idx = build_hub.diagnostic_index(self.res)["records"]
        for rid, card in idx.items():
            self.assertTrue(card["url_ar"].startswith("https://"))
        bad = copy.deepcopy(self.res)
        bad["resources"][0]["url_ar"] = "https://example.org/ar"
        bad["resources"][0]["language"] = ["en"]
        self.assertTrue(any("url_ar" in m for m in build_hub.validate(bad, self.jour)))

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

    def test_thirty_records_are_reviewed_quarterly_and_the_rest_yearly(self):
        often = build_hub.quarterly(self.res)
        self.assertEqual(len(often), 30)
        score = {r["id"]: sum(r["score"].values()) for r in self.res["resources"]}
        self.assertGreaterEqual(min(score[i] for i in often), max(score[i] for i in score if i not in often))
        page = read("hub.html")
        self.assertEqual((page.count('data-window="90"'), page.count('data-window="365"')), (30, len(score) - 30))

    def test_due_follows_each_records_window(self):
        often = build_hub.quarterly(self.res)
        last = max(datetime.date.fromisoformat(r["verification"]["date"]) for r in self.res["resources"])
        verified = {r["id"] for r in self.res["resources"] if r["verification"]["status"] == "verified"}
        after = lambda days: {row[1]: row[3] for row in build_hub.due(self.res, today=last + datetime.timedelta(days=days))}
        quarter = after(91)
        self.assertTrue(all(quarter[i] == "stale" for i in often))
        self.assertEqual(set(quarter) & (verified - often), set())
        self.assertTrue(all(state == "stale" for state in after(366).values()))
        self.assertEqual(len(after(366)), len(self.res["resources"]))


class Pages(unittest.TestCase):
    def test_both_pages_carry_every_record_journey_and_filter(self):
        res, jour = build_hub.load()
        for name, lang in (("hub.html", "ar"), ("hub.en.html", "en")):
            page = read(name)
            self.assertIn('lang="%s"' % lang, page)
            for r in res["resources"]:
                self.assertIn('id="%s"' % r["id"], page)
                self.assertIn('href="%s"' % build_hub.page_url(r, lang).replace("&", "&amp;"), page)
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


class SupportLoop(unittest.TestCase):
    """The diagnostic and the hub work together: gaps in the report lead to hub resources, and back."""

    def setUp(self):
        self.res, self.jour = build_hub.load()
        self.model = build_hub.model()
        self.q = {q["id"]: q for q in self.model["questions"]}

    def test_every_gap_named_by_a_record_is_a_diagnostic_question_and_journeys_name_dimensions(self):
        for r in self.res["resources"]:
            self.assertIsInstance(r["gaps"], list, r["id"])
            for g in r["gaps"]:
                self.assertIn(g, self.q, r["id"])
        for j in self.jour["journeys"]:
            self.assertTrue(j["dims"], j["id"])
        broken = copy.deepcopy(self.res)
        broken["resources"][0]["gaps"] = ["Z9"]
        self.assertTrue(any("unknown diagnostic question" in p for p in build_hub.validate(broken, self.jour)))

    def test_the_report_never_offers_a_record_that_needs_recheck_or_a_non_official_source_for_regulatory_questions(self):
        idx = build_hub.diagnostic_index(self.res)
        rec = {r["id"]: r for r in self.res["resources"]}
        for qid, stages in idx["byQuestion"].items():
            for stage, ids in stages.items():
                self.assertLessEqual(len(ids), build_hub.PER_GAP)
                for i in ids:
                    self.assertNotEqual(rec[i]["verification"]["status"], "needs-recheck")
                    self.assertIn(qid, rec[i]["gaps"])
                    self.assertTrue(build_hub.applies(rec[i], stage), (qid, stage, i))
                    if self.q[qid].get("basis") in ("verified", "official", "professional"):
                        self.assertIn(rec[i]["source_type"], build_hub.OFFICIAL, (qid, i))

    def test_every_critical_question_has_a_saaea_tool_and_an_external_resource_or_is_a_listed_gap(self):
        gaps_page = read("hub", "gaps.md")
        for q in self.model["questions"]:
            if q["critical"]:
                self.assertTrue(q["res"], q["id"])
                self.assertTrue(build_hub.for_gap(self.res, q) or q["id"] in gaps_page, q["id"])
        removed = copy.deepcopy(self.res)
        for r in removed["resources"]:
            r["gaps"] = [g for g in r["gaps"] if g != "S2"]
        self.assertTrue(any("S2" in p for p in build_hub.validate(removed, self.jour)))

    def test_the_diagnostic_page_embeds_the_index_and_the_hub_reads_a_gaps_link(self):
        for name in ("diagnostic.html", "diagnostic.en.html"):
            page = read(name)
            self.assertIn('id="ssrd-hub"', page)
            self.assertIn("SFH-070", page)
        for name in ("hub.html", "hub.en.html"):
            page = read(name)
            self.assertIn('data-gaps="', page)
            self.assertIn('id="hub-foryou"', page)
            self.assertIn("diagnostic", page)
        js = read("assets", "site", "hub.js")
        self.assertIn("gaps=", js)
        self.assertIn("hubHref", read("assets", "site", "ssrd.js"))
        self.assertIn("questions** have at least one external resource", read("hub", "coverage.md"))

    @unittest.skipUnless(__import__("shutil").which("node"), "Node is needed for the report")
    def test_the_markdown_report_lists_external_resources_and_a_hub_link_only_when_the_index_is_given(self):
        core = os.path.join(ROOT, "assets", "site", "ssrd-core.js")
        scen = {s["id"]: s for s in json.loads(read("diagnostic", "scenarios.json"))["scenarios"]}["idea"]
        idx = build_hub.diagnostic_index(self.res)
        program = """
const S = require(%s), fs = require('fs');
const model = JSON.parse(fs.readFileSync(%s, 'utf8')), input = JSON.parse(fs.readFileSync(0, 'utf8'));
const r = S.assess(model, input.stage, input.answers);
process.stdout.write(JSON.stringify([S.markdown(model, r, 'en', 'https://x/', input.hub), S.markdown(model, r, 'en', 'https://x/')]));
""" % (json.dumps(core), json.dumps(os.path.join(ROOT, "diagnostic", "model.json")))
        out = subprocess.run(["node", "-e", program], input=json.dumps({"stage": scen["stage"], "answers": scen["answers"], "hub": idx}),
                             capture_output=True, text=True, check=True)
        with_hub, without = json.loads(out.stdout)
        self.assertIn("External resources: [", with_hub)
        self.assertIn("https://x/hub.en.html#gaps=", with_hub)
        self.assertIn("&stage=idea", with_hub)
        self.assertNotIn("External resources", without)
        self.assertNotIn("hub.en.html", without)


class HubDirection(unittest.TestCase):
    """Found by Bayan's bidi_lint: the other-language name needs its own direction, and an ISO date inside
    Arabic text is drawn end-first unless it is isolated."""

    def test_alternate_names_carry_direction_and_dates_are_isolated(self):
        for page, alt in (("hub.html", '<p class="alt" lang="en" dir="ltr">'), ("hub.en.html", '<p class="alt" lang="ar" dir="rtl">')):
            with open(os.path.join(ROOT, page), encoding="utf-8") as f:
                text = f.read()
            self.assertNotIn('<p class="alt" lang="en">', text)
            self.assertNotIn('<p class="alt" lang="ar">', text)
            self.assertIn(alt, text)
            self.assertEqual(text.count("<time "), text.count('<bdi dir="ltr"><time '), page)
