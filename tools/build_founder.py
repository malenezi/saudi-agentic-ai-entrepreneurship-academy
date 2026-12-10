#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build the founder pages: Start here, Quick wins and Cases by problem, in Arabic and English.

    python3 tools/build_founder.py            write the six pages
    python3 tools/build_founder.py --check    exit 1 if a page is out of date or a reference does not resolve

Writes start.html, start.en.html, quick-wins.html, quick-wins.en.html, cases.html and cases.en.html from
tools/founder_data.py and the resource catalog (tools/build_catalog.py). Every reference is resolved against the
catalog or against a heading of a built page; one that does not resolve stops the build. The pages are navigation
over what exists: they add no resource, figure or claim of their own. No server, no account, no tracking.
Standard library only.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_catalog  # noqa: E402
import founder_data as F  # noqa: E402
import site_nav  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = build_catalog.SITE
REPO = build_catalog.REPO
STARTUPS = "06-case-studies/saudi-agentic-startups.md"
SCENARIOS = "06-case-studies/illustrative-scenarios.md"

GRADE = {"أ": ("أرقام من الشركة نفسها", "Figures from the company itself", "a"),
         "ب": ("أرقام من المزوّد", "Figures from the vendor", "b"),
         "ج": ("إعلان بلا نتائج", "Announcement without results", "c")}
KIND = {"startup": ("دراسة حالة ريادية: أغلب مصادرها مواد الشركة", "Startup case study: mostly company sources", "c"),
        "challenge": ("تحدٍّ تطبيقي ببيانات مختلقة", "Founder challenge on invented data", "x"),
        "scenario": ("سيناريو توضيحي: منشأة متخيَّلة وأرقام افتراضية", "Illustrative scenario: an imagined business, assumed figures", "x"),
        "venture": ("مشروع مرجعي مختلق، شيفرته مختبرة", "Invented reference venture, tested code", "x")}

UI = {
    "ar": {"lang": "ar", "dir": "rtl", "other": "en", "other_label": "English", "skip": "انتقل إلى المحتوى", "nav": "أقسام المرجع",
           "search": "ابحث في عناوين الصفحات", "brand": "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي",
           "footer": 'المحتوى برخصة <bdi dir="ltr" lang="en">CC BY 4.0</bdi>، والبرامج برخصة <bdi dir="ltr" lang="en">Apache-2.0</bdi>. '
                     "مبادرة شخصية مستقلة، لا تمثل أي جهة. المحتوى تعليمي، وليس استشارة نظامية أو ضريبية أو مالية. "
                     "هذه الصفحة لا تضيف محتوى: كل ما فيها إحالة إلى مورد قائم في المرجع.",
           "tell": "استخدمت شيئاً من هذه الصفحة؟", "tell_link": "أخبرنا بما حدث، ولو لم يفد",
           "ev": {"documented": "موثّق", "tested": "مختبَر تقنياً"}},
    "en": {"lang": "en", "dir": "ltr", "other": "ar", "other_label": "العربية", "skip": "Skip to content", "nav": "Sections",
           "search": "Search page titles", "brand": "Saudi Agentic AI Entrepreneurship Academy",
           "footer": "Content under CC BY 4.0, code under Apache-2.0. An independent personal initiative that represents no organization. "
                     "Educational content, not legal, tax or financial advice. This page adds no content: everything on it points to an existing resource.",
           "tell": "Used something on this page?", "tell_link": "Tell us what happened, even if it did not help",
           "ev": {"documented": "Documented", "tested": "Technically tested"}},
}
ARABIC = re.compile("[\u0600-\u06ff]")
FEEDBACK = REPO + "/issues/new?template=used-this.yml"


def e(text):
    return html.escape(str(text), quote=True)


# ---------------------------------------------------------------- resolving references

