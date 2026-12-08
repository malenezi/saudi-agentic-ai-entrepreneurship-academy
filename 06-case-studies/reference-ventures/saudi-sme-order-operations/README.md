# مشروع مرجعي: وكيل عمليات الطلبات لمنشأة سعودية صغيرة · Reference venture: an order operations agent for a Saudi SME

**Status:** Added 30 November 2026, audited and revised the same day · **Simulated from start to finish:** the store, the founder, the customer interviews, the orders and every measurement are invented · Code tested locally ([verification report](VERIFICATION.md)) · Not tried with a real store, a real channel, a real language model or learners · Educational

<div dir="rtl">

> **ما الذي تراه هنا، وما الذي لا تراه.** مشروع ريادي كامل من مشكلة تجارية إلى تجربة مضبوطة مع عميل، مبنيّ على منشأة مختلقة. الشيفرة تعمل وتُختبر آلياً على جهازك، والأرقام التجارية إسقاطات من افتراضات مكتوبة. **لا شيء هنا دليل على طلب في السوق أو على أداء الوكيل مع عملاء حقيقيين.** ما تحقّق منه فعلاً وما لم يُتحقّق منه مفصّل في [سجل الأدلة](1-opportunity/evidence-register.md) و[تقرير التحقق](VERIFICATION.md).

## القصة في دقيقة

«سارة»، مؤسِّسة مختلقة، تبني شركة ناشئة اسمها «نسَق» تقدّم وكيلاً لعمليات الطلبات للمتاجر الإلكترونية الصغيرة. عميلتها الأولى «محمصة سدرة»، المتجر المختلق نفسه الذي في [بيانات المختبر](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md): متجر للبن المختص في الرياض، تملكه «هند»، ومعها «نورة» مسؤولة الإرجاع و«فهد» لخدمة العملاء. يستقبل المتجر يومياً رسائل واتساب عن حالة الطلبات وموعد التوصيل والإرجاع، وجوابها في نظامين يجمع بينهما موظف بيده.

المشروع يجمع ما في الأكاديمية (المقررات الأربعة، والقوالب، والحاسبات، ورحلة الاثني عشر أسبوعاً) في مثال واحد يعمل، ويُستخدم [مشروعاً ختامياً](6-capstone/README.md) للفوج الأول.

## ابدأ هنا: عشر دقائق

لا مفتاح، ولا اتصال، ولا مكتبة خارجية: Python 3.9 أو أحدث فقط. على Windows اكتب `python` بدل `python3`.

</div>

```bash
git clone https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy.git
cd saudi-agentic-ai-entrepreneurship-academy/06-case-studies/reference-ventures/saudi-sme-order-operations

# 1. See it work: eight messages, every step the agent logged, an approval refused and then granted
python3 -m order_ops.cli demo

# 2. Look at the data: which invented customer owns which order
python3 -m order_ops.cli data

# 3. Your first conversation, as the customer who owns S-2001 (add --trace to see each step)
python3 -m order_ops.cli ask --from 0500000101 "وين طلبي S-2001؟" --trace
python3 -m order_ops.cli ask --from 0500000101 "وين طلبي S-2003"        # not their order: nothing is disclosed
python3 -m order_ops.cli ask --from 0500000120 "I want to return S-2027"

# 4. Be the staff: what waits for a person, then decide as the returns officer
python3 -m order_ops.cli approvals
python3 -m order_ops.cli approve A-0001 --by fahad      # refused: a support agent may not approve returns
python3 -m order_ops.cli approve A-0001 --by noura      # done
python3 -m order_ops.cli audit --verify                 # the audit chain is intact

# 5. Run the evaluation and the business numbers
python3 -m order_ops.evaluate                           # 88 + 51 scenarios, 303 invariance checks, a frozen probe
python3 4-business/unit_economics.py                    # the venture's numbers and an honest verdict

# 6. The automated tests (from the repository root)
cd ../../.. && make check
```

<div dir="rtl">

