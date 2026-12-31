#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build the Founder Resource Hub from hub/resources.json and hub/journeys.json.

    python3 tools/build_hub.py            validate, then write hub.html, hub.en.html and hub/catalogue.md
    python3 tools/build_hub.py --check    validate and fail if an output is out of date (CI)
    python3 tools/build_hub.py --due      list records past, or in the last 30 days of, their re-verification window

Standard library only. The pages work without JavaScript; assets/site/hub.js adds search, filters and the
freshness label, which it works out in the browser so the page does not go stale between builds.
"""
import datetime
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import site_chrome as chrome  # noqa: E402
import site_nav  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HUB = ROOT / "hub"
SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
FUNDING = ROOT / "02-saudi-market-knowledge-framework" / "06-funding-investment" / "funding-directory.json"
MODEL = ROOT / "diagnostic" / "model.json"
PER_GAP = 3  # external resources shown per gap in the diagnostic report

CATEGORIES = [
    ("establish", "التأسيس والتسجيل والتراخيص", "Establishment, registration and licensing"),
    ("market", "ذكاء السوق والبيانات والفرص", "Market intelligence, data and opportunities"),
    ("validate", "اكتشاف العملاء والتحقق والمنتج الأولي", "Customer discovery, validation and MVP"),
    ("funding", "التمويل والمنح والضمانات", "Funding, grants and guarantees"),
    ("support", "المسرّعات والحاضنات والإرشاد", "Accelerators, incubators and mentorship"),
    ("operations", "التشغيل: الضريبة والموظفون والمشتريات والتصدير", "Operations: tax, people, procurement and export"),
    ("ai", "الذكاء الاصطناعي والوكلاء والبنية السحابية", "AI, agents and cloud"),
    ("legal", "الملكية الفكرية والعقود والأمن والبيانات", "IP, contracts, security and data"),
    ("talent", "المواهب والتدريب", "Talent and training"),
]
STAGES = [("idea", "فكرة", "Idea"), ("mvp", "منتج أولي", "MVP"), ("launched", "أطلقت ولدي عملاء", "Launched"),
          ("growth", "نمو وتوسع", "Growth"), ("sme", "منشأة قائمة", "Operating SME")]
AUDIENCES = [("founder", "رائد أعمال", "Founder"), ("sme", "صاحب منشأة", "SME owner"), ("developer", "مطوّر", "Developer"),
             ("freelancer", "مستقل", "Freelancer"), ("student", "طالب", "Student"), ("researcher", "باحث", "Researcher"),
             ("investor", "مستثمر", "Investor")]
COSTS = [("free", "مجاني", "Free"), ("fees", "برسوم", "Fees"), ("loan", "قرض", "Loan"), ("grant", "منحة أو دعم", "Grant or subsidy"),
         ("equity", "مقابل حصة", "For equity"), ("refund", "استرداد", "Refund"), ("varies", "يختلف", "Varies"), ("unknown", "غير مذكور", "Not stated")]
SOURCE_TYPES = {"government": ("جهة حكومية", "Government"), "semi-government": ("جهة شبه حكومية", "Semi-government"),
                "nonprofit": ("جهة غير ربحية", "Non-profit"), "university": ("جامعة", "University"), "company": ("شركة", "Company"),
                "international": ("منظمة دولية", "International organization")}
STATUSES = {"verified": ("موثّق", "Verified"), "partial": ("موثّق جزئياً", "Partly verified"), "needs-recheck": ("يحتاج إعادة تحقق", "Needs recheck")}
METHODS = {"browser": ("فُتحت الصفحة في متصفح", "Page opened in a browser"), "fetch": ("قُرئت الصفحة آلياً", "Page read by automated fetch"),
           "directory": ("من دليل التمويل الموثّق", "From the verified funding directory")}
GEO = {"sa": ("سعودي", "Saudi"), "global": ("دولي", "International")}
CRITERIA = [("credibility", "موثوقية الجهة", "Provider credibility"), ("usefulness", "النفع العملي المباشر", "Direct practical usefulness"),
            ("relevance", "الصلة بالمؤسس السعودي", "Relevance to Saudi founders"), ("accessibility", "سهولة الوصول والتكلفة", "Accessibility and affordability"),
            ("freshness", "حداثة المعلومة", "Information freshness"), ("ease", "سهولة التقديم أو الاستخدام", "Ease of application or use"),
            ("impact", "الأثر المحتمل على المشروع", "Potential business impact")]
REQUIRED = ["id", "category", "subcategory", "name_ar", "name_en", "provider_ar", "provider_en", "url", "desc_ar", "desc_en",
            "problem_ar", "problem_en", "use_ar", "use_en", "stages", "audience", "sectors", "eligibility_ar", "eligibility_en",
            "cost", "cost_ar", "cost_en", "language", "prerequisites_ar", "prerequisites_en", "source_type", "geography",
            "verification", "applications", "related", "score"]
TIER_A, TIER_B = 19, 15
# Re-verification windows in days (hub/maintenance.md): the thirty records most relevant to founders every quarter, the
# rest once a year. A record is "due" in the last DUE_DAYS of its window and "stale" after it.
QUARTERLY, WINDOW_Q, WINDOW_Y, DUE_DAYS = 30, 90, 365, 30


def tier(rec):
    total = sum(rec["score"].values())
    return "A" if total >= TIER_A else "B" if total >= TIER_B else "C"


def quarterly(res):
    """The IDs re-verified every quarter: the thirty highest priority scores. Ties go to funding and founder support
    (their terms and dates change most), then to government sources, then to the lower ID."""
    ranked = sorted(res["resources"], key=lambda r: (-sum(r["score"].values()), r["category"] not in ("funding", "support"),
                                                     r["source_type"] != "government", r["id"]))
    return {r["id"] for r in ranked[:QUARTERLY]}


def model():
    return json.loads(MODEL.read_text(encoding="utf-8"))


def applies(rec, stage):
    """Whether a hub record applies at a diagnostic stage. The diagnostic's stages are a subset of the hub's,
    and the hub's 'growth' stage also serves founders who are launched or run an operating business."""
    return stage in rec["stages"] or (stage in ("launched", "sme") and "growth" in rec["stages"])


