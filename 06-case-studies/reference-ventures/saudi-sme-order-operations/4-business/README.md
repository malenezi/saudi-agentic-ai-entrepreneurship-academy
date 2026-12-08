# هـ. نموذج العمل واقتصاديات الوحدة · E. Business model and unit economics

<div dir="rtl">

[المشروع المرجعي](../README.md) · [الافتراضات](assumptions.json) · [الحاسبة](unit_economics.py) · [مخرجاتها](unit-economics-output.md)

> **كل رقم في هذه الصفحة إسقاط من افتراضات توضيحية، لا نتيجة تجارية متحقَّق منها.** لم يُعرض سعر على أحد ولم يدفع أحد. القيم كلها في [`assumptions.json`](assumptions.json)، ولكل منها وحدة وأساس (افتراض توضيحي، أو من بيانات المتجر المختلق، أو فرضية سعر) وملاحظة. عدّلها وأعد التشغيل.

> **الخلاصة أولاً: الحالة الأساسية ضعيفة.** بالافتراضات المكتوبة يوفّر المتجر 76 ريالاً شهرياً، أي 3% مما يكلّفه العمل اليوم، ويخسر إن حلّ الوكيل أقل من 80% من الرسائل التي يُفترض أن يحلها. هذا لا يكفي وحده سبباً للشراء. لا نجمّل الرقم؛ الحاسبة تطبع هذا الحكم بنفسها، والخطوة التالية قياس الافتراضات على رسائل متجر حقيقي، لا تعديلها حتى تبدو أفضل.

## 1. العميل المستهدف وعرض القيمة

