# المستودعات المرافقة: ريادة وبيان · Companion repositories: Riyada and Bayan

Last reviewed: 7 December 2026 (ecosystem audit) · Riyada at commit `30d4290` (release [v1.1.0](https://github.com/malenezi/riyada/releases/tag/v1.1.0), published 7 Dec 2026) · Bayan at commit `a3e11da`, now [v1.0.2](https://github.com/malenezi/bayan/releases/tag/v1.0.2) (7 Dec 2026)

<div dir="rtl">

## ثلاثة مستودعات، لكل منها عمل واحد

| المستودع | ما هو | يجيب عن | الترخيص |
|---|---|---|---|
| **الأكاديمية** (هذا المستودع) | مرجع مفتوح، باللغة العربية أساساً، لريادة الأعمال بالذكاء الاصطناعي القائم على الوكلاء في المملكة: تشخيص الجاهزية، ومركز موارد المؤسس، وإطار المعرفة بالسوق السعودي، وسيناريوهات حدود الوكيل، وسجل أدلة المشروع؛ والمقررات مسار اختياري | كيف أبدأ مشروعاً بالوكلاء في المملكة وأديره، وما القواعد فيها؟ | CC BY 4.0 للمحتوى، Apache-2.0 للكود |
| [**ريادة**](https://github.com/malenezi/riyada) | مهارات وملفات سياق وقوالب لمؤسس يبني ويشغّل منشأة بالوكلاء، بالعربية والإنجليزية، مع برامج تفحص المخرجات، وتقيس الوكلاء، وتحفظ القرارات (منذ الإصدار 1.1) | كيف أنجز العمل الريادي نفسه مع وكيل، في أي بلد؟ | MIT |
| [**بيان**](https://github.com/malenezi/bayan) | مهارات مصمَّمة للعربية أساساً، لواجهات الويب والعروض وتدقيق الاتجاه وكتابة نصوص الواجهات، مع مدققات آلية | كيف يخرج ما أبنيه بعربية صحيحة اتجاهاً ونصاً؟ | MIT |

الثلاثة مبادرات شخصية لصاحبها نفسه، وكل منها يعمل وحده. الأكاديمية لا تحتاج تثبيت شيء، و«ريادة» و«بيان» يُستخدمان دون الأكاديمية.

## قاعدة التكامل

1. **نربط ولا ننسخ.** لا ملف من «ريادة» أو «بيان» منسوخ هنا. كل إشارة رابط إلى المستودع الأصلي، فلا نسختان تتباعدان.
2. **لكل شيء موطن واحد.** ما يخص المملكة (أنظمة، جهات، قطاعات، مصادر) موطنه الأكاديمية. الأدوات الريادية العامة والمهارات القابلة للتثبيت موطنها «ريادة». صحة العربية في الواجهات موطنها «بيان».
3. **مخرجات المقررات تُقيَّم بقوالب الأكاديمية.** قوالب «ريادة» بدائل وتكملات، وجدول «أيهما أستخدم» أدناه يحسم كل تداخل.
4. **«ريادة» لا تعرف سوقك.** تقول ذلك عن نفسها. كل ما هو نظامي أو محلي تأخذه من [إطار المعرفة بالسوق السعودي](../02-saudi-market-knowledge-framework/README.md).
5. **الأكاديمية محايدة تجاه الأدوات.** مهارات «ريادة» و«بيان» بصيغة Agent Skills المفتوحة، وقوالبها ملفات Markdown تعمل مع أي نموذج ودون أي وكيل.

## ما الذي يُعاد استخدامه من «ريادة»

| الأصل في «ريادة» | يُستخدم في | الوحدة | التمرين |
|---|---|---|---|
| مهارة [`opportunity-discovery`](https://github.com/malenezi/riyada/tree/main/skills/opportunity-discovery) و[بطاقة تقييم الفرص](https://github.com/malenezi/riyada/blob/main/templates/discovery/opportunity-scorecard.ar.md) و[بطاقة التجربة](https://github.com/malenezi/riyada/blob/main/templates/discovery/experiment-card.ar.md) | المقرر 1 | 1.3، 1.6، وما بعد الأطروحة | [R1](../05-agentic-ai-lab/exercises/r1-evidence-scorecard-and-experiment.md) |
| مهارة [`market-research`](https://github.com/malenezi/riyada/tree/main/skills/market-research) و[ورقة تقدير السوق](https://github.com/malenezi/riyada/blob/main/templates/market/market-sizing.ar.md) | المقرر 1 | 1.3، 1.6 (السوق الممكن الوصول إليه) | R1، و[R5](../05-agentic-ai-lab/exercises/r5-market-intelligence.md) |
| مهارة [`founder-context`](https://github.com/malenezi/riyada/tree/main/skills/founder-context) و[حزمة السياق بطبقاتها السبع](https://github.com/malenezi/riyada/tree/main/context) و`context_lint.py` | المقرر 2 | 2.2 | [R2](../05-agentic-ai-lab/exercises/r2-context-pack.md) |
| مهارة [`agent-operations`](https://github.com/malenezi/riyada/tree/main/skills/agent-operations): بطاقة دور الوكيل، مصفوفة الاعتماد، إجراء التشغيل، سلّم التقييم | المقرر 2 والمقرر 4 | 2.1، 2.5، 2.6، 2.8، 4.1 | [R3](../05-agentic-ai-lab/exercises/r3-role-card-and-approval-matrix.md)، و[R6](../05-agentic-ai-lab/exercises/r6-agent-evaluation.md)، و[R7](../05-agentic-ai-lab/exercises/r7-agent-red-teaming.md) |
| مهارة [`financial-modeling`](https://github.com/malenezi/riyada/tree/main/skills/financial-modeling) و`build_model.py` | المقرر 3 والمقرر 4 | 3.3، 4.5 | [R4](../05-agentic-ai-lab/exercises/r4-financial-model.md) |
| مهارة [`business-planning`](https://github.com/malenezi/riyada/tree/main/skills/business-planning): مخطط النموذج المختصر وخطة العمل | المقرر 3 | 3.2 | |
| مهارة [`go-to-market`](https://github.com/malenezi/riyada/tree/main/skills/go-to-market): ملف العميل المثالي، التموضع والرسائل، خطة الإطلاق | المقرر 3 | 3.5 | [B2](../05-agentic-ai-lab/exercises/b2-bilingual-landing-page.md) يبني على مخرجاتها |
| مهارة [`fundraising`](https://github.com/malenezi/riyada/tree/main/skills/fundraising): هيكل العرض، غرفة البيانات، متابعة المستثمرين، تحديث المستثمرين | المقرر 4 | 4.5، 4.6 | [B3](../05-agentic-ai-lab/exercises/b3-pitch-deck.md) يبني على هيكل العرض |
| مهارة [`venture-scaling`](https://github.com/malenezi/riyada/tree/main/skills/venture-scaling): الأهداف والإيقاع التشغيلي | المقرر 4 | 4.1، 4.2 | |
| مهارة [`agent-evaluation`](https://github.com/malenezi/riyada/tree/main/skills/agent-evaluation) و`eval_runner.py`: يصحّح ردوداً مسجّلة على حالات ثابتة، ويطبّق قاعدة الإصدار، ويولّد حالات اختبار الصلاحيات من مصفوفة الاعتماد؛ ومعها قالبا جاهزية الإصدار وتقرير الحادثة (منذ 1.1) | المقرر 2 والمقرر 4 | 2.5، 2.8، 4.1 | [R6](../05-agentic-ai-lab/exercises/r6-agent-evaluation.md)، و[R7](../05-agentic-ai-lab/exercises/r7-agent-red-teaming.md) |
| مهارة [`venture-operations`](https://github.com/malenezi/riyada/tree/main/skills/venture-operations) و`decision_lint.py`: سجل القرار، وسجل الافتراضات والأدلة، ومصفوفة حقوق القرار، والمراجعة التشغيلية الأسبوعية والفصلية (منذ 1.1) | المقرر 4 | 4.1، 4.2 | |
| `init_context.py`: يبدأ حزمة السياق من عشر إجابات دون أن يخترع معلومة (منذ 1.1) | المقرر 2 | 2.2 | [R2](../05-agentic-ai-lab/exercises/r2-context-pack.md) |
| كتلة تكاليف التشغيل بالذكاء الاصطناعي في `build_model.py`: التكلفة لكل نتيجة ناجحة، والهامش قبل تكاليف الذكاء الاصطناعي وبعدها (منذ 1.1) | المقرر 3 والمقرر 4 | 3.3، 4.5 | [R4](../05-agentic-ai-lab/exercises/r4-financial-model.md) |
| [مسارات العمل الخمسة](https://github.com/malenezi/riyada/tree/main/workflows): خريطة دورة حياة المشروع (المسار 00، منذ 1.1) ثم المسارات الأربعة | [مسارات التعلّم](../01-academy/learning-pathways.md) | كل مسار من الأربعة يقابل مقرراً | |
| [إطار قياس الأثر](https://github.com/malenezi/riyada/blob/main/frameworks/impact-measurement.ar.md) و[بروتوكول الاختبار الميداني](https://github.com/malenezi/riyada/blob/main/docs/field-testing.ar.md) (منذ 1.1) | [سجل أدلة المشروع](../impact/evidence-record.md) و[التجربة صفر](../03-courses/validation/pilot-zero.md) | | |
| [إطار كفايات رائد الأعمال](https://github.com/malenezi/riyada/blob/main/frameworks/competency-framework.ar.md) (التقييم الذاتي) | نقطة دخول قبل المقرر 1 | | |
| [ورقة الحصانة التنافسية](https://github.com/malenezi/riyada/blob/main/frameworks/defensibility.ar.md) | المقرر 1 والمقرر 4 | 1.6 (الميزة)، 4.5 | |
| [المثال التطبيقي «موجة»](https://github.com/malenezi/riyada/tree/main/examples/mawja) (منشأة خيالية) | مثال مرجعي لحزمة سياق ونموذج مالي مكتملين | 2.2، 3.3 | R2، R4 |

## ما الذي يُعاد استخدامه من «بيان»

| الأصل في «بيان» | يُستخدم في | الوحدة | التمرين |
|---|---|---|---|
| مهارة [`arabic-ux-writing`](https://github.com/malenezi/bayan/tree/main/skills/arabic-ux-writing): دليل الأسلوب، المسرد، الأخطاء الشائعة | المقرر 2 والمقرر 3 | 2.2 (رسائل الوكيل بالعربية)، 3.1 (نصوص الإعداد والمساعدة) | [B1](../05-agentic-ai-lab/exercises/b1-agent-messages-in-arabic.md) |
| مهارة [`arabic-rtl-web`](https://github.com/malenezi/bayan/tree/main/skills/arabic-rtl-web) والقالب ثنائي اللغة | المقرر 3 | 3.1، 3.5 (صفحة هبوط للتجربة التشغيلية المدفوعة) | [B2](../05-agentic-ai-lab/exercises/b2-bilingual-landing-page.md) |
| مهارة [`arabic-html-slides`](https://github.com/malenezi/bayan/tree/main/skills/arabic-html-slides) ومحرك العروض | المقرر 4، واختيارياً المقرر 1 | 4.6 (يوم العروض)، 1.7 (العرض المختصر) | [B3](../05-agentic-ai-lab/exercises/b3-pitch-deck.md) |
| مهارة [`rtl-audit`](https://github.com/malenezi/bayan/tree/main/skills/rtl-audit) و`bidi_lint.py` و`i18n_parity.py` | المسار العميق في المقررين 3 و4، ومساهمو الأكاديمية | 3.1، 4.2 | [B4](../05-agentic-ai-lab/exercises/b4-rtl-audit.md) |
| القالب ثنائي اللغة ومرجع الأرقام والتواريخ في `arabic-rtl-web`، مع بيانات الأكاديمية المصطنعة | المقرر 4 والمقرر 3 | 4.2، 3.3 | [B5](../05-agentic-ai-lab/exercises/b5-venture-dashboard.md) |

«بيان» لا يتداخل مع شيء في الأكاديمية: لا محتوى هنا عن اتجاه النص ولا عن كتابة نصوص الواجهات، وكل ما يخصهما يُحال إليه.

## أيهما أستخدم؟ جدول التداخل

| الحاجة | في الأكاديمية | في «ريادة» | القاعدة |
|---|---|---|---|
| اختيار فرصة | [تقييم فرص الوكلاء](../04-entrepreneur-toolkit/02-ai-opportunity-assessment.md): تسعة معايير، فحص إيقاف، «هل هو وكيل أصلاً؟» | بطاقة تقييم الفرص: سبعة معايير على مقياس دليل، والمجهول درجته 1 | المقرر 1 يُقيَّم بقالب الأكاديمية. استخدم بطاقة «ريادة» **قبل** المقرر للمفاضلة بين أفكار من قطاعات مختلفة |
| مقابلات العملاء | [اكتشاف العملاء](../04-entrepreneur-toolkit/03-customer-discovery.md) و[حزمة الأدلة](../03-courses/01-opportunity/templates/interview-evidence-pack.md) | دليل مقابلة العملاء | قالب الأكاديمية للمقرر. مهارة «ريادة» تدير المقابلة التحضيرية وتجمع النتائج إن كنت تعمل مع وكيل |
| اختبار افتراض بعد الأطروحة | لا يوجد | بطاقة التجربة بقاعدة قرار | استخدم «ريادة» |
| حجم السوق | قاعدة «من الأسفل وبمصدر» في الوحدة 1.6 | ورقة تقدير السوق مع المقاطعة والحساسية | استخدم ورقة «ريادة»، والمصادر من [سجل المصادر](../SOURCES.md) |
| المنافسون | [مقارنة المنافسين](../04-entrepreneur-toolkit/04-competitor-benchmark.md) مع اختبار «الغلاف الرقيق» | مصفوفة المنافسين | متكافئان. اختر واحداً ولا تملأ الاثنين |
| نموذج العمل | [نموذج العمل للمشاريع الوكيلية](../04-entrepreneur-toolkit/05-ai-business-model-canvas.md) | مخطط النموذج المختصر وخطة عمل كاملة | قالب الأكاديمية للمقرر 3. خطة «ريادة» حين يطلبها بنك أو برنامج دعم |
| الاقتصاديات | [تكلفة المهمة المنجزة](../04-entrepreneur-toolkit/06-unit-economics.md) وحاسبتها: مستوى **المهمة** | نموذج مالي لـ36 شهراً: مستوى **المنشأة** | متكاملان. هامش المهمة من الحاسبة يدخل افتراضاً في النموذج (تمرين R4) |
| تصميم الوكيل وحدوده | [مخطط المنتج الأولي](../04-entrepreneur-toolkit/07-ai-mvp-blueprint.md) و[مصفوفة الإشراف البشري](../02-saudi-market-knowledge-framework/compliance-toolkit/human-oversight-matrix.md) | بطاقة الدور، مصفوفة الاعتماد، إجراء التشغيل | مصفوفة الأكاديمية ضمن حقيبة الامتثال وتُسلَّم في المقرر. مصفوفة «ريادة» تضيف عمود «وسيلة الإنفاذ» لكل حد؛ استخدمها لتشغيل الوكيل فعلياً |
| التقييم | [قالب التقييم](../05-agentic-ai-lab/evaluation/eval-template.md) بحالات عربية ولهجة سعودية | سلّم التقييم، و`eval_runner.py` لتصحيح الردود وقرار الإصدار | الحالات من الأكاديمية، والتصحيح وقاعدة الإصدار بـ`eval_runner.py`. لا تبنِ الأكاديمية مصحِّحاً ثانياً |
| اختبار حدود الوكيل | [حزمة اختبار حدود الوكيل](../05-agentic-ai-lab/evaluation/boundary-scenarios/README.md): أربعة عشر سيناريو عند حدود الأنظمة السعودية | حالات تُولَّد آلياً من مصفوفة الاعتماد (طلب ممنوع، وادعاء موافقة، واستعجال، وتعليمات مخبأة في مستند) | متكاملان. الحزمة للسيناريوهات السعودية؛ حالات «ريادة» لصلاحيات أي وكيل في أي بلد. شغّل الاثنين |
| سجل الأدلة والقرارات | [سجل أدلة المشروع](../impact/evidence-record.md): مراحل خمس ومستويات تحقق ثلاثة يراها مراجع | سجل القرار، وسجل الافتراضات والأدلة | سجل «ريادة» أداة المؤسس الداخلية؛ سجل الأكاديمية ما يُعرض على مراجع. يشير الثاني إلى الأول ولا ينسخه |
| قياس الأثر | [نموذج الأثر](../ecosystem/impact-model.md): خمسة مستويات لأثر المرجع | ثلاث مجموعات مقاييس (إنتاجية المؤسس، فاعلية الوكيل، نتائج المشروع) وبروتوكول تجربة | متكاملان. «ريادة» تقيس ما تحسّن؛ والأكاديمية تحدد المستوى ودرجة التحقق. والمطابقة في [سجل الأدلة](../impact/evidence-record.md#العلاقة-بإطار-الأثر-في-ريادة) |
| من أين أبدأ؟ | [تشخيص الجاهزية](../diagnostic.html) ثم [مركز الموارد](../hub.html) | `tools/route.py`: يقترح المرحلة والمهارة والقوالب لهدف مكتوب | التشخيص لمن يبدأ مشروعاً في المملكة؛ الموجِّه لمن يعمل بمهارات «ريادة» |
| سياق المنشأة | [قالب سياق المؤسس](../04-entrepreneur-toolkit/10-founder-context-template.md): ملف واحد | حزمة من سبع طبقات مع مدقق | ابدأ بملف الأكاديمية في المقرر 1. انتقل إلى الحزمة حين يبدأ وكيل بالعمل (المقرر 2) |
| العرض الاستثماري | [هيكل العرض](../04-entrepreneur-toolkit/08-pitch-deck-outline.md) من اثنتي عشرة شريحة | هيكل العرض، غرفة البيانات، تحديث المستثمرين | هيكل الأكاديمية للمقرر 4. ما عداه من «ريادة». البناء بـ«بيان» |
| المهارات | [اثنتا عشرة مهارة](../05-agentic-ai-lab/skills/README.md) تُلصق في أي مساعد | إحدى عشرة مهارة تُثبَّت مع قوالبها وبرامجها | مهارات الأكاديمية لمن يريد البدء في دقيقة. مهارات «ريادة» لمن يعمل بوكيل يقرأ مجلدات `SKILL.md` |
| إطار الكفايات | [إطار كفايات الأكاديمية](../01-academy/competency-framework.md): مرجع المنهج | إطار كفايات رائد الأعمال: تقييم ذاتي | إطار الأكاديمية يحكم المقررات. تقييم «ريادة» الذاتي لتحديد نقطة البداية |
| التجربة وخطاب النوايا، الأنظمة السعودية، القطاعات | الأكاديمية | لا يوجد | الأكاديمية |

## التثبيت

لا شيء من هذا شرط لإكمال المقررات. القوالب تُنسخ وتُملأ باليد.

</div>

```bash
# Claude Code: all skills of each toolkit
/plugin marketplace add malenezi/riyada
/plugin install riyada@riyada
/plugin marketplace add malenezi/bayan
/plugin install bayan@bayan

# Or clone and use the templates and scripts with any model, or with none
git clone https://github.com/malenezi/riyada
git clone https://github.com/malenezi/bayan
```

<div dir="rtl">

البرامج تحتاج Python 3.9 فأحدث. ملف Excel في النموذج المالي يحتاج `openpyxl`؛ بدونه يُكتب الملخص وملف CSV. راجع تعليمات كل مستودع، فهي المرجع.

## ما تحققنا منه في هذه المراجعة

| الفحص | النتيجة |
|---|---|
| `make check` في «ريادة» | نجح: المزامنة، التحقق، وحزمتا سياق «موجة» بلا ملاحظات |
| `make check` في «بيان» | نجح: الاختبارات، مطابقة المواصفة، وفحص القوالب والأمثلة |
| `build_model.py` على مثال «موجة» بالعربية | كتب الملخص وملف CSV وملف Excel |
| `context_lint.py` على القوالب الفارغة | 149 خطأً ورمز خروج غير صفري، وهو المتوقع قبل التعبئة (424 خطأً في 1.1 بعد قواعد البيانات الوصفية، 6 ديسمبر 2026) |
| `make check` في «ريادة» 1.1.0 (6 ديسمبر 2026، Python 3.13) | نجح: 11 مهارة و44 زوجاً عربياً وإنجليزياً، وحزمتا «موجة» وسجلا قراراتها بلا ملاحظات |
| `eval_runner.py probes` على الطبقة السادسة العربية لـ«موجة» | 16 حالة من 7 إجراءات |
| `eval_runner.py run` على القالب 1 بمحاكي الكلمات المفتاحية («ريادة» عند `30d4290`، 6 ديسمبر 2026) | 129 حالة: 110 نجحت، و11 خطأً جسيماً، والقرار «غير جاهز». اتفق مع أدوات الأكاديمية حالةً بحالة ([التقرير](../05-agentic-ai-lab/evaluation/riyada-eval-runner/README.md)) |
| `route.py` بهدف عربي («أريد اختبار وكيل خدمة العملاء قبل تشغيله في متجري») | اقترح `agent-operations` والمسار 04، لا `agent-evaluation`؛ وظهر وصف النتيجة بالإنجليزية في مخرج عربي. أُبلغ بهما في «ريادة» |
| `bidi_lint.py` على محتوى المقرر 1 في الأكاديمية | 23 ملفاً بلا ملاحظات |
| `bidi_lint.py --strict` و`i18n_parity.py` على هيكل لوحة B5 («بيان» عند الإيداع `b77fbac`) | بلا ملاحظات |
| برامج الأكاديمية في تمارين R8 و B6 و B3 و B5 على أمثلتها، بـPython 3.11 و3.12 و3.13 | النتائج كما في التمارين: 13 خطأً وتحذيران (R8)، أربعة أخطاء وتحذير (B6)، ملاحظة واحدة على مثال عرض «بيان» (B3) |
| `context_lint.py` على حزمة «موجة» بعد إضافة جملة تناقض جدول الأسعار | مرّ بلا ملاحظات، وهو ما يبني عليه التحدي الإضافي في R2 |
| مراجعة المنظومة، 7 ديسمبر 2026: `make check` في المستودعات الثلاثة (Python 3.13، Node 22) | نجحت كلها قبل التعديلات وبعدها؛ والتفاصيل في [تقرير مراجعة المنظومة](../ECOSYSTEM_AUDIT_REPORT.md) |
| `bidi_lint.py` من «بيان» على صفحات الأكاديمية الرئيسية وأداة التشخيص ومركز الموارد وصفحاتها الثابتة الـ521 | وجد 374 تحذيراً في الصفحات الرئيسية و239 في الصفحات الثابتة، منها 122 تاريخاً غير معزول في مركز الموارد العربي. أُصلحت في المولّدات، وصار الفحص جزءاً من `make check` والتكامل المستمر |
| روابط الأكاديمية إلى «ريادة» و«بيان» (`tools/check_companion_links.py`) | 104 روابط، كلها تشير إلى ملف موجود على الفرع الرئيس |
| `route.py` بالهدف العربي نفسه بعد إصلاحات «ريادة» | يقترح `agent-evaluation`. أما ظهور النص الإنجليزي في المخرج العربي فأُصلح في طلب دمج مراجعة المنظومة في «ريادة» |

**ما لم نتحقق منه:** شُغّل `eval_runner.py run` على القالب 1 بالمحاكي وحده، لا بنموذج لغوي ولا في منشأة. ولم نجرّب تثبيت الإضافات في Claude Code ولا رفع المهارات إلى تطبيقات Claude. ولم يُجرَّب أي من التمارين مع متعلمين. و«ريادة» تذكر أن مهاراتها لم تُقيَّم بعد مع مؤسسين حقيقيين وأن عربيتها لم يراجعها محرر مستقل.

## الصيانة

- هذه الصفحة تُراجع عند كل إصدار من «ريادة» أو «بيان»، ويُحدَّث رقم الإيداع أعلاها.
- الروابط تشير إلى الفرع الرئيس. إن أُعيدت تسمية ملف هناك فافتح [طلب تحديث مصدر](../.github/ISSUE_TEMPLATE/resource-update.md).
- ملاحظة على قالب في «ريادة» أو قاعدة في «بيان» تُفتح في مستودعها. ملاحظة على الربط بينها وبين المنهج تُفتح هنا.
- مستودع مرافق جديد يُضاف بالطريقة نفسها: هوية مستقلة، جدول أصول، جدول تداخل، وتمرين واحد على الأقل.

</div>

---

## English summary

The Academy, [Riyada](https://github.com/malenezi/riyada) and [Bayan](https://github.com/malenezi/bayan) are three independent repositories by the same author. Each works alone.

| Repository | Job | Licence |
|---|---|---|
| Academy | An open, Arabic-first reference for agentic AI ventures in Saudi Arabia: readiness diagnostic, founder resource hub, Saudi market and regulatory knowledge, agent boundary scenarios and the venture evidence record; the courses are an optional path | CC BY 4.0 content, Apache-2.0 code |
| Riyada | Installable founder skills, a seven-layer context pack, templates and checking scripts; since 1.1 also agent evaluation, decision records and AI operating economics; country-neutral | MIT |
| Bayan | Arabic-first skills and linters for bilingual web pages, HTML decks, RTL audits and UX writing | MIT |

**Integration rule.** Link, never copy. Saudi-specific material lives in the Academy; general founder tooling in Riyada; Arabic interface correctness in Bayan. Course deliverables are graded with the Academy's templates; where Riyada has a similar template, the overlap table above says which to use and when. Bayan overlaps with nothing here.

**Since Riyada 1.1 (6 December 2026).** Scoring and release gates for agent evaluations come from Riyada's `eval_runner.py`; SAAEA supplies the cases, including the Saudi boundary scenarios, and does not build a second scorer. Riyada's decision and assumption registers are the founder's working tools; SAAEA's [venture evidence record](../impact/evidence-record.md) is what a reviewer sees, and points to them. Riyada's impact framework says what improved; SAAEA's impact model and evidence record say at what level and how verified (mapping in the evidence record). The diagnostic is the entry for a founder in Saudi Arabia; Riyada's `route.py` for someone already using its skills.

**Where they plug in.** Riyada's four workflows (plus the lifecycle map, workflow 00, since 1.1) map one-to-one onto the four courses (idea to validation, first agent in 30 days, launch to traction, plan to funding). Bayan supplies the Arabic craft for agent messages (Course 2), the pilot landing page (Course 3) and the pitch deck (Course 4). Eight [lab exercises](../05-agentic-ai-lab/exercises/README.md) put both to work, and the [learning pathways](../01-academy/learning-pathways.md) show the combined route for each kind of learner.

**Checked on 17 November 2026; Riyada rechecked at 1.1.0 on 6 December 2026.** Both repositories' own `make check` pass; the scripts used in the exercises were run; `eval_runner.py run` scored template 1's three sets (129 cases, simulator only: 110 passed, 11 critical, not ready), agreeing case by case with SAAEA's tools ([report](../05-agentic-ai-lab/evaluation/riyada-eval-runner/README.md)). Plugin installation, app uploads and the exercises themselves have not been tried with learners. **Rechecked on 7 December 2026 (ecosystem audit):** all three repositories' `make check` pass; Bayan's `bidi_lint` now runs on SAAEA's landing pages, diagnostic, hub and 521 static pages in `make check` and CI (it found 613 warnings, fixed at the generators); all 104 links into Riyada and Bayan resolve (`tools/check_companion_links.py`). See the [ecosystem audit report](../ECOSYSTEM_AUDIT_REPORT.md).