OFFICIAL = ("government", "semi-government")


def for_gap(res, question, stage=None):
    """The external resources the diagnostic offers for one question, best first. Never a record that needs
    rechecking; for the Saudi questions that carry a regulatory basis, only government sources."""
    out = []
    for r in res["resources"]:
        if question["id"] not in r.get("gaps", []) or r["verification"]["status"] == "needs-recheck":
            continue
        if question.get("basis") in ("verified", "official", "professional") and r["source_type"] not in OFFICIAL:
            continue
        if stage and not applies(r, stage):
            continue
        out.append(r)
    return sorted(out, key=lambda r: (tier(r), -sum(r["score"].values()), r["id"]))


def diagnostic_index(res):
    """What the diagnostic page embeds: per question and stage, the first PER_GAP record IDs, and a short card for each."""
    m = model()
    by_q = {q["id"]: {s["id"]: [r["id"] for r in for_gap(res, q, s["id"])[:PER_GAP]] for s in m["stages"]} for q in m["questions"]}
    used = sorted({i for st in by_q.values() for ids in st.values() for i in ids})
    rec = {r["id"]: r for r in res["resources"]}
    cards = {i: {"ar": rec[i]["name_ar"], "en": rec[i]["name_en"], "p_ar": rec[i]["provider_ar"], "p_en": rec[i]["provider_en"],
                 "url": rec[i]["url"], "url_ar": rec[i].get("url_ar", rec[i]["url"]), "date": rec[i]["verification"]["date"], "tier": tier(rec[i])} for i in used}
    return {"about": "Generated by tools/build_hub.py from hub/resources.json: the hub records offered for each diagnostic question and stage.",
            "perGap": PER_GAP, "byQuestion": by_q, "records": cards}


def load():
    res = json.loads((HUB / "resources.json").read_text(encoding="utf-8"))
    jour = json.loads((HUB / "journeys.json").read_text(encoding="utf-8"))
    return res, jour


def titles():
    """SAAEA resource titles by path, from the resource catalogue; a Markdown file's first heading otherwise."""
    cat = json.loads((ROOT / "catalog" / "catalog.json").read_text(encoding="utf-8"))
    out = {it["p"]: (it["t_ar"], it["t_en"]) for it in cat["items"]}
    out.update({"tools.html#opportunity": ("مقيّم الفرص في المتصفح", "Opportunity scorer (browser)"), "tools.html#cost": ("حاسبة تكلفة المهمة المنجزة", "Cost per resolved task calculator"),
                "tools.html#return": ("حاسبة العائد عند العميل", "Customer return calculator"), "tools.html#funnel": ("حاسبة قمع العملاء", "Funnel calculator"),
                "tools.html#dilution": ("حاسبة تخفيف الملكية", "Dilution calculator"), "diagnostic.html": ("تشخيص الجاهزية", "Readiness diagnostic")})
    return out


TITLES = None


def title(path, lang):
    global TITLES
    TITLES = TITLES or titles()
    if path in TITLES:
        return TITLES[path][0 if lang == "ar" else 1]
    f = ROOT / path.split("#")[0]
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            head = line[2:].strip()
            parts = [x.strip() for x in head.split("·")]
            return parts[0] if lang == "ar" or len(parts) == 1 else parts[-1]
    return path


def english(href, lang):
    """On the English page, the browser tools open in English (tools.en.html)."""
    return href.replace("tools.html", "tools.en.html", 1) if lang == "en" and href.startswith("tools.html") else href


def target(path):
    """The site address of a SAAEA resource: Markdown files open as their static page."""
    base, _, anchor = path.partition("#")
    if base.endswith(".md"):
        base = "pages/" + base[:-3] + ".html"
    return base + ("#" + anchor if anchor else "")