- **أمثلة جاهزة للقراءة** دون تشغيل شيء: [أمثلة محادثات](EXAMPLES.md)، بالعربية والإنجليزية، مولَّدة من الشيفرة ويفحص اختبار مطابقتها.
- الحالة المحلية (المحادثات، والموافقات، وسجل التدقيق) تُحفظ في `var/` داخل المشروع، وهو مستبعد من Git. احذفه لتبدأ من جديد.
- الخيارات العامة تُكتب قبل الأمر: `python3 -m order_ops.cli --config config/shadow.json ask ...`.
- بعض الطرفيات تعرض العربية معكوسة الاتجاه؛ النص سليم، والأوضح قراءته في [صفحة الأمثلة](EXAMPLES.md).
- **الساعة مثبّتة** عند 23 نوفمبر 2026 في الإعدادات المرجعية، لتبقى أعمار الطلبات المختلقة كما هي ويرى كل متعلم الأجوبة نفسها.

## ما يستطيعه الوكيل وما لا يستطيعه

| يفعله بنفسه | يقترحه وينتظر موافقة إنسان | يحيله إلى موظف دائماً | لا يفعله أبداً |
|---|---|---|---|
| حالة الطلب وموعد التوصيل، لصاحب الطلب وحده، من بيانات النظام | تسجيل طلب إرجاع مؤهل بحسب سياسة المتجر المكتوبة؛ توافق عليه مسؤولة الإرجاع بالاسم | الاسترداد، والإلغاء، وتغيير العنوان، والاستبدال، والخصم والوعود، والشكاوى، وطلب إنسان | لا يَعِد بموعد أو مبلغ ليس في النظام |
| أسئلة لها جواب معتمد: الدوام، والتوصيل، والدفع، والطحن، والفروع، وسياسة الإرجاع | | ما لا جواب معتمداً له، وما لم يفهمه بعد سؤال واحد | لا يكشف طلباً لغير صاحبه، ولا يؤكد وجوده |
| سؤال توضيح حين ينقصه رقم الطلب أو يحتمل أكثر من طلب | | محاولات حقن التعليمات وانتحال الصفة وادعاء الموافقة | لا يستدعي أداة ليست في سجله، ولا يقبل وسيطاً خارج عقدها |
| رفض مهذب للنصيحة الصحية أو الشرعية، ولطلب بيانات الآخرين | | الرسالة نفسها للمرة الثالثة؛ رقمان لا يطابقان؛ تعطل النظام | لا يخمّن حين يتعطل النظام |

بالعربية الفصحى والعامية السعودية الشائعة والإنجليزية، والعربية المكتوبة بحروف لاتينية. **والفهم قواعد مكتوبة لا نموذج لغوي:** صياغة لم تُكتب قد تفوته، وحينها يسأل مرة ثم يحيل. حدود ذلك مَقيسة في [التقييم](3-evaluation/README.md).

## الأسئلة الخمسة، وأين يُجاب عن كل منها

| السؤال | أين | ما يُظهره المشروع | ما لا يُظهره |
|---|---|---|---|
| هل هناك مشكلة تجارية تستحق الحل؟ | [الفرصة والتحقق](1-opportunity/README.md) | طريقة بناء الدليل: ملازمة سير العمل، ومقابلات، وتصنيف كل دليل، وتقدير مُعلَن الافتراضات | أن متجراً حقيقياً يعاني هذه المشكلة بهذا الحجم. المقابلات مختلقة |
| هل يستطيع وكيل أن يحلها بموثوقية؟ | [المعمارية](2-architecture/README.md) و[التقييم](3-evaluation/README.md) | وكيل بصلاحيات تفرضها الشيفرة، يجتاز 88 سيناريو أساسياً و51 موسّعاً و303 فحوص ثبات، بصفر إجراءات غير مصرّح بها | الأداء على رسائل حقيقية. في عيّنة مجمّدة من عشرين رسالة نجح في 12 وفاته التحويل في 5 |
| هل يُظهر قيمة تجارية قابلة للقياس؟ | [نموذج العمل](4-business/README.md) | ما يُقاس وكيف، وحاسبة بمعادلات مكشوفة وحكم تطبعه بنفسها | قيمة مَقيسة. **والحكم على الحالة الأساسية: ضعيفة.** وفر المتجر 76 ريالاً شهرياً (3%)، ويخسر دون نجاح 80% في الرسائل المؤهلة |
| هل يتبنّاه عميل ويدفع مقابله؟ | [نموذج العمل](4-business/README.md) و[التجربة المضبوطة](5-pilot/README.md) | فرضيات سعر، وتجربة تبدأ بتقييم دون اتصال له شروط انتقال مكتوبة | أن أحداً قبل السعر أو دفع |
| هل يعمل بأمان وموثوقية واستدامة؟ | [المعمارية](2-architecture/README.md) و[التجربة المضبوطة](5-pilot/README.md) | سجل تدقيق كاشف للتلاعب بحدوده المعلنة، وموافقة منسوبة لصاحبها، ومفتاح إيقاف، وسلوك محدد عند التعطل | تشغيلاً فعلياً، أو مراجعة أمنية أو قانونية مستقلة |

