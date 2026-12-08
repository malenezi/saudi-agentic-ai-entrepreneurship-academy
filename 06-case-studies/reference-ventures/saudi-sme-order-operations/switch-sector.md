# نقل المشروع المرجعي إلى قطاع آخر · Switching the reference venture to another sector

**Status:** Added 5 December 2026 · A method, not run on any sector yet · Educational · [Back to the reference venture](README.md)

<div dir="rtl">

بنيت المشروع المرجعي وفهمته سطراً سطراً: وكيل عمليات الطلبات لمتجر مختلق. هذه الصفحة تشرح كيف تنقله إلى قطاعك أنت أو إلى مشكلة عميل: عيادة تحجز المواعيد، أو مكتب محاسبة يطابق الفواتير، أو شركة عقار تفرز الاستفسارات. فلا تبدأ من صفحة بيضاء، بل من مشروع يعمل، وتعيد المراحل والبوابات نفسها مرة ثانية في سوقك.

والنقل ممكن لأن أكثر ما في المشروع لا يعرف أنه عن متجر: الفصل بين النموذج والتطبيق، والموافقات، وسجل التدقيق، ومفتاح الإيقاف، وأداة التقييم، ووضع الظل. ما يتغير هو **طبقة المجال**: العمل نفسه، وقواعده، وأدواته، وعباراته. وما لا يُنقل أبداً هو **الدليل**.

> **المساعد يعيد كتابة الشيفرة والوثائق، ولا يعيد كتابة الدليل.** كل ما في المشروع المرجعي من مقابلات وسجل أدلة وحالات وأرقام **مختلق ومعلن ذلك**. لا ينتقل منه شيء إلى مشروعك دليلاً، ولا يُعدَّل ليبدو كأنه من قطاعك. يُحذف، ثم يُجمع دليل قطاعك من أناس حقيقيين.

## قبل أن تبدأ

1. **اختر القطاع أو المشكلة بدليل:** [تقييم فرص الوكلاء](../../../04-entrepreneur-toolkit/02-ai-opportunity-assessment.md) للمفاضلة بين مسارات العمل، والأسئلة الأربعة في [الدخول عبر منصات المتاجر](../../../09-methodology-library/cards/platform-first-entry.md) إن كان عملاؤك يعملون على منصة. واكتب السبب في فقرة تقرؤها على مستثمر.
2. **ابحث عن صاحب الخبرة:** محترف من المجال يعتمد القواعد التي يتبعها الوكيل، كما في القسم 2 من [ورقة الفريق المؤسس](../../../04-entrepreneur-toolkit/15-founding-team-sheet.md). يعلّمك المساعد المجال وأنت تبحث، لكن ما يكتبه مسودة إلى أن يعتمدها ذلك المحترف.
3. **اعمل على نسخة:** انسخ مجلد المشروع إلى مستودعك أو مجلد جديد باسم مشروعك. لا تعدّل المشروع المرجعي في مكانه؛ اختبارات المستودع قائمة عليه. وابدأ بإعدادات وبيانات جديدة، ولا يشير شيء في النسخة إلى المتجر المختلق.

## ما يبقى، وما يُعاد كتابته، وما يُعاد مع أناس حقيقيين

| | ما يشمله في المشروع المرجعي | في النقل |
|---|---|---|
| **يبقى** | حلقة الوكيل والفصل بين النموذج والتطبيق (`agent.py`)، والموافقات (`approvals.py`)، وسجل التدقيق (`audit.py`)، وقفل الحالة (`statelock.py`)، والواجهة المحلية (`server.py`)، وإعادة التشغيل (`replay.py`)، وأداة التقييم (`evaluate.py`)، وأوضاع الإعداد (المُشرَف عليه، والظل، والمساعد، وتمرين التعطّل)، وهيكل التجربة المضبوطة في [`5-pilot/`](5-pilot/README.md)، ومحطات [المشروع الختامي](6-capstone/README.md) | يُنقل كما هو، وتبقى اختباراته ناجحة طوال النقل |
| **يُعاد كتابته بمساعدة** | العبارات والنوايا (`understanding.py`)، والأدوات (`tools.py`)، والمنفذ إلى النظام (`OrderSystemPort` في `orders.py` يصير منفذ مجالك، كنظام المواعيد أو الفواتير)، ومخطط المعرّفات (`policy.py` و`text.py`)، ونصوص الردود (`replies.py`)، وملفات `data/` و`config/` ومن يوافق على ماذا، ووثائق [`2-architecture/`](2-architecture/README.md)، وبنية ملفات التقييم في [`3-evaluation/`](3-evaluation/README.md)، وافتراضات [`4-business/`](4-business/README.md) | بالشكل نفسه، لمجالك: أداة تسأل وأداة تنفّذ، وما ينفّذ يمر بموافقة |
| **يُعاد مع أناس حقيقيين** | المقابلات وسجل الأدلة في [`1-opportunity/`](1-opportunity/README.md)، وحالات التقييم نفسها، وقيم الافتراضات الاقتصادية، والتجربة، وحكم الملاءمة | من جديد، في القطاع الجديد. المساعد يعين على التحضير والتحليل، ولا يحل محل أحد |

قواعد المتجر وحالاته وأجوبته المعتمدة **تُحذف** من النسخة، لا تُعدَّل: اعتماد صاحب متجر لا يعتمد قواعد عيادة.

## نقطة بداية من القوالب القابلة للتشغيل

في المختبر أربعة قوالب لقطاعات أخرى، لكل منها تعليمات وحالات اختبار تصلح بذرةً لعبارات `understanding.py` ولمجموعة التقييم الأولى في نسختك:

