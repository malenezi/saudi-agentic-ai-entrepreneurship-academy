# تقرير التنفيذ والتحقق · Implementation and verification report

<div dir="rtl">

[المشروع المرجعي](README.md) · 30 نوفمبر 2026

يقول هذا التقرير ما بُني، وما شُغّل فعلاً وبأي نتيجة، وما لم يُشغَّل. لا يُذكر فيه اختبار لم يُنفَّذ.

</div>

## 1. What was built

| Component | Files | State |
|---|---|---|
| A. Opportunity and validation | `1-opportunity/README.md`, `discovery-interviews.md`, `evidence-register.md` | Written. Business, interviews and figures are invented and labelled |
| B. Architecture | `2-architecture/README.md` (six Mermaid diagrams; two more in component A) | Written against the code in this folder |
| C. Reference implementation | `order_ops/` (13 modules, standard library only), `data/` (shipments, three extra orders, return policy, English approved content), `config/` (five configurations and the model instructions) | Built and tested locally |
| D. Evaluation | `3-evaluation/scenarios.json` (88 scenarios, 96 turns), `acceptance.json`, `report.md`, `results.json`, `README.md`; `order_ops/evaluate.py` | Built and run |
| E. Business model | `4-business/README.md`, `assumptions.json`, `unit_economics.py`, `unit-economics-output.md` | Built and run; figures are projections |
| F. Pilot | `5-pilot/README.md`, `report-templates.md` | Written; not applied with a store |
| G. Capstone | `6-capstone/README.md` | Written; no learner has taken it |
| Tests | `tests/test_reference_venture.py` (34 tests) | Run |

**Repository files changed:** `06-case-studies/README.md`, `START-HERE.md`, `README.md`, `README.en.md`, `journey/README.md`, `journey/2-build.md`, `01-academy/learning-pathways.md`, `03-courses/README.md`, `ROADMAP.md`, `CHANGELOG.md`, `.gitignore`, `site-index.json` (rebuilt by `tools/build_site.py`). No lesson, deck, quiz, card, template or existing tool was changed. `SOURCES.md` is unchanged: no new external information was introduced; provider facts cite the existing entries A256, A263 and A264.

## 2. Features implemented in the agent

1. Arabic (Modern Standard and common Saudi dialect) and English, with Arabic in Latin letters answered in Arabic; Arabic-Indic digits.
2. Intent identification by deterministic rules with a fixed precedence; optional chat-completions endpoint, validated, with code-computed safety flags overriding it.
3. Order lookup from the invented store dataset, read in place, scoped to the verified sender's own orders; lookup by the sender's number when no order number is given.
4. Delivery status from carrier events, with expected dates only as recorded.
5. Return eligibility against the store's approved policy; eligible returns queued for a named returns officer; nothing executes without that approval.
6. Hand-over to staff with a masked summary for refunds, cancellations, address changes, discounts and promises, complaints, requests for a person, out-of-knowledge questions, injections, impersonation, repeated requests and failures.
7. Structured tool execution through one executor: tool levels A, S, B, C; argument contracts; ownership before data leaves the executor; one retry; output validation.
8. Explicit authorization: level C refused in every mode; level B only via the approval queue, by configured role, before expiry; nothing queued in shadow mode.
9. Hash-chained audit log with redaction of ID, card, IBAN and mobile numbers; tamper detection.
10. Graceful handling of unavailable, slow or corrupted services: retry once, then "we will not guess" and a hand-over.
11. Three modes (shadow, assisted, supervised), a stop switch (file or environment variable), persistent state across processes, a command line and a token-protected local HTTP API.

## 3. Tests executed and their actual results

All runs on 30 November 2026, in this session's Linux workspace.

| What | Command | Result |
|---|---|---|
| Venture tests, Python 3.13.18 | `python3 -m unittest tests.test_reference_venture` | **34 tests, OK** |
| Venture tests, Python 3.9.25 | same, with Python 3.9 | **34 tests, OK** |
| Evaluation, first run | `python3 -m order_ops.evaluate` | **86 of 88; not met** (data accuracy 96.6%, privacy 6 of 7). Two defects: a phrasing gap for opening hours (MSA-06); card-number digit groups read as order numbers (PRV-02) |
| Evaluation, after the two fixes | same | **88 of 88; all criteria met**: task completion, tool selection, data accuracy, escalation accuracy and recall, response quality all 100%; 0 unauthorized actions in 32 opportunities; 0 grounding violations; p95 latency 0.4 ms for the simulated pipeline. No expectation was edited |
| Cross-check on the store dataset's 85 messages | `python3 -m order_ops.evaluate --crosscheck` | **80 of 85** outcome agreement; three design differences, two phrasing gaps left unfixed (3-evaluation/README.md) |
| Unit economics | `python3 4-business/unit_economics.py` | Runs; output file matches the calculator (tested) |
| Demo | `python3 -m order_ops.cli demo` | Eight workflows, a refused approval by the wrong role, an approval by the returns officer, audit chain intact |
| CLI across processes | `ask`, `approvals`, `approve`, `audit --verify` with a state folder | Worked; also covered by a test |
| Local API, by hand | server started with two tokens; `curl` to `/health`, `/v1/messages` with and without a token | 200, 401, then an answered delivery status |
| Server without tokens | `python3 -m order_ops.server` | Refused to start, with the reason |
| Model configuration without its environment variables | `--config config/http-model.json ask` | Clear error, exit code 2 |
| Repository checks | `make check` (`tools/check_repo.py` and the whole test suite) | **481 Markdown files, 0 problems; 238 tests, OK** on Python 3.13; the same on Python 3.9 |
| Mermaid diagrams | each block parsed with `mermaid.parse` from mermaid 11 (npm), outside the repository | **8 diagrams, 0 failures**. Parsed, not visually inspected on GitHub |
| Site index | `python3 tools/build_site.py`, then `--check` | Rebuilt; up to date |

