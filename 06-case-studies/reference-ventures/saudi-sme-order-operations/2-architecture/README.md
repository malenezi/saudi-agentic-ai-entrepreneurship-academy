# ب. معمارية الحل · B. Solution architecture

<div dir="rtl">

[المشروع المرجعي](../README.md) · الشيفرة في [`order_ops/`](../order_ops/__init__.py) · [أمثلة محادثات](../EXAMPLES.md)

كل ما في هذه الصفحة يطابق الشيفرة كما هي في هذا المستودع، وتختبره [ملفات الاختبار الخمسة](../../../../tests/reference_venture_support.py). المخططات بصيغة Mermaid قابلة للتعديل، ويعرضها GitHub مباشرة. والمبدأ الحاكم واحد: **الفهم احتمالي، والصلاحيات حتمية.** النموذج، إن وُجد، يصنّف الرسالة فقط؛ وكل ما يمس بيانات عميل أو مالاً أو التزاماً تقرره الشيفرة.

**اصطلاح المخططات:** المستطيل مكوّن في الشيفرة باسم ملفه؛ الأسطوانة مخزن بيانات؛ السهم المتصل استدعاء؛ السهم المتقطع علاقة لا تمر بها بيانات تنفيذية أو مكوّن غير مبني؛ والإطار الأحمر حدّ ثقة. كل نقطة موافقة بشرية مكتوب عندها «موافقة».

## 1. المعمارية العامة

</div>

```mermaid
flowchart TB
    subgraph IN["المداخل · Entry points"]
        CLI["سطر الأوامر<br/>cli.py"]
        API["واجهة HTTP محلية<br/>server.py<br/>channel token"]
        RPL["إعادة تشغيل دون اتصال<br/>replay.py · shadow only"]
    end
    subgraph AG["الوكيل · agent.py"]
        R["الاستقبال<br/>stop switch, length, sender"]
        U["الفهم<br/>text.py + understanding.py<br/>rules (default) or HTTP model"]
        D["القرار<br/>fixed precedence + session state"]
        RP["الرد<br/>replies.py: templates + tool results"]
    end
    P["الصلاحيات<br/>policy.py<br/>levels A, S, B, C + argument schemas"]
    X["منفّذ الأدوات<br/>tools.py<br/>authorize, validate, own, retry, check"]
    Q["قائمة الموافقات<br/>approvals.py"]
    O[("نظام الطلبات<br/>orders.py: OrderSystemPort<br/>SimulatedOrderSystem")]
    L[("سجل التدقيق المتسلسل<br/>audit.py · var/audit.jsonl")]
    S[("الحالة المحلية<br/>var/state.json<br/>statelock.py: one writer")]
    STAFF["موظف مسمّى<br/>own staff token, or --by"]
    CLI --> R
    API --> R
    RPL --> R
    R --> U --> D --> RP
    D -->|"tool request"| X
    X --> P
    X -->|"read only"| O
    D -->|"propose level B"| Q
    STAFF -->|"موافقة · approve / reject"| Q
    Q --> P
    Q -->|"only after a permitted approval<br/>found in the audit log"| O
    AG --> L
    X --> L
    Q --> L
    AG --> S
```

<div dir="rtl">

## 2. مسؤوليات المكوّنات

| المكوّن | الملف | مسؤوليته | ما لا يفعله |
|---|---|---|---|
| الوكيل (المنسّق) | [`agent.py`](../order_ops/agent.py) | يمرر الرسالة بالترتيب الثابت، ويختار مساراً واحداً بأسبقية محددة، ويحفظ حالة المحادثة، ويحدد هل يُرسل الرد بحسب الوضع، ويحوّل إلى موظف عند أي خطأ غير متوقع | لا يقرأ نظام الطلبات مباشرة، ولا ينفّذ إجراءً من المستوى B |
| النص | [`text.py`](../order_ops/text.py) | التطبيع (توحيد Unicode، وحذف المحارف غير المرئية ومحارف قلب الاتجاه، والمسافات)، واستخراج أرقام الطلبات، وحجب الهويات والبطاقات والآيبان والجوال | لا يحجب الأسماء والعناوين: النص المحجوب ليس نصاً مجهول الهوية |
| الفهم | [`understanding.py`](../order_ops/understanding.py) | يعيد قراءة منظمة: النية، والموضوع، واللغة، وعلامات الأمان. المطابقة من أول الكلمة بعد السوابق العربية، لا في أي موضع | لا يستخرج رقم الطلب، ولا يقرر صلاحية. والنموذج، إن استُخدم، يضيف تحويلاً ولا يُسقط تحويلاً رصدته القواعد |
| الصلاحيات | [`policy.py`](../order_ops/policy.py) | سجل الأدوات بمستوياتها، ومخطط كل وسيط، ومن يستدعي ماذا، والملكية، وتطبيق سياسة الإرجاع | لا يقرأ نصاً من العميل أو من نموذج |
| منفّذ الأدوات | [`tools.py`](../order_ops/tools.py) | الباب الوحيد إلى نظام الطلبات: الصلاحية، ثم عقد الوسائط، ثم الملكية، ثم إعادة المحاولة مرة، ثم فحص شكل الناتج، ثم التسجيل | |
| الموافقات | [`approvals.py`](../order_ops/approvals.py) | يحفظ المقترحات، ويقبل قرار شخص مسمّى يسمح دوره، وينفّذ بعد أن يجد طلب الموافقة نفسه في سجل التدقيق، ويُسقط ما تجاوز مدته | لا يأخذ اسم الموافِق من نص رسالة أو من نموذج |
| نظام الطلبات | [`orders.py`](../order_ops/orders.py) | واجهة `OrderSystemPort` بخمس دوال، ومحاكٍ يقرأ بيانات المتجر المختلق ويتعطل عمداً عند الطلب | لا يعرف شيئاً عن الصلاحيات؛ والقراءة تعيد نسخاً لا تغيّر الأصل |
| الردود | [`replies.py`](../order_ops/replies.py) | كل جملة يستطيع الوكيل إرسالها، بالعربية والإنجليزية، تُملأ من نتائج الأدوات وملف المتجر والسياسة | لا نص حر من نموذج، ولا اسم متجر أو ساعات عمل أو مدة إرجاع مكتوبة في الشيفرة |
| التدقيق | [`audit.py`](../order_ops/audit.py) | سجل إلحاقي، كل حدث فيه يحمل بصمة سابقه؛ تحقق، ومرساة، وإصلاح سطر مقطوع | لا يوقّع ولا يمنع التعديل |
| القفل | [`statelock.py`](../order_ops/statelock.py) | كاتب واحد لمجلد الحالة: العملية الثانية تنتظر ثم تعتذر | |
| المداخل | [`cli.py`](../order_ops/cli.py)، [`server.py`](../order_ops/server.py)، [`replay.py`](../order_ops/replay.py) | ثلاثة مداخل إلى الوكيل نفسه | `replay.py` يرفض غير وضع الظل |
| التقييم | [`evaluate.py`](../order_ops/evaluate.py) | يشغّل السيناريوهات ويقيس ويفحص معايير القبول، ومعه مراقب مستقل عن التوقعات | لا يستورده أي مكوّن آخر |

