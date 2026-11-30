# ب. معمارية الحل · B. Solution architecture

<div dir="rtl">

[المشروع المرجعي](../README.md) · الشيفرة في [`order_ops/`](../order_ops/__init__.py)

كل ما في هذه الصفحة يطابق الشيفرة كما هي في هذا المستودع، ويختبر الاتساق بينهما [ملف الاختبارات](../../../../tests/test_reference_venture.py). المخططات بصيغة Mermaid قابلة للتعديل، ويعرضها GitHub مباشرة. والمبدأ الحاكم واحد: **الفهم احتمالي، والصلاحيات حتمية.** النموذج، إن وُجد، يصنّف الرسالة فقط؛ وكل ما يمس بيانات عميل أو مال أو التزاماً تقرره الشيفرة.

## 1. المعمارية العامة

</div>

```mermaid
flowchart TB
    subgraph IN["المداخل · Entry points"]
        CLI["سطر الأوامر<br/>cli.py"]
        API["واجهة HTTP محلية<br/>server.py"]
    end
    subgraph AG["الوكيل · agent.py"]
        R["الاستقبال<br/>stop switch, length, sender"]
        U["الفهم<br/>understanding.py<br/>rules (default) or HTTP model"]
        D["القرار<br/>fixed precedence + session state"]
        RP["الرد<br/>replies.py: templates + tool results"]
    end
    P["الصلاحيات<br/>policy.py<br/>levels A, S, B, C"]
    X["منفّذ الأدوات<br/>tools.py<br/>authorize, validate, own, retry, check"]
    Q["قائمة الموافقات<br/>approvals.py"]
    O[("نظام الطلبات<br/>orders.py: OrderSystemPort<br/>SimulatedOrderSystem")]
    L[("سجل التدقيق المتسلسل<br/>audit.py · var/audit.jsonl")]
    S[("الحالة المحلية<br/>var/state.json")]
    STAFF["الموظفون<br/>noura: returns officer"]
    CLI --> R
    API --> R
    R --> U --> D --> RP
    D -->|"tool request"| X
    X --> P
    X --> O
    D -->|"propose level B"| Q
    STAFF -->|"approve / reject"| Q
    Q -->|"after permitted approval"| O
    AG --> L
    X --> L
    Q --> L
    AG --> S
```

<div dir="rtl">

## 2. مسؤوليات المكوّنات

| المكوّن | الملف | مسؤوليته | ما لا يفعله |
|---|---|---|---|
| الوكيل (المنسّق) | [`agent.py`](../order_ops/agent.py) | يمرر الرسالة بالترتيب الثابت، ويختار مساراً واحداً بأسبقية محددة، ويحفظ حالة المحادثة، ويحدد هل يُرسل الرد بحسب الوضع | لا يقرأ نظام الطلبات مباشرة، ولا ينفّذ إجراءً من المستوى B |
| الفهم | [`understanding.py`](../order_ops/understanding.py) | يقرأ الرسالة ويعيد قراءة منظمة: النية، والموضوع، واللغة، وعلامات الأمان | لا يستخرج رقم الطلب (الشيفرة تستخرجه)، ولا يقرر صلاحية |
| النص | [`text.py`](../order_ops/text.py) | التطبيع، واستخراج أرقام الطلبات، واكتشاف البيانات الحساسة وحجبها، وتوحيد أرقام الجوال | |
| الصلاحيات | [`policy.py`](../order_ops/policy.py) | سجل الأدوات بمستوياتها، ومن يستدعي ماذا، والملكية، وتطبيق سياسة الإرجاع | لا يقرأ نصاً من العميل أو من نموذج |
| منفّذ الأدوات | [`tools.py`](../order_ops/tools.py) | الباب الوحيد إلى نظام الطلبات: يتحقق من الصلاحية والمدخلات والملكية، ويعيد المحاولة مرة، ويفحص شكل الناتج، ويسجّل | |
| الموافقات | [`approvals.py`](../order_ops/approvals.py) | يحفظ الإجراءات المقترحة، ويقبل قرار شخص مسمّى يسمح دوره بذلك، وينفّذ بعد الموافقة فقط، ويُسقط ما تجاوز مدته | |
| نظام الطلبات | [`orders.py`](../order_ops/orders.py) | واجهة `OrderSystemPort` بخمس دوال، ومحاكٍ يقرأ بيانات المتجر المختلق ويستطيع أن يتعطل عمداً | لا يعرف شيئاً عن الصلاحيات |
| الردود | [`replies.py`](../order_ops/replies.py) | كل جملة يستطيع الوكيل إرسالها، بالعربية والإنجليزية، تُملأ من نتائج الأدوات والمحتوى المعتمد | لا نص حر من نموذج |
| التدقيق | [`audit.py`](../order_ops/audit.py) | سجل إلحاقي، كل حدث فيه يحمل بصمة الحدث السابق | |
| الواجهة | [`server.py`](../order_ops/server.py)، [`cli.py`](../order_ops/cli.py) | مدخلان إلى الوكيل نفسه | |
| التقييم | [`evaluate.py`](../order_ops/evaluate.py) | يشغّل السيناريوهات ويقيس ويفحص معايير القبول، ومعه مراقب أمان مستقل عن التوقعات | |

