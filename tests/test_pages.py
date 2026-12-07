# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The static pages: one per Markdown file, up to date, with every link and anchor resolving."""
import glob
import os
import re
import shutil
import subprocess
import sys
import unittest
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "pages")
NODE = shutil.which("node")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def markdown_files():
    out = []
    for path in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        if not rel.startswith(("pages/", ".github/")) and "node_modules" not in rel:
            out.append(rel)
    return sorted(out)


class StaticPages(unittest.TestCase):
    @unittest.skipIf(not NODE and not os.environ.get("CI"), "Node is not installed; CI runs this check")
    def test_pages_are_up_to_date(self):
        self.assertTrue(NODE, "CI needs Node to check the static pages")
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_pages.py"), "--check"],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_markdown_file_has_a_page(self):
        for rel in markdown_files():
            self.assertTrue(os.path.exists(os.path.join(PAGES, rel[:-3] + ".html")), rel)

    def test_every_link_and_anchor_in_the_pages_resolves(self):
        ids = {}
        problems = []
        for page in glob.glob(os.path.join(PAGES, "**", "*.html"), recursive=True):
            text = read(page)
            for href in re.findall(r'(?:href|src)="([^"]+)"', text):
                if re.match(r"[a-z][a-z0-9+.-]*:", href) or href.startswith("#"):
                    continue
                file_part, _, fragment = href.partition("#")
                target = os.path.normpath(os.path.join(os.path.dirname(page), unquote(file_part.split("?")[0])))
                if not os.path.exists(target):
                    problems.append("%s: %s" % (os.path.relpath(page, ROOT), href))
                elif fragment and target.startswith(PAGES) and target.endswith(".html"):
                    if target not in ids:
                        ids[target] = set(re.findall(r' id="([^"]+)"', read(target)))
                    if unquote(fragment) not in ids[target]:
                        problems.append("%s: anchor %s" % (os.path.relpath(page, ROOT), href))
        self.assertEqual(problems, [])

    def test_pages_run_no_script_but_the_search_box(self):
        for page in glob.glob(os.path.join(PAGES, "**", "*.html"), recursive=True):
            text = read(page)
            scripts = re.findall(r"<script([^>]*)>", text)
            self.assertEqual(len(scripts), 2, page)
            self.assertIn('type="application/ld+json"', scripts[0], page)
            self.assertRegex(scripts[1], r'src="(\.\./)+assets/site/page\.js"', page)
            self.assertNotRegex(text, r"<(iframe|object|embed|form)\b", page)
            self.assertIn('<link rel="canonical" href="https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/pages/', text)

    def test_the_reader_forwards_old_links(self):
        reader = read(os.path.join(ROOT, "read.html"))
        self.assertIn('location.replace("pages/"', reader)
        self.assertIn('params.has("live")', reader)


if __name__ == "__main__":
    unittest.main()


class DirectionFixes(unittest.TestCase):
    """build_pages.bidi_fixes: what Bayan's bidi_lint found on marked's output (BD113, BD107), fixed at the renderer."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import build_pages
        cls.fix = staticmethod(build_pages.bidi_fixes)

    def test_column_alignment_becomes_logical(self):
        out = self.fix('<th align="right">a</th><td align="left">b</td><td align="center">c</td>')
        self.assertEqual(out, '<th data-align="end">a</th><td data-align="start">b</td><td data-align="center">c</td>')

    def test_signed_number_is_isolated_in_text_only(self):
        self.assertEqual(self.fix("<td>−572 ريالاً (−32%)</td>"),
                         '<td><bdi dir="ltr">−572</bdi> ريالاً (<bdi dir="ltr">−32%</bdi>)</td>')
        code = "<pre><code>x = −5</code></pre><code>−1</code>"
        self.assertEqual(self.fix(code), code)
        self.assertEqual(self.fix('<a title="−5">t</a>'), '<a title="−5">t</a>')
        self.assertEqual(self.fix("<p>2−1 and 10-20</p>"), "<p>2−1 and 10-20</p>")

    def test_bare_url_gets_ltr_but_named_links_do_not(self):
        self.assertEqual(self.fix('<a href="https://x.sa/a">https://x.sa/a</a>'), '<a href="https://x.sa/a" dir="ltr">https://x.sa/a</a>')
        self.assertEqual(self.fix('<a href="https://x.sa/a">الموقع</a>'), '<a href="https://x.sa/a">الموقع</a>')

    def test_no_presentational_alignment_left_in_pages(self):
        for path in glob.glob(os.path.join(PAGES, "**", "*.html"), recursive=True):
            self.assertNotIn(' align="', read(path), path)
