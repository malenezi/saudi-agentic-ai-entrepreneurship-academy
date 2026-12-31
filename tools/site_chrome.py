# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The parts every page of the site shares, in one place: the font and style links, the site header, the site
footer, and the description of the Academy used in metadata and structured data.

Before this module each builder carried its own copy (five different headers, eight copies of the color and font
variables, eight font requests to another host). Every builder now calls:

    assets(up, sheets)                    favicon, font preloads, fonts.css, page.css and the page-type sheets
    header(lang, up, current, other)      the one site header: brand, search, the ten sections, the language link
    footer(lang, up, note)                the one site footer: what the Academy is, key links, licences, a page note
    organization()                        the Organization node for JSON-LD (index pages carry it; others refer to it)

`up` is the prefix from the page back to the site root ("" for a root page, "../" for venture/, and so on).
The design system itself is assets/site/page.css; its rules are described in assets/site/README.md.
Standard library only.
"""
import html

import site_nav

SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy"
ORG_ID = SITE + "#organization"
WEBSITE_ID = SITE + "#website"

NAME = {"ar": "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي", "en": "Saudi Agentic AI Entrepreneurship Academy"}

# The one description of the Academy. The site's descriptor is «المرجع» / "reference" (owner's decision, 15 December 2026;
# tests/test_pathways.py holds it); the initiative's name keeps «الأكاديمية». The Arabic and the English say the same thing; metadata, the footer,
# structured data and llms.txt all use these words, so search and answer engines read one identity everywhere.
ABOUT = {
    "ar": "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي (SAAEA) مرجع سعودي مفتوح، محتواه باللغة العربية أساساً، "
          "لريادة الأعمال بالذكاء الاصطناعي الوكيلي وبناء القدرات الريادية في اقتصاد الوكلاء الأذكياء. "
          "مبادرة شخصية مستقلة أسسها ويشرف عليها أ.د. ممدوح العنزي.",
    "en": "The Saudi Agentic AI Entrepreneurship Academy (SAAEA) is an open, Arabic-first Saudi reference for agentic AI "
          "entrepreneurship and for building entrepreneurial capability in the agentic AI economy. "
          "An independent personal initiative founded and led by Prof. Mamdouh Alenezi.",
}
LEGAL = {
    "ar": 'المحتوى برخصة <bdi dir="ltr" lang="en">CC BY 4.0</bdi>، والبرامج برخصة <bdi dir="ltr" lang="en">Apache-2.0</bdi>. '
          "لا تمثل أي جهة حكومية ولا تحمل اعتماد أي جهة. المحتوى تعليمي، وليس استشارة نظامية أو ضريبية أو مالية.",
    "en": "Content under CC BY 4.0; code under Apache-2.0. Not a government body, and holds no accreditation. "
          "Educational content, not legal, tax or financial advice.",
}
UI = {
    "ar": {"dir": "rtl", "home": "index.html", "skip": "انتقل إلى المحتوى", "nav": "أقسام المرجع", "search": "ابحث في عناوين الصفحات", "site_search": "بحث في الموقع",
           "foot_nav": "روابط المرجع", "other": "English", "other_lang": "en", "other_dir": "ltr", "other_home": "index.en.html"},
    "en": {"dir": "ltr", "home": "index.en.html", "skip": "Skip to content", "nav": "Sections", "search": "Search page titles", "site_search": "Site search",
           "foot_nav": "Reference links", "other": "العربية", "other_lang": "ar", "other_dir": "rtl", "other_home": "index.html"},
}
# (Arabic label, English label, Arabic target, English target). Targets from the site root, or an absolute address.
FOOT_LINKS = [
    ("شخّص مشروعك", "Diagnose my venture", "diagnostic.html", "diagnostic.en.html"),
    ("عندي سؤال", "I have a question", "pages/guides/README.html", "pages/guides/README.html"),
    ("ابحث عن برنامج أو ممول", "Find a program or funder", "hub.html", "hub.en.html"),
    ("مكتبة الموارد", "Resource library", "explore.html", "explore.en.html"),
    ("المقررات", "Courses", "pages/03-courses/README.html", "pages/03-courses/README.html"),
    ("عن المرجع", "About", "pages/START-HERE.html", "pages/README.en.html"),
    ("الجاهزية والشفافية", "Evidence and transparency", "pages/ecosystem/governance.html", "pages/ecosystem/governance.html"),
    ("سجل المصادر", "Sources register", "pages/SOURCES.html", "pages/SOURCES.html"),
    ("ساهم", "Contribute", "pages/CONTRIBUTING.html", "pages/CONTRIBUTING.html"),
    ("المستودع على GitHub", "Repository on GitHub", REPO, REPO),
]

# The two faces every Arabic page draws its first screen with, and the one an English page does.
PRELOAD = {"ar": ("ibm-plex-sans-arabic-arabic-400-normal.woff2", "noto-kufi-arabic-arabic-700-normal.woff2"),
           "en": ("ibm-plex-sans-latin-400-normal.woff2",)}


def esc(text):
    return html.escape(text, quote=True)


def assets(up="", sheets=(), lang="ar"):
    """The <link> lines of a page's <head>: icons, fonts and styles. No request leaves the site."""
    rows = ['<link rel="icon" type="image/png" sizes="48x48" href="%sassets/brand/favicon-48.png">' % up,
            '<link rel="icon" type="image/png" sizes="192x192" href="%sassets/brand/favicon-192.png">' % up,
            '<link rel="apple-touch-icon" href="%sassets/brand/favicon-192.png">' % up,
            '<meta name="theme-color" content="#0a2a4a">']
    rows += ['<link rel="preload" as="font" type="font/woff2" href="%sassets/fonts/%s" crossorigin>' % (up, f) for f in PRELOAD[lang]]
    rows += ['<link rel="stylesheet" href="%sassets/site/%s">' % (up, s) for s in ("fonts.css", "page.css") + tuple(sheets)]
    return "\n".join(rows)


