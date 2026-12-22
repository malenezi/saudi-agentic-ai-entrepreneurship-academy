#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build a static HTML page for every Markdown file, so each lesson, framework page and guide has its own
address that search engines can read without running JavaScript.

    python3 tools/build_pages.py            write pages/<path>.html for every .md file
    python3 tools/build_pages.py --check    exit 1 if any page is missing, stale or orphaned

The Markdown is rendered by tools/render_markdown.js with the parser the reader uses (marked, vendored in
assets/vendor), so a static page and read.html?p=<path> show the same thing. Needs Node 18 or newer;
everything else is the standard library. The style is assets/site/page.css, the search box assets/site/page.js.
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
<html lang="ar" dir="rtl" data-root="{up}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SAAEA</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}assets/brand/social-preview.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="{up}assets/brand/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="{up}assets/brand/favicon-192.png">
<link rel="apple-touch-icon" href="{up}assets/brand/favicon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site/page.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#doc">انتقل إلى المحتوى</a>
<div class="top">
  <div class="wrap">
    <a class="brand" href="{up}index.html">الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي</a>
    <nav aria-label="أقسام الأكاديمية">
{nav}
    </nav>
    <div class="search" role="search">
      <input id="q" type="search" dir="auto" autocomplete="off" placeholder="ابحث في عناوين الصفحات" aria-label="ابحث في عناوين الصفحات" aria-controls="results">
      <ul class="results" id="results" hidden></ul>
    </div>
  </div>
</div>

<div class="wrap">
  <nav class="crumbs" aria-label="موضع الصفحة">{crumbs}</nav>
  <main>
{ready}
    <article class="doc" id="doc" tabindex="-1"{doc_lang}>
{body}
    </article>
{tell}
  </main>
</div>

<footer>
  <div class="wrap">المحتوى برخصة <bdi dir="ltr" lang="en">CC BY 4.0</bdi>، والبرامج برخصة <bdi dir="ltr" lang="en">Apache-2.0</bdi>. مبادرة شخصية مستقلة، لا تمثل أي جهة. المحتوى تعليمي، وليس استشارة نظامية أو ضريبية أو مالية. هذه الصفحة مبنية من ملف المستودع كما هو، وتذكر حالتها وما لم يخضع للمراجعة فيها.</div>