class Refs:
    """Resolves every reference in founder_data against the catalog and the built pages, or fails loudly."""

    def __init__(self):
        self.data = build_catalog.catalog()
        self.items = {it["id"]: it for it in self.data["items"]}
        self.types = {t["id"]: t for t in self.data["types"]}
        self.grades = self._grades()
        self.anchors = {STARTUPS: self._headings(STARTUPS), SCENARIOS: self._headings(SCENARIOS)}
        self.what = self._what()
        self.problems = self._startup_problems()

    @staticmethod
    def _headings(md):
        page = (ROOT / "pages" / (md[:-3] + ".html")).read_text(encoding="utf-8")
        return [(i, re.sub(r"<[^>]+>", "", t).strip()) for i, t in re.findall(r'<h[23] id="([^"]+)"[^>]*>(.*?)</h[23]>', page)]

    @staticmethod
    def _grades():
        """The evidence grade of each operating case, as the case index (06-case-studies/README.md) states it."""
        out = {}
        for line in (ROOT / "06-case-studies" / "README.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"\| \[[^\]]+\]\(((?:saudi|global)/[^)]+\.md)\) \|[^|]*\|[^|]*\| (أ|ب|ج) \|", line)
            if m:
                out["06-case-studies/" + m.group(1)] = m.group(2)
        return out

    @staticmethod
    def _what():
        """What the agent does in each operating case, as the case index states it."""
        out = {}
        for line in (ROOT / "06-case-studies" / "README.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"\| \[[^\]]+\]\(((?:saudi|global)/[^)]+\.md)\) \|[^|]*\| ([^|]+) \|", line)
            if m:
                out["06-case-studies/" + m.group(1)] = m.group(2).strip()
        return out

    @staticmethod
    def _startup_problems():
        """The problem line of each startup case study («2. **المشكلة…**»), as the page states it."""
        out, n = {}, None
        for line in (ROOT / STARTUPS).read_text(encoding="utf-8").splitlines():
            m = re.match(r"## (\d+)\. ", line)
            if m:
                n = m.group(1)
            elif line.startswith("## "):
                n = None
            m = re.match(r"2\. \*\*المشكلة[^*]*\*\* (.+)", line)
            if n and m and n not in out:
                out[n] = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", m.group(1)).strip()
        return out

    def get(self, ref):
        """A reference as a dict: title_ar, title_en, href_ar, href_en, type label pair, description, kind badge."""
        if ":" in ref:
            kind, n = ref.split(":")
            md = SCENARIOS if kind == "scenario" else STARTUPS
            if kind == "startup":
                hit = [(i, t) for i, t in self.anchors[md] if re.match(r"%s\. " % n, t)]
            elif kind == "challenge":
                hit = [(i, t) for i, t in self.anchors[md] if re.match(r"T%s · " % n, t)]
            else:
                hit = [(i, t) for i, t in self.anchors[md] if re.match(r"(Scenario|السيناريو) %s\b" % n, t)]
            if len(hit) != 1:
                raise SystemExit("founder_data: %s does not resolve to one heading of %s" % (ref, md))
            anchor, title = hit[0]
            title = re.sub(r"^(\d+\. |T\d+ · )", "", title)
            href = "pages/%s.html#%s" % (md[:-3], anchor)
            k = KIND[kind]
            return {"t_ar": title, "t_en": title, "href_ar": href, "href_en": href, "type": ("دراسة حالة", "Case study") if kind != "challenge" else ("تحدٍّ تطبيقي", "Founder challenge"),
                    "d_ar": self.problems.get(n, "") if kind == "startup" else "", "d_en": "", "badge": (k[0], k[1], k[2]), "lang": ["ar"] if kind != "scenario" else ["ar", "en"]}
        if ref not in self.items:
            raise SystemExit("founder_data: %s is not in the catalog" % ref)
        it = self.items[ref]
        t = self.types[it["type"]]
        out = {"t_ar": it["t_ar"], "t_en": it["t_en"], "href_ar": it.get("href_ar", it["href"]), "href_en": it["href"],
               "type": (t["ar"], t["en"]), "d_ar": it.get("problem_ar") or it["d_ar"], "d_en": it.get("problem_en") or it["d_en"],
               "badge": None, "lang": it.get("lang", []), "ev": it["ev"], "item": it}
        if it["p"] in self.grades:
            g = GRADE[self.grades[it["p"]]]
            out["badge"] = (g[0], g[1], g[2])
            out["d_ar"] = self.what.get(it["p"], out["d_ar"])
        elif it["type"] == "venture":
            out["badge"] = KIND["venture"]
        elif it["p"] == SCENARIOS:
            out["badge"] = KIND["scenario"]
        return out


def href_ok(path):
    """A site path the builder links to exists on disk (the anchor is checked separately)."""
    target = path.split("#")[0]
    return (ROOT / target).exists()


# ---------------------------------------------------------------- shared markup

