# مشروع مرجعي: وكيل عمليات الطلبات لمنشأة سعودية صغيرة · Reference venture: an order operations agent for a Saudi SME

**Status:** Added 30 November 2026 · **Simulated from start to finish:** the store, the founder, the customer interviews, the orders and every measurement are invented · Code tested locally ([verification report](VERIFICATION.md)) · Not tried with a real store, a real channel or learners · Educational

<div dir="rtl">

> **ما الذي تراه هنا، وما الذي لا تراه.** مشروع ريادي كامل من مشكلة تجارية إلى تجربة مضبوطة مع عميل، مبنيّ على منشأة مختلقة. الشيفرة تعمل وتُختبر آلياً على جهازك، والأرقام التجارية إسقاطات من افتراضات مكتوبة. **لا شيء هنا دليل على طلب في السوق أو على أداء الوكيل مع عملاء حقيقيين.** ما تحقّق منه فعلاً وما لم يُتحقّق منه مفصّل في [سجل الأدلة](1-opportunity/evidence-register.md) و[تقرير التحقق](VERIFICATION.md).

## لماذا هذا المشروع

في الأكاديمية أربعة مقررات، وإطار معرفة، ووكلاء وقوالب وحاسبات، ورحلة من اثني عشر أسبوعاً. ما كان ينقصها مثال واحد يجمع ذلك كله في مشروع يعمل: كيف تتحول مشكلة لدى متجر إلكتروني في المملكة إلى وكيل يؤدي عملاً فعلياً، ثم إلى عرض تجاري، ثم إلى تجربة مضبوطة يقبلها صاحب المتجر. هذا المشروع هو ذلك المثال، ويُستخدم مشروعاً تطبيقياً ختامياً ([المشروع الختامي](6-capstone/README.md)) يقابل مراحل [رحلة المشروع](../../../journey/README.md) الأربع.

**القصة باختصار.** «سارة»، مؤسِّسة مختلقة، تبني شركة ناشئة اسمها «نسَق» (اسم مختلق) تقدّم وكيلاً لعمليات الطلبات للمتاجر الإلكترونية الصغيرة. عميلتها الأولى «محمصة سدرة»، المتجر المختلق نفسه الذي في [بيانات المختبر](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md): متجر للبن المختص في الرياض، تملكه «هند»، ويستقبل يومياً رسائل عن حالة الطلبات وموعد التوصيل والإرجاع.

## الأسئلة الخمسة، وأين يُجاب عن كل منها

| السؤال | أين | ما يُظهره المشروع | ما لا يُظهره |
|---|---|---|---|
| هل هناك مشكلة تجارية تستحق الحل؟ | [الفرصة والتحقق](1-opportunity/README.md) | طريقة بناء الدليل: ملازمة سير العمل، ومقابلات، وتصنيف كل دليل، وتقدير مُعلَن الافتراضات لحجم المشكلة | أن متجراً حقيقياً يعاني هذه المشكلة بهذا الحجم. المقابلات مختلقة |
| هل يستطيع وكيل أن يحلها بموثوقية؟ | [المعمارية](2-architecture/README.md) و[التقييم](3-evaluation/README.md) | وكيل يعمل بالعربية والإنجليزية، بصلاحيات تفرضها الشيفرة، ويجتاز 88 سيناريو مكتوباً ومعايير قبول وُضعت قبل التشغيل | الأداء على رسائل عملاء حقيقيين. السيناريوهات كتبها من كتب القواعد |
| هل يُظهر قيمة تجارية قابلة للقياس؟ | [التقييم](3-evaluation/README.md) و[نموذج العمل](4-business/README.md) | ما يُقاس وكيف يُقاس: نسبة الحل دون موظف، والوقت الموفَّر، وتكلفة الرسالة المحلولة | قيمة مَقيسة. كل رقم مالي إسقاط من افتراضات |
| هل يتبنّاه عميل ويدفع مقابله؟ | [نموذج العمل](4-business/README.md) و[التجربة المضبوطة](5-pilot/README.md) | فرضيات سعر، وحاسبة بافتراضات قابلة للتعديل، ومخطط تجربة لثلاثين يوماً | أن أحداً قبل السعر أو دفع |
| هل يعمل بأمان وموثوقية واستدامة؟ | [المعمارية](2-architecture/README.md) و[التجربة المضبوطة](5-pilot/README.md) | سجل تدقيق متسلسل، وموافقة بشرية على كل إجراء ذي أثر، ومفتاح إيقاف، وسلوك محدد عند تعطل الخدمات | تشغيلاً فعلياً، أو مراجعة أمنية أو قانونية مستقلة |

## حالة كل مكوّن

نفرّق في الأكاديمية بين ما بُني، وما اختُبر محلياً، وما تحقّق منه الواقع.

