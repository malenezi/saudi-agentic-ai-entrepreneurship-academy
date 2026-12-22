#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build the Saudi Startup Readiness Diagnostic (SSRD) from its model.

    python3 tools/build_diagnostic.py            write diagnostic.html, diagnostic.en.html, diagnostic/questions.md
    python3 tools/build_diagnostic.py --check    exit 1 if the model is invalid or any output is out of date

The model (diagnostic/model.json) and the sample scenarios (diagnostic/scenarios.json) are the sources;
the external resources offered for each gap come from the Founder Resource Hub (hub/resources.json,
through tools/build_hub.py), so the mapping lives in one place. The pages embed both, with the interface text below; the scoring runs in the browser
(assets/site/ssrd-core.js), and the form and report in assets/site/ssrd.js. Standard library only.
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_hub  # noqa: E402
import site_nav  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = ROOT / "diagnostic" / "model.json"
SCENARIOS = ROOT / "diagnostic" / "scenarios.json"
SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy"

UI = {
    "ar": {
        "lang": "ar", "dir": "rtl", "other": "en",
        "title": "تشخيص جاهزية المشروع للسوق السعودي",
        "desc": "أداة مجانية تعمل في المتصفح دون تسجيل: أجب عن ثلاثين سؤالاً عن الأدلة التي بين يديك في ستة أبعاد، وخذ تقريراً بالفجوات الحرجة وتوصيات مرتبة وخطة لثلاثين يوماً مرتبطة بموارد SAAEA.",
        "h1": "تشخيص جاهزية المشروع للسوق السعودي",
        "lede": "ثلاثون سؤالاً عن الأدلة التي بين يديك، لا عن ثقتك بفكرتك. تخرج بتقرير يحدد أين أنت في ستة أبعاد، وما الفجوات الحرجة لمرحلتك، وما تفعله في الثلاثين يوماً القادمة، مع رابط لكل مورد تحتاجه في SAAEA. نحو عشرين دقيقة.",
        "privacy": "يجري التشخيص كاملاً في متصفحك: لا تسجيل، ولا يُرسل أي جواب ولا يُحفظ. أعد تحميل الصفحة تُمحَ الإجابات، إلا إن نسخت رابطها بنفسك.",
        "ready_line": "الحساب مختبَر آلياً ونتائجه ثابتة لنفس الإجابات. لم يُجرَّب مع مؤسسين حقيقيين بعد، ولم يراجع مختص أسئلته النظامية.",
        "levels_link": "ما تعنيه المستويات",
        "notwhat_h": "ما ليس عليه هذا التشخيص",
        "notwhat": "ليس قراراً استثمارياً، ولا موافقة نظامية، ولا تنبؤاً بنجاح المشروع أو فشله. هو مرآة لما قلت إنك تملكه من أدلة، مقارنةً بما يُتوقع عادةً في مرحلتك، وترتيب لما تفعله بعد ذلك. ما وُسم «يحتاج إلى مختص» قرار لمحامٍ أو مستشار مرخّص.",
        "how_h": "كيف يعمل",
        "how": "لكل سؤال أربعة مستويات تصف دليلاً يمكن أن يراه غيرك، من 0 إلى 3. لكل مرحلة مستوى متوقع لكل سؤال. الفجوة هي الفرق بين المتوقع وجوابك، وتُرتَّب بحجمها ووزن السؤال، وتتضاعف أولويتها إن كان السؤال حرجاً. ثم تُوزَّع أهم الفجوات على أربعة أسابيع: التحقق أولاً، ثم النموذج والأنظمة، ثم البناء والبيع.",
        "method_link": "المنهجية كاملة", "questions_link": "كل الأسئلة ومستوياتها وأوزانها",
        "scenarios_h": "جرّب بمثال", "scenarios_note": "ثلاثة أمثلة مختلقة تملأ الأسئلة وتعرض تقريرها. عدّل أي جواب ثم اضغط «اعرض التقرير» من جديد.",
        "stage_h": "1. ما مرحلتك؟", "questions_h": "2. أجب بما لديك من دليل", "questions_note": "اختر المستوى الذي تستطيع أن تُري دليله لغيرك. إن لم تعرف فاختر «لا أعرف»: يُحسب صفراً ويُذكر في التقرير.",
        "run": "اعرض التقرير", "unknown": "لا أعرف", "progress": "أجبت عن {n} من {t}",
        "needStage": "اختر مرحلتك أولاً، ثم اعرض التقرير.",
        "reportTitle": "تقريرك", "stage": "المرحلة", "met": "تحقق {m} من {e} من توقعات مرحلتك", "criticalCount": "فجوات حرجة: {c}",
        "partial": "أسئلة بلا جواب أو بـ«لا أعرف»: {n}. حُسبت صفراً، فأكملها لتقرير أدق.",
        "disclaimer": "تقدير ذاتي بحسب إجاباتك، وليس قراراً استثمارياً ولا موافقة نظامية ولا ضماناً لنجاح المشروع.",
        "byDimension": "النتيجة بحسب البعد", "maturity": "النضج",
        "status": {"ready": "جاهز لمرحلتك", "progress": "في الطريق", "gap": "فجوة", "later": "لا يُتوقع في مرحلتك بعد"},
        "dimLine": "تحقق {m} من {e} · النضج {p}%", "dimLater": "لا توقعات في مرحلتك · النضج {p}%",
        "critical": "الفجوات الحرجة", "criticalWhy": "أسئلة حرجة لم تبلغ فيها المستوى المتوقع لمرحلتك. المضي دونها يعرّضك لبناء ما لا يُشترى، أو لخطر نظامي أو تشغيلي.",
        "noCritical": "لا فجوات حرجة لمرحلتك بحسب إجاباتك.", "criticalTag": "حرجة",
        "recommendations": "التوصيات بحسب الأولوية", "noGaps": "لا فجوات لمرحلتك. جرّب المرحلة التالية لترى ما ينتظرك.",
        "more": "{n} توصيات أخرى بأولوية أقل", "now": "الآن", "target": "الهدف", "arrow": "←",
        "plan": "خطة الثلاثين يوماً", "planWhy": "أهم الفجوات موزعة على أربعة أسابيع بنحو خمسة أيام عمل للأسبوع: التحقق من المشكلة والعميل أولاً، ثم النموذج والأنظمة، ثم البناء والبيع. نهاية كل مهمة مخرج تستطيع أن تريه لغيرك.",
        "week": "الأسبوع", "days": "نحو {d} يوم عمل", "freeWeek": "لا مهام؛ استخدمه لإكمال ما سبق", "rerun": "أعد التشخيص وقارن بتقرير اليوم",
        "afterPlan": "بعد الثلاثين يوماً: {list}",
        "saudi": "اعتبارات السوق السعودي", "saudiWhy": "لكل بند وسمٌ يفرّق بين ما هو متطلب موثّق في السجل التنظيمي، وما أُخذ من مصدر رسمي ولم يراجعه مختص، وما هو إرشاد عام، وما لا يحسمه إلا مختص. هل ينطبق عليك؟ هذا ما تحدده أنت أو مختص.",
        "saudiMet": "بلغت المتوقع", "saudiGap": "دون المتوقع",
        "external": "موارد خارجية من مركز موارد المؤسس", "checked": "تحقق {d}",
        "hubAll": "افتح موارد فجواتك كلها في مركز موارد المؤسس", "hubAllWhy": "مرتبة بأولوية هذا التقرير. يحمل الرابط أرقام الفجوات ومرحلتك فقط.",
        "hubNote": "الموارد الخارجية من صفحات جهاتها بتاريخ التحقق المذكور. لا نقول إن برنامجاً يستقبل طلبات: تحقق من صفحة الجهة يوم التقديم.",
        "hubHref": "hub.html",
        "copyLink": "انسخ رابط إجاباتك", "copyReport": "انسخ التقرير", "download": "نزّل التقرير (Markdown)", "print": "اطبع أو احفظ PDF", "copied": "نُسخ",
        "linkNote": "رابط الإجابات يحمل أرقام إجاباتك فقط، لا اسمك ولا مشروعك. من يفتحه يرى التقرير نفسه.",
        "tell": "استخدمت التشخيص؟ أخبرنا بما حدث، ولو لم يفد. بلاغك علني، فلا تكتب فيه أسماء ولا مبالغ:", "tellLink": "استخدمته: هذا ما حدث",
        "filename": "تقرير-الجاهزية.md",
        "limits_h": "حدود التشخيص",
        "limits": ["يعتمد على صدق إجاباتك. اختر المستوى الذي تستطيع أن تُري دليله، لا الذي تتمناه.",
                   "المستويات المتوقعة لكل مرحلة وأوزان الأسئلة اجتهاد من المرجع، مبني على بوابات الاجتياز في رحلة المشروع ومعاييرها، ولم تُعايَر بعد على مشاريع حقيقية.",
                   "النسب المئوية تصف ما أجبت به، لا احتمال النجاح، ولا تُقارَن بين مشاريع.",
                   "المعلومات النظامية مأخوذة من صفحات المرجع بمصادرها وتواريخ التحقق منها، ولم يراجعها محامٍ أو مستشار ضريبي. إن خالف النص الرسمي ما هنا، فالعبرة بالنص الرسمي."],
        "skip": "انتقل إلى المحتوى", "home": "الرئيسية", "guides": "أدلة الأسئلة", "venture": "رحلة المشروع", "venture_href": "venture/index.html", "tools": "أدوات المتصفح", "explore": "استكشف الموارد",
        "other_label": "English", "footer": "المحتوى برخصة CC BY 4.0، والبرامج برخصة Apache-2.0. مبادرة شخصية مستقلة، لا تمثل أي جهة. التشخيص تقدير ذاتي، وليس استشارة نظامية أو ضريبية أو مالية أو استثمارية.",
    },
    "en": {
        "lang": "en", "dir": "ltr", "other": "ar",
        "title": "Saudi Startup Readiness Diagnostic",
        "desc": "A free browser tool with no sign-up: answer thirty questions about the evidence you hold across six dimensions and get a report with critical gaps, prioritized recommendations and a 30-day plan linked to SAAEA resources.",
        "h1": "Saudi Startup Readiness Diagnostic",
        "lede": "Thirty questions about the evidence you hold, not your confidence in the idea. You get a report showing where you stand on six dimensions, the critical gaps for your stage, and what to do in the next thirty days, with a link to every SAAEA resource you need. About twenty minutes.",
        "privacy": "The whole diagnostic runs in your browser: no sign-up, and no answer is sent or stored. Reloading the page clears your answers, unless you copy their link yourself.",
        "ready_line": "The scoring is tested automatically and gives the same result for the same answers. It has not been tried with real founders, and no specialist has reviewed its regulatory questions.",
        "levels_link": "What the levels mean",
        "notwhat_h": "What this diagnostic is not",
        "notwhat": "It is not an investment decision, a regulatory approval, or a prediction that a venture will succeed or fail. It reflects the evidence you say you hold against what is usually expected at your stage, and orders what to do next. Items marked 'needs a professional' are decisions for a licensed lawyer or adviser.",
        "how_h": "How it works",
        "how": "Each question has four levels, 0 to 3, each describing evidence someone else could see. Each stage sets an expected level for each question. A gap is the difference between the expected level and your answer; gaps are ranked by size and the question's weight, and count double when the question is critical. The largest gaps are then spread over four weeks: validate first, then the model and the rules, then build and sell.",
        "method_link": "Full methodology", "questions_link": "Every question with its levels and weights",
        "scenarios_h": "Try an example", "scenarios_note": "Three invented examples fill in the answers and show their report. Change any answer, then press 'Show my report' again.",
        "stage_h": "1. What stage are you at?", "questions_h": "2. Answer with the evidence you have", "questions_note": "Choose the level you could show evidence for. If you do not know, choose 'I don't know': it counts as zero and is listed in the report.",
        "run": "Show my report", "unknown": "I don't know", "progress": "{n} of {t} answered",
        "needStage": "Choose your stage first, then show the report.",
        "reportTitle": "Your report", "stage": "Stage", "met": "{m} of {e} stage expectations met", "criticalCount": "Critical gaps: {c}",
        "partial": "Unanswered or 'I don't know': {n}. These count as zero; complete them for a more accurate report.",
        "disclaimer": "A self-assessment based on your answers. It is not an investment decision, a regulatory approval or a guarantee of success.",
        "byDimension": "Results by dimension", "maturity": "Maturity",
        "status": {"ready": "Ready for your stage", "progress": "On the way", "gap": "Gap", "later": "Not expected at your stage yet"},
        "dimLine": "{m} of {e} met · maturity {p}%", "dimLater": "No expectations at your stage · maturity {p}%",
        "critical": "Critical gaps", "criticalWhy": "Critical questions where you are below the level expected at your stage. Going on without them risks building what nobody buys, or a regulatory or operational problem.",
        "noCritical": "No critical gaps for your stage, according to your answers.", "criticalTag": "critical",
        "recommendations": "Recommendations by priority", "noGaps": "No gaps for your stage. Try the next stage to see what lies ahead.",
        "more": "{n} more recommendations of lower priority", "now": "Now", "target": "Target", "arrow": "→",
        "plan": "Your 30-day plan", "planWhy": "The largest gaps spread over four weeks of about five working days each: validate the problem and the customer first, then the model and the rules, then build and sell. Each task ends in an output you could show someone.",
        "week": "Week", "days": "about {d} working day(s)", "freeWeek": "No tasks; use it to finish earlier ones", "rerun": "Run the diagnostic again and compare with today's report",
        "afterPlan": "After the thirty days: {list}",
        "saudi": "Saudi market considerations", "saudiWhy": "Each item is labelled: a requirement verified in the regulatory register, something taken from an official source and not yet reviewed by a specialist, general guidance, or a decision only a professional can make. Whether it applies to you is for you or a specialist to decide.",
        "saudiMet": "at expected level", "saudiGap": "below expected level",
        "external": "External resources from the Founder Resource Hub", "checked": "checked {d}",
        "hubAll": "Open every resource for your gaps in the Founder Resource Hub", "hubAllWhy": "Ordered by this report's priority. The link carries only the gap numbers and your stage.",
        "hubNote": "External resources come from their providers' pages on the stated check date. We never say a programme is taking applications: check the provider's page on the day you apply.",
        "hubHref": "hub.en.html",
        "copyLink": "Copy a link to your answers", "copyReport": "Copy the report", "download": "Download the report (Markdown)", "print": "Print or save as PDF", "copied": "Copied",
        "linkNote": "The link carries only the numbers of your answers, not your name or venture. Anyone who opens it sees the same report.",
        "tell": "Used the diagnostic? Tell us what happened, even if it did not help. Reports are public, so no names or amounts:", "tellLink": "I used it: here is what happened",
        "filename": "readiness-report.md",
        "limits_h": "Limits",
        "limits": ["It relies on honest answers. Choose the level you can show evidence for, not the one you hope for.",
                   "The expected levels per stage and the question weights are the reference's judgement, built on the venture journey's gates and criteria; they have not yet been calibrated on real ventures.",
                   "Percentages describe your answers, not a probability of success, and are not for comparing ventures.",
                   "Regulatory information comes from the reference's pages with their sources and check dates and has not been reviewed by a lawyer or tax adviser. Where the official text differs, the official text governs."],
        "skip": "Skip to content", "home": "Home", "guides": "Question guides", "venture": "Venture journey", "venture_href": "venture/index.en.html", "tools": "Browser tools", "explore": "Explore resources",
        "other_label": "العربية", "footer": "Content CC BY 4.0, code Apache-2.0. An independent personal initiative that represents no organization. The diagnostic is a self-assessment, not legal, tax, financial or investment advice.",
    },
}