**Not executed:** the agent with a real language model; any connection to WhatsApp, Salla or Zid; any real store, real message, real customer, learner or reviewer; CI on GitHub for this branch (it runs when the pull request is opened); a load or security test.

## 4. Known limitations

- **Understanding is rules, not a model.** Any phrasing nobody wrote down can be missed (two such gaps are visible in the cross-check). Safety comes from asking once, then handing over, never from guessing.
- **The scenarios and the rules share an author.** High pass rates are expected and are not comparable with performance on unseen messages.
- **Everything commercial is invented:** interviews, the store, volumes, minutes, prices, costs. The opportunity score falls from 80 to 40 of 115 when only real evidence counts.
- **No platform adapter.** The agent reads a simulated order system through `OrderSystemPort`; a Salla or Zid adapter was deliberately not built without a real account and store.
- **Sender identity is taken as given.** In a deployment it must come from the channel's verified number, never from a field the customer types.
- **The audit chain makes tampering detectable, not impossible.**
- **The local server** is single-process, without TLS or rate limiting; it binds to 127.0.0.1.
- **Dialect coverage is general Saudi**, with no dialect labels and no second reader.

## 5. Security and governance considerations

- Permissions are enforced in code at three points: the tool registry (levels), the executor (ownership and contracts), the approval queue (roles from configuration, expiry, shadow mode).
- Prompt injection is detected in code before any model and cannot be overridden by one; planted instructions in platform data are never read into replies or decisions.
- The same reply is given for a non-existent order and for someone else's order; after two non-matching numbers the customer goes to staff, which limits enumeration.
- Sensitive identifiers are masked before anything is written to the log, and before order numbers are extracted.
- Secrets live only in environment variables; the API refuses identical or missing tokens.
- Governance references, not restated: the Academy's [agentic AI governance playbook](../../../02-saudi-market-knowledge-framework/02-ai-regulations/agentic-ai-governance-playbook.ar.md), [cybersecurity guide](../../../02-saudi-market-knowledge-framework/04-cybersecurity/cybersecurity-for-agentic-startups.ar.md) and [PDPL founder guide](../../../02-saudi-market-knowledge-framework/03-data-protection-pdpl/pdpl-founder-guide.ar.md), all awaiting specialist review. No Saudi regulatory requirement is created or interpreted in this venture.

## 6. Outstanding production prerequisites

1. A read-only adapter for the host store's platform implementing `OrderSystemPort`, tested first on a developer or trial store.
2. The channel in front: `tools/store_adapter.py` behind TLS, with the provider's signature check, run through the pilot zero provider cases P1 to P10.
3. An evaluation on the host store's own masked messages, with acceptance criteria signed before the run.
4. A specialist's review of the data agreement and pilot terms, including whether messages may pass through a model provider outside the Kingdom and how long the audit log is kept.
5. Isolated hosting per store, a secrets manager, rate limiting, state backups, and the daily anchoring of the audit hash somewhere the operator cannot edit.
6. A staff screen (or an n8n workflow) for approvals and hand-overs.
7. The stop and rollback drilled and timed before day 1.

## 7. Recommended next step for a real-world pilot

Take this agent through **Route A of the [pilot zero protocol](../../../03-courses/validation/pilot-zero.md)** with one consenting online store: export one past week of its WhatsApp messages and staff replies, mask them in the store, label them, and run them through the agent in shadow mode offline. That answers the venture's first and largest assumption, the resolution rate against the store's 34% break-even, before any adapter, channel or contract is built, and it needs no provider account. Only if the number clears the break-even does the live route (adapter, channel, signed terms) make sense.

<div dir="rtl">

## الخلاصة بالعربية

بُني المشروع المرجعي بمكوّناته السبعة. الوكيل يعمل محلياً بالعربية والإنجليزية، وصلاحياته تفرضها الشيفرة، واجتاز التقييم كاملاً بعد إصلاح عيبين كشفهما التشغيل الأول (86 من 88، ثم 88 من 88)، ونجحت الاختبارات الأربعة والثلاثون على Python 3.9 و3.13، وفحوص المستودع كلها. **لم يُجرَّب شيء منه مع متجر حقيقي أو نموذج لغوي حقيقي أو قناة أو متعلمين، وكل ما فيه من أعمال وأرقام تجارية مختلق.** الخطوة التالية الموصى بها: المسار أ من التجربة صفر مع متجر واحد يوافق، لقياس نسبة الحل على رسائله الحقيقية قبل بناء أي ربط.

</div>
