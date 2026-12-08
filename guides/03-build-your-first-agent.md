# أريد بناء أول وكيل ذكي · I want to build my first agent

**الحالة:** دليل توجيهي يربط موارد موجودة، ولا يضيف محتوى تعليمياً جديداً · آخر مراجعة: 3 ديسمبر 2026 · لم يُجرَّب مع مستخدمين

<div dir="rtl">

[أدلة الأسئلة](README.md)

**لمن:** مطوّر، أو طالب، أو مؤسس يريد أن يرى بنفسه كيف يعمل الوكيل، بالبرمجة أو دونها.
**المخرج الرئيس:** وكيل يعمل على جهازك، ومعه ورقة تصميم تحدد مهمته وأدواته وحدوده، ومجموعة اختبار أولى.
**الوقت:** عشر دقائق لتشغيل وكيل جاهز، وأيام لبناء وكيلك أنت.

## ابدأ اليوم: نحو ساعة

لا تحتاج إلى أن تقرأ كل ما في هذا الدليل لتخرج اليوم بشيء ملموس.

1. **شغّل وكيلاً جاهزاً (10 دقائق).** ثبّت Python 3.9 أو أحدث، ثم اتبع [الإعداد والتحقق](../03-courses/02-build/labs/README.md) في مختبرات المقرر 2: أربعة أوامر، بلا مفتاح API وبلا حزم إضافية. وإن كنت لا تبرمج فاستورد قالباً في n8n من [مختبر المسار الأساسي](../03-courses/02-build/labs/lab-n8n-low-code.md).
2. **اختبره برسالة من عندك (15 دقيقة).** أرسل له ثلاث رسائل كما يكتبها عميل حقيقي، منها رسالة فيها طلبان. اكتب ما فعله في كل مرة، وأين أخطأ.
3. **صمّم وكيلك أنت (30 دقيقة).** املأ [ورقة تصميم الوكيل](../03-courses/02-build/labs/lab-2-1-design-sheet.md) لعمل حقيقي تعرفه: المهمة، والأدوات، وما لا يفعله، ومتى يسلّم لإنسان.

**حين تنتهي تملك:** وكيل يعمل على جهازك، وملاحظات أول اختبار، وورقة تصميم لوكيلك.

## ابدأ بتشغيل وكيل جاهز

- **بالبرمجة:** وكيل المقرر 2 المرجعي يعمل بـ Python 3.9 أو أحدث، دون مفتاح API ودون حزم إضافية. الإعداد في [مختبرات المقرر 2](../03-courses/02-build/labs/README.md).
- **دون برمجة:** [القوالب القابلة للتشغيل في n8n](../05-agentic-ai-lab/agent-templates/workflows/README.md) تُستورد كما هي، وتعمل بنموذج محاكى قبل أن تربطها بنموذج حقيقي. ابدأ بـ[مختبر المسار الأساسي في n8n](../03-courses/02-build/labs/lab-n8n-low-code.md).

## ثم ابنِ وكيلك خطوة خطوة

1. **صمّمه قبل أن تبرمجه**: [ورقة تصميم الوكيل](../03-courses/02-build/labs/lab-2-1-design-sheet.md)، و[تشريح الوكيل](../03-courses/02-build/lessons/2-1-agent-anatomy.md)، و[مخطط المنتج الأولي](../04-entrepreneur-toolkit/07-ai-mvp-blueprint.md).
2. **اكتب سياقه بالعربية**: [هندسة السياق بالعربية](../03-courses/02-build/lessons/2-2-context-engineering-in-arabic.md) و[مختبر السياق والمسرد](../03-courses/02-build/labs/lab-2-2-context-and-glossary.md).
3. **أعطه أدوات بعقود واضحة**: [الأدوات والتكاملات](../03-courses/02-build/lessons/2-3-tools-and-integrations.md) و[مختبر الأدوات والعقود](../03-courses/02-build/labs/lab-2-3-tools-and-contracts.md).
4. **اختر النموذج بالقياس، لا بالسمعة**: [اختيار النموذج](../03-courses/02-build/lessons/2-4-choosing-a-model.md)، و[مختبر مقارنة نموذجين](../03-courses/02-build/labs/lab-2-4-comparing-two-models.md)، و[دليل النماذج العربية](../05-agentic-ai-lab/arabic-models.md).
5. **ضع الضوابط والموافقة البشرية**: [الوحدة 2.6](../03-courses/02-build/lessons/2-6-guardrails-and-human-approval.md) و[مختبر الضوابط](../03-courses/02-build/labs/lab-2-6-guardrails.md).
6. **قِسه قبل أن تحسّنه**: انتقل إلى دليل [تقييم الوكيل](07-evaluate-an-agent-before-deployment.md).

## للتعمق

- المنهج كاملاً: [المقرر 2: بناء الوكلاء الأذكياء](../03-courses/02-build/syllabus.md)، و[مثال وكيل استفسارات الطلبات](../03-courses/02-build/examples/worked-example-order-enquiry-agent.md).
- منهجيات: [معمارية الوكيل](../09-methodology-library/cards/agent-architecture.md)، و[بروتوكول سياق النموذج](../09-methodology-library/cards/model-context-protocol.md)، و[التوليد المعزّز بالاسترجاع](../09-methodology-library/cards/retrieval-augmented-generation.md)، و[تنسيق عدة وكلاء](../09-methodology-library/cards/multi-agent-orchestration.md)، و[مصفوفة صلاحيات الأدوات](../09-methodology-library/cards/agent-tool-access-matrix.md).
- تمارين: [R2 حزمة سياق تمر من المدقق](../05-agentic-ai-lab/exercises/r2-context-pack.md) و[B1 رسائل الوكيل بالعربية](../05-agentic-ai-lab/exercises/b1-agent-messages-in-arabic.md).
- مثال كامل: [معمارية المشروع المرجعي](../06-case-studies/reference-ventures/saudi-sme-order-operations/2-architecture/README.md).

## انتبه

- المختبرات تعمل على بيانات مختلقة. وكيل يجتازها لم يُثبت بعد أنه يصلح لرسائل عملاء حقيقيين.
- لا تضع مفاتيح API ولا بيانات عملاء حقيقيين في مستودع عام.

**أدلة قريبة:** [كيف أقيّم وكيلاً قبل تشغيله؟](07-evaluate-an-agent-before-deployment.md) · [كيف أُدخل وكيلاً في سير عمل قائم؟](08-integrate-an-agent-into-a-workflow.md) · [استكشف موارد المطورين](../explore.html?aud=developer)

</div>

## In English

Run a ready agent first: the Course 2 reference agent needs Python 3.9 and no API key; the n8n templates import as they are and start with a simulated model. Then build your own: design sheet, Arabic context, tools with contracts, a model chosen by measurement, guardrails with human approval, and an evaluation set. The labs use invented data. [Resources for developers](../explore.en.html?aud=developer).
