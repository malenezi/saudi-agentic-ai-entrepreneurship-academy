# معمارية المحتوى · Content architecture

**Status:** Written 3 December 2026, against `main` at `d4bc5c8` (after #86) · Complete inventory of tracked files · No file moved, renamed or deleted

<div dir="rtl">

كل أصل في المستودع، وموضعه من المحاور الثمانية. **لم يُنقل شيء:** المحور طبقة تنظيم فوق المجلدات القائمة، تُبنى في [دليل الموارد](../explore.html) و[أدلة الأسئلة](../guides/README.md)، لا مجلداً جديداً يُنقل إليه المحتوى. السبب في [سجل الترحيل](migration.md).

</div>

## Inventory at the start (3 December 2026)

826 tracked files: 489 Markdown, 106 JSON, 90 Python, 66 HTML (29 slide decks and their 29 sources), 19 JavaScript, 15 SVG, 12 CSV, 5 JSONL, 5 JPG, 4 MP4 and configuration. 362 automated tests passed; the link, anchor and table checker passed on 482 Markdown files.

| Folder | Files | What it holds |
|---|---|---|
| `03-courses/` | 249 | 4 courses, 28 lessons, 29 decks (one per lesson and the planning guide), 28 quizzes, 9 labs (8 Course 2 labs and the n8n lab), the reference order agent, practice interviews, sector briefs, trainer and learner guides, validation and pilot protocols |
| `05-agentic-ai-lab/` | 160 | 5 agent templates with n8n workflows, shadow mode, audit logs, real-model runs, the online-store recipe, 17 exercises, the evaluation template, the invented store dataset, the founder agents runner, skills |
| `09-methodology-library/` | 109 | 86 cards, card template, diagrams, templates, `library.json` |
| `06-case-studies/` | 91 | 8 Saudi and 7 global operating cases, 22 company paths, illustrative scenarios, the reference venture (code, data, evaluation, business, pilot, capstone) |
| `02-saudi-market-knowledge-framework/` | 78 | 12 domains, regulatory register, official directory, funding directory (JSON and page), 5 compliance tools, compliance checklist, 12 founder agents with recorded runs |
| `tools/` | 28 | Site, library, slide, diagram and workflow builders; checkers; run harnesses |
| root | 23 | README (Arabic, English), START-HERE, ROADMAP, CHANGELOG, RELEASE-READINESS, SOURCES, licences, CITATION.cff, SECURITY, CONTRIBUTING, landing pages, reader, library page, site index |
| `04-entrepreneur-toolkit/` | 20 | 15 templates, 4 calculators |
| `tests/` | 18 | 362 tests |
| `assets/` | 13 | Banner, 4 videos with posters and transcripts, vendored `marked` |
| `.github/` | 12 | CI, weekly link check, issue forms, PR template, Dependabot |
| `journey/` | 7 | The 12-week journey, 4 stages, 3 gates, session plan |
| `01-academy/` | 7 | Vision, learning framework, pathways, competency framework, 15-week instructor kit |
| `opportunities/`, `challenge/`, `impact/` | 8 | Opportunity Exchange (empty registry, validator), Venture Challenge (not open), impact ledger (zeros) |
| `07-resources/`, `08-community/`, `workbook/` | 4 | Companion repositories, community page, project workbook |

## Asset to pillar map

| # | Asset (from the brief's preservation list) | Location, unchanged | Pillar | Catalogued as |
|---|---|---|---|---|
| 1 | Four courses | `03-courses/0*/syllabus.md` | 7 Academy | course |
| 2 | 28 lessons | `03-courses/0*/lessons/` | 1 Knowledge base (by topic), 7 Academy (in sequence) | lesson |
| 3 | 76 instructional hours | Course syllabi (16/24/20/16) | 7 | |
| 4 | Presentations and quizzes | `03-courses/*/slides/`, `*/quizzes/` | 7 | listed on the landing pages |
| 5 | Low-code and developer tracks | Syllabi, `labs/lab-n8n-low-code.md` | 4, 7 | |
| 6 | 12 Saudi domains | `02-saudi-market-knowledge-framework/01-` to `12-` | 2 Saudi framework | domain, Saudi guide |
| 7 | Regulatory and source registers | `regulatory-register.md`, `official-directory.md`, `SOURCES.md` | 2 | register |
| 8 | 14 business templates | `04-entrepreneur-toolkit/01-` to `14-` | 3 Toolkit | template |
| 9 | 4 calculators | `04-entrepreneur-toolkit/*.py` | 3 | calculator |
| 10 | 12 founder agents | `02-saudi-market-knowledge-framework/founder-agents/` | 3 (and 2) | agent |
| 11 | 5 agent workflow templates | `05-agentic-ai-lab/agent-templates/` | 4 Lab | runnable agent template |
| 12 | 8 practical labs | `03-courses/02-build/labs/lab-2-*.md` | 4 | lab |
| 13 | 17 exercises | `05-agentic-ai-lab/exercises/` | 4 | exercise |
| 14 | 15 case studies | `06-case-studies/saudi/`, `global/` | 5 Cases | case |
| 15 | Company references | `06-case-studies/ventures/` | 5 | company reference |
| 16 | Methodology library | `09-methodology-library/`, `library.html` | 6 Methods | method card |
| 17 | Reference venture | `06-case-studies/reference-ventures/saudi-sme-order-operations/` | 4 (and 5) | reference venture |
| 18 | Learning pathways | `01-academy/learning-pathways.md` | 7 | pathway |
| 19 | Instructor package | `01-academy/instructor-kit/`, `03-courses/TRAINER-GUIDE.md` | 7 | pathway |
| 20 | Assessment framework | `03-courses/assessment-standard.md`, rubrics | 7 | pathway |
| 21 | Opportunity platform | `opportunities/` | 8 Community | programme |
| 22 | Entrepreneurship challenge | `challenge/` | 8 | programme |
| 23 | Impact register | `impact/` | 8 | programme |
| 24 | Community contribution framework | `CONTRIBUTING.md`, `08-community/`, `.github/ISSUE_TEMPLATE/` | 8 | programme |
| 25 | Riyada and Bayan integrations | `07-resources/companion-repositories.md`, exercises R and B | 4, ecosystem | |
| 26 | Sources and citations | `SOURCES.md` | 2 | |
| 27 | Readiness and quality reports | `RELEASE-READINESS.md`, `03-courses/QA-REPORT.md` | governance | |
| 28 | Licensing and security | `LICENSE`, `LICENSE-CONTENT.md`, `THIRD-PARTY.md`, `CITATION.cff`, `SECURITY.md` | governance | |
| 29 | Video assets and scripts | `assets/videos/`, `tools/video_series/` | landing page | |
| 30 | Tests and build tools | `tests/`, `tools/`, `.github/workflows/` | governance | |

Also preserved and catalogued, though not on the brief's list: the 12-week journey and gates (`journey/`), the founder planning guide, practice interviews and sector briefs, the compliance toolkit, the evaluation template, the Arabic model guide, the invented store dataset, shadow mode, the online-store recipe, the founder agents runner, the project workbook, the validation and pilot-zero protocols, and the not-adopted records.

## How a visitor reaches an asset now

Four routes into the same files, none of which moves them:

1. **By question:** [`guides/`](../guides/README.md), ten guides that route to existing pages.
2. **By role or filter:** [`explore.html`](../explore.html), generated from [`catalog/catalog.json`](../catalog/catalog.json), filters by question, role, pillar, type, stage and evidence level. Every audience entry point is a filter on this one page (`explore.html?aud=sme`), so the ten audiences do not become ten sites.
3. **By topic:** [`knowledge/`](../knowledge/README.md), the 28 lessons regrouped under nine topics.
4. **By sequence:** the courses and the journey, unchanged.

The reader's search box (`read.html`) still searches the titles and headings of every Markdown page.

## Catalog rules

- `tools/build_catalog.py` finds resources on disk by rule, so a new template, lesson, case or card appears without editing the builder. Descriptions of tools and the vocabulary (pillars, audiences, questions, stages, evidence levels, topics) live in `tools/catalog_data.py`.
- `tests/test_catalog.py` fails if a counted asset goes missing (28 lessons, 15 templates, 4 calculators, 12 agents, 5 workflows, 8 labs, 17 exercises, 15 cases, 12 domains, every library card), if an item claims an evidence level nothing has reached, or if the generated pages are stale.
- Where a framework page has a fuller Arabic twin (`*.ar.md`), the Arabic directory opens the twin and the English directory opens the main page.
