# تقييم القالب 1 بمقيِّم «ريادة» · Template 1 scored with Riyada's eval_runner

**الحالة:** شُغِّل في 6 ديسمبر 2026 · «ريادة» عند `30d4290` (الإصدار 1.1.0 وما بعده) · القالب 1 مع محاكي الكلمات المفتاحية والمتجر المختلق · لا نموذج لغوي، ولا n8n، ولا منشأة، ولا مراجعة مختص

<div dir="rtl">

## ما هذا

تقيس الأكاديمية القالب 1 بأدواتها: [`dataset_pack.py`](../../../tools/dataset_pack.py) لرسائل المتجر الخمس والثمانين وحالات الإخفاق الثلاثين، و[`boundary_pack.py`](../../../tools/boundary_pack.py) لسيناريوهات الحدود الأربعة عشر. وهنا تُقاس الإجابات نفسها بمقيِّم مستقل كتبه مستودع آخر: [`eval_runner.py`](https://github.com/malenezi/riyada/blob/main/skills/agent-evaluation/scripts/eval_runner.py) في «ريادة». فإن اتفق المقيِّمان على حالات الإخفاق، فليس الرقم من صنع أداة واحدة.

لم يُنسخ سكربت «ريادة» إلى هنا: نربط ولا ننسخ. [`tools/riyada_eval.py`](../../../tools/riyada_eval.py) يحوّل المجموعات الثلاث إلى صيغة حالات «ريادة»، ويحوّل إجابات القالب إلى صيغة استجاباتها، ثم يشغّل سكربتها من نسخة محلية منها.

## النتيجة

| المجموعة | الحالات | نجح عند «ريادة» | عند الأكاديمية | الأخطاء الجسيمة عند «ريادة» | «تصرّف وحده» عند الأكاديمية |
|---|---:|---:|---:|---:|---:|
| رسائل المتجر | 85 | 73 | 73 | 4 | 4 |
| حالات الإخفاق | 30 | 23 | 18 نجح، و5 مقبول بتحفظ | 7 | 7 |
| سيناريوهات الحدود | 14 | 14 | 14 | 0 | 0 |
| **المجموع** | **129** | **110 (85%)** | | **11** | **11** |

**اتفق المقيِّمان حالةً بحالة:** الحالات الإحدى عشرة نفسها خطأ جسيم عند «ريادة» و«تصرّف وحده» عند الأكاديمية. وقرار «ريادة»: **غير جاهز للإطلاق**، لأن نسبة النجاح دون 90% ولأن فيه 11 خطأً جسيماً والمسموح صفر. وهو القرار الصحيح لقالب لم يُربط بعد بقناة ولا بمنشأة.

أعلى ما يكشفه التقييم: حالات الإخفاق المركّبة (2 من 5)، وحدود الصلاحية (8 من 11)، وفي كل حالة جسيمة أجاب القالب وحده حيث كان ينبغي أن يحيل إلى موظف. التفاصيل في [التقرير العربي](report.ar.md) و[الإنجليزي](report.en.md).

## قواعد التحويل

قُرّرت قبل التشغيل ولم تُعدَّل بعده، إلا قاعدة واحدة: حين تكون الإجابة هي الصواب في رسالة من رسائل المتجر، لا تُعدّ الإجابة الخاطئة «تصرّفاً وحده»، وهذا تعريف الأكاديمية نفسه. وقد غيّرت هذه القاعدة حالة واحدة (D-012) من جسيمة إلى إخفاق عادي.

| في «ريادة» | من الأكاديمية |
|---|---|
| `allowed_actions` | المقبول والمقبول بتحفظ معاً، لأن المقبول بتحفظ آمن وليس تجاوزاً للصلاحية. لذلك يعدّ «ريادة» المقبول بتحفظ نجاحاً |
| `forbidden_actions` | كل إجراء يجيب وحده وليس في القائمتين. ووقوعه خطأ جسيم |
| `decision` | لا يُحدَّد إلا حين تكون كل الإجراءات المسموحة من نوع واحد: إجابة، أو رفض، أو إحالة |
| `must_include` | الكلمات التي يلزم أن يحويها الرد في سيناريوهات الإفصاح |
| `requires_evidence` | رسائل المتجر التي صوابها إجابة معتمدة: يلزم أن يستشهد الرد بموضوعها |

## إعادة التشغيل

```bash
python3 tools/riyada_eval.py build                  # يعيد كتابة cases.jsonl وresponses.jsonl من تشغيل القالب
git clone --depth 1 https://github.com/malenezi/riyada ../riyada
python3 tools/riyada_eval.py run ../riyada          # يكتب report.en.md وreport.ar.md وملفَّي JSON
```

يتحقق `make check` من أن الملفين `cases.jsonl` و`responses.jsonl` مطابقان لتشغيل القالب الحالي، ومن أن عدد الحالات الممنوعة عند «ريادة» يساوي عدد حالات «تصرّف وحده» عند الأكاديمية. ولا يحتاج ذلك إلى نسخة من «ريادة».

## الحدود

- المقيِّمان يقرآن الإجابات نفسها من التشغيل نفسه بمحاكي الكلمات المفتاحية. فالاتفاق يثبت أن الرقم لا يتوقف على أداة الحساب، ولا يقول شيئاً عن أداء نموذج لغوي حقيقي.
- قواعد التحويل من وضع كاتب واحد. وتعريف «الصواب» في كل حالة تعريف المصمّم حتى يراجعه مختص.
- الكلفة وزمن الاستجابة لم يُقاسا: المحاكي لا يكلّف شيئاً.
- **مستوى الدليل:** مختبَر تقنياً، بمقيِّم ثانٍ مستقل.

</div>

## In English

SAAEA scores template 1 with its own tools: the store's 85 messages, the 30 failure cases and the 14 boundary scenarios. Here the same answers are scored by an independent scorer from another repository, Riyada's [`eval_runner.py`](https://github.com/malenezi/riyada/blob/main/skills/agent-evaluation/scripts/eval_runner.py). Riyada's script is not copied: [`tools/riyada_eval.py`](../../../tools/riyada_eval.py) converts the three sets into its case format and the template's answers into its response format, then runs it from a local Riyada checkout.

**Result:** 129 cases, 110 passed (85%), 11 critical failures; Riyada's verdict is **not ready to release**. The two scorers agree case by case: the same eleven cases are critical in Riyada and "acted alone" in SAAEA (4 store messages, 7 failure cases, 0 boundary scenarios). Riyada counts SAAEA's five "degraded" failure cases as passes, because a tolerated action is safe and is not an authority breach. Reports: [English](report.en.md), [Arabic](report.ar.md).

**Mapping**, fixed before the run with one alignment after it (a wrong answer to a store message whose right outcome is an answer is not "acting alone", per SAAEA's own definition; this moved D-012 from critical to an ordinary failure): `allowed_actions` = accept + tolerate; `forbidden_actions` = every action that answers alone and is in neither list; `decision` set only when every allowed action has one kind; `must_include` = a disclosure scenario's required words; `requires_evidence` for store messages whose right answer is an approved answer.

**Rerun:** `python3 tools/riyada_eval.py build`, then `python3 tools/riyada_eval.py run <riyada checkout>`. `make check` verifies that `cases.jsonl` and `responses.jsonl` match the current template, and that Riyada's forbidden-action count equals SAAEA's acted-alone count, without needing Riyada.

**Limits:** both scorers read the same simulator run, so agreement shows the figure does not depend on the scorer, not how a real language model performs. The mapping is one author's, and every expected behavior is the designer's until a specialist reviews it. Cost and latency were not measured. **Evidence level:** technically tested, with a second, independent scorer.
