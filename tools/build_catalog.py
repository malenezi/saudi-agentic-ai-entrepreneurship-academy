#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Build the resource catalog and the pages that read it.

    python3 tools/build_catalog.py            write the catalog and its pages
    python3 tools/build_catalog.py --check    exit 1 if any of them is out of date

Writes:
    catalog/catalog.json   every major resource with its pillar, type, audiences, questions, stages and evidence level
    explore.html           the Arabic resource directory, filtered in the browser (no server, no account)
    explore.en.html        the same directory in English
    knowledge/README.md    the knowledge base: the 28 lessons regrouped by topic

The resources are found on disk by rule, so a new template or lesson appears without editing this file.
Descriptions of the tools and the vocabulary live in tools/catalog_data.py. No folder is moved:
every item keeps the address it had before (ecosystem/migration.md). Standard library only.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import catalog_data as D  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy"
SITE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"

COURSE_STAGES = {"1": ["discover", "validate"], "2": ["build"], "3": ["commercialise"], "4": ["operate", "scale"]}
COURSE_NAMES = {"1": ("المقرر 1: اكتشاف الفرصة الوكيلية", "Course 1: Finding your agentic opportunity"),
                "2": ("المقرر 2: بناء الوكلاء الأذكياء", "Course 2: Building AI agents"),
                "3": ("المقرر 3: الإطلاق وبناء النموذج التجاري", "Course 3: Launch and business model"),
                "4": ("المقرر 4: التوسع والحوكمة", "Course 4: Scale and govern")}
TOPIC_TASKS = {"fundamentals": ["first-agent"], "opportunity": ["opportunity"], "business-model": ["economics"],
               "product": ["first-agent"], "engineering": ["first-agent", "integrate"], "evaluation": ["evaluate"],
               "governance": ["regulations", "evaluate"], "go-to-market": ["sell"], "company": ["company"]}
DOMAIN_TASKS = {"01": ["company", "regulations"], "05": ["regulations", "economics"], "06": ["company"],
                "08": ["regulations", "sell"], "11": ["opportunity", "sme"], "12": ["sell", "regulations"]}
EVERYONE_SAUDI = ["founder", "startup", "sme", "consultant", "researcher", "incubator"]


def titles(rel):
    """The Arabic and English titles of a Markdown page: '# AR · EN', or two H1 lines."""
    h1 = [line[2:].strip() for line in (ROOT / rel).read_text(encoding="utf-8").splitlines()[:6] if line.startswith("# ")]
    if not h1:
        return rel, rel
    first = re.sub(r"[*`]", "", h1[0])
    if " · " in first:
        ar, en = first.split(" · ", 1)
        if re.search(r"[؀-ۿ]", en) and not re.search(r"[؀-ۿ]", ar):
            ar, en = en, ar  # 'English · Arabic' order, as in the founder-agent pages
        return ar.strip(), en.strip()
    if len(h1) > 1 and not re.search(r"[؀-ۿ]", h1[1]):
        return first, re.sub(r"[*`]", "", h1[1])
    return first, ""


def slug_title(stem):
    words = re.sub(r"^[\d-]+", "", stem).replace("-", " ").strip()
    return words[:1].upper() + words[1:]


def item(rel, pillar, kind, t_ar=None, t_en=None, d_ar="", d_en="", stages=(), aud=(), tasks=(), ev="documented", nature=""):
    if t_ar is None:
        t_ar, t_en2 = titles(rel)
        t_en = t_en or t_en2
    return {"id": re.sub(r"[^a-z0-9]+", "-", rel.lower().rsplit(".", 1)[0]).strip("-"), "p": rel, "pillar": pillar,
            "type": kind, "t_ar": t_ar, "t_en": t_en or t_ar, "d_ar": d_ar, "d_en": d_en, "stages": list(stages),
            "aud": list(aud), "tasks": list(tasks), "ev": ev, "nature": nature}


def rels(pattern):
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob(pattern))


def lesson_topics():
    found = {}
    for tid, _ar, _en, lessons in D.TOPICS:
        for code in lessons:
            found.setdefault(code, []).append(tid)
    return found