HEAD = '''<!doctype html>
<!--
  SAAEA · {name}. Generated by tools/build_founder.py from tools/founder_data.py and the resource catalog.
  Edit the data file, not this page. Licence: CC BY 4.0 (content), Apache-2.0 (script).
-->
<html lang="{lang}" dir="{dir}" data-root="">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SAAEA</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}{me}">
<link rel="alternate" hreflang="ar" href="{site}{ar_page}">
<link rel="alternate" hreflang="en" href="{site}{en_page}">
<link rel="alternate" hreflang="x-default" href="{site}{ar_page}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{brand}">
<meta property="og:locale" content="{locale}">
<meta property="og:url" content="{site}{me}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{site}assets/brand/saaea-banner.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="576">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site/page.css">
<link rel="stylesheet" href="assets/site/founder.css">
<script type="application/ld+json">{ld}</script>
</head>
<body class="founder {lang}">
<a class="skip" href="#main">{skip}</a>
<div class="top">
  <div class="wrap">
    <a class="brand" href="{home}">{brand}</a>
    <nav aria-label="{navlabel}">
{nav}
      <a href="{other_page}" lang="{other}" dir="{other_dir}" hreflang="{other}">{other_label}</a>
    </nav>
    <div class="search" role="search">
      <input id="q" type="search" dir="auto" autocomplete="off" placeholder="{search}" aria-label="{search}" aria-controls="results">
      <ul class="results" id="results" hidden></ul>
    </div>
  </div>
</div>
'''

FOOT = '''<footer>
  <div class="wrap">{footer}</div>
</footer>
<script src="assets/site/page.js" defer></script>
{scripts}</body>
</html>
'''


def head(name, lang, title, desc, me, pair, ld):
    ui = UI[lang]
    ar_page, en_page = pair
    values = {"name": name, "lang": lang, "dir": ui["dir"], "title": e(title), "desc": e(desc), "site": SITE, "me": me,
              "ar_page": ar_page, "en_page": en_page, "brand": e(ui["brand"]), "locale": "ar_SA" if lang == "ar" else "en_US",
              "ld": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), "skip": ui["skip"],
              "home": "index.html" if lang == "ar" else "index.en.html", "navlabel": ui["nav"],
              "nav": site_nav.links(lang, "", me), "other_page": en_page if lang == "ar" else ar_page, "other": ui["other"],
              "other_dir": "ltr" if lang == "ar" else "rtl", "other_label": ui["other_label"], "search": e(ui["search"])}
    out = HEAD
    for k, v in values.items():
        out = out.replace("{%s}" % k, str(v))
    return out


def foot(lang, scripts=""):
    return FOOT.replace("{footer}", UI[lang]["footer"]).replace("{scripts}", scripts)


def tell(lang):
    ui = UI[lang]
    return '  <p class="tell">%s <a href="%s">%s</a>.</p>\n' % (e(ui["tell"]), FEEDBACK, e(ui["tell_link"]))


def card(r, lang, short=False):
    """One resource as a list item: its type, its title, what it is for, and its evidence or source badge."""
    ar = lang == "ar"
    href = r["href_ar"] if ar else r["href_en"]
    if not href_ok(href) and not href.startswith("http"):
        raise SystemExit("founder pages: %s does not exist" % href)
    title = r["t_ar"] if ar else r["t_en"]
    desc = r["d_ar"] if ar else (r["d_en"] or "")
    parts = ['<span class="kind">%s</span>' % e(r["type"][0 if ar else 1])]
    if r.get("badge"):
        parts.append('<span class="badge %s">%s</span>' % (r["badge"][2], e(r["badge"][0 if ar else 1])))
    elif r.get("ev") == "tested":
        parts.append('<span class="badge tested">%s</span>' % e(UI[lang]["ev"]["tested"]))
    if r["lang"] and lang not in r["lang"]:
        parts.append('<span class="badge x">%s</span>' % ("بالإنجليزية" if ar else "In Arabic"))
    out = '<li><a href="%s"><span class="meta">%s</span><span class="t"%s>%s</span>' % (
        e(href), "".join(parts), ' lang="ar" dir="rtl"' if not ar and ARABIC.search(title) else "", e(title))
    if desc and not short:
        out += '<span class="d"%s>%s</span>' % (' lang="ar" dir="rtl"' if not ar and ARABIC.search(desc) else "", e(desc))
    return out + "</a></li>"


