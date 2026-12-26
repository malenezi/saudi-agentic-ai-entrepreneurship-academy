# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The design system holds on every page: one set of tokens, fonts served by the site itself, one header and one
footer, one <h1>, the metadata a search engine needs, and text colors that pass WCAG 2.2 AA.

    python3 -m unittest tests.test_design_system
"""
import collections
import html.parser
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_chrome  # noqa: E402

SITE_CSS = ROOT / "assets" / "site"
# Not pages of the site: a search-engine verification file, a video template, two files learners edit in a lab.
NOT_PAGES = {"googlea48be29c707a3d4b.html", "tools/video_series/base.html", "tools/slides/template.html",
             "05-agentic-ai-lab/exercises/a5-handover-check/trial/prop.html", "05-agentic-ai-lab/exercises/b5-venture-dashboard/skeleton.html"}


def tracked(pattern):
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", pattern], capture_output=True, text=True, check=True).stdout.split()
    return [p for p in out if (ROOT / p).exists()]


def is_deck(path):
    return "/slides/" in path and not path.startswith("pages/")


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.ids, self.meta, self.sheets = collections.Counter(), collections.Counter(), {}, []
        self.lang = self.dir = self.canonical = self.title = None
        self.classes, self._in_title = set(), False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags[tag] += 1
        for c in (a.get("class") or "").split():
            self.classes.add("%s.%s" % (tag, c))
        if "id" in a:
            self.ids[a["id"]] += 1
        if tag == "html":
            self.lang, self.dir = a.get("lang"), a.get("dir")
        elif tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[a.get("name") or a.get("property")] = a.get("content")
        elif tag == "link" and a.get("rel") == "stylesheet":
            self.sheets.append(a.get("href"))
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title = (self.title or "") + data


def parse(path):
    page = Page()
    page.feed((ROOT / path).read_text(encoding="utf-8"))
    return page


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class Tokens(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        css = (SITE_CSS / "page.css").read_text(encoding="utf-8")
        root = css[css.index(":root {"):css.index("}", css.index(":root {"))]
        cls.raw = dict(re.findall(r"(--[a-z0-9-]+):\s*([^;]+);", root))

    def color(self, name):
        value = self.raw[name].strip()
        while value.startswith("var("):
            value = self.raw[value[4:-1]].strip()
        self.assertRegex(value, r"^#[0-9a-f]{6}$", name)
        return value

    def test_text_colors_pass_aa(self):
        """Body text 4.5:1 on its surface (WCAG 1.4.3)."""
        pairs = [("--ink", "--bg"), ("--ink", "--card"), ("--muted", "--bg"), ("--muted", "--card"), ("--muted", "--surface"),
                 ("--faint", "--card"), ("--link", "--bg"), ("--link", "--card"), ("--link-hover", "--card"),
                 ("--accent-ink", "--card"), ("--accent-ink", "--bg"), ("--accent-ink", "--accent-soft"), ("--ink", "--accent-soft"),
                 ("--teal-800", "--teal-50"), ("--ok-ink", "--ok-soft"), ("--info-ink", "--info-soft"), ("--warn-ink", "--warn-soft"),
                 ("--danger", "--card"), ("--danger-ink", "--danger-soft"),
                 ("--on-dark", "--brand"), ("--on-dark-muted", "--brand"), ("--on-dark-faint", "--brand"), ("--on-dark-faint", "--deep"),
                 ("--teal-300", "--brand"), ("--amber-300", "--brand"), ("--card", "--accent-ink"), ("--card", "--amber-800"),
                 ("--card", "--teal-700"), ("--card", "--navy-900")]
        for fg, bg in pairs:
            ratio = contrast(self.color(fg), self.color(bg))
            self.assertGreaterEqual(ratio, 4.5, "%s on %s is %.2f:1" % (fg, bg, ratio))

    def test_control_and_focus_colors_pass_non_text(self):
        """Field borders and the focus ring 3:1 against what is beside them (WCAG 1.4.11)."""
        for fg, bg in [("--control-line", "--card"), ("--control-line", "--bg"), ("--focus", "--card"), ("--focus", "--brand")]:
            ratio = contrast(self.color(fg), self.color(bg))
            self.assertGreaterEqual(ratio, 3, "%s on %s is %.2f:1" % (fg, bg, ratio))

    def test_tokens_are_defined_once(self):
        """Only page.css defines the palette and the type; the page-type sheets and the pages use it."""
        for sheet in SITE_CSS.glob("*.css"):
            if sheet.name not in ("page.css", "fonts.css"):
                text = sheet.read_text(encoding="utf-8")
                self.assertNotIn(":root", text, sheet.name)
                self.assertEqual(re.findall(r"#[0-9a-fA-F]{6}\b", text), [], sheet.name + " should use tokens, not hex colors")
        for path in tracked("*.html"):
            if path in NOT_PAGES or is_deck(path) or "/slides/src/" in path:
                continue
            self.assertNotIn("<style", (ROOT / path).read_text(encoding="utf-8"), path + " carries its own styles")

    def test_every_token_used_is_defined(self):
        defined = set(self.raw)
        for sheet in SITE_CSS.glob("*.css"):
            text = sheet.read_text(encoding="utf-8")
            local = set(re.findall(r"(--[a-z0-9-]+)\s*:", text))
            for name in set(re.findall(r"var\((--[a-z0-9-]+)", text)):
                self.assertIn(name, defined | local, "%s uses %s, which page.css does not define" % (sheet.name, name))


class Fonts(unittest.TestCase):
    def test_fonts_are_served_by_the_site(self):
        """No page, sheet or builder asks another host for a font."""
        for pattern in ("*.html", "*.css", "*.py"):
            for path in tracked(pattern):
                if path.startswith("tests/"):
                    continue
                self.assertNotIn("fonts.googleapis.com", (ROOT / path).read_text(encoding="utf-8"), path)

    def test_font_files_exist_and_are_licensed(self):
        css = (SITE_CSS / "fonts.css").read_text(encoding="utf-8")
        files = re.findall(r'url\("\.\./fonts/([^"]+)"\)', css)
        self.assertEqual(len(files), 8)
        for name in files:
            self.assertTrue((ROOT / "assets" / "fonts" / name).exists(), name)
        self.assertEqual(len(list((ROOT / "assets" / "fonts").glob("OFL-*.txt"))), 2)
        self.assertEqual(set(re.findall(r"font-weight: (\d+)", css)), {"400", "600", "700"})


class Pages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # slides/src/ holds the fragments a deck is built from, not pages.
        cls.pages = {p: parse(p) for p in tracked("*.html") if p not in NOT_PAGES and "/slides/src/" not in p}

    def test_every_page_uses_the_system(self):
        for path, page in self.pages.items():
            names = [s.rsplit("/", 1)[-1] for s in page.sheets]
            self.assertIn("fonts.css", names, path)
            if is_deck(path):
                continue
            self.assertEqual(names[:2], ["fonts.css", "page.css"], path)
            self.assertIn("header.top", page.classes, path + " lacks the site header")
            self.assertIn("footer.site-foot", page.classes, path + " lacks the site footer")
            self.assertEqual(page.tags["main"], 1, path)
            self.assertEqual(page.tags["header"], 1, path + " should have one banner")

    def test_language_and_direction(self):
        for path, page in self.pages.items():
            self.assertIn((page.lang, page.dir), {("ar", "rtl"), ("en", "ltr")}, path)

    def test_one_h1_and_unique_ids(self):
        for path, page in self.pages.items():
            if path == "read.html":
                continue  # the reader takes its heading from the file it shows
            self.assertEqual(page.tags["h1"], 1, path)
            repeated = [i for i, n in page.ids.items() if n > 1]
            self.assertEqual(repeated, [], path)

    def test_metadata(self):
        for path, page in self.pages.items():
            self.assertTrue(page.title and page.meta.get("description"), path)
            self.assertIn("viewport", page.meta, path)
            if path != "read.html":
                self.assertTrue(page.canonical and page.canonical.startswith("https://malenezi.github.io/"), path)
                self.assertTrue(page.meta.get("og:title") and page.meta.get("og:image"), path)

    def test_titles_and_descriptions_are_unique(self):
        for field in ("title", "description"):
            seen = collections.defaultdict(list)
            for path, page in self.pages.items():
                seen[page.title if field == "title" else page.meta.get("description")].append(path)
            repeated = {k: v for k, v in seen.items() if len(v) > 1}
            self.assertEqual(repeated, {}, "pages share a %s" % field)

    def test_descriptions_fit_a_search_result(self):
        for path, page in self.pages.items():
            if path.startswith("pages/"):
                self.assertLessEqual(len(page.meta["description"]), 160, path)

    def test_hand_written_pages_are_in_step(self):
        self.assertEqual(build_chrome.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
