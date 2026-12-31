# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The one site navigation, shared by every page builder.

Before this module each builder carried its own list (four to fourteen links, in different orders). Every
generated page now reads the same ten sections, in the same order, in Arabic or English. Since 31 December 2026
the bar opens with the three front doors (diagnose, ask, find) and then the places a returning visitor goes
straight to. The pathways, the first 60 minutes, quick wins, cases by problem and the six journeys (start.html)
stay at their addresses and are reached from inside the doors (INSIDE below), not beside them:

    python3 -c "import sys; sys.path.insert(0, 'tools'); import site_nav; print(site_nav.links('ar', '', 'start.html'))"

Targets are paths from the site root. A builder passes the prefix that leads from its page back to the root
("" for a root page, "../" for venture/, "../../" for pages/a/b.html) and the target of the current section,
which is marked aria-current. Standard library only.
"""
import html

# (Arabic label, Arabic target, English label, English target). The English target is the English page where one exists.
SECTIONS = [
    ("الرئيسية", "index.html", "Home", "index.en.html"),
    ("شخّص مشروعك", "diagnostic.html", "Diagnose", "diagnostic.en.html"),
    ("عندي سؤال", "pages/guides/README.html", "Questions", "pages/guides/README.html"),
    ("برنامج أو ممول", "hub.html", "Programs and funders", "hub.en.html"),
    ("مكتبة الموارد", "explore.html", "Resource library", "explore.en.html"),
    ("أدوات المؤسس", "venture/index.html", "Founder tools", "venture/index.en.html"),
    ("السوق السعودي", "pages/02-saudi-market-knowledge-framework/README.html", "Saudi market", "pages/02-saudi-market-knowledge-framework/README.html"),
    ("المقررات", "pages/03-courses/README.html", "Courses", "pages/03-courses/README.html"),
    ("للجهات", "institutions.html", "For institutions", "institutions.en.html"),
    ("عن المرجع", "pages/START-HERE.html", "About", "pages/START-HERE.html"),
]

# The three front doors, in order: (Arabic label, Arabic target, English label, English target).
DOORS = [
    ("شخّص مشروعك", "diagnostic.html", "Diagnose my venture", "diagnostic.en.html"),
    ("عندي سؤال", "pages/guides/README.html", "I have a question", "pages/guides/README.html#in-english"),
    ("ابحث عن برنامج أو ممول", "hub.html", "Find a program or funder", "hub.en.html"),
]

# What is reached from inside a door. The guides' own list is in guides/README.md; these two pages are generated.
INSIDE = {
    "diagnostic": [
        ("first-hour.html", "أول 60 دقيقة", "ليس لديك مشروع بعد؟ أربع خطوات تنتهي بمشكلة محددة وخطوة تالية.",
         "first-hour.en.html", "Your first 60 minutes", "No venture yet? Four steps that end with a defined problem and a next step."),
        ("pathways.html", "المسارات الثلاثة", "استكشف، أو ابنِ، أو أطلق: خطوات مرتبة بعد أن تعرف فجواتك.",
         "pathways.en.html", "The three pathways", "Explore, build or launch: ordered steps once you know your gaps."),
        ("quick-wins.html", "إنجازات عملية سريعة", "ست تجارب قصيرة، لكل منها مخرج يصلح دليلاً في تشخيصك القادم.",
         "quick-wins.en.html", "Quick wins", "Six short experiences, each with an output you can bring to your next diagnostic."),
    ],
    "hub": [
        ("pathways.html#launch", "مسار الإطلاق", "ما يسبق التقديم على برنامج أو ممول: نموذج العمل، والسعر، والمتطلبات النظامية.",
         "pathways.en.html#launch", "The launch pathway", "What comes before you apply: the business model, the price and the regulatory requirements."),
        ("cases.html", "الحالات بحسب المشكلة", "كيف عالجت منشآت أخرى المشكلة نفسها، ونوع الدليل على كل حالة.",
         "cases.en.html", "Cases by business problem", "How other businesses handled the same problem, and the evidence behind each case."),
    ],
}


def doors(lang, prefix=""):
    """A one-line strip of the three doors, for the older entry pages that now sit inside them."""
    ar = lang == "ar"
    rows = ['  <nav class="doors" aria-label="%s">' % ("الأبواب الثلاثة" if ar else "The three doors")]
    for la, ta, le, te in DOORS:
        rows.append('    <a href="%s%s">%s</a>' % (prefix, ta if ar else te, html.escape(la if ar else le)))
    return "\n".join(rows + ["  </nav>"]) + "\n"


def inside(lang, door, prefix=""):
    """The section of a door's page that leads to the entry pages reached through it."""
    ar = lang == "ar"
    rows = ['<section class="inside" aria-labelledby="h-inside">',
            '        <h2 id="h-inside">%s</h2>' % ("من هذا الباب أيضاً" if ar else "Also through this door"), "        <ul>"]
    for ta, la, da, te, le, de in INSIDE[door]:
        href, label, note = (ta, la, da) if ar else (te, le, de)
        rows.append('          <li><a href="%s%s">%s</a>: %s</li>' % (prefix, href, html.escape(label), html.escape(note)))
    return "\n".join(rows + ["        </ul>", "      </section>"])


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