def cards(refs, lang, R, short=False):
    return '<ul class="cards">%s</ul>' % "".join(card(R.get(x), lang, short) for x in refs)


# ---------------------------------------------------------------- Start here

START_UI = {
    "ar": {"title": "ابدأ من هنا: من حاجتك إلى أول نتيجة", "h1": "ابدأ من هنا",
           "desc": "ست رحلات للمؤسس تبدأ من حاجته لا من المنهج: فكرة، أو مشكلة تتحقق منها، أو فرصة لوكيل ذكي، أو أول وكيل، أو أول عميل يدفع، أو منشأة قائمة. دون تسجيل.",
           "lead": "لا يلزمك أن تعرف كيف رُتّب المرجع، ولا أن تسجّل في مقرر. اختر ما تريد إنجازه الآن، وستجد الموارد التي تبدأ بها، والأدوات، والحالات، ونشاطاً عملياً، وخطوة تالية واضحة.",
           "pick": "ماذا تريد أن تنجز؟", "finder_h": "أو صف وضعك بكلماتك",
           "finder_p": "اكتب جملة عن مشروعك أو مشكلتك، مثل: «أملك متجراً إلكترونياً وتتكرر علينا أسئلة العملاء عن الطلبات». نقترح عليك موارد من المرجع تطابق كلماتك، ونقول لماذا اقترحنا كلاً منها. يجري البحث في متصفحك ولا يُرسل ما تكتبه.",
           "finder_label": "صف مشروعك أو مشكلتك", "finder_btn": "اقترح موارد", "finder_note": "بحث بالكلمات في فهرس المرجع، لا ذكاء اصطناعي: يرتّب النتائج بحسب ندرة الكلمة وموضعها، ويردّ الكلمة إلى جذرها التقريبي، ويقابل المصطلح العربي بالإنجليزي من مسارد المقررات. لا يقترح إلا مورداً موجوداً، وقد يفوته مورد مناسب بكلمات مختلفة.",
           "goal": "الهدف", "start": "ابدأ بهذه الموارد", "tools": "أدوات وقوالب", "domains": "مجالات السوق السعودي المرتبطة",
           "cases": "حالات تقرؤها", "activity": "نشاط عملي", "next": "الخطوة التالية", "learn": "للتعلّم المنظم (اختياري)",
           "all": "كل الموارد في مكتبة الموارد", "diag": "لا تعرف أي رحلة تناسبك؟ شخّص جاهزية مشروعك في نحو عشرين دقيقة"},
    "en": {"title": "Start here: from your need to a first result", "h1": "Start here",
           "desc": "Six founder journeys that start from what you need, not from the curriculum: an idea, a problem to validate, an AI agent opportunity, a first agent, a first paying customer, or an existing business. No registration.",
           "lead": "You do not need to know how the reference is organized, or to enroll in a course. Choose what you want to get done now, and you will find where to start, the tools, the cases, a practical activity and a clear next step.",
           "pick": "What do you want to get done?", "finder_h": "Or describe your situation in your own words",
           "finder_p": "Write a sentence about your venture or problem, for example: \"I run an online store and we keep getting the same customer questions about orders.\" We suggest resources from the reference that match your words, and say why each was suggested. The search runs in your browser and sends nothing.",
           "finder_label": "Describe your venture or problem", "finder_btn": "Suggest resources", "finder_note": "Word search on the reference's index, not AI: it ranks by how rare and where a word is, reduces words to an approximate stem, and pairs Arabic and English terms from the course glossaries. It only suggests resources that exist, and may miss a relevant one described in different words.",
           "goal": "Objective", "start": "Start with these", "tools": "Tools and templates", "domains": "Related Saudi market domains",
           "cases": "Cases to read", "activity": "Practical activity", "next": "Next step", "learn": "Structured learning (optional)",
           "all": "Everything in the resource library", "diag": "Not sure which journey fits? Run the readiness diagnostic in about twenty minutes"},
}


