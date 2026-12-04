# سياسة التحديث · Maintenance and update policy

**Adopted 3 December 2026** for the [Resource Hub](README.md). It is built to be kept by one maintainer with help from contributors, without servers or paid services. **In maintenance mode since 4 December 2026** (roadmap v0.16).

<div dir="rtl">

## طور الصيانة (منذ 4 ديسمبر 2026)

بلغ المركز 121 سجلاً، وغطّى كل أسئلة التشخيص الثلاثين، ولم يستخدمه مؤسس بعد. فصار في **طور الصيانة**: يستمر التحقق الدوري أدناه كما هو، ويُصحَّح كل سجل تغيّر، ولا يُضاف سجل جديد إلا **لفجوة أظهرها مستخدم** (في بلاغ أو جلسة تحقق) **أو أظهرها التشخيص** ولا يسدّها مورد قائم. والبحث في قائمة [الثغرات](gaps.md) يستمر، لكن نتيجته تُدوَّن هناك ولا تصير سجلاً إلا بهذا الشرط. والغرض أن ينمو المركز بما يحتاجه الناس، لا بما يُمكن العثور عليه.

## القواعد الثلاث

1. **لا معلومة بلا تاريخ.** كل سجل يحمل تاريخ آخر تحقق وطريقته، ويعرض المتصفح حداثته: خلال 90 يوماً، أو حان موعد مراجعته، أو أقدم من 180 يوماً.
2. **لا «التقديم مفتوح» إلا بتاريخ.** الحقل `applications` يبقى `not-stated` إلى أن يرى أحد في صفحة الجهة أن التقديم مفتوح، فيُكتب `open-verified:` وتاريخ الرؤية، ويُعاد إلى `not-stated` أو `closed` عند انتهاء الموعد.
3. **الشك يخفض الحالة فوراً.** رابط معطّل أو شرط تغيّر أو بلاغ من مستخدم يجعل السجل «يحتاج إعادة تحقق» في اليوم نفسه، قبل أن يُحسم.

</div>

## Maintenance mode (from 4 December 2026)

The hub reached 121 records and covers all 30 diagnostic questions, and no founder has used it yet. Under [roadmap v0.16](../ROADMAP.md#content-policy-from-v015) it is in **maintenance mode**: the cadence below continues, every changed record is corrected, and **a new record is added only for a gap a user has shown** (in a report or a validation session) **or the diagnostic shows** and no existing record closes. Research on the [gaps](gaps.md) list continues, but its findings are noted there and become records only on that condition.

## Cadence

| When | What | How |
|---|---|---|
| Every pull request | Validation and stale pages | `make check` runs `tools/build_hub.py --check` in CI |
| Weekly (Monday) | Every external address in the hub | The external-links workflow reads `hub/catalogue.md`; it also prints `build_hub.py --due` |
| Monthly | Records older than 90 days, oldest first | `python3 tools/build_hub.py --due`, then re-open each page |
| Quarterly | The whole hub: scores, journeys, gaps | Re-score against the anchors in the README; move items between the hub and the [gaps](gaps.md) list |
| When a programme states dates | The dated record | Diary the date; on it, update `applications` and the description |

## Record lifecycle

| Event | Action |
|---|---|
| Page re-opened and unchanged | New `date`, same status |
| Page re-opened and changed | Rewrite only what changed, from the page; new `date`; note the change in the commit message |
| Page does not open once | Status `needs-recheck`, with the date and what happened in `note`; try in a browser |
| Page fails for 30 days, or the provider says the service ended | Remove the record from `resources.json`; add a row to the [research inventory](research-inventory.md) under "not published" with the reason and date. IDs are never reused |
| A programme's dates pass | Remove the dates from the description, or say they have passed; never leave a past window reading as current |
| A user reports a problem | Status `needs-recheck` the same day; answer the issue with what was found |

## Funding programmes

The [funding directory](../02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md) is the primary record for funding programmes. When a programme is re-verified, update the directory first (`funding-directory.json` and its page), then the hub record. The build fails if a carried record's date differs from the directory's `last_checked`, so the two cannot drift silently. `tools/check_funding_directory.py` already flags directory entries older than 90 days.

## Contributing an update

Anyone can [report a change](https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=resource-update.md) with the record's ID (each card's "Tell us" link fills it in), what changed, the provider's link and the date checked. Specialists, programme operators and founders who have used a resource are especially welcome. Operators may correct facts about their own programme; they may not ask for a higher score, and no listing is paid for.