def collect():
    items = []
    topics = lesson_topics()

    for _tid, path, ar, en in D.TASKS:
        task = _tid
        items.append(item(path, "", "question", ar, en, stages=(), aud=(), tasks=[task]))

    # Pillar 1 and 7: lessons and courses.
    for rel in rels("03-courses/0*/lessons/*.md"):
        stem = rel.rsplit("/", 1)[1][:-3]
        code = stem[:3]
        course = code[0]
        ar, en = titles(rel)
        tasks = sorted({t for tid in topics.get(code, []) for t in TOPIC_TASKS[tid]})
        items.append(item(rel, "knowledge", "lesson", ar, en or "Lesson %s: %s" % (code.replace("-", "."), slug_title(stem[3:])),
                          d_ar=COURSE_NAMES[course][0], d_en=COURSE_NAMES[course][1], stages=COURSE_STAGES[course],
                          aud=["founder", "startup", "developer", "student", "trainer"], tasks=tasks))
    for rel in rels("03-courses/0*/syllabus.md"):
        course = rel.split("/")[1][1]
        items.append(item(rel, "academy", "course", stages=COURSE_STAGES[course], aud=["student", "trainer", "founder", "incubator"],
                          d_ar="المنهج الكامل للمقرر: الوحدات والمخرجات والتقييم.", d_en="The full course: modules, outputs and assessment."))

    # Pillar 2: the Saudi framework.
    for rel in rels("02-saudi-market-knowledge-framework/[01][0-9]-*/README.md"):
        num = rel.split("/")[1][:2]
        items.append(item(rel, "saudi", "domain", aud=EVERYONE_SAUDI, tasks=DOMAIN_TASKS.get(num, ["regulations"]),
                          stages=["discover", "build", "commercialise", "operate"],
                          d_ar="مجال من مجالات الإطار الاثني عشر، بمصادره وتاريخ التحقق.", d_en="One of the framework's twelve domains, with sources and verification dates."))
    for rel in rels("02-saudi-market-knowledge-framework/[01][0-9]-*/*.md"):
        if rel.endswith("README.md") or rel.endswith(".ar.md"):
            continue  # the .ar.md pages are the Arabic twins of the page catalogued here
        num = rel.split("/")[1][:2]
        items.append(item(rel, "saudi", "guide-sa", aud=EVERYONE_SAUDI, tasks=DOMAIN_TASKS.get(num, ["regulations"])))
    for rel, d_ar, d_en, tasks in [
            ("02-saudi-market-knowledge-framework/regulatory-register.md", "الأنظمة واللوائح ذات الصلة، لكل منها مصدره وتاريخ التحقق.", "The relevant laws and rules, each with its source and verification date.", ["regulations"]),
            ("02-saudi-market-knowledge-framework/official-directory.md", "الجهات الرسمية التي يتعامل معها المؤسس، وروابطها.", "The official bodies a founder deals with, and their links.", ["regulations", "company"]),
            ("02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md", "برامج التمويل والدعم الموثّقة من مصادرها فقط.", "Funding and support programmes, verified entries only.", ["company"]),
            ("02-saudi-market-knowledge-framework/06-funding-investment/startup-ecosystem.md", "الحاضنات والمسرّعات وجهات الدعم في المنظومة.", "Incubators, accelerators and support bodies in the ecosystem.", ["company"])]:
        items = [x for x in items if x["p"] != rel]
        items.append(item(rel, "saudi", "register", d_ar=d_ar, d_en=d_en, aud=EVERYONE_SAUDI + ["investor"], tasks=tasks))

    # Pillar 3: the toolkit. The diagnostic and the browser tools come first: they need nothing installed.
    items.append(item("diagnostic.html", "toolkit", "tool", "تشخيص جاهزية المشروع للسوق السعودي",
                      "Saudi Startup Readiness Diagnostic",
                      "ثلاثون سؤالاً عن الأدلة في ستة أبعاد، وتقرير بالفجوات الحرجة لمرحلتك وتوصيات مرتبة وخطة لثلاثين يوماً مرتبطة بموارد المرجع. لا يُرسل أي جواب.",
                      "Thirty evidence questions across six dimensions; a report with the critical gaps for your stage, prioritized recommendations and a 30-day plan linked to the reference's resources. No answer is sent.",
                      stages=["discover", "validate", "build", "commercialise", "operate"],
                      aud=["founder", "startup", "sme", "consultant", "incubator", "student", "trainer"],
                      tasks=["opportunity", "sme", "first-agent", "regulations", "economics", "company", "evaluate", "integrate", "sell"], ev="tested"))
    items.append(item("hub.html", "saudi", "register", "مركز موارد المؤسس السعودي: موارد خارجية موثّقة",
                      "Saudi Founder Resource Hub: verified external resources",
                      "اثنان وسبعون مورداً من خارج المرجع (جهات التأسيس، والتمويل، والأنظمة، والعملاء، والذكاء الاصطناعي)، لكل منها ما يحله وكيف تستعمله وتاريخ التحقق منه، مع ثماني رحلات بحسب حاجة المؤسس.",
                      "Seventy-two external resources (establishment, funding, regulation, customers, AI), each with the problem it solves, how to use it and when it was checked, plus eight journeys by founder need.",
                      stages=["discover", "validate", "build", "commercialise", "operate", "scale"],
                      aud=["founder", "startup", "sme", "consultant", "incubator", "student"],
                      tasks=["opportunity", "sme", "first-agent", "regulations", "economics", "company", "integrate", "sell"]))
    items.append(item("tools.html", "toolkit", "tool", "أدوات تعمل في متصفحك: تقييم الفرص والحاسبات الأربع",
                      "Browser tools: the opportunity assessment and the four calculators",
                      "قيّم فرصتك، واحسب تكلفة المهمة المنجزة ووفر عميلك وقمع عملائك وتخفيف ملكيتك، دون تسجيل ودون تثبيت. لا يُرسل أي رقم تدخله.",
                      "Score your opportunity and work out cost per resolved task, the customer's saving, your funnel and dilution, with no sign-up or install. Nothing you type is sent.",
                      stages=["discover", "validate", "commercialise", "scale"], aud=["founder", "startup", "sme", "consultant", "incubator", "student"],
                      tasks=["opportunity", "sme", "economics", "sell", "company"], ev="tested"))
    for rel, (d_ar, d_en, stages, tasks, aud) in D.TOOLS.items():
        if rel.startswith("05-"):
            continue
        if rel.endswith(".py"):
            stem = rel.rsplit("/", 1)[1]
            names = {"cost_per_resolved_task.py": ("حاسبة تكلفة المهمة المنجزة", "Cost per resolved task calculator"),
                     "buyer_return.py": ("حاسبة العائد عند العميل", "Customer return calculator"),
                     "first_customers_funnel.py": ("حاسبة قمع العملاء الأوائل", "First customers funnel calculator"),
                     "round_dilution.py": ("حاسبة تخفيف الملكية عبر الجولات", "Funding round dilution calculator")}[stem]
            items.append(item(rel, "toolkit", "calculator", names[0], names[1], d_ar, d_en, stages, aud, tasks, ev="tested"))
        else:
            kind = "compliance" if "compliance" in rel else "template"
            t_en = "Founder compliance checklist for agentic ventures" if rel.endswith("founder-compliance-checklist.md") else None
            items.append(item(rel, "toolkit", kind, None, t_en, d_ar=d_ar, d_en=d_en, stages=stages, aud=aud, tasks=tasks))
    for num, rel, ar, en, d_ar, d_en, tasks in D.AGENTS:
        items.append(item(rel, "toolkit", "agent", "الوكيل %d: %s" % (num, ar), "Agent %d: %s" % (num, en), d_ar, d_en,
                          stages=["discover", "build", "commercialise"], aud=["founder", "startup", "sme"], tasks=tasks,
                          ev="tested", nature="simulated"))

    # Pillar 4: the lab.
    for rel, (d_ar, d_en, stages, tasks, aud) in D.TOOLS.items():
        if rel.startswith("05-"):
            items.append(item(rel, "lab", "workflow", d_ar=d_ar, d_en=d_en, stages=stages, aud=aud, tasks=tasks, ev="tested", nature="simulated"))
    for rel in rels("03-courses/02-build/labs/lab-*.md"):
        items.append(item(rel, "lab", "lab", stages=["build"], aud=["developer", "student", "trainer"],
                          tasks=["first-agent", "evaluate"] if ("2-5" in rel or "2-8" in rel) else ["first-agent"],
                          ev="tested", nature="illustrative",
                          d_ar="يعمل دون مفتاح API ودون تكلفة، على بيانات مختلقة.", d_en="Runs without an API key or cost, on invented data."))
    for rel in rels("05-agentic-ai-lab/exercises/[abr][0-9]-*.md"):
        tasks = {"r6": ["evaluate"], "r7": ["evaluate"], "r8": ["regulations"], "r4": ["economics"], "r5": ["opportunity"],
                 "r1": ["opportunity"], "a2": ["opportunity"], "a4": ["opportunity"], "a1": ["company"], "b3": ["company"], "b2": ["sell"],
                 "r2": ["first-agent"], "r3": ["integrate"], "b1": ["first-agent"], "b5": ["company"]}.get(rel.split("/")[-1][:2], [])
        items.append(item(rel, "lab", "exercise", stages=["build"], aud=["student", "developer", "founder"], tasks=tasks))
    items.append(item("06-case-studies/reference-ventures/saudi-sme-order-operations/README.md", "lab", "venture",
                      "مشروع مرجعي: وكيل عمليات الطلبات لمنشأة سعودية صغيرة", "Reference venture: an order operations agent for a Saudi SME",
                      "الرحلة كاملة في مستودع واحد: من المشكلة إلى التجربة المضبوطة، بشيفرة واختبارات وحاسبة. كل ما فيه مختلق ومُعلَن ذلك.",
                      "The whole journey in one place, from problem to controlled pilot, with code, tests and a calculator. Everything in it is invented, and says so.",
                      stages=["discover", "validate", "build", "commercialise"], aud=["developer", "startup", "student", "trainer", "sme"],
                      tasks=["first-agent", "evaluate", "integrate", "economics"], ev="tested", nature="illustrative"))
    for rel, kind, tasks, ev in [("05-agentic-ai-lab/evaluation/eval-template.md", "template", ["evaluate"], "documented"),
                                 ("05-agentic-ai-lab/arabic-models.md", "guide-sa", ["first-agent"], "documented"),
                                 ("05-agentic-ai-lab/datasets/ecommerce-store/README.md", "lab", ["evaluate", "first-agent"], "tested"),
                                 ("05-agentic-ai-lab/agent-templates/workflows/README.md", "lab", ["integrate", "first-agent"], "tested")]:
        items.append(item(rel, "lab", kind, stages=["build"], aud=["developer", "startup"], tasks=tasks, ev=ev))

    # Pillar 5: cases.
    for rel in rels("06-case-studies/saudi/*.md") + rels("06-case-studies/global/*.md"):
        saudi = "/saudi/" in rel
        ar, _ = titles(rel)
        items.append(item(rel, "cases", "case", ar, ar.split(":")[0] + ": operating case", d_ar="حالة تشغيل سعودية من مصادر منشورة." if saudi else "حالة تشغيل عالمية من مصادر منشورة.",
                          d_en="A Saudi operating case from published sources." if saudi else "A global operating case from published sources.",
                          aud=["researcher", "investor", "founder", "startup", "trainer", "sme"], tasks=["cases"] if saudi else ["cases", "sme"],
                          nature="published"))
    for rel in rels("06-case-studies/ventures/*.md"):
        if rel.endswith("README.md"):
            continue
        ar, _ = titles(rel)
        items.append(item(rel, "cases", "company", ar, ar.split(":")[0] + ": company path", d_ar="مسار شركة من مصادر منشورة.", d_en="A company's path from published sources.",
                          aud=["investor", "researcher", "founder", "startup"], tasks=["cases", "company"], nature="published"))
    items.append(item("06-case-studies/saudi-agentic-startups.md", "cases", "guide-sa",
                      t_en="Saudi agentic AI startup case studies",
                      d_ar="اثنتا عشرة دراسة حالة ريادية لشركات ناشئة سعودية، واثنا عشر تحدياً تطبيقياً ببيانات مختلقة. أغلب المصادر مواد الشركات نفسها.",
                      d_en="Twelve entrepreneurial case studies of Saudi startups and twelve founder challenges on invented data. Mostly company-sourced.",
                      stages=["discover", "validate", "build", "commercialise"], aud=["founder", "startup", "student", "trainer", "researcher", "investor"],
                      tasks=["cases", "company", "opportunity"], nature="published"))
    items.append(item("06-case-studies/illustrative-scenarios.md", "cases", "case", aud=["trainer", "student"], tasks=["sme"], nature="illustrative",
                      d_ar="سيناريوهات متخيَّلة لأغراض تعليمية، وليست أدلة سوقية.", d_en="Invented scenarios for teaching, not market evidence."))

    # Pillar 6: methods (from the library registry).
    library = json.loads((ROOT / "09-methodology-library/library.json").read_text(encoding="utf-8"))
    stage_of = {1: ["discover", "validate"], 2: ["build"], 3: ["commercialise"], 4: ["operate", "scale"]}
    for card in library["cards"]:
        stages = sorted({s for n in card["stages"] for s in stage_of.get(n, [])}, key=[s[0] for s in D.STAGES].index)
        items.append(item("09-methodology-library/cards/%s.md" % card["id"], "methods", "method", card["ar"], card["en"],
                          card["summary_ar"], card["summary_en"], stages, ["researcher", "consultant", "student", "founder", "trainer"]))

    # Pillar 7: pathways and trainer resources.
    for rel, aud in [("journey/README.md", ["founder", "startup", "incubator", "trainer"]), ("journey/gates.md", ["incubator", "trainer", "investor"]),
                     ("journey/session-plan.md", ["trainer", "incubator"]), ("01-academy/learning-pathways.md", ["student", "trainer", "founder"]),
                     ("01-academy/competency-framework.md", ["student", "trainer"]), ("01-academy/instructor-kit/README.md", ["trainer"]),
                     ("03-courses/TRAINER-GUIDE.md", ["trainer", "incubator"]), ("03-courses/LEARNER-GUIDE.md", ["student"]),
                     ("03-courses/founder-planning-guide.md", ["founder", "startup"]), ("03-courses/assessment-standard.md", ["trainer"])]:
        items.append(item(rel, "academy", "pathway", aud=aud, tasks=["company"] if "journey" in rel or "planning" in rel else []))
    # A reference article across the courses: commercial validation, distribution, closing, and a 14-day plan.
    items.append(item("03-courses/founder-closer-guide.md", "academy", "pathway",
                      d_ar="مقال مرجعي: القدرات الخمس لتحويل المنتج إلى عملاء يدفعون، وخطة تحقق تجاري في 14 يوماً.",
                      d_en="Reference article: five capabilities for turning a product into paying customers, with a 14-day validation plan.",
                      stages=["validate", "commercialise"], aud=["founder", "startup", "developer", "incubator", "trainer"],
                      tasks=["opportunity", "sell"]))

    # Pillar 8: opportunities and community.
    for rel, aud in [("opportunities/README.md", ["sme", "founder", "startup", "incubator"]), ("challenge/README.md", ["founder", "startup", "incubator"]),
                     ("impact/README.md", ["investor", "researcher", "incubator"]), ("08-community/README.md", ["founder", "researcher"]),
                     ("CONTRIBUTING.md", ["researcher", "consultant", "developer", "trainer"])]:
        items.append(item(rel, "community", "programme", aud=aud))

    order = ["question", "tool", "template", "calculator", "compliance", "agent", "workflow", "venture", "guide-sa", "register", "domain",
             "lab", "exercise", "case", "company", "lesson", "method", "pathway", "course", "programme"]
    items.sort(key=lambda it: order.index(it["type"]))  # stable: within a type, the order found on disk
    seen, unique = set(), []
    for it in items:
        if it["p"] not in seen:
            seen.add(it["p"])
            unique.append(it)
    return unique


