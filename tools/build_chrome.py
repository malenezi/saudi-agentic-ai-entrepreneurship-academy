#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Keep the hand-written pages on the same header, footer and style links as the generated ones.

    python3 tools/build_chrome.py            rewrite the marked regions of the pages listed in PAGES
    python3 tools/build_chrome.py --check    exit 1 if a region is out of date or a marker is missing

A hand-written page carries three marked regions, and nothing else in it is touched:

    <!-- chrome:assets -->  ... <!-- /chrome:assets -->     icons, fonts and style sheets, inside <head>
    <!-- chrome:header -->  ... <!-- /chrome:header -->     skip link and site header, first thing in <body>
    <!-- chrome:footer -->  ... <!-- /chrome:footer -->     site footer

What goes between them comes from tools/site_chrome.py, as on every generated page. Standard library only.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_chrome as chrome  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

TOOLS_NOTE = {"ar": "الأدوات تحسب ما تدخله فقط، ولا تُرسل شيئاً مما تكتبه.",
              "en": "The tools compute only what you type, and send nothing you enter."}
# path: language, prefix to the site root, page-type sheets, current section, the page in the other language,
# whether the header carries the search box, the id the skip link lands on, the footer note.
PAGES = {
    "tools.html": dict(lang="ar", up="", sheets=("tools.css",), current="venture/index.html", other="tools.en.html", search=True, skip="doc", note=TOOLS_NOTE["ar"]),
    "tools.en.html": dict(lang="en", up="", sheets=("tools.css",), current="venture/index.en.html", other="tools.html", search=True, skip="doc", note=TOOLS_NOTE["en"]),
    "read.html": dict(lang="ar", up="", sheets=(), current="", other="", search=True, skip="doc",
                      note="هذه الصفحة تعرض ملف المستودع كما هو، وتذكر حالته وما لم يخضع للمراجعة فيه."),
    "workbook/index.html": dict(lang="ar", up="../", sheets=("workbook.css",), current="", other="", search=False, skip="main",
                                note='الدفتر يتتبع، ولا يقيّم. التقييم بسلالم المقررات، ومن مدرّب أو زميل. لا شيء يغادر هذا المتصفح. '
                                     '<span lang="en" dir="ltr">The workbook tracks; it does not grade. Nothing leaves this browser.</span>'),
}


def regions(cfg):
    return {"assets": chrome.assets(cfg["up"], cfg["sheets"], cfg["lang"]),
            "header": chrome.header(cfg["lang"], cfg["up"], cfg["current"], cfg["other"], cfg["search"], cfg["skip"]),
            "footer": chrome.footer(cfg["lang"], cfg["up"], cfg["note"])}


def apply(text, cfg, name):
    for key, block in regions(cfg).items():
        pattern = re.compile(r"<!-- chrome:%s -->\n.*?<!-- /chrome:%s -->" % (key, key), re.S)
        if len(pattern.findall(text)) != 1:
            raise SystemExit("build_chrome: %s needs exactly one chrome:%s region" % (name, key))
        text = pattern.sub(lambda _m: "<!-- chrome:%s -->\n%s\n<!-- /chrome:%s -->" % (key, block, key), text)
    return text


def main(argv):
    stale = []
    for name, cfg in PAGES.items():
        path = ROOT / name
        have = path.read_text(encoding="utf-8")
        want = apply(have, cfg, name)
        if want != have:
            stale.append(name)
            if "--check" not in argv:
                path.write_text(want, encoding="utf-8")
    if "--check" in argv:
        print("hand-written pages: header, footer and style links are up to date" if not stale else "out of date: " + ", ".join(stale))
        return 1 if stale else 0
    print("updated: " + (", ".join(stale) or "nothing to change"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