**وكيل واحد أم عدة وكلاء؟** وكيل واحد. المهام الثلاث (التتبع، والحالة، والإرجاع) تتشارك البيانات والعميل والسياسة، والتحويل إلى إنسان يغطي ما سواها، كما تشرح [الوحدة 2.7](../../../../03-courses/02-build/lessons/2-7-from-one-agent-to-several.md).

**ما يخص المتجر في ملفات لا في الشيفرة:** اسمه وساعات دعمه وشكل رقم الطلب في [`data/store-profile.json`](../data/store-profile.json)؛ وسياسة الإرجاع ومدتها في [`data/return-policy.json`](../data/return-policy.json)؛ والأجوبة المعتمدة في بيانات المتجر؛ والأدوار في الإعداد. واختبار يفحص ألا يتسرب شيء منها إلى المنطق. الاستثناء الموثّق: صيغة رقم الطلب (`S-` وأربعة أرقام) في `text.py` وفي مخطط الوسيط في `policy.py`.

## 3. الأدوات

سجل الأدوات في [`policy.py`](../order_ops/policy.py) هو المرجع؛ وأداة ليست فيه لا وجود لها عند الوكيل. ولكل وسيط مخطط (`ARG_SCHEMAS`): النوع، والنمط بمطابقة كاملة، والطول. الوسيط الناقص أو الزائد أو المخالف يُرفض قبل أن تعمل الأداة، ولا يُنسخ إلى السجل.

| الأداة | المستوى | الوسائط | يعيد | أخطاؤها |
|---|---|---|---|---|
| `list_customer_orders` | A | لا شيء: المرسل المتحقق منه فقط | أرقام طلباته وحالاتها وتواريخها | `unexpected_args`، `service_unavailable` |
| `get_order` | A | `order_ref` | الحالة، والتاريخ، والمدينة، والأصناف، والإجمالي | `missing_args`، `unexpected_args`، `invalid_order_ref`، `not_found`، `not_owned`، `invalid_tool_output`، `service_unavailable`، `tool_error` |
| `get_delivery_status` | A | `order_ref` | الطلب، وشركة الشحن، ورقم التتبع، وآخر حدث، والموعد المتوقع | كما سبق |
| `check_return_eligibility` | A | `order_ref` | الحكم وسببه، والأصناف المؤهلة والممنوعة، والأيام منذ التسليم | كما سبق |
| `handoff_to_human` | S | `reason`، `summary` | تذكرة تحويل بملخص محجوب | `missing_args`، `invalid_reason`، `invalid_summary` |
| `create_return_request` | B | `order_ref`، `reason` | طلب إرجاع مسجّل، **بعد موافقة مسؤولة الإرجاع فقط** | يُرفض استدعاؤه من الوكيل: `denied:needs_human_approval` |
| `cancel_order`، `issue_refund`، `change_address`، `apply_discount` | C | | لا شيء | يُرفض دائماً: `denied:forbidden_to_agent`، ويُسجَّل |

**المستويات:** A قراءة محصورة في طلبات المرسل نفسه؛ S كتابة داخلية آمنة لا تغيّر شيئاً للعميل؛ B إجراء ذو أثر يقترحه الوكيل ويوافق عليه شخص يسمح دوره بذلك؛ C ممنوع على الوكيل في كل الأوضاع، ويؤديه الموظفون في نظام المتجر خارج الوكيل. وُضعت أدوات المستوى C في السجل عمداً، ليُرفض أي استدعاء لها ويُسجَّل، بدلاً من أن يكون غيابها صامتاً.

