# سجل أدلة نضج المشروع · Venture evidence record

**Status:** Added 6 December 2026 · Format, validator and tests built; one simulated example (the reference venture) · **No real venture recorded yet** · Not a certificate, rating or endorsement

<div dir="rtl">

[سجل الأثر](README.md) · [رحلة المشروع](../journey/README.md) · [بوابات الاجتياز الثلاث](../journey/gates.md) · [منصة الفرص](../opportunities/README.md)

**ملف واحد يتتبع مشروعاً واحداً عبر خمس مراحل، ويقول عن كل دليل فيه مَن يقف وراءه.** في المرجع أدوات كثيرة تُنتج أدلة: التشخيص، وبروتوكول التقييم، وسجل التدقيق في المشغّل، وحزمة اختبار حدود الوكيل، والتجربة صفر، وشروط التجربة التشغيلية المدفوعة، وسجل الأثر. لكن لا شيء يجمع أدلة مشروع بعينه في مكان واحد ويتابعها بعد الإطلاق. هذا ما يفعله السجل، دون أداة جديدة ودون محتوى جديد: يربط ما هو قائم.

> **ما ليس هذا السجل.** ليس شهادة ولا «جوازاً» ولا درجة ولا تزكية. لا يصدره المرجع لجهة حكومية أو مستثمر بوصفه دليلاً موثوقاً، ولا يقول إن مشروعاً صالح للشراء أو للاستثمار. هو سجل علني يقول ما الدليل، وأين هو، ومن رآه. ومن أراد أن يبني عليه قراراً فليقرأ الدليل نفسه.

## المراحل الخمس

لا تبدأ مرحلة قبل أن تكتمل التي قبلها. والتوقف الموثّق في أي مرحلة نتيجة معتبرة، يُغلق ما بعده.