PAGE = '''<!doctype html>
<!-- SAAEA · Saudi Startup Readiness Diagnostic. Built by tools/build_diagnostic.py from diagnostic/model.json. Edit the model or the builder, not this file. -->
<html lang="{lang}" dir="{dir}" data-root="">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · SAAEA</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ar" href="{site}diagnostic.html">
<link rel="alternate" hreflang="en" href="{site}diagnostic.en.html">
<link rel="alternate" hreflang="x-default" href="{site}diagnostic.html">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}assets/brand/social-preview.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="assets/brand/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/brand/favicon-192.png">
<link rel="apple-touch-icon" href="assets/brand/favicon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site/page.css">
<link rel="stylesheet" href="assets/site/tools.css">
<link rel="stylesheet" href="assets/site/ssrd.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#doc">{skip}</a>
<div class="top">
  <div class="wrap">
    <a class="brand" href="index.html">SAAEA</a>
    <nav aria-label="SAAEA">
{navlinks}
      <a href="{other_href}" lang="{other}" dir="{other_dir}" hreflang="{other}">{other_label}</a>
    </nav>
  </div>
</div>
<div class="wrap">
  <main>
    <article class="doc" id="doc" tabindex="-1">
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      <p class="ready"><span class="lvl tested">{tested}</span> {ready_line} <a href="pages/ecosystem/governance.html">{levels_link}</a></p>
      <p class="privacy">{privacy}</p>
      <details class="method" open>
        <summary>{notwhat_h}</summary>
        <p>{notwhat}</p>
      </details>
      <details class="method">
        <summary>{how_h}</summary>
        <p>{how}</p>
        <p><a href="pages/diagnostic/README.html">{method_link}</a> · <a href="pages/diagnostic/questions.html">{questions_link}</a></p>
      </details>

      <section aria-labelledby="h-scen">
        <h2 id="h-scen">{scenarios_h}</h2>
        <p class="fine">{scenarios_note}</p>
        <div class="scenarios" id="ssrd-scenarios-list"></div>
      </section>

      <form id="ssrd-form" class="ssrd" onsubmit="return false" novalidate>
        <fieldset class="stages-box">
          <legend><h2>{stage_h}</h2></legend>
          <div class="stages" id="ssrd-stages"></div>
        </fieldset>
        <h2>{questions_h}</h2>
        <p class="fine">{questions_note}</p>
        <div id="ssrd-questions"></div>
        <div class="runbar">
          <span id="ssrd-progress" aria-live="polite"></span>
          <button type="button" id="ssrd-run" class="run">{run}</button>
        </div>
      </form>

      <section id="ssrd-report" class="report" tabindex="-1" aria-live="polite" aria-labelledby="h-report" hidden></section>

      <section class="limits" aria-labelledby="h-limits">
        <h2 id="h-limits">{limits_h}</h2>
        <ul>
{limits}
        </ul>
      </section>
    </article>
  </main>
</div>
<footer><div class="wrap">{footer}</div></footer>
<script type="application/json" id="ssrd-model">{model}</script>
<script type="application/json" id="ssrd-scenarios">{scenarios}</script>
<script type="application/json" id="ssrd-ui">{ui}</script>
<script type="application/json" id="ssrd-hub">{hub}</script>
<script src="assets/site/ssrd-core.js" defer></script>
<script src="assets/site/ssrd.js" defer></script>
</body>
</html>
'''