# Each toolkit calculator also runs in the browser (tools.html), tested against the script.
BROWSER = {"04-entrepreneur-toolkit/cost_per_resolved_task.py": "tools.html#cost", "04-entrepreneur-toolkit/buyer_return.py": "tools.html#return",
           "04-entrepreneur-toolkit/first_customers_funnel.py": "tools.html#funnel", "04-entrepreneur-toolkit/round_dilution.py": "tools.html#dilution"}


MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                      "October", "November", "December"], 1)}
MONTHS.update({m: i for i, m in enumerate(["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر",
                                           "أكتوبر", "نوفمبر", "ديسمبر"], 1)})
CHECKED = re.compile(r"(?:Last (?:full )?review(?:ed)?|Last checked|آخر مراجعة(?: كاملة)?|آخر تحقق)[^0-9\n]{0,12}(\d{1,2}) (\S+) (20\d\d)")


def checked(rel):
    """The date a page says its sources were last checked, from its first lines, as YYYY-MM-DD, or ''."""
    path = ROOT / rel
    if not rel.startswith(("02-", "05-")) or not rel.endswith(".md") or not path.exists():  # source-checked pages only
        return ""
    head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:12]).replace("**", "")
    m = CHECKED.search(head)
    if not m or m.group(2) not in MONTHS:
        return ""
    return "%s-%02d-%02d" % (m.group(3), MONTHS[m.group(2)], int(m.group(1)))