def validate(res, jour):
    problems, seen, urls = [], set(), {}
    cats, stages = {c[0] for c in CATEGORIES}, {s[0] for s in STAGES}
    auds, costs = {a[0] for a in AUDIENCES}, {c[0] for c in COSTS}
    funding = {e["name"]: e for e in json.loads(FUNDING.read_text(encoding="utf-8"))["entries"]}
    for rec in res["resources"]:
        rid = rec.get("id", "?")
        for key in REQUIRED:
            if key not in rec or rec[key] in ("", None, []):
                problems.append("%s: missing %s" % (rid, key))
        if not isinstance(rec.get("gaps"), list):
            problems.append("%s: gaps must be a list of diagnostic question IDs (it may be empty)" % rid)
        if not re.fullmatch(r"SFH-\d{3}", rid):
            problems.append("%s: id must look like SFH-001" % rid)
        if rid in seen:
            problems.append("%s: duplicate id" % rid)
        seen.add(rid)
        if not str(rec.get("url", "")).startswith("https://"):
            problems.append("%s: url must be https" % rid)
        if "url_ar" in rec and (not str(rec["url_ar"]).startswith("https://") or "ar" not in rec.get("language", [])):
            problems.append("%s: url_ar must be https, and language must then include ar" % rid)
        key = (rec.get("url"), rec.get("name_en"))
        if key in urls:
            problems.append("%s: same resource as %s" % (rid, urls[key]))
        urls[key] = rid
        if rec.get("category") not in cats:
            problems.append("%s: unknown category %s" % (rid, rec.get("category")))
        problems += ["%s: unknown stage %s" % (rid, s) for s in rec.get("stages", []) if s not in stages]
        problems += ["%s: unknown audience %s" % (rid, a) for a in rec.get("audience", []) if a not in auds]
        if rec.get("cost") not in costs:
            problems.append("%s: unknown cost type %s" % (rid, rec.get("cost")))
        if rec.get("source_type") not in SOURCE_TYPES:
            problems.append("%s: unknown source type" % rid)
        if rec.get("geography") not in GEO:
            problems.append("%s: unknown geography" % rid)
        v = rec.get("verification", {})
        if v.get("status") not in STATUSES or v.get("method") not in METHODS:
            problems.append("%s: verification needs a known status and method" % rid)
        try:
            datetime.date.fromisoformat(v.get("date", ""))
        except ValueError:
            problems.append("%s: verification date must be YYYY-MM-DD" % rid)
        # Never imply that a programme is taking applications unless someone has seen it say so.
        if rec.get("applications") not in ("not-stated", "closed") and not str(rec.get("applications", "")).startswith("open-verified:"):
            problems.append("%s: applications must be not-stated, closed or open-verified:YYYY-MM-DD" % rid)
        for text in (rec.get("desc_ar", ""), rec.get("use_ar", "")):
            if re.search(r"التقديم مفتوح|باب التقديم مفتوح", text) and not re.search(r"لا (تقول|تذكر)", text):
                problems.append("%s: says applications are open; use the applications field instead" % rid)
        sc = rec.get("score", {})
        if sorted(sc) != sorted(c[0] for c in CRITERIA) or not all(v in (1, 2, 3) for v in sc.values()):
            problems.append("%s: score needs the seven criteria, each 1 to 3" % rid)
        for p in rec.get("related", []):
            if not (ROOT / p.split("#")[0]).exists():
                problems.append("%s: related resource not found: %s" % (rid, p))
        fd = rec.get("funding_directory")
        if fd:
            if fd not in funding:
                problems.append("%s: not in the funding directory: %s" % (rid, fd))
            else:
                if urllib.parse.urlsplit(funding[fd]["official_url"]).netloc.removeprefix("www.") != urllib.parse.urlsplit(rec["url"]).netloc.removeprefix("www."):
                    problems.append("%s: url is on a different site from the funding directory's" % rid)
                if v.get("method") == "directory" and v.get("date") != funding[fd]["last_checked"]:
                    problems.append("%s: carried date must equal the funding directory's last_checked (%s)" % (rid, funding[fd]["last_checked"]))
    m = model()
    qids, dims = {q["id"] for q in m["questions"]}, {d["id"] for d in m["dimensions"]}
    for rec in res["resources"]:
        problems += ["%s: unknown diagnostic question %s" % (rec["id"], g) for g in rec.get("gaps", []) if g not in qids]
    gaps_page = (HUB / "gaps.md").read_text(encoding="utf-8")
    for q in m["questions"]:
        if q["critical"] and not for_gap(res, q) and q["id"] not in gaps_page:
            problems.append("critical diagnostic question %s has no verified external resource and is not listed in hub/gaps.md" % q["id"])
    ids = {r["id"] for r in res["resources"]}
    for j in jour["journeys"]:
        problems += ["journey %s: unknown diagnostic dimension %s" % (j["id"], d) for d in j.get("dims", []) if d not in dims]
        if not j.get("dims"):
            problems.append("journey %s: name the diagnostic dimensions it serves" % j["id"])
        for s in j["steps"]:
            if s["res"] not in ids:
                problems.append("journey %s: unknown resource %s" % (j["id"], s["res"]))
        for s in j["saaea"]:
            if not (ROOT / s["p"].split("#")[0]).exists():
                problems.append("journey %s: SAAEA resource not found: %s" % (j["id"], s["p"]))
    return problems


