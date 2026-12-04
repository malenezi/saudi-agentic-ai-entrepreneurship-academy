# سجل الترحيل · Migration record

**Status:** 3 December 2026 · Repositioning from "academy" to "open reference" · Base: `main` at `d4bc5c8` · **No file was moved, renamed or deleted; every old address still works**

<div dir="rtl">

**الخلاصة:** اختير ترحيل غير هادم. بقيت كل الملفات في مواضعها، وأُضيفت طبقة اكتشاف فوقها: صفحة رئيسية جديدة، ودليل موارد قابل للتصفية، وأدلة أسئلة، وقاعدة معرفة بحسب الموضوع. فلا حاجة إلى تحويل عناوين، ولا ينكسر رابط نُشر منذ الإعلان.

</div>

## Why nothing moved

| Option | Cost | Decision |
|---|---|---|
| Rename the numbered folders to pillar names | Breaks every `read.html?p=` link shared since 20 November, 500 relative links, tests that read fixed paths, slide decks and the workbook. GitHub Pages has no server redirects | Rejected |
| Move content and leave stub pages behind | Two copies of every path to maintain; history split across renames | Rejected |
| **Keep files in place; add a catalog and navigation layer** | New pages only; old paths remain canonical | **Adopted** |

The numbered folders already correspond closely to the pillars (02 framework, 04 toolkit, 05 lab, 06 cases, 09 methods). The problem was presentation and navigation, not file location.

## Public addresses

| Address | Before | After |
|---|---|---|
| `/` (`index.html`) | Academy landing page, led by the 12-week journey and a "0 paying customers" counter | Reference landing page, led by what a visitor can do today. Same URL |
| `/index.en.html` | English landing page | Rewritten in parallel. Same URL |
| `/read.html?p=<path>` | Markdown reader | Top navigation adds the guides, the directory and the library. Later the same day: forwards to the static page (`&live=1` renders as before) |
| `/pages/<path>.html` | | **New (3 December, second change):** a static page for every Markdown file |
| `/library.html` | Methodology library | Unchanged |
| `/workbook/index.html` | Project workbook | Unchanged |
| `/03-courses/*/slides/*.html` | 29 decks | Unchanged; still listed on both landing pages |
| `/assets/videos/*` | 4 videos | Unchanged; still on both landing pages |
| `/explore.html`, `/explore.en.html` | | **New:** resource directory |
| `/read.html?p=guides/README.md` | | **New:** question guides |
| `/read.html?p=knowledge/README.md` | | **New:** knowledge base by topic |
| `/read.html?p=ecosystem/README.md` | | **New:** identity, mission, vision, pillars |
| `/catalog/catalog.json` | | **New:** machine-readable catalog |
| `/sitemap.xml` | | **New:** for search engines |

Redirects: none needed, because no address changed.

## What changed

| File | Change | Content removed |
|---|---|---|
| `tools/build_site.py`, `index.html`, `index.en.html` | Landing pages rebuilt around intent; every former section kept (courses, videos, decks, readiness, companion repositories, contribution) but reordered; journey moved from hero to the learning section as optional | The hero's four journey counters. The "0 paying customers" figure moved to the evidence section, where it sits with the other unmeasured indicators |
| `README.md`, `README.en.md` | New opening paragraph and entry table; the journey paragraph reframed as optional; all lists, commands and links kept | None |
| `START-HERE.md` | "Main path is the journey" replaced by "start from your question"; journey kept as one route | None |
| `ROADMAP.md` | Freeze note admits navigation pages; four horizons linked | None |
| `read.html` | Top navigation entries added | None |
| `tools/check_repo.py` | Query strings in links (`explore.html?aud=sme`) are checked as the file they point to | None |
| `tests/test_courses.py` | Landing-page link test strips query strings before checking the file exists | None |
| `CHANGELOG.md` | Unreleased entry | None |

## What was added

`ecosystem/` (identity, architecture, this record, governance, impact model, discoverability, horizons), `guides/` (11 pages), `knowledge/README.md` (generated), `catalog/catalog.json` (generated), `explore.html` and `explore.en.html` (generated), `sitemap.xml` (generated), `tools/build_catalog.py`, `tools/catalog_data.py`, `tests/test_catalog.py`.

None of it is curriculum: no lesson, deck, quiz, card, case or framework page was written. The guides route to existing pages and say what is untested.

## Duplication and broken connections found in the audit

| Finding | Action |
|---|---|
| 13 framework pages exist as `*.md` and a longer Arabic `*.ar.md` | Kept both. The Arabic directory opens the `.ar.md`; reconciling the two versions is a Horizon 2 task, not done here |
| The founder agents live in `02-…/founder-agents/`, the runner in `05-agentic-ai-lab/founder-agents/` | Kept. The catalog lists the agents under the toolkit and the runner with the lab |
| The reader's top bar had no route to the library, the journey or the opportunity exchange | Added the guides, the directory and the library |
| `START-HERE.md` and both landing pages told every visitor that the journey is "the main path" | Reframed: the journey is one route, chosen by those who want a guided path |
| The landing page counted the journey (12 weeks, 4 stages, 3 gates, 0 customers) in its hero | Replaced with what is available today; the zeros stay visible in the evidence section |
| Framework pages were reachable only through the framework README | Every domain, guide, register and compliance tool is now in the catalog and filterable |
| Pages are rendered in the browser from Markdown, so search engines see little text | Recorded in [discoverability](discoverability.md) as the main Horizon 2 task |

## Preservation checklist

Run before merging any later restructuring. All items passed on 3 December 2026.

- [x] `git diff --diff-filter=D` against the base lists no deleted file
- [x] `git diff --diff-filter=R` lists no renamed file
- [x] 28 lessons, 29 decks, 28 quizzes, 9 labs, 17 exercises, 14 templates, 4 calculators, 12 agents, 5 workflows, 15 cases, 22 company paths, 12 domains, 86 cards present (`tests/test_catalog.py`)
- [x] Every deck still linked from both landing pages (`tests/test_courses.py`)
- [x] Every relative link and anchor resolves (`tools/check_repo.py`)
- [x] Every former landing-page section still present: courses, videos, decks, readiness, contribution, companion repositories
- [x] Disclosures kept: independence, not legal advice, untested with cohorts, not reviewed by lawyer or tax adviser
- [x] Licences, `CITATION.cff`, `SECURITY.md`, `THIRD-PARTY.md` unchanged
- [x] All 362 earlier tests still pass; the opportunity validator passes
- [x] Git history preserved: one branch, ordinary commits, no force push

**Note, 4 December 2026 (v0.16):** the four horizons named above became five. `ROADMAP.md` and `ecosystem/roadmap.md` were rebuilt in place; the v0.15 text of Horizons 3 and 4 is kept in both as a record. No file was deleted or moved.