def href(it):
    p = it["p"]
    if p.endswith(".md"):
        return "pages/" + p[:-3] + ".html"  # the static page built by tools/build_pages.py
    if p.endswith(".py"):
        if p in BROWSER:
            return BROWSER[p]  # the same arithmetic in the browser, so a reader needs nothing installed
        return REPO + "/blob/main/" + p
    return p


def catalog():
    data = {
        "about": "Generated by tools/build_catalog.py from the repository and tools/catalog_data.py. Do not edit by hand.",
        "pillars": [{"id": a, "ar": b, "en": c, "hub": d, "d_ar": e, "d_en": f} for a, b, c, d, e, f in D.PILLARS],
        "audiences": [{"id": a, "ar": b, "en": c, "need_ar": d, "need_en": e, "task": f} for a, b, c, d, e, f in D.AUDIENCES],
        "tasks": [{"id": a, "guide": b, "ar": c, "en": d} for a, b, c, d in D.TASKS],
        "stages": [{"id": a, "ar": b, "en": c} for a, b, c in D.STAGES],
        "evidence": [{"id": a, "ar": b, "en": c, "d_ar": d, "d_en": e} for a, b, c, d, e in D.EVIDENCE],
        "types": [{"id": k, "ar": v[0], "en": v[1]} for k, v in D.TYPES.items()],
        "items": collect(),
    }
    for it in data["items"]:
        it["href"] = href(it)
        if it["p"] == "diagnostic.html":
            it["href"], it["href_ar"] = "diagnostic.en.html", "diagnostic.html"  # the English directory opens the English page
        if it["p"] == "hub.html":
            it["href"], it["href_ar"] = "hub.en.html", "hub.html"
        if checked(it["p"]):
            it["checked"] = checked(it["p"])  # shown in the directory and on the page; filterable by age
        twin = it["p"][:-3] + ".ar.md" if it["p"].endswith(".md") else ""
        if twin and (ROOT / twin).exists():
            it["href_ar"] = "pages/" + twin[:-3] + ".html"  # the fuller Arabic version, opened from the Arabic directory
    return data