</footer>
<script src="{up}assets/site/page.js" defer></script>
</body>
</html>
'''


# What each page has reached, from the resource catalogue (tools/build_catalog.py). A page not in the
# catalogue gets the general line. Nothing in the repository is yet above "technically tested".
LEVEL = {"documented": ("موثّق", "منشور ومكتوب، ولم يُختبر آلياً"),
         "tested": ("مختبَر تقنياً", "تشغّله اختبارات آلية أو تشغيلات مسجَّلة، على بيانات مختلقة")}
NATURE = {"simulated": "مخرجاته محاكاة، لا تشغيل لدى منشأة", "illustrative": "مثاله مختلق لأغراض التعلّم، ومُعلَن ذلك",
          "published": "مبني على مصادر منشورة، لا على مقابلات"}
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


def ready_strip(md, it, up):
    """The line above each page: how far it has been tested, and what no page has reached yet."""
    parts = []
    if it:
        name, what = LEVEL[it["ev"]]
        parts.append('<span class="lvl %s">%s</span> %s' % (it["ev"], name, what))
        if it.get("nature") in NATURE:
            parts.append(NATURE[it["nature"]])
    parts.append('<span class="lvl none">لم يراجعه مختص</span> <span class="lvl none">لم يُجرَّب مع مستخدمين</span>')
    if it and it.get("checked"):
        y, mth, d = it["checked"].split("-")
        parts.append("آخر تحقق شامل من المصادر: %d %s %s" % (int(d), AR_MONTHS[int(mth) - 1], y))
    if md.startswith("02-saudi-market-knowledge-framework/"):
        parts.append("معلومة نظامية: راجع مصدرها قبل أن تعمل بها، وليست استشارة")
    return ('    <p class="ready" role="note">%s · <a href="%spages/ecosystem/governance.html">ما تعنيه المستويات</a></p>'
            % (" · ".join(parts), up))


def tell_strip(md):
    """The feedback links under each page: a prefilled GitHub issue, so no account on this site is needed."""
    q = urllib.parse.quote
    links = [(ISSUES + "used-this.yml&resource=" + q(md), "استخدمتها: هذا ما حدث"),
             (ISSUES + "friction-report.md&title=" + q("عائق: " + md), "أوقفني شيء فيها"),
             (ISSUES + "resource-update.md&title=" + q("تحديث: " + md), "معلومة خاطئة أو قديمة")]
    if md.startswith(("02-saudi-market-knowledge-framework/", "04-entrepreneur-toolkit/", "05-agentic-ai-lab/", "06-case-studies/reference-ventures/")):
        links.append((ISSUES + "expert-review.yml&resource=" + q(md), "أنا مختص وأستطيع مراجعتها"))
    items = "".join('<a href="%s" rel="noopener">%s</a>' % (esc(u), t) for u, t in links)
    return ('    <aside class="tell" aria-label="رأيك في الصفحة"><b>هل أفادتك هذه الصفحة؟</b> بلاغك علني على GitHub، فلا تكتب فيه أسماء عملاء ولا مبالغ.'
            '<span class="tell-links">%s</span></aside>' % items)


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


def build_page(md, page, known, level=None):
    depth = md.count("/") + 1
    up = "../" * depth

    def link(t):
        return up + "pages/" + t[:-3] + ".html" if t.endswith(".md") else up + t

    nav = site_nav.links("ar", up, site_nav.section_of("pages/" + md[:-3] + ".html"))
    parts, crumbs, trail, sofar = md.split("/"), ['<a href="%sindex.html">الرئيسية</a>' % up], [("الرئيسية", SITE)], ""
    for i, part in enumerate(parts[:-1]):
        sofar += part + "/"
        readme = sofar + "README.md"
        if readme in known and readme != md:
            crumbs.append('<span class="sep" aria-hidden="true">‹</span><a href="%s" dir="ltr">%s</a>' % (link(readme), esc(part)))
            trail.append((part, SITE + "pages/" + readme[:-3] + ".html"))
        else:
            crumbs.append('<span class="sep" aria-hidden="true">‹</span><span dir="ltr">%s</span>' % esc(part))
    crumbs.append('<span class="sep" aria-hidden="true">‹</span><span dir="ltr">%s</span>' % esc(parts[-1]))
    crumbs.append('<a class="gh" href="%s/blob/main/%s" rel="noopener">الملف على GitHub</a>' % (REPO, esc(md)))
    canonical = SITE + "pages/" + md[:-3] + ".html"
    trail.append((page["title"], canonical))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": page["title"][:110], "inLanguage": page["lang"], "url": canonical,
         "isPartOf": {"@type": "WebSite", "name": "SAAEA", "url": SITE}, "license": "https://creativecommons.org/licenses/by/4.0/",
         "author": {"@type": "Person", "name": "Mamdouh Alenezi"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u}
                                                        for i, (n, u) in enumerate(trail, 1)]}]}
    doc_lang = ' lang="en" dir="ltr"' if page["lang"] == "en" else ""
    values = {"src": md, "up": up, "title": esc(page["title"]), "description": esc(page["description"] or page["title"]),
              "canonical": canonical, "site": SITE, "nav": nav, "crumbs": "".join(crumbs), "doc_lang": doc_lang,
              "ld": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), "body": page["html"].rstrip(),
              "ready": ready_strip(md, level, up), "tell": tell_strip(md)}
    out = PAGE
    for key in ("src", "up", "title", "description", "canonical", "site", "nav", "crumbs", "doc_lang", "ld", "ready", "tell"):
        out = out.replace("{%s}" % key, values[key])
    return out.replace("{body}", values["body"])  # last, so nothing in a page is mistaken for a placeholder


def outputs():
    mds = sources()
    rendered = render(mds)
    known = set(mds)
    lv = levels()
    return {target(md): build_page(md, rendered[md], known, lv.get(md)) for md in mds}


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
