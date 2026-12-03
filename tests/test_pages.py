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