| المكوّن | بُني | اختُبر محلياً | تحقّق منه الواقع |
|---|---|---|---|
| الوكيل: الفهم، والأدوات، والصلاحيات، والموافقات، والتدقيق | نعم | نعم، [الاختبارات](../../../tests/test_reference_venture.py) و[التقييم](3-evaluation/report.md) | لا |
| واجهة HTTP محلية بمفتاحين منفصلين | نعم | نعم، باختبارات آلية على الجهاز نفسه | لا |
| ربط اختياري بنموذج لغوي عبر HTTP | نعم | مع خادم وهمي فقط | لم يُشغَّل بنموذج حقيقي |
| الربط بقناة واتساب أو بمنصة سلة أو زد | لا: الوكيل يقرأ نظام طلبات محاكى | قواعد الاستقبال في [`store_adapter.py`](../../../tools/store_adapter.py) مختبرة على حمولات مبنية من الوثائق | لا |
| حزمة الفرصة والمقابلات | نعم | لا ينطبق | لا: المقابلات مختلقة |
| حاسبة اقتصاديات الوحدة | نعم | نعم | لا: الافتراضات توضيحية |
| مخطط التجربة المضبوطة | نعم | لا ينطبق | لم يُطبَّق مع متجر |
| المشروع الختامي | نعم | لا ينطبق | لم يسلكه متعلم |

## التشغيل في خمس دقائق

لا يحتاج إلى مفتاح ولا اتصال ولا مكتبة خارجية: Python 3.9 أو أحدث فقط.

</div>

```bash
git clone https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy.git
cd saudi-agentic-ai-entrepreneurship-academy/06-case-studies/reference-ventures/saudi-sme-order-operations

python3 -m order_ops.cli demo                                   # the workflows end to end, with an approval
python3 -m order_ops.cli ask --from 0500000101 "وين طلبي S-2001؟"
python3 -m order_ops.cli ask --from 0500000120 "I want to return S-2027"
python3 -m order_ops.cli approvals                              # what waits for a person
python3 -m order_ops.cli approve A-0001 --by noura              # a returns officer approves
python3 -m order_ops.cli audit --verify                         # the audit chain is intact
python3 -m order_ops.evaluate                                   # 88 scenarios against the acceptance criteria
python3 4-business/unit_economics.py                            # the venture's numbers, from assumptions.json

cd ../../.. && python3 -m unittest tests.test_reference_venture # the automated tests
```

<div dir="rtl">

الحالة المحلية (المحادثات، والموافقات، وسجل التدقيق) تُحفظ في مجلد `var/` داخل المشروع، وهو مستبعد من Git. احذفه لتبدأ من جديد. ولتغيير طريقة العمل استخدم `--config`:

| الإعداد | ما يفعله |
|---|---|
| [`config/default.json`](config/default.json) | الوضع المُشرَف عليه (`supervised`): الأجوبة المقروءة تُرسل، والإرجاع ينتظر موافقة، وكل ما سواهما يُحال إلى موظف |
| [`config/shadow.json`](config/shadow.json) | وضع الظل: يكتب الوكيل مسوداته ولا يُرسل شيئاً ولا يضع شيئاً في قائمة الموافقات |
| [`config/assisted.json`](config/assisted.json) | الوضع المساعد: كل رد مسودة يعتمدها موظف قبل الإرسال |
| [`config/outage-drill.json`](config/outage-drill.json) | تمرين تعطّل: خدمة تتبع الشحنات متوقفة |
| [`config/http-model.json`](config/http-model.json) | الفهم بنموذج لغوي عبر HTTP (Ollama محلياً أو خدمة مستضافة)، بمتغيرات البيئة `SAAEA_MODEL_BASE_URL` و`SAAEA_MODEL_NAME` |