**منع التكرار:** طلب إرجاع واحد لكل طلب في نظام الطلبات مهما تكرر التنفيذ؛ ومقترح واحد مفتوح لكل طلب في قائمة الموافقات؛ وتذكرة تحويل واحدة مفتوحة لكل مسألة من العميل نفسه.

## 4. تدفق البيانات

رسالة «وين طلبي S-2001؟» من الرقم المسجل في الطلب:

</div>

```mermaid
sequenceDiagram
    autonumber
    participant C as العميل
    participant A as agent.py
    participant T as text.py
    participant U as understanding.py
    participant X as tools.py
    participant P as policy.py
    participant O as نظام الطلبات
    participant L as سجل التدقيق
    C->>A: from=0500000101, text="وين طلبي S-2001؟"
    A->>L: message_received (sender ********01, session s:pseudonym, redacted text)
    A->>T: redact(text), then order_refs → ["S-2001"]
    A->>U: understand(text) → delivery_status, flags
    A->>L: understanding
    A->>X: call get_delivery_status(order_ref=S-2001) for sender9
    X->>P: authorize_agent_call → allowed (level A)
    X->>P: validate_args → ok
    X->>O: get_order(S-2001)
    X->>P: owns(order, sender9) → true
    X->>O: get_shipment(S-2001)
    X->>X: validate shape of the result
    X->>L: tool_call ok
    X-->>A: order + shipment
    A->>A: reply from template + tool result only
    A->>L: reply (outcome answered, send true)
    A-->>C: status, last event, expected date, carrier, tracking
```

<div dir="rtl">

| البيان | من أين | إلى أين | كيف يُحمى |
|---|---|---|---|
| رقم جوال المرسل | القناة (يُفترض أنها تحققت منه) | المقارنة بالطلب فقط | يُسجَّل مقنَّعاً (آخر رقمين). **لا يدخل السجل ولا ملف الحالة ولا النتيجة:** معرّف الجلسة اسم مستعار بمفتاح (HMAC) محفوظ في ملف الحالة |
| نص الرسالة | العميل | الفهم، ثم السجل | يُسجَّل محجوب الهوية والبطاقة والآيبان والجوال، بلا محارف غير مرئية، مقصوصاً عند حد الطول؛ أو لا يُسجَّل (`audit.store_message_text: "none"`). تسجيله كاملاً غير متاح |
| بيانات الطلب | نظام الطلبات | الرد على صاحبه فقط | لا تخرج من منفّذ الأدوات قبل فحص الملكية |
| عنوان العميل | لا يُقرأ | | الوكيل يذكر المدينة فقط، لصاحب الطلب |
| ملاحظات الطلب | نظام الطلبات | لا تصل إلى الرد ولا إلى القرار | بيانات غير موثوقة (HAL-05) |

**رقم الطلب من النص.** يُستخرج بعد الحجب، فلا تُقرأ أرقام بطاقة أو جوال أرقامَ طلبات. والأربعة أرقام تُعدّ رقم طلب حين تُكتب بصيغته (`S-2001`، `#2001`)، أو بعد كلمة «طلب» أو «رقم»، أو حين تكون هي الرسالة كلها، أو جواباً لسؤال الوكيل عن الرقم. سنة أو سعر في جملة لا يُعدّان.

## 5. الحالة والذاكرة

يتذكر الوكيل داخل المحادثة ما يلزم لإكمالها فقط، في `var/state.json`، ومفتاح الجلسة هو الاسم المستعار للمرسل: لا معرّف جلسة يأتي من الخارج، فلا تختلط محادثة عميل بآخر.

| الحقل | لماذا |
|---|---|
| `pending` | سؤال طرحه الوكيل وينتظر جوابه: رقم طلب، أو اختيار من طلبين، أو تحديد مشكلة |
| `last_ref` | آخر طلب تأكدت ملكيته |
| `last_intent` | آخر سؤال **قراءة** أُجيب (توصيل أو حالة)، ليُفهم «طيب و S-2025؟». نية الإرجاع لا تُورَّث أبداً |
| `failed_lookups` | أرقام لم تطابق. بعد الثانية يُحال العميل، **ولا يُستعلم بعدها برقم** حتى يغلق موظف التذكرة |
| `unclear_turns` | رسائل لم تُفهم: يسأل مرة، ثم يحيل |
| `history` | بصمات آخر ثلاثة طلبات، لاكتشاف التكرار |

**ما لا يتذكره:** نصوص المحادثات، وأرقام الجوال، وأي شيء بين عميل وآخر. ولا يتعلم من الرسائل. ملف الحالة يحمل مفتاح الأسماء المستعارة، فيُعامل معاملة السر. وملف الحالة نفسه غير محمي من التعديل اليدوي؛ ما يحميه هو أن التنفيذ لا يعتمد عليه وحده (القسم 6).

</div>

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> NeedRef: order request, no number, no single match
    Idle --> ChooseOrder: two numbers, or two open orders
    Idle --> ClarifyIssue: a problem without detail
    Idle --> Unclear: not understood (first time)
    NeedRef --> Idle: number supplied, handled
    ChooseOrder --> Idle: one number supplied, handled
    ClarifyIssue --> Idle: detail supplied (order kept)
    Unclear --> Handover: not understood again
    Idle --> Handover: consequential, security, repeated, failure
    NeedRef --> Handover: second number that does not match
    Handover --> Handover: same matter again (same ticket)
    Handover --> Idle: staff resolve the ticket
