# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The adoption layer: the three pathways, the first 60 minutes, the page for institutions and the landing pages.

What these tests hold: the pages are current; every link resolves to a file and every in-site anchor to an id; the
three front doors lead the landing pages and the pathways and first hour are reached from inside them; the first hour
adds up to sixty minutes and flags the step no resource supports; no page claims a partnership, a delivered
programme or a test that has not happened; and the pages load no script of their own and keep no data.
"""
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_catalog  # noqa: E402
import pathways_data as P  # noqa: E402
import site_nav  # noqa: E402

PAGES = ["pathways.html", "pathways.en.html", "first-hour.html", "first-hour.en.html", "institutions.html", "institutions.en.html"]
LANDING = ["index.html", "index.en.html"]


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    return set(re.findall(r'\sid="([^"]+)"', read(path)))


class Pages(unittest.TestCase):
    def test_generated_pages_are_up_to_date(self):
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_pathways.py"), "--check"], cwd=ROOT,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_link_and_anchor_resolves(self):
        for name in PAGES + LANDING:
            for href in re.findall(r'href="([^"]+)"', read(name)):
                href = href.replace("&amp;", "&")
                if href.startswith(("http", "data:")):
                    continue
                path, _, anchor = href.partition("#")
                path = path.split("?", 1)[0] or name
                self.assertTrue(os.path.exists(os.path.join(ROOT, path)), "%s: %s" % (name, href))
                if anchor and path.endswith(".html"):
                    self.assertIn(anchor, ids_of(path), "%s: no such anchor %s" % (name, href))

    def test_pages_declare_language_twin_and_metadata(self):
        for name in PAGES:
            page = read(name)
            lang, direction = ("en", "ltr") if ".en." in name else ("ar", "rtl")
            self.assertIn('<html lang="%s" dir="%s"' % (lang, direction), page, name)
            twin = name.replace(".en.html", ".html") if lang == "en" else name.replace(".html", ".en.html")
            self.assertIn('href="%s"' % twin, page, name)
            for tag in ('rel="canonical"', 'hreflang="ar"', 'hreflang="en"', 'property="og:title"', "application/ld+json"):
                self.assertIn(tag, page, name)
            self.assertEqual(len(re.findall(r"<h1[ >]", page)), 1, name)

    def test_pages_keep_no_data_and_load_only_the_shared_script(self):
        for name in PAGES:
            page = read(name)
            self.assertEqual(re.findall(r'<script[^>]+src="([^"]+)"', page), ["assets/site/page.js"], name)
            for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage", "document.cookie"):
                self.assertNotIn(call, page, name)

    def test_sitemap_lists_the_pages(self):
        sitemap = read("sitemap.xml")
        for name in PAGES:
            self.assertIn("/" + name + "</loc>", sitemap, name)


class Pathways(unittest.TestCase):
    def setUp(self):
        self.catalog = {it["id"] for it in build_catalog.catalog()["items"]}

    def refs(self, refs):
        for ref in refs:
            if isinstance(ref, dict):
                for key in ("href_ar", "href_en"):
                    self.assertTrue(os.path.exists(os.path.join(ROOT, ref[key].split("#")[0])), ref[key])
            else:
                self.assertIn(ref, self.catalog, ref)

    def test_three_pathways_in_the_agreed_order(self):
        self.assertEqual([p["id"] for p in P.PATHWAYS], ["explore", "build", "launch"])

    def test_every_step_points_at_existing_resources(self):
        for p in P.PATHWAYS:
            for _ar, _en, refs, _gap in p["steps"]:
                self.assertGreaterEqual(len(refs), 2, p["id"])
                self.refs(refs)
            self.refs([p["course"]])

    def test_pathways_continue_into_the_existing_journeys_and_quick_wins(self):
        import founder_data
        journeys = {j["id"] for j in founder_data.JOURNEYS}
        wins = {q["id"] for q in founder_data.QUICK_WINS}
        used = set()
        for p in P.PATHWAYS:
            self.assertTrue(set(p["journeys"]) <= journeys and set(p["wins"]) <= wins, p["id"])
            used |= set(p["journeys"])
        self.assertEqual(used, journeys, "every existing journey is reachable from a pathway")

    def test_a_gap_is_stated_in_both_languages_and_shown_on_the_page(self):
        gaps = [gap for p in P.PATHWAYS for *_rest, gap in p["steps"] if gap]
        self.assertTrue(gaps)
        for ar, en in gaps:
            self.assertIn(ar, read("pathways.html").replace("&quot;", '"'))
            self.assertIn(en, read("pathways.en.html").replace("&#x27;", "'"))

    def test_five_audience_routes_of_existing_resources(self):
        self.assertEqual(len(P.ROUTES), 5)
        ids = ids_of("pathways.html")
        for r in P.ROUTES:
            self.refs(r["refs"])
            self.assertIn("route-" + r["id"], ids)
            self.assertIn(r["pathway"], {"", "explore", "build", "launch"})


class FirstHour(unittest.TestCase):
    def test_four_steps_add_up_to_sixty_minutes(self):
        self.assertEqual([s["minutes"] for s in P.FIRST], [10, 15, 20, 15])
        self.assertEqual(sum(s["minutes"] for s in P.FIRST), 60)

    def test_every_step_says_where_its_time_comes_from(self):
        for s in P.FIRST:
            self.assertTrue(s["basis_ar"] and s["basis_en"] and s["out_ar"] and s["out_en"], s["id"])

    def test_the_unsupported_step_is_flagged_on_the_page(self):
        self.assertEqual([s["id"] for s in P.FIRST if s["flag"]], ["plan"])
        self.assertIn("مسجَّل للمراجعة", read("first-hour.html"))
        self.assertIn("Recorded for review", read("first-hour.en.html"))

    def test_the_page_says_it_is_not_measured(self):
        self.assertIn("لم تُقَس مع مستخدمين بعد", read("first-hour.html"))
        self.assertIn("not yet been measured with users", read("first-hour.en.html"))


class Institutions(unittest.TestCase):
    def test_no_partnership_or_delivery_is_claimed(self):
        self.assertIn("لا توجد شراكات ولا اعتمادات", read("institutions.html"))
        self.assertIn("no partnerships or endorsements", read("institutions.en.html"))
        self.assertIn("None has yet been delivered at any institution", read("institutions.en.html"))
        for name in ("institutions.html", "institutions.en.html", "08-community/institutional-adoption-package.md"):
            page = read(name)
            for claim in ("بالشراكة مع", "معتمد من", "in partnership with", "endorsed by", "accredited by"):
                self.assertNotIn(claim, page, name)

    def test_ten_points_for_introducing_the_reference_each_with_a_page_to_show(self):
        self.assertEqual(len(P.TALK), 10)
        for name in ("institutions.html", "institutions.en.html"):
            page = read(name)
            block = page[page.index('<ol class="present">'):]
            block = block[:block.index("</ol>")]
            self.assertEqual(block.count("<li>"), 10, name)
            self.assertEqual(block.count('class="show"'), 10, name)
        self.assertIn("institutions.html#present", read("08-community", "institutional-adoption-package.md"))

    def test_models_are_labelled_existing_or_suggested(self):
        self.assertEqual({m["status"] for m in P.MODELS}, {"existing", "suggested"})
        page = read("institutions.en.html")
        self.assertEqual(page.count(">Existing plan<"), sum(m["status"] == "existing" for m in P.MODELS))
        self.assertEqual(page.count(">Suggested<"), sum(m["status"] == "suggested" for m in P.MODELS))

    def test_the_package_marks_the_four_week_programme_as_untested(self):
        package = read("08-community", "institutional-adoption-package.md")
        self.assertIn("بنية مقترحة، لم تُجرَّب", package)
        self.assertIn("not a validated programme", package)


class Landing(unittest.TestCase):
    def test_three_doors_lead_the_page_and_the_pathways_sit_inside(self):
        """Three front doors since 31 December 2026; the pathways and the first hour are folds below them."""
        for name, lang, paths in (("index.html", "ar", "pathways.html"), ("index.en.html", "en", "pathways.en.html")):
            page = read(name)
            block = page[page.index('<section class="choose"'):]
            block = block[:block.index("</section>")]
            targets = [d[1] if lang == "ar" else d[3] for d in site_nav.DOORS]
            self.assertEqual(re.findall(r'<li><a class="p\d" href="([^"]+)"', block), targets, name)
            for hid in ("h-pathways", "h-first"):
                at = page.index('<h2 id="%s">' % hid)
                self.assertEqual(page.rfind("<summary>", 0, at), at - len("<summary>"), "%s: %s is not a fold" % (name, hid))
            for pid in ("explore", "build", "launch"):
                self.assertGreater(page.index('href="%s#%s"' % (paths, pid)), page.index('id="h-explore"'), name)

    def test_no_entry_page_leads_with_courses_or_the_frozen_components(self):
        for name in LANDING:
            page = read(name)
            cats = page[page.index('class="grid four cats"'):]
            cats = re.findall(r'<li><a href="([^"]+)"', cats[:cats.index("</ul>")])
            self.assertEqual(cats[-1], "pages/03-courses/README.html", name)
            for frozen in ("pages/opportunities/README.html", "pages/challenge/README.html"):
                self.assertNotIn(frozen, page, name)
        for frozen in ("opportunities/README.md", "challenge/README.md"):
            self.assertIn(frozen, read("ROADMAP.md"))
            self.assertIn(frozen, read("ecosystem", "README.md"))

    def test_the_agreed_headline_and_two_calls_to_action(self):
        arabic, english = read("index.html"), read("index.en.html")
        self.assertIn("<h1>ابنِ مشروعك بالذكاء الاصطناعي. ابدأ من هنا.</h1>", arabic)
        self.assertIn("<h1>Build Your AI Business. Start Here.</h1>", english)
        for page in (arabic, english):
            hero = page[page.index('<div class="hero home-hero">'):page.index('<div class="wrap">\n  <section')]  # the hero band, inside <main>
            self.assertEqual(len(re.findall(r'class="btn', hero)), 2)

    def test_earlier_sections_are_kept_and_folded(self):
        for name in LANDING:
            page = read(name)
            for hid in ("h-overview", "h-do", "h-pillars", "h-saudi", "h-build", "h-learn", "h-videos", "h-cases", "h-co"):
                at = page.index('<h2 id="%s">' % hid)
                self.assertEqual(page.rfind("<summary>", 0, at), at - len("<summary>"), "%s: %s is not a fold" % (name, hid))
            for hid in ("h-state", "h-join"):
                at = page.index('<h2 id="%s">' % hid)
                self.assertNotEqual(page[at - len("<summary>"):at], "<summary>", name)

    def test_one_h1_and_headings_in_order(self):
        for name in LANDING + PAGES:
            levels = [int(n) for n in re.findall(r"<h([1-6])[ >]", read(name))]
            self.assertEqual(levels.count(1), 1, name)
            for a, b in zip(levels, levels[1:]):
                self.assertLessEqual(b - a, 1, "%s: heading jumps from h%d to h%d" % (name, a, b))


class Library(unittest.TestCase):
    def test_main_filters_are_visible_and_the_rest_folded(self):
        for name in ("explore.html", "explore.en.html"):
            page = read(name)
            fold = page.index('<details class="morefilters"')
            for key in ("q", "task", "aud", "type", "lang"):
                self.assertLess(page.index('id="%s"' % key), fold, "%s: %s" % (name, key))
            for key in ("pillar", "stage", "ev", "checked", "dom"):
                self.assertGreater(page.index('<select id="%s"' % key), fold, "%s: %s" % (name, key))

    def test_results_come_a_page_at_a_time(self):
        for name in ("explore.html", "explore.en.html"):
            self.assertIn('id="showmore"', read(name), name)


class Naming(unittest.TestCase):
    """The site's descriptor is «المرجع» / "the reference" (owner's decision, 15 December 2026). The initiative's name keeps «الأكاديمية»."""

    NAME_AR = "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي"

    def test_new_pages_call_the_site_the_reference(self):
        for name in PAGES:
            page = re.sub(r"<head>.*?</head>", "", read(name), flags=re.S)
            if ".en." in name:
                self.assertIsNone(re.search(r"\b[Tt]he academy\b", page), name)
            else:
                rest = page.replace(self.NAME_AR, "")
                rest = re.sub(r'<a href="[^"]*"[^>]*>[^<]*</a>', "", rest)  # titles of existing resources are quoted as they are
                rest = re.sub(r'<span class="(?:t|d)"[^>]*>[^<]*</span>', "", rest)
                self.assertNotIn("الأكاديمية", rest, name)

    def test_the_bar_says_about_the_reference(self):
        self.assertIn(("عن المرجع", "pages/START-HERE.html"), site_nav.items("ar"))


class Navigation(unittest.TestCase):
    def test_the_bar_opens_with_the_three_doors(self):
        for lang in ("ar", "en"):
            targets = [t for _label, t in site_nav.items(lang)]
            doors = [(d[1] if lang == "ar" else d[3]).split("#")[0] for d in site_nav.DOORS]
            self.assertEqual(targets[1:4], doors)
            self.assertLessEqual(len(targets), 10)

    def test_every_demoted_page_is_reached_from_inside_a_door(self):
        for suffix in ("", ".en"):
            inside = read("diagnostic%s.html" % suffix) + read("hub%s.html" % suffix) + read("pages", "guides", "README.html")
            for name in ("pathways", "first-hour", "quick-wins", "cases", "start"):
                self.assertRegex(inside, r'href="(?:\.\./)*%s%s\.html' % (name, re.escape(suffix)), name + suffix)

    def test_new_pages_show_the_shared_bar_in_order(self):
        for name in PAGES:
            lang = "en" if ".en." in name else "ar"
            found = re.findall(r'<a href="([^"]+)"', read(name))
            positions = [found.index(t) for _label, t in site_nav.items(lang)]
            self.assertEqual(positions, sorted(positions), name)


if __name__ == "__main__":
    unittest.main()
