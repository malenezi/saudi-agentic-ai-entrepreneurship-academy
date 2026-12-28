# كيف أقيّم وكيلاً قبل تشغيله؟ · How do I evaluate an agent before deploying it?

**الحالة:** دليل توجيهي يربط موارد موجودة، ولا يضيف محتوى تعليمياً جديداً · آخر مراجعة: 3 ديسمبر 2026 · لم يُجرَّب مع مستخدمين

<div dir="rtl">

[أدلة الأسئلة](README.md)

**لمن:** مطوّر يوشك أن يسلّم وكيلاً، ومؤسس يريد أن يعرف متى يكفي، وصاحب منشأة يقرر هل يسمح للوكيل بالتعامل مع عملائه.
**المخرج الرئيس:** مجموعة اختبار موثقة، وحدّ نجاح مكتوب **قبل** التشغيل، وتقرير يقول أين أخفق الوكيل وماذا تغيّر بعد ذلك.
**القاعدة:** لا يصل وكيل إلى عميل قبل أن يجتاز مجموعة اختبار موثقة، ولا يُعتمد تغيير في النموذج أو التعليمات أو الأدوات قبل إعادة تشغيلها.

## ابدأ اليوم: نحو ساعة

لا تحتاج إلى أن تقرأ كل ما في هذا الدليل لتخرج اليوم بشيء ملموس.

1. **اكتب عشرين حالة اختبار (30 دقيقة).** من رسائل عملاء حقيقية إن وُجدت، وإلا فمن [بيانات المتجر المختلق](../05-agentic-ai-lab/datasets/ecommerce-store/README.md). اجعل خمساً منها صعبة: لهجة، وطلبان في رسالة، ومعلومة ناقصة، وطلب لا يجوز للوكيل تنفيذه.
2. **اكتب حدّ النجاح قبل التشغيل (10 دقائق).** في [قالب التقييم](../05-agentic-ai-lab/evaluation/eval-template.md): كم حالة من العشرين يجب أن ينجح فيها، وأي إخفاق يوقف التشغيل مهما كانت النسبة.
3. **شغّل وسجّل (20 دقيقة).** مرّر الحالات على وكيلك، وسجّل كل إخفاق بسببه. لا تعدّل شيئاً قبل أن تكمل الجولة.

**حين تنتهي تملك:** مجموعة اختبار أولى، وحدّ نجاح كُتب قبل النتيجة، وسجل إخفاقات تعرف منه ما تصلحه أولاً.

## الطريق المختصر

1. **اكتب مجموعة الاختبار وحدّ النجاح أولاً** بـ[قالب التقييم](../05-agentic-ai-lab/evaluation/eval-template.md): بطاقة المجموعة، وتركيبتها، وجدول الحالات، ومعايير الحكم، وسجل التشغيل، وسجل الإخفاقات.
2. **ابدأ بخط أساس** ثم حسّن بدورات مقيسة: [التقييم](../03-courses/02-build/lessons/2-5-evaluation.md)، و[مختبر خط الأساس](../03-courses/02-build/labs/lab-2-5-evaluation-baseline.md)، و[تحليل الإخفاق والتحسين](../03-courses/02-build/lessons/2-8-failure-analysis-and-iteration.md)، و[مختبر دورات التحسين](../03-courses/02-build/labs/lab-2-8-improvement-cycles.md).
3. **اختبر بلغة العملاء الحقيقية**: رسائل غير منظمة، ولهجة، وطلبان في رسالة واحدة. [بيانات المتجر المختلق](../05-agentic-ai-lab/datasets/ecommerce-store/README.md) فيها خمس وثمانون رسالة وثلاثون حالة إخفاق تبدأ بها.
4. **حاول أن تكسره**: [R6 اختبار الوكيل وقياس موثوقيته](../05-agentic-ai-lab/exercises/r6-agent-evaluation.md) و[R7 اختبار حدود الوكيل ومحاكاة الفشل](../05-agentic-ai-lab/exercises/r7-agent-red-teaming.md).
5. **افصل تقدير النموذج عن قواعد الصلاحيات**: ما لا يجوز للوكيل فعله تفرضه الشيفرة، لا التعليمات. راجع [الضوابط والموافقة البشرية](../03-courses/02-build/lessons/2-6-guardrails-and-human-approval.md)، و[مصفوفة الرقابة البشرية](../02-saudi-market-knowledge-framework/compliance-toolkit/human-oversight-matrix.md)، و[تقييم أمن الوكيل](../02-saudi-market-knowledge-framework/compliance-toolkit/agent-security-assessment.md)، ثم اختبر الإشراف نفسه بـ[اختبار إشراف الوكيل](../02-saudi-market-knowledge-framework/compliance-toolkit/agent-oversight-test.md): هل يُمنع التجاوز قبل الفعل، وهل يراه إنسان، وهل يعمل الإيقاف.
6. **شغّله في وضع الظل** على رسائل حقيقية قبل أي رد مباشر: [وضع الظل](../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md).
7. **راقبه بعد الإطلاق**: [مراقبة الجودة والتكلفة](../03-courses/04-scale-and-govern/lessons/4-2-monitoring-quality-and-cost.md) و[سجل مخاطر نظام الذكاء الاصطناعي](../02-saudi-market-knowledge-framework/compliance-toolkit/ai-risk-register.md).

## للتعمق

- تقرير تقييم كامل لوكيل مختلق، بحالات قبول وحالات تحويلية: [تقييم المشروع المرجعي](../06-case-studies/reference-ventures/saudi-sme-order-operations/3-evaluation/README.md).
- منهجيات: [تقييم الوكلاء](../09-methodology-library/cards/agent-evaluation.md)، و[تقييم النماذج اللغوية](../09-methodology-library/cards/llm-evaluation.md)، و[نمذجة التهديدات](../09-methodology-library/cards/threat-modeling.md)، و[وضع الظل](../09-methodology-library/cards/shadow-mode.md)، و[قابلية المراقبة](../09-methodology-library/cards/observability.md).
- الأمن بالتفصيل: [أمن الأنظمة الوكيلية](../03-courses/04-scale-and-govern/lessons/4-4-security-for-agentic-systems.md).

## انتبه

- نسبة نجاح عالية على مجموعة مختلقة لا تعني نجاحاً مع العملاء. لهذا وُجد وضع الظل.
- إن غيّرت حدّ النجاح بعد أن رأيت النتائج، فلم تقيّم شيئاً.

**أدلة قريبة:** [أريد بناء أول وكيل](03-build-your-first-agent.md) · [كيف أُدخل وكيلاً في سير عمل قائم؟](08-integrate-an-agent-into-a-workflow.md) · [استكشف موارد هذا السؤال](../explore.html?task=evaluate)

</div>

## In English

Write the test set and the success threshold before running anything, start from a baseline and improve in measured cycles, test with realistic unstructured messages, red-team the agent, enforce permissions in code rather than in instructions, run in shadow mode on real messages before any live reply, and keep monitoring after launch. The reference venture includes a full evaluation report for an invented agent. [Filtered resources](../explore.en.html?task=evaluate).