```

<div dir="rtl">

## 6. الإشراف البشري

### ثلاثة أوضاع تقابل مراحل التجربة

| الوضع | الرد على العميل | الإرجاع | متى |
|---|---|---|---|
| `shadow` | لا يُرسل شيء (`send: false`)؛ يُكتب مسودة تُقارن برد الموظف | يُسجَّل «ما كان سيُقترح» ولا يدخل قائمة الموافقات، ولا يُنفَّذ شيء حتى لو طُلب | المسار أ، ثم أسبوعا الظل |
| `assisted` | كل رد يحمل `send: "needs_approval"`. **هذا علَم فقط:** اعتماد الردود وإرسالها مسؤولية القناة أو شاشة الموظف، ولا قائمة لها في هذا التنفيذ | ينتظر الموافقة | مرحلة وسطى إن أرادها المتجر |
| `supervised` | الأجوبة المقروءة تُرسل؛ والتحويل يرسل رداً يذكر ساعات العمل | ينتظر الموافقة | بعد اجتياز معايير الظل |

### نقطة الموافقة

</div>

```mermaid
flowchart LR
    A["الوكيل: الإرجاع مؤهل<br/>eligible by policy"] --> M{"الوضع<br/>mode"}
    M -->|shadow| R["يُسجَّل فقط<br/>recorded, nothing queued"]
    M -->|assisted / supervised| Q["قائمة الموافقات<br/>A-0001 pending<br/>+ approval_requested in the audit log"]
    Q --> W{"موافقة · من يقرر؟<br/>identity from the token or --by"}
    W -->|"fahad: support_agent"| X["مرفوض: الدور لا يسمح<br/>refused, audited"]
    W -->|"noura: returns_officer, approve"| V{"الطلب نفسه في السجل؟<br/>same request in the audit log"}
    V -->|yes| E["يُنفَّذ create_return_request<br/>executed, audited"]
    V -->|no| X2["مرفوض: no_audited_request"]
    W -->|"noura: reject"| J["مرفوض من الموظفة<br/>rejected, draft for staff"]
    W -->|"after 48 hours"| EX["منتهٍ: يُقترح من جديد<br/>expired"]