UI = {
    "ar": {"title": "مركز موارد المؤسس السعودي", "desc": "موارد خارجية موثّقة يستطيع المؤسس في المملكة أن يتصرف بها: التأسيس، والتمويل، والأنظمة، والعملاء، والذكاء الاصطناعي. لكل مورد مصدره وتاريخ التحقق منه.",
           "lede": "موارد من خارج المرجع اخترناها لأنها تمكّنك من خطوة ملموسة. لكل مورد: ما يحله، وكيف تستعمله، وأهليته وتكلفته كما في صفحة الجهة، ومتى تحققنا منه. ابدأ من حاجتك في «رحلات المؤسس»، أو صفِّ الفهرس.",
           "rule": "لا نقول إن برنامجاً يستقبل طلبات إلا إن رأينا ذلك في صفحته بتاريخ مذكور. تحقق من الأهلية والموعد في صفحة الجهة يوم التقديم.",
           "journeys_h": "رحلات المؤسس: ابدأ من حاجتك", "with_saaea": "واستعمل معها من المرجع:",
           "catalog_h": "الفهرس", "search": "ابحث", "search_ph": "اسم، جهة، أو كلمة", "all": "الكل",
           "f_cat": "الفئة", "f_stage": "المرحلة", "f_aud": "من أنت", "f_cost": "التكلفة", "f_geo": "النطاق", "f_fresh": "حداثة التحقق", "f_tier": "الأولوية",
           "fresh": "ضمن مدة المراجعة", "due": "حان موعد مراجعته", "stale": "متقادم: تجاوز مدة المراجعة", "cycle": "دورة المراجعة", "cycle_q": "كل ثلاثة أشهر", "cycle_y": "كل سنة", "tier_a": "المختصر الأعلى قيمة", "tier_all": "كل الموارد",
           "count": "مورد", "none": "لا مورد يطابق هذه التصفية.", "reset": "مسح التصفية",
           "problem": "يحل", "use": "كيف تستعمله", "elig": "الأهلية كما وردت", "cost": "التكلفة", "prereq": "تحتاج قبله",
           "lang": "لغات صفحات الجهة التي قرأناها", "stages": "المرحلة", "provider": "الجهة", "checked": "آخر تحقق", "how": "طريقة التحقق", "note": "ملاحظة التحقق",
           "apps": "التقديم", "apps_ns": "لا نقول إن التقديم مفتوح: لم نرَ ذلك في الصفحة.", "related": "من المرجع", "open": "افتح صفحة الجهة",
           "score": "تقييم الأولوية", "of": "من", "shortlist": "مختصر", "more": "التفاصيل والتقييم", "in_fd": "مدرج في دليل التمويل الموثّق",
           "about_h": "كيف اخترنا وكيف نحافظ على الحداثة", "about": "سبعة معايير، لكل منها من 1 إلى 3، والمجموع من 21: 19 فأكثر في المختصر. قائمة ما بحثنا فيه وما استبعدناه، وتقرير التحقق، وسياسة التحديث، والثغرات المعروفة:",
           "docs": [("hub/README.md", "المنهجية ومعايير التقييم"), ("hub/research-inventory.md", "قائمة البحث وما استُبعد"), ("hub/qa-report.md", "تقرير التحقق"), ("hub/maintenance.md", "سياسة التحديث"), ("hub/gaps.md", "الثغرات"), ("hub/catalogue.md", "الفهرس كاملاً في صفحة"), ("hub/coverage.md", "تغطية فجوات التشخيص")],
           "report": "رابط معطّل أو معلومة تغيّرت؟", "report_link": "أبلغنا",
           "footer": "المحتوى برخصة CC BY 4.0، والبرامج برخصة Apache-2.0. مبادرة شخصية مستقلة، لا تمثل أي جهة ولا تحمل اعتمادها. ذكر مورد هنا ليس توصية ولا ضماناً لأهليتك.",
           "skip": "انتقل إلى المحتوى", "home": "الرئيسية", "guides": "أدلة الأسئلة", "diag": "تشخيص الجاهزية", "venture": "رحلة المشروع", "venture_href": "venture/index.html", "tools": "أدوات المتصفح", "explore": "موارد المرجع",
           "other_label": "English", "other": "en",
           "gaps_label": "يسدّ فجوات التشخيص", "for_you": "موارد لفجواتك في التشخيص", "for_you_d": "مرتبة بأولوية تقريرك. هذه الفجوات:",
           "for_you_clear": "اعرض كل الموارد", "dims_label": "يخدم أبعاد التشخيص", "diag_cta": "لم تشخّص مشروعك بعد؟ ابدأ بالتشخيص لتعرف فجواتك، ثم ارجع إلى هنا من تقريرك.",
           "diag_link": "شخّص جاهزية مشروعك"},
    "en": {"title": "Saudi Founder Resource Hub", "desc": "Verified external resources a founder in Saudi Arabia can act on: establishment, funding, regulation, customers and AI. Each with its source and the date it was checked.",
           "lede": "Resources outside this reference, chosen because each lets you take a concrete step. For each: the problem it solves, how to use it, eligibility and cost as the provider states them, and when we checked. Start from your need in the founder journeys, or filter the catalogue.",
           "rule": "We never say a programme is taking applications unless we saw it say so, on a stated date. Confirm eligibility and dates on the provider's page on the day you apply.",
           "journeys_h": "Founder journeys: start from your need", "with_saaea": "Use with these SAAEA resources:",
           "catalog_h": "Catalogue", "search": "Search", "search_ph": "Name, provider or keyword", "all": "All",
           "f_cat": "Category", "f_stage": "Stage", "f_aud": "You are", "f_cost": "Cost", "f_geo": "Scope", "f_fresh": "Checked", "f_tier": "Priority",
           "fresh": "Within its review window", "due": "Due for review", "stale": "Stale: past its review window", "cycle": "Review cycle", "cycle_q": "Every quarter", "cycle_y": "Every year", "tier_a": "Highest-value shortlist", "tier_all": "All resources",
           "count": "resources", "none": "No resource matches these filters.", "reset": "Clear filters",
           "problem": "Solves", "use": "How to use it", "elig": "Eligibility as stated", "cost": "Cost", "prereq": "You need first",
           "lang": "Languages of the provider pages we read", "stages": "Stage", "provider": "Provider", "checked": "Last checked", "how": "How checked", "note": "Verification note",
           "apps": "Applications", "apps_ns": "We do not say applications are open: we did not see it on the page.", "related": "From SAAEA", "open": "Open the provider's page",
           "score": "Priority score", "of": "of", "shortlist": "Shortlist", "more": "Details and score", "in_fd": "Listed in the verified funding directory",
           "about_h": "How we chose, and how we keep it fresh", "about": "Seven criteria, 1 to 3 each, out of 21: 19 or more makes the shortlist. What we researched and left out, the verification report, the update policy and the known gaps:",
           "docs": [("hub/README.md", "Method and scoring"), ("hub/research-inventory.md", "Research inventory and exclusions"), ("hub/qa-report.md", "Verification report"), ("hub/maintenance.md", "Update policy"), ("hub/gaps.md", "Gaps"), ("hub/catalogue.md", "The full catalogue on one page"), ("hub/coverage.md", "Coverage of the diagnostic's gaps")],
           "report": "Broken link or changed facts?", "report_link": "Tell us",
           "footer": "Content CC BY 4.0, code Apache-2.0. An independent personal initiative that represents, and is endorsed by, no organization. A listing is neither a recommendation nor a promise that you qualify.",
           "skip": "Skip to content", "home": "Home", "guides": "Question guides", "diag": "Readiness diagnostic", "venture": "Venture journey", "venture_href": "venture/index.en.html", "tools": "Browser tools", "explore": "SAAEA resources",
           "other_label": "العربية", "other": "ar",
           "gaps_label": "Closes diagnostic gaps", "for_you": "Resources for your diagnostic gaps", "for_you_d": "Ordered by your report's priority. These gaps:",
           "for_you_clear": "Show all resources", "dims_label": "Serves diagnostic dimensions", "diag_cta": "Not diagnosed yet? Start with the diagnostic to find your gaps, then come back here from your report.",
           "diag_link": "Diagnose your readiness"},
}
LANGS = {"ar": {"ar": "العربية", "en": "الإنجليزية"}, "en": {"ar": "Arabic", "en": "English"}}
ISSUE = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=resource-update.md&title="