العميل المثالي الأولي وعرض القيمة في [حزمة الفرصة](../1-opportunity/README.md#9-العميل-المثالي-الأولي): متجر إلكتروني من 600 إلى 3,000 رسالة شهرياً، فيه موظف إلى ثلاثة على واتساب، وصاحبه يقرر الشراء، وله سياسة إرجاع مكتوبة. يشتري ردوداً صحيحة من بيانات متجره في أي ساعة، دون وعود ودون إرجاع خارج السياسة.

## 2. نموذج الإيراد وفرضيات السعر

**خدمة مُنتَجة باشتراك شهري** ([الوحدة 3.2](../../../../03-courses/03-launch/lessons/3-2-business-models-for-agentic-ventures.md)): المتجر يدفع رسماً ثابتاً يشمل التشغيل والمراقبة والتقرير الشهري وتحديث المحتوى المعتمد. لا يُباع ترخيص برمجيات، ولا يُحاسب المتجر بالرسالة.

| الفرضية | القيمة | من أين جاءت | كيف تُختبر |
|---|---|---|---|
| الاشتراك الشهري | 900 ريال | دون الرقمين اللذين قيلا في المقابلات المختلقة (1,000، و1,500 إلى 2,000) | سؤال السعر في ثماني مقابلات، ثم عرض التجربة التشغيلية المدفوعة |
| رسم الإعداد | 1,500 ريال | يُحسم من أول شهر إن استمر المتجر بعد التجربة | قبول المتجر أو رفضه في التفاوض |
| رسم التجربة | 1,800 ريال لستة أسابيع | مثل [مثال المقرر 3](../../../../03-courses/03-launch/examples/worked-example-launch-pack.md)؛ يغطي تكلفة تشغيل التجربة | منشأة تدفعه فعلاً: هذا شرط [بوابة الاجتياز 3](../../../../journey/gates.md#بوابة-الاجتياز-3-إثبات-سداد-المنشأة-مقابل-التجربة) |
| بديل يُختبر لاحقاً | سعر لكل رسالة محلولة | ينقل خطر نسبة الحل إلى المزوّد، ويصعب على المتجر توقّعه | بعد أول ثلاثة عملاء |

## 3. الافتراضات التي يقوم عليها كل شيء

| الافتراض | القيمة | أساسه | كيف يُقاس |
|---|---|---|---|
| رسائل العملاء شهرياً | 1,500 | توضيحي | سجل القناة لأسبوعين |
| دقائق الموظف للرسالة | 3 | توضيحي | ساعة إيقاف لخمسين رسالة |
| تكلفة دقيقة الموظف | 0.60 ريال | توضيحي | الأجر الشامل من المتجر نفسه |
| **نسبة الرسائل المؤهلة** (ما يُفترض أن يجيب عنه الوكيل بنفسه) | 46% | 39 من 85 رسالة في بيانات المتجر المختلق | تصنيف أسبوع من رسائل المتجر (المسار أ) |
| **نسبة النجاح في المؤهل** (ردّ يقبله الموظف دون تعديل) | 85% | توضيحي: القيمة الافتراضية في حاسبة الحقيبة. **التقييم المحاكى هنا لا يقيسها** | عمود `draft_ok` في سجل الموظف (المسار أ، ثم الظل) |
| دقائق إضافية بعد محاولة فاشلة | 1 | توضيحي | مقارنة زمن الرسائل المحوَّلة قبل وبعد |
| وقت الموظف في الرسالة المحوَّلة | مثل اليوم (نسبة 1.0) | توضيحي: الملخص قد يوفّر قليلاً والتأخير قد يكلّف قليلاً | يُقاس في الظل |
| طلبات الإرجاع | 2% من الرسائل، دقيقة موافقة لكل منها | توضيحي | سجل الإرجاع |
| تكلفة الرسالة على المزوّد | نموذج للفهم فقط (قرابة 0.015 ريال)، وبنية 0.02، ومراجعة جودة لـ5% من الرسائل (0.125) | توضيحي؛ أسعار النموذج مكان حفظ، وتُستبدل بقائمة المزوّد | فواتير فعلية |
| خدمة المتجر الواحد | استضافة 100 ريال، ودعم ساعة، وصيانة نصف ساعة، بـ150 ريالاً للساعة | توضيحي | سجل وقت المزوّد |
| الإعداد والاستحواذ | 24 ساعة إعداد؛ 20 ساعة بيع و500 ريال تسويق لكل عميل | توضيحي | أول ثلاثة عملاء |
| التكاليف الثابتة والتسرب | 20,000 ريال شهرياً؛ تسرب 3% شهرياً | توضيحي، بلا دليل | تقييم الاستمرارية وقياس النتائج في اليوم 180 |

**ما لا تحسبه الحاسبة، ويجب أن يعرفه من يقرأ أرقامها:**

- **الوفر وقتٌ لا نقد.** الموظف براتب شهري؛ الدقائق الموفّرة لا تصير ريالات إلا إذا قلّت ساعات مدفوعة أو صُرف الوقت في عمل يدرّ دخلاً.
- رسوم قناة واتساب على المتجر نفسه، ولم تُدرج.
- قيمة الرد خارج الدوام، ومنع الوعود والإرجاع خارج السياسة، وأثر رد خاطئ في سمعة المتجر: لا سعر لها هنا.
- «متاجر تغطي التكاليف الثابتة» لا تشمل تكلفة الوصول إلى هذا العدد من المتاجر ولا تعويض من يتسرب منها.

## 4. المعادلات

</div>

```text
Store (the customer), per month
  resolved            = inquiries x eligible_share x success_on_eligible
  failed attempts     = inquiries x eligible_share x (1 - success_on_eligible)
  handed to staff     = inquiries - resolved
  cost today          = inquiries x staff_minutes_per_inquiry x staff_minute_cost
  left with staff     = handed x (staff_minutes_per_inquiry x handover_time_ratio) x staff_minute_cost
                        + failed attempts x failed_extra_staff_minutes x staff_minute_cost
                        + inquiries x return_requests_share x approval_minutes x staff_minute_cost
  cost with service   = monthly_fee + left with staff
  real saving         = cost today - cost with service              (staff TIME freed; cash only if hours are cut)
  break-even success  = the success_on_eligible at which real saving = 0, holding everything else
  payback on set-up   = (setup_fee + own_setup_hours x staff_hour_cost) / real saving

Venture (the vendor)
  cost per message    = model calls x (in_tokens x in_price + out_tokens x out_price) / 1e6
                        + infrastructure_per_message + quality_review_share x quality_review_minutes x venture_minute_cost
  cost per resolved   = cost per message / (eligible_share x success_on_eligible)
  cost to serve       = inquiries x cost per message + hosting
                        + (support_hours + maintenance_hours) x venture_hour_cost
  gross margin        = monthly_fee - cost to serve
  acquisition (CAC)   = sales_hours_per_customer_won x venture_hour_cost + marketing_per_customer_won
  onboarding, net     = onboarding_hours x venture_hour_cost - setup_fee
  payback             = (CAC + onboarding, net) / gross margin
  lifetime value      = gross margin / monthly_churn
  break-even stores   = fixed_costs_per_month / gross margin        (ignores the cost of acquiring them)
  pilot running cost  = 2 weeks of comparing every draft (half a minute each) + 6 weeks of message costs
                        + 1.5 months of hosting                      (onboarding is counted separately)
```

<div dir="rtl">

يطبعها الأمر `python3 unit_economics.py --formulas`، ويفحص اختبار أن هذه الصفحة تحملها كما هي. واختبار آخر يعيد حساب الحالة الأساسية من هذه المعادلات دون شيفرة الحاسبة، وثالث يتحقق أن الوفر يساوي صفراً عند نسبة التعادل.

## 5. النتائج

من [`unit-economics-output.md`](unit-economics-output.md) كما تولّده الحاسبة. **كلها توضيحية.**

| الحالة الأساسية | القيمة |
|---|---|
| رسائل تُحل دون موظف | 39% (586 رسالة شهرياً) |
| تكلفة الرسالة المحلولة على المزوّد، مقابل سعرها الفعلي | 0.41 مقابل 1.53 ريال |
| تكلفة العمل على المتجر اليوم، ومع الخدمة | 2,700 مقابل 2,624 ريالاً شهرياً |
| **وفر المتجر الفعلي** | **76 ريالاً شهرياً (3%)**، و27 ساعة من وقت الموظفين |
| **نسبة النجاح في المؤهل التي يتعادل عندها المتجر** | **80%** (أي 37% من كل الرسائل محلولة) |
| استرداد المتجر لتكلفة الإعداد | 23.7 شهراً |
| الهامش الإجمالي لكل متجر | 335 ريالاً شهرياً (37%) |
| أشهر استرداد الاستحواذ والإعداد | 16.7 |
| متاجر تغطي التكاليف الثابتة | 60 |
| التجربة: تكلفة تشغيلها على المزوّد مقابل رسمها | 1,349 مقابل 1,800 ريال |

| السيناريو | ما يتغير | محلول | وفر المتجر | تعادل النجاح | الهامش | متاجر للتعادل |
|---|---|---|---|---|---|---|
| **متحفظ** | مؤهل 35%، نجاح 70%، دقيقتان للرسالة، دعم ساعتان | 24% | **−572 ريالاً (−32%)** | لا يُبلغ | 21% | 108 |
| **أساسي** | | 39% | **76 ريالاً (3%)** | 80% | 37% | 60 |
| **متفائل** | مؤهل 60%، نجاح 95%، 4 دقائق للرسالة، دعم نصف ساعة | 57% | **1,107 ريالات (31%)** | 54% | 46% | 49 |
| سقف: كل مؤهل يُحل | نجاح 100% | 46% | 324 ريالاً (12%) | 80% | 37% | 60 |
| سعر أعلى | 1,200 ريال | 39% | −224 ريالاً (−8%) | 99% | 53% | 32 |
| متجر أكبر | 3,000 رسالة بـ1,500 ريال | 39% | 451 ريالاً (8%) | 71% | 46% | 29 |

**حساسية وفر المتجر لافتراض واحد في كل مرة** (ريال شهرياً، والباقي عند الأساس):

| الافتراض | عند الأدنى | عند الأعلى |
|---|---|---|
| رسائل شهرياً: 800 ثم 3,000 | −380 | 1,051 |
| تكلفة دقيقة الموظف: 0.40 ثم 0.90 | −250 | 563 |
| دقائق الرسالة: 2 ثم 4 | −276 | 428 |
| نسبة المؤهل: 30% ثم 60% | −270 | 378 |
| الاشتراك: 600 ثم 1,200 | 376 | −224 |
| النجاح في المؤهل: 70% ثم 95% | −173 | 241 |

## 6. قراءة الأرقام

1. **الحالة الأساسية لا تصنع سبباً للشراء.** 76 ريالاً شهرياً، وقتاً لا نقداً، دون عتبة العشرة في المئة التي تعتمدها الحاسبة. وكان الرقم في النسخة الأولى من هذه الصفحة 324 ريالاً، لأنها افترضت أن كل رسالة مؤهلة تُحل وأن المحاولة الفاشلة لا تكلّف شيئاً؛ هو الآن سيناريو «السقف» في الجدول.
2. **ثلاثة من ستة افتراضات تقلب الإشارة وحدها.** حجم أقل، أو دقائق أقل، أو أجر أقل، ويصبح الوفر خسارة. فالعميل المثالي أضيق مما في حزمة الفرصة: متجر كثير الرسائل، رسالته تستغرق وقتاً فعلياً.
3. **السيناريو المتحفظ خاسر بوضوح،** وهو ليس متشائماً: دقيقتان للرسالة ونجاح 70% أرقام يمكن أن يُظهرها أول متجر.
4. **رفع السعر يحسّن المزوّد ويمحو قيمة المتجر.** عند 1,200 ريال يحتاج المتجر إلى نجاح 99% ليتعادل.
5. **المشروع نفسه بعيد عن التعادل:** قرابة 60 متجراً لتغطية 20,000 ريال شهرياً، دون حساب تكلفة الوصول إليها، و17 شهراً لاسترداد تكلفة كل عميل.
6. **إن كان للعرض قيمة فهي خارج الحاسبة:** الرد في الثانية صباحاً، وألا يَعِد موظف بموعد ليس في النظام، وألا يُقبل إرجاع خارج السياسة. هذه تُباع بدليل من فترة الظل، لا بجدول وفر.

**القرار الموصى به:** لا يُعرض سعر ولا يُبنى ربط قبل [المسار أ](../5-pilot/README.md#المرحلة-صفر-التقييم-دون-اتصال-المسار-أ): أسبوع من رسائل متجر حقيقي يقيس الافتراضات الثلاثة الأثقل (نسبة المؤهل، والنجاح فيه، ودقائق الرسالة). إن جاءت دون التعادل فالنتيجة الصادقة «لا»، أو عميل مختلف، أو سعر مختلف.

## 7. استخدام الحاسبة

</div>

```bash
cd 06-case-studies/reference-ventures/saudi-sme-order-operations/4-business
python3 unit_economics.py                                        # base case, scenarios, sensitivity, verdict
python3 unit_economics.py --set agent.success_on_eligible=0.7 --set pricing.monthly_fee=1000
python3 unit_economics.py --formulas
cp assumptions.json my-store.json                                # edit the values, then:
python3 unit_economics.py --assumptions my-store.json
python3 unit_economics.py --markdown > unit-economics-output.md  # after changing assumptions.json
```

<div dir="rtl">

**كيف بُنيت.** لا تعيد كتابة حاسبات الأكاديمية: تكلفة الرسالة المحلولة من [`cost_per_resolved_task.py`](../../../../04-entrepreneur-toolkit/cost_per_resolved_task.py)، ووفر المتجر من [`buyer_return.py`](../../../../04-entrepreneur-toolkit/buyer_return.py)، كما هما. وتضيف فوقهما ما يحتاجه مشروع كامل. وترفض القيم غير المعقولة (نسبة فوق 1، قيمة سالبة) برسالة واضحة.

## 8. ما تحقّق منه وما لم يُتحقّق

| | الحالة |
|---|---|
| المعادلات تعطي ما تقوله، والحالة الأساسية تطابق حساباً يدوياً مستقلاً | مختبر آلياً |
| ملف المخرجات والمعادلات في هذه الصفحة تطابق الحاسبة؛ وأرقام هذه الصفحة الرئيسة تُفحص | مختبر آلياً؛ جداول العربية أعلاه منقولة يدوياً |
| نسبة المؤهل 46% | من بيانات مختلقة، لا من متجر |
| النجاح 85%، والدقائق، والأجر، والحجم، والتسرب، والاستحواذ، والتكاليف الثابتة | افتراضات |
| أن متجراً يقبل 900 ريال | لم يُسأل أحد |

</div>

## English

**Verdict first: the base case is weak, and this page says so.** With the written assumptions the store saves **SAR 76 a month (3%)**, in staff time rather than cash, and loses money unless the agent resolves at least **80%** of the messages it is meant to handle (37% of all messages). The calculator prints that verdict itself.

**What changed in the audit.** The first version used one "resolution rate" of 46%, which is the share of messages the agent is *meant* to answer in the invented dataset. That treated every eligible message as resolved and gave SAR 324 (12%); it is now the "ceiling" scenario. The model separates `eligible_share` (0.46, from the dataset) from `success_on_eligible` (0.85, an assumption the simulated evaluation does not measure) and charges one extra staff minute for a failed attempt.

**Model:** a monthly subscription (hypothesis SAR 900, SAR 1,500 set-up credited on conversion, SAR 1,800 six-week pilot). **Formulas** are printed above and by `--formulas`; a test recomputes the base case by hand, another checks that the saving is zero at the break-even rate. **Scenarios (all illustrative):** conservative −SAR 572, base SAR 76, optimistic SAR 1,107; a higher price erases the store's saving; a larger store reaches SAR 451. **Sensitivity:** volume, minutes per message and staff cost each flip the sign on their own. **Not priced:** answers outside working hours, fewer wrong promises, channel fees, the cost of acquiring the stores needed to break even (about 60). **Recommended decision:** quote no price and build no integration until Route A of the pilot has measured eligible share, success on eligible and minutes per message on one real store's messages.
