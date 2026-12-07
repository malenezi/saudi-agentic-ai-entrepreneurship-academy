# Ecosystem audit report · تقرير مراجعة المنظومة

**Scope:** [Saudi Agentic AI Entrepreneurship Academy (SAAEA)](https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy), [Riyada](https://github.com/malenezi/riyada) and [Bayan](https://github.com/malenezi/bayan)
**Date:** 7 December 2026 · **Baseline:** SAAEA `2772d56` (v0.16 + #123), Riyada `30d4290` (1.1.0 in the repository), Bayan `a3e11da` (1.0.1)
**Environment:** Python 3.13, Node 22, Linux. Every result below was produced by running the command named; nothing is estimated.
**Changes:** one branch per repository, `ecosystem-audit-2026-12`, each reviewed as a pull request (Bayan #5, Riyada #7, SAAEA #124) and merged on the owner's instruction, Bayan first. Bayan's version bump to 1.0.2 went in as Bayan #6. Publishing the Riyada v1.1.0 and Bayan v1.0.2 releases is blocked in this working environment (section 11).

<div dir="rtl">

## الخلاصة التنفيذية

المستودعات الثلاثة سليمة في ذاتها: نجحت فحوصها كلها قبل أي تعديل (480 اختباراً في الأكاديمية، و58 في «ريادة»، و74 في «بيان»). لكن الخلل كان في ما لا تفحصه هذه الاختبارات، أي في المواضع التي يلتقي فيها مستودع بآخر:

- **لم تكن الأكاديمية تفحص عربيتها بأداة «بيان».** فلما شُغّل مدقق الاتجاه على صفحاتها وجد 613 تحذيراً، أبرزها 122 تاريخاً في مركز موارد المؤسس العربي تظهر معكوسة، وأرقام سالبة في الحالة المرجعية تظهر بإشارتها في غير موضعها. أُصلحت كلها في المولّدات لا في الصفحات، وصار الفحص جزءاً من `make check` والتكامل المستمر.
- **لم تكن «ريادة» تُحيل إلى «بيان» حيث يحتاج المؤسس إليه.** مهارتا التسويق والتمويل تخططان لصفحة الهبوط والعرض الاستثماري، ولا تذكران من يبنيهما بعربية سليمة. أُضيفت الإحالة بالعربية والإنجليزية، مع بقاء «بيان» مستقلاً واختيارياً.
- **موجّه «ريادة» كان يجيب الهدف العربي بنص إنجليزي** في النتيجة المطلوبة وقرارات المؤسس. صار عربياً كله، ويمنع المدقق تكرار ذلك.
- **«ريادة» 1.1.0 موصوف بأنه صدر، ولم يُصدَر.** آخر إصدار منشور هو v1.0.1، والصفحة الرئيسية تحيل المؤسس إلى «آخر إصدار» لتنزيل أدوات لا توجد فيه. هذا يحتاج إلى قرار صاحب المستودع، ولم يُنفَّذ.

وصار للمنظومة فحصان مشتركان دائمان: مدقق «بيان» على كل صفحة في الأكاديمية، وفحص كل رابط من الأكاديمية إلى المستودعين المرافقين (104 روابط، كلها سليمة).

</div>

## 1. Executive summary

All three repositories were healthy on their own terms: every existing check passed before any change. The defects sat where one repository meets another, which no single repository's tests looked at.

1. **SAAEA never ran Bayan on itself.** Bayan's `bidi_lint`, run on the Academy's landing pages, diagnostic, resource hub and 521 static pages, reported **613 warnings**: 122 ISO dates in the Arabic resource hub that draw end-first in RTL, 250 language switches without `dir`, signed figures in the reference venture's economics that render as `572−`, and 225 table alignments that the stylesheet silently overrode. All were fixed at the generators; the linter now runs strict in `make check` and CI.
2. **Riyada never handed off to Bayan where a founder needs it.** The go-to-market and fundraising skills plan landing pages and pitch decks; only the README mentioned Bayan. The hand-off is now in both skills and in workflows 2 and 3, in both languages.
3. **Riyada's router answered Arabic objectives partly in English** (outcome, founder decisions, stage). It now answers in Arabic throughout, and its validator requires the Arabic twin of every entry.
4. **Riyada 1.1.0 is documented as released on 6 December but was never tagged.** The latest release is v1.0.1, and the README sends founders to "the latest release" for 1.1 features it does not contain. **Blocked: publishing a release needs the owner's authorisation.**
5. **Two permanent ecosystem checks now exist:** Bayan's linter on everything SAAEA publishes, and `tools/check_companion_links.py`, which fails CI if any of SAAEA's 104 links into Riyada or Bayan stops resolving.

## 2. Repository-by-repository assessment

| | SAAEA | Riyada | Bayan |
|---|---|---|---|
| Role | Open Arabic-first reference for agentic AI ventures in Saudi Arabia (knowledge, diagnostic, hub, courses, lab, evidence) | Country-neutral founder skills, context packs, workflows, templates, scripts | Arabic-first skills and linters for RTL/bilingual web, decks, UX writing |
| Size | 1,455 files; 531 Markdown; 521 generated static pages; 29 decks (435 slides) | 279 files; 11 skills; 5 workflows; 44 en/ar pairs | 75 files; 4 skills; 2 linters (30 rules) |
| Tests before → after | 480 → **486**, all pass | 58 → **61**, all pass | 74 → **74** (cases added inside existing tests), all pass |
| CI | Links, registries, twins, figures, generated outputs, tests; **new:** `companions` job | Sync, validation, tests (with and without openpyxl), linters, router, bundles; release workflow on tags | Tests, sync, spec validation, lint of templates and examples; `skills-ref` reference validator |
| Strengths | Generators with `--check` for every derived file; verified-only knowledge rule; honest readiness labels | Deterministic scorer, release gate, decision records; strong en/ar pairing checks | Linters with tests, rule catalogue generated from code, skill copies sync-checked |
| Main weaknesses found | No Arabic direction check on its own output; generator-level RTL defects | Bayan hand-off missing; English in Arabic router output; untagged 1.1.0; non-portable Makefile | One false positive (BD107 after Latin words); stale description of the Academy |

## 3. Ecosystem architecture

```
Learn and decide (SAAEA)  ──links──▶  Execute (Riyada)  ──links──▶  Deliver in Arabic (Bayan)
 diagnostic, hub, Saudi            skills, workflows,              arabic-rtl-web, arabic-html-slides,
 knowledge, courses, lab,          context packs, eval_runner,     arabic-ux-writing, rtl-audit,
 boundary scenarios,               decision records                bidi_lint, i18n_parity
 evidence record
        ▲                                                                 │
        └──────── SAAEA's CI lints its pages with Bayan, checks its links ┘
```

The rule stays **link, never copy**. No repository depends on another to work. The only runtime coupling added is in SAAEA's CI, which checks Bayan and Riyada out beside itself. Locally, the two new targets skip with a clear message when the checkouts are absent.

### Responsibility matrix

| Concern | Owner | Others |
|---|---|---|
| Saudi regulation, funding, market, providers, sources | SAAEA | Riyada stays country-neutral; Bayan has none |
| Teaching path, exercises, readiness diagnostic, resource hub | SAAEA | Exercises call Riyada and Bayan tools by link |
| Evaluation cases, Saudi boundary scenarios | SAAEA | Scored by Riyada's `eval_runner.py`; no second scorer |
| Scoring, release gate, decision and assumption registers | Riyada | SAAEA's evidence record points to them |
| Founder skills, context packs, workflows, financial model | Riyada | SAAEA maps lessons to them |
| Arabic direction, bilingual parity, Arabic UX wording | Bayan | Riyada hands off; SAAEA is linted by it |

## 4. Cross-repository alignment

| Question (assignment §4) | Finding | Status |
|---|---|---|
| Complementary responsibilities | Clear and documented in all three READMEs and SAAEA's companion page | OK |
| Consistent terminology | Riyada's glossary governs Riyada's Arabic; SAAEA's preferred wording («باللغة العربية أساساً», «الذكاء الاصطناعي القائم على الوكلاء») is now used where Bayan describes SAAEA | Improved |
| Unnecessary duplication | None between repositories. Inside repositories, Riyada's `templates/` ↔ `skills/*/assets` and Bayan's `shared/scripts` ↔ `skills/*/scripts` are deliberate copies so each skill installs alone; both are sync-checked in CI | Justified |
| Academy → Riyada | Lessons and exercises link to Riyada; journey stages 2 and 3 did not | Fixed |
| Riyada → Bayan | Only in the README | Fixed |
| Bayan applied across the ecosystem | Not applied to SAAEA's own pages | Fixed, enforced in CI |
| References accurate | 129 cross-repository deep links, all resolving; Bayan's README had a stale SAAEA description and slide count | Fixed |
| Each repo explains the trio | Yes, in both languages | OK |
| Coherent journey | See section 8 | Improved |

## 5. Issues and severity

Severity: **High** = wrong for users today or hides that class of defect; **Medium** = degrades a journey or Arabic quality; **Low** = maintainability or polish.

| # | Issue | Repo | Severity |
|---|---|---|---|
| H1 | 122 check dates in the Arabic resource hub draw end-first in RTL; 244 other-language names without `dir` | SAAEA | High |
| H2 | No Arabic direction check on SAAEA's own output, so H1, M3 and M4 were invisible | SAAEA | High |
| H3 | Riyada 1.1.0 documented as released but not tagged; README's "latest release" lacks 1.1 tools | Riyada | High |
| M1 | Router printed English outcome, decisions and stage for Arabic objectives | Riyada | Medium |
| M2 | No hand-off from go-to-market, fundraising and workflows 2 and 3 to Bayan | Riyada | Medium |
| M3 | Signed figures (`−572`, `−32%`) render as `572−` in Arabic tables; bare URLs reorder | SAAEA | Medium |
| M4 | English landing page marks its videos `lang="ar"` with English `aria-label`s (screen readers use an Arabic voice) | SAAEA | Medium |
| M5 | Journey stages 2 and 3 did not point to the matching Riyada workflow or Bayan skills | SAAEA | Medium |
| M6 | Table column alignment from Markdown (`align="right"`) is overridden by `page.css` and lost | SAAEA | Medium |
| L1 | Riyada `Makefile` calls `python` (absent on macOS and Debian/Ubuntu); `make check` skipped the tests | Riyada | Low |
| L2 | `bidi_lint` BD107 false positive on ranges after a Latin word (`NIST AI 600-1`) | Bayan | Low |
| L3 | Bayan README: SAAEA called a curriculum; "fifteen decks (264 slides)" is now 29 decks (435 slides) | Bayan | Low |
| L4 | SAAEA companion page: review stamps stale; the Academy's own row still says "curriculum" | SAAEA | Low |
| L5 | Language switchers on diagnostic, hub and catalogue pages lack `dir` | SAAEA | Low |
| L6 | `ResourceWarning`s from unclosed files in Bayan's validator | Bayan | Low |
| L7 | `index.html` and `index.en.html` differ in structure (English splits the deck gallery by course) | SAAEA | Low, by design |
| L8 | Riyada CI does not run the `skills-ref` reference validator that Bayan's CI runs | Riyada | Low |
| L9 | SAAEA CI pins actions at `@v7`, Riyada and Bayan at `@v4`/`@v5` | All | Low |
| L10 | Bayan has no `v1.0.0` tag; `plugin.json` says 1.0.0 while the release is 1.0.1 (documented: skills unchanged) | Bayan | Low, documented |

## 6. Implemented fixes and affected files

**SAAEA** (`ecosystem-audit-2026-12`)
- `tools/build_hub.py`: `dir` on other-language names; dates wrapped in `<bdi dir="ltr">`; `dir` on the language switcher. Regenerated `hub.html`, `hub.en.html`. (H1, L5)
- `tools/build_pages.py`, `assets/site/page.css`: `bidi_fixes()` turns `align=` into a logical `data-align` that the stylesheet honours, and isolates U+2212 signed numbers and bare URLs outside code. Regenerated `pages/`. (M3, M6)
- `tools/build_diagnostic.py`, `tools/build_catalog.py`: `dir` on language switchers. `tools/site_bodies.py`: `lang="ar"` removed from English-labelled videos. Regenerated pages. (M4, L5)
- `Makefile`, `.github/workflows/ci.yml`: `make rtl` (Bayan `bidi_lint --strict` on 534 files plus decks with the deck profile) and `make companions`, both in `make check`; new CI job `companions`. (H2)
- `tools/check_companion_links.py` (new): verifies every link into Riyada or Bayan against a checkout. (Assignment §4.8)
- `journey/2-build.md`, `journey/3-sell.md`: optional hand-offs to Riyada and Bayan, Arabic and English. (M5)
- `07-resources/companion-repositories.md`, `CONTRIBUTING.md`, `CHANGELOG.md`: review stamps, the Academy's row, this review's checks, how to run the new targets. (L4)
- Tests: `tests/test_pages.py` (`DirectionFixes`, 4), `tests/test_hub.py` (`HubDirection`, 1), `tests/test_scripts.py` (`CompanionLinks`, 1). One historical changelog line rewritten (`10 شرائح / 11 شريحة`) so the strict lint has no exceptions.

**Riyada** (`ecosystem-audit-2026-12`)
- `skills/go-to-market/SKILL.md`, `skills/fundraising/SKILL.md`, `workflows/02-plan-to-funding.{en,ar}.md`, `workflows/03-launch-to-traction.{en,ar}.md`: hand-off to Bayan. (M2)
- `registry.json` (`outcome_ar`, `founder_decisions_ar` for 11 skills), `tools/route.py` (Arabic stage, dimension, no-match message), `tools/validate.py` (Arabic twins required). (M1)
- `Makefile`: `PY ?= python3`; `make check` = everything CI runs. (L1)
- Tests: `SisterRepositoryHandOffs` (2), `Router.test_arabic_answer_is_arabic` (1). `CHANGELOG.md`.

**Bayan** (`ecosystem-audit-2026-12`)
- `shared/scripts/bidi_lint.py` and its four synced copies: BD107 skips a range straight after a Latin word (UBA rule W7); still reported after Arabic text or punctuation. Tests both ways. (L2)
- `README.md`, `README.ar.md`: SAAEA described as it is now, without counts that go stale. (L3)
- `tools/validate_skills.py`: closes every file it reads. (L6) `CHANGELOG.md`.

## 7. Tests executed and actual results

| Command | Before | After |
|---|---|---|
| SAAEA `make check` | Pass (480 tests; 530 Markdown files; 81 figure claims; 521 pages current) | Pass (486 tests; 531 Markdown files; 81 figure claims; 521 pages current; `rtl` and `companions` pass) |
| Riyada `make check` + `make test` | Pass (58 tests) | Pass (61 tests; `make check` now includes tests, router, bundles; 12 bundles verified) |
| Bayan `make check` | Pass (74 tests; 4 skills × 20 checks; templates and examples lint clean) | Pass, with no `ResourceWarning` |
| Bayan `bidi_lint` on SAAEA landing, diagnostic, hub, catalogue, tools, library, reader (11 files) | 374 warnings | `--strict`: 0 warnings |
| Bayan `bidi_lint` on SAAEA `pages/` (521 files) | 239 warnings, 10 info | `--strict`: 0 warnings |
| Bayan `bidi_lint --profile deck` on 29 SAAEA decks | 0 warnings, 33 info | Same |
| Bayan `i18n_parity --pages` on SAAEA pairs | diagnostic 0, hub 0, catalogue 0 problems; landing 5 (structural, L7) | Same |
| Cross-repository deep links (all three repos) | 115 checked, 0 broken | 129 checked, 0 broken |
| `check_companion_links.py` | Did not exist | 104 links, 0 problems; a deleted Riyada file is reported at both referring lines |
| Riyada `route.py` on the Arabic objective from the companion review | Right skill, English outcome and decisions | Right skill, Arabic throughout |
| Secret scan (keys, tokens, private keys) across all three | Only deliberate fixtures in SAAEA's redaction tests | Same |

**Not executed:**
- `skills-ref validate` (the Agent Skills reference validator): installing the package was refused in this environment. Bayan's CI runs it on every pull request; Riyada's does not (L8).
- External link checking (`tools/check_external_links.py`, `links.yml`): this environment's network allowlist blocks arbitrary sites. The scheduled workflow covers it.
- Python 3.9: only 3.13 was available. The changed code uses no syntax newer than 3.8; the CI matrices run 3.9.
- Visual rendering in a browser: the direction fixes follow Bayan's rules and the Unicode bidi algorithm, and the linter confirms them, but no page was screenshotted.
- GitHub Actions runs of the new `companions` job: it will run on the pull request.

## 8. Ecosystem acceptance: the founder journey

| Stage | Path tested | Result |
|---|---|---|
| 1. Discover and learn (SAAEA) | Landing → readiness diagnostic → resource hub → venture journey | Works in both languages; Arabic direction now clean |
| 2. Build and execute (Riyada) | Journey stage 2 → Riyada workflow 04, `founder-context`, `eval_runner.py`; lab R6 | Hand-off added at weeks 5 to 8; links resolve |
| 3. Deliver professionally (Bayan) | Journey stage 3 and Riyada go-to-market/fundraising → `arabic-rtl-web`, `arabic-html-slides`, `arabic-ux-writing` | Hand-off added in both repositories; links resolve |
| Arabic use case | `route.py "أريد اختبار وكيل خدمة العملاء قبل تشغيله في متجري"` | `agent-evaluation`, Arabic output, Arabic templates |
| English use case | `route.py "Is our support agent ready to release?"` | `agent-evaluation`, unchanged output |

Remaining friction: a founder who downloads Riyada from the releases page gets 1.0.1, without the 1.1 tools the Academy's exercises use (H3).

## 9. Security and reliability

- No credentials, tokens or private keys in any of the three repositories; the matches are SAAEA's own redaction-test fixtures.
- CI permissions are `contents: read` everywhere; only Riyada's release workflow writes, and only on a tag that matches `plugin.json`.
- The new CI job reads two public repositories by name; it adds no secret and no write permission.
- Generated outputs are all `--check`ed in CI, so a hand edit to a generated page fails the build.
- **Reliability:** the `companions` job pins Bayan to the 1.0.2 commit (`5ed67ca`), so a later Bayan change cannot fail SAAEA's CI until the pin is moved on purpose. Riyada follows `main`, because the integration rule is to link to `main`, and a rename there should fail SAAEA's link check.

## 10. Integration and documentation improvements

Hand-offs where the founder needs them (Riyada skills and workflows, SAAEA journey); one linter enforced on the Academy instead of being recommended; one link checker across the boundary; Bayan's description of the Academy corrected and made count-free; the companion page re-reviewed with dated checks; contributor guide explains the two new targets.

## 11. Outstanding risks and limitations

- **H3 is open.** The owner authorised publishing Riyada v1.1.0 (on `f31c1ce`, the commit the changelog describes) and Bayan v1.0.2 (on `5ed67ca`), but this environment refuses both tag pushes and the releases API. Until the tags exist, Riyada's release page and README disagree with its contents.
- None of the three repositories has been used by real founders; their own readiness notes say so, and this audit does not change that.
- Arabic was checked by linters and by reading the changed text; no independent Arabic editor has reviewed it.

## 12. Recommended next steps

1. **Publish Riyada v1.1.0** on `f31c1ce`: pushing the tag runs `release.yml`, which builds the bundles and notes.
2. **Publish Bayan v1.0.2** on `5ed67ca` (changelog section ready).
3. Release Riyada 1.1.1 for what is now under *Unreleased*: the Academy alignment, the Bayan hand-offs and the Arabic router.
4. Add the `skills-ref` reference validator to Riyada's CI, as in Bayan's (L8).
5. Align GitHub Actions versions across the three repositories (L9).
6. Ask an Arabic editor to review the new Arabic text in Riyada's registry and workflows.

## Remediation log

| Issue | Repository | Severity | Resolution | Verification |
|---|---|---|---|---|
| H1 Hub dates and names without direction | SAAEA | High | `build_hub.py` isolates dates, adds `dir` | **Fixed and verified:** lint 0 warnings; `HubDirection` test |
| H2 No Arabic check on SAAEA output | SAAEA | High | `make rtl` in `make check` and CI | **Fixed and verified locally:** strict pass on 534 files + 29 decks; CI run pending on the PR |
| H3 Riyada 1.1.0 untagged | Riyada | High | Authorised by the owner; the tag and release could not be created from this environment | **Blocked by permissions** |
| M1 English in Arabic router output | Riyada | Medium | Arabic registry fields, router, validator rule | **Fixed and verified:** router test; manual run |
| M2 No hand-off to Bayan | Riyada | Medium | Skills and workflows 2 and 3, en and ar | **Fixed and verified:** 2 tests; `validate.py` pairs pass |
| M3 Signed numbers and URLs reorder | SAAEA | Medium | `bidi_fixes()` in the page builder | **Fixed and verified:** tests; lint 0 warnings |
| M4 Video `lang` mismatch | SAAEA | Medium | Attribute removed in `site_bodies.py` | **Fixed and verified:** lint; regenerated page diff |
| M5 Journey lacks hand-offs | SAAEA | Medium | Journey stages 2 and 3, Arabic and English | **Fixed and verified:** `check_repo.py`, `check_companion_links.py` |
| M6 Table alignment lost | SAAEA | Medium | Logical `data-align` + CSS | **Fixed and verified:** test; no `align=` left in `pages/` |
| L1 Riyada `python` and incomplete `make check` | Riyada | Low | `PY ?= python3`; full `make check` | **Fixed and verified:** `make check` pass |
| L2 BD107 false positive | Bayan | Low | Skip ranges after a Latin word | **Fixed and verified:** tests both ways |
| L3 Stale SAAEA description | Bayan | Low | README en and ar | **Fixed, not fully verified:** wording not reviewed by an Arabic editor |
| L4 Stale companion page | SAAEA | Low | Page updated | **Fixed and verified:** `check_repo.py`, `check_twins.py` |
| L5 Switchers lack `dir` | SAAEA | Low | Three generators | **Fixed and verified:** lint |
| L6 `ResourceWarning` | Bayan | Low | `_read()` helper | **Fixed and verified:** `-W error::ResourceWarning` |
| L7 Landing page structure differs by language | SAAEA | Low | None: by design | **Identified, not fixed** |
| L8 No reference validator in Riyada CI | Riyada | Low | None: could not run it here | **Identified, not fixed** |
| L9 Actions versions differ | All | Low | None | **Identified, not fixed** |
| L10 Bayan `v1.0.0` tag missing | Bayan | Low | None: historical, documented | **Identified, not fixed** |