def e(text):
    return html.escape(str(text), quote=True)


def label(table, key, lang):
    for row in table:
        if row[0] == key:
            return row[1] if lang == "ar" else row[2]
    return key


QTITLE = {q["id"]: (q["ar"], q["en"]) for q in json.loads(MODEL.read_text(encoding="utf-8"))["questions"]}
DIMS = {d["id"]: (d["ar"], d["en"]) for d in json.loads(MODEL.read_text(encoding="utf-8"))["dimensions"]}


def page_url(rec, lang):
    """The provider's page in the reader's language: the Arabic page on the Arabic hub when one was verified."""
    return rec.get("url_ar", rec["url"]) if lang == "ar" else rec["url"]


def card(rec, lang, ui, often=False):
    L = lang
    name, other = (rec["name_ar"], rec["name_en"]) if L == "ar" else (rec["name_en"], rec["name_ar"])
    v = rec["verification"]
    total, t = sum(rec["score"].values()), tier(rec)
    text = " ".join([rec["name_ar"], rec["name_en"], rec["provider_ar"], rec["provider_en"], rec["subcategory"], rec["desc_" + L], rec["problem_" + L]]).lower()
    attrs = 'id="%s" class="res tier-%s" data-cat="%s" data-stages="%s" data-aud="%s" data-cost="%s" data-geo="%s" data-date="%s" data-window="%d" data-tier="%s" data-gaps="%s" data-text="%s"' % (
        e(rec["id"]), t, e(rec["category"]), e(" ".join(rec["stages"])), e(" ".join(rec["audience"])), e(rec["cost"]), e(rec["geography"]),
        e(v["date"]), WINDOW_Q if often else WINDOW_Y, t, e(" ".join(rec.get("gaps", []))), e(text))
    chips = ['<span class="chip cat">%s</span>' % e(label(CATEGORIES, rec["category"], L)),
             '<span class="chip">%s</span>' % e(GEO[rec["geography"]][0 if L == "ar" else 1]),
             '<span class="chip">%s</span>' % e(label(COSTS, rec["cost"], L))]
    if t == "A":
        chips.insert(0, '<span class="chip star">%s</span>' % e(ui["shortlist"]))
    status = STATUSES[v["status"]][0 if L == "ar" else 1]
    related = "".join('<li><a href="%s">%s</a></li>' % (e(english(target(p), L)), e(title(p, L))) for p in rec["related"])
    rows = [(ui["provider"], rec["provider_" + L]), (ui["stages"], " · ".join(label(STAGES, s, L) for s in rec["stages"])),
            (ui["elig"], rec["eligibility_" + L]), (ui["cost"], rec["cost_" + L]), (ui["prereq"], rec["prerequisites_" + L]),
            (ui["lang"], "، ".join(LANGS[L][x] for x in rec["language"]) if L == "ar" else ", ".join(LANGS[L][x] for x in rec["language"])),
            (ui["apps"], ui["apps_ns"] if rec["applications"] == "not-stated" else rec["applications"]),
            (ui["how"], METHODS[v["method"]][0 if L == "ar" else 1] + (" · " + ui["in_fd"] if rec.get("funding_directory") else "")),
            (ui["cycle"], ui["cycle_q"] if often else ui["cycle_y"])]
    if rec.get("gaps"):
        rows.insert(0, (ui["gaps_label"], " · ".join("%s %s" % (g, QTITLE[g][0 if L == "ar" else 1]) for g in rec["gaps"])))
    if v.get("note"):
        rows.append((ui["note"], v["note"], "en"))
    scores = "".join("<li>%s: <b>%d</b></li>" % (e(c[1] if L == "ar" else c[2]), rec["score"][c[0]]) for c in CRITERIA)
    return """<li %s>
  <article>
    <p class="chips">%s</p>
    <h3><a href="%s" rel="noopener external">%s</a></h3>
    <p class="alt" lang="%s" dir="%s">%s · <span class="id">%s</span></p>
    <p>%s</p>
    <p><b>%s:</b> %s</p>
    <p><b>%s:</b> %s</p>
    <p class="ver %s"><span class="st">%s</span> · %s <bdi dir="ltr"><time datetime="%s">%s</time></bdi> <span class="fresh" hidden></span></p>
    <details>
      <summary>%s</summary>
      <dl>%s</dl>
      <p class="sc">%s: <b>%d</b> %s 21</p><ul class="scl">%s</ul>
      %s
      <p class="rep">%s <a href="%s">%s</a></p>
    </details>
    <p class="go"><a class="btn" href="%s" rel="noopener external">%s</a></p>
  </article>
</li>""" % (attrs, "".join(chips), e(page_url(rec, L)), e(name), "en" if L == "ar" else "ar", "ltr" if L == "ar" else "rtl", e(other), e(rec["id"]),
            e(rec["desc_" + L]), e(ui["problem"]), e(rec["problem_" + L]), e(ui["use"]), e(rec["use_" + L]),
            e(v["status"]), e(status), e(ui["checked"]), e(v["date"]), e(v["date"]), e(ui["more"]),
            "".join("<dt>%s</dt><dd%s>%s</dd>" % (e(row[0]), ' lang="en" dir="ltr"' if len(row) > 2 and L == "ar" else "", e(row[1])) for row in rows),
            e(ui["score"]), total, e(ui["of"]), scores,
            ('<p class="rel"><b>%s:</b></p><ul class="rel">%s</ul>' % (e(ui["related"]), related)) if related else "",
            e(ui["report"]), e(ISSUE + rec["id"]), e(ui["report_link"]), e(page_url(rec, L)), e(ui["open"]))


