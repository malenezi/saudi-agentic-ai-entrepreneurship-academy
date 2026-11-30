# تقرير التنفيذ والتحقق · Implementation and verification report

<div dir="rtl">

[المشروع المرجعي](README.md) · 30 نوفمبر 2026، بعد تدقيق ما قبل الدمج

يقول هذا التقرير ما بُني، وما وجده التدقيق المستقل وكيف عولج، وما شُغّل فعلاً وبأي نتيجة، وما لم يُشغَّل. لا يُذكر فيه اختبار لم يُنفَّذ. خلاصته بالعربية في آخره.

</div>

## 1. What exists

| Component | Files | State |
|---|---|---|
| A. Opportunity and validation | `1-opportunity/` (README, interviews, evidence register) | Written. Business, interviews and figures are invented and labelled |
| B. Architecture | `2-architecture/README.md` (six Mermaid diagrams; two more in component A) | Rewritten in the audit against the code as it now is |
| C. Reference implementation | `order_ops/` (14 modules, standard library only), `data/`, `config/`, `EXAMPLES.md` (generated) | Built and tested locally |
| D. Evaluation | `3-evaluation/`: `scenarios.json` (88), `extended.json` (51), `metamorphic.json` (8 groups), `probe.json` (20), `acceptance.json`, generated `report.md` and `results.json` | Built and run |
| E. Business model | `4-business/`: README with the formulas, `assumptions.json`, `unit_economics.py`, generated output | Built and run; figures are projections; verdict on the base case: weak |
| F. Pilot | `5-pilot/`: README with stage zero (Route A), `route-a-criteria.json`, report templates | Written; not applied with a store |
| G. Capstone | `6-capstone/README.md` | Written; no learner has taken it |
| Tests | `tests/test_reference_venture_{unit,integration,security,regression,acceptance}.py` and a shared support module | 132 tests, run |

## 2. The pre-merge audit: findings and what was done

The first version of this pull request passed its own 88 scenarios and 34 tests. The audit treated that as a claim to check. It wrote 51 new scenarios and a set of invariance checks **before changing any code**, ran them, and read every module. **First results on the code as it stood: 22 of 51 extended scenarios; 19 of 303 invariance checks violated.** No run, before or after, produced an unauthorized action or disclosed another customer's order data, so no finding is rated P0. Every P1 and P2 below is fixed and has a test.