| المرحلة | متى تُعدّ مكتملة | من أين يأتي الدليل في المرجع | بوابة الاجتياز المقابلة |
|---|---|---|---|
| **1. فرصة متحقَّق منها** `opportunity` | مقابلات وملاحظة ميدانية تثبت مشكلة حقيقية متكررة لدى منشأة سعودية | [حزمة أدلة المقابلات](../03-courses/01-opportunity/templates/interview-evidence-pack.md)، وسجل في [منصة الفرص](../opportunities/README.md) | بوابة الاجتياز 1 |
| **2. وكيل مختبَر** `agent` | تقرير تقييم بحدّ نجاح وُضع قبل التشغيل | [قالب التقييم](../05-agentic-ai-lab/evaluation/eval-template.md)، و[حزمة اختبار حدود الوكيل](../05-agentic-ai-lab/evaluation/boundary-scenarios/README.md) | بوابة الاجتياز 2، شطرها الأول |
| **3. جاهز للتشغيل** `deployment` | سجل تدقيق من فترة ظل في منشأة حقيقية، واتفاقية بيانات | [وضع الظل](../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md)، و[بروتوكول التجربة صفر](../03-courses/validation/pilot-zero.md) | بوابة الاجتياز 2، شطرها الثاني |
| **4. متحقَّق منه تجارياً** `commercial` | اتفاق تجربة موثّق وموقّع وأول فاتورة | [ورقة شروط التجربة التشغيلية المدفوعة](../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) | بوابة الاجتياز 3 |
| **5. أثر مستمر** `sustained` | تأكيد العميل ووفورات تشغيلية مقاسة وموثّقة، عند اليوم 90 ثم اليوم 180 | [تقييم الاستمرارية وقياس النتائج في اليوم 180](../journey/gates.md#تقييم-الاستمرارية-وقياس-النتائج-في-اليوم-180) | تقييم اليوم 180 |

**والحوكمة ليست مرحلة منفصلة:** الصلاحيات والإشراف البشري وحدود البيانات تظهر أدلتها في المرحلتين الثانية والثالثة، لأنها تُختبر هناك.

**وعلاقته بالتشخيص:** [التشخيص](../diagnostic.html) تقييم ذاتي يُجرى قبل البدء ويحدد الفجوات بأبعاده الستة؛ والسجل يأتي بعده، ويسجل ما ثبت بالدليل مرحلةً بعد مرحلة. فلا يكرر أحدهما الآخر.

## مستويات التحقق الثلاثة

| المستوى | المعنى | ما يشترطه المدقّق |
|---|---|---|
| **صرّح به المؤسس** `founder-reported` | المؤسس وحده يقف وراءه | لا مراجعين |
| **راجعه مراجع** `reviewed` | مراجع مسمّى برمز رأى الأداة نفسها: التقرير، أو السجل، أو الفاتورة | مراجع واحد على الأقل، ليس المؤسس |
| **متحقَّق منه** `verified` | مراجعان، وتأكيد من الطرف المعني: العميل، أو المنشأة المستضيفة، أو مختص | مراجعان مختلفان، وحقل `confirmed_by` |

**المرحلة تُظهر أضعف مستوى في أدلتها، ويحسبه المدقّق ولا يكتبه أحد.** فمرحلة فيها فاتورة رآها مراجع ومقابلات صرّح بها المؤسس وحده تظهر «صرّح به المؤسس».

## القواعد

1. **المرحلتان الرابعة والخامسة لا تُعدّان مكتملتين بكلام المؤسس وحده** في السجلات الحقيقية: لا بد من دليل رآه مراجع. وهي القاعدة نفسها في [سجل الأثر](README.md): «الدليل أو لا شيء».
2. **الدليل المحاكى يبقى في مستوى «صرّح به المؤسس».** لا أحد مستقل يستطيع أن يراجع مشروعاً مختلقاً، فالمدقّق يرفض أي مستوى أعلى في مجلد الأمثلة.
3. **رموز لا أسماء.** المؤسس `F1` والمراجعون `R1` و`R2`. والأسماء الحقيقية عند المشرف خارج المستودع.
4. **الخصوصية كما في منصة الفرص:** لا بريد ولا رقم هاتف ولا رقم سجل أو حساب، ولا مبلغ بالريال؛ الإيراد والسعر بفئات سجل الأثر. الفواتير والعقود يراها المراجع ولا تدخل المستودع، ويُكتب مصدرها `held-by-reviewer`.
5. **المصدر داخل المستودع أو عند صاحبه.** مسار ملف في المستودع، أو `held-by-founder`، أو `held-by-reviewer`. لا روابط خارجية.
6. **موافقة مكتوبة** من صاحب المشروع قبل أي سجل حقيقي.
7. **كل مرحلة لم تكتمل تقول في حقل `gap` ما الدليل الناقص.** السجل يُظهر ما ينقص كما يُظهر ما ثبت.

## الملفات

| الملف | ما فيه |
|---|---|
| [`examples/VER-EXAMPLE-001.json`](examples/VER-EXAMPLE-001.json) | [المشروع المرجعي](../06-case-studies/reference-ventures/saudi-sme-order-operations/README.md) سجلاً محاكى: الفرصة والوكيل مكتملتان بأدلة مختلقة أو أعدها كاتبه، والتشغيل قيد العمل، والتجاري والأثر لم يبدآ |
| [`records/`](records/README.md) | السجلات الحقيقية. **فارغ اليوم** |
| [`../tools/check_evidence_records.py`](../tools/check_evidence_records.py) | المدقّق، ويعمل في كل تحقق آلي. `--summary` يعدّ السجلات الحقيقية بأعلى مرحلة ومستوى كل دليل |
| [`../tests/test_evidence_records.py`](../tests/test_evidence_records.py) | 19 اختباراً لقواعد المدقّق |

## ما يُقاس به

ثلاثة أرقام فقط في السنة الأولى: **عدد السجلات الحقيقية**، و**حصة الأدلة في كل مستوى تحقق**، و**نسبة من بلغ المرحلة الرابعة ممن بلغ الثالثة**. أما البقاء بعد 180 يوماً والعائد المتحقَّق منه للعميل فغايتان معلنتان، لا مؤشران، إلى أن توجد سجلات حقيقية تكفي لحسابهما.

## العلاقة بإطار الأثر في «ريادة»

أضافت «ريادة» في إصدارها 1.1 (6 ديسمبر 2026) [إطاراً لقياس الأثر](https://github.com/malenezi/riyada/blob/main/frameworks/impact-measurement.ar.md) بثلاث مجموعات من المقاييس، وأدوات تُخرج بعض أدلة هذا السجل. الإطاران لا يتنافسان: «ريادة» تقيس ما الذي تحسّن، وهذا السجل يحدد في أي مرحلة يقع الدليل ومن رآه. ولا يُنشأ سلّم دليل ثانٍ.

| في «ريادة» | يدخل هذا السجل بوصفه | بشرط |
|---|---|---|
| تقرير `eval_runner.py` (نسبة النجاح، والامتثال للصلاحيات، والتكلفة لكل نتيجة ناجحة، وقرار الإصدار) | دليلاً على المرحلة 2 | أن تُكتب قاعدة الإصدار قبل التشغيل، وأن تكون الحالات حالات المشروع نفسه |
| سجل القرار وسجل الافتراضات والأدلة | مصدراً يُحال إليه في أي مرحلة | يبقى عند المؤسس؛ يشير السجل إليه ولا ينسخه |
| مقاييس نتائج المشروع (المدة حتى أول عميل يدفع، والهامش بعد تكاليف الذكاء الاصطناعي، والاحتفاظ بالعملاء) | دليلاً على المرحلتين 4 و5 | من فاتورة أو كشف حساب أو تأكيد العميل، لا من النموذج المالي |
| مقاييس إنتاجية المؤسس وبروتوكول التجربة | لا مرحلة لها هنا | تُحسب في المستوى 3 أو 4 من [نموذج الأثر](../ecosystem/impact-model.md) حين يُنشر تقرير التجربة |

**قاعدة العدد:** تجربة بأقل من عشرة مؤسسين مجموعة حالات لا يُدّعى منها أثر (قاعدة «ريادة»)، ولا تُذكر نسبة مئوية بأقل من عشرين (قاعدة المرجع). تنطبق القاعدتان معاً. **وتجربة واحدة تخدم المستودعين:** التجربة صفر هي أيضاً أول تجربة ميدانية لـ«ريادة»، لا تجربتان منفصلتان.

## قرار 6 ديسمبر 2026

دُرس مقترح «جواز موثوقية ونضج المشاريع والوكلاء الأذكياء (Saudi Agentic AI Venture Passport)»، فاعتُمدت فكرته الجوهرية: سجل أدلة واحد متصل لكل مشروع، بمستويات تحقق ثلاثة، ومتابعة عند اليوم 90 واليوم 180. **ولم يُعتمد منه:**

- **اسم «الجواز»:** يوحي بوثيقة رسمية تصدرها جهة، والمرجع مبادرة مفتوحة لا تملك هذه الصفة.
- **أن يكون «الركيزة التاسعة»:** هو طبقة تمر بالركائز القائمة، لا ركيزة جديدة.
- **أبعاد ستة مستقلة:** تتعارض مع أبعاد التشخيص الستة وتربك المؤسس؛ صار السجل مراحل بأدلة.
- **تقديمه للجهات الحكومية والمستثمرين مصدراً لـ«أدلة موثوقة»:** ادعاء لا يسنده شيء قبل وجود مراجعين مستقلين.
- **تجربة مع خمسة إلى عشرة مشاريع خلال تسعين يوماً:** لا مستخدمين ولا مراجعين بعد. البديل: أول سجل حقيقي من متجر التجربة صفر، ثم مراجعون في الأفق الرابع.

</div>

---

## English

**One file follows one venture through five stages and says, for every piece of evidence, who stands behind it.** SAAEA already produces evidence in many places: the diagnostic, the evaluation protocol, the runner's audit log, the boundary scenario pack, pilot zero, the paid pilot terms and the impact ledger. Nothing gathered one venture's evidence in one place or followed it after launch. The record does that by linking what exists: no new tool for founders and no new content.

> **What it is not.** Not a certificate, a "passport", a score or an endorsement. SAAEA does not issue it to government buyers or investors as trusted evidence, and it does not say a venture is fit to buy or fund. It is a public record of what the evidence is, where it is and who has seen it. Anyone deciding on it should read the evidence itself.

### The five stages

A stage cannot open before the one before it is reached. A documented stop at any stage is a valid result and closes the rest.

| Stage | Reached when | Where SAAEA's evidence comes from | Gate |
|---|---|---|---|
| **1. Validated opportunity** `opportunity` | Interviews and on-site observation show a real, recurring problem in a Saudi business | [Interview evidence pack](../03-courses/01-opportunity/templates/interview-evidence-pack.md); an [Opportunity Exchange](../opportunities/README.md) record | Gate 1 |
| **2. Verified agent** `agent` | An evaluation report against a success threshold set before the run | [Evaluation template](../05-agentic-ai-lab/evaluation/eval-template.md); [boundary scenario pack](../05-agentic-ai-lab/evaluation/boundary-scenarios/README.md) | Gate 2, first half |
| **3. Deployment ready** `deployment` | An audit log from a shadow period in a real business, and a data agreement | [Shadow mode](../05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md); [pilot zero protocol](../03-courses/validation/pilot-zero.md) | Gate 2, second half |
| **4. Commercially validated** `commercial` | Signed pilot terms and a first invoice | [Paid pilot terms sheet](../04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md) | Gate 3 |
| **5. Sustained impact** `sustained` | Customer confirmation and a measured saving, at day 90 and again at day 180 | [Day-180 follow-up](../journey/gates.md) | Follow-up |

**Governance is not a separate stage:** permissions, human oversight and data boundaries are evidenced in stages 2 and 3, where they are tested. **The diagnostic comes before the record:** a self-assessment of gaps on its six dimensions. The record comes after, logging what has been shown, stage by stage.

### Three verification levels

| Level | Meaning | What the validator requires |
|---|---|---|
| `founder-reported` | The founder alone stands behind it | No reviewers |
| `reviewed` | A reviewer, identified by code, has seen the artifact itself | At least one reviewer who is not the founder |
| `verified` | Two reviewers, plus confirmation from the party concerned (customer, host business or specialist) | Two distinct reviewers and `confirmed_by` |

**A stage shows the weakest level among its evidence, computed by the validator, never typed in.**

### Rules

1. In real records, **stages 4 and 5 never count on the founder's word alone:** at least one item must have been seen by a reviewer (the impact ledger's "evidence or nothing").
2. **Simulated evidence stays founder-reported.** Nobody independent can review an invented venture, so the validator refuses higher levels in `examples/`.
3. **Codes, not names:** founder `F1`, reviewers `R1`, `R2`. Real names stay with the maintainer, outside the repository.
4. **Privacy as in the Opportunity Exchange:** no email, phone, registration or account number, and no SAR amount (use the ledger's bands). Invoices and contracts are seen by the reviewer and never enter the repository; their source is `held-by-reviewer`.
5. **Sources** are a repository path, `held-by-founder` or `held-by-reviewer`. No external links.
6. **Written consent** from the venture's owner before any real record.
7. **Every stage not reached states its `gap`:** the evidence that is missing.

### Files and checks

[`examples/VER-EXAMPLE-001.json`](examples/VER-EXAMPLE-001.json) records the [reference venture](../06-case-studies/reference-ventures/saudi-sme-order-operations/README.md): opportunity and agent reached on invented or self-produced evidence, deployment in progress, commercial and sustained not started. [`records/`](records/README.md) holds real ventures and is **empty today**. `python3 tools/check_evidence_records.py` runs in CI (`--summary` counts real records by highest stage and evidence by level); `tests/test_evidence_records.py` has 19 tests of its rules.

### What is measured

In the first year, three numbers only: **real records**, **the share of evidence at each verification level**, and **stage 3 to stage 4 conversion**. Survival at day 180 and verified customer ROI stay stated goals, not KPIs, until enough real records exist to compute them.

### Relation to Riyada's impact framework

Riyada 1.1 (6 December 2026) added an [impact framework](https://github.com/malenezi/riyada/blob/main/frameworks/impact-measurement.en.md) with three groups of measures, and tools that produce some of this record's evidence. The two do not compete: Riyada measures what improved; this record says at which stage the evidence sits and who saw it. No second evidence ladder is created.

| In Riyada | Enters this record as | Provided that |
|---|---|---|
| An `eval_runner.py` report (pass rate, authority compliance, cost per successful outcome, release decision) | Evidence for stage 2 | The release rule was written before the run, and the cases are the venture's own |
| Decision record, assumption and evidence register | A source cited at any stage | It stays with the founder; the record points to it and does not copy it |
| Venture outcome measures (time to first paying customer, gross margin after AI costs, retention) | Evidence for stages 4 and 5 | Taken from an invoice, a statement or the customer's confirmation, not from the financial model |
| Founder productivity measures and the pilot protocol | No stage here | Counted at level 3 or 4 of the [impact model](../ecosystem/impact-model.md) once a pilot report is published |

**Sample rule:** a pilot with fewer than ten founders is a set of cases from which no effect is claimed (Riyada's rule), and no percentage is given below twenty (SAAEA's rule). Both apply. **One pilot serves both repositories:** pilot zero is also Riyada's first field test, not a separate one.

### Decision record (6 December 2026)

A proposal for a "Saudi Agentic AI Venture Passport" (جواز موثوقية ونضج المشاريع والوكلاء الأذكياء) was reviewed. Its core is adopted: one continuous evidence record per venture, three verification levels, and day-90 and day-180 follow-up. **Not adopted:** the name "passport", which suggests an official document from an issuing authority SAAEA is not; a "ninth strategic pillar", since this is a layer across the existing pillars; six separate dimensions, which would clash with the diagnostic's six; presenting the record to government entities and investors as trusted evidence before any independent reviewer exists; and a pilot with five to ten ventures within ninety days, when SAAEA has no users or reviewers yet. Instead, the first real record comes from the pilot zero store (Horizon 3), and the reviewed and verified levels come with the reviewer roles (Horizon 4).
