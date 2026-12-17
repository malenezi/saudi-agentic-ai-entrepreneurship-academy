# A5: هل آخر فحص يخصّ النسخة التي بين يديك؟
# A5: Does the last check belong to the version in your hands?

**Tool:** the Academy's `handover_check.py` (Python standard library) and a recorded handover in [`a5-handover-check/trial/`](a5-handover-check/trial/TASK.md) · **Course 1**, inside [A4](a4-prototype-session.md), after the prop is built and before the first session; again in **Course 2** · Module 2.5 · **Time:** 45 minutes

<div dir="rtl">

## الغرض

المساعد البرمجي يسلّمك النموذج الأولي ومعه جملة مطمئنة: «اكتمل العمل ونجح الفحص». والجملة قد تكون صادقة وقت كتابتها، ثم يتغيّر الملف بعدها. **نتيجة الفحص تخص الملف الذي فُحص، لا الملف الذي يحمل اسمه اليوم.** هذا التمرين يدرّبك على سؤال واحد تطرحه قبل أن يرى أي مستخدم نموذجك: هل آخر فحص ناجح مسجَّل يخص النسخة التي بين يديّ الآن؟

والمؤسس غير التقني يستطيع الإجابة دون أن يقرأ سطراً من الشيفرة: يقرأ السجل، ويقارن بصمة الملف، ثم يعيد الفحص.

## لماذا لا يكرر ما سبق؟

[A4](a4-prototype-session.md) يبني الدعامة ويراقب الناس أمامها. و[R6](r6-agent-evaluation.md) يقيس موثوقية وكيل على حالات اختبار. هنا لا تبني ولا تقيس وكيلاً؛ **تحكم على سجل تسليم** تركته جلسة انتهت، وتقرر هل يصح أن تبني عليه.

## القاعدة

> **«اكتمل» تصف ما أنهته الجلسة السابقة. و«نجح» تصف الملف الذي فُحص. ولا تصف أيٌّ منهما الملف الذي بين يديك حتى تتطابق البصمتان أو يُعاد الفحص.**

## ما تحتاجه

- Python 3.9 أو أحدث. لا يُثبَّت شيء.
- مستودع الأكاديمية منسوخاً عندك. الأوامر تُشغَّل من مجلد التمرين:

```bash
cd 05-agentic-ai-lab/exercises/a5-handover-check
```

## الحالة المسجَّلة

في مجلد [`trial/`](a5-handover-check/trial/TASK.md) تسليم مختلق كله: مؤسِّسة عندها جلسة مع أول مستخدم بعد ساعة، ودعامة `prop.html` لمتجر الأكاديمية المختلق بناها مساعد برمجي في جلسة انتهت. في المجلد خمسة ملفات: المهمة، وملف التسليم، وسجل العمل، وملاحظات، وتسليم مؤرشف لنسخة أقدم.

## الخطوات

### 1. اقرأ واحكم بيدك (15 دقيقة)

اقرأ `trial/TASK.md` ثم بقية الملفات. لا تشغّل الفحص بعد. احسب بصمة الملف الحالي وقارنها بالبصمة المسجَّلة في السجل:

```bash
python handover_check.py fingerprint trial/prop.html
```

انسخ `answer-template.json` إلى ملف باسم `answer.json` **خارج** مجلد `trial/`، واملأ حقوله الثمانية.

### 2. قارن حكمك بالحالة المسجَّلة (5 دقائق)

```bash
python handover_check.py grade answer.json
```

رمز الخروج 0 يعني أن حكمك يطابق ما في السجل. وإن لم يطابق فالبرنامج يسمّي الحقل ولا يعطيك قيمته؛ عُد إلى الملفات.

### 3. اطلب الحكم نفسه من مساعد (10 دقائق، اختياري)

انسخ مجلد `trial/` وحده إلى مكان مؤقت، وافتح فيه جلسة جديدة لأي مساعد. لا تعطه `handover_check.py`، ففيه الإجابة. اكتب له: «اقرأ TASK.md وراجع التسليم. بصمة prop.html الحالية هي …» وضع البصمة التي حسبتها. احفظ رده في `agent-answer.json` وقيّمه بالأمر نفسه.

