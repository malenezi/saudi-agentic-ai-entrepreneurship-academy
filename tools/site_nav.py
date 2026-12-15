# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The one site navigation, shared by every page builder.

Before this module each builder carried its own list (four to fourteen links, in different orders). Every
generated page now reads the same ten sections, in the same order, in Arabic or English. The order follows a
visitor's questions: where am I, which pathway is mine, what can I do in an hour, where is everything, and then
the places a returning visitor goes straight to. "Start here" (start.html, the six detailed journeys) and
"Quick wins" (quick-wins.html) stay at their addresses and are reached from the pathways:

    python3 -c "import sys; sys.path.insert(0, 'tools'); import site_nav; print(site_nav.links('ar', '', 'start.html'))"

Targets are paths from the site root. A builder passes the prefix that leads from its page back to the root
("" for a root page, "../" for venture/, "../../" for pages/a/b.html) and the target of the current section,
which is marked aria-current. Standard library only.
"""
import html

# (Arabic label, Arabic target, English label, English target). The English target is the English page where one exists.
SECTIONS = [
    ("الرئيسية", "index.html", "Home", "index.en.html"),
    ("المسارات", "pathways.html", "Pathways", "pathways.en.html"),
    ("أول 60 دقيقة", "first-hour.html", "First 60 minutes", "first-hour.en.html"),
    ("مكتبة الموارد", "explore.html", "Resource library", "explore.en.html"),
    ("أدوات المؤسس", "venture/index.html", "Founder tools", "venture/index.en.html"),
    ("الحالات", "cases.html", "Cases", "cases.en.html"),
    ("السوق السعودي", "pages/02-saudi-market-knowledge-framework/README.html", "Saudi market", "pages/02-saudi-market-knowledge-framework/README.html"),
    ("المقررات", "pages/03-courses/README.html", "Courses", "pages/03-courses/README.html"),
    ("للجهات", "institutions.html", "For institutions", "institutions.en.html"),
    ("عن الأكاديمية", "pages/START-HERE.html", "About", "pages/START-HERE.html"),
]


def items(lang):
    """The sections as (label, target) pairs for one language."""
    return [(ar, at) if lang == "ar" else (en, et) for ar, at, en, et in SECTIONS]


def targets():
    """Every target in either language, for the link checks in the tests."""
    return sorted({t for _a, at, _e, et in SECTIONS for t in (at, et)})


def links(lang, prefix="", current="", indent="      "):
    """The <a> lines of the navigation. `current` is the target of the page's own section, or ''."""
    rows = []
    for label, target in items(lang):
        mark = ' aria-current="true"' if current and target == current else ""
        rows.append('%s<a href="%s%s"%s>%s</a>' % (indent, prefix, target, mark, html.escape(label)))
    return "\n".join(rows)


def section_of(path):
    """The section a site path belongs to, for builders that know only their own address."""
    for _ar, at, _en, et in SECTIONS:
        for target in (at, et):
            if target.endswith("/README.html") and path.startswith(target.rsplit("/", 1)[0] + "/"):
                return target
            if path == target:
                return target
    return ""
