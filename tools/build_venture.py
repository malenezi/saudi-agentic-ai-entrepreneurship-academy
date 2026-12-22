#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build the Venture Toolkit: its pages, its documentation and the compliance screen's data.

    python3 tools/build_venture.py            write venture/*.html, venture/compliance.json and
                                              04-entrepreneur-toolkit/venture-tools/*.md
    python3 tools/build_venture.py --check    exit 1 if any of them is missing, stale or orphaned

Everything comes from tools/venture_data.py. The compliance screen takes each instrument from the regulatory
register and each source's link and latest date from SOURCES.md, and refuses to build if an instrument is not
in the register or a source is not in SOURCES.md. Standard library only.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_nav  # noqa: E402
import venture_data as V  # noqa: E402
import venture_en as VE  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "venture"
DOCS = ROOT / "04-entrepreneur-toolkit" / "venture-tools"
SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy"
REGISTER = ROOT / "02-saudi-market-knowledge-framework" / "regulatory-register.md"
SOURCES = ROOT / "SOURCES.md"
TOOLS = {t["id"]: t for t in V.TOOLS}
STAGE = {s["id"]: s for s in V.STAGES}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
REGISTER_REVIEW = "16 November 2026"

def esc(text):
    return html.escape(str(text), quote=True)


def fmt_date(d, ar=False):
    day, month, year = d
    return "%d %s %d" % (day, (AR_MONTHS if ar else MONTHS)[month - 1], year)


# ---- Compliance data, resolved against the register and SOURCES.md ------------------------------------
def source_rows():
    rows = {}
    for line in SOURCES.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| ([A-D]\d+) \|", line)
        if m:
            rows[m.group(1)] = line
    return rows


def to_date(day, mon, year):
    return (int(day), [m[:3] for m in MONTHS].index(mon[:3]) + 1, int(year))


VERB_DATE_RE = re.compile(r"(?<!not )(?:read|opened|returned by search|fetch|checked|verified)[^|]{0,30}?\b(\d{1,2}) (%s)[a-z]* (\d{4})\b" % "|".join(m[:3] for m in MONTHS), re.I)
BATCH_RE = re.compile(r"\(([^)]*)\) (?:added|re-verified[^*]*?) \*\*(\d{1,2}) (\w+) (\d{4})\*\*")


def batches():
    """SOURCES.md's header: which A-entries were added (and so checked) on which date."""
    head = SOURCES.read_text(encoding="utf-8").split("\n| ", 1)[0]
    dated = []
    for ids, day, mon, year in BATCH_RE.findall(head):
        for lo, hi in re.findall(r"A(\d+)(?: to A(\d+))?", ids):
            dated.append((int(lo), int(hi or lo), to_date(day, mon, year)))
    return dated


def checked_on(sid, line, dated):
    """When the Academy last checked a source: a dated reading in the notes, else the batch date, else None."""
    notes = line.split("|")[4] if line.count("|") >= 5 else ""
    found = [to_date(d, m, y) for d, m, y in VERB_DATE_RE.findall(notes)]
    if found:
        return max(found, key=lambda t: (t[2], t[1], t[0]))
    n = int(sid[1:])
    for lo, hi, date in dated:
        if lo <= n <= hi:
            return date
    return None


def compliance_data():
    register = REGISTER.read_text(encoding="utf-8")
    rows = source_rows()
    dated = batches()
    problems, instruments = [], []
    first_cells = [line.split("|")[1] for line in register.splitlines() if line.startswith("| ") and not line.startswith("| Instrument")]
    for ins in V.INSTRUMENTS:
        if not any(ins["register"] in cell for cell in first_cells):
            problems.append("%s: '%s' is not the first cell of a row in the regulatory register" % (ins["id"], ins["register"]))
        sources = []
        for sid in ins["sources"]:
            line = rows.get(sid)
            if not line:
                problems.append("%s: source %s is not in SOURCES.md" % (ins["id"], sid))
                continue
            cells = line.split("|")
            links = LINK_RE.findall(cells[3]) if len(cells) > 3 else []
            date = checked_on(sid, line, dated)
            sources.append(dict(id=sid, url=links[0] if links else None,
                                checked=fmt_date(date) if date else REGISTER_REVIEW + " (register review)",
                                checked_ar=fmt_date(date, True) if date else "16 نوفمبر 2026 (مراجعة السجل)"))
            if not links:
                problems.append("%s: source %s has no link in SOURCES.md" % (ins["id"], sid))
        item = {k: ins[k] for k in ("id", "status", "when", "artefacts", "ar", "en", "published", "action_ar", "action_en")}
        if "revenue_over" in ins:
            item["revenue_over"] = ins["revenue_over"]
        item["sources"] = sources
        instruments.append(item)
    asked = {q[0] for q in V.QUESTIONS}
    for ins in V.INSTRUMENTS:
        for q in ins["when"]:
            if q not in asked:
                problems.append("%s: trigger '%s' is not a question" % (ins["id"], q))
    data = dict(about="Built by tools/build_venture.py from tools/venture_data.py, the regulatory register and SOURCES.md. Educational screen, not legal advice.",
                register_review=REGISTER_REVIEW, vat=V.VAT, instruments=instruments,
                lawyer=V.LAWYER, artefacts=[dict(n=n, ar=ar, en=en) for n, ar, en in V.ARTEFACTS],
                questions=[dict(id=q, ar=ar, en=en, default=d) for q, ar, en, d in V.QUESTIONS])
    return data, problems


# ---- Links ------------------------------------------------------------------------------------------------
def href_from(target, depth):
    """A repository target as a link from a page `depth` folders below the site root."""
    up = "../" * depth
    if target.endswith(".md"):
        return up + "pages/" + target[:-3] + ".html"
    return up + target


def md_link(target):
    """A repository target as a link from 04-entrepreneur-toolkit/venture-tools/*.md."""
    return "../../" + target


def tool_href(tid, depth=1):
    if tid.startswith("classic:"):
        return href_from(V.CLASSIC[tid]["href"], depth)
    return ("../" * (depth - 1)) + tid + ".html" if depth >= 1 else "venture/" + tid + ".html"


def tool_name(tid, lang="ar"):
    if tid.startswith("classic:"):
        return V.CLASSIC[tid][lang]
    return TOOLS[tid][lang]


# ---- Page shell -------------------------------------------------------------------------------------------
HEAD = '''<!doctype html>
<!-- SAAEA · Venture Toolkit. Generated by tools/build_venture.py from tools/venture_data.py; edit the data, then run the builder.
     Licence: CC BY 4.0 (text), Apache-2.0 (code). -->
<html lang="{lang}" dir="{dir}" data-root="../">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SAAEA</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
{alternates}<meta property="og:type" content="website">
<meta property="og:site_name" content="الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}assets/brand/social-preview.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="../assets/brand/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="../assets/brand/favicon-192.png">
<link rel="apple-touch-icon" href="../assets/brand/favicon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/site/page.css">
<link rel="stylesheet" href="../assets/site/tools.css">
<link rel="stylesheet" href="../assets/site/venture.css">
</head>
<body>
<a class="skip" href="#doc">{skip}</a>
<div class="top">
  <div class="wrap">
    <a class="brand" href="../{home}">{brand}</a>
    <nav aria-label="{navlabel}">
{nav}
{otherlink}    </nav>
    <div class="search" role="search">
      <input id="q" type="search" dir="auto" autocomplete="off" placeholder="{search}" aria-label="{search}" aria-controls="results">
      <ul class="results" id="results" hidden></ul>
    </div>
  </div>
</div>

<div class="wrap">
  <main>
    <article class="doc" id="doc" tabindex="-1">
'''

FOOT = '''    </article>
  </main>
</div>

<footer>
  <div class="wrap">{footer}</div>
</footer>
<script src="../assets/site/page.js" defer></script>
{scripts}</body>
</html>
'''

FOOTER_AR = ('المحتوى برخصة <bdi dir="ltr" lang="en">CC BY 4.0</bdi>، والبرامج برخصة <bdi dir="ltr" lang="en">Apache-2.0</bdi>. '
             'مبادرة شخصية مستقلة، لا تمثل أي جهة. الأدوات تحسب ما تدخله فقط، ولا تُرسل شيئاً، وليست استشارة قانونية أو مالية أو تنظيمية ولا شهادة امتثال.')
FOOTER_EN = ('Content <bdi>CC BY 4.0</bdi>, code <bdi>Apache-2.0</bdi>. An independent personal initiative that represents no organization. '
             'The tools compute only what you type, send nothing, and are not legal, financial or regulatory advice or a certification.')


def page(name, title, description, body, current, lang="ar", scripts=(), alternates=""):
    ar = lang == "ar"
    # The Arabic page is the default for a language neither page declares.
    for line in alternates.splitlines():
        if 'hreflang="ar"' in line and "x-default" not in alternates:
            alternates += line.replace('hreflang="ar"', 'hreflang="x-default"') + "\n"
    nav = site_nav.links("ar" if ar else "en", "../", site_nav.section_of(current))
    other = name.replace(".en.html", ".html") if not ar else name[:-5] + ".en.html"
    has_other = other != name and (other in ("index.html", "index.en.html") or other[:-5].split(".")[0] in TOOLS)
    otherlink = ('      <a href="%s" lang="%s" dir="%s" hreflang="%s">%s</a>\n' % (other, "en" if ar else "ar", "ltr" if ar else "rtl", "en" if ar else "ar",
                 "English" if ar else "العربية")) if has_other else ""
    head = HEAD.format(lang=lang, dir="rtl" if ar else "ltr", title=esc(title), description=esc(description), canonical=SITE + "venture/" + name,
                       alternates=alternates, site=SITE, skip="انتقل إلى المحتوى" if ar else "Skip to content", home="index.html" if ar else "index.en.html",
                       navlabel="أقسام الأكاديمية" if ar else "Sections", nav=nav, otherlink=otherlink,
                       brand="الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي" if ar else "Saudi Agentic AI Entrepreneurship Academy",
                       search="ابحث في عناوين الصفحات" if ar else "Search page titles")
    tags = "".join('<script src="../assets/site/%s" defer></script>\n' % s for s in scripts)
    return head + body + FOOT.format(footer=FOOTER_AR if ar else FOOTER_EN, scripts=tags)


READY = ('      <p class="ready"><span class="lvl tested">مختبَر تقنياً</span> حساباتها تتحقق منها اختبارات آلية على كل تغيير. '
         '<span class="lvl none">لم يُجرَّب مع مستخدمين</span> لم يستخدمها مؤسسون حقيقيون بعد. القيم الافتراضية من مثال «ريم» و«مِسكة» المختلق للتعليم، '
         'لا إحصاءات ولا متوسطات سوق: ضع أرقامك. <a href="../pages/ecosystem/governance.html">ما تعنيه المستويات</a></p>\n')

PRIVACY = ('      <p class="fine privacy">كل حساب يجري في متصفحك ولا يُرسل شيء مما تكتبه. لا يُحفظ شيء إلا إذا اخترت ذلك في '
           '<a href="workspace.html">ملف المشروع</a>، وعندها يبقى في هذا المتصفح وحده وتستطيع حذفه متى شئت.</p>\n')


# ---- Fields -----------------------------------------------------------------------------------------------
def control(fld, cid, extra=""):
    k, kind, d = fld["k"], fld["kind"], fld["d"]
    attrs = 'id="%s" data-k="%s"%s' % (cid, k, extra)
    if fld.get("share"):
        attrs += ' data-share="%s"' % fld["share"]
    if kind == "sel":
        opts = "".join('<option value="%s"%s>%s</option>' % (esc(v), " selected" if str(v) == str(d) else "", esc(label)) for v, label in fld["opts"])
        return "<select %s>%s</select>" % (attrs, opts)
    if kind == "check":
        return '<input type="checkbox" %s%s>' % (attrs, " checked" if d else "")
    if kind == "area":
        return '<textarea %s rows="2" dir="auto">%s</textarea>' % (attrs, esc(d or ""))
    if kind == "text":
        return '<input type="text" %s dir="auto" value="%s">' % (attrs, esc(d or ""))
    step = fld.get("step", "any")
    value = "" if d is None else str(d)
    return '<input type="number" %s inputmode="decimal" step="%s" dir="ltr" value="%s">' % (attrs, step, esc(value))


def field_html(tid, fld):
    cid = "%s-%s" % (tid, fld["k"])
    wide = " wide" if fld["kind"] in ("area",) or (fld["kind"] == "text" and len(str(fld["d"] or "")) > 30) else ""
    if fld["kind"] == "check":
        return '<label class="chk%s" for="%s">%s <span>%s</span> <small lang="en" dir="ltr">%s</small></label>' % (wide, cid, control(fld, cid), esc(fld["ar"]), esc(fld["en"]))
    return '<label class="fld%s" for="%s"><span>%s</span><small lang="en" dir="ltr">%s</small>%s</label>' % (wide, cid, esc(fld["ar"]), esc(fld["en"]), control(fld, cid))


def row_html(tid, rows, n, values):
    cells = []
    for col in rows["cols"]:
        fld = dict(col, d=values.get(col["k"], col["d"]))
        label = ' aria-label="%s: %s"' % (esc(col["ar"]), n)
        cells.append("<td>%s</td>" % control(fld, "", label).replace('id="" ', ""))
    return '<tr>%s</tr>' % "".join(cells)


def rows_html(tid, rows):
    head = "".join('<th scope="col">%s<small lang="en" dir="ltr">%s</small></th>' % (esc(c["ar"]), esc(c["en"])) for c in rows["cols"])
    body = "\n".join(row_html(tid, rows, i + 1, v) for i, v in enumerate(rows["defaults"]))
    template = row_html(tid, rows, "{n}", {})
    return ('<div class="rows" data-rows="%s" data-max="%d">\n<div class="scroll"><table class="grid"><thead><tr>%s</tr></thead><tbody>\n%s\n</tbody></table></div>\n'
            '<template>%s</template>\n<p class="btns"><button type="button" class="add">%s</button><button type="button" class="del">احذف آخر سطر</button></p>\n</div>'
            % (rows["key"], rows["max"], head, body, template, esc(rows["add_ar"])))


def compliance_inputs(data):
    qs = "\n".join('<label class="chk" for="compliance-%s"><input type="checkbox" id="compliance-%s" data-q="%s"%s> <span>%s</span> <small lang="en" dir="ltr">%s</small></label>'
                   % (q["id"], q["id"], q["id"], " checked" if q["default"] else "", esc(q["ar"]), esc(q["en"])) for q in data["questions"])
    arts = "\n".join('<label class="chk" for="compliance-art-%d"><input type="checkbox" id="compliance-art-%d" data-art="%d"%s> <span>%d. %s</span></label>'
                     % (a["n"], a["n"], a["n"], " checked" if a["n"] in (1, 6, 7) else "", a["n"], esc(a["ar"])) for a in data["artefacts"])
    revenue = ('<div class="fields"><label class="fld" for="compliance-revenue"><span>التوريدات الخاضعة للضريبة في اثني عشر شهراً (ريال، اختياري)</span>'
               '<small lang="en" dir="ltr">taxable supplies over twelve months (SAR, optional)</small>'
               '<input type="number" id="compliance-revenue" data-k="revenue" inputmode="decimal" step="any" dir="ltr" value="54000"></label></div>')
    return ('<fieldset class="qs"><legend>عن مشروعك</legend>\n%s\n</fieldset>\n%s\n<fieldset class="qs"><legend>ما لديك اليوم من المُخرَجات السبعة</legend>\n%s\n</fieldset>\n'
            '<script type="application/json" id="compliance-data">%s</script>' % (qs, revenue, arts, json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))


def tool_page(t, data):
    stage = STAGE[t["stage"]]
    fields = t["fields"]
    inputs = ""
    if t["id"] == "compliance":
        inputs = compliance_inputs(data)
    else:
        inputs = '<div class="fields">\n%s\n</div>' % "\n".join(field_html(t["id"], fl) for fl in fields)
        if t.get("rows"):
            inputs += "\n" + rows_html(t["id"], t["rows"])
    when = "".join("<li>%s</li>" % esc(w) for w in t["when_ar"])
    nexts = "".join('<li><a href="%s">%s</a>: %s</li>' % (tool_href(n), esc(tool_name(n)), esc(why)) for n, why in t["next"])
    learn = " · ".join('<a href="%s">%s</a>' % (href_from(target, 1), esc(label)) for label, target in t["links"])
    formulas = "".join("<li>%s</li>" % esc(x) for x in t["formulas_ar"])
    assumptions = "".join("<li>%s</li>" % esc(x) for x in t["assumptions_ar"])
    limits = "".join("<li>%s</li>" % esc(x) for x in t["limitations_ar"])
    doc = "../pages/04-entrepreneur-toolkit/venture-tools/%02d-%s.html" % (t["n"], t["id"])
    basis = "".join('<option value="%s"%s>%s</option>' % (v, " selected" if v == t["basis"] else "", label) for v, label in V.BASIS)
    body = '''      <nav class="crumbs" aria-label="موضع الصفحة"><a href="index.html">رحلة المشروع</a> › <a href="index.html#{sid}">المرحلة {sn}: {sar}</a></nav>
      <h1>{title}</h1>
      <p class="lede"><b>{q}</b> {summary}</p>
      <p class="lede" lang="en" dir="ltr"><b>{en}.</b> {summary_en} <a href="{id}.en.html" hreflang="en">English page</a>.</p>
{ready}      <div class="when"><p><b>متى تستخدمها:</b></p><ul>{when}</ul><p><b>الوقت:</b> {time}.</p></div>

      <form class="tool venture" id="tool" data-tool="{id}" data-fn="{fn}" onsubmit="return false">
        <h2>{title}</h2>
        <div class="wsbar" data-basis-default="{basis_default}" hidden>
          <label for="basis">أساس هذه الأرقام <select id="basis">{basis}</select></label>
          <button type="button" class="ws-fill">املأ من ملف المشروع</button>
          <button type="button" class="ws-save">أضف النتيجة إلى ملف المشروع</button>
          <span class="ws-note" role="status" aria-live="polite"></span>
        </div>
        <div class="in">
{inputs}
        </div>
        <div class="out" aria-live="polite"></div>
        <p class="btns"><button type="button" class="copy">انسخ النتيجة</button><button type="button" class="print">اطبع</button></p>
      </form>
{privacy}
      <section aria-labelledby="h-next"><h2 id="h-next">ما بعدها</h2><ul class="next">{nexts}</ul></section>

      <details class="method"><summary>الطريقة والمعادلات</summary><ol>{formulas}</ol></details>
      <details class="method"><summary>الافتراضات</summary><ul>{assumptions}</ul></details>
      <details class="method"><summary>الحدود: ما لا تفعله الأداة</summary><ul>{limits}</ul></details>
      <p class="links">للتعمق: {learn} · <a href="{doc}">التوثيق الكامل للأداة</a></p>

      <section class="tell" aria-labelledby="h-tell">
        <h2 id="h-tell">استخدمت الأداة؟ أخبرنا بما حدث</h2>
        <p>بلاغك علني على GitHub، فلا تكتب فيه أسماء عملاء ولا مبالغ.</p>
        <p class="btns"><a class="btn" href="{repo}/issues/new?template=used-this.yml&amp;resource=venture/{id}.html" rel="noopener">استخدمتها: هذا ما حدث</a><a class="btn line" href="{repo}/issues/new?template=friction-report.md" rel="noopener">أوقفني شيء فيها</a></p>
      </section>
'''.format(sid=stage["id"], sn=stage["n"], sar=esc(stage["ar"]), title=esc(t["ar"]), q=esc(t["q_ar"]), summary=esc(t["summary_ar"]),
           en=esc(t["en"]), summary_en=esc(t["summary_en"]), ready=READY, when=when, time=esc(t["time_ar"]), id=t["id"], fn=t["fn"],
           basis_default=t["basis"], basis=basis, inputs=inputs, privacy=PRIVACY, nexts=nexts, formulas=formulas, assumptions=assumptions,
           limits=limits, learn=learn, doc=doc, repo=REPO)
    alt = ('<link rel="alternate" hreflang="ar" href="%sventure/%s.html">\n<link rel="alternate" hreflang="en" href="%sventure/%s.en.html">\n'
           % (SITE, t["id"], SITE, t["id"]))
    return page(t["id"] + ".html", t["ar"], t["q_ar"] + " " + t["summary_ar"][:120], body, "venture/index.html",
                scripts=("venture-core.js", "workspace.js", "venture.js"), alternates=alt)


# ---- English tool pages (venture/<tool>.en.html) ---------------------------------------------------------
def cap(text):
    return text[:1].upper() + text[1:]


def tool_href_en(tid):
    if tid.startswith("classic:"):
        return "../" + V.CLASSIC[tid]["href"].replace("tools.html", "tools.en.html")
    return tid + ".en.html"


def field_en(tid, fld):
    """A field as the English page shows it: English label, English option labels and English text defaults."""
    e = VE.TOOLS[tid]
    out = dict(fld)
    if fld["kind"] == "sel":
        names = e.get("opts", {}).get(fld["k"]) or (VE.YESNO if [v for v, _l in fld["opts"]] in (["no", "yes"], ["yes", "no"]) else {})
        out["opts"] = [(v, names.get(str(v), label)) for v, label in fld["opts"]]
    if fld["kind"] in ("text", "area") and fld["k"] in e.get("defaults", {}):
        out["d"] = e["defaults"][fld["k"]]
    return out


def field_html_en(tid, fld):
    cid = "%s-%s" % (tid, fld["k"])
    fe = field_en(tid, fld)
    wide = " wide" if fld["kind"] in ("area",) or (fld["kind"] == "text" and len(str(fe["d"] or "")) > 30) else ""
    if fld["kind"] == "check":
        return '<label class="chk%s" for="%s">%s <span>%s</span></label>' % (wide, cid, control(fe, cid), esc(cap(fld["en"])))
    return '<label class="fld%s" for="%s"><span>%s</span>%s</label>' % (wide, cid, esc(cap(fld["en"])), control(fe, cid))


def rows_html_en(tid, rows):
    e = VE.TOOLS[tid]
    cols = [field_en(tid, dict(c, d=c["d"])) for c in rows["cols"]]
    names = e.get("rdefs", [])

    def one(n, values):
        cells = []
        for col in cols:
            fld = dict(col, d=values.get(col["k"], col["d"]))
            cells.append("<td>%s</td>" % control(fld, "", ' aria-label="%s: %s"' % (esc(cap(col["en"])), n)).replace('id="" ', ""))
        return "<tr>%s</tr>" % "".join(cells)

    defaults = []
    for i, v in enumerate(rows["defaults"]):
        v = dict(v)
        for key in ("who", "name"):
            if key in v and i < len(names):
                v[key] = names[i]
        defaults.append(v)
    head = "".join('<th scope="col">%s</th>' % esc(cap(c["en"])) for c in rows["cols"])
    body = "\n".join(one(i + 1, v) for i, v in enumerate(defaults))
    return ('<div class="rows" data-rows="%s" data-max="%d">\n<div class="scroll"><table class="grid"><thead><tr>%s</tr></thead><tbody>\n%s\n</tbody></table></div>\n'
            '<template>%s</template>\n<p class="btns"><button type="button" class="add">%s</button><button type="button" class="del">Remove the last row</button></p>\n</div>'
            % (rows["key"], rows["max"], head, body, one("{n}", {}), esc(e["add"])))


def compliance_inputs_en(data):
    qs = "\n".join('<label class="chk" for="compliance-%s"><input type="checkbox" id="compliance-%s" data-q="%s"%s> <span>%s</span></label>'
                   % (q["id"], q["id"], q["id"], " checked" if q["default"] else "", esc(cap(q["en"]))) for q in data["questions"])
    arts = "\n".join('<label class="chk" for="compliance-art-%d"><input type="checkbox" id="compliance-art-%d" data-art="%d"%s> <span>%d. %s</span></label>'
                     % (a["n"], a["n"], a["n"], " checked" if a["n"] in (1, 6, 7) else "", a["n"], esc(a["en"])) for a in data["artefacts"])
    revenue = ('<div class="fields"><label class="fld" for="compliance-revenue"><span>Taxable supplies over twelve months (SAR, optional)</span>'
               '<input type="number" id="compliance-revenue" data-k="revenue" inputmode="decimal" step="any" dir="ltr" value="54000"></label></div>')
    return ('<fieldset class="qs"><legend>About your venture</legend>\n%s\n</fieldset>\n%s\n<fieldset class="qs"><legend>Which of the seven artefacts you have today</legend>\n%s\n</fieldset>\n'
            '<script type="application/json" id="compliance-data">%s</script>' % (qs, revenue, arts, json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))


READY_EN = ('      <p class="ready"><span class="lvl tested">Technically tested</span> automated tests check its calculations on every change. '
            '<span class="lvl none">Not tried with users</span> no real founder has used it yet. The defaults come from the Academy\'s invented example '
            '(founder Reem, store Miska), not statistics or market averages: use your own numbers. <a href="../pages/ecosystem/governance.html">What the levels mean</a></p>\n')
PRIVACY_EN = ('      <p class="fine privacy">Every calculation runs in your browser and nothing you type is sent. The English pages do not save results; '
              'the <a href="workspace.html" hreflang="ar">venture workspace</a>, which can, is in Arabic.</p>\n')


def tool_page_en(t, data):
    e = VE.TOOLS[t["id"]]
    stage = STAGE[t["stage"]]
    if t["id"] == "compliance":
        inputs = compliance_inputs_en(data)
    else:
        inputs = '<div class="fields">\n%s\n</div>' % "\n".join(field_html_en(t["id"], fl) for fl in t["fields"])
        if t.get("rows"):
            inputs += "\n" + rows_html_en(t["id"], t["rows"])
    li = lambda items: "".join("<li>%s</li>" % esc(x) for x in items)
    nexts = "".join('<li><a href="%s">%s</a>: %s</li>' % (tool_href_en(n), esc(tool_name(n, "en")), esc(why)) for (n, _w), why in zip(t["next"], e["next"]))
    learn = " · ".join('<a href="%s">%s</a>' % (href_from(target, 1).replace("tools.html", "tools.en.html"), esc(label)) for (_l, target), label in zip(t["links"], e["links"]))
    doc = "../pages/04-entrepreneur-toolkit/venture-tools/%02d-%s.html" % (t["n"], t["id"])
    body = '''      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.en.html">Venture Toolkit</a> › <a href="index.en.html#{sid}">Stage {sn}: {sen}</a></nav>
      <h1>{title}</h1>
      <p class="lede"><b>{q}</b> {summary}</p>
{ready}      <div class="when"><p><b>When to use it:</b></p><ul>{when}</ul><p><b>Time:</b> {time}.</p></div>

      <form class="tool venture" id="tool" data-tool="{id}" data-fn="{fn}" onsubmit="return false">
        <h2>{title}</h2>
        <div class="in">
{inputs}
        </div>
        <div class="out" aria-live="polite"></div>
        <p class="btns"><button type="button" class="copy">Copy the result</button><button type="button" class="print">Print</button></p>
      </form>
{privacy}
      <section aria-labelledby="h-out"><h2 id="h-out">What you get</h2><ul>{outputs}</ul></section>
      <section aria-labelledby="h-next"><h2 id="h-next">What next</h2><ul class="next">{nexts}</ul></section>

      <details class="method"><summary>Method and formulas</summary><ol>{formulas}</ol></details>
      <details class="method"><summary>Assumptions</summary><ul>{assumptions}</ul></details>
      <details class="method"><summary>Limits: what the tool does not do</summary><ul>{limits}</ul></details>
      <p class="links">Go deeper: {learn} · <a href="{doc}">Full documentation</a> (Arabic, with an English section)</p>

      <section class="tell" aria-labelledby="h-tell">
        <h2 id="h-tell">Used the tool? Tell us what happened</h2>
        <p>Reports are public on GitHub, so do not include customer names or amounts.</p>
        <p class="btns"><a class="btn" href="{repo}/issues/new?template=used-this.yml&amp;resource=venture/{id}.en.html" rel="noopener">I used it: here is what happened</a><a class="btn line" href="{repo}/issues/new?template=friction-report.md" rel="noopener">Something stopped me</a></p>
      </section>
'''.format(sid=stage["id"], sn=stage["n"], sen=esc(stage["en"]), title=esc(t["en"]), q=esc(e["q"]), summary=esc(t["summary_en"]),
           ready=READY_EN, when=li(e["when"]), time=esc(e["time"]), id=t["id"], fn=t["fn"], inputs=inputs, privacy=PRIVACY_EN,
           outputs=li(e["outputs"]), nexts=nexts, formulas=li(t["formulas_en"]), assumptions=li(e["assumptions"]), limits=li(e["limitations"]),
           learn=learn, doc=doc, repo=REPO)
    alt = ('<link rel="alternate" hreflang="ar" href="%sventure/%s.html">\n<link rel="alternate" hreflang="en" href="%sventure/%s.en.html">\n'
           % (SITE, t["id"], SITE, t["id"]))
    return page(t["id"] + ".en.html", t["en"], e["q"] + " " + t["summary_en"][:120], body, "venture/index.en.html", lang="en",
                scripts=("venture-core.js", "venture.js"), alternates=alt)


# ---- The journey hub --------------------------------------------------------------------------------------
def stage_section(s, lang):
    ar = lang == "ar"
    tools = _journey()[s["id"]]
    cards = []
    for tid in tools:
        if tid.startswith("classic:"):
            name, q, href, tag = V.CLASSIC[tid]["ar" if ar else "en"], ("من أدوات المتصفح الخمس" if ar else "one of the five browser calculators"), href_from(V.CLASSIC[tid]["href"], 1) if ar else tool_href_en(tid), "classic"
        else:
            t = TOOLS[tid]
            name, q, href, tag = (t["ar"] if ar else t["en"]), (t["q_ar"] if ar else VE.TOOLS[tid]["q"]), tid + (".html" if ar else ".en.html"), "new"
        cards.append('<li class="%s" data-tool="%s"><a href="%s"><span class="t">%s</span><span class="d">%s</span><span class="done" hidden>%s</span></a></li>'
                     % (tag, tid, href, esc(name), esc(q), "في ملف المشروع" if ar else "in your workspace"))
    deferred = [d for d in V.DEFERRED if d["stage"] == s["id"]]
    extra = ""
    if deferred:
        items = "".join('<li><b>%s</b>: %s %s</li>' % (esc(d["ar"] if ar else d["en"]), esc(d["why_ar"] if ar else d["why_en"]),
                        ("استخدم: " if ar else "Use: ") + "، ".join('<a href="%s">%s</a>' % (href_from(t, 1) if ar else href_from(t, 1).replace("tools.html", "tools.en.html"), esc(label)) for label, t in d["use"]))
                        for d in deferred)
        extra = '<details class="method"><summary>%s</summary><ul>%s</ul></details>' % ("أدوات لم نبنها هنا، ولماذا" if ar else "Tools not built here, and why", items)
    journey = '<a href="%s">%s</a>' % (href_from("journey/" + s["journey"], 1), "المرحلة المقابلة في رحلة الأسابيع الاثني عشر" if ar else "matching stage of the 12-week journey")
    return ('      <section class="stage" id="%s" aria-labelledby="h-%s">\n        <h2 id="h-%s"><b>%d</b> %s <small>%s</small></h2>\n        <p>%s · %s</p>\n'
            '        <ul class="cards">%s</ul>\n        %s\n      </section>\n'
            % (s["id"], s["id"], s["id"], s["n"], esc(s["ar"] if ar else s["en"]), esc(s["en"] if ar else s["ar"]), esc(s["d_ar"] if ar else s["d_en"]), journey, "".join(cards), extra))


def _journey():
    """Tools per stage in journey order: the same order as JOURNEY in venture-core.js (a test checks the two agree)."""
    return {s["id"]: list(s["tools"]) for s in V.STAGES}


def index_page(lang):
    ar = lang == "ar"
    stages = "".join(stage_section(s, lang) for s in V.STAGES)
    strip = "".join('<a href="#%s"><b>%d</b> %s</a>' % (s["id"], s["n"], esc(s["ar"] if ar else s["en"])) for s in V.STAGES)
    n_new = len(V.TOOLS)
    if ar:
        body = '''      <h1>رحلة المشروع: من المشكلة إلى شركة مستدامة</h1>
      <p class="lede">{n} أدوات جديدة تعمل في متصفحك، مع الحاسبات الخمس القديمة، مرتّبة في ست مراحل: اكتشف، وصمّم، وابنِ، وأطلق، وشغّل، وتوسّع. كل أداة تقول لك ما تستخدمه بعدها، وكل نتيجة تميّز بين ما افترضته وما قسته. لا تسجيل، ولا خادم، ولا يُرسل شيء مما تكتبه.</p>
      <p class="lede" lang="en" dir="ltr">The Venture Toolkit: {n} new browser tools and the five existing calculators, in six stages from discovering a problem to scaling a business. <a href="index.en.html">English overview</a>.</p>
{ready}      <div class="startbox">
        <p><b>لا تعرف من أين تبدأ؟</b> ابدأ بـ<a href="../diagnostic.html">تشخيص الجاهزية</a> ليحدد فجواتك، أو افتح <a href="workspace.html">ملف المشروع</a> لتجمع نتائج الأدوات في مكان واحد وتصدّرها ملفاً.</p>
        <p class="ws-next" hidden></p>
      </div>
      <nav class="stages" aria-label="المراحل الست">{strip}</nav>
{stages}      <section aria-labelledby="h-ws">
        <h2 id="h-ws">ملف المشروع: كيف تُحفظ بياناتك</h2>
        <p>ملف المشروع اختياري. حين تفعّله تُحفظ نتائج الأدوات التي تختارها في متصفحك وحده (<span lang="en" dir="ltr">localStorage</span> أو <span lang="en" dir="ltr">sessionStorage</span>)، ولا تصل إلى أي خادم، ولا يراها أحد غيرك. تستطيع تصديره ملف Markdown أو طباعته PDF أو نسخه احتياطياً بصيغة JSON، وحذفه كله بزر واحد. التفاصيل في <a href="workspace.html">صفحة الملف</a>.</p>
      </section>
      <p class="links">التوثيق: <a href="../pages/04-entrepreneur-toolkit/venture-tools/README.html">دليل أدوات رحلة المشروع</a> · <a href="../tools.html">أدوات المتصفح الخمس</a> · <a href="../pages/journey/README.html">رحلة الأسابيع الاثني عشر</a></p>
'''.format(n=n_new, ready=READY, strip=strip, stages=stages)
        alt = '<link rel="alternate" hreflang="ar" href="%sventure/index.html">\n<link rel="alternate" hreflang="en" href="%sventure/index.en.html">\n' % (SITE, SITE)
        return page("index.html", "رحلة المشروع وأدواته", "أدوات مجانية في المتصفح لمؤسسي مشاريع الذكاء الاصطناعي الوكيلي في السعودية: من اكتشاف المشكلة إلى التوسع، مع ملف مشروع محلي يُصدَّر ملفاً.",
                    body, "venture/index.html", scripts=("venture-core.js", "workspace.js"), alternates=alt)
    body = '''      <h1>The Venture Toolkit: from a real problem to a sustainable business</h1>
      <p class="lede">{n} new browser tools, plus the five existing calculators, organized in six stages: Discover, Design, Build, Launch, Operate, Scale. Each tool recommends what to use next, and every result separates what you assumed from what you measured. No sign-up, no server, nothing you type is sent.</p>
      <p class="ready"><span class="lvl tested">Technically tested</span> automated tests check every calculation. <span class="lvl none">Not tried with users</span> no real founder has used them yet. Defaults come from the Academy's invented example (founder Reem, store Miska), not market data. Every tool has an English page; the venture workspace is in Arabic.</p>
      <div class="startbox"><p><b>Not sure where to start?</b> Take the <a href="../diagnostic.en.html">readiness diagnostic</a>, or open the <a href="workspace.html">venture workspace</a> to collect results in one place and export a dossier.</p><p class="ws-next" hidden></p></div>
      <nav class="stages" aria-label="Six stages">{strip}</nav>
{stages}      <section aria-labelledby="h-ws"><h2 id="h-ws">The venture workspace and your data</h2>
        <p>The workspace is optional. When you turn it on, the results you choose to save stay in this browser only (localStorage or sessionStorage) and never reach a server. Export it as Markdown, print it to PDF, back it up as JSON, or delete it with one button.</p></section>
      <p class="links">Documentation: <a href="../pages/04-entrepreneur-toolkit/venture-tools/README.html">Venture Toolkit guide</a> (Arabic, with an English section per tool) · <a href="../tools.en.html">The five browser tools</a> · <a href="../index.en.html">SAAEA home</a></p>
'''.format(n=n_new, strip=strip, stages=stages)
    alt = '<link rel="alternate" hreflang="ar" href="%sventure/index.html">\n<link rel="alternate" hreflang="en" href="%sventure/index.en.html">\n' % (SITE, SITE)
    return page("index.en.html", "The Venture Toolkit", "Free browser tools for Saudi agentic AI founders, from discovering a problem to scaling, with a private local workspace that exports a dossier.",
                body, "venture/index.en.html", lang="en", scripts=("venture-core.js", "workspace.js"), alternates=alt)


def workspace_page():
    stages = json.dumps([dict(id=s["id"], n=s["n"], ar=s["ar"], en=s["en"]) for s in V.STAGES], ensure_ascii=False)
    tools = json.dumps({tid: dict(ar=tool_name(tid), en=tool_name(tid, "en"), href=tool_href(tid)) for tid in list(TOOLS) + list(V.CLASSIC)}, ensure_ascii=False)
    body = '''      <nav class="crumbs" aria-label="موضع الصفحة"><a href="index.html">رحلة المشروع</a> › ملف المشروع</nav>
      <h1>ملف المشروع</h1>
      <p class="lede">مكان واحد لمشروعك: تعريفه، ونتائج الأدوات التي حفظتها، والافتراضات والأدلة، والمحطات والقرارات. ثم تصدّره ملف Markdown أو تطبعه PDF لتشاركه مع شريك أو مرشد أو مستثمر.</p>
      <p class="lede" lang="en" dir="ltr">Your venture workspace: profile, saved tool results, assumptions versus evidence, milestones and decisions; exported as Markdown, printed to PDF, or backed up as JSON. It stays in this browser.</p>
      <section class="storage" aria-labelledby="h-store">
        <h2 id="h-store">أين تُحفظ بياناتك؟</h2>
        <p>لا يُرسل شيء إلى أي خادم، ولا حاجة إلى تسجيل. اختر:</p>
        <div class="modes" role="radiogroup" aria-labelledby="h-store">
          <label><input type="radio" name="ws-mode" value="off"> <b>لا تحفظ شيئاً</b> (الافتراضي). تعمل الأدوات، ولا يبقى شيء بعد إغلاق الصفحة.</label>
          <label><input type="radio" name="ws-mode" value="session"> <b>حتى أغلق المتصفح</b> (<span lang="en" dir="ltr">sessionStorage</span>): يُمحى الملف حين تغلق التبويب.</label>
          <label><input type="radio" name="ws-mode" value="device"> <b>في هذا المتصفح على هذا الجهاز</b> (<span lang="en" dir="ltr">localStorage</span>): يبقى حتى تحذفه. لا تستخدمه على جهاز مشترك.</label>
        </div>
        <p class="ws-status" role="status" aria-live="polite"></p>
      </section>
      <noscript><p class="bad">ملف المشروع يحتاج JavaScript.</p></noscript>
      <div id="ws-app" hidden>
        <section aria-labelledby="h-prof"><h2 id="h-prof">تعريف المشروع</h2><div class="fields" id="ws-profile"></div></section>
        <section aria-labelledby="h-prog"><h2 id="h-prog">التقدم في الرحلة</h2><div id="ws-progress"></div></section>
        <section aria-labelledby="h-caps"><h2 id="h-caps">نتائج الأدوات المحفوظة</h2><div id="ws-captures"></div></section>
        <section aria-labelledby="h-ass"><h2 id="h-ass">الافتراضات والأدلة</h2>
          <p class="fine">كل جملة يقوم عليها مشروعك: هل هي افتراض، أم تقدير، أم قياس فعلي؟ وما الدليل؟ الأدلة بأنواعها في <a href="../pages/impact/evidence-record.html">سجل أدلة المشروع</a>.</p>
          <div id="ws-assumptions"></div></section>
        <section aria-labelledby="h-log"><h2 id="h-log">المحطات والقرارات</h2><div id="ws-log"></div></section>
        <section aria-labelledby="h-exp"><h2 id="h-exp">التصدير والنسخ الاحتياطي</h2>
          <p class="btns"><button type="button" id="ws-md">نزّل الملف Markdown</button><button type="button" id="ws-print">اطبع أو احفظ PDF</button><button type="button" id="ws-json">نسخة احتياطية JSON</button><label class="btn line file">استعد من نسخة JSON<input type="file" id="ws-import" accept="application/json,.json" hidden></label><button type="button" id="ws-clear" class="danger">احذف الملف كله</button></p>
          <p class="fine">الطباعة تعرض الملف وحده بتنسيق صفحات، فاختر «حفظ بصيغة PDF» في نافذة الطباعة. الاستعادة تستبدل الملف الحالي بعد تأكيدك.</p>
        </section>
      </div>
      <div id="ws-dossier" class="dossier" aria-hidden="true"></div>
      <script type="application/json" id="ws-meta">{{"stages": {stages}, "tools": {tools}}}</script>
'''.format(stages=stages, tools=tools)
    return page("workspace.html", "ملف المشروع", "ملف مشروع محلي في متصفحك: تعريف المشروع ونتائج الأدوات والافتراضات والأدلة والقرارات، يُصدَّر Markdown أو PDF دون أي خادم.",
                body, "venture/index.html", scripts=("venture-core.js", "workspace.js"))


# ---- Documentation ----------------------------------------------------------------------------------------
def tool_doc(t):
    stage = STAGE[t["stage"]]
    inputs = []
    for fl in t["fields"]:
        d = "" if fl["d"] is None else (dict(fl["opts"]).get(str(fl["d"]), fl["d"]) if fl["kind"] == "sel" else fl["d"])
        inputs.append("| %s | %s | %s |" % (fl["ar"], fl["en"], str(d).replace("|", "/")))
    if t.get("rows"):
        for col in t["rows"]["cols"]:
            inputs.append("| %s (لكل سطر) | %s (per row) | |" % (col["ar"], col["en"]))
    if t["id"] == "compliance":
        inputs = ["| %s | %s | %s |" % (q[1], q[2], "نعم" if q[3] else "لا") for q in V.QUESTIONS]
        inputs.append("| التوريدات الخاضعة في اثني عشر شهراً | taxable supplies over twelve months | 54000 |")
        inputs += ["| المُخرَج %d: %s | artefact %d: %s | |" % (n, ar, n, en) for n, ar, en in V.ARTEFACTS]
    links = "\n".join("- [%s](%s)" % (label, md_link(target)) for label, target in t["links"])
    nexts = "\n".join("- [%s](%s): %s" % (tool_name(n), md_link(V.CLASSIC[n]["href"]) if n.startswith("classic:") else "%02d-%s.md" % (TOOLS[n]["n"], n), why) for n, why in t["next"])
    nexts_en = "\n".join("- %s" % tool_name(n, "en") for n, _ in t["next"])
    li = lambda xs: "\n".join("- " + x for x in xs)  # noqa: E731
    return '''# {ar} · {en}

<!-- Generated by tools/build_venture.py from tools/venture_data.py. Edit the data, then run the builder. -->

<div dir="rtl">

**المرحلة {sn}: {sar}** · **الأولوية:** {priority} · **الأداة:** [افتحها في المتصفح](../../venture/{id}.html) · **الحالة:** مختبَرة تقنياً، لم تُجرَّب مع مستخدمين

## السؤال
{q}

## ما تفعله
{summary}

## متى تستخدمها، ولماذا
{when}

الوقت التقريبي: {time}.

## المدخلات

| المدخل | Input | القيمة الافتراضية |
|---|---|---|
{inputs}

القيم الافتراضية من مثال «ريم» و«مِسكة» المختلق للتعليم، لا إحصاءات ولا متوسطات سوق.

## المعادلات
{formulas}

## الافتراضات
{assumptions}

## الحدود
{limits}

## المخرجات
{outputs}

كل نتيجة تُحفظ في [ملف المشروع](../../venture/workspace.html) تحمل أساسها: افتراض، أو تقدير، أو قياس فعلي.

## مثال سعودي
{example}

## الخطوة التالية
{nexts}

## للتعمق في الأكاديمية
{links}

</div>

## English

**Stage {sn}: {sen}.** {summary_en}

**Formulas.**
{formulas_en}

**Example.** {example_en}

**Next.**
{nexts_en}

Educational tool. It computes only what you type, sends nothing, and is not legal, financial or regulatory advice.
'''.format(ar=t["ar"], en=t["en"], sn=stage["n"], sar=stage["ar"], sen=stage["en"], priority=t["priority"], id=t["id"], q=t["q_ar"], summary=t["summary_ar"],
           when=li(t["when_ar"]), time=t["time_ar"], inputs="\n".join(inputs), formulas=li(t["formulas_ar"]), assumptions=li(t["assumptions_ar"]),
           limits=li(t["limitations_ar"]), outputs=li(t["outputs_ar"]), example=t["example_ar"], nexts=nexts, links=links,
           summary_en=t["summary_en"], formulas_en=li(t["formulas_en"]), example_en=t["example_en"], nexts_en=nexts_en)


def docs_readme():
    order = _journey()
    rows = []
    for s in V.STAGES:
        for tid in order[s["id"]]:
            if tid.startswith("classic:"):
                c = V.CLASSIC[tid]
                rows.append("| %d %s | [%s](%s) | قائمة: من أدوات المتصفح الخمس | %s |" % (s["n"], s["ar"], c["ar"], md_link(c["href"]), c["en"]))
            else:
                t = TOOLS[tid]
                rows.append("| %d %s | [%s](%02d-%s.md) | %s · [في المتصفح](../../venture/%s.html) | %s |" % (s["n"], s["ar"], t["ar"], t["n"], t["id"], t["priority"], t["id"], t["en"]))
    deferred = "\n".join("| %d | %s | %s | %s |" % (d["n"], d["ar"], d["why_ar"], "، ".join("[%s](%s)" % (label, md_link(target)) for label, target in d["use"])) for d in V.DEFERRED)
    mapping = "\n".join("| %d %s · %s | %s | [%s](../../journey/%s) |" % (s["n"], s["ar"], s["en"], s["d_ar"], s["journey"], s["journey"]) for s in V.STAGES)
    return '''# أدوات رحلة المشروع · Venture Toolkit

<!-- Generated by tools/build_venture.py from tools/venture_data.py. Edit the data, then run the builder. -->

<div dir="rtl">

أدوات تعمل في المتصفح تنقل المؤسس من مشكلة حقيقية في السوق إلى مشروع وكيلي مستدام: يكتشف، ويصمّم، ويبني، ويطلق، ويشغّل، ويتوسّع. {n} أدوات جديدة، والحاسبات الخمس القديمة في [أدوات المتصفح](../../tools.html) في مواضعها من الرحلة دون إعادة بناء. [افتح الرحلة](../../venture/index.html) · [ملف المشروع](../../venture/workspace.html)

**الحالة:** مختبَرة تقنياً (`tests/test_venture_tools.py`)، لم تُجرَّب مع مستخدمين. ليست استشارة قانونية أو مالية أو تنظيمية، ولا شهادة امتثال.

## الأدوات بالمراحل

| المرحلة | الأداة | الأولوية · الرابط | English |
|---|---|---|---|
{rows}

## المراحل الست ورحلة الأسابيع الاثني عشر

الرحلة ذات المراحل الأربع (اعثر، ابنِ، بِع، شغّل) تبقى كما هي. المراحل الست تقسيم أدق لها من أجل الأدوات:

| مرحلة الأدوات | ما تنجزه فيها | المرحلة المقابلة |
|---|---|---|
{mapping}

## ملف المشروع

اختياري، وفي متصفحك وحده. ثلاثة أوضاع: لا حفظ (الافتراضي)، أو حتى إغلاق المتصفح (`sessionStorage`)، أو في هذا المتصفح (`localStorage`). يحفظ تعريف المشروع، ونتيجة كل أداة تختار حفظها مع أساسها (افتراض، أو تقدير، أو قياس فعلي)، وسجل الافتراضات والأدلة، والمحطات والقرارات. يملأ الأدوات المرتبطة بقيم سابقة حين تطلب ذلك (مثلاً تكلفة المهمة المنجزة في مصمم التسعير)، ويقترح الأداة التالية في الرحلة. يُصدَّر Markdown، ويُطبع PDF من المتصفح، ويُنسخ احتياطياً JSON، ويُحذف بزر واحد. لا تسجيل، ولا خادم، ولا إرسال لأي معلومة. نصّه البرمجي في `assets/site/workspace.js`، والاختبارات تمنع فيه أي طلب شبكي.

## أدوات لم نبنها، ولماذا

| # | الأداة المقترحة | لماذا لم تُبنَ | استخدم بدلاً منها |
|---|---|---|---|
{deferred}

## كيف تضيف أداة أو تعدّلها

1. الحساب في `assets/site/venture-core.js` دالةً نقية، والنموذج والتوثيق في `tools/venture_data.py`، وعرض النتيجة في `assets/site/venture.js`.
2. شغّل `python3 tools/build_venture.py` ثم `python3 tools/build_pages.py`.
3. أضف حالات محسوبة يدوياً وحالات حدّية في `tests/test_venture_tools.py`، ثم `make check`.
4. لا رقم سوقي ولا متطلب نظامي بلا مصدر في `SOURCES.md`؛ أداة الامتثال لا تقبل وثيقة ليست في السجل التنظيمي.

</div>

## English

Browser tools that take a founder from a real market problem to a sustainable agentic venture, in six stages (Discover, Design, Build, Launch, Operate, Scale): {n} new tools, with the five existing calculators placed in the journey rather than rebuilt. Each tool page documents its inputs, formulas, assumptions, limits, a Saudi example and the next step; each tool's documentation page here has an English section. The optional venture workspace keeps a profile, saved results with their basis (assumption, estimate or measured), assumptions and evidence, milestones and decisions in the browser only, and exports Markdown, print-to-PDF and JSON. Three proposed P2 tools were not built because existing Academy assets already cover them (table above). Technically tested; not yet tried with users. Not legal, financial or regulatory advice.
'''.format(n=len(V.TOOLS), rows="\n".join(rows), mapping=mapping, deferred=deferred)


# ---- Main -------------------------------------------------------------------------------------------------
def targets():
    data, problems = compliance_data()
    if problems:
        raise SystemExit("compliance data:\n  " + "\n  ".join(problems))
    out = {OUT / "compliance.json": json.dumps(data, ensure_ascii=False, indent=1) + "\n",
           OUT / "index.html": index_page("ar"), OUT / "index.en.html": index_page("en"), OUT / "workspace.html": workspace_page(),
           DOCS / "README.md": docs_readme()}
    for t in V.TOOLS:
        out[OUT / (t["id"] + ".html")] = tool_page(t, data)
        out[OUT / (t["id"] + ".en.html")] = tool_page_en(t, data)
        out[DOCS / ("%02d-%s.md" % (t["n"], t["id"]))] = tool_doc(t)
    return out


def main(argv):
    check = "--check" in argv
    files = targets()
    stale = [p for p, text in files.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    orphans = [p for folder in (OUT, DOCS) if folder.exists() for p in folder.iterdir() if p.is_file() and p not in files]
    if check:
        for p in stale:
            print("stale or missing:", p.relative_to(ROOT))
        for p in orphans:
            print("orphaned:", p.relative_to(ROOT))
        if stale or orphans:
            print("run: python3 tools/build_venture.py")
            return 1
        print("venture toolkit: %d files up to date" % len(files))
        return 0
    for p, text in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    for p in orphans:
        p.unlink()
    print("wrote %d files" % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