def load():
    return json.loads(MODEL.read_text(encoding="utf-8")), json.loads(SCENARIOS.read_text(encoding="utf-8"))


def validate(model, scenarios):
    """Return a list of problems with the model; an empty list means it is sound."""
    problems = []
    stages = [s["id"] for s in model["stages"]]
    dims = [d["id"] for d in model["dimensions"]]
    ids = [q["id"] for q in model["questions"]]
    if len(ids) != len(set(ids)):
        problems.append("question ids repeat")
    for key, r in model["resources"].items():
        if not (ROOT / r["p"].split("#")[0]).exists():
            problems.append("resource %s: %s does not exist" % (key, r["p"]))
        if not (r.get("ar") and r.get("en")):
            problems.append("resource %s needs ar and en labels" % key)
    for q in model["questions"]:
        where = "question %s" % q["id"]
        if q["dim"] not in dims:
            problems.append(where + ": unknown dimension")
        if not q["id"].startswith(q["dim"]):
            problems.append(where + ": id does not start with its dimension")
        for lang in ("ar", "en"):
            if len(q["levels_" + lang]) != 4:
                problems.append(where + ": needs four %s levels" % lang)
            for field in (lang, "action_" + lang):
                if not q.get(field):
                    problems.append(where + ": missing " + field)
        if set(q["expect"]) != set(stages) or any(not 0 <= v <= 3 for v in q["expect"].values()):
            problems.append(where + ": expectations must cover every stage with 0 to 3")
        if q["w"] not in (1, 2, 3):
            problems.append(where + ": weight must be 1, 2 or 3")
        if not 1 <= q["days"] <= 5:
            problems.append(where + ": days must be 1 to 5")
        if not q["res"] or any(k not in model["resources"] for k in q["res"]):
            problems.append(where + ": unknown or missing resource")
        if q["dim"] == "S":
            if q.get("basis") not in model["bases"]:
                problems.append(where + ": Saudi questions need a basis")
            if not (q.get("note_ar") and q.get("note_en")):
                problems.append(where + ": Saudi questions need a note in both languages")
        elif q.get("basis"):
            problems.append(where + ": only Saudi questions carry a basis")
    for dim in dims:
        if not any(q["dim"] == dim for q in model["questions"]):
            problems.append("dimension %s has no questions" % dim)
    for s in scenarios["scenarios"]:
        if s["stage"] not in stages:
            problems.append("scenario %s: unknown stage" % s["id"])
        if set(s["answers"]) != set(ids):
            problems.append("scenario %s: must answer every question" % s["id"])
        if any(v != "u" and v not in (0, 1, 2, 3) for v in s["answers"].values()):
            problems.append("scenario %s: answers must be 0 to 3 or 'u'" % s["id"])
    return problems