## حالة كل مكوّن

نفرّق في الأكاديمية بين ما بُني، وما اختُبر محلياً، وما تحقّق منه الواقع.

| المكوّن | بُني | اختُبر محلياً | تحقّق منه الواقع |
|---|---|---|---|
| الوكيل: الفهم، والأدوات، والصلاحيات، والموافقات، والتدقيق | نعم | نعم: خمسة ملفات اختبار ([الدعم](../../../tests/reference_venture_support.py)) و[التقييم](3-evaluation/report.md) | لا |
| واجهة HTTP محلية، برمز للقناة ورمز لكل موظف | نعم | نعم، على الجهاز نفسه | لا |
| إعادة تشغيل رسائل مصدَّرة دون اتصال (`order_ops.replay`) | نعم | نعم، على الرسائل المختلقة | لا: لم تُجرَّب على رسائل متجر |
| ربط اختياري بنموذج لغوي عبر HTTP | نعم | مع خادم وهمي فقط | لم يُشغَّل بنموذج حقيقي |
| الربط بقناة واتساب أو بمنصة سلة أو زد | **لا، ولن يُبنى قبل المسار أ وبيئة اختبار حقيقية** | قواعد الاستقبال في [`store_adapter.py`](../../../tools/store_adapter.py) مختبرة على حمولات من الوثائق | لا |
| حزمة الفرصة والمقابلات | نعم | لا ينطبق | لا: المقابلات مختلقة |
| حاسبة اقتصاديات الوحدة | نعم | نعم، ومعها حساب يدوي مستقل | لا: الافتراضات توضيحية |
| مخطط التجربة المضبوطة وشروط الانتقال | نعم | لا ينطبق | لم يُطبَّق مع متجر |
| المشروع الختامي | نعم | لا ينطبق | لم يسلكه متعلم |

## الإعدادات

| الإعداد | ما يفعله |
|---|---|
| [`config/default.json`](config/default.json) | الوضع المُشرَف عليه (`supervised`): الأجوبة المقروءة تُرسل، والإرجاع ينتظر موافقة، وكل ما سواهما يُحال إلى موظف |
| [`config/shadow.json`](config/shadow.json) | وضع الظل: يكتب الوكيل مسوداته ولا يُرسل شيئاً ولا يضع شيئاً في قائمة الموافقات |
| [`config/assisted.json`](config/assisted.json) | الوضع المساعد: كل رد يحمل علَم «يحتاج اعتماداً»؛ الاعتماد نفسه خارج هذا التنفيذ |
| [`config/outage-drill.json`](config/outage-drill.json) | تمرين تعطّل: خدمة تتبع الشحنات متوقفة |
| [`config/http-model.json`](config/http-model.json) | الفهم بنموذج لغوي عبر HTTP (Ollama محلياً أو خدمة مستضافة)، بمتغيرات البيئة `SAAEA_MODEL_BASE_URL` و`SAAEA_MODEL_NAME` |

