# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The vocabulary of the resource catalog: pillars, audiences, questions, stages, evidence levels,
and the hand-written descriptions of the tools. Read by tools/build_catalog.py and tools/build_site.py.

Everything a visitor filters by is defined here once. Edit this file, then run
    python3 tools/build_catalog.py
"""

# The eight pillars. Each points to the hub page that already existed before the repositioning:
# no folder was moved, so every old address still works (ecosystem/migration.md).
PILLARS = [
    ("knowledge", "قاعدة المعرفة", "Knowledge base", "knowledge/README.md",
     "دروس المقررات الثمانية والعشرون مرتبةً بحسب الموضوع، تُقرأ منفردة دون اتباع المنهج كاملاً.",
     "The 28 course lessons arranged by topic, each readable on its own without following the whole curriculum."),
    ("saudi", "إطار المعرفة بالسوق السعودي", "Saudi market and regulatory framework", "02-saudi-market-knowledge-framework/README.md",
     "اثنا عشر مجالاً من التأسيس إلى المشتريات الحكومية، لكل معلومة فيها مصدر رسمي وتاريخ تحقق.",
     "Twelve domains from company formation to government procurement, each fact with an official source and a verification date."),
    ("toolkit", "حقيبة المؤسس", "Entrepreneur's toolkit", "04-entrepreneur-toolkit/README.md",
     "قوالب ثنائية اللغة، وحاسبات، ووكلاء للمؤسس، وأدوات امتثال، تُستخدم كلٌّ منها وحدها.",
     "Bilingual templates, calculators, founder agents and compliance tools, each usable on its own."),
    ("lab", "مختبر الهندسة والتطبيق", "Engineering and implementation lab", "05-agentic-ai-lab/README.md",
     "مختبرات بناء الوكلاء، وقوالب سير عمل قابلة للاستيراد، وتمارين، ومشروع مرجعي يعمل من أوله إلى آخره.",
     "Agent-building labs, importable workflow templates, exercises, and a reference venture that runs end to end."),
    ("cases", "دراسات الحالة", "Business and market cases", "06-case-studies/README.md",
     "حالات تشغيل سعودية وعالمية من مصادر منشورة، وشركات تبني الوكلاء، مع مستوى الدليل في كل حالة.",
     "Saudi and global operating cases from published sources, and companies building agents, each with its evidence level."),
    ("methods", "مكتبة المنهجيات والنماذج", "Methodology and framework library", "library.html",
     "بطاقة موحّدة لكل منهجية: ما هي، ومتى تُستخدم، وكيف تُطبَّق، وأخطاؤها الشائعة، وقالبها.",
     "One standard card per method: what it is, when to use it, how to apply it, common mistakes, and its template."),
    ("academy", "الأكاديمية ومسارات التعلّم", "Academy and learning pathways", "03-courses/README.md",
     "أربعة مقررات، ومسارات تعلّم، وحقيبة المدرّس، ورحلة المشروع ذات الأسابيع الاثني عشر لمن يريد مساراً موجَّهاً.",
     "Four courses, learning pathways, the instructor kit, and the optional 12-week venture journey."),
    ("community", "الفرص والمجتمع", "Opportunities and community", "08-community/README.md",
     "منصة الفرص، وتحدي ريادة الأعمال، وسجل الأثر، وطرق المساهمة. المنصة فارغة والتحدي لم يُفتح بعد.",
     "The opportunity exchange, the venture challenge, the impact ledger and ways to contribute. The exchange is empty and the challenge has not opened."),
]

# Who visits. Each audience is an entry point into the same catalog (explore.html?aud=<id>), not a separate site.
AUDIENCES = [
    ("founder", "رائد أعمال في بدايته", "Aspiring entrepreneur", "يكتشف فرصة ويتحقق منها", "Discover and validate an opportunity", "opportunity"),
    ("startup", "مؤسس شركة ناشئة", "Startup founder", "يبني منتجاً وكيلياً ويبيعه", "Build and sell an agentic AI product", "sell"),
    ("sme", "صاحب منشأة صغيرة أو متوسطة", "SME owner", "يحدد أعمالاً متكررة يتولاها وكيل", "Find workflows an agent can take on", "sme"),
    ("developer", "مطوّر", "Developer", "يصمم الوكلاء ويبنيها ويقيّمها ويشغّلها", "Design, build, evaluate and deploy agents", "first-agent"),
    ("student", "طالب", "Student", "يتعلم ويبني قدرات عملية", "Learn and build practical skills", "first-agent"),
    ("researcher", "باحث", "Researcher", "يطّلع على المنهجيات والحالات والمراجع", "Methods, cases and references", "cases"),
    ("consultant", "مستشار", "Consultant", "يستخدم أطر التقييم والأدوات العملية", "Assessment frameworks and practical tools", "sme"),
    ("incubator", "حاضنة أو مسرّعة أعمال", "Incubator or accelerator", "يدعم المشاريع في محفظته", "Support the ventures in a portfolio", "company"),
    ("trainer", "مدرّب أو جهة تعليمية", "Trainer or institution", "يعتمد المنهج المنظم في التدريب", "Adopt the structured curriculum", None),
    ("investor", "مستثمر", "Investor", "يفهم الفرص وسوق الوكلاء", "Understand opportunities and the agent market", "cases"),
]

# The practical questions. Each has a guide in guides/ that routes to existing resources; none adds new curriculum.
TASKS = [
    ("opportunity", "guides/01-discover-and-validate-an-opportunity.md",
     "لديّ فكرة مشروع: كيف أكتشف الفرصة وأتحقق منها؟", "I have an idea: how do I find and validate the opportunity?"),
    ("sme", "guides/02-agentic-ai-in-your-business.md",
     "أملك منشأة: أين يفيدني الوكيل الذكي؟", "I run a business: where can an agent help?"),
    ("first-agent", "guides/03-build-your-first-agent.md",
     "أريد بناء أول وكيل ذكي", "I want to build my first agent"),
    ("regulations", "guides/04-saudi-regulations-for-ai-founders.md",
     "ما الأنظمة التي تنطبق على مشروعي في المملكة؟", "Which Saudi regulations apply to my venture?"),
    ("economics", "guides/05-price-an-agent-and-estimate-economics.md",
     "كم تكلّف خدمة الوكيل، وبكم أبيعها؟", "What does an agent cost to run, and what should I charge?"),
    ("company", "guides/06-start-an-ai-native-company.md",
     "أريد تأسيس شركة قائمة على الوكلاء وتمويلها", "I want to found and fund an agent-native company"),
    ("evaluate", "guides/07-evaluate-an-agent-before-deployment.md",
     "كيف أقيّم وكيلاً قبل تشغيله؟", "How do I evaluate an agent before deploying it?"),
    ("integrate", "guides/08-integrate-an-agent-into-a-workflow.md",
     "كيف أُدخل وكيلاً في سير عمل قائم؟", "How do I put an agent into an existing workflow?"),
    ("cases", "guides/09-saudi-agentic-ai-cases.md",
     "أبحث عن حالات وشركات سعودية", "I am looking for Saudi cases and companies"),
    ("sell", "guides/10-take-an-agentic-product-to-market.md",
     "كيف أبيع منتجي الوكيلي لأول عملائه؟", "How do I sell my agentic product to its first customers?"),
]

STAGES = [
    ("discover", "اكتشف", "Discover"),
    ("validate", "تحقّق", "Validate"),
    ("build", "ابنِ", "Build"),
    ("commercialise", "سوّق", "Commercialise"),
    ("operate", "شغّل", "Operate"),
    ("scale", "توسّع", "Scale"),
]

# Evidence levels (Principle 6). Only the first two are reached by anything in the repository today;
# the rest are listed so that the gap stays visible. Never raise a level without the evidence named here.
EVIDENCE = [
    ("documented", "موثّق", "Documented", "منشور ومكتوب، ولم يُختبر آلياً.", "Published and written; no automated test."),
    ("tested", "مختبَر تقنياً", "Technically tested", "تشغّله اختبارات آلية في المستودع أو تشغيلات مسجَّلة، على بيانات مختلقة.",
     "Run by automated tests in the repository or recorded runs, on invented data."),
    ("reviewed", "راجعه مختص", "Specialist reviewed", "راجعه محامٍ أو مستشار ضريبي أو مختص أمني، باسمه وتاريخه.",
     "Reviewed by a named lawyer, tax adviser or security specialist, with a date."),
    ("user-tested", "جُرِّب مع مستخدمين", "Tested with users", "استخدمه متعلمون أو مؤسسون حقيقيون، ووُثّقت النتيجة.",
     "Used by real learners or founders, with the result recorded."),
    ("deployed", "جُرِّب في منشأة", "Piloted in a business", "جُرِّب في منشأة حقيقية بوضع الظل أو بتقييم مضبوط، بتقرير تجربة.",
     "Piloted in a real business, in shadow mode or a controlled evaluation, with a pilot report."),
    ("commercial", "نتيجة تجارية مثبتة", "Commercial outcome shown", "دفع عميل، أو وفورات تشغيلية مقاسة وموثّقة بخط أساس.",
     "A customer paid, or a saving was measured against a baseline."),
]
REACHED = {"documented", "tested"}  # levels any resource has reached; tests fail if a resource claims another

TYPES = {
    "lesson": ("درس", "Lesson"),
    "course": ("مقرر", "Course"),
    "domain": ("مجال تنظيمي", "Framework domain"),
    "guide-sa": ("دليل سعودي", "Saudi guide"),
    "register": ("سجل مرجعي", "Reference register"),
    "template": ("قالب", "Template"),
    "tool": ("أداة في المتصفح", "Browser tool"),
    "calculator": ("حاسبة", "Calculator"),
    "agent": ("وكيل للمؤسس", "Founder agent"),
    "compliance": ("أداة امتثال", "Compliance tool"),
    "workflow": ("قالب وكيل قابل للتشغيل", "Runnable agent template"),
    "lab": ("مختبر", "Lab"),
    "exercise": ("تمرين", "Exercise"),
    "venture": ("مشروع مرجعي", "Reference venture"),
    "case": ("دراسة حالة", "Case study"),
    "company": ("مرجع شركة", "Company reference"),
    "method": ("بطاقة منهجية", "Method card"),
    "pathway": ("مسار ومورد تدريبي", "Pathway or trainer resource"),
    "programme": ("برنامج ومجتمع", "Programme or community"),
    "question": ("دليل سؤال", "Question guide"),
    "external": ("مورد خارجي موثّق", "Verified external resource"),
}

# The languages a resource can be read in. A Markdown page's language is measured from its text (build_catalog.languages):
# a page counts as Arabic or English when the other script is under 15% of its letters, and as both otherwise.
LANGUAGES = [("ar", "بالعربية", "In Arabic"), ("en", "بالإنجليزية", "In English")]

# Search synonyms beyond the course glossaries: everyday words a founder types for terms the reference uses.
# Used only to widen a search (assets/site/search-core.js), never shown as content.
SEARCH_SYNONYMS = [
    ("زبون", "عميل"), ("زبائن", "عملاء"), ("محل", "متجر"), ("دكان", "متجر"), ("شركة", "منشأة"), ("سعر", "تسعير"),
    ("حجز", "مواعيد"), ("موعد", "مواعيد"), ("فاتورة", "فواتير"), ("ضريبة", "الزكاة والضريبة"), ("تمويل", "funding"),
    ("وكيل", "agent"), ("وكلاء", "agents"), ("متجر إلكتروني", "ecommerce"), ("خدمة العملاء", "customer service"),
    ("واتساب", "whatsapp"), ("مقابلة", "interview"), ("تجربة تشغيلية", "pilot"), ("نظام", "regulation"),
    ("بيانات شخصية", "pdpl"), ("مخزون", "inventory"), ("مستودع", "warehouse"), ("لوجستي", "logistics"), ("توصيل", "delivery"),
]

# Knowledge-base topics: the lessons regrouped by subject. A lesson may sit under two topics.
TOPICS = [
    ("fundamentals", "أساسيات الذكاء الاصطناعي الوكيلي", "Agentic AI fundamentals", ["1-1", "1-2", "2-1"]),
    ("opportunity", "اكتشاف الفرص والمشكلات", "Opportunity and problem discovery", ["1-3", "1-4", "1-5", "1-7"]),
    ("business-model", "نموذج العمل والتسعير واقتصاديات الوحدة", "Business models, pricing and unit economics", ["1-6", "3-2", "3-3"]),
    ("product", "تطوير المنتج الوكيلي", "Agentic product development", ["3-1", "2-8"]),
    ("engineering", "هندسة الوكلاء ومعماريتها", "Agent engineering and architecture", ["2-2", "2-3", "2-4", "2-7"]),
    ("evaluation", "تقييم الوكلاء وموثوقيتها", "Agent evaluation and reliability", ["2-5", "2-8", "4-2"]),
    ("governance", "الأمن والحوكمة والرقابة البشرية", "Security, governance and human oversight", ["2-6", "4-3", "4-4", "3-4"]),
    ("go-to-market", "الوصول إلى السوق والمبيعات والتجارب", "Go-to-market, sales and pilots", ["3-5", "3-6"]),
    ("company", "التأسيس والتشغيل والتوسع", "Setting up, operating and scaling", ["3-7", "4-1", "4-5", "4-6"]),
]

# Hand-written descriptions for the tools: the problem each solves. Keyed by path.
# (problem in Arabic, problem in English, stages, tasks, audiences)
TOOLS = {
    "04-entrepreneur-toolkit/01-startup-idea-canvas.md": ("ضع الفرصة كلها في صفحة واحدة قبل أن تنفق عليها وقتاً.", "Put the whole opportunity on one page before spending time on it.", ["discover"], ["opportunity"], ["founder", "student", "incubator"]),
    "04-entrepreneur-toolkit/02-ai-opportunity-assessment.md": ("حدّد أين يضيف الوكيل قيمة في عمليات منشأة، وبأي درجة.", "Find where an agent adds value in a business's operations, and how much.", ["discover"], ["opportunity", "sme"], ["sme", "consultant", "founder"]),
    "04-entrepreneur-toolkit/03-customer-discovery.md": ("أجرِ مقابلات منظَّمة ووثّق ما تسمعه دليلاً لا انطباعاً.", "Run structured interviews and record what you hear as evidence, not impressions.", ["validate"], ["opportunity"], ["founder", "startup", "student"]),
    "04-entrepreneur-toolkit/04-competitor-benchmark.md": ("قارن البدائل المتاحة للعميل في السوق السعودي، ومنها ألا يفعل شيئاً.", "Compare the alternatives a Saudi customer has, including doing nothing.", ["validate"], ["opportunity", "sell"], ["founder", "startup", "investor"]),
    "04-entrepreneur-toolkit/05-ai-business-model-canvas.md": ("صمّم نموذج العمل حين تكون كل مهمة ينجزها الوكيل ذات تكلفة.", "Design the business model when every task the agent does has a cost.", ["commercialise"], ["economics", "company"], ["startup", "founder", "consultant"]),
    "04-entrepreneur-toolkit/06-unit-economics.md": ("احسب تكلفة المهمة المنجزة قبل أن تسعّر، حتى لا تخسر في كل طلب.", "Work out the cost per resolved task before pricing, so you do not lose money on each request.", ["commercialise"], ["economics"], ["startup", "consultant", "investor"]),
    "04-entrepreneur-toolkit/07-ai-mvp-blueprint.md": ("حدّد ما يفعله الوكيل في المنتج الأولي وما لا يفعله، وأين يتدخل الإنسان.", "Define what the agent does in the first product, what it does not, and where a person steps in.", ["build"], ["first-agent", "integrate"], ["startup", "developer"]),
    "04-entrepreneur-toolkit/08-pitch-deck-outline.md": ("ابنِ عرضاً استثمارياً من اثنتي عشرة شريحة يقوم على الدليل.", "Build a twelve-slide investor deck that rests on evidence.", ["scale"], ["company"], ["startup", "incubator"]),
    "04-entrepreneur-toolkit/09-pilot-and-loi-outline.md": ("حوّل اهتمام العميل إلى عرض تجربة تشغيلية مدفوعة وخطاب نوايا.", "Turn a customer's interest into a paid pilot offer and a letter of intent.", ["commercialise"], ["sell"], ["startup", "founder"]),
    "04-entrepreneur-toolkit/10-founder-context-template.md": ("اكتب سياق مشروعك مرة واحدة ليعمل به مساعدك الذكي ووكلاؤك.", "Write your venture's context once so your assistant and agents can work with it.", ["discover", "build"], ["opportunity", "first-agent"], ["founder", "startup", "sme"]),
    "04-entrepreneur-toolkit/11-first-ten-customers-plan.md": ("قائمة بأسماء، ورسالة أولى، وقمع أسبوعي، وقاعدة قرار للعملاء العشرة الأوائل.", "A named list, a first message, a weekly funnel and a decision rule for the first ten customers.", ["commercialise"], ["sell"], ["startup", "founder"]),
    "04-entrepreneur-toolkit/12-agentic-due-diligence-pack.md": ("ما يفحصه مستثمر أو مشترٍ في منتج وكيلي، ودليل كل بند.", "What an investor or buyer checks in an agentic product, and the evidence for each item.", ["scale"], ["company"], ["investor", "startup", "incubator"]),
    "04-entrepreneur-toolkit/13-hybrid-planning-sheet.md": ("افصل الثابت عمّا يُجرَّب: خريطة الافتراضات، وفرز القرارات، وبوابات القرار.", "Separate what is fixed from what is tried: an assumption map, decision triage and gates.", ["validate", "build"], ["company"], ["startup", "founder"]),
    "04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md": ("ما يُتفق عليه مع العميل في تجربة تشغيلية مدفوعة، وهو ما تسلّمه للمحامي.", "What is agreed with the customer for a paid pilot; the sheet you hand to a lawyer.", ["commercialise"], ["sell", "integrate"], ["startup", "sme"]),
    "04-entrepreneur-toolkit/15-founding-team-sheet.md": ("ما يتفاهم عليه المؤسسون قبل المحامي: الأدوار والوقت وقواعد القرار، بلا حكم نظامي.", "What founders agree before seeing a lawyer: roles, time and decision rules, with no legal statement.", ["validate", "commercialise"], ["company"], ["founder", "startup"]),
    "04-entrepreneur-toolkit/cost_per_resolved_task.py": ("هل تربح في كل مهمة؟ تكلفة المهمة المنجزة وهامشها من أرقامك أنت.", "Do you make money on each task? Cost and margin per resolved task from your own numbers.", ["commercialise"], ["economics"], ["startup", "developer", "consultant"]),
    "04-entrepreneur-toolkit/buyer_return.py": ("ماذا يوفّر العميل فعلاً؟ تكلفة المهمة عليه اليوم ومع خدمتك، بما يبقى على موظفيه.", "What does the customer really save? The task's cost to them today and with your service, counting what stays with their staff.", ["commercialise"], ["economics", "sell", "sme"], ["startup", "sme", "consultant"]),
    "04-entrepreneur-toolkit/first_customers_funnel.py": ("من عدد من تواصلت معهم إلى عدد من يدفعون: أضعف خطوة في قمعك.", "From contacts to paying customers: the weakest step in your funnel.", ["commercialise"], ["sell"], ["startup", "founder"]),
    "04-entrepreneur-toolkit/round_dilution.py": ("كم يبقى لك من الملكية بعد جولات التمويل.", "How much of the company you keep after funding rounds.", ["scale"], ["company"], ["startup", "investor", "incubator"]),
    "02-saudi-market-knowledge-framework/founder-compliance-checklist.md": ("ما يُفحص قبل أن يتعامل وكيلك مع عميل حقيقي في المملكة.", "What to check before your agent deals with a real customer in the Kingdom.", ["build", "operate"], ["regulations"], ["startup", "sme", "consultant"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/agent-oversight-test.md": ("اختبر الإشراف نفسه: هل يُمنع التجاوز، وهل يراه إنسان، وهل تستطيع الإيقاف؟", "Test the oversight itself: is a bypass blocked, does a human see it, and can you stop it?", ["build", "operate"], ["evaluate", "regulations"], ["developer", "consultant", "sme"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/agent-security-assessment.md": ("قيّم أمن الوكيل: صلاحياته وأدواته وما يمكن أن يُستغل فيه.", "Assess the agent's security: its permissions, its tools and what could be abused.", ["build", "operate"], ["regulations", "evaluate"], ["developer", "consultant"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/ai-risk-register.md": ("سجّل مخاطر نظامك الذكي ومالك كل خطر وإجراء الحد منه.", "Record your AI system's risks, each with an owner and a mitigation.", ["operate"], ["regulations", "evaluate"], ["startup", "consultant"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/human-oversight-matrix.md": ("حدّد ما يفعله الوكيل وحده، وما يحتاج موافقة، وما لا يفعله أبداً.", "Decide what the agent does alone, what needs approval, and what it never does.", ["build"], ["integrate", "evaluate"], ["sme", "developer", "consultant"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/pdpl-self-assessment.md": ("قيّم التزامك بنظام حماية البيانات الشخصية قبل جمع أي بيانات.", "Assess your compliance with the Personal Data Protection Law before collecting any data.", ["build"], ["regulations"], ["startup", "sme", "consultant"]),
    "02-saudi-market-knowledge-framework/compliance-toolkit/third-party-provider-assessment.md": ("قيّم مزوّد النموذج أو الخدمة: أين تذهب البيانات، ومن يحتفظ بها.", "Assess a model or service provider: where data goes and who keeps it.", ["build"], ["regulations", "integrate"], ["developer", "sme", "consultant"]),
    "05-agentic-ai-lab/agent-templates/01-whatsapp-customer-service.md": ("وكيل يرد على أسئلة العملاء عبر واتساب ويحيل ما يتجاوز حدوده.", "An agent that answers customer questions on WhatsApp and hands over what exceeds its limits.", ["build"], ["first-agent", "integrate", "sme"], ["sme", "developer", "startup"]),
    "05-agentic-ai-lab/agent-templates/02-booking-assistant.md": ("وكيل يستقبل طلبات الحجز ويقترح المواعيد المتاحة.", "An agent that takes booking requests and offers available slots.", ["build"], ["first-agent", "sme"], ["sme", "developer"]),
    "05-agentic-ai-lab/agent-templates/03-lead-qualification.md": ("وكيل يفرز العملاء المحتملين ويجهّز من يستحق المتابعة.", "An agent that sorts leads and prepares those worth following up.", ["build"], ["first-agent", "sell"], ["sme", "developer", "startup"]),
    "05-agentic-ai-lab/agent-templates/04-invoice-reconciliation.md": ("وكيل يطابق الفواتير بالمدفوعات ويرفع الفروق لمراجعة بشرية.", "An agent that matches invoices to payments and raises differences for human review.", ["build"], ["first-agent", "sme", "integrate"], ["sme", "developer"]),
    "05-agentic-ai-lab/agent-templates/05-tender-summariser.md": ("وكيل يلخّص كراسة المنافسة ويقدّر ملاءمتها للمنشأة.", "An agent that summarises a tender document and assesses its fit for the business.", ["build"], ["first-agent", "sme"], ["sme", "developer", "startup"]),
}

# The founder agents: (number, path, Arabic role, English role, problem in Arabic, problem in English, tasks)
AGENTS = [
    (1, "02-saudi-market-knowledge-framework/founder-agents/README.md", "مرشد الأنظمة السعودية", "Saudi Regulatory Navigator",
     "يدلّك على الأنظمة والجهات المعنية بنشاطك، من مصادرها الرسمية.", "Points you to the regulations and authorities relevant to your activity, from official sources.", ["regulations"]),
    (2, "02-saudi-market-knowledge-framework/founder-agents/02-saudi-startup-advisor.md", "مستشار التأسيس", "Saudi Startup Advisor",
     "يرافقك في خطوات تأسيس المنشأة وتسجيلها.", "Walks you through forming and registering the business.", ["company"]),
    (3, "02-saudi-market-knowledge-framework/founder-agents/03-pdpl-compliance-assistant.md", "مساعد حماية البيانات", "PDPL Compliance Assistant",
     "يراجع تعامل منتجك مع البيانات الشخصية في ضوء النظام.", "Reviews how your product handles personal data under the law.", ["regulations"]),
    (4, "02-saudi-market-knowledge-framework/founder-agents/04-ai-governance-advisor.md", "مستشار حوكمة الذكاء الاصطناعي", "AI Governance Advisor",
     "يساعدك على وضع ضوابط الرقابة والمساءلة لوكيلك.", "Helps you set oversight and accountability controls for your agent.", ["regulations", "evaluate"]),
    (5, "02-saudi-market-knowledge-framework/founder-agents/05-saudi-market-researcher.md", "باحث السوق السعودي", "Saudi Market Researcher",
     "يجمع أدلة السوق من مصادر يمكن التحقق منها.", "Gathers market evidence from verifiable sources.", ["opportunity"]),
    (6, "02-saudi-market-knowledge-framework/founder-agents/06-business-model-designer.md", "مصمم نموذج العمل", "Business Model Designer",
     "يساعدك على صياغة نموذج العمل ومراجعة افتراضاته.", "Helps you draft the business model and challenge its assumptions.", ["economics", "company"]),
    (7, "02-saudi-market-knowledge-framework/founder-agents/07-financial-advisor.md", "المساعد المالي", "Financial Advisor",
     "يبني معك التقديرات المالية من أرقامك أنت.", "Builds financial estimates with you from your own numbers.", ["economics"]),
    (8, "02-saudi-market-knowledge-framework/founder-agents/08-funding-opportunity-finder.md", "باحث فرص التمويل", "Funding Opportunity Finder",
     "يطابق مشروعك ببرامج التمويل الموثّقة في الدليل.", "Matches your venture with the verified programmes in the funding directory.", ["company"]),
    (9, "02-saudi-market-knowledge-framework/founder-agents/09-investor-pitch-coach.md", "مدرب العرض الاستثماري", "Investor Pitch Coach",
     "يراجع عرضك الاستثماري ويطرح أسئلة المستثمر.", "Reviews your pitch and asks an investor's questions.", ["company"]),
    (10, "02-saudi-market-knowledge-framework/founder-agents/10-saudi-ecommerce-advisor.md", "مستشار التجارة الإلكترونية", "Saudi E-commerce Advisor",
     "يوضح متطلبات البيع الإلكتروني في المملكة.", "Explains the requirements for selling online in the Kingdom.", ["regulations", "sell"]),
    (11, "02-saudi-market-knowledge-framework/founder-agents/11-government-tender-assistant.md", "مساعد المنافسات الحكومية", "Government Tender Assistant",
     "يساعدك على قراءة المنافسات الحكومية والاستعداد لها.", "Helps you read government tenders and prepare for them.", ["sell"]),
    (12, "02-saudi-market-knowledge-framework/founder-agents/12-ai-startup-architect.md", "معماري المشروع الوكيلي", "AI Startup Architect",
     "يساعدك على تصميم معمارية الوكيل وحدوده.", "Helps you design the agent's architecture and its limits.", ["first-agent", "integrate"]),
]