def header(lang, up="", current="", other="", search=True, skip_to="main"):
    """The skip link and the site header. `other` is this page in the other language (default: that language's home)."""
    ui = UI[lang]
    rows = ['<a class="skip" href="#%s">%s</a>' % (skip_to, ui["skip"]),
            '<header class="top">', '  <div class="wrap">',
            '    <a class="brand" href="%s%s"><img src="%sassets/brand/favicon-48.png" alt="" width="32" height="32">'
            '<span class="full">%s</span><span class="short" lang="en" dir="ltr">SAAEA</span></a>' % (up, ui["home"], up, esc(NAME[lang]))]
    if search:
        rows += ['    <div class="search" role="search" aria-label="%s">' % ui["site_search"],
                 '      <input id="q" type="search" dir="auto" autocomplete="off" placeholder="%s" aria-label="%s" aria-controls="results">' % (ui["search"], ui["search"]),
                 '      <ul class="results" id="results" hidden></ul>', '    </div>']
    rows += ['    <nav aria-label="%s">' % ui["nav"], site_nav.links(lang, up, current),
             '      <a class="lang" href="%s%s" lang="%s" dir="%s" hreflang="%s">%s</a>'
             % (up, other or ui["other_home"], ui["other_lang"], ui["other_dir"], ui["other_lang"], ui["other"]),
             '    </nav>', '  </div>', '</header>']
    return "\n".join(rows)


def footer(lang, up="", note=""):
    """The site footer. `note` is HTML particular to the page (what has not been reviewed, a source line)."""
    ui = UI[lang]
    name = NAME[lang]
    rest = ABOUT[lang].split(") ", 1)[1]
    if lang == "en":
        rest = "An" + rest[len("is an"):]
    links = []
    for ar, en, at, et in FOOT_LINKS:
        label, target = (ar, at) if lang == "ar" else (en, et)
        if target.startswith("http"):
            links.append('      <a href="%s" rel="noopener">%s</a>' % (target, esc(label)))
        else:
            links.append('      <a href="%s%s">%s</a>' % (up, target, esc(label)))
    rows = ['<footer class="site-foot">', '  <div class="wrap">',
            '    <p class="about"><b>%s <bdi dir="ltr" lang="en">(SAAEA)</bdi></b>%s</p>' % (esc(name), esc(rest)),
            '    <nav aria-label="%s">' % ui["foot_nav"]] + links + ['    </nav>']
    if note:
        rows.append('    <p class="foot-note">%s</p>' % note)
    rows += ['    <p class="legal">%s</p>' % LEGAL[lang], '  </div>', '</footer>']
    return "\n".join(rows)


def organization():
    """The Academy as schema.org data. Organization, not EducationalOrganization: it is an independent personal
    initiative, with no accreditation to state, so nothing here claims one."""
    return {"@type": "Organization", "@id": ORG_ID, "name": NAME["ar"],
            "alternateName": ["SAAEA", NAME["en"]], "url": SITE,
            "logo": SITE + "assets/brand/favicon-192.png", "image": SITE + "assets/brand/social-preview.jpg",
            "description": ABOUT["ar"], "areaServed": {"@type": "Country", "name": "Saudi Arabia"},
            "knowsLanguage": ["ar", "en"],
            "knowsAbout": ["Agentic AI", "AI agents", "Entrepreneurship", "الذكاء الاصطناعي الوكيلي", "ريادة الأعمال"],
            "founder": {"@type": "Person", "@id": SITE + "#founder", "name": "ممدوح العنزي", "alternateName": "Mamdouh Alenezi",
                        "sameAs": ["https://orcid.org/0000-0001-6852-1206"]},
            "sameAs": [REPO]}


def website(lang="ar"):
    return {"@type": "WebSite", "@id": WEBSITE_ID, "name": NAME["ar"], "alternateName": ["SAAEA", NAME["en"]], "url": SITE,
            "inLanguage": ["ar", "en"], "description": ABOUT[lang], "isAccessibleForFree": True,
            "license": "https://creativecommons.org/licenses/by/4.0/", "publisher": {"@id": ORG_ID}}


PART_OF = {"@type": "WebSite", "@id": WEBSITE_ID, "name": "SAAEA", "url": SITE}