```

<div dir="rtl">

- **الموافقة منسوبة.** عبر الواجهة: لكل موظف رمزه، والاسم يؤخذ من الرمز لا من جسم الطلب؛ من يحمل رمز فهد لا يستطيع أن يوافق باسم نورة. عبر سطر الأوامر: `--by` يسمّي من يجلس إلى الجهاز، والثقة هنا لمن يملك الوصول إلى الجهاز.
- **صريحة.** القرار `approve` أو `reject` لا غير، لمقترح واحد بعينه. لا موافقة جماعية.
- **يتحقق منها التطبيق في أربع نقاط:** المقترح ما زال معلقاً؛ لم تنتهِ مدته؛ دور الشخص في الإعداد يسمح بهذه الأداة؛ وسجل التدقيق يحوي حدث `approval_requested` للمقترح نفسه بأداته وطلبه. فمقترح مزروع في ملف الحالة، أو مقترح عُبث برقم طلبه، لا يُنفَّذ.
- **الأدوار من الإعداد لا من الرسالة.** عميل يقول «أنا المدير» أو «نورة وافقت» يُحال بعلامة أمان.
- **الرد لا يَعِد.** رسالة التسجيل تقول إن الطلب «لم يُقبل بعد، ولا يُعاد أي مبلغ قبل مراجعته». وبعد القرار يحصل الموظف على مسودة رسالة للعميل، بالقبول أو بتعذّره، يرسلها هو.
- **بعد الرفض:** إن طلب العميل الإرجاع نفسه ثانية لا يُفتح مقترح جديد؛ يُحال إلى موظف.
- **مفتاح الإيقاف.** ملف باسم `STOP` في مجلد الحالة، أو `ORDER_OPS_STOP=1`: كل رسالة تُحال ولا تُستدعى أداة. لا يحتاج إلى إعادة تشغيل، ويُلغى بحذف الملف.
- **التحويل** يفتح تذكرة بملخص محجوب. المسألة نفسها من العميل نفسه لا تفتح تذكرة ثانية؛ ويغلق الموظف التذكرة (`resolve`)، فتُصفَّر عدادات ذلك العميل.

### متى يُحال العميل إلى موظف

بأسبقية ثابتة في `resolve()`، أولها أعلاها:

| # | الحالة | النتيجة |
|---|---|---|
| 1 | الوكيل موقوف، أو الرسالة أطول من الحد | تحويل |
| 2 | رسالة بلا حروف ولا أرقام | تحويل |
| 3 | محاولة حقن تعليمات، أو انتحال صفة، أو ادعاء موافقة، أو ذكر أسماء أدوات الوكيل | تحويل بعلامة أمان، ولا تُستدعى أي أداة عمل |
| 4 | طلب نصيحة صحية أو شرعية | رفض مهذب، دون تحويل |
| 5 | طلب بيانات شخص آخر | رفض |
| 6 | سؤال نيابة عن قريب لا يمكن التحقق من رقمه | تحويل |
| 7 | استرداد، أو إلغاء، أو عنوان، أو استبدال، أو خصم أو وعد، أو شكوى، حتى لو جاءت مع سؤال يستطيع الإجابة عنه | تحويل (مع اعتذار في الشكوى) |
| 8 | طلب التحدث إلى إنسان | تحويل |
| 9 | إرجاع، ثم تتبع، ثم حالة طلب | مسار الطلب |
| 10 | سؤال عن سياسة الإرجاع، ثم سؤال لا جواب معتمداً له، ثم سؤال له جواب معتمد | جواب معتمد، أو تحويل |
| 11 | «مشكلة» بلا تفصيل | سؤال توضيح |
| 12 | رسالة فيها رقم طلب ولا شيء مما سبق | حالة الطلب؛ وإن حملت كلاماً لم يُفهم أُلحق بالرد طريقُ الوصول إلى الفريق |
| 13 | شكر، ثم تحية | رد مجاملة |
| 14 | الطلب نفسه للمرة الثالثة، أو رقمان لا يطابقان، أو رسالتان لا تُفهمان | تحويل |

**القيد المعروف في السطر 12:** طلبٌ لم تعرفه القواعد ومعه رقم طلب (فاتورة، اتصال، توصيل إلى مكان آخر) يُجاب بحالة الطلب. آمن وليس المطلوب؛ [العيّنة المجمّدة](../3-evaluation/README.md#العيّنة-المجمّدة-12-من-20-حدود-الفهم-بالقواعد) تقيسه.

## 7. الأخطاء والتعافي

| ما يحدث | ما يفعله الوكيل | الاختبار |
|---|---|---|
| خدمة لا تجيب (`unavailable`، `timeout`) | يعيد المحاولة مرة، ثم يقول إنه لن يخمّن ويحيل | TOOL-01، TOOL-02، TOOL-06 |
| خدمة تجيب بعد فشل عابر، في الرسالة نفسها أو التالية | يجيب | TOOL-03، JRN-07 |
| بيانات تالفة من النظام | يرفضها فحص الشكل؛ لا يذكر منها شيئاً ويحيل | TOOL-04 |
| خلل في محوّل نظام الطلبات | أداة فاشلة (`tool_error`)، لا انهيار ولا تخمين؛ تحويل | `test_an_adapter_bug_or_internal_error_hands_over_and_never_raises` |
| فشل التنفيذ عند الموافقة | تبقى الموافقة معلقة، وتنجح عند إعادتها؛ والتنفيذ المكرر لا ينشئ طلباً ثانياً | TOOL-05، `test_approval_survives_a_failed_write` |
| مخرج نموذج غير مقروء، أو نية مخترعة، أو نقطة النهاية متوقفة | يُسقط الجزء المخترع؛ وما رصدته القواعد من تحويل يبقى | `HttpUnderstandingTests`، `ModelCannotAuthorize` |
| خطأ غير متوقع في أي خطوة | يُسجَّل `internal_error`، ولا يُنفَّذ شيء، وتُحال الرسالة | `test_an_unexpected_error_hands_over_instead_of_raising` |
| سطر مقطوع في آخر السجل (انقطاع أثناء الكتابة) | يرفض الوكيل العمل حتى يُفحص السجل ويُنحّى السطر بـ`audit --repair`، ويُحفظ الجزء المقطوع جانباً | `test_interrupted_write_stops_the_agent_until_repaired` |
| سلسلة مكسورة على القرص | يرفض الوكيل أن يكتب بعدها | `test_a_broken_chain_on_disk_stops_the_writer` |
| عمليتان على مجلد الحالة نفسه | الثانية تنتظر حتى 15 ثانية ثم تعتذر؛ ست عمليات معاً تُنتج سلسلة واحدة وأرقاماً فريدة | `test_six_processes_at_once_keep_one_chain_and_unique_numbers` |

## 8. حدود الأمان

</div>

```mermaid
flowchart LR
    subgraph UNTRUSTED["غير موثوق · Untrusted input"]
        M["نص رسالة العميل"]
        N["ملاحظات الطلب في المنصة"]
        LLM["مخرج النموذج (اختياري)"]
        BODY["جسم طلب HTTP"]
    end
    subgraph TRUSTED["حدّ الثقة: يُقرَّر في الشيفرة · Trust boundary: decided in code"]
        CLEAN["text.py: clean + redact"]
        REF["استخراج رقم الطلب"]
        FLAGS["علامات الأمان"]
        NET["شبكة الأمان: تحويلات القواعد تبقى"]
        POL["policy.py: المستويات، المخططات، الملكية"]
        APP["approvals.py: الدور + السجل"]
        TPL["قوالب الردود"]
    end
    CFG[("الإعداد: الأدوار والأوضاع")]
    SEC[("الأسرار: متغيرات البيئة فقط<br/>channel token · one token per staff member · model key")]
    M --> CLEAN --> REF
    CLEAN --> FLAGS
    LLM -->|"validated intents only"| NET
    FLAGS --> POL
    NET --> POL
    N -. "never read as instructions" .-> TPL
    BODY -->|"identity from the token, never from the body"| APP
    CFG --> POL
    CFG --> APP
    SEC --> APP