def finder_index(R, lang):
    """The compact index the finder searches: every catalog resource, with the fields a visitor's words can match."""
    ar = lang == "ar"
    rows = []
    for it in R.data["items"]:
        rows.append([it["id"], it["t_ar"] if ar else it["t_en"], (it.get("problem_ar") or it["d_ar"]) if ar else (it.get("problem_en") or it["d_en"]),
                     it.get("href_ar", it["href"]) if ar else it["href"], R.types[it["type"]]["ar" if ar else "en"],
                     " ".join([it["t_ar"], it["t_en"], it["d_ar"], it["d_en"], it.get("problem_ar", ""), it.get("problem_en", ""),
                               it.get("out_ar", ""), " ".join(it["tasks"])]),
                     it["tasks"], it["type"]])
    return rows


def start_page(lang, R):
    ui, ar = START_UI[lang], lang == "ar"
    me, pair = ("start.html" if ar else "start.en.html"), ("start.html", "start.en.html")
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": ui["title"], "inLanguage": lang, "url": SITE + me,
          "isPartOf": {"@type": "WebSite", "name": "SAAEA", "url": SITE}, "isAccessibleForFree": True,
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i, "name": j["ar" if ar else "en"], "url": SITE + me + "#" + j["id"]} for i, j in enumerate(F.JOURNEYS, 1)]}}
    out = [head("Start here", lang, ui["title"], ui["desc"], me, pair, ld)]
    out.append('<header class="hero"><div class="wrap">\n  <h1>%s</h1>\n  <p class="lead">%s</p>\n</div></header>\n' % (e(ui["h1"]), e(ui["lead"])))
    out.append('<main id="main" class="wrap">\n  <section aria-labelledby="h-pick">\n    <h2 id="h-pick">%s</h2>\n    <ol class="intents">\n' % e(ui["pick"]))
    for i, j in enumerate(F.JOURNEYS, 1):
        out.append('      <li><a href="#%s"><span class="n">%d</span><span class="t">%s</span><span class="d">%s</span></a></li>\n'
                   % (j["id"], i, e(j["ar" if ar else "en"]), e(j["goal_ar" if ar else "goal_en"])))
    out.append('    </ol>\n    <p class="aside"><a href="%s">%s</a> · <a href="%s">%s</a></p>\n  </section>\n'
               % ("diagnostic.html" if ar else "diagnostic.en.html", e(ui["diag"]), "explore.html" if ar else "explore.en.html", e(ui["all"])))
    # The finder: progressive enhancement; without script the six journeys and the library still work.
    out.append('''  <section class="finder" aria-labelledby="h-finder">
    <h2 id="h-finder">{h}</h2>
    <p>{p}</p>
    <form id="finder" role="search" onsubmit="return false">
      <label for="finder-q">{label}</label>
      <div class="row"><textarea id="finder-q" rows="2" dir="auto"></textarea><button type="submit" id="finder-go">{btn}</button></div>
    </form>
    <div id="finder-out" aria-live="polite"></div>
    <p class="fine">{note}</p>
  </section>
'''.format(h=e(ui["finder_h"]), p=e(ui["finder_p"]), label=e(ui["finder_label"]), btn=e(ui["finder_btn"]), note=e(ui["finder_note"])))
    for i, j in enumerate(F.JOURNEYS, 1):
        nxt = j["next"]
        href, label = (nxt[0], nxt[1]) if ar else (nxt[2], nxt[3])
        out.append('  <section class="journey" id="%s" aria-labelledby="h-%s">\n    <h2 id="h-%s"><span class="n">%d</span> %s</h2>\n'
                   % (j["id"], j["id"], j["id"], i, e(j["ar" if ar else "en"])))
        out.append('    <p class="goal"><b>%s:</b> %s</p>\n' % (e(ui["goal"]), e(j["goal_ar" if ar else "goal_en"])))
        for key in ("start", "tools", "domains", "cases"):
            out.append('    <h3>%s</h3>\n    %s\n' % (e(ui[key]), cards(j[key], lang, R)))
        out.append('    <h3>%s</h3>\n    %s\n' % (e(ui["activity"]), cards([j["activity"]], lang, R)))
        out.append('    <p class="next"><span>%s</span> <a class="btn" href="%s">%s</a></p>\n' % (e(ui["next"]), href, e(label)))
        out.append('    <h3>%s</h3>\n    %s\n  </section>\n' % (e(ui["learn"]), cards(j["learn"], lang, R, short=True)))
    out.append(tell(lang))
    out.append("</main>\n")
    data = {"items": finder_index(R, lang), "journeys": [[j["id"], j["ar" if ar else "en"]] for j in F.JOURNEYS],
            "words": F.INTENT_WORDS, "lang": lang, "synonyms": R.data["synonyms"],
            "ui": {"why": "لماذا: يطابق" if ar else "Why: matches", "none": "لم نجد مورداً يطابق كلماتك. جرّب كلمات أخرى، أو ابحث في مكتبة الموارد." if ar else
                   "No resource matches your words. Try other words, or search the resource library.",
                   "journey": "الرحلة الأقرب إلى ما كتبت:" if ar else "The journey closest to what you wrote:",
                   "library": "explore.html" if ar else "explore.en.html", "more": "ابحث عن الكلمات نفسها في مكتبة الموارد" if ar else "Search the same words in the resource library"}}
    script = '<script type="application/json" id="finder-data">%s</script>\n<script src="assets/site/search-core.js" defer></script>\n<script src="assets/site/finder.js" defer></script>\n' % (
        json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    out.append(foot(lang, script))
    return "".join(out)


# ---------------------------------------------------------------- Quick wins

QW_UI = {
    "ar": {"title": "إنجازات عملية سريعة: نتيجة ملموسة في جلسة واحدة", "h1": "إنجازات عملية سريعة",
           "desc": "ست تجارب عملية قصيرة، كل منها بهدف واضح وخطوات مرتبة وموارد قائمة ومخرج ملموس: التحقق من مشكلة، وتقييم فرصة وكيل، والتحضير لمقابلة عميل، وتقدير الإمكانات التجارية، وأول وكيل، وعرض تجربة تشغيلية مدفوعة.",
           "lead": "كل تجربة هنا قائمة بذاتها: هدف واحد، وخطوات بترتيبها، وموارد من المرجع، ومخرج تبني عليه غداً. لا تسجيل، ولا مقرر سابق.",
           "index": "اختر تجربة", "goal": "الهدف", "time": "المدة", "time_src": "كما يذكرها", "no_time": "لا يذكر المرجع مدة لهذه التجربة كاملة؛ أوقات الخطوات بين قوسين حيث يذكرها.",
           "steps": "الخطوات", "uses": "تستخدم:", "out": "المخرج الرئيس", "deeper": "للتعمق",
           "honest": "لم تُجرَّب هذه التجارب مع مستخدمين بعد. المدد منقولة من الموارد نفسها، وهي تقدير لا قياس."},
    "en": {"title": "Quick wins: a tangible result in one sitting", "h1": "Quick wins",
           "desc": "Six short practical experiences, each with a clear objective, ordered steps, existing resources and a tangible output: validate a problem, evaluate an agent opportunity, prepare a customer interview, estimate commercial potential, build a first agent, and prepare a paid pilot.",
           "lead": "Each experience stands on its own: one objective, steps in order, resources from the reference, and an output to build on tomorrow. No registration, no prior course.",
           "index": "Choose an experience", "goal": "Objective", "time": "Time", "time_src": "as stated in", "no_time": "The reference states no time for this experience as a whole; step times are given in brackets where stated.",
           "steps": "Steps", "uses": "Uses:", "out": "What you come away with", "deeper": "To go deeper",
           "honest": "These experiences have not yet been tried with users. Times are copied from the resources themselves: estimates, not measurements."},
}


def qw_page(lang, R):
    ui, ar = QW_UI[lang], lang == "ar"
    me, pair = ("quick-wins.html" if ar else "quick-wins.en.html"), ("quick-wins.html", "quick-wins.en.html")
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": ui["title"], "inLanguage": lang, "url": SITE + me,
          "isPartOf": {"@type": "WebSite", "name": "SAAEA", "url": SITE}, "isAccessibleForFree": True,
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i, "name": q["ar" if ar else "en"], "url": SITE + me + "#" + q["id"]} for i, q in enumerate(F.QUICK_WINS, 1)]}}
    out = [head("Quick wins", lang, ui["title"], ui["desc"], me, pair, ld)]
    out.append('<header class="hero"><div class="wrap">\n  <h1>%s</h1>\n  <p class="lead">%s</p>\n</div></header>\n' % (e(ui["h1"]), e(ui["lead"])))
    out.append('<main id="main" class="wrap">\n  <p class="honest">%s</p>\n  <section aria-labelledby="h-index">\n    <h2 id="h-index">%s</h2>\n    <ol class="intents">\n' % (e(ui["honest"]), e(ui["index"])))
    for i, q in enumerate(F.QUICK_WINS, 1):
        time = q["time_ar" if ar else "time_en"]
        out.append('      <li><a href="#%s"><span class="n">%d</span><span class="t">%s</span><span class="d">%s</span>%s</a></li>\n'
                   % (q["id"], i, e(q["ar" if ar else "en"]), e(q["out_ar" if ar else "out_en"]), '<span class="time">%s</span>' % e(time) if time else ""))
    out.append("    </ol>\n  </section>\n")
    for i, q in enumerate(F.QUICK_WINS, 1):
        out.append('  <section class="journey" id="%s" aria-labelledby="h-%s">\n    <h2 id="h-%s"><span class="n">%d</span> %s</h2>\n'
                   % (q["id"], q["id"], q["id"], i, e(q["ar" if ar else "en"])))
        out.append('    <p class="goal"><b>%s:</b> %s</p>\n' % (e(ui["goal"]), e(q["goal_ar" if ar else "goal_en"])))
        if q["time_ar"]:
            src = R.get(q["source"])
            out.append('    <p class="timing"><b>%s:</b> %s <span class="src">(%s <a href="%s">%s</a>)</span></p>\n'
                       % (e(ui["time"]), e(q["time_ar" if ar else "time_en"]), e(ui["time_src"]), e(src["href_ar" if ar else "href_en"]), e(src["t_ar" if ar else "t_en"])))
        else:
            out.append('    <p class="timing">%s</p>\n' % e(ui["no_time"]))
        out.append('    <h3>%s</h3>\n    <ol class="steps">\n' % e(ui["steps"]))
        for s_ar, s_en, refs in q["steps"]:
            out.append("      <li><p>%s</p>" % e(s_ar if ar else s_en))
            if refs:
                links = []
                for x in refs:
                    r = R.get(x)
                    links.append('<a href="%s">%s</a>' % (e(r["href_ar" if ar else "href_en"]), e(r["t_ar" if ar else "t_en"])))
                out.append('<p class="uses"><b>%s</b> %s</p>' % (e(ui["uses"]), (" · ").join(links)))
            out.append("</li>\n")
        out.append("    </ol>\n")
        out.append('    <div class="out"><h3>%s</h3><p>%s</p></div>\n' % (e(ui["out"]), e(q["out_ar" if ar else "out_en"])))
        out.append('    <h3>%s</h3>\n    %s\n  </section>\n' % (e(ui["deeper"]), cards(q["deeper"], lang, R, short=True)))
    out.append(tell(lang))
    out.append("</main>\n")
    out.append(foot(lang))
    return "".join(out)


