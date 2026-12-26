#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build a static HTML page for every Markdown file, so each lesson, framework page and guide has its own
address that search engines can read without running JavaScript.

    python3 tools/build_pages.py            write pages/<path>.html for every .md file
    python3 tools/build_pages.py --check    exit 1 if any page is missing, stale or orphaned

The Markdown is rendered by tools/render_markdown.js with the parser the reader uses (marked, vendored in
assets/vendor), so a static page and read.html?p=<path> show the same thing. Needs Node 18 or newer;
everything else is the standard library. The header, footer and style links come from tools/site_chrome.py;
the design system is assets/site/page.css, the search box assets/site/page.js.
read.html keeps working: it now sends a visitor to the static page.
"""
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_chrome as chrome  # noqa: E402
import site_nav  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "pages"
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy"
SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
GITHUB_ONLY = re.compile(r"<!-- github-only -->.*?<!-- /github-only -->\n?", re.S)
SKIP = {".git", ".github", "node_modules", "__pycache__", "pages"}

# The top bar comes from tools/site_nav.py, the one navigation every builder shares.
PAGE = '''<!doctype html>
<!-- SAAEA · static page built by tools/build_pages.py from {src}. Edit the Markdown file, then run the builder. -->
<html lang="{lang}" dir="{dir}" data-root="{up}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title} · SAAEA</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
{alternates}<meta property="og:type" content="article">
<meta property="og:site_name" content="{site_name}">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{head_title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}assets/brand/social-preview.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
{assets}
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header}

<div class="wrap">
  <nav class="crumbs" aria-label="{crumbs_label}">{crumbs}</nav>
  <main id="main">
{ready}
    <article class="doc" id="doc" tabindex="-1">
{body}
    </article>
{tell}
  </main>
</div>

{footer}
<script src="{up}assets/site/page.js" defer></script>
</body>
</html>
'''

# Words of the page shell in the two languages. A page written in English gets the English header, footer and strips.
T = {
    "ar": {"dir": "rtl", "locale": "ar_SA", "home": "الرئيسية", "crumbs": "موضع الصفحة", "gh": "الملف على GitHub",
           "levels_link": "ما تعنيه المستويات", "no_expert": "لم يراجعه مختص", "no_users": "لم يُجرَّب مع مستخدمين",
           "checked": "آخر تحقق شامل من المصادر: %s", "regulatory": "معلومة نظامية: راجع مصدرها قبل أن تعمل بها، وليست استشارة",
           "tell_label": "رأيك في الصفحة", "tell": "<b>هل أفادتك هذه الصفحة؟</b> بلاغك علني على GitHub، فلا تكتب فيه أسماء عملاء ولا مبالغ.",
           "used": "استخدمتها: هذا ما حدث", "friction": "أوقفني شيء فيها", "update": "معلومة خاطئة أو قديمة", "expert": "أنا مختص وأستطيع مراجعتها",
           "friction_title": "عائق: ", "update_title": "تحديث: ",
           "note": "هذه الصفحة مبنية من ملف المستودع كما هو، وتذكر حالتها وما لم يخضع للمراجعة فيها."},
    "en": {"dir": "ltr", "locale": "en_US", "home": "Home", "crumbs": "You are here", "gh": "This file on GitHub",
           "levels_link": "What the levels mean", "no_expert": "Not reviewed by a specialist", "no_users": "Not tried with users",
           "checked": "Sources last checked in full: %s", "regulatory": "Regulatory information: check the source before you act on it; this is not advice",
           "tell_label": "Your view of this page", "tell": "<b>Did this page help?</b> Your report is public on GitHub, so leave out customer names and amounts.",
           "used": "I used it: this is what happened", "friction": "Something stopped me", "update": "Something is wrong or out of date", "expert": "I am a specialist and can review it",
           "friction_title": "Friction: ", "update_title": "Update: ",
           "note": "This page is built from the repository file as it is, and states its status and what has not been reviewed."},
}


# What each page has reached, from the resource catalogue (tools/build_catalog.py). A page not in the
# catalogue gets the general line. Nothing in the repository is yet above "technically tested".
LEVEL = {"documented": ("موثّق", "منشور ومكتوب، ولم يُختبر آلياً"),
         "tested": ("مختبَر تقنياً", "تشغّله اختبارات آلية أو تشغيلات مسجَّلة، على بيانات مختلقة")}
NATURE = {"simulated": "مخرجاته محاكاة، لا تشغيل لدى منشأة", "illustrative": "مثاله مختلق لأغراض التعلّم، ومُعلَن ذلك",
          "published": "مبني على مصادر منشورة، لا على مقابلات"}
LEVEL_EN = {"documented": ("Documented", "published and written; not tested by a program"),
            "tested": ("Technically tested", "run by automated tests or recorded runs, on invented data")}
NATURE_EN = {"simulated": "its outputs are simulated, not from a business in operation", "illustrative": "its example is invented for learning, and says so",
             "published": "built on published sources, not on interviews"}
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
ISSUES = REPO + "/issues/new?template="
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def levels():
    sys.path.insert(0, str(ROOT / "tools"))
    import build_catalog  # noqa: E402  (imported here: it reads the repository when called)
    out = {}
    for it in build_catalog.catalog()["items"]:
        out[it["p"]] = it
    for p in list(out):
        if p.endswith(".md") and (ROOT / (p[:-3] + ".ar.md")).exists():
            out[p[:-3] + ".ar.md"] = out[p]  # an Arabic twin has its main page's level
    return out


def ready_strip(md, it, up, lang="ar"):
    """The line above each page: how far it has been tested, and what no page has reached yet."""
    t, level, nature = T[lang], (LEVEL if lang == "ar" else LEVEL_EN), (NATURE if lang == "ar" else NATURE_EN)
    parts = []
    if it:
        name, what = level[it["ev"]]
        parts.append('<span class="lvl %s">%s</span> %s' % (it["ev"], name, what))
        if it.get("nature") in nature:
            parts.append(nature[it["nature"]])
    parts.append('<span class="lvl none">%s</span> <span class="lvl none">%s</span>' % (t["no_expert"], t["no_users"]))
    if it and it.get("checked"):
        y, mth, d = it["checked"].split("-")
        parts.append(t["checked"] % ("%d %s %s" % (int(d), (AR_MONTHS if lang == "ar" else EN_MONTHS)[int(mth) - 1], y)))
    if md.startswith("02-saudi-market-knowledge-framework/"):
        parts.append(t["regulatory"])
    return ('    <p class="ready" role="note">%s · <a href="%spages/ecosystem/governance.html">%s</a></p>'
            % (" · ".join(parts), up, t["levels_link"]))


def tell_strip(md, lang="ar"):
    """The feedback links under each page: a prefilled GitHub issue, so no account on this site is needed."""
    q, t = urllib.parse.quote, T[lang]
    links = [(ISSUES + "used-this.yml&resource=" + q(md), t["used"]),
             (ISSUES + "friction-report.md&title=" + q(t["friction_title"] + md), t["friction"]),
             (ISSUES + "resource-update.md&title=" + q(t["update_title"] + md), t["update"])]
    if md.startswith(("02-saudi-market-knowledge-framework/", "04-entrepreneur-toolkit/", "05-agentic-ai-lab/", "06-case-studies/reference-ventures/")):
        links.append((ISSUES + "expert-review.yml&resource=" + q(md), t["expert"]))
    items = "".join('<a href="%s" rel="noopener">%s</a>' % (esc(u), text) for u, text in links)
    return ('    <aside class="tell" aria-label="%s">%s'
            '<span class="tell-links">%s</span></aside>' % (t["tell_label"], t["tell"], items))


def sources():
    out = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        if SKIP.intersection(rel.parts):
            continue
        out.append(rel.as_posix())
    return out


def target(md):
    return OUT / (md[:-3] + ".html")


def render(mds):
    node = shutil.which("node")
    if not node:
        raise SystemExit("build_pages.py needs Node 18 or newer (node was not found on PATH)")
    # Blocks between <!-- github-only --> markers (status badges served by other hosts) are for the GitHub page of a
    # file. They are left out of the static page, so the site still asks no other host for anything but its fonts.
    request = {"pages": [{"path": p, "text": GITHUB_ONLY.sub("", (ROOT / p).read_text(encoding="utf-8"))} for p in mds], "known": mds, "repo": REPO}
    result = subprocess.run([node, str(ROOT / "tools" / "render_markdown.js")], input=json.dumps(request),
                            capture_output=True, text=True, encoding="utf-8", check=True)
    pages = json.loads(result.stdout)
    for page in pages.values():
        page["html"] = bidi_fixes(page["html"])
    return pages


ALIGN = re.compile(r' align="(left|right|center)"')
# A number written with the minus sign U+2212, outside a tag. In an Arabic paragraph or table cell the sign is a
# neutral character and is drawn after the digits (572−); isolating the run keeps it in front (−572).
SIGNED = re.compile(r'(?<![\w\u2212])(\u2212[\d٠-٩][\d٠-٩.,٫٬]*%?)(?![^<>]*>)')
# A link whose text is its own address (marked's autolink). Inside Arabic text its slashes and dots reorder.
BARE_URL = re.compile(r'<a href="(https?://[^"]+)">\1</a>')
CODE = re.compile(r'(<pre[\s\S]*?</pre>|<code[\s\S]*?</code>)')


def bidi_fixes(body):
    """Direction fixes on marked's output, checked by Bayan's bidi_lint in CI (make rtl).

    - marked writes a table column's alignment as align="left|right"; page.css sets text-align: start on cells,
      which overrides that attribute, and bidi_lint flags it (BD113). A logical alignment is written instead, so
      the column is aligned as the author asked and mirrors correctly in Arabic.
    - signed numbers and bare URLs are isolated as left-to-right runs (BD107). Code is left as it is."""
    body = ALIGN.sub(lambda m: ' data-align="%s"' % {"left": "start", "right": "end", "center": "center"}[m.group(1)], body)
    parts = CODE.split(body)
    for i in range(0, len(parts), 2):
        parts[i] = SIGNED.sub(r'<bdi dir="ltr">\1</bdi>', parts[i])
        parts[i] = BARE_URL.sub(r'<a href="\1" dir="ltr">\1</a>', parts[i])
    return "".join(parts)


def esc(text):
    return html.escape(text, quote=True)


H1 = re.compile(r'<h1( id="[^"]*")?([^>]*)>([\s\S]*?)</h1>')
TAGS = re.compile(r"<[^>]+>")
TAGLINE = re.compile(r'(</h1>\s*(?:<p class="doc-sub"[^>]*>[\s\S]*?</p>\s*)?)<h3((?: [^>]*)?)>([\s\S]*?)</h3>')
PERCENT_WIDTH = re.compile(r'(<img\b[^>]*?)\s+width="\d+%"')
EMPTY_ANCHOR = re.compile(r'<p[^>]*><a id="([^"]+)"></a></p>\n?')
ARABIC = re.compile(r"[\u0600-\u06ff]")
# Opening lines that describe a file's status, not its subject; a description is taken from the paragraph after them.
STATUS = re.compile(r"^(Status|Last reviewed|Last verified|Version|الحالة|آخر مراجعة|آخر تحقق|الإصدار|مختلق للتدريب)\b")
PARA = re.compile(r"<p[^>]*>([\s\S]*?)</p>")


SCROLL_LABEL = 'aria-label="جدول قابل للتمرير"'
EMPTY_TH = re.compile(r"<th((?: [^>]*)?)></th>")


def one_h1(body, md, lang="ar"):
    """One page, one <h1>. Many files open with an Arabic title and its English twin on the next line, and some
    carry a second-language part under its own top heading. The Markdown stays as written (GitHub shows it that
    way); on the site the twin title becomes a subtitle under the title, and a later top heading opens a part.
    A file with no title (an agent's instruction file) gets its path as one. Ids are kept, so links still land."""
    # An empty anchor written before a heading that already carries the same id would repeat the id.
    for m in list(EMPTY_ANCHOR.finditer(body)):
        if body.count('id="%s"' % m.group(1)) > 1:
            body = body.replace(m.group(0), "", 1)
    found = list(H1.finditer(body))
    if not found:
        return '<h1 dir="ltr" lang="en">%s</h1>\n' % esc("/".join(md.split("/")[-2:])) + body
    out, last = [], 0
    for i, m in enumerate(found):
        out.append(body[last:m.start()])
        ident, attrs, inner = m.group(1) or "", m.group(2), m.group(3)
        if i == 0:
            out.append(m.group(0))
        elif i == 1 and not body[found[0].end():m.start()].strip():
            lang = "" if ARABIC.search(TAGS.sub("", inner)) else ' lang="en"'
            out.append('<p class="doc-sub"%s%s%s>%s</p>' % (ident, lang, attrs, inner))
        else:
            out.append('<h2 class="part"%s%s>%s</h2>' % (ident, attrs, inner))
        last = m.end()
    out.append(body[last:])
    body = "".join(out)
    # A tagline written as a third-level heading straight under the title is a subtitle, not a section.
    body = TAGLINE.sub(lambda m: '%s<p class="doc-sub"%s>%s</p>' % (m.group(1), m.group(2), m.group(3)), body, count=1)
    # width="100%" on a picture is not valid HTML; the style sheet already keeps pictures inside the column.
    body = no_skipped_levels(PERCENT_WIDTH.sub(r"\1", body))
    # Keyboard and screen-reader access to what scrolls: each table region has its own name, a code block can take
    # focus, and a header cell with nothing in it is an ordinary cell.
    label, count = ("جدول قابل للتمرير" if lang == "ar" else "Scrollable table"), body.count(SCROLL_LABEL)
    numbers = iter(range(1, count + 1))
    parts = body.split(SCROLL_LABEL)
    body = parts[0] + "".join('aria-label="%s%s"' % (label, " %d" % next(numbers) if count > 1 else "") + part for part in parts[1:])
    body = body.replace("<pre dir=", '<pre tabindex="0" dir=').replace("<pre data-rtl", '<pre tabindex="0" data-rtl')
    return EMPTY_TH.sub(r"<td\1></td>", body)


HEADING = re.compile(r"<(/?)h([1-6])\b")


def no_skipped_levels(body):
    """Headings step down one level at a time. Where a file goes from a title straight to third-level headings
    (the quizzes do), each heading is written at the level its place in the outline gives it and keeps the look
    of the level its author chose (class lvN), so the page reads the same and a screen reader gets a sound outline."""
    stack, levels = [], []          # stack of (level as written, level given)
    for m in HEADING.finditer(body):
        if m.group(1):
            continue
        wrote = int(m.group(2))
        while stack and stack[-1][0] >= wrote:
            stack.pop()
        given = stack[-1][1] + 1 if stack else 1
        stack.append((wrote, given))
        levels.append((wrote, given))
    if all(w == g for w, g in levels):
        return body
    todo, closing = iter(levels), []

    def swap(m):
        if m.group(1):
            return "</h%d" % closing.pop()
        wrote, given = next(todo)
        closing.append(given)
        return "<h%d" % given if wrote == given else '<h%d class="lv%d"' % (given, wrote)

    body = HEADING.sub(swap, body)
    return re.sub(r'class="lv(\d)" class="([^"]*)"', r'class="\2 lv\1"', body)


def describe(page):
    """The page's description for search results: its first paragraph that says what the page is about, at most
    160 characters, cut at a word."""
    texts = [html.unescape(re.sub(r"\s+", " ", TAGS.sub("", m.group(1)))).strip() for m in PARA.finditer(page["html"])]
    texts = [t for t in texts if len(t) > 40]
    text = next((t for t in texts if not STATUS.match(t)), "") or page["description"] or page["title"]
    if len(text) > 160:
        text = re.sub(r"\s+\S*$", "", text[:158]) + "…"
    return text


def twin_of(md, known):
    """The same page in the other language, where the repository keeps one: x.md and x.ar.md, x.md and x.en.md."""
    stem = md[:-3]
    for mark, lang in ((".ar", "ar"), (".en", "en")):
        if stem.endswith(mark):
            return (stem[:-3] + ".md", lang) if stem[:-3] + ".md" in known else (None, None)
        if stem + mark + ".md" in known:
            return stem + mark + ".md", "en" if lang == "ar" else "ar"
    return None, None


def kind_of(md):
    """What a page is, for structured data: (schema.org type, extra properties)."""
    m = re.match(r"03-courses/(0\d-[a-z-]+)/", md)
    if m and md.endswith("/syllabus.md") and md.count("/") == 2:   # a course's home page is its syllabus
        # Only what the repository states: no course instance is declared, because no cohort has run yet.
        return "Course", {"provider": {"@id": chrome.ORG_ID}, "isAccessibleForFree": True}
    if m and "/lessons/" in md:
        return "LearningResource", {"learningResourceType": "lesson", "isAccessibleForFree": True,
                                    "isPartOf": {"@type": "Course", "url": SITE + "pages/03-courses/%s/syllabus.html" % m.group(1)}}
    if md.endswith("README.md"):
        return "CollectionPage", {}
    return "Article", {}


def build_page(md, page, known, level=None, head_title=None, description=None):
    depth = md.count("/") + 1
    up = "../" * depth
    lang = page["lang"]
    t = T[lang]

    def link(target):
        return up + "pages/" + target[:-3] + ".html" if target.endswith(".md") else up + target

    home = SITE if lang == "ar" else SITE + "index.en.html"
    parts, crumbs, trail, sofar = md.split("/"), ['<li><a href="%s%s">%s</a></li>' % (up, chrome.UI[lang]["home"], t["home"])], [(t["home"], home)], ""
    for part in parts[:-1]:
        sofar += part + "/"
        readme = sofar + "README.md"
        if readme in known and readme != md:
            crumbs.append('<li><a href="%s" dir="ltr">%s</a></li>' % (link(readme), esc(part)))
            trail.append((part, SITE + "pages/" + readme[:-3] + ".html"))
        else:
            crumbs.append('<li><span dir="ltr">%s</span></li>' % esc(part))
    crumbs.append('<li aria-current="page"><span dir="ltr">%s</span></li>' % esc(parts[-1]))
    crumbs = '<ol>%s</ol><a class="gh" href="%s/blob/main/%s" rel="noopener">%s</a>' % ("".join(crumbs), REPO, esc(md), t["gh"])
    canonical = SITE + "pages/" + md[:-3] + ".html"
    trail.append((page["title"], canonical))
    head_title = head_title or page["title"]
    description = description or describe(page)
    twin, twin_lang = twin_of(md, known)
    alternates = ""
    if twin:
        pair = {lang: canonical, twin_lang: SITE + "pages/" + twin[:-3] + ".html"}
        if len(pair) == 2:
            alternates = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (code, pair[code]) for code in ("ar", "en"))
            alternates += '<link rel="alternate" hreflang="x-default" href="%s">\n' % pair["ar"]
    schema_type, extra = kind_of(md)
    node = {"@type": schema_type, "inLanguage": lang, "url": canonical, "description": description,
            "isPartOf": chrome.PART_OF, "license": "https://creativecommons.org/licenses/by/4.0/",
            "author": {"@type": "Person", "name": "Mamdouh Alenezi", "@id": SITE + "#founder"}, "publisher": {"@id": chrome.ORG_ID}}
    node["name" if schema_type in ("Course", "CollectionPage", "LearningResource") else "headline"] = page["title"][:110]
    node.update(extra)
    if schema_type == "Course":
        del node["author"]
    ld = {"@context": "https://schema.org", "@graph": [node,
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u}
                                                        for i, (n, u) in enumerate(trail, 1)]}]}
    other = ("pages/" + twin[:-3] + ".html") if twin and twin_lang != lang else ""
    values = {"src": md, "up": up, "lang": lang, "dir": t["dir"], "locale": t["locale"], "head_title": esc(head_title),
              "description": esc(description), "canonical": canonical, "alternates": alternates, "site": SITE,
              "site_name": esc(chrome.NAME[lang]), "crumbs_label": t["crumbs"], "crumbs": crumbs,
              "assets": chrome.assets(up, lang=lang), "ld": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
              "header": chrome.header(lang, up, site_nav.section_of("pages/" + md[:-3] + ".html"), other, skip_to="doc"),
              "footer": chrome.footer(lang, up, t["note"]),
              "ready": ready_strip(md, level, up, lang), "tell": tell_strip(md, lang)}
    out = PAGE
    for key, value in values.items():
        out = out.replace("{%s}" % key, value)
    return out.replace("{body}", one_h1(page["html"].rstrip(), md, lang))  # last, so nothing in a page is mistaken for a placeholder