def journeys(jour, res, lang, ui):
    by = {r["id"]: r for r in res["resources"]}
    out = []
    for j in jour["journeys"]:
        steps = "".join('<li><a href="#%s">%s</a>: %s</li>' % (e(s["res"]), e(by[s["res"]]["name_" + lang]), e(s["why_" + lang])) for s in j["steps"])
        saaea = " · ".join('<a href="%s">%s</a>' % (e(english(target(s["p"]), lang)), e(s[lang])) for s in j["saaea"])
        diag = "diagnostic.html" if lang == "ar" else "diagnostic.en.html"
        dims = " · ".join(e(DIMS[d][0 if lang == "ar" else 1]) for d in j["dims"])
        out.append('<details class="journey" id="j-%s"><summary>%s</summary><p>%s</p><ol>%s</ol><p class="with"><b>%s</b> %s</p>'
                   '<p class="with"><b>%s:</b> <a href="%s">%s</a></p></details>' % (
            e(j["id"]), e(j["title_" + lang]), e(j["intro_" + lang]), steps, e(ui["with_saaea"]), saaea, e(ui["dims_label"]), diag, dims))
    return "\n".join(out)


def options(table, lang):
    return "".join('<option value="%s">%s</option>' % (e(r[0]), e(r[1] if lang == "ar" else r[2])) for r in table)