| إن كان قطاعك | ابدأ من |
|---|---|
| عيادات ومراكز خدمات بمواعيد | [مساعد الحجز](../../../05-agentic-ai-lab/agent-templates/02-booking-assistant.md) |
| عقار، أو تدريب، أو خدمات تبيع لعملاء محتملين | [تأهيل العملاء المحتملين](../../../05-agentic-ai-lab/agent-templates/03-lead-qualification.md) |
| مكاتب محاسبة ومنشآت تطابق فواتيرها | [مطابقة الفواتير](../../../05-agentic-ai-lab/agent-templates/04-invoice-reconciliation.md) |
| من يبيع للجهات الحكومية | [ملخص المنافسات](../../../05-agentic-ai-lab/agent-templates/05-tender-summariser.md) |

حالات القوالب مختلقة أيضاً: هي بذرة للبناء، لا دليل. وتُستبدل بحالات من رسائل قطاعك الحقيقية، بعد حجب ما يعرّف بأصحابها.

## النقل، مرحلةً مرحلة

كل مرحلة جلسة عمل تنتهي باختبارات ناجحة ومراجعة لما تغيّر.

1. **خطط للنقل.** اطلب من مساعدك: «اقرأ مجلد المشروع المرجعي وهذه الصفحة. سننقله من عمليات الطلبات إلى (قطاعك في جملة). صنّف كل ملف: يبقى، أو يُعاد كتابته، أو يُعاد مع أناس حقيقيين، بحسب الجدول أعلاه. واذكر الاختبارات التي يجب أن تبقى ناجحة، وما يحل محل كل ما يُعاد كتابته. اسألني سؤالاً واحداً في كل مرة، ولا تغيّر ملفاً بعد».
2. **أخرج المجال القديم.** احذف مقابلات المتجر وأدلته وحالاته وأجوبته المعتمدة، وغيّر الاسم في ملف المتجر والإعدادات، واكتب قرار القطاع مسودةً «تُختبر في المرحلة 3». ثم شغّل اختبارات الأجزاء التي لا تعرف المجال: يجب أن تنجح.
3. **أعد مرحلة الفرصة مع أناس حقيقيين.** المقرر 1 من جديد في قطاعك: ملازمة سير عمل، ومقابلات بالموافقة وفق [حزمة أدلة المقابلات](../../../03-courses/01-opportunity/templates/interview-evidence-pack.md)، و[جلسة النموذج الأولي](../../../05-agentic-ai-lab/exercises/a4-prototype-session.md)، ثم [بوابة الاجتياز 1](../../../journey/gates.md) بمخارجها الأربعة. هذه أطول المراحل، لأن الناس يحددون إيقاعها. و«لا» صادقة عند البوابة نتيجة معتبرة: اختر قطاعاً آخر وأعد هذه المرحلة.
4. **أعد كتابة طبقة المجال.** منفذ النظام، والأدوات، والعبارات، والردود، ومخطط المعرّفات، ومجموعة تقييم من رسائل قطاعك وقاعدة إطلاق مكتوبة قبل التشغيل، كما في المقرر 2. وكل قاعدة يتبعها الوكيل يعتمدها صاحب الخبرة.
5. **النموذج التجاري والتجربة.** افتراضات اقتصادية من أرقام قطاعك، ثم [شروط التجربة](../../../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) براعيها ومعيار نجاحها، ثم وضع الظل، ثم [حكم الملاءمة](../../../03-courses/04-scale-and-govern/templates/weekly-kpi-sheet-and-change-log.md#6-حكم-الملاءمة--the-fit-verdict) بأهداف كُتبت قبل التشغيل.

## إن كنت تحل مشكلة عميل واحد

إن كان النقل لمنشأة بعينها لا لسوق، فالمراحل نفسها مع ثلاثة فروق: صاحب الخبرة هو من تختاره المنشأة من موظفيها، ومنفذ النظام يُكتب لنظامها هي، والبيانات لا تخرج من بيئتها إلا وفق اتفاق البيانات في شروط التجربة. وما تبنيه لها لا يُنشر ولا يُعاد استخدامه دون إذنها المكتوب.

<sub>هذه الصفحة مقتبسة بتصرف من «The Domain Switch Fork» في أكاديمية Panaversity للمؤسسين، رخصة MIT. التفاصيل في [THIRD-PARTY.md](../../../THIRD-PARTY.md).</sub>

</div>

---

**English.** How to move the reference venture from order operations to your own sector or one client's problem, starting from a working project rather than a blank page. Most of the project does not know it is about a store (the agent loop, approvals, audit log, state lock, local interface, replay, evaluation harness, configuration modes, pilot structure and capstone stations) and is kept with its tests passing. The domain layer is rewritten with an assistant: phrases and intents, tools, the system port (`OrderSystemPort` becomes your domain's port), identifier schemas, replies, data, configuration, architecture documents and the evaluation files' structure. The evidence is redone with real people: interviews, evidence register, evaluation cases, economic assumptions, the pilot and the fit verdict. The store's invented interviews, cases and approved answers are deleted, not edited. The four other runnable templates (booking, lead qualification, invoice reconciliation, tender summariser) seed the first phrases and test cases for those sectors, and are invented too. Five stages: plan, clear the old domain, redo the opportunity stage with real people up to Gate 1, rewrite the domain layer with a new evaluation set, then the business model, pilot and fit verdict. Adapted from "The Domain Switch Fork" in Panaversity's AI-Native Founders Academy (MIT).