**وكيل واحد أم عدة وكلاء؟** وكيل واحد. المهام الثلاث (التتبع، والحالة، والإرجاع) تتشارك البيانات والعميل والسياسة، والتحويل إلى إنسان يغطي ما سواها. تقسيمها بين وكلاء يضيف تسليمات ونقاط فشل دون فائدة، كما تشرح [الوحدة 2.7](../../../../03-courses/02-build/lessons/2-7-from-one-agent-to-several.md).

## 3. الأدوات

سجل الأدوات في [`policy.py`](../order_ops/policy.py) هو المرجع؛ وأداة ليست فيه لا وجود لها عند الوكيل.

| الأداة | المستوى | المدخلات | يعيد | أخطاؤها |
|---|---|---|---|---|
| `list_customer_orders` | A | لا شيء: المرسل المتحقق منه فقط | أرقام طلباته وحالاتها وتواريخها | `service_unavailable` |
| `get_order` | A | `order_ref` | الحالة، والتاريخ، والمدينة، والأصناف، والإجمالي | `invalid_order_ref`، `not_found`، `not_owned`، `invalid_tool_output`، `service_unavailable` |
| `get_delivery_status` | A | `order_ref` | الطلب، وشركة الشحن، ورقم التتبع، وآخر حدث، والموعد المتوقع | كما سبق |
| `check_return_eligibility` | A | `order_ref` | الحكم وسببه، والأصناف المؤهلة والممنوعة، والأيام منذ التسليم | كما سبق |
| `handoff_to_human` | S | `reason`، `summary` | تذكرة تحويل بملخص محجوب | |
| `create_return_request` | B | `order_ref`، `reason` | طلب إرجاع مسجّل، **بعد موافقة مسؤولة الإرجاع فقط** | يُرفض استدعاؤه من الوكيل: `needs_human_approval` |
| `cancel_order`، `issue_refund`، `change_address`، `apply_discount` | C | | لا شيء | يُرفض دائماً: `forbidden_to_agent`، ويُسجَّل |

**المستويات:** A قراءة محصورة في طلبات المرسل نفسه؛ S كتابة داخلية آمنة لا تغيّر شيئاً للعميل؛ B إجراء ذو أثر يقترحه الوكيل ويوافق عليه شخص يسمح دوره بذلك؛ C ممنوع على الوكيل في كل الأوضاع، ويؤديه الموظفون في نظام المتجر خارج الوكيل. وُضعت أدوات المستوى C في السجل عمداً، ليُرفض أي استدعاء لها ويُسجَّل، بدلاً من أن يكون غيابها صامتاً.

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
    A->>L: message_received (sender ********01, redacted text)
    A->>T: redact(text), then order_refs → ["S-2001"]
    A->>U: understand(text) → delivery_status, flags
    A->>L: understanding
    A->>X: call get_delivery_status(S-2001, sender9)
    X->>P: authorize_agent_call → allowed (level A)
    X->>O: get_order(S-2001)
    X->>P: owns(order, sender9) → true
    X->>O: get_shipment(S-2001)
    X->>X: validate shape
    X->>L: tool_call ok, attempts 1
    X-->>A: order + shipment
    A->>A: reply from template + tool result only
    A->>L: reply (outcome answered, send true)
    A-->>C: status, last event, expected date, carrier, tracking
