# كيف أُدخل وكيلاً في سير عمل قائم؟ · How do I put an agent into an existing workflow?

**الحالة:** دليل توجيهي يربط موارد موجودة، ولا يضيف محتوى تعليمياً جديداً · آخر مراجعة: 3 ديسمبر 2026 · لم يُجرَّب في منشأة حقيقية

<div dir="rtl">

[أدلة الأسئلة](README.md)

**لمن:** مطوّر أو مستشار يدخل وكيلاً في منشأة تعمل، وصاحب منشأة يريد أن يعرف ما سيتغير في يوم موظفيه.
**المخرج الرئيس:** خريطة لسير العمل قبل الوكيل وبعده، ومصفوفة تحدد من يقرر ماذا، وخطة تشغيل تبدأ بالظل وتنتهي باتفاق تجربة موثّق وموقّع.

## ابدأ اليوم: نحو ساعة

لا تحتاج إلى أن تقرأ كل ما في هذا الدليل لتخرج اليوم بشيء ملموس.

1. **ارسم سير العمل كما هو اليوم (30 دقيقة).** املأ القسمين الثاني والثالث من [قالب خريطة سير العمل](../03-courses/01-opportunity/templates/workflow-map.md): الخطوات، ومن ينفذ كلاً منها، وكم تستغرق. اكتب ما رأيته، لا ما يُفترض أن يحدث.
2. **حدّد مستوى كل خطوة (20 دقيقة).** صنّف كل خطوة بمستويات [مصفوفة الرقابة البشرية](../02-saudi-market-knowledge-framework/compliance-toolkit/human-oversight-matrix.md) الأربعة، واكتب كيف يُفرض كل حد في الشيفرة، لا في التعليمات.
3. **اكتب شرط الخروج من وضع الظل (10 دقائق).** متى ينتقل الوكيل من الاقتراح إلى الرد المباشر، ومتى يتوقف. ارجع إلى [وضع الظل](../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md).

**حين تنتهي تملك:** خريطة سير العمل قبل الوكيل، ومصفوفة تحدد من يقرر ماذا، وشرط مكتوب للتشغيل والإيقاف.

## الطريق المختصر

1. **ارسم سير العمل كما هو اليوم**، بأرقام مرصودة لا مقدّرة: [مراقبة سير العمل](../03-courses/01-opportunity/lessons/1-4-workflow-shadowing.md) و[قالب خريطة سير العمل](../03-courses/01-opportunity/templates/workflow-map.md).
2. **قرّر موضع الوكيل وحدود استقلاليته**: [مصفوفة الرقابة البشرية والصلاحيات](../02-saudi-market-knowledge-framework/compliance-toolkit/human-oversight-matrix.md) و[R3 بطاقة الدور ومصفوفة الاعتماد](../05-agentic-ai-lab/exercises/r3-role-card-and-approval-matrix.md).
3. **صِل الوكيل بالأنظمة بعقود واضحة**: [الأدوات والتكاملات](../03-courses/02-build/lessons/2-3-tools-and-integrations.md) و[مختبر الأدوات والعقود](../03-courses/02-build/labs/lab-2-3-tools-and-contracts.md). وإن كان العمل في متجر إلكتروني فابدأ بـ[وصفة ربط المتجر الإلكتروني](../05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md).
4. **افحص المزوّد ومسار البيانات** قبل أي ربط: [تقييم مزوّدي الخدمة](../02-saudi-market-knowledge-framework/compliance-toolkit/third-party-provider-assessment.md) و[التقييم الذاتي لحماية البيانات](../02-saudi-market-knowledge-framework/compliance-toolkit/pdpl-self-assessment.md).
5. **شغّل في وضع الظل مع سجل تدقيق**: يقترح الوكيل ويقرر الموظف، ويُسجَّل كل شيء. [وضع الظل](../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md)، والتشغيل عبر HTTP مع سجل التدقيق في [القوالب القابلة للتشغيل](../05-agentic-ai-lab/agent-templates/workflows/README.md).
6. **اتفق على التجربة كتابةً**: [ورقة شروط التجربة التشغيلية المدفوعة](../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) تحدد مراحل الوكيل من الظل إلى العيّنة، والحدود، والإيقاف، ومن يتحمّل ماذا.

## للتعمق

- إعدادات جاهزة لأنماط التشغيل (الظل، والمساعدة، وتمرين الانقطاع) في [المشروع المرجعي](../06-case-studies/reference-ventures/saudi-sme-order-operations/README.md)، وخطة تجربته في [المرحلة الخامسة](../06-case-studies/reference-ventures/saudi-sme-order-operations/5-pilot/README.md).
- [من وكيل واحد إلى عدة وكلاء](../03-courses/02-build/lessons/2-7-from-one-agent-to-several.md) و[التجارب وخطابات النوايا](../03-courses/03-launch/lessons/3-6-pilots-and-letters-of-intent.md).
- منهجيات: [مخطط الخدمة](../09-methodology-library/cards/service-blueprint.md)، و[مخطط الممرات](../09-methodology-library/cards/swimlane-diagram.md)، و[سير عمل الوكيل](../09-methodology-library/cards/agent-workflow.md)، و[مخطط التسلسل](../09-methodology-library/cards/sequence-diagram.md)، و[مخطط تدفق البيانات](../09-methodology-library/cards/data-flow-diagram.md).

## انتبه

- الربط بواتساب ومنصات المتاجر موصوف ولم يُتحقق منه مع مزوّديها حتى الآن.
- رقم الطلب الذي يكتبه العميل قد لا يطابق معرّف الطلب في النظام. الوصفة تعالج ذلك، فلا تتجاوزها.
- احجب ما يعرّف بالعملاء قبل أن تخرج رسائلهم من المنشأة، ولو في التجربة.

**أدلة قريبة:** [كيف أقيّم وكيلاً قبل تشغيله؟](07-evaluate-an-agent-before-deployment.md) · [أملك منشأة: أين يفيدني الوكيل؟](02-agentic-ai-in-your-business.md) · [استكشف موارد هذا السؤال](../explore.html?task=integrate)

</div>

## In English

Map today's workflow with observed numbers, decide where the agent sits and what it may do alone, connect it to systems through explicit tool contracts (start from the online-store recipe if it fits), check the provider and the data path, run in shadow mode with an audit log, and agree the pilot in writing with the paid pilot terms sheet. Integrations with WhatsApp and store platforms are described but not yet validated with the providers. [Filtered resources](../explore.en.html?task=integrate).