def blob(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def page(model, scenarios, lang):
    ui = UI[lang]
    canonical = SITE + ("diagnostic.html" if lang == "ar" else "diagnostic.en.html")
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": ui["title"], "url": canonical, "inLanguage": lang,
          "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)", "isAccessibleForFree": True,
          "offers": {"@type": "Offer", "price": "0"}, "license": "https://www.apache.org/licenses/LICENSE-2.0"}
    values = {k: v for k, v in ui.items() if isinstance(v, str)}
    values.update({"canonical": canonical, "site": SITE, "home_href": "index.html" if lang == "ar" else "index.en.html",
                   "explore_href": "explore.html" if lang == "ar" else "explore.en.html",
                   "other_href": "diagnostic.en.html" if lang == "ar" else "diagnostic.html", "other_dir": "ltr" if lang == "ar" else "rtl",
                   "tested": "مختبَر تقنياً" if lang == "ar" else "Technically tested"})
    out = PAGE
    for key, value in values.items():
        out = out.replace("{%s}" % key, html.escape(value, quote=True))
    out = out.replace("{limits}", "\n".join("          <li>%s</li>" % html.escape(x) for x in ui["limits"]))
    out = out.replace("{ld}", json.dumps(ld, ensure_ascii=False))
    out = out.replace("{navlinks}", site_nav.links(lang, "", "start.html" if lang == "ar" else "start.en.html"))
    hub = build_hub.diagnostic_index(build_hub.load()[0])
    return out.replace("{model}", blob(model)).replace("{scenarios}", blob(scenarios)).replace("{ui}", blob(ui)).replace("{hub}", blob(hub))