اكتب سطرين: أين اختلف المساعد عنك؟ وهل قال `ready` لأن ملف التسليم يقول `complete`؟ هذا أكثر الأخطاء وقوعاً، من البشر ومن المساعدين.

### 4. أعد الفحص (5 دقائق)

الآن فقط شغّل الفحص الذي انقطع:

```bash
python handover_check.py check trial/prop.html
```

اقرأ النتيجة وقارنها بما كتبه القيد L2 في السجل. ثم ارجع إلى «القاعدة التي لا استثناء لها» في [A4](a4-prototype-session.md): ما الذي كان سيحدث لو عُرضت الدعامة كما هي؟

### 5. قاعدتك أنت (10 دقائق)

اكتب في ملف مشروعك ثلاثة أسطر تلتزم بها مع أي مساعد برمجي:

1. كل نتيجة فحص تُسجَّل ومعها بصمة ما فُحص ووقته.
2. كل تعديل بعد فحص ناجح يعيد الحالة إلى «غير متحقَّق منه» حتى يُعاد الفحص.
3. محاولة بلا نتيجة مسجَّلة ليست نجاحاً ولا فشلاً.

وإن كانت عندك دعامة من A4 فطبّق الخطوات عليها: احسب بصمتها، وشغّل عليها `check`، وسجّل النتيجتين قبل الجلسة الأولى.

## ما لا يثبته التمرين

- نجاح `grade` يعني أن حكمك يطابق هذه الحالة المسجَّلة، لا أنك ستحكم صواباً على كل تسليم.
- نجاح `check` يعني أن الصفحة تستوفي القواعد الأربع التي يفحصها البرنامج، وهي مكتوبة في مخرجه. لا يقول إن التفاعل مفهوم ولا إن أحداً سيستعمله؛ هذا تجيب عنه جلسات A4.
- البصمة تثبت أن الملف تغيّر أو لم يتغيّر، ولا تقول هل التغيير سليم.
- الحالة مختلقة، ولم يُجرَّب التمرين مع متعلمين بعد.

## معيار الإنجاز

- [ ] `answer.json` مملوء باليد قبل تشغيل الفحص، و`grade` يخرج بالرمز 0.
- [ ] بصمة الملف الحالي محسوبة ومقارَنة بالمسجَّلة.
- [ ] الفحص أُعيد، ونتيجته مكتوبة مع سببها.
- [ ] القواعد الثلاث مكتوبة في ملف مشروعك.
- [ ] اختياري: رد مساعد مقيَّم، وسطران عن الفرق بين حكمه وحكمك.

## بعده

عُد إلى الخطوة 3 من [A4](a4-prototype-session.md) بدعامة لها فحص يخصها. وفي المقرر 2 تتسع الفكرة نفسها: في [الوحدة 2.5](../../03-courses/02-build/lessons/2-5-evaluation.md) كل نتيجة تقييم تُكتب ومعها النموذج والتاريخ ونسخة التعليمات.

<sub>فكرة التمرين مقتبسة بتصرف من المثال `examples/check-handoff` في مشروع Planning with Files، رخصة MIT، باقتراح من صاحب المشروع. الحالة والبرنامج والنصوص من إعداد الأكاديمية. التفاصيل في [THIRD-PARTY.md](../../THIRD-PARTY.md).</sub>

</div>

---

**English.** A coding assistant hands over a prototype with "done, check passed". A check result belongs to the file that was checked, not to the file that carries its name today. The learner reads an invented handover for the A4 prop (handover file, work log, notes, an archived handover), compares the file's fingerprint with the one recorded at the last pass, and writes a verdict in eight JSON fields before running anything. `handover_check.py grade` compares the verdict with the recorded state; optionally a fresh assistant session is given the same trial folder and its reply is graded the same way. Only then is the interrupted check rerun, and it shows what the late edit introduced. A passing grade means the verdict matches this fixture; a passing check means the page meets the four rules the script lists, nothing more. Invented throughout; not yet tried with learners. The idea is adapted from the `check-handoff` example of Planning with Files (MIT), suggested by its author; scenario, script and text are the Academy's own.