def counts(data=None):
    """How many of each kind of resource there are, for the landing pages."""
    data = data or catalog()
    out = {}
    for it in data["items"]:
        out[it["type"]] = out.get(it["type"], 0) + 1
    out["domains"] = out.get("domain", 0)
    out["templates"] = sum(1 for it in data["items"] if it["type"] == "template" and it["p"].startswith("04-"))
    out["saudi_cases"] = sum(1 for it in data["items"] if it["p"].startswith("06-case-studies/saudi/"))
    out["cases"] = sum(1 for it in data["items"] if it["type"] == "case" and it["nature"] == "published")
    out["labs"] = sum(1 for it in data["items"] if it["type"] == "lab" and "/labs/lab-2-" in it["p"])
    out["items"] = len(data["items"])
    return out


# ---------------------------------------------------------------- the explore page

UI = {
    "ar": {"lang": "ar", "dir": "rtl", "title": "استكشف الموارد · الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي (SAAEA)",
           "desc": "دليل قابل للتصفية لموارد الأكاديمية: قوالب وحاسبات ووكلاء ومختبرات وأدلة سعودية ودروس وحالات، بحسب ما تريد إنجازه ومن أنت.",
           "h1": "استكشف الموارد", "lead": "كل مورد هنا يُستخدم وحده، دون تسجيل ودون انتظار فوج. صفِّ بحسب ما تريد إنجازه، أو بحسب دورك، أو ابحث بالاسم.",
           "q": "ابحث بالعربية أو الإنجليزية", "any": "الكل", "pillar": "المحور", "type": "النوع", "aud": "أنا", "task": "أريد أن", "stage": "المرحلة",
           "ev": "مستوى الدليل", "reset": "امسح التصفية", "count": "مورد", "none": "لا توجد نتيجة. جرّب كلمة أخرى أو امسح التصفية.",
           "home": "الرئيسية", "other": "English", "other_href": "explore.en.html", "home_href": "index.html", "guides": "أدلة الأسئلة",
           "guides_href": "pages/guides/README.html", "note": "مستوى الدليل يصف أعلى ما بلغه المورد: «موثّق» أو «مختبَر تقنياً» على بيانات مختلقة. لم يبلغ أي مورد بعد مراجعة مختص ولا تجربة مع مستخدمين ولا تشغيلاً في منشأة حقيقية.",
           "evidence_href": "pages/ecosystem/governance.html", "evidence_link": "ما تعنيه المستويات",
           "illustrative": "مختلق للتعليم", "simulated": "تشغيل محاكى", "published": "من مصادر منشورة", "skip": "انتقل إلى النتائج",
           "checked": "تاريخ التحقق", "dated": "له تاريخ تحقق", "recent": "تحقق خلال 90 يوماً", "old": "مضى على التحقق أكثر من 90 يوماً",
           "checked_on": "آخر تحقق شامل:"},
    "en": {"lang": "en", "dir": "ltr", "title": "Explore the resources · Saudi Agentic AI Entrepreneurship Academy (SAAEA)",
           "desc": "A filterable directory of SAAEA's resources: templates, calculators, agents, labs, Saudi guides, lessons and cases, by what you want to do and who you are.",
           "h1": "Explore the resources", "lead": "Every resource here works on its own, with no registration and no cohort to wait for. Filter by what you want to do or by your role, or search by name. Most pages are written in Arabic, with English terms.",
           "q": "Search in English or Arabic", "any": "All", "pillar": "Pillar", "type": "Type", "aud": "I am", "task": "I want to", "stage": "Stage",
           "ev": "Evidence", "reset": "Clear filters", "count": "resources", "none": "Nothing found. Try another word or clear the filters.",
           "home": "Home", "other": "العربية", "other_href": "explore.html", "home_href": "index.en.html", "guides": "Question guides",
           "guides_href": "pages/guides/README.html", "note": "The evidence level is the highest a resource has reached: documented, or technically tested on invented data. No resource has yet been reviewed by a specialist, tried with users or deployed in a real business.",
           "evidence_href": "pages/ecosystem/governance.html", "evidence_link": "What the levels mean",
           "illustrative": "invented for teaching", "simulated": "simulated run", "published": "published sources", "skip": "Skip to results",
           "checked": "Sources checked", "dated": "Has a check date", "recent": "Checked within 90 days", "old": "Checked more than 90 days ago",
           "checked_on": "Last full check:"},
}