def page(res, jour, lang):
    ui = UI[lang]
    me = "hub.html" if lang == "ar" else "hub.en.html"
    other = "hub.en.html" if lang == "ar" else "hub.html"
    recs = sorted(res["resources"], key=lambda r: (-sum(r["score"].values()), r["id"]))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": ui["title"], "url": SITE + me, "inLanguage": lang,
          "description": ui["desc"], "mainEntity": {"@type": "ItemList", "numberOfItems": len(recs),
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r["name_" + lang], "url": page_url(r, lang)} for i, r in enumerate(recs)]}}
    docs = " · ".join('<a href="%s">%s</a>' % (e(target(p)), e(t)) for p, t in ui["docs"])
    tpl = """<!doctype html>
<!--
  SAAEA · Founder Resource Hub. Generated by tools/build_hub.py from hub/resources.json and hub/journeys.json. Edit those, not this file.
  Licence: CC BY 4.0 (content), Apache-2.0 (script).
-->
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SAAEA</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}{me}">
<link rel="alternate" hreflang="ar" href="{site}hub.html">
<link rel="alternate" hreflang="en" href="{site}hub.en.html">
<link rel="alternate" hreflang="x-default" href="{site}hub.html">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}{me}">
<meta property="og:image" content="{site}assets/brand/social-preview.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
{chrome_assets}
<script type="application/ld+json">{ld}</script>
</head>
<body>
{chrome_header}
<div class="wrap">
  <main id="main">
    <article class="doc hub" id="doc" tabindex="-1">
      <h1>{title}</h1>
      <p class="lede">{lede}</p>
      <p class="rule">{rule}</p>
      <p class="diagcta">{diag_cta} <a class="btn" href="{diag_href}">{diag_link}</a></p>
      <section aria-labelledby="h-j">
        <h2 id="h-j">{journeys_h}</h2>
        {journeys}
      </section>
      <section aria-labelledby="h-c">
        <h2 id="h-c">{catalog_h}</h2>
        <div class="foryou" id="hub-foryou" hidden><h3>{for_you}</h3><p>{for_you_d} <span id="hub-foryou-list"></span></p><p><button type="button" id="hub-foryou-clear" class="linkbtn">{for_you_clear}</button></p></div>
        <form class="hubf" id="hub-filters" role="search" onsubmit="return false">
          <label>{search}<input type="search" id="f-q" placeholder="{search_ph}"></label>
          <label>{f_cat}<select id="f-cat"><option value="">{all}</option>{o_cat}</select></label>
          <label>{f_stage}<select id="f-stage"><option value="">{all}</option>{o_stage}</select></label>
          <label>{f_aud}<select id="f-aud"><option value="">{all}</option>{o_aud}</select></label>
          <label>{f_cost}<select id="f-cost"><option value="">{all}</option>{o_cost}</select></label>
          <label>{f_geo}<select id="f-geo"><option value="">{all}</option>{o_geo}</select></label>
          <label>{f_fresh}<select id="f-fresh"><option value="">{all}</option><option value="fresh">{fresh}</option><option value="due">{due}</option><option value="stale">{stale}</option></select></label>
          <label>{f_tier}<select id="f-tier"><option value="">{tier_all}</option><option value="A">{tier_a}</option></select></label>
        </form>
        <p class="count" aria-live="polite"><span id="hub-n">{n}</span> {count} · <button type="button" id="hub-reset" class="linkbtn">{reset}</button></p>
        <p id="hub-none" class="none" hidden>{none}</p>
        <ul class="hub-list" id="hub-list">
{cards}
        </ul>
      </section>
      {inside}
      <section class="about" aria-labelledby="h-a">
        <h2 id="h-a">{about_h}</h2>
        <p>{about}</p>
        <p>{docs}</p>
      </section>
    </article>
  </main>
</div>
{chrome_footer}
<script type="application/json" id="hub-ui">{ui_json}</script>
<script src="assets/site/hub.js" defer></script>
</body>
</html>
"""
    for k, v in fmt(ui, lang, me, other).items():
        tpl = tpl.replace("{%s}" % k, v)
    often = quarterly(res)
    simple = {"o_cat": options(CATEGORIES, lang), "o_stage": options(STAGES, lang), "o_aud": options(AUDIENCES, lang),
              "o_cost": options(COSTS, lang), "o_geo": options([(k, v[0], v[1]) for k, v in GEO.items()], lang), "n": str(len(recs)),
              "docs": docs, "ui_json": json.dumps({"lang": lang, "fresh": ui["fresh"], "due": ui["due"], "stale": ui["stale"],
                                                  "dueDays": DUE_DAYS,
                                                  "q": {k: v[0 if lang == "ar" else 1] for k, v in QTITLE.items()}}, ensure_ascii=False).replace("</", "<\\/"),
              "ld": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), "journeys": journeys(jour, res, lang, ui),
              "chrome_assets": chrome.assets("", ("tools.css", "hub.css"), lang),
              "chrome_header": chrome.header(lang, "", "hub.html" if lang == "ar" else "hub.en.html", other, skip_to="doc"),
              "chrome_footer": chrome.footer(lang, "", e(ui["footer"])), "inside": site_nav.inside(lang, "hub")}
    for k, v in simple.items():
        tpl = tpl.replace("{%s}" % k, v)
    return tpl.replace("{cards}", "\n".join(card(r, lang, ui, r["id"] in often) for r in recs))


def fmt(ui, lang, me, other):
    d = {k: e(v) for k, v in ui.items() if isinstance(v, str)}
    d.update({"lang": lang, "dir": "rtl" if lang == "ar" else "ltr", "site": SITE, "me": me, "other_href": other, "other_dir": "ltr" if lang == "ar" else "rtl",
              "home_href": "index.html" if lang == "ar" else "index.en.html", "diag_href": "diagnostic.html" if lang == "ar" else "diagnostic.en.html",
              "explore_href": "explore.html" if lang == "ar" else "explore.en.html"})
    return d