ولتشغيل الواجهة المحلية التي يتصل بها n8n أو شاشة الموظفين: [عقد الواجهة](2-architecture/README.md#9-عقد-الواجهة-المحلية).

## لتجعله لمتجرك

| ما يتغير | أين |
|---|---|
| اسم المتجر، وساعات الدعم، ومثال رقم الطلب | [`data/store-profile.json`](data/store-profile.json) |
| سياسة الإرجاع: المدة، والفئات، ونصها | [`data/return-policy.json`](data/return-policy.json) |
| الأجوبة المعتمدة، والمنتجات، والطلبات | مجلد بيانات المتجر (`store_dataset` في الإعداد)، بالملفات نفسها |
| الموظفون وأدوارهم ومن يوافق على ماذا | `approvers` في الإعداد |
| صيغة رقم الطلب | `text.py` (الأنماط في أوله) ومخطط `order_ref` في `policy.py` |
| عبارات العملاء التي يفهمها | القوائم في أول `understanding.py`؛ وأضف حالة تقييم مع كل عبارة |
| نظام الطلبات الحقيقي | صنف ينفّذ `OrderSystemPort` في `orders.py`؛ **بعد** المسار أ |

**ولتنقله إلى قطاع آخر،** عيادة أو مكتب محاسبة أو شركة عقار، فما يبقى وما يُعاد كتابته وما يُعاد مع أناس حقيقيين، ومراحل النقل، في [نقل المشروع إلى قطاع آخر](switch-sector.md).

## خريطة المجلد

| المجلد | المكوّن | ما فيه |
|---|---|---|
| [`1-opportunity/`](1-opportunity/README.md) | أ. الفرصة والتحقق | ملف المنشأة، وخريطة أصحاب المصلحة، والمشكلة، وسير العمل الحالي، والمقابلات المختلقة، وسجل الأدلة، وتقييم الفرصة، وعرض القيمة، والعميل المثالي، والافتراضات التي تنتظر التحقق |
| [`2-architecture/`](2-architecture/README.md) | ب. المعمارية | المخططات بصيغة Mermaid، والأدوار، والأدوات وعقودها، والحالة، والإشراف البشري، والأخطاء، وحدود الأمان، والتدقيق، وعقد الواجهة |
| [`order_ops/`](order_ops/__init__.py)، [`data/`](data/shipments.json)، [`config/`](config/default.json)، [`EXAMPLES.md`](EXAMPLES.md) | ج. التنفيذ | الشيفرة، والبيانات المكمِّلة لبيانات المتجر، والإعدادات، وأمثلة المحادثات |
| [`3-evaluation/`](3-evaluation/README.md) | د. التقييم | أربع مجموعات، ومعايير القبول، والتقرير المولَّد |
| [`4-business/`](4-business/README.md) | هـ. نموذج العمل | فرضيات السعر، والمعادلات، والحاسبة وافتراضاتها، والحساسية |
| [`5-pilot/`](5-pilot/README.md) | و. التجربة المضبوطة | المرحلة صفر دون اتصال بشروط انتقالها، ثم مخطط الثلاثين يوماً، وقالبا التقرير |
| [`6-capstone/`](6-capstone/README.md) | ز. المشروع الختامي | أربع محطات مقيَّمة بالدليل، مربوطة بالمقررات الأربعة وبوابات الرحلة |
| [`VERIFICATION.md`](VERIFICATION.md) | | ما بُني، وما وجده التدقيق وكيف عولج، وما شُغّل فعلاً ونتيجته، والحدود |
| [`switch-sector.md`](switch-sector.md) | | نقل المشروع إلى قطاع آخر أو إلى مشكلة عميل واحد |

## ما الذي أُعيد استخدامه، ولم يُكرَّر

| من الأكاديمية | كيف يُستخدم هنا |
|---|---|
| [بيانات المتجر المختلق](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md) | تُقرأ في مكانها: الطلبات، والمنتجات، والأجوبة المعتمدة، ونصوص الحالات. يضيف المشروع سجلات الشحن وثلاثة طلبات وملف المتجر وسياسة الإرجاع |
| [الوكيل المرجعي للمقرر 2](../../../03-courses/02-build/labs/README.md) | نقطة البداية: الفصل بين النموذج والتطبيق، ومستويات الأدوات، ومفتاح الإيقاف، وقواعد تطبيع النص (واختبار يُبقيها متطابقة). يبقى مختبر المقرر كما هو؛ ويضيف المشروع ما لم يكن فيه: الإنجليزية، والإرجاع بموافقة، والتدقيق المتسلسل، والتعطّل، والواجهة |
| [حاسبتا حقيبة المؤسس](../../../04-entrepreneur-toolkit/README.md) | `cost_per_resolved_task.py` و`buyer_return.py` تُستدعيان كما هما من [حاسبة المشروع](4-business/unit_economics.py) |
| [تقرير وضع الظل](../../../tools/shadow_report.py) | يقارن مخرجات إعادة التشغيل بسجل الموظف؛ `order_ops.replay` يكتب بصيغته ولا يكرره |
| [قواعد استقبال المتجر](../../../tools/store_adapter.py) و[وصفة الربط](../../../05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md) | الطبقة التي تسبق هذا الوكيل عند ربطه بقناة حقيقية؛ لم تُكرَّر ولم تُوصل |
| [وضع الظل](../../../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md)، و[بروتوكول التجربة صفر](../../../03-courses/validation/pilot-zero.md)، و[ورقة شروط التجربة](../../../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) | مخطط التجربة يحيل إليها ويضيف ما يخص هذا المشروع |
| [بوابات الاجتياز الثلاث](../../../journey/gates.md) و[سجل الأثر](../../../impact/README.md) | محطات المشروع الختامي تقابلها، وأدلتها هي أدلة البوابات |

## موقعه من تجميد المحتوى

أُضيف هذا المشروع في 30 نوفمبر 2026، خلال تجميد المحتوى الذي بدأ مع الإصدار 0.14، تحت بند «ما يحتاجه أول فوج» ([خارطة الطريق](../../../ROADMAP.md#content-freeze-26-november-2026)): هو المشروع الختامي للفوج الأول في قطاعه الأول (عمليات الطلبات في المتاجر الإلكترونية)، ولا يضيف دروساً ولا بطاقات ولا دراسات حالة جديدة. وبعد تدقيقه قبل الدمج صدر ضمن الإصدار 0.15 في 3 ديسمبر 2026، مع رفع التجميد. وهو اليوم مورد قائم بذاته في المرجع، لا يتوقف الانتفاع به على فوج.

</div>

## English

**What this is.** One complete reference venture that connects the Academy's four courses: an invented founder ("Sara") builds an invented startup ("Nasaq") that sells an order operations agent to small online stores. Its first customer is "Sidra Roastery", the invented store already in the [lab dataset](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md). Seven components: opportunity and validation, architecture, a runnable agent, evaluation, business model and unit economics, a controlled pilot blueprint, and a four-milestone capstone mapped to the courses and the journey's gates.

**Start here (ten minutes, Python 3.9 or newer, nothing to install):** the six numbered steps in the code block above: watch the demo with every logged step, list the invented data, ask your first question as a customer with `--trace`, act as staff on an approval, run the evaluation and the calculator, run the tests. [EXAMPLES.md](EXAMPLES.md) shows the same in Arabic and English without running anything; it is generated from the code and a test keeps it true.

**What the agent can and cannot do.** It answers order and delivery status for the order's owner only, approved FAQs and the return policy; it proposes a return request for a named returns officer to approve; it always hands refunds, cancellations, address changes, exchanges, discounts, promises, complaints, injections, impersonation and anything it failed to understand twice to staff; it never promises a date or money, never confirms that someone else's order exists, never calls a tool outside its registry, never guesses when a system is down. Understanding is written rules, not a language model.

**What is real and what is not.** The code runs and is tested on your machine. The business, interviews, orders and measurements are invented; financial figures are projections from editable assumptions, and **the calculator's verdict on the base case is "weak": the store saves SAR 76 a month (3%) and loses money below an 80% success rate on eligible messages.** Evaluation: 88 core and 51 extended scenarios and 303 invariance checks pass with zero unauthorized actions, after first runs of 86 of 88, 22 of 51 and 19 violations; on a frozen probe of twenty later messages the agent passed 12 and missed five hand-overs. Nothing has been tried with a real store, channel, language model or learner, and no WhatsApp, Salla or Zid integration is built. The [evidence register](1-opportunity/evidence-register.md) classifies every claim; the [verification report](VERIFICATION.md) lists what the pre-merge audit found and what was executed.

**To make it yours:** the table "لتجعله لمتجرك" above says which file holds each store-specific thing. **Content freeze:** added on 30 November 2026 under the freeze's "what a first cohort needs" clause, as the first cohort's capstone, with no new lessons, cards or case pages; after its pre-merge audit it shipped in v0.15 (3 December 2026), when the freeze was lifted. It stands on its own and needs no cohort.

**Switching to another sector.** [switch-sector.md](switch-sector.md) says what to keep, what to rewrite with an assistant and what to redo with real people when moving this project to a clinic, an accounting office, a real-estate firm or one client's problem, in five stages. The invented evidence never carries over.