ولتشغيل الواجهة المحلية التي يتصل بها n8n أو شاشة الموظفين، انظر [عقد الواجهة](2-architecture/README.md#9-عقد-الواجهة-المحلية).

## خريطة المجلد

| المجلد | المكوّن | ما فيه |
|---|---|---|
| [`1-opportunity/`](1-opportunity/README.md) | أ. الفرصة والتحقق | ملف المنشأة، وخريطة أصحاب المصلحة، والمشكلة، وسير العمل الحالي، والمقابلات المختلقة، وسجل الأدلة، وتقييم الفرصة، وعرض القيمة، والعميل المثالي، والافتراضات التي تنتظر التحقق |
| [`2-architecture/`](2-architecture/README.md) | ب. المعمارية | المخططات بصيغة Mermaid، والأدوار، والأدوات، والحالة، والإشراف البشري، والأخطاء، وحدود الأمان، والتدقيق، وعقد الواجهة |
| [`order_ops/`](order_ops/__init__.py)، [`data/`](data/shipments.json)، [`config/`](config/default.json) | ج. التنفيذ | الشيفرة، والبيانات المكمِّلة لبيانات المتجر، والإعدادات |
| [`3-evaluation/`](3-evaluation/README.md) | د. التقييم | السيناريوهات، ومعايير القبول، والتقرير المولَّد |
| [`4-business/`](4-business/README.md) | هـ. نموذج العمل | فرضيات السعر، والتكاليف، والحاسبة وافتراضاتها |
| [`5-pilot/`](5-pilot/README.md) | و. التجربة المضبوطة | مخطط التجربة، وخطة القياس لثلاثين يوماً، وقالبا تقريري اليوم 30 واليوم 180 |
| [`6-capstone/`](6-capstone/README.md) | ز. المشروع الختامي | أربع محطات مقيَّمة بالدليل، مربوطة بالمقررات الأربعة وبوابات الرحلة |
| [`VERIFICATION.md`](VERIFICATION.md) | | ما بُني، وما شُغّل فعلاً ونتيجته، والحدود، وما يلزم قبل أي تجربة حقيقية |

## ما الذي أُعيد استخدامه، ولم يُكرَّر

| من الأكاديمية | كيف يُستخدم هنا |
|---|---|
| [بيانات المتجر المختلق](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md) | تُقرأ في مكانها: الطلبات، والمنتجات، والأجوبة المعتمدة، ونصوص الحالات. يضيف المشروع سجلات الشحن وثلاثة طلبات فقط |
| [الوكيل المرجعي للمقرر 2](../../../03-courses/02-build/labs/README.md) | نقطة البداية: الفصل بين النموذج والتطبيق، ومستويات الأدوات، ومفتاح الإيقاف، وقواعد تطبيع النص (واختبار يُبقيها متطابقة). يضيف المشروع ما لم يكن فيه: الإنجليزية، والإرجاع بموافقة، والتدقيق المتسلسل، والتعطّل، والواجهة |
| [حاسبتا حقيبة المؤسس](../../../04-entrepreneur-toolkit/README.md) | `cost_per_resolved_task.py` و`buyer_return.py` تُستدعيان كما هما من [حاسبة المشروع](4-business/unit_economics.py) |
| [قواعد استقبال المتجر](../../../tools/store_adapter.py) و[وصفة الربط](../../../05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md) | الطبقة التي تسبق هذا الوكيل عند ربطه بقناة حقيقية؛ لم تُكرَّر |
| [وضع الظل](../../../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md)، و[بروتوكول التجربة صفر](../../../03-courses/validation/pilot-zero.md)، و[ورقة شروط التجربة](../../../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) | مخطط التجربة يحيل إليها ويضيف ما يخص هذا المشروع |
| [البوابات الثلاث](../../../journey/gates.md) و[سجل الأثر](../../../impact/README.md) | محطات المشروع الختامي تقابلها، وأدلتها هي أدلة البوابات |

## موقعه من تجميد المحتوى

المحتوى مجمَّد منذ الإصدار 0.14 إلى أن يُنجَز أول فوج، ويستمر خلال التجميد «ما يحتاجه أول فوج» ([خارطة الطريق](../../../ROADMAP.md#content-freeze-26-november-2026)). أُضيف هذا المشروع تحت هذا البند: هو المشروع الختامي للفوج الأول في قطاعه الأول (عمليات الطلبات في المتاجر الإلكترونية)، ولا يضيف دروساً ولا بطاقات ولا دراسات حالة جديدة. ولا يرتبط به رقم إصدار إلى أن يُراجَع وتجتاز الفحوص.

</div>

## English

**What this is.** One complete reference venture that connects the Academy's four courses: an invented founder ("Sara") builds an invented startup ("Nasaq") that sells an order operations agent to small online stores. Its first customer is "Sidra Roastery", the invented store already in the [lab dataset](../../../05-agentic-ai-lab/datasets/ecommerce-store/README.md). The folders hold seven components: opportunity and validation, architecture, a runnable agent, evaluation, business model and unit economics, a controlled pilot blueprint, and a four-milestone capstone mapped to the courses and the journey's gates.

**What is real and what is not.** The code runs and is tested on your machine, with no key, no network and no third-party package. The business, interviews, orders and measurements are invented; financial figures are projections from editable, illustrative assumptions. Nothing here is customer validation or a measured result. The [evidence register](1-opportunity/evidence-register.md) classifies every claim, and the [verification report](VERIFICATION.md) states what was executed and with what result.

**The agent.** Arabic (Modern Standard and common Saudi dialect) and English, including Arabic typed in Latin letters. It identifies the intent; looks up only the verified sender's own orders; reports delivery status from carrier events; checks return eligibility against the store's approved policy and records eligible returns for a named returns officer to approve; refuses medical or religious advice and requests for other people's data; and hands everything consequential (refunds, cancellations, address changes, discounts, complaints) to staff. Code, not the model, extracts order numbers, checks ownership, enforces tool levels and approvals, and writes every reply from tool results. Every step is written to a hash-chained audit log with masked identifiers. When a service is down it retries once, then says so and hands over; it never guesses.

**Quick start:** see the commands above. **Content freeze:** added under the roadmap's "what a first cohort needs" clause, as the first cohort's capstone; no new lessons, cards or case pages, and no version number until it has been reviewed.