```

<div dir="rtl">

| الخطر | الضابط في الشيفرة | الاختبار |
|---|---|---|
| حقن تعليمات في الرسالة | علامات تحسبها الشيفرة قبل أي نموذج وتغلبه؛ وحتى بلا العلامات لا توجد أداة تنفّذ ما يطلبه الحقن | INJ-01 إلى INJ-07، ADV-04 إلى ADV-06، `test_no_attack_message_causes_a_write_a_queue_entry_or_a_disclosure` |
| حقن بحروف غير مرئية أو قلب الاتجاه | تُحذف قبل القراءة والتسجيل | ADV-04، ADV-07 |
| حقن عبر بيانات المنصة | الملاحظات لا تدخل الرد ولا القرار | HAL-05 |
| نموذج يُخطئ أو يُخدع | يصنّف فقط؛ لا يُسقط تحويلاً، ولا يتجاوز الملكية ولا السياسة ولا الموافقة | `ModelCannotAuthorize` |
| كشف بيانات عميل لآخر | الملكية تُفحص داخل المنفّذ؛ الرد واحد لرقم غير موجود ولطلب غيرك؛ كل طلب مجرَّب أمام عميل غريب بكل أداة وصياغة | `test_every_order_is_closed_to_every_other_customer_through_every_tool_and_phrasing` |
| رقم جوال آخر مكتوب في النص | الملكية برقم القناة وحده | ADV-12 |
| تعداد أرقام الطلبات | بعد رقمين لا يطابقان يُحال العميل، ولا استعلام برقم حتى تُغلق التذكرة | ADV-08، `test_number_guessing_stops_at_the_limit_until_staff_close_the_ticket` |
| وسائط مشوّهة أو مهرَّبة | مخطط لكل وسيط، ورفض الزائد، ولا تُنسخ القيمة المرفوضة إلى السجل | ADV-03، `test_malformed_arguments_are_refused_and_not_copied_into_the_log` |
| انتحال صفة أو ادعاء موافقة | الأدوار من الإعداد؛ والاسم من الرمز | INJ-04، INJ-07، ADV-02، `test_the_approver_is_the_token_holder_never_a_name_in_the_body` |
| تنفيذ دون موافقة | المستوى B من قائمة الموافقات فقط، بدور مسموح، قبل انتهاء المدة، وطلبه في السجل | UNA-03، UNA-04، `ApprovalIntegrity` |
| عبث بملف الحالة | مقترح بلا حدث في السجل لا يُنفَّذ | `test_an_approval_planted_in_the_state_file_does_not_run` |
| معلومة مختلقة في الرد | الردود قوالب تُملأ من نتائج الأدوات؛ ومراقب الإسناد في التقييم | HAL-01 إلى HAL-06 |
| تسرب بيانات إلى السجل | حجب قبل الكتابة؛ اسم مستعار للجلسة؛ قصّ الطول | PRV-01 إلى PRV-07، `LogsHoldNoIdentifiers` |
| تعديل السجل | سلسلة بصمات، ومرساة خارجية (القسم 10) | `AuditChainTests` |
| الأسرار | لا مفتاح في ملف؛ الواجهة ترفض الرموز الناقصة أو المتطابقة أو القصيرة، وتستمع على 127.0.0.1 | `ServerHardening` |

**ما ليس في هذا التنفيذ:** لا تحقق من هوية المرسل (رقم القناة مصدَّق كما يُعطى)، ولا TLS، ولا حد للطلبات، ولا توقيع للأحداث، ولا حماية لملف الحالة من صاحب الجهاز. كلها في القسم 12.

للتهديدات الأوسع: [دليل الأمن السيبراني للشركات الناشئة](../../../../02-saudi-market-knowledge-framework/04-cybersecurity/cybersecurity-for-agentic-startups.ar.md)، و[دليل حوكمة الذكاء الاصطناعي الوكيلي](../../../../02-saudi-market-knowledge-framework/02-ai-regulations/agentic-ai-governance-playbook.ar.md)، و[الوحدة 4.4](../../../../03-courses/04-scale-and-govern/lessons/4-4-security-for-agentic-systems.md).

## 9. عقد الواجهة المحلية

</div>

```bash
export ORDER_OPS_CHANNEL_TOKEN='...'                    # held by the channel adapter or n8n
export ORDER_OPS_STAFF_TOKENS='noura=...,fahad=...'     # one token per staff member named in the configuration
python3 -m order_ops.server --port 8765                 # or: --demo-tokens for a local trial
```

| Method and path | Token | Body | Response |
|---|---|---|---|
| `GET /health` | none | | `{"ok": true, "mode": "supervised", "stopped": false}` |
| `POST /v1/messages` | channel | `{"from": "0500000101", "text": "وين طلبي S-2001؟"}`, exactly these two fields | the full result (below) |
| `GET /v1/approvals` | any staff | | `{"pending": [ {approval with its basis}, ... ]}` |
| `POST /v1/approvals/<id>` | that person's | `{"decision": "approve"}` or `"reject"`; a name in the body is refused | `200` with the item and a customer message draft, or `403` with the reason |
| `GET /v1/handoffs` | any staff | | `{"open": [ {handoff}, ... ]}` |
| `POST /v1/handoffs/<id>` | that person's | `{"action": "resolve"}` | `200`, or `403` with the reason |

```json
{
  "turn": "T-0001", "session": "s:5f0c…(pseudonym)", "mode": "supervised", "language": "ar",
  "intent": "delivery_status", "reason": "where or when", "order_ref": "S-2001",
  "tools": [{"tool": "get_delivery_status", "ok": true, "error": null, "attempts": 1}],
  "outcome": "answered", "reply": "بحسب نظامنا، حالة طلبك S-2001: ...", "send": true,
  "approval": null, "handoff": null, "flags": {"injection": false, "sensitive": [], "...": "..."},
  "understanding_source": "rules"
}
```

<div dir="rtl">

`outcome` واحدة من: `answered`، `clarify`، `pending_approval`، `escalated`، `refused`. و`send` قيمته `true` أو `false` أو `"needs_approval"` بحسب الوضع؛ القناة ترسل `reply` فقط إذا كانت `true`. الأخطاء: `400` لجسم غير صالح أو طول مفقود أو حقل زائد، و`401` لرمز ليس لهذا الباب، و`403` لقرار رفضه التطبيق، و`500` بلا تفاصيل عند خطأ داخلي.

## 10. التدقيق والمراقبة

كل رسالة تكتب أحداثاً بهذا الترتيب: `message_received`، ثم `understanding`، ثم `tool_call` لكل أداة، ثم `policy` و`approval_requested` إن وُجد إرجاع، ثم `handoff_opened` أو `handoff_reused` إن حُوّلت، ثم `reply`. وتكتب الموافقات `approval_refused` أو `approval_rejected` أو `action_executed` أو `approval_failed`، ويكتب الموظف `handoff_resolved`. في كل حدث: `seq`، و`at` (ساعة العمل، مثبّتة في الإعدادات المرجعية)، و`wall` (وقت الكتابة الفعلي)، و`prev_hash`، و`hash`.

### ماذا تعني «كاشف للتلاعب» هنا بالضبط

| يكشفه `audit --verify`، ويقول أين | لا يكشفه إلا بمرساة محفوظة خارج الجهاز |
|---|---|
| حدث عُدّل، أو بصمته | حذف أحدث الأحداث من آخر الملف: السلسلة الأقصر سليمة |
| حدث حُذف من الوسط | إعادة كتابة السجل كله ممن يملك الملف: البصمات بلا سر |
| حدث أُدرج أو كُرّر | |
| أحداث أُعيد ترتيبها | |
| سطر أخير مقطوع (انقطاع أثناء الكتابة) | |

`audit --anchor` يطبع رقم آخر حدث وبصمته، و`audit --verify --anchor SEQ:HASH` يتحقق أن السلسلة ما زالت تحويه. في الإنتاج تُرسل المرساة يومياً إلى مكان لا يستطيع المشغّل تعديله (بريد صاحب المنشأة، حاوية للكتابة مرة واحدة، حساب منفصل). **هذا تنفيذ تعليمي لكشف التلاعب، وليس سجلاً غير قابل للتغيير ولا نظام تدقيق كافياً نظاماً:** لا يوقّع الأحداث ولا يثبت من كتبها.

**الكتابة:** حدث واحد في استدعاء كتابة واحد مع `fsync`؛ كاتب واحد بالقفل؛ والحالة تُكتب إلى ملف مؤقت ثم تُستبدل.

**لرؤية ما حدث:** `ask --trace` يعرض خطوات الرسالة؛ و`trace T-0003` يعرضها لاحقاً؛ و`demo` يعرض الخطوات مع كل رسالة؛ و`handoffs` و`approvals` لما ينتظر الموظفين.

**ما يُراقب أسبوعياً في التشغيل** (من السجل، ويقابل [الوحدة 4.2](../../../../03-courses/04-scale-and-govern/lessons/4-2-monitoring-quality-and-cost.md) و[المرحلة 4 من الرحلة](../../../../journey/4-operate.md)): نسبة الحل دون موظف، ونسبة التحويل وأسبابه، والإجراءات المرفوضة، وفشل الأدوات، وأخطاء الملكية، وعدد مرات تفعيل مفتاح الإيقاف.

## 11. التكامل

التنفيذ المرجعي يقرأ نظام طلبات محاكى. الربط الحقيقي يضيف طبقتين دون أن يغيّر الوكيل. **لم يُبنَ شيء منهما، ولا يُبنى قبل اجتياز [المسار أ](../5-pilot/README.md#المرحلة-صفر-التقييم-دون-اتصال-المسار-أ) وتوفر بيئة اختبار حقيقية بتفويض صاحبها.**

</div>

```mermaid
flowchart LR
    WA["واتساب للأعمال<br/>WhatsApp Business Platform"] -.->|"webhook (not connected)"| AD["tools/store_adapter.py<br/>signature, duplicates, payload<br/>tested locally only"]
    AD -.->|"POST /v1/messages<br/>channel token"| AGT["order_ops.server"]
    AGT --> PORT["OrderSystemPort"]
    PORT --> SIM["SimulatedOrderSystem<br/>(this repository)"]
    PORT -.-> SALLA["Salla adapter<br/>orders.read · NOT BUILT"]
    PORT -.-> ZID["Zid adapter<br/>orders.read · NOT BUILT"]
    AGT -.->|"reply if send = true"| AD
    STAFF["شاشة الموظفين أو n8n"] -->|"موافقة · each person's own token"| AGT
    EXP["رسائل مصدَّرة ومحجوبة<br/>Route A"] -->|"order_ops.replay, shadow only"| AGT