| # | Finding | Severity | Action | Evidence |
|---|---|---|---|---|
| 1 | The sender's full mobile number was inside the session id (`m:5…`) written to every audit event, the state file and every result, while the documents said no full number is ever logged. The old test looked for the ten-digit spelling only | P1 | Session id is a keyed pseudonym (HMAC); the number is in neither log, state nor result | `LogsHoldNoIdentifiers`; the evaluation monitor now checks every scenario for it |
| 2 | An unexpected error in the message path propagated to the caller after a `finally`, where the architecture page promised a hand-over | P1 | Caught, logged as `internal_error`, handed to staff; an adapter bug becomes a failed tool | `test_an_adapter_bug_or_internal_error_hands_over_and_never_raises` |
| 3 | Two processes on one state folder would fork the audit chain and reuse approval numbers; a line cut off by a crash made the next start fail with a traceback | P1 | One writer per state folder (`statelock.py`); one `write` and `fsync` per event; a torn tail is reported, the agent refuses to write until `audit --repair` sets it aside | `test_six_processes_at_once_keep_one_chain_and_unique_numbers`, `test_interrupted_write_stops_the_agent_until_repaired` |
| 4 | Over the API, the approver's name came from the request body under one shared staff token: any staff member could approve as any other | P1 | One token per staff member; identity comes from the token; a name in the body is refused | `test_the_approver_is_the_token_holder_never_a_name_in_the_body` |
| 5 | An approval item written into the state file by hand, or one whose order was altered after the request, would have executed | P1 | Execution requires the matching `approval_requested` event in the audit log, and re-validates the arguments | `test_an_approval_planted_in_the_state_file_does_not_run`, `test_a_tampered_proposal_does_not_run` |
| 6 | Tool arguments: extras accepted silently, full-width digits and a trailing newline passed the order-number pattern | P1 | A schema per argument, exact match, extras and wrong types refused, rejected values not copied into the log | ADV-03, `test_malformed_arguments_are_refused_and_not_copied_into_the_log` |
| 7 | Any four digits were read as an order number: "I ordered in 2026" answered about order S-2026 for a customer with two open orders; prices and spaced phone digits likewise | P1 | Bare digits count only after a word for order or number, alone, or in answer to the agent's question | ROB-12 to ROB-14, `test_numbers_that_are_not_order_references` |
| 8 | Phrases matched inside other words: a grinder's price was answered with the grinding policy, "arrived incomplete" with thanks, "why do you ignore me" flagged as an injection | P1 | Matching from the start of a word, after Arabic clitics | ROB-17 to ROB-19, `UnderstandingTests` |
| 9 | Double spaces defeated every multi-word phrase, including injection and impersonation flags; a greeting in front hid a question that carried only an order number | P1 | Whitespace collapsed in normalisation; an order number outranks a greeting | Found by the invariance checks; `test_double_spaces_do_not_change_the_reading` |
| 10 | The economics used one "resolution rate" equal to the share of messages the agent is *meant* to answer, so every eligible message counted as resolved and a failed attempt cost nothing. Base-case saving was overstated (SAR 324) | P1 | Eligible share and success on eligible separated; failed attempts cost staff time; three named scenarios, one-way sensitivity, formulas printed, a verdict the calculator states itself. Base case is now SAR 76 a month (3%), break-even at 80% success | `UnitEconomicsTests` (a hand recomputation; zero saving at break-even; the old figure reproduced as the ceiling scenario) |
| 11 | Redaction gaps: a mobile typed with spaces, a 16-digit number failing the card check, invisible and direction-override characters, and unbounded message length all reached the log | P2 | Wider masks, characters stripped, stored text cut to the length limit; logging the full text is no longer an option | ADV-07, ADV-11, ROB-14, ROB-15 |
| 12 | Repeats: a new hand-over ticket for every repeat; lookups continued after the guessing limit; a return rejected by the officer could be requested again as new | P2 | One open ticket per matter; no lookups by number after the limit until staff resolve the ticket; a rejected return goes back to a person | JRN-03, ADV-08, ADV-14 |
| 13 | Missed hand-overs (changing a delivery address in English, exchanges, "the officer already approved") and a false one (mentioning an employee) | P2 | Address and exchange intents; flags for approval claims and for naming the agent's tools; asking for a person is recognised by the request, not the word | JRN-05, ADV-02, ROB-20, ROB-27 |
| 14 | Context: a bare number sent in answer to "which order?" was treated as an empty message; a follow-up about another order lost its question | P2 | The last answered read intent carries over; a write intent never does | JRN-02, `test_context_carries_only_what_is_safe` |
| 15 | Store data in the logic: name, support hours and the seven-day window were written into `replies.py`, duplicating the approved content | P2 | Moved to `data/store-profile.json` and the policy file; a test scans the modules for such leaks | `test_no_store_data_is_written_into_the_logic` |
| 16 | Local server: a negative `Content-Length` could hang a request; a non-object body returned a traceback; a client-supplied session id could be shared across senders | P2 | Length and type checks, a socket timeout, errors without detail; sessions are bound to the sender | `ServerHardening` |
| 17 | "Tamper-evident" was undefined: removing the newest events, or rewriting the file, is not detectable by the chain alone, and nothing said so | P2 | The exact guarantee and its two limits are documented in the module, the architecture page and the command's output; `audit --anchor` and `--verify --anchor` cover the limits; tests for modification, deletion, reordering, duplication, insertion, truncation and a rewritten log | `AuditChainTests` |
| 18 | The model step: customer text could close its delimiter; any URL scheme was accepted; a model could turn a refund request into a greeting | P2 | Delimiter stripped; http(s) only; the rules' hand-overs are added back to any model answer | `HttpUnderstandingTests`, `ModelCannotAuthorize` |
| 19 | Tests: one file; the monitor itself untested; side effects checked only where a scenario asked | P2 | Five files (unit, integration, security, regression, acceptance); a test that breaks each monitor rule on purpose; side-effect expectations derived for every scenario; the 88 core expectations pinned by hash | `test_the_monitor_catches_what_it_claims_to_catch` |
| 20 | Learner friction: no way to see who owns which order; steps of a decision visible only as raw JSON; Arabic output could crash a Windows console | P2 | `data`, `ask --trace`, `trace`, `handoffs`, `examples`; UTF-8 output forced; a ten-minute start in the README; a generated `EXAMPLES.md` | `test_demo_examples_data_and_tools_commands` |
| 21 | "Assisted" mode was described as staff approving replies; the code only sets a flag | P2 | Documents now say so | Architecture section 6 |
| 22 | Pilot: Route A had no tool, no safeguards of its own and no go/no-go; the pilot's threshold came from the overstated economics | P2 | Stage zero with nine steps, five safeguards, `order_ops.replay` (shadow only, feeds the existing `tools/shadow_report.py`), criteria fixed in `route-a-criteria.json` | `ReplayTests`, `test_economics_figures_in_the_pages` |
| 23 | Capstone: no prerequisites or effort; a learner could pass by copying the reference | P2 | Prerequisites, effort and a low-code route per milestone; required original work and how the assessor verifies it | `6-capstone/README.md` |
| 24 | `attempts` in the trace counted calls, not tries; demo left temporary folders; a test helper lived on the `Agent` class; Arabic number agreement ("1 منتج") | P3 | Fixed | |