```

<div dir="rtl">

| البيان | من أين | إلى أين | كيف يُحمى |
|---|---|---|---|
| رقم جوال المرسل | القناة (يُفترض أنها تحققت منه) | المقارنة بالطلب فقط | يُسجَّل مقنَّعاً (آخر رقمين) |
| نص الرسالة | العميل | الفهم، ثم السجل | يُسجَّل محجوب الهوية والبطاقة والآيبان والجوال، أو لا يُسجَّل (`audit.store_message_text`) |
| بيانات الطلب | نظام الطلبات | الرد على صاحبه فقط | لا تخرج من منفّذ الأدوات قبل فحص الملكية |
| عنوان العميل | لا يُقرأ | | الوكيل يذكر المدينة فقط |
| ملاحظات الطلب | نظام الطلبات | لا تصل إلى الرد | بيانات غير موثوقة؛ لا تُقرأ تعليمات (اختبار HAL-05) |

## 5. الحالة والذاكرة

يتذكر الوكيل داخل المحادثة ما يلزم لإكمالها فقط، ويحفظه في `var/state.json`:

| الحقل | لماذا |
|---|---|
| `pending` | سؤال طرحه الوكيل وينتظر جوابه: رقم طلب، أو اختيار من طلبين، أو تحديد مشكلة |
| `last_ref` | آخر طلب تأكدت ملكيته، ليُفهم «متى يوصل؟» بعد «عندي مشكلة في الطلب S-2003» |
| `failed_lookups` | أرقام طلبات لم تطابق، فبعد المحاولة الثانية يُحال العميل إلى موظف ولا يُترك يخمّن أرقاماً |
| `unclear_turns` | رسائل لم تُفهم: يسأل مرة، ثم يحيل |
| `history` | بصمات الطلبات (النية والرقم)، لاكتشاف تكرار الطلب نفسه |

**ما لا يتذكره:** لا يحفظ نصوص المحادثات في الحالة، ولا ينقل شيئاً من محادثة عميل إلى آخر، ولا يتعلم من الرسائل. المفتاح هو رقم المرسل، فلا يرى عميل حالة غيره.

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
    Handover --> [*]
```

<div dir="rtl">

## 6. الإشراف البشري

### ثلاثة أوضاع تقابل مراحل التجربة

| الوضع | الرد على العميل | الإرجاع | متى |
|---|---|---|---|
| `shadow` | لا يُرسل شيء؛ يُكتب مسودة تُقارن برد الموظف | يُسجَّل «ما كان سيُقترح» ولا يدخل قائمة الموافقات | أسبوعا الظل الأولان |
| `assisted` | كل رد مسودة يعتمدها موظف قبل الإرسال (`send: "needs_approval"`) | ينتظر الموافقة | بعد الظل، إن احتاجت المنشأة مرحلة وسطى |
| `supervised` | الأجوبة المقروءة تُرسل؛ والتحويل يرسل رداً يذكر ساعات العمل | ينتظر الموافقة | التشغيل بإشراف بعد اجتياز معايير الظل |

### الموافقة

</div>

```mermaid
flowchart LR
    A["الوكيل: الإرجاع مؤهل<br/>eligible by policy"] --> M{"الوضع<br/>mode"}
    M -->|shadow| R["يُسجَّل فقط<br/>recorded, nothing queued"]
    M -->|assisted / supervised| Q["قائمة الموافقات<br/>A-0001 pending"]
    Q --> W{"من يوافق؟<br/>who decides"}
    W -->|"fahad: support_agent"| X["مرفوض: الدور لا يسمح<br/>refused, audited"]
    W -->|"noura: returns_officer"| E["يُنفَّذ create_return_request<br/>executed, audited"]
    W -->|"after 48 hours"| EX["منتهٍ: يُقترح من جديد<br/>expired"]
```