# ---------------------------------------------------------------- Cases by business problem

CASES_UI = {
    "ar": {"title": "دراسات الحالة بحسب المشكلة التجارية", "h1": "الحالات بحسب المشكلة",
           "desc": "ابدأ من المشكلة التي تعرفها: خدمة العملاء، والمواعيد، والمخزون، والمبيعات، والأعمال الإدارية، وتجربة العملاء، ودعم القرار، والامتثال، والبيانات داخل المملكة. لكل حالة مستوى دليلها.",
           "lead": "ابدأ من المشكلة التي تعرفها في منشأتك أو سوقك، لا من نوع التقنية. تحت كل مشكلة حالات تشغيل ودراسات لشركات سعودية وسيناريوهات للتدريب، ولكل منها وسم يقول ما نوع الدليل الذي وراءها.",
           "legend_h": "كيف تقرأ الوسوم", "legend": [
               ("a", "أرقام من الشركة نفسها: الشركة صاحبة التجربة نشرت النتائج. مرجع تعليمي، والأرقام معلنة ذاتياً."),
               ("b", "أرقام من المزوّد: الحالة حقيقية، والناشر هو من باع الحل. اقرأها كما تقرأ مادة تسويقية."),
               ("c", "إعلان بلا نتائج، أو دراسة حالة أغلب مصادرها مواد الشركة: دليل على ما يُبنى، لا على عائده."),
               ("x", "سيناريو توضيحي، أو تحدٍّ تطبيقي، أو مشروع مرجعي: مختلق للتعليم ومُعلَن ذلك. لا يُستشهد به دليلاً.")],
           "none_verified": "لا توجد حتى الآن حالة تحقق منها طرف مستقل.", "pick": "اختر مشكلة", "all": "كل دراسات الحالة وأنواعها"},
    "en": {"title": "Case studies by business problem", "h1": "Cases by business problem",
           "desc": "Start from a problem you recognize: customer service, appointments, inventory, sales, administration, customer experience, decision support, compliance, and data kept in the Kingdom. Every case carries its evidence level.",
           "lead": "Start from the problem you know in your business or market, not from the technology. Under each problem are operating cases, Saudi startup case studies and training scenarios, each labelled with the kind of evidence behind it.",
           "legend_h": "How to read the labels", "legend": [
               ("a", "Figures from the company itself: the company that ran it published the results. A teaching reference; the figures are self-reported."),
               ("b", "Figures from the vendor: the case is real, and the publisher sold the solution. Read it as you would marketing material."),
               ("c", "Announcement without results, or a startup case study drawn mostly from company material: evidence of what is being built, not of its return."),
               ("x", "Illustrative scenario, founder challenge or reference venture: invented for teaching, and labelled so. Not to be cited as evidence.")],
           "none_verified": "No case has yet been verified by an independent party.", "pick": "Choose a problem", "all": "All case studies and their kinds"},
}