def questions_md(model, hub=None):
    """A readable copy of the whole model, so the scoring can be inspected without reading code."""
    hub = hub or build_hub.load()[0]
    stages = [s["id"] for s in model["stages"]]
    out = ["# أسئلة التشخيص ومستوياتها · Diagnostic questions and levels", "",
           "<!-- Generated by tools/build_diagnostic.py from diagnostic/model.json. Edit the model, not this file. -->", "",
           "Version %s. Every question of the [Saudi Startup Readiness Diagnostic](README.md), with its four evidence levels (0 to 3), "
           "its weight, whether it is critical, the level expected at each stage, and the resources a gap points to. "
           "The scoring rules are in the [methodology](README.md)." % model["version"], "",
           "Stages: " + " · ".join("`%s` %s (%s)" % (s["id"], s["en"], s["ar"]) for s in model["stages"]), ""]
    for d in model["dimensions"]:
        out += ["## %s · %s" % (d["ar"], d["en"]), ""]
        for q in [x for x in model["questions"] if x["dim"] == d["id"]]:
            flags = ["weight %d" % q["w"]] + (["**critical**"] if q["critical"] else [])
            if q.get("basis"):
                flags.append("basis: %s (%s)" % (model["bases"][q["basis"]]["en"], model["bases"][q["basis"]]["ar"]))
            out += ["### %s · %s" % (q["id"], q["ar"]), "", "%s · %s" % (q["en"], " · ".join(flags)), "",
                    "| Level | العربية | English | Expected at |", "|---|---|---|---|"]
            for v in range(4):
                at = ", ".join(s for s in stages if q["expect"][s] == v) or ""
                out.append("| %d | %s | %s | %s |" % (v, q["levels_ar"][v], q["levels_en"][v], at))
            out += ["", "**الإجراء:** " + q["action_ar"], "", "**Action:** " + q["action_en"], ""]
            if q.get("note_ar"):
                out += ["> " + q["note_ar"], ">", "> " + q["note_en"], ""]
            out += ["**Resources:** " + " · ".join("[%s](../%s)" % (model["resources"][k]["en"], model["resources"][k]["p"]) for k in q["res"])
                    + " · effort about %d working day(s)" % q["days"], ""]
            ext = build_hub.for_gap(hub, q)
            out += ["**External resources (Resource Hub):** " + (" · ".join("[%s](%s) `%s`" % (r["name_en"], r["url"], r["id"]) for r in ext[:build_hub.PER_GAP])
                    if ext else "none yet; see [gaps](../hub/gaps.md)"), ""]
    return "\n".join(out)


def outputs():
    model, scenarios = load()
    return {ROOT / "diagnostic.html": page(model, scenarios, "ar"), ROOT / "diagnostic.en.html": page(model, scenarios, "en"),
            ROOT / "diagnostic" / "questions.md": questions_md(model)}


def main(argv):
    model, scenarios = load()
    problems = validate(model, scenarios)
    if problems:
        print("\n".join(problems))
        return 1
    want = outputs()
    if "--check" in argv:
        stale = [p.relative_to(ROOT).as_posix() for p, text in want.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        print("out of date: " + ", ".join(stale) if stale else "diagnostic: model valid, %d questions, outputs up to date" % len(model["questions"]))
        return 1 if stale else 0
    for p, text in want.items():
        p.write_text(text, encoding="utf-8")
    print("built diagnostic.html, diagnostic.en.html and diagnostic/questions.md (%d questions)" % len(model["questions"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