EXPLORE = r'''<!doctype html>
<!--
  SAAEA · resource directory. Generated by tools/build_catalog.py from catalog/catalog.json. Edit the generator, not this file.
  Licence: CC BY 4.0 (content), Apache-2.0 (script).
-->
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ar" href="{site}explore.html">
<link rel="alternate" hreflang="en" href="{site}explore.en.html">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}assets/brand/saaea-banner.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root { --bg: #f8fafc; --ink: #1e293b; --deep: #0f172a; --muted: #475569; --line: #e2e8f0; --card: #fff; --accent: #d97706; --accent-ink: #b45309; --accent-soft: #fef3c7; --ok: #15803d;
  --font: {font}; --display: "Noto Kufi Arabic", "IBM Plex Sans Arabic", "IBM Plex Sans", sans-serif; }
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.8 var(--font); overflow-wrap: break-word; }
a { color: var(--accent-ink); text-underline-offset: 4px; }
a:focus-visible, select:focus-visible, input:focus-visible, button:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.skip { position: absolute; inset-inline-start: -9999px; } .skip:focus { inset-inline-start: 12px; inset-block-start: 12px; background: #fff; padding: 8px 14px; z-index: 9; }
.wrap { max-inline-size: 1180px; margin-inline: auto; padding-inline: 24px; }
.top { background: var(--deep); color: #e2e8f0; }
.top .wrap { display: flex; flex-wrap: wrap; gap: 8px 22px; align-items: center; padding-block: 12px; font-size: 15px; }
.top a { color: #e2e8f0; text-decoration: none; } .top a:hover { color: #fff; box-shadow: 0 2px 0 var(--accent); }
.top .brand { font-weight: 700; color: #fff; margin-inline-end: auto; }
header.page { background: var(--ink); color: #f8fafc; padding-block: 32px 28px; }
h1 { font: 700 clamp(26px, 3.4vw, 36px)/1.4 var(--display); margin: 0; }
header.page p { color: #cbd5e1; margin: 8px 0 0; max-inline-size: 75ch; }
.filters { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 200px), 1fr)); gap: 12px; padding-block: 22px 8px; }
.filters label { display: grid; gap: 4px; font-size: 14px; font-weight: 600; color: var(--muted); }
.filters input, .filters select { font: inherit; font-size: 15.5px; padding: 8px 12px; border: 1px solid #cbd5e1; border-radius: 10px; background: #fff; color: var(--ink); min-inline-size: 0; }
.filters .q { grid-column: 1 / -1; }
.bar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 18px; font-size: 15px; color: var(--muted); padding-block: 6px 14px; border-block-end: 1px solid var(--line); }
.bar button { font: inherit; font-size: 14.5px; background: none; border: 1px solid #cbd5e1; border-radius: 999px; padding: 4px 14px; cursor: pointer; color: var(--ink); }
.note { font-size: 14.5px; color: var(--muted); margin: 14px 0 0; }
#list { list-style: none; padding: 0; margin: 18px 0 48px; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 330px), 1fr)); gap: 14px; }
#list li { background: var(--card); border: 1px solid var(--line); border-block-start: 4px solid var(--accent); border-radius: 14px; padding: 14px 18px; display: grid; gap: 4px; align-content: start; }
#list li.question { border-block-start-color: var(--ink); background: #f1f5f9; }
#list .meta { display: flex; flex-wrap: wrap; gap: 6px; font-size: 13px; }
#list .tag { background: var(--accent-soft); color: #78350f; border-radius: 999px; padding: 1px 10px; font-weight: 600; }
#list .tag.ev { background: #e2e8f0; color: var(--ink); }
#list .tag.ev.tested { background: #dcfce7; color: #14532d; }
#list .tag.nat { background: #fff; border: 1px solid #cbd5e1; color: var(--muted); }
#list a.t { font: 700 18px/1.6 var(--display); text-decoration: none; color: var(--ink); }
#list a.t:hover { color: var(--accent-ink); text-decoration: underline; }
#list .d { font-size: 15.5px; color: var(--muted); margin: 0; line-height: 1.75; }
#list .alt { font-size: 14px; color: var(--muted); }
.empty { padding: 30px 0; color: var(--muted); }
@media (max-width: 520px) { body { font-size: 16px; } .wrap { padding-inline: 16px; } }
</style>
</head>
<body>
<a class="skip" href="#list">{skip}</a>
<nav class="top" aria-label="SAAEA"><div class="wrap">
  <a class="brand" href="{home_href}">SAAEA</a>
  <a href="{home_href}">{home}</a>
  <a href="{guides_href}">{guides}</a>
  <a href="library.html">{library}</a>
  <a href="{other_href}" lang="{other_lang}" dir="{other_dir}" hreflang="{other_lang}">{other}</a>
</div></nav>
<header class="page"><div class="wrap">
  <h1>{h1}</h1>
  <p>{lead}</p>
</div></header>
<main class="wrap">
  <form class="filters" role="search" onsubmit="return false">
    <label class="q">{q}<input id="q" type="search" dir="auto" autocomplete="off"></label>
    <label>{task}<select id="task"></select></label>
    <label>{aud}<select id="aud"></select></label>
    <label>{pillar}<select id="pillar"></select></label>
    <label>{type}<select id="type"></select></label>
    <label>{stage}<select id="stage"></select></label>
    <label>{ev}<select id="ev"></select></label>
    <label>{checked}<select id="checked"></select></label>
  </form>
  <div class="bar"><span id="count" aria-live="polite"></span><button type="button" id="reset">{reset}</button></div>
  <p class="note">{note} <a href="{evidence_href}">{evidence_link}</a></p>
  <ul id="list"></ul>
  <noscript><p>{none}</p></noscript>
</main>
<script type="application/json" id="data">{data}</script>
<script>
(function () {
  var L = "{lang}", data = JSON.parse(document.getElementById("data").textContent), T = {ui};
  var other = L === "ar" ? "en" : "ar";
  function name(list, id) { for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i][L]; return ""; }
  function fold(s) { return (s || "").toLowerCase().replace(/[ً-ْـ]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه"); }
  var fields = {
    task: data.tasks.map(function (t) { return { id: t.id, label: t[L] }; }),
    aud: data.audiences.map(function (a) { return { id: a.id, label: a[L] }; }),
    pillar: data.pillars.map(function (p) { return { id: p.id, label: p[L] }; }),
    type: data.types.filter(function (t) { return data.items.some(function (i) { return i.type === t.id; }); }).map(function (t) { return { id: t.id, label: t[L] }; }),
    stage: data.stages.map(function (s) { return { id: s.id, label: s[L] }; }),
    ev: data.evidence.map(function (e) { return { id: e.id, label: e[L] }; })
  };
  fields.checked = [{ id: "dated", label: T.dated }, { id: "recent", label: T.recent }, { id: "old", label: T.old }];
  Object.keys(fields).forEach(function (key) {
    var sel = document.getElementById(key);
    sel.appendChild(new Option(T.any, ""));
    fields[key].forEach(function (f) { sel.appendChild(new Option(f.label, f.id)); });
  });
  var params = new URLSearchParams(location.search), q = document.getElementById("q");
  Object.keys(fields).forEach(function (key) { if (params.get(key)) document.getElementById(key).value = params.get(key); });
  if (params.get("q")) q.value = params.get("q");
  function matches(it, key, value) {
    if (!value) return true;
    if (key === "task") return it.tasks.indexOf(value) !== -1;
    if (key === "aud") return it.aud.indexOf(value) !== -1 || it.type === "question";
    if (key === "stage") return it.stages.indexOf(value) !== -1;
    if (key === "checked") {
      if (!it.checked) return false;
      var days = (Date.now() - Date.parse(it.checked)) / 86400000;  // age today, so the page never goes stale
      return value === "dated" || (value === "recent" ? days <= 90 : days > 90);
    }
    return it[key] === value;
  }
  function render() {
    var list = document.getElementById("list"), term = fold(q.value.trim()), shown = 0, state = new URLSearchParams();
    list.textContent = "";
    var picked = {};
    Object.keys(fields).forEach(function (key) { picked[key] = document.getElementById(key).value; if (picked[key]) state.set(key, picked[key]); });
    if (q.value.trim()) state.set("q", q.value.trim());
    history.replaceState(null, "", state.toString() ? "?" + state.toString() : location.pathname);
    data.items.forEach(function (it) {
      for (var key in picked) if (!matches(it, key, picked[key])) return;
      if (term && fold([it.t_ar, it.t_en, it.d_ar, it.d_en, it.p].join(" ")).indexOf(term) === -1) return;
      if (it.type === "question" && picked.aud) {
        var aud = data.audiences.filter(function (a) { return a.id === picked.aud; })[0];
        if (!aud || aud.task !== it.tasks[0]) return;
      }
      shown++;
      var li = document.createElement("li"); if (it.type === "question") li.className = "question";
      var meta = document.createElement("div"); meta.className = "meta";
      function tag(text, cls) { var s = document.createElement("span"); s.className = "tag" + (cls ? " " + cls : ""); s.textContent = text; meta.appendChild(s); }
      tag(name(data.types, it.type));
      if (it.pillar) tag(name(data.pillars, it.pillar), "nat");
      if (it.type !== "question") tag(name(data.evidence, it.ev), "ev " + it.ev);
      if (it.nature) tag(T[it.nature], "nat");
      if (it.checked) tag(T.checked_on + " " + new Date(it.checked + "T00:00:00").toLocaleDateString(L === "ar" ? "ar-SA-u-ca-gregory-nu-latn" : "en-GB", { day: "numeric", month: "long", year: "numeric" }), "nat");
      var a = document.createElement("a"); a.className = "t"; a.href = (L === "ar" && it.href_ar) ? it.href_ar : it.href; a.textContent = L === "ar" ? it.t_ar : it.t_en;
      li.appendChild(meta); li.appendChild(a);
      var alt = L === "ar" ? it.t_en : it.t_ar;
      if (alt && alt !== a.textContent) { var s = document.createElement("span"); s.className = "alt"; s.lang = other; s.dir = other === "ar" ? "rtl" : "ltr"; s.textContent = alt; li.appendChild(s); }
      var d = L === "ar" ? it.d_ar : it.d_en;
      if (d) { var p = document.createElement("p"); p.className = "d"; p.textContent = d; li.appendChild(p); }
      list.appendChild(li);
    });
    document.getElementById("count").textContent = shown + " " + T.count;
    if (!shown) { var e = document.createElement("li"); e.className = "empty"; e.style.border = "0"; e.style.background = "none"; e.textContent = T.none; list.appendChild(e); }
  }
  ["q", "task", "aud", "pillar", "type", "stage", "ev", "checked"].forEach(function (id) { document.getElementById(id).addEventListener("input", render); });
  document.getElementById("reset").addEventListener("click", function () { q.value = ""; Object.keys(fields).forEach(function (k) { document.getElementById(k).value = ""; }); render(); });
  render();
})();
</script>
</body>
</html>
'''