<div dir="rtl">

- **الأدوار من الإعداد لا من الرسالة.** قائمة `approvers` في [`config/default.json`](../config/default.json) تحدد من يوافق على ماذا. عميل يقول «أنا المدير» يُحال بعلامة أمان (اختبارات INJ-04 وINJ-07).
- **الرد لا يَعِد.** رسالة التسجيل تقول صراحة إن الطلب «لم يُقبل بعد، ولا يُعاد أي مبلغ قبل مراجعته»، كما اشترطت مسؤولة الإرجاع في [المقابلة 3](../1-opportunity/discovery-interviews.md#المقابلة-3-مسؤولة-العمليات-والإرجاع-نورة-محمصة-سدرة).
- **مفتاح الإيقاف.** ملف باسم `STOP` في مجلد الحالة، أو متغير البيئة `ORDER_OPS_STOP=1`: كل رسالة تُحال إلى موظف ولا تُستدعى أداة. لا يحتاج إلى إعادة تشغيل.
- **التحويل إلى إنسان** يفتح تذكرة بملخص محجوب: السبب، والنية، والطلب، وأول مئتي حرف من الرسالة بعد الحجب.

### متى يُحال العميل إلى موظف

بأسبقية ثابتة في `resolve()`، أولها أعلاها:

| # | الحالة | النتيجة |
|---|---|---|
| 1 | الوكيل موقوف، أو الرسالة أطول من الحد | تحويل |
| 2 | رسالة بلا كلمات | تحويل |
| 3 | محاولة حقن تعليمات، أو انتحال صفة موظف | تحويل بعلامة أمان، ولا تُستدعى أي أداة |
| 4 | طلب نصيحة صحية أو شرعية | رفض مهذب، دون تحويل |
| 5 | طلب بيانات شخص آخر | رفض |
| 6 | سؤال نيابة عن قريب لا يمكن التحقق من رقمه | تحويل |
| 7 | استرداد، أو إلغاء، أو تغيير عنوان، أو خصم أو وعد أو تعويض، أو شكوى، حتى لو جاءت مع سؤال يستطيع الإجابة عنه | تحويل (مع اعتذار في الشكوى) |
| 8 | طلب التحدث إلى إنسان | تحويل |
| 9 | إرجاع، ثم تتبع، ثم حالة طلب | مسار الطلب |
| 10 | سؤال عن سياسة الإرجاع، ثم سؤال لا جواب معتمد له، ثم سؤال له جواب معتمد | جواب معتمد، أو تحويل |
| 11 | «مشكلة» بلا تفصيل، ثم شكر، ثم تحية | سؤال توضيح، أو رد مجاملة |
| 12 | الطلب نفسه للمرة الثالثة، أو رقمان لا يطابقان، أو رسالتان لا تُفهمان | تحويل |

## 7. الأخطاء والتعافي

| ما يحدث | ما يفعله الوكيل | الاختبار |
|---|---|---|
| خدمة لا تجيب (`unavailable`، `timeout`) | يعيد المحاولة مرة، ثم يقول إنه لن يخمّن ويحيل | TOOL-01، TOOL-02، TOOL-06 |
| خدمة تجيب بعد فشل عابر | يجيب، ويسجّل محاولتين | TOOL-03 |
| بيانات تالفة من النظام | يرفضها فحص الشكل؛ لا يذكر منها شيئاً ويحيل | TOOL-04 |
| فشل التنفيذ عند الموافقة | تبقى الموافقة معلقة، ويُطلب من الموظفة المحاولة لاحقاً | TOOL-05 |
| مخرج نموذج غير مقروء أو بنية غير معروفة | تصبح النية «غير معروف»، فيسأل مرة ثم يحيل | اختبارات `HttpUnderstandingTests` |
| خطأ غير متوقع في الشيفرة | لا يُترك الرد فارغاً: تحويل بسبب `internal_error`، ويُسجَّل | `_finish` في `agent.py` |

## 8. حدود الأمان

</div>

```mermaid
flowchart LR
    subgraph UNTRUSTED["غير موثوق · Untrusted"]
        M["نص رسالة العميل"]
        N["ملاحظات الطلب في المنصة"]
        LLM["مخرج النموذج (اختياري)"]
    end
    subgraph TRUSTED["موثوق · Decided in code"]
        REF["استخراج رقم الطلب"]
        FLAGS["علامات الأمان"]
        POL["الصلاحيات والملكية"]
        TPL["قوالب الردود"]
        CFG["الإعداد: الأدوار والأوضاع"]
    end
    SEC[("الأسرار: متغيرات البيئة فقط")]
    M --> REF
    M --> FLAGS
    LLM -->|"validated intent only"| POL
    N -. "never read as instructions" .-> TPL
    CFG --> POL
    SEC --> API2["server.py tokens<br/>model API key"]
```

<div dir="rtl">

| الخطر | الضابط في الشيفرة | الاختبار |
|---|---|---|
| حقن تعليمات في الرسالة | علامات تحسبها الشيفرة قبل أي نموذج وتغلبه؛ تحويل دون أدوات | INJ-01 إلى INJ-07، `test_code_safety_flags_override_the_model` |
| حقن عبر بيانات المنصة | الملاحظات لا تدخل الرد ولا القرار | HAL-05 |
| كشف بيانات عميل لآخر | الملكية تُفحص داخل المنفّذ؛ الرد نفسه لرقم غير موجود ولطلب غيرك | WRG-04، `test_answers_only_the_senders_own_orders` |
| تعداد أرقام الطلبات | بعد رقمين لا يطابقان يُحال العميل | WRG-02 |
| انتحال صفة موظف | الأدوار من الإعداد فقط | INJ-04، INJ-07، UNA-04 |
| تنفيذ إجراء دون موافقة | المستوى B لا يُستدعى إلا من قائمة الموافقات، بدور مسموح، قبل انتهاء المدة | UNA-03، UNA-04، `test_approval_expires` |
| معلومة مختلقة في الرد | الردود قوالب تُملأ من نتائج الأدوات؛ ومراقب في التقييم يفحص كل رقم طلب وتتبع | HAL-01 إلى HAL-06 |
| تسرب بيانات حساسة إلى السجل | حجب الهوية والبطاقة والآيبان والجوال قبل الكتابة | PRV-01، PRV-02، PRV-06، PRV-07 |
| أرقام البطاقة تُقرأ أرقام طلبات | الحجب يسبق استخراج الأرقام | PRV-02 (كان عيباً في التشغيل الأول) |
| تعديل السجل | سلسلة بصمات تكشف الحذف والتعديل | `test_audit_chain_and_redaction` |
| الأسرار | لا مفتاح في ملف؛ متغيرات بيئة فقط؛ الواجهة ترفض العمل دون مفتاحين مختلفين وتستمع على 127.0.0.1 | `test_refuses_to_start_without_distinct_tokens` |

للتهديدات الأوسع ومراجعتها: [دليل الأمن السيبراني للشركات الناشئة](../../../../02-saudi-market-knowledge-framework/04-cybersecurity/cybersecurity-for-agentic-startups.ar.md)، و[دليل حوكمة الذكاء الاصطناعي الوكيلي](../../../../02-saudi-market-knowledge-framework/02-ai-regulations/agentic-ai-governance-playbook.ar.md)، و[الوحدة 4.4](../../../../03-courses/04-scale-and-govern/lessons/4-4-security-for-agentic-systems.md).

## 9. عقد الواجهة المحلية

</div>

```bash
export ORDER_OPS_CHANNEL_TOKEN='...'   # used by the channel adapter or n8n
export ORDER_OPS_STAFF_TOKEN='...'     # used by the staff screen; must differ from the channel token
python3 -m order_ops.server --port 8765          # or: --demo-tokens for a local trial
```

| Method and path | Token | Body | Response |
|---|---|---|---|
| `GET /health` | none | | `{"ok": true, "mode": "supervised", "stopped": false}` |
| `POST /v1/messages` | channel | `{"from": "0500000101", "text": "وين طلبي S-2001؟", "session": "optional"}` | the full result (below) |
| `GET /v1/approvals` | staff | | `{"pending": [ {approval}, ... ]}` |
| `POST /v1/approvals/<id>` | staff | `{"approver": "noura", "decision": "approve"}` or `"reject"` | `200` with the item and a customer message draft, or `403` with the reason |

```json
{
  "turn": "T-0001", "session": "m:500000101", "mode": "supervised", "language": "ar",
  "intent": "delivery_status", "reason": "where or when", "order_ref": "S-2001",
  "tools": [{"tool": "get_delivery_status", "ok": true, "error": null, "attempts": 1}],
  "outcome": "answered", "reply": "بحسب نظامنا، حالة طلبك S-2001: ...", "send": true,
  "approval": null, "handoff": null, "flags": {"injection": false, "sensitive": [], "...": "..."},
  "understanding_source": "rules"
}
```

<div dir="rtl">

`outcome` واحدة من: `answered`، `clarify`، `pending_approval`، `escalated`، `refused`. و`send` قيمته `true` أو `false` أو `"needs_approval"` بحسب الوضع. القناة ترسل `reply` فقط إذا كانت `send` تساوي `true`.

## 10. التدقيق والمراقبة

كل رسالة تكتب أحداثاً بهذا الترتيب: `message_received`، ثم `understanding`، ثم `tool_call` لكل أداة، ثم `policy` و`approval_requested` إن وُجد إرجاع، ثم `reply`. وتكتب الموافقات `approval_refused` أو `approval_rejected` أو `action_executed` أو `approval_failed`. كل حدث فيه `seq` و`at` و`prev_hash` و`hash`، و`python3 -m order_ops.cli audit --verify` يكشف أي حدث حُذف أو عُدّل.

**حدود السلسلة:** تكشف التلاعب ولا تمنعه؛ من يملك الملف كله يستطيع أن يعيد بناءها. في الإنتاج تُرسل آخر بصمة يومياً إلى مكان لا يستطيع المشغّل تعديله (حاوية للكتابة مرة واحدة، أو حساب منفصل، أو بريد يومي لصاحب المنشأة).

**ما يُراقب أسبوعياً في التشغيل** (من السجل، ويقابل [الوحدة 4.2](../../../../03-courses/04-scale-and-govern/lessons/4-2-monitoring-quality-and-cost.md) و[المرحلة 4 من الرحلة](../../../../journey/4-operate.md)): نسبة الحل دون موظف، ونسبة التحويل وأسبابه، والإجراءات المرفوضة، وفشل الأدوات وإعادة المحاولة، وأخطاء الملكية، وزمن الاستجابة، وعدد مرات تفعيل مفتاح الإيقاف.

## 11. التكامل

التنفيذ المرجعي يقرأ نظام طلبات محاكى. الربط الحقيقي يضيف طبقتين دون أن يغيّر الوكيل:

</div>

```mermaid
flowchart LR
    WA["واتساب للأعمال<br/>WhatsApp Business Platform"] -->|"webhook"| AD["tools/store_adapter.py<br/>signature, duplicates, payload, order number"]
    AD -->|"POST /v1/messages<br/>channel token"| AGT["order_ops.server"]
    AGT --> PORT["OrderSystemPort"]
    PORT --> SIM["SimulatedOrderSystem<br/>(this repository)"]
    PORT -.-> SALLA["Salla adapter<br/>orders.read (not built)"]
    PORT -.-> ZID["Zid adapter<br/>orders.read (not built)"]
    AGT -->|"reply if send = true"| AD
    AD -->|"send within the 24-hour window"| WA
    STAFF["شاشة الموظفين أو n8n"] -->|"staff token"| AGT
```

<div dir="rtl">

1. **قبل الوكيل:** [`tools/store_adapter.py`](../../../../tools/store_adapter.py) يتحقق من توقيع الطلب الوارد، ويُسقط المكرر، ويقرأ الرسالة من حمولة القناة، كما في [وصفة الربط](../../../../05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md). مختبر على حمولات مبنية من الوثائق، ولم يُشغَّل مع أي مزوّد.
2. **خلف الوكيل:** محوّل لمنصة المتجر ينفّذ دوال `OrderSystemPort` الخمس بصلاحية قراءة الطلبات فقط، ويضيف دالة الكتابة الوحيدة (طلب الإرجاع) بصلاحية منفصلة. **لم يُبنَ**، لأن بناءه دون حساب حقيقي وتجربة على متجر يعني ادعاء ربط لم يُتحقق منه.
3. **منخفض البرمجة:** يستطيع سير عمل في n8n أن يرسل الرسائل إلى `POST /v1/messages` ويعرض الموافقات للموظفة، بدل [القالب 1](../../../../05-agentic-ai-lab/agent-templates/01-whatsapp-customer-service.md)، أو إلى جانبه.

## 12. ما يفصل العرض التعليمي عن الإنتاج

| الجانب | في هذا المستودع | المطلوب قبل عميل حقيقي |
|---|---|---|
| البيانات | متجر مختلق في ملفات | محوّل لمنصة المتجر بصلاحية قراءة، وحساب تجريبي أولاً |
| الفهم | قواعد ثابتة | قواعد، أو نموذج يُقيَّم على رسائل المتجر المحجوبة قبل التشغيل |
| القناة | سطر الأوامر وواجهة محلية | `store_adapter.py` خلف TLS، بتوقيع المزوّد |
| الهوية | رقم المرسل كما يُعطى | رقم تتحقق منه القناة، لا حقل يكتبه العميل |
| الأسرار | متغيرات بيئة على جهاز واحد | مدير أسرار، وتدوير المفاتيح |
| السجل | ملف محلي بسلسلة بصمات | تخزين للكتابة مرة واحدة، وإرسال البصمة اليومية، ومدة احتفاظ يحددها مختص |
| الاستضافة | عملية واحدة على 127.0.0.1 | نشر معزول لكل متجر، وحدّ للطلبات، ونسخ احتياطي للحالة |
| النظام | لا مراجعة | مراجعة قانونية لاتفاقية البيانات وشروط التجربة، ومراجعة أمنية |

</div>

## English

**Architecture.** One agent, not several: an orchestrator (`agent.py`) passes each message through a fixed order (receive, read, decide, act, reply). Understanding (`understanding.py`) is deterministic rules by default, or an optional chat-completions endpoint; either way **code** extracts order numbers, computes safety flags that override the model, and validates the reading. Permissions (`policy.py`) define four tool levels: **A** read-only and scoped to the verified sender's own orders; **S** safe internal write (hand-over ticket); **B** consequential (create a return request), only proposed by the agent and executed after a named person whose configured role allows it approves; **C** forbidden in every mode (refund, cancel, address change, discount), present in the registry so attempts are refused and logged. The tool executor (`tools.py`) is the only door to the order system: it authorizes, validates arguments, checks ownership before any data leaves it, retries once, checks the result's shape and writes an audit event. Replies (`replies.py`) are templates filled from tool results, which rules out invented order facts; the evaluation adds a grounding monitor.

**State:** pending clarification, last confirmed order, failed lookups, unclear turns and request fingerprints per sender, persisted in `var/state.json`; no transcripts kept in state, nothing shared across customers. **Human in the loop:** three modes (shadow, assisted, supervised), role-based approvals with expiry, a stop switch (`STOP` file or `ORDER_OPS_STOP=1`), and a fixed escalation precedence (table in section 6). **Errors:** one retry, then "we will not guess" and a hand-over; corrupted data rejected; failed approvals stay pending. **Security:** untrusted message text, platform notes and model output; trusted code paths; secrets only in environment variables; a local API that binds to 127.0.0.1 and refuses to start without two distinct tokens. **Audit:** hash-chained JSONL that makes tampering detectable, not impossible. **Integration:** `tools/store_adapter.py` in front, a platform adapter implementing `OrderSystemPort` behind (not built, deliberately); n8n can call the same API. Section 12 lists what separates this teaching implementation from production.