def cases_page(lang, R):
    ui, ar = CASES_UI[lang], lang == "ar"
    me, pair = ("cases.html" if ar else "cases.en.html"), ("cases.html", "cases.en.html")
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": ui["title"], "inLanguage": lang, "url": SITE + me,
          "isPartOf": {"@type": "WebSite", "name": "SAAEA", "url": SITE}, "isAccessibleForFree": True,
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i, "name": p["ar" if ar else "en"], "url": SITE + me + "#" + p["id"]} for i, p in enumerate(F.PROBLEMS, 1)]}}
    out = [head("Cases by problem", lang, ui["title"], ui["desc"], me, pair, ld)]
    out.append('<header class="hero"><div class="wrap">\n  <h1>%s</h1>\n  <p class="lead">%s</p>\n</div></header>\n' % (e(ui["h1"]), e(ui["lead"])))
    out.append('<main id="main" class="wrap">\n  <section class="legend" aria-labelledby="h-legend">\n    <h2 id="h-legend">%s</h2>\n    <ul>\n' % e(ui["legend_h"]))
    for cls, text in ui["legend"]:
        out.append('      <li><span class="badge %s" aria-hidden="true"></span>%s</li>\n' % (cls, e(text)))
    out.append('    </ul>\n    <p><b>%s</b> <a href="pages/06-case-studies/README.html">%s</a></p>\n  </section>\n' % (e(ui["none_verified"]), e(ui["all"])))
    out.append('  <section aria-labelledby="h-pick">\n    <h2 id="h-pick">%s</h2>\n    <ul class="chips">\n' % e(ui["pick"]))
    for p in F.PROBLEMS:
        out.append('      <li><a href="#%s">%s <span>%d</span></a></li>\n' % (p["id"], e(p["ar" if ar else "en"]), len(p["refs"])))
    out.append("    </ul>\n  </section>\n")
    for p in F.PROBLEMS:
        out.append('  <section class="journey" id="%s" aria-labelledby="h-%s">\n    <h2 id="h-%s">%s</h2>\n    <p class="goal">%s</p>\n    %s\n  </section>\n'
                   % (p["id"], p["id"], p["id"], e(p["ar" if ar else "en"]), e(p["d_ar" if ar else "d_en"]), cards(p["refs"], lang, R)))
    out.append(tell(lang))
    out.append("</main>\n")
    out.append(foot(lang))
    return "".join(out)


# ---------------------------------------------------------------- build

def outputs():
    R = Refs()
    return [(ROOT / "start.html", start_page("ar", R)), (ROOT / "start.en.html", start_page("en", R)),
            (ROOT / "quick-wins.html", qw_page("ar", R)), (ROOT / "quick-wins.en.html", qw_page("en", R)),
            (ROOT / "cases.html", cases_page("ar", R)), (ROOT / "cases.en.html", cases_page("en", R))]


def main(argv):
    targets = outputs()
    if "--check" in argv:
        stale = [out.name for out, text in targets if not out.exists() or out.read_text(encoding="utf-8") != text]
        print("founder pages: every reference resolves, pages up to date" if not stale else "out of date: " + ", ".join(stale))
        return 1 if stale else 0
    for out, text in targets:
        out.write_text(text, encoding="utf-8")
        print("built", out.name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