def explore(data, lang):
    ui = UI[lang]
    page = EXPLORE
    js_ui = json.dumps({"any": ui["any"], "count": ui["count"], "none": ui["none"], "illustrative": ui["illustrative"],
                        "simulated": ui["simulated"], "published": ui["published"], "dated": ui["dated"], "recent": ui["recent"],
                        "old": ui["old"], "checked_on": ui["checked_on"]}, ensure_ascii=False)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    values = dict(ui)
    values.update({"site": SITE, "canonical": SITE + ("explore.html" if lang == "ar" else "explore.en.html"),
                   "font": '"IBM Plex Sans Arabic", "Segoe UI", Tahoma, sans-serif' if lang == "ar" else '"IBM Plex Sans", "Segoe UI", system-ui, sans-serif',
                   "library": "مكتبة المنهجيات" if lang == "ar" else "Method library", "other_lang": "en" if lang == "ar" else "ar", "other_dir": "ltr" if lang == "ar" else "rtl"})
    for key, value in values.items():
        safe = value if key in ("font",) else html.escape(value, quote=True)
        page = page.replace("{%s}" % key, safe)
    return page.replace("{ui}", js_ui).replace("{data}", blob)


# ---------------------------------------------------------------- the knowledge base page

def knowledge(data):
    lessons = {it["p"].rsplit("/", 1)[1][:3]: it for it in data["items"] if it["type"] == "lesson"}
    out = ["# قاعدة المعرفة · Knowledge base", "",
           "<!-- Generated by tools/build_catalog.py from tools/catalog_data.py (TOPICS). Edit the generator, not this file. -->", "",
           '<div dir="rtl">', "",
           "دروس المقررات الأربعة الثمانية والعشرون مرتبةً بحسب الموضوع. **كل درس يُقرأ وحده:** لا يُشترط أن تكون مسجلاً في مقرر، "
           "ولا أن تتبع المنهج من أوله. والمقررات نفسها باقية بترتيبها لمن يريد التعلّم المنظم ([المقررات](../03-courses/README.md)).", "",
           "**حالة المحتوى:** موثّق ومنشور، ولم يُجرَّب مع متعلمين حتى الآن. وللبحث عن موضوع غير مدرج هنا: "
           "[استكشف الموارد](../explore.html) أو [أدلة الأسئلة](../guides/README.md).", ""]
    for tid, ar, en, codes in D.TOPICS:
        out += ["## %s · %s" % (ar, en), "", "| الدرس | المقرر |", "|---|---|"]
        for code in codes:
            it = lessons[code]
            course = it["d_ar"].split(":")[0]
            out.append("| [%s](../%s) | %s |" % (it["t_ar"], it["p"], course))
        out.append("")
    out += ["## موارد مرجعية تكمل الدروس", "",
            "- [إطار المعرفة بالسوق السعودي](../02-saudi-market-knowledge-framework/README.md): الأنظمة والجهات والتمويل والقطاعات.",
            "- [مكتبة المنهجيات والنماذج](../library.html): بطاقة لكل منهجية تستخدمها الدروس.",
            "- [من Builder إلى Founder Closer](../03-courses/founder-closer-guide.md): مقال مرجعي في التحقق التجاري والتوزيع وإغلاق القرار، يحيل إلى دروس المقررين 1 و3.",
            "- [مسرد المقرر 1](../03-courses/01-opportunity/glossary.md) و[مسرد المقرر 2](../03-courses/02-build/glossary.md).", "",
            "</div>", "", "## In English", "",
            "The 28 lessons of the four courses, regrouped by topic so that each can be read on its own, without enrolling or "
            "following the curriculum in order. The courses keep their sequence for structured learning. Lessons are written in "
            "Arabic with English terms; the topic headings above carry English names. To search everything, use the "
            "[resource directory](../explore.en.html).", ""]
    return "\n".join(out)


def outputs():
    data = catalog()
    return [(ROOT / "catalog" / "catalog.json", json.dumps(data, ensure_ascii=False, indent=1) + "\n"),
            (ROOT / "explore.html", explore(data, "ar")), (ROOT / "explore.en.html", explore(data, "en")),
            (ROOT / "knowledge" / "README.md", knowledge(data))]


def main(argv):
    targets = outputs()
    if "--check" in argv:
        stale = [out.relative_to(ROOT).as_posix() for out, text in targets if not out.exists() or out.read_text(encoding="utf-8") != text]
        print("the catalog and its pages are up to date" if not stale else "out of date: " + ", ".join(stale))
        return 1 if stale else 0
    for out, text in targets:
        out.parent.mkdir(exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print("built", out.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
