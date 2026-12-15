# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""What the adoption pages say: the three pathways, the first 60 minutes, the audience routes and the page for institutions.

Read by tools/build_pathways.py. Nothing here is new educational content: every step points at resources that
already exist, by catalog id (catalog/catalog.json) or, for a page that is not a catalog entry, by a PG(...) record
whose target the builder checks on disk. A wrong id or a missing page stops the build.

Three rules this file keeps:
  1. A pathway step that the reference cannot fully support carries a `gap` note instead of invented material.
  2. Times on the first-60-minutes page are a suggested budget for the step. Where an existing resource states its
     own time, `basis` says so and names the resource; where none does, `basis` says that too.
  3. Programme structures for institutions are labelled as existing or suggested, and none is described as delivered.
"""
import founder_data as F

G, d, v = F.G, F.d, F.v


def PG(href_ar, href_en, t_ar, t_en, kind_ar, kind_en, d_ar="", d_en=""):
    """A site page that is not a catalog entry (a section of a page, a generated page, a Markdown page)."""
    return {"page": True, "href_ar": href_ar, "href_en": href_en, "t_ar": t_ar, "t_en": t_en,
            "type": (kind_ar, kind_en), "d_ar": d_ar, "d_en": d_en}


L = "03-courses-%s-lessons-%s"
LAB = "03-courses-02-build-labs-%s"
FW = "02-saudi-market-knowledge-framework-%s"
VIDEOS = PG("index.html#h-videos", "index.en.html#h-videos", "أربعة فيديوهات قصيرة: من الفرصة إلى المشروع", "Four short videos: from opportunity to venture",
            "فيديو", "Video", "الفيديو الأول عن الفرصة في المملكة، والثاني عن الفرق بين المحادث الآلي والوكيل الذكي.",
            "Video 1 covers the opportunity in the Kingdom; video 2 the difference between a chatbot and an agent.")
SCORER = PG("tools.html#opportunity", "tools.en.html#opportunity", "مقيّم الفرص في المتصفح", "Opportunity scorer in the browser",
            "أداة في المتصفح", "Browser tool", "يقارن الأعمال المرشحة بدرجة موزونة، ويُظهر أضعف معيار في المرشح المختار. لا يُرسل ما تدخله.",
            "Compares candidate workflows with a weighted score and shows the weakest criterion of the one you choose. Nothing you enter is sent.")
RETURN = PG("tools.html#return", "tools.en.html#return", "حاسبة العائد عند العميل", "Customer return calculator",
            "حاسبة", "Calculator", "تقدير أولي للوفر من عدد المهام ودقائق كل منها.", "A first estimate of the saving from task counts and minutes per task.")
CASES = PG("cases.html", "cases.en.html", "الحالات بحسب المشكلة التجارية", "Cases by business problem", "دراسات حالة", "Case studies",
           "ابدأ من المشكلة التي تعرفها في منشأتك، ولكل حالة وسم بنوع الدليل الذي وراءها.",
           "Start from the problem you recognize in your business; every case is labelled with the kind of evidence behind it.")
WORKSHOP = PG("pages/08-community/adoption-kit.html#جلسة-الـ90-دقيقة-من-الفكرة-إلى-أول-دليل", "pages/08-community/adoption-kit.html#جلسة-الـ90-دقيقة-من-الفكرة-إلى-أول-دليل",
              "جلسة الـ90 دقيقة: من الفكرة إلى أول دليل", "The 90-minute session: from idea to first evidence", "خطة جلسة", "Session plan",
              "خطة بالدقائق لمدرّب أو مركز ريادة مع مجموعة من المؤسسين. لم تُعقد بعد في أي جهة.",
              "A minute-by-minute plan for a trainer or entrepreneurship centre with a group of founders. Not yet held anywhere.")
PACKAGE = PG("pages/08-community/institutional-adoption-package.html", "pages/08-community/institutional-adoption-package.html#english",
             "حقيبة التبنّي المؤسسي", "Institutional adoption package", "حقيبة للجهات", "Package for institutions",
             "تعريف في صفحة، ووصف المسارات الثلاثة، وعشر نقاط للتعريف بالمرجع، وبرنامج تمهيدي مقترح في أربعة أسابيع، وإرشادات الميسّر.",
             "A one-page introduction, the three pathways, ten points for introducing the reference, a suggested four-week introductory programme and facilitator guidance.")
FIRST_HOUR = PG("first-hour.html", "first-hour.en.html", "أول 60 دقيقة لك في المرجع", "Your first 60 minutes", "تجربة موجَّهة", "Guided experience",
                "أربع خطوات تخرج منها بمشكلة محددة، وتصور أولي لحل، وخطوة تالية واضحة.",
                "Four steps that leave you with a defined problem, a first solution concept and a clear next step.")
INSTITUTIONS = PG("institutions.html", "institutions.en.html", "للجامعات والجهات", "For universities and organizations", "صفحة الجهات", "Institutions page",
                  "كيف تستخدم جهتك موارد المرجع القائمة مع مجتمعها.", "How your organization can use the reference's existing resources with its community.")

# ---------------------------------------------------------------- the three pathways
# Each step: (Arabic title, English title, [references], optional gap note pair).
PATHWAYS = [
    {"id": "explore", "ar": "أريد أن أستكشف", "en": "I want to explore",
     "who_ar": "للمبتدئين، ولمن يطمح إلى ريادة الأعمال، وللطلاب، ولأصحاب الخبرة المهنية الذين يستطلعون فرص الذكاء الاصطناعي.",
     "who_en": "For beginners, aspiring entrepreneurs, students, and business professionals exploring AI opportunities.",
     "goal_ar": "تعرف ما الوكيل الذكي وما ليس وكيلاً، وأين تقع الفرص في السوق السعودي، وكيف تتحول مشكلة متكررة إلى مشروع.",
     "goal_en": "Know what an AI agent is and is not, where the opportunities lie in the Saudi market, and how a recurring problem becomes a venture.",
     "steps": [
         ("افهم الذكاء الاصطناعي القائم على الوكلاء", "Understand agentic AI",
          [L % ("01-opportunity", "1-1-from-chatbots-to-agents"), L % ("01-opportunity", "1-2-agent-native-business"), VIDEOS], None),
         ("اكتشف فرص الأعمال", "Discover business opportunities",
          [G["g1"], L % ("01-opportunity", "1-3-where-to-look"), FW % "11-market-intelligence-sectors-and-opportunities"], None),
         ("حدّد مشكلة تجارية تستحق الحل", "Identify a business problem worth solving",
          [L % ("01-opportunity", "1-4-workflow-shadowing"), G["discovery"], SCORER], None),
         ("تعرّف إلى منظومة الذكاء الاصطناعي في المملكة", "Understand the Saudi AI ecosystem",
          [FW % "11-market-intelligence-saudi-agentic-ai-landscape", FW % "06-funding-investment-startup-ecosystem", G["hub"]], None),
         ("استعرض نماذج الأعمال الممكنة", "Explore potential business models",
          [L % ("03-launch", "3-2-business-models-for-agentic-ventures"), "04-entrepreneur-toolkit-05-ai-business-model-canvas", G["startups"]], None),
         ("أتقن المفاهيم الريادية الأساسية", "Learn essential entrepreneurial concepts",
          ["03-courses-founder-planning-guide", G["closer"], G["mom"], "09-methodology-library-cards-lean-startup"],
          ("ما في المرجع يخص المشاريع القائمة على الوكلاء، وليس فيه مدخل عام إلى ريادة الأعمال لمن لم يسبق له أي اطلاع عليها. سُجّلت هذه الفجوة للمراجعة ولم يُكتب لها محتوى جديد.",
           "The reference covers agentic ventures specifically; it has no general primer on entrepreneurship for someone entirely new to it. The gap is recorded for review; no new content was written to fill it.")),
     ],
     "journeys": ["idea", "problem", "opportunity"], "wins": ["validate", "interview"], "course": G["c1"]},
    {"id": "build", "ar": "أريد أن أبني", "en": "I want to build",
     "who_ar": "للمطورين، والمؤسسين التقنيين، وممارسي الذكاء الاصطناعي، والطلاب الراغبين في بناء حلول بالذكاء الاصطناعي.",
     "who_en": "For developers, technical founders, AI practitioners, and students who want to build AI solutions.",
     "goal_ar": "تشغّل وكيلاً على جهازك، ثم تصمم وكيلك لعمل حقيقي، وتختبره وتقيّمه قبل أن تعرضه على أحد.",
     "goal_en": "Run an agent on your own computer, then design your own for real work, and test and evaluate it before showing it to anyone.",
     "steps": [
         ("افهم مكوّنات الوكيل الذكي", "Understand AI agents",
          [L % ("02-build", "2-1-agent-anatomy"), G["g3"]], None),
         ("استعرض أدوات التطوير المتاحة", "Explore the existing development tools",
          ["05-agentic-ai-lab-agent-templates-workflows-readme", G["n8n"], "05-agentic-ai-lab-arabic-models", L % ("02-build", "2-4-choosing-a-model")], None),
         ("تعلّم معماريات الوكلاء", "Learn agent architectures",
          [L % ("02-build", "2-3-tools-and-integrations"), L % ("02-build", "2-7-from-one-agent-to-several"), LAB % "lab-2-7-one-agent-or-several"], None),
         ("طبّق في المختبرات العملية", "Use the practical labs",
          [LAB % "lab-2-1-design-sheet", LAB % "lab-2-2-context-and-glossary", LAB % "lab-2-3-tools-and-contracts"], None),
         ("ابنِ نموذجاً أولياً", "Build a prototype",
          [G["wa"], v("mvp"), G["venture"]], None),
         ("اختبر وكيلك وقيّمه", "Test and evaluate your agent",
          [G["g7"], LAB % "lab-2-5-evaluation-baseline", G["r6"], v("quality"), "05-agentic-ai-lab-exercises-r7-agent-red-teaming"], None),
         ("استعدّ للتشغيل", "Understand deployment considerations",
          [G["g8"], v("infra"), LAB % "lab-2-6-guardrails", L % ("04-scale-and-govern", "4-2-monitoring-quality-and-cost"),
           FW % "04-cybersecurity-cybersecurity-for-agentic-startups"],
          ("كل ما في المرجع من قوالب ووكلاء مختبَر على بيانات مختلقة، ولم يعمل أي منه في منشأة حقيقية بعد. موارد هذه الخطوة تصف ما يُحسب ويُضبط ويُراقب قبل التشغيل، وليست تجربة تشغيل موثّقة.",
           "Every template and agent in the reference is tested on invented data; none has yet run in a real business. The resources in this step describe what to cost, constrain and monitor before deployment; they are not a documented deployment.")),
     ],
     "journeys": ["build"], "wins": ["first-agent"], "course": G["c2"]},
    {"id": "launch", "ar": "أريد أن أُطلق مشروعاً أو أطوّر منشأة قائمة", "en": "I want to launch or transform a business",
     "who_ar": "لرواد الأعمال، ومؤسسي الشركات الناشئة، وأصحاب المنشآت الصغيرة والمتوسطة، ومديري الأعمال، والمستشارين.",
     "who_en": "For entrepreneurs, startup founders, SME owners, business managers, and consultants.",
     "goal_ar": "تنتقل من فرصة محددة إلى نموذج عمل وسعر تعرف أساسه، وتعرف ما يلزمك نظامياً في المملكة، وكيف يدخل الوكيل منشأة قائمة دون أن يعطّلها.",
     "goal_en": "Move from a defined opportunity to a business model and a price you can justify, know what Saudi regulation requires of you, and bring an agent into an existing business without disrupting it.",
     "steps": [
         ("حدّد الفرصة التجارية", "Identify the commercial opportunity",
          [G["g2"], G["g1"], G["assess"]], None),
         ("تحقّق من المشكلة", "Validate the business problem",
          [v("discovery"), G["discovery"], G["r1"]], None),
         ("صمّم نموذج العمل", "Develop the business model",
          [L % ("03-launch", "3-2-business-models-for-agentic-ventures"), "04-entrepreneur-toolkit-05-ai-business-model-canvas", v("pricing")], None),
         ("افهم عملاءك وسوقك", "Understand customers and markets",
          [v("market"), G["g10"], G["ten"]], None),
         ("قدّر التكاليف", "Estimate costs",
          [G["g5"], "04-entrepreneur-toolkit-cost-per-resolved-task", v("infra"), v("forecast")], None),
         ("اعرف ما يلزمك نظامياً في المملكة", "Understand Saudi regulations",
          [G["g4"], G["checklist"], FW % "regulatory-register", v("compliance")],
          ("ملخصات تعليمية وليست رأياً نظامياً أو ضريبياً. لم يراجعها محامٍ ولا مستشار ضريبي حتى الآن، وإن خالف النص الرسمي ما هنا فالعبرة بالنص الرسمي.",
           "Educational summaries, not legal or tax advice. No lawyer or tax adviser has reviewed them yet; where the official text differs, the official text governs.")),
         ("طوّر الحل", "Develop the solution",
          [G["mvp"], v("build-buy"), G["venture"]], None),
         ("أدخل الوكيل في منشأة قائمة", "Implement AI in an existing business",
          [G["g8"], G["oversight"], v("pilot"), G["terms"]], None),
     ],
     "journeys": ["customer", "scale"], "wins": ["agent-opportunity", "potential", "pilot"], "course": G["c3"]},
]

# ---------------------------------------------------------------- audience routes: curated orders of existing resources
ROUTES = [
    {"id": "entrepreneur", "ar": "رائد أعمال يبدأ في الذكاء الاصطناعي", "en": "Aspiring AI entrepreneur", "pathway": "explore",
     "d_ar": "من أول ساعة إلى مقابلات عملاء مسجّلة تعرف منها هل المشكلة حقيقية.",
     "d_en": "From a first hour to logged customer interviews that tell you whether the problem is real.",
     "refs": [FIRST_HOUR, G["g1"], G["discovery"], v("discovery"), G["c1"]]},
    {"id": "sme", "ar": "صاحب منشأة يبحث عن فرص الأتمتة", "en": "SME owner seeking automation opportunities", "pathway": "launch",
     "d_ar": "من حصر الأعمال المتكررة إلى عمل مرشح بحدود مكتوبة، ثم طريقة إدخاله في سير العمل.",
     "d_en": "From listing recurring work to one candidate with written limits, then how to bring it into the workflow.",
     "refs": [G["g2"], SCORER, RETURN, G["oversight"], CASES, G["g8"]]},
    {"id": "developer", "ar": "مطوّر يبني أول وكيل ذكي", "en": "Developer building a first AI agent", "pathway": "build",
     "d_ar": "من وكيل يعمل على جهازك دون مفتاح API إلى وكيل تصممه أنت وتقيّمه.",
     "d_en": "From an agent running on your machine without an API key to one you design and evaluate yourself.",
     "refs": [G["g3"], LAB % "lab-2-1-design-sheet", G["wa"], G["g7"], G["venture"]]},
    {"id": "student", "ar": "طالب جامعي", "en": "University student", "pathway": "explore",
     "d_ar": "من المفاهيم إلى مقرر كامل ومختبر وتمرين يُسلَّم ويُفحص.",
     "d_en": "From the concepts to a full course, a lab and an exercise that is handed in and checked.",
     "refs": [L % ("01-opportunity", "1-1-from-chatbots-to-agents"), "03-courses-learner-guide", G["c1"], LAB % "lab-2-1-design-sheet",
              "05-agentic-ai-lab-exercises-a3-sourced-case"]},
    {"id": "educator", "ar": "أستاذ أو مدرّب", "en": "Educator or trainer", "pathway": "",
     "d_ar": "ما تحتاج إليه لتقديم المحتوى القائم لمجموعة: الدليل، والخطط، ومعيار التقييم.",
     "d_en": "What you need to deliver the existing material to a group: the guide, the plans and the assessment standard.",
     "refs": ["03-courses-trainer-guide", "01-academy-instructor-kit-readme", "journey-session-plan", "03-courses-assessment-standard", WORKSHOP, PACKAGE]},
]

# ---------------------------------------------------------------- your first 60 minutes
# minutes: the suggested budget for the step. basis: where an existing resource states a time, and where none does.
FIRST = [
    {"id": "understand", "minutes": 10, "ar": "افهم الفرصة", "en": "Understand the opportunity",
     "do_ar": "شاهد الفيديو الأول والثاني، ثم اقرأ مطلع الدرس الأول إلى نهاية جدول الأنواع الأربعة، من المحادث الآلي إلى الوكيل.",
     "do_en": "Watch videos 1 and 2, then read the opening of the first lesson to the end of its table of four types, from chatbot to agent.",
     "refs": [VIDEOS, L % ("01-opportunity", "1-1-from-chatbots-to-agents")],
     "out_ar": "تعرف الفرق بين نموذج يجيب ووكيل ينفّذ، ولماذا يهم ذلك منشأة في المملكة.",
     "out_en": "You can tell a model that answers from an agent that acts, and why that matters to a business in the Kingdom.",
     "basis_ar": "مدة الفيديوين معلنة (1:36 و1:31). لا يذكر الدرس مدة لقراءته؛ ونشاطه الكامل (40 دقيقة) خارج هذه الساعة.",
     "basis_en": "The two videos state their length (1:36 and 1:31). The lesson states no reading time; its full activity (40 minutes) is outside this hour.",
     "flag": False},
    {"id": "problem", "minutes": 15, "ar": "حدّد مشكلة تجارية", "en": "Identify a business problem",
     "do_ar": "اكتب عملين متكررين مرشحين، في منشأتك أو في قطاع تعرف منشآته بأسمائها، ثم قيّمهما في مقيّم الفرص. خذ المرشح الأعلى درجة، واكتب أضعف معاييره.",
     "do_en": "Write two recurring candidate workflows, in your own business or in a sector whose businesses you know by name, then score them in the opportunity scorer. Take the higher-scoring one and note its weakest criterion.",
     "refs": [SCORER, G["g1"], G["g2"]],
     "out_ar": "مشكلة تجارية واحدة محددة، وأضعف ما فيها: أي ما يجب أن تثبته أولاً.",
     "out_en": "One defined business problem, and its weakest point: what you must prove first.",
     "basis_ar": "الدليل الأول يخصص 20 دقيقة لتقييم ثلاثة مرشحين؛ وهنا مرشحان في 15 دقيقة.",
     "basis_en": "Guide 1 allows 20 minutes to score three candidates; here it is two candidates in 15 minutes.",
     "flag": False},
    {"id": "solution", "minutes": 20, "ar": "استكشف حلاً عملياً", "en": "Explore a practical solution",
     "do_ar": "أجب عن أسئلة أداة «وكيل أم أتمتة؟» للمشكلة التي اخترتها، ثم تصفّح المشروع المرجعي لترى كيف يبدو حل كامل لمشكلة مشابهة: من المشكلة إلى الوكيل إلى خطة التجربة.",
     "do_en": "Answer the Agent vs Automation tool for the problem you chose, then browse the reference venture to see what a complete solution to a similar problem looks like: from the problem to the agent to the pilot plan.",
     "refs": [v("agent-fit"), G["venture"], "05-agentic-ai-lab-agent-templates-workflows-readme"],
     "out_ar": "تصور أولي للحل: هل تحتاج مشكلتك إلى وكيل أم إلى أتمتة أبسط، وما الذي سيفعله الحل وما الذي لن يفعله.",
     "out_en": "A first solution concept: whether your problem needs an agent or simpler automation, and what the solution will and will not do.",
     "basis_ar": "الأداة تذكر خمس دقائق. المشروع المرجعي لا يذكر مدة لتصفّحه، وهو مختلق للتعليم ومُعلَن ذلك.",
     "basis_en": "The tool states five minutes. The reference venture states no browsing time; it is invented for teaching and labelled so.",
     "flag": False},
    {"id": "plan", "minutes": 15, "ar": "ضع خطة خطوتك التالية", "en": "Create your next-step plan",
     "do_ar": "اختر من المسارات الثلاثة ما يطابق ما خرجت به: إن كان عليك أن تثبت المشكلة فمسار الاستكشاف، وإن كان عليك أن تجرّب الحل فمسار البناء، وإن كانت لديك منشأة أو عميل فمسار الإطلاق. ثم افتح الإنجاز السريع الذي يقترحه مسارك، واكتب موعداً لتنفيذه.",
     "do_en": "Pick the pathway that matches what you now hold: Explore if you must prove the problem, Build if you must try the solution, Launch if you have a business or a customer. Then open the quick win your pathway suggests and write down when you will do it.",
     "refs": [PG("pathways.html", "pathways.en.html", "المسارات الثلاثة", "The three pathways", "مسارات", "Pathways"),
              PG("quick-wins.html", "quick-wins.en.html", "إنجازات عملية سريعة", "Quick wins", "تجارب عملية", "Practical experiences"), G["diagnostic"]],
     "out_ar": "مسار واحد مختار، وخطوة تالية واحدة بموعد.",
     "out_en": "One chosen pathway, and one next step with a date.",
     "basis_ar": "لا يوجد في المرجع مورد واحد يؤدي هذه الخطوة في 15 دقيقة. أقرب مورد هو تشخيص الجاهزية، ومدته المعلنة نحو عشرين دقيقة، فعُرض هنا خياراً لمن يتسع وقته.",
     "basis_en": "No single existing resource does this step in 15 minutes. The nearest is the readiness diagnostic, whose stated time is about twenty minutes, so it is offered here as an option for those with more time.",
     "flag": True},
]

# ---------------------------------------------------------------- for institutions: delivery models
# status: "existing" = the plan is already written in the reference; "suggested" = assembled here from existing resources.
# No model has been delivered at any institution, and the page says so.
MODELS = [
    {"ar": "جلسة تعريفية في 60 دقيقة", "en": "A 60-minute introduction", "status": "suggested", "ref": FIRST_HOUR,
     "d_ar": "ميسّر يقود مجموعة في الخطوات الأربع لصفحة «أول 60 دقيقة». تصلح لقاءً أول أو فقرة ضمن فعالية.",
     "d_en": "A facilitator takes a group through the four steps of the first-60-minutes page. Suits a first meeting or a slot within an event."},
    {"ar": "ورشة في 90 دقيقة", "en": "A 90-minute workshop", "status": "existing", "ref": WORKSHOP,
     "d_ar": "من الفكرة إلى أول دليل: يخرج كل مشارك وقد أرسل ثلاثة طلبات مقابلة حقيقية.",
     "d_en": "From idea to first evidence: every participant leaves having sent three real interview requests."},
    {"ar": "برنامج تمهيدي في أربعة أسابيع", "en": "A four-week introductory programme", "status": "suggested", "ref": PACKAGE,
     "d_ar": "أسبوع للاستكشاف، وأسبوع للتحقق، وأسبوع للبناء، وأسبوع للاقتصاديات والخطوة التالية، من موارد قائمة كلها.",
     "d_en": "A week each for exploring, validating, building, and economics and next steps, all from existing resources."},
    {"ar": "رحلة المشروع في اثني عشر أسبوعاً", "en": "The twelve-week venture journey", "status": "existing", "ref": "journey-session-plan",
     "d_ar": "اثنتا عشرة جلسة في أربع مراحل، يُقاس التقدم فيها عند ثلاث بوابات اجتياز تُعبَر بالدليل.",
     "d_en": "Twelve sessions in four stages, with progress measured at three gates passed on evidence."},
    {"ar": "فصل دراسي في خمسة عشر أسبوعاً", "en": "A fifteen-week semester", "status": "existing", "ref": "01-academy-instructor-kit-readme",
     "d_ar": "المقررات الأربعة في فصل واحد أو فصلين، بخطط الجلسات ونماذج التقييم.",
     "d_en": "The four courses in one semester or two, with session plans and assessment forms."},
    {"ar": "إحالة إلى مورد بعينه", "en": "Pointing to one specific resource", "status": "suggested",
     "ref": PG("explore.html", "explore.en.html", "مكتبة الموارد", "Resource library", "مكتبة", "Library"),
     "d_ar": "لكل مورد صفحته ورابطه الثابت. ضع في بوابتك أو رسالتك رابط المورد الذي يخدم جمهورك، دون أن تعرّف بالمرجع كله.",
     "d_en": "Every resource has its own page and stable link. Put the one that serves your audience in your portal or message, without introducing the whole reference."},
]

TRAINER_REFS = ["03-courses-trainer-guide", "01-academy-instructor-kit-readme", "03-courses-assessment-standard", "01-academy-competency-framework",
                "03-courses-learner-guide", PACKAGE]

# ---------------------------------------------------------------- for institutions: ten points for introducing the reference
# The outline a person uses to introduce the reference to an institution in about a quarter of an hour. It is a section
# of the institutions page to point at (institutions.html#present), not a slide deck. Each point names the page to show.
SOURCES_A1 = PG("pages/SOURCES.html", "pages/SOURCES.html", "سجل المصادر، البند A1", "Source register, entry A1", "سجل", "Register")
ABOUT = PG("pages/START-HERE.html", "pages/START-HERE.html", "عن المرجع", "About the reference", "صفحة", "Page")
GOVERNANCE = PG("pages/ecosystem/governance.html", "pages/ecosystem/governance.html", "الحوكمة ومستويات الدليل", "Governance and evidence levels", "صفحة", "Page")
HOME = PG("index.html", "index.en.html", "الصفحة الرئيسية", "Home page", "صفحة", "Page")
PATHS = PG("pathways.html", "pathways.en.html", "المسارات الثلاثة", "The three pathways", "مسارات", "Pathways")
TALK = [
    ("ما المرجع في جملة", "The reference in one sentence",
     "مرجع مفتوح ومجاني، محتواه باللغة العربية أساساً، لبناء مشاريع بالذكاء الاصطناعي القائم على الوكلاء في المملكة.",
     "An open, free, Arabic-first reference for building agentic AI businesses in Saudi Arabia.", HOME),
    ("لماذا الآن", "Why now",
     "نسبة المنشآت التي استخدمت الذكاء الاصطناعي في المملكة عام 2025، بمصدرها وتاريخ التحقق منها.",
     "The share of Saudi establishments that used AI in 2025, with its source and check date.", SOURCES_A1),
    ("ما هو وما ليس هو", "What it is and is not",
     "مبادرة شخصية مستقلة؛ ليست جهة حكومية، ولا تحمل اعتماد أي جهة.",
     "An independent personal initiative; not a government entity, and it carries no organization's accreditation.", ABOUT),
    ("المسارات الثلاثة", "The three pathways",
     "استكشف، ابنِ، أطلق: مدخل المتعلم بحسب ما يريد إنجازه.",
     "Explore, build, launch: the learner's way in, by what they want to get done.", PATHS),
    ("عرض حي", "A live demonstration",
     "افتح مقيّم الفرص وقيّم عملين مرشحين أمام الحضور، كما في الخطوة الثانية من «أول 60 دقيقة».",
     "Open the opportunity scorer and score two candidate workflows in front of the room, as in step two of the first 60 minutes.", SCORER),
    ("ما المتاح للمدرّس", "What exists for the instructor",
     "المقررات الأربعة، ودليل المدرب، وحقيبة المدرّس، ومعيار التقييم.",
     "The four courses, the trainer guide, the instructor kit and the assessment standard.", "03-courses-trainer-guide"),
    ("نماذج التطبيق", "Delivery models",
     "من جلسة في ساعة إلى فصل دراسي؛ تختار الجهة ما يناسبها.",
     "From a one-hour session to a semester; the organization picks what fits.", PG("institutions.html#models", "institutions.en.html#models", "نماذج تطبيق", "Delivery models", "قسم", "Section")),
    ("الشفافية", "Transparency",
     "لكل مورد مستوى دليل معلن، وما لم يُختبر مكتوب أنه لم يُختبر.",
     "Every resource states its evidence level, and what is untested is labelled untested.", GOVERNANCE),
    ("ما نطلبه منكم", "What we ask of you",
     "جرّبوا نموذجاً واحداً، وأخبرونا بما حدث أعداداً دون أسماء.",
     "Try one model, and tell us what happened as counts without names.", PACKAGE),
    ("الخطوة التالية", "The next step",
     "موعد لجلسة أولى، ومن يقودها، وأي مورد تبدأ به.",
     "A date for a first session, who leads it, and which resource it starts with.", FIRST_HOUR),
]
