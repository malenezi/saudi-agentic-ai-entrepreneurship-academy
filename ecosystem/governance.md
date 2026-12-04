# الحوكمة ومستويات الدليل · Governance and evidence levels

**Status:** 3 December 2026; level 5 renamed and contribution intake added on 4 December 2026 (v0.16) · Applies to every page, tool and claim in the repository · Builds on the existing rules in `CONTRIBUTING.md`, `RELEASE-READINESS.md` and the framework's content standard; it replaces none of them

<div dir="rtl">

**القاعدة الواحدة:** لكل مورد حالة معلنة، ولا يُرفع مستواه دون الدليل المسمّى لذلك المستوى. ما لا دليل عليه يُكتب «لم يُختبر حتى الآن»، ولا يُسكت عنه.

</div>

## 1. Evidence levels

The resource directory shows one level per resource: the highest it has reached. The levels are cumulative.

| Level | Arabic | Evidence required | Reached today by |
|---|---|---|---|
| Documented | موثّق | Published in the repository with sources where facts are external | Every page |
| Technically tested | مختبَر تقنياً | Automated tests in `tests/` or recorded runs, on invented data | Calculators, founder agents (scripted and stand-in runs), the five n8n templates, Course 2 labs, the reference venture, the store dataset |
| Specialist reviewed | راجعه مختص | A named lawyer, tax adviser or security specialist, with a date and scope, recorded in the page | **Nothing** |
| Tested with users | جُرِّب مع مستخدمين | Real learners or founders used it; the result is recorded | **Nothing** |
| Piloted in a business | جُرِّب في منشأة | A real business ran it in shadow mode or a controlled evaluation (staff approve every output), with a pilot report. Named "Deployed in a business" until v0.16; a production deployment is recorded as evidence at this level or the next | **Nothing** |
| Commercial outcome shown | نتيجة تجارية مثبتة | A customer paid, or a saving was measured against a baseline | **Nothing** |

`tests/test_catalog.py` fails if any resource claims a level above the two reached. Raising that ceiling is a deliberate change to `REACHED` in `tools/catalog_data.py`, made in the same pull request as the evidence.

## 2. Content lifecycle

Not every resource needs every stage, but its stage must be explicit in its status line.

| Stage | Meaning | Marker |
|---|---|---|
| Draft | Open pull request or marked draft | "Draft" in the status line; not linked from landing pages |
| Reviewed | Read by the maintainer or a second contributor before merge | Merged pull request |
| Published | On `main` and on the site | Default |
| Technically tested | See level 2 | Test file named in the status line |
| Specialist reviewed | See level 3 | Reviewer, date and scope in the status line |
| User tested | See level 4 | Link to the record |
| Deprecated | Kept for history, no longer recommended | "Deprecated" in the status line, with the replacement; listed in `not-adopted.md` where one exists. Never deleted silently |

## 3. Saudi market information

Every material regulatory or market claim carries:

- the source (official where one exists), entered in `SOURCES.md` with an identifier;
- the publication or update date, where the source shows one;
- the last verification date;
- the relevant authority;
- applicability (who and what it covers);
- limitations, and the disclaimer that it is not legal, tax or financial advice.

**Never** fabricate a regulation, fee, deadline or programme. **Never** imply legal validation. Where specialist review is outstanding, the page says so. Where a fact cannot be traced to its source it is removed and recorded in `not-adopted.md` (the verified-only rule of 20 November 2026).

**Finding what is stale.** The weekly link workflow catches dead sources. A page whose last verification date is more than six months old should be re-checked before it is relied on; the directory will surface verification dates in Horizon 2 so this can be filtered rather than remembered.

## 4. AI-generated material

Material drafted with an AI assistant is never presented as independently verified. Where AI wrote content that a person then approved, the status line says who approved it and what they checked (as the store dataset does). Generated media (the four videos) say so on the page.

## 5. Reference implementations

| Label | Meaning |
|---|---|
| Simulated | Runs against a scripted or keyword model; no language model |
| Locally tested | Run on the maintainer's machine with a local model; results committed |
| API tested | Run against a hosted model API; results committed |
| Integration tested | Connected to the real channel or platform (WhatsApp, Salla, Zid) and exercised |
| User tested | Used by a real business's staff or customers (counts as "piloted in a business" when it runs in shadow mode or under staff approval) |
| Production deployed | Running for a business, with an operating report |

Today the five n8n templates are simulated and locally tested (three recorded runs with a small local model); the reference venture is simulated, its code tested on the maintainer's machine without a language model; no implementation is integration tested, user tested or deployed.

## 6. Contributions

The open contribution model in `CONTRIBUTING.md` is unchanged. From v0.16 every contribution goes through one [intake routine](../CONTRIBUTING.md#contribution-intake): a first response within seven days, Saudi corrections first, an evidence level assigned at merge, credit to the contributor, and a monthly public digest. For contributors who do not use Git, issue forms remain the route. A new question guide is accepted when it routes existing resources to a question that recurs; it is not a place for new curriculum. A new Saudi case is accepted with sources and an evidence level.

## 7. Licensing

Unchanged: CC BY 4.0 for content, Apache-2.0 for code, third-party notices in `THIRD-PARTY.md`, citation in `CITATION.cff`, reporting in `SECURITY.md`. The generated pages and the catalog are content (CC BY 4.0); their builders are code (Apache-2.0).