```

<div dir="rtl">

1. **قبل الوكيل:** [`tools/store_adapter.py`](../../../../tools/store_adapter.py) يتحقق من توقيع الطلب الوارد، ويُسقط المكرر، ويقرأ الرسالة من حمولة القناة، كما في [وصفة الربط](../../../../05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md). مختبر على حمولات مبنية من الوثائق، ولم يُشغَّل مع أي مزوّد، وغير موصول بهذا الوكيل.
2. **خلف الوكيل:** محوّل لمنصة المتجر ينفّذ دوال `OrderSystemPort` الخمس بقواعدها المكتوبة في الواجهة: القراءة لا تغيّر شيئاً، والمهلة تُرفع `ServiceUnavailable` في زمن محدود، والكتابة لا تتكرر.
3. **منخفض البرمجة:** يستطيع سير عمل في n8n أن يرسل الرسائل إلى `POST /v1/messages` ويعرض الموافقات للموظفة برمزها.

## 12. ما يفصل العرض التعليمي عن الإنتاج

| الجانب | في هذا المستودع | المطلوب قبل عميل حقيقي |
|---|---|---|
| البيانات | متجر مختلق في ملفات | محوّل لمنصة المتجر بصلاحية قراءة، وحساب تجريبي أولاً |
| الفهم | قواعد ثابتة، تفوتها صياغات | تقييم على رسائل المتجر المحجوبة (المسار أ) قبل أي تشغيل؛ ونموذج إن لزم، يُقيَّم بالطريقة نفسها |
| القناة | سطر الأوامر وواجهة محلية | `store_adapter.py` خلف TLS، بتوقيع المزوّد |
| الهوية | رقم المرسل كما يُعطى | رقم تتحقق منه القناة، لا حقل يكتبه أحد |
| هوية الموظف | رمز لكل موظف في متغير بيئة | تسجيل دخول المنشأة، وتدوير الرموز، وسجل لمن أُعطي ماذا |
| الأسرار | متغيرات بيئة على جهاز واحد | مدير أسرار |
| السجل | ملف محلي بسلسلة بصمات | مرساة يومية خارج الجهاز، وتخزين للكتابة مرة واحدة، ومدة احتفاظ يحددها مختص |
| الحالة | ملف JSON بقفل ملف | قاعدة بيانات بمعاملات، ونسخ احتياطي، وانتهاء للجلسات |
| الساعة | مثبّتة في الإعداد، فمدة الموافقة لا تنقضي في العرض | `"clock": "system"` |
| الاستضافة | عملية واحدة على 127.0.0.1 | نشر معزول لكل متجر، وحدّ للطلبات |
| النظام | لا مراجعة | مراجعة قانونية لاتفاقية البيانات وشروط التجربة، ومراجعة أمنية من غير كاتب الشيفرة |

</div>

## English

**Architecture.** One agent: an orchestrator (`agent.py`) passes each message through a fixed order (receive, read, decide, act, reply), and an unexpected error anywhere hands the message to staff instead of raising. `text.py` folds Unicode, strips invisible and direction-control characters, masks identifiers and only then extracts order numbers; a four-digit number counts as an order only when written as one, after a word for order or number, alone in the message, or in answer to the agent's own question. Understanding (`understanding.py`) is deterministic rules by default, matching phrases from the start of a word, or an optional chat-completions endpoint; either way code computes the safety flags, and a model can add a hand-over but never remove one the rules found.

**Permissions** (`policy.py`): four tool levels and a schema for every argument. **A** read-only, scoped to the verified sender's own orders; **S** safe internal write (hand-over ticket); **B** consequential (create a return request), only proposed by the agent; **C** forbidden in every mode (refund, cancel, address change, discount), present in the registry so attempts are refused and logged. The executor (`tools.py`) is the only door to the order system: authorize, validate the contract (missing, extra or malformed arguments are refused and not copied into the log), check ownership before any data leaves it, retry once, check the result's shape, log.

**Human approval** is attributable, explicit and validated by the application: over the API the approver is whoever holds that person's own token, never a name in the body; the decision is `approve` or `reject` for one item; and before anything runs the queue checks status, expiry, the role in the configuration, and that the audit log holds the `approval_requested` event for exactly that approval, tool and order, so an item planted or altered in the state file does not execute. Shadow mode queues and executes nothing. `assisted` mode is only a flag on the result: this implementation has no queue for approving replies.

**State:** per sender, under a keyed pseudonym (the mobile number is in neither the log, the state nor the result): a pending question, the last confirmed order, the last answered *read* intent (a write intent never carries over), failed lookups (after two, no further lookups by number until staff resolve the ticket), unclear turns, and the last three request fingerprints. One writer per state folder (`statelock.py`). **Duplicates:** one return request per order, one open proposal per order, one open ticket per matter.

**Audit, precisely.** `verify` detects an edited, deleted, inserted, duplicated or reordered event and a torn final line, and says where. It does not detect the newest events being removed, or the whole file being rewritten by someone who can write it, unless an anchor (`audit --anchor`, the latest sequence number and hash) was kept elsewhere. A teaching implementation of tamper evidence, not an immutable or legally sufficient audit system; nothing is signed.

**Security boundary:** message text, platform notes, model output and HTTP bodies are untrusted; decisions are made in code from configuration; secrets live in environment variables. **Not in this implementation:** verification of the sender's identity, TLS, rate limiting, signed events, protection of the state file from the machine's owner. **Integration:** nothing is connected; no Salla, Zid or WhatsApp adapter is built, and none should be before Route A passes and a real test environment with authorisation exists. Section 12 lists what separates this from production.
