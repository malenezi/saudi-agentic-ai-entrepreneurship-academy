# منصة فرص الذكاء الاصطناعي الوكيلي · Opportunity Exchange

**Status:** Added 2 December 2026 · a registry and a validator, nothing more · **Opportunities registered: 0** · No business has submitted one, no reviewer has validated one, and no builder has been matched · Not reviewed by a lawyer · **Roadmap v0.16:** Horizon 4. Kept as built; public submissions open only after three records from pilot zero pass validation and the host terms are reviewed by a lawyer ([roadmap](../ROADMAP.md#horizon-4-ecosystem-expansion-and-network-effects--gated-on-horizon-3))

<div dir="rtl">

## ما هذه المنصة وما ليست

سجل مفتوح لمشكلات تشغيلية حقيقية في منشآت سعودية، يُكتب كل منها بصيغة واحدة تتيح لفريق بناء أن يقرر هل يتبناها. هي **ملفات وأداة تحقق**، لا سوق إلكتروني: لا حسابات ولا مدفوعات ولا خادم.

**السجل فارغ اليوم.** لم تُسجَّل أي فرصة حقيقية، ولن يُضاف إلى `records/` شيء حتى توافق منشأة كتابةً. أما [المثال](examples/OPP-EXAMPLE-001.json) فمختلق ومعلَن، ويقع في مجلد منفصل ترفض الأداة وجوده في السجل.

## ثلاث درجات للسرية

المستودع علني، فلا تتّسع له كل الدرجات:

| الدرجة | أين تُحفظ | ما يظهر للجميع |
|---|---|---|
| `public` علنية | ملف في `records/` | كل ما في الملف، بموافقة كتابية |
| `anonymized` مجهَّلة | ملف في `records/` بلا هوية | القطاع، وفئة الأثر، والمشكلة. لا اسم ولا روابط ولا مبالغ دقيقة |
| `confidential-pointer` سرّية | **خارج المستودع**، عند قائد الفوج | مؤشر فقط: الرمز والقطاع والحالة وعبارة «متاحة بعد اتفاق». لا شيء من المشكلة |

لا يُقبل في المستودع ملف بدرجة `confidential`، وترفضه الأداة. والمعلومة السرّية لا تُكتب في نموذج الإبلاغ العلني: يُراسَل بها قائد الفوج خارج GitHub.

## الحالات

`SUBMITTED` ← `SCREENING` ← `VALIDATED` ← `AVAILABLE` ← `MATCHED` ← `IN_DEVELOPMENT` ← `PILOTING` ← `RESOLVED`، إضافةً إلى `REJECTED` و`WITHDRAWN` و`ARCHIVED`. الانتقال خطوة واحدة في كل مرة، ولا يتخطى حالة. السجل يحفظ التاريخ في `status_history`.

| الحالة | شرط بلوغها (تفحص الأداة منه ما يمكن فحصه آلياً) |
|---|---|
| `VALIDATED` فما بعدها | مراجعان مختلفان، ودليل واحد على الأقل رآه مراجع، وأثر مقدَّر موسوم «seen». هذه حدود دنيا آلية، ويبقى حكم المراجعَين على جودة الدليل |
| `MATCHED` فما بعدها | اتفاق استضافة موقّع (`host_agreement_signed`) |
| `RESOLVED` | نتيجة بوابة الاجتياز 3 أو توقف موثّق، لا مجرد الإطلاق |
| `WITHDRAWN` | بطلب المنشأة في أي وقت، ويُحذف محتوى السجل ويبقى هيكل فارغ: الرمز والحالة والتاريخ فقط |

## حقول السجل

| الحقل | المعنى |
|---|---|
| `schema_version`، `id`، `synthetic` | الإصدار `"1"`؛ الرمز `OPP-2027-001`؛ وعلامة المثال المختلق |
| `classification`، `consent` | الدرجة؛ وموافقة كتابية مؤرخة |
| `status`، `status_history` | الحالة الحالية؛ وتاريخ الانتقالات |
| `industry`، `business_function` | القطاع والوظيفة |
| `problem`، `current_process`، `limitations` | المشكلة، وكيف يُؤدّى العمل اليوم، وما يعيبه |
| `frequency` | `count` و`unit` (`per-day`، `per-week`، `per-month`) و`basis`: أساس القياس |
| `impact` | `band` (`under-5k`، `5k-25k`، `25k-100k`، `over-100k` ريال شهرياً)، و`basis`، و`date`، و`evidence` (`claimed` أو `seen`) |
| `agentic_application` | الاستخدام المقترح للوكيل |
| `integrations` | الأنظمة التي يلزم الاتصال بها |
| `data` | `availability` (`none`، `limited`، `available`) و`sensitivity` (`public`، `internal`، `personal`، `sensitive-personal`) |
| `human_oversight`، `security_regulatory` | الإشراف البشري المطلوب؛ والاعتبارات الأمنية والتنظيمية |
| `buyer`، `pilot_scope` | المشتري المحتمل؛ ونطاق التجربة المقترح |
| `validation` | `reviewers`، و`evidence` (لكل دليل `kind` و`description` و`seen_by_reviewer`)، و`host_agreement_signed` |
| `available_under_agreement` | في المؤشر السرّي فقط، مع `industry` |

## ما ترفضه الأداة

`python3 tools/check_opportunities.py` تعمل ضمن `make check` وفي CI. ترفض: سجلاً سرّياً، وبريداً إلكترونياً، وسلسلة من تسعة أرقام فأكثر (جوال أو سجل تجاري أو حساب)، وآيبان، وموافقة غائبة، وحالة تخطّت خطوة أو تفتقر إلى دليلها، ومبلغاً دقيقاً أو رابطاً في سجل مجهَّل. ولرفض أسماء منشآت بعينها، يضع قائد الفوج قائمة أسماء في ملف **خارج المستودع** ويشير إليه بالمتغير `SAAEA_OPP_DENYLIST`.

> **حدّ الأداة.** هي شبكة أمان لا بديل عن القراءة. يقرأ مراجع بشري كل سجل قبل دمجه، فلا تكشف الأداة هوية منشأة تُوصَف بكلمات لا تتضمن اسمها.

## كيف تسجّل فرصة

منشأة: افتح [نموذج الإبلاغ](../.github/ISSUE_TEMPLATE/opportunity-submission.md) دون أي اسم أو بيانات عملاء. وإن كانت المعلومات سرّية فاكتب في البلاغ نوع النشاط وحده، ونتواصل معك لأخذ التفاصيل خارج GitHub. فريق بناء: السجل يبدأ فارغاً، وأقرب ما يوجد اليوم إلى فرصة هو [طلب استضافة تجربة](../.github/ISSUE_TEMPLATE/host-business-offer.md) و[المشروع المرجعي](../06-case-studies/reference-ventures/saudi-sme-order-operations/README.md).

</div>

## In English

A registry of real operational problems from Saudi businesses, in one record format, so a build team can decide whether to take one on. It is **files and a validator**, not a marketplace: no accounts, payments or server. **Today the registry is empty.** The [example record](examples/OPP-EXAMPLE-001.json) is invented and sits in a folder the validator will not accept as the registry.

**Confidentiality has three tiers, and only two can be public.** `public` and `anonymized` records live in `records/`, with written consent. A `confidential` record never enters the repository; a `confidential-pointer` stands in for it (id, sector, status, "available under agreement") and the problem itself stays with the cohort lead. Never write a business name, customer data or exact figures in a public issue.

**Statuses:** SUBMITTED → SCREENING → VALIDATED → AVAILABLE → MATCHED → IN_DEVELOPMENT → PILOTING → RESOLVED, plus REJECTED, WITHDRAWN and ARCHIVED; one step at a time. VALIDATED and later need two distinct reviewers, at least one evidence item a reviewer has seen, and impact marked "seen". MATCHED and later need a signed host agreement. A withdrawn record is reduced to id, status and dates.

**What the tool checks and does not.** `tools/check_opportunities.py` (run by `make check` and CI) refuses a confidential record, emails, digit runs of nine or more, IBANs, missing consent, skipped statuses or missing evidence, and in anonymized records exact SAR amounts and links. The evidence check is a floor: it counts items, not their quality, and a human reviewer reads every record before it is merged. Business names can be refused through a private list named by `SAAEA_OPP_DENYLIST`, kept outside the repository. Tests: `tests/test_opportunities.py`.

**Limits.** No opportunity is registered, no reviewer or builder has used the format, and the validation floor is a starting point to be revised after the first cohort. The data-handling terms of a match have not been reviewed by a lawyer.