def catalogue_md(res, jour):
    """One readable page listing every record, for review and for the external link check."""
    recs, often = res["resources"], quarterly(res)
    out = ["# فهرس مركز موارد المؤسس · Founder Resource Hub catalogue", "",
           "<!-- Generated by tools/build_hub.py from hub/resources.json. Edit the JSON, not this file. -->", "",
           "%d resources. Browse and filter them on [hub.html](../hub.html) ([English](../hub.en.html)). Method: [README](README.md). "
           "Score out of 21 (seven criteria, 1 to 3); **A** = 19 or more (shortlist), **B** = 15 to 18, **C** = 14 or less. "
           "Applications: no record says a programme is open." % len(recs), ""]
    for c in CATEGORIES:
        rows = [r for r in recs if r["category"] == c[0]]
        if not rows:
            continue
        out += ["## %s · %s" % (c[1], c[2]), "", "| ID | Resource | Provider | Stages | Cost | Checked | Review | Status | Score |", "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(rows, key=lambda x: x["id"]):
            v = r["verification"]
            out.append("| %s | [%s](%s) · %s | %s | %s | %s | %s (%s) | %s | %s | %d %s |" % (
                r["id"], r["name_en"], r["url"], r["name_ar"], r["provider_en"], ", ".join(r["stages"]), r["cost"],
                v["date"], v["method"], "quarterly" if r["id"] in often else "yearly", STATUSES[v["status"]][1], sum(r["score"].values()), tier(r)))
        out.append("")
    out += ["## Journeys", ""]
    for j in jour["journeys"]:
        out.append("- **%s · %s:** %s" % (j["title_ar"], j["title_en"], ", ".join(s["res"] for s in j["steps"])))
    return "\n".join(out) + "\n"


def coverage_md(res):
    """Each diagnostic question with the SAAEA tools and the hub records offered for it. Generated, so it cannot drift."""
    m = model()
    rec = {r["id"]: r for r in res["resources"]}
    out = ["# تغطية فجوات التشخيص · Coverage of the diagnostic's gaps", "",
           "<!-- Generated by tools/build_hub.py from diagnostic/model.json and hub/resources.json. Edit those, not this file. -->", "",
           "For each question of the [readiness diagnostic](../diagnostic/README.md): its SAAEA tools, and the [Resource Hub](README.md) records "
           "the report offers when the question is a gap (at most %d per gap, shortlist first, never a record that needs rechecking; "
           "for Saudi questions with a regulatory basis, government sources only). The mapping lives in each hub record's `gaps` field. "
           "A **critical** question with no external resource must be listed in [gaps](gaps.md); the build enforces it." % PER_GAP, "",
           "| Q | Question | Critical | SAAEA tools | External resources (all stages, best first) |", "|---|---|---|---|---|"]
    none = []
    for q in m["questions"]:
        ext = for_gap(res, q)
        if not ext:
            none.append(q["id"])
        out.append("| %s | %s | %s | %d | %s |" % (q["id"], q["en"], "yes" if q["critical"] else "", len(q["res"]),
                                                  " · ".join("%s %s" % (r["id"], r["name_en"]) for r in ext) or "none yet"))
    covered = len(m["questions"]) - len(none)
    out += ["", "**%d of %d questions** have at least one external resource. Without one yet: %s." % (covered, len(m["questions"]), ", ".join(none) or "none"), ""]
    return "\n".join(out)


def outputs():
    res, jour = load()
    return {ROOT / "hub.html": page(res, jour, "ar"), ROOT / "hub.en.html": page(res, jour, "en"), HUB / "catalogue.md": catalogue_md(res, jour),
            HUB / "coverage.md": coverage_md(res)}


def due(res, today=None):
    """Records to re-open now: in the last DUE_DAYS of their window, past it, or not fully verified."""
    today = today or datetime.date.today()
    often, rows = quarterly(res), []
    for r in res["resources"]:
        age = (today - datetime.date.fromisoformat(r["verification"]["date"])).days
        window = WINDOW_Q if r["id"] in often else WINDOW_Y
        if age > window - DUE_DAYS or r["verification"]["status"] != "verified":
            state = "stale" if age > window else "due" if age > window - DUE_DAYS else r["verification"]["status"]
            rows.append((age, r["id"], r["name_en"], state, r["url"]))
    return sorted(rows, reverse=True)


def main(argv):
    res, jour = load()
    problems = validate(res, jour)
    if problems:
        print("\n".join(problems))
        return 1
    if "--due" in argv:
        rows = due(res)
        for age, rid, name, status, url in rows:
            print("%s  %4d days  %-14s %s  %s" % (rid, age, status, name, url))
        print("%d record(s) due for review" % len(rows))
        return 0
    want = outputs()
    if "--check" in argv:
        stale = [p.relative_to(ROOT).as_posix() for p, text in want.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        print("out of date: " + ", ".join(stale) if stale else "hub: %d resources and %d journeys valid, outputs up to date" % (len(res["resources"]), len(jour["journeys"])))
        return 1 if stale else 0
    for p, text in want.items():
        p.write_text(text, encoding="utf-8")
    print("built hub.html, hub.en.html and hub/catalogue.md (%d resources, %d journeys)" % (len(res["resources"]), len(jour["journeys"])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