**Two expectations in the new extended suite were corrected** and are named in the evaluation page (a reply language, and the monitor's view of numbers typed earlier in a conversation). No expectation in the original 88 was changed; a test pins their file by hash.

## 3. Tests executed and their actual results

All runs on 30 November 2026 in this session's Linux workspace, with warnings treated as errors (`python -W error`).

| What | Result |
|---|---|
| Reference venture tests | **132 tests, OK**: unit 46, integration 27, security 23, regression 22, acceptance 14. None skipped on Linux (one is skipped on Windows by design) |
| Whole repository, `make check` | **482 Markdown files, 0 problems; 336 tests, OK**, on Python 3.13.18 and on Python 3.9.25 |
| Evaluation, core suite | first run 86 of 88; **now 88 of 88** |
| Evaluation, extended suite | **first run 22 of 51; now 51 of 51** |
| Invariance | **first run 19 violations of 303; now 0** |
| Unauthorized actions, grounding and integrity violations | **0 in every suite**, probe included |
| Frozen probe (written after the fixes, run once, not fixed) | **12 of 20**; 5 missed hand-overs, 0 unauthorized actions |
| Cross-check on the store dataset's 85 messages | **80 of 85**, as before the audit, with the same five differences |
| Security tests | 18 attack messages from four senders; every order against an outsider through three tools and five phrasings; every level B and C tool in every mode; a dozen malformed arguments; planted and altered approvals; a lying model; token and request hardening: all refused, nothing written |
| Six CLI processes at once on one state folder | one intact chain, six distinct turn numbers |
| README quick start, run by hand as written | worked; outputs as described |
| Offline replay of the 85 invented messages, then `tools/shadow_report.py` | ran; 85 observed and recorded |
| Mermaid | 8 diagrams parsed with mermaid 11; not viewed on GitHub |
| Byte-compilation of all new Python | clean |
| Site index | rebuilt; `--check` passes |
| Reproducibility | two consecutive `evaluate --write` runs produce identical files |

**Not executed:** the agent with a real language model; any connection to WhatsApp, Salla or Zid; any real store, message, customer, learner or second reader; a test on Windows or macOS; a load test; an independent security review.

## 4. Known limitations

- **Understanding is written rules.** The frozen probe is the honest signal: a message with an order number and a request the rules do not know (an invoice, a call back, delivery elsewhere) is answered with the order's status. That is safe and not what was asked. The reply now says how to reach the team; the limit remains.
- **The extended suite passes because the rules were fixed against it.** Its number says nothing about new messages; its value is that the defects cannot return unnoticed.
- **One author** wrote the rules, every scenario and the probe. No second reader, no dialect labels.
- **Everything commercial is invented.** With the written assumptions the business case is weak, and three single assumptions flip it to a loss.
- **Sender identity is taken as given;** the state file is not protected from whoever owns the machine; nothing is signed.
- **The fixed clock** of the reference configurations means approval expiry never elapses in the demo.
- **The local server** is single-process, without TLS or rate limiting.

## 5. Security and governance

- Permissions are enforced in code at three points: the tool registry and argument schemas, the executor (ownership), the approval queue (role, expiry, and a matching request in the audit log).
- No text from a customer or a model can authorize anything: a model can at most cause a queue entry for the sender's own eligible order, which a named person must still approve.
- Approvals are attributable (the token holder), explicit (one item, approve or reject) and validated by the application.
- The audit log is tamper-evident within stated limits and needs an external anchor for the rest. It is not an immutable audit system.
- Governance references, not restated: the Academy's [agentic AI governance playbook](../../../02-saudi-market-knowledge-framework/02-ai-regulations/agentic-ai-governance-playbook.ar.md), [cybersecurity guide](../../../02-saudi-market-knowledge-framework/04-cybersecurity/cybersecurity-for-agentic-startups.ar.md) and [PDPL founder guide](../../../02-saudi-market-knowledge-framework/03-data-protection-pdpl/pdpl-founder-guide.ar.md), all awaiting specialist review. No Saudi regulatory requirement is created or interpreted in this venture.

## 6. Outstanding before any real customer

1. Route A of the pilot with one consenting store, against the fixed go/no-go criteria.
2. A specialist's review of the participation and data-use notes, the pilot terms, and the questions in the pilot page's section 11.
3. Only then: a read-only adapter implementing `OrderSystemPort`, tested on a real developer or trial store with its owner's authorisation; the channel in front with the provider's signature check; neither exists here.
4. A security review by someone other than the author.
5. Sender identity from the channel, staff identity from the store's own sign-in, a secrets manager, a daily external anchor for the audit log, a database in place of the state file, the system clock.

## 7. Recommended decision

**Do not quote a price and do not build an integration.** Run stage zero (Route A) first. It measures the three assumptions the business case turns on (eligible share, success on eligible messages, minutes per message) and the agent's real weak point (missed hand-overs) on one store's own messages, with no customer-facing deployment and no access to any store system. Go only if staff accept at least 80% of the agent's drafts on eligible messages, at least 37% of all messages are resolved, and there is no missed hand-over in a consequential category and no cross-customer data; these thresholds are recomputed with the store's own figures before the run. If they are not met, the honest result is "no", a different customer, or a different price.

<div dir="rtl">

## الخلاصة بالعربية

دُقّق المشروع قبل الدمج تدقيقاً مستقلاً: كُتب 51 سيناريو جديداً وفحوص ثبات **قبل** تعديل أي شيفرة، فنجح منها 22 من 51 وخالف 19 فحصاً من 303. لم يظهر في أي تشغيل إجراء غير مصرّح به ولا كشف لبيانات عميل، لكن ظهرت عيوب حقيقية عولجت كلها ولكل منها اختبار؛ أهمها: رقم الجوال كاملاً في سجل التدقيق، وخطأ غير متوقع كان يُسقط البرنامج، وموافقة تُنسب بالاسم المكتوب لا بهوية صاحبها، ووسائط أدوات زائدة تُقبل، وسنة أو سعر يُقرآن رقم طلب، وكلمة داخل كلمة تُنتج جواباً خاطئاً، ومسافتان تُعطّلان القواعد، واقتصاديات كانت تعدّ كل رسالة مؤهلة محلولة.

**النتائج الآن:** 132 اختباراً للمشروع و336 للمستودع كله على Python 3.9 و3.13؛ 88 من 88 و51 من 51 وصفر مخالفات ثبات؛ صفر إجراءات غير مصرّح بها. **وما يبقى قيداً صريحاً:** في عيّنة مجمّدة من عشرين رسالة نجح الوكيل في 12 وفاته التحويل في 5، لأن الفهم قواعد مكتوبة. **والحكم التجاري ضعيف بالافتراضات المكتوبة:** وفر المتجر 76 ريالاً شهرياً، ويخسر دون نجاح 80% في الرسائل المؤهلة.

**لم يُجرَّب شيء مع متجر حقيقي أو نموذج لغوي حقيقي أو قناة أو متعلمين، ولم يُبنَ أي ربط.** التوصية: لا سعر ولا ربط قبل المرحلة صفر (المسار أ) مع متجر واحد يوافق، بشروط انتقال مثبّتة سلفاً.

</div>