def unique_heads(mds, rendered, known):
    """A <title> and a description no other page has. Pages that share a title (each course has an instructor
    guide) get the name of the section they belong to; pages that share an opening line get their title first."""
    titles, descs = {}, {}
    for md in mds:
        titles.setdefault(rendered[md]["title"], []).append(md)
        descs.setdefault(describe(rendered[md]), []).append(md)
    head_title, description = {}, {}
    for title, group in titles.items():
        for md in group:
            head_title[md] = title
            if len(group) > 1:
                folder = md.rsplit("/", 1)[0] if "/" in md else ""
                while folder:
                    readme = folder + "/README.md"
                    if readme in known and readme != md and rendered[readme]["title"] != title:
                        head_title[md] = "%s · %s" % (title, rendered[readme]["title"])
                        break
                    folder = folder.rsplit("/", 1)[0] if "/" in folder else ""
                if head_title[md] == title:
                    head_title[md] = "%s · %s" % (title, md[:-3])
    # Still shared: the same file in each course takes its course folder; a language twin takes its language.
    for _round in (1, 2):
        shared = {}
        for md, title in head_title.items():
            shared.setdefault(title, []).append(md)
        for title, group in shared.items():
            if len(group) > 1:
                depth = next((i for i in range(min(m.count("/") for m in group)) if len({m.split("/")[i] for m in group}) == len(group)), None)
                for md in group:
                    folder = md.split("/")[depth] if depth is not None else ""
                    if _round == 1 and folder:
                        head_title[md] = "%s · %s" % (title, folder)
                    else:
                        head_title[md] = "%s (%s)" % (title, "العربية" if md.endswith(".ar.md") or rendered[md]["lang"] == "ar" and not md.endswith(".en.md") and (md[:-3] + ".ar.md") not in known else "English")
    for text, group in descs.items():
        for md in group:
            description[md] = text
            if len(group) > 1:
                joined = "%s: %s" % (head_title[md], text)
                description[md] = joined if len(joined) <= 160 else re.sub(r"\s+\S*$", "", joined[:158]) + "…"
    return head_title, description


def outputs():
    mds = sources()
    rendered = render(mds)
    known = set(mds)
    lv = levels()
    head_title, description = unique_heads(mds, rendered, known)
    return {target(md): build_page(md, rendered[md], known, lv.get(md), head_title[md], description[md]) for md in mds}


def main(argv):
    want = outputs()
    have = set(OUT.rglob("*.html")) if OUT.exists() else set()
    if "--check" in argv:
        stale = sorted(p.relative_to(ROOT).as_posix() for p, text in want.items() if not p.exists() or p.read_text(encoding="utf-8") != text)
        orphans = sorted(p.relative_to(ROOT).as_posix() for p in have - set(want))
        if stale or orphans:
            print("out of date: %d page(s)%s%s" % (len(stale) + len(orphans), (", e.g. " + stale[0]) if stale else "",
                                                     ("; orphaned: " + orphans[0]) if orphans else ""))
            return 1
        print("%d static pages are up to date" % len(want))
        return 0
    for p in have - set(want):
        p.unlink()  # a page whose Markdown file was removed or renamed
    for p, text in want.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.write_text(text, encoding="utf-8")
    print("built %d static pages in pages/" % len(want))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
