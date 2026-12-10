# تقرير تحويل تجربة المؤسس · Founder experience transformation report

**Date:** 10 December 2026 · **Base:** `main` at `c2702a6` (after #130) · **Brief:** the owner's master prompt "SAAEA Founder Accessibility & Experience Transformation" · **Version, freeze and cohort status:** unchanged

<div dir="rtl">

**الخلاصة.** وجدنا المرجع غنياً بالمحتوى ومشتتاً في مداخله: سبعة أنظمة متوازية لـ«من أين أبدأ»، وست قوائم تنقل مختلفة، ومكتبة لا تضم موارد المركز الخارجية ولا أدوات رحلة المشروع. فبنينا طبقة واحدة فوق ما هو موجود: صفحة «ابدأ من هنا» بست رحلات، و«إنجازات عملية سريعة»، و«الحالات بحسب المشكلة»، ومكتبة موارد موحّدة من 427 مورداً، وشريط تنقل واحداً في كل صفحة. لم يتغير أي محتوى أكاديمي، ولم يُنقل ملف أو يُحذف، ولم يُضف أي تتبع. ولم يُقَس بعد أي تحسن في سرعة الوصول إلى القيمة؛ أول قياس جلسات موجَّهة مع مؤسسين.

</div>

## 1. Phase 0 audit (before any change)

**Architecture.** A static GitHub Pages site generated from the repository by standard-library Python builders (one per surface: landing pages, catalog and library, hub, diagnostic, venture toolkit, method library, 540 static pages from Markdown through a small Node renderer). CI checks that every generated page is current, runs 532 tests, the Markdown link and anchor checker, Bayan's RTL linter and the companion-link check. No backend, no accounts, no tracking.

**Resource inventory at the start.**

| Asset | Count | Discoverable from the library? |
|---|---|---|
| Catalog entries (lessons, guides, templates, calculators, agents, workflows, labs, exercises, cases, cards, pathways) | 294 | yes |
| Hub external records (`hub/resources.json`) | 121 | **no**, only on `hub.html` |
| Venture toolkit browser tools (`venture/*.html`) | 12 | **no**, only from the venture index |
| Question guides with a one-hour «ابدأ اليوم» section | 10 | yes |
| Operating cases with evidence grades / Saudi startup case studies / scenarios | 15 / 12 / 6 | partly (the 12 startups are sections of one page) |

**Gaps found.**

1. **Fragmented entry.** The homepage hero offered eight buttons of equal weight; below it sat at least seven parallel "where to start" systems (diagnostic, "today" cards, ten questions, roles, hub journeys, six venture stages, the 12-week journey). `START-HERE.md` is an about-and-FAQ page, not a gateway.
2. **Six navigation lists.** Static pages showed fourteen links, the hub eight, the diagnostic seven, the library four, venture pages thirteen (six in English); the landing pages had no site navigation at all, only in-page anchors. On phones the static-page bar wrapped to four lines.
3. **A library that was not unified.** The 121 hub records and twelve venture tools were absent; search read titles and descriptions only; there was no language filter; 64 entries had no description, eighteen of them exercises that state their purpose and time in their own header.
4. **A stale figure.** The library's hub entry said 72 external resources; the hub has 121.
5. **Cases organized by country and type,** not by the business problem a founder recognizes.
6. **Practical experiences existed only as homepage cards** pointing to guides, with no page setting out steps, tools and outputs.
7. **Broken links:** none. The link and anchor checker passed on all Markdown files; external links are checked weekly by the existing workflow and were not re-run here.

## 2. Material deviations from the brief, and why

| Brief | Done instead | Reason |
|---|---|---|
| A new "Founder Resource Hub" for discovery | The existing library (`explore.html`) became the unified library, named **Resource library** | `hub.html` is already named "Founder Resource Hub" (external records); two things with one name would confuse. The hub's records now appear inside the library |
| Nav items "Business Domains" and "AI Agents" | **Saudi market** (the framework) and no separate agents page | The domains are the Saudi framework; agents are types in the library and steps in the journeys. Nine items fit one line |
| Metadata: difficulty, business domain per resource | Not filled | No resource states either; assigning them would be invention (brief section 4: "do not fabricate metadata") |
| An intelligent companion | A word-matching finder plus a documented architecture; AI deferred | No grounded semantic option exists without a new dependency or a server; that is the owner's decision (section 6) |
| Analytics | A measurement framework, no tracking | No privacy-conscious counter is in place; adding one is the owner's decision |

## 3. What was already available, improved, new, deferred

| Status | Item |
|---|---|
| **Already available** | The Academy (courses, journey, gates, labs); ten question guides with one-hour starts; the diagnostic; the hub; the venture toolkit and calculators; evidence grades on cases; a static page with canonical and Open Graph tags for every Markdown file; the sitemap; title search on static pages |
| **Improved** | The library: 294 → 427 entries (hub records and venture tools added), search over problem, output and provider, a language filter, "solves / how to use / you get / time" lines, exercise times and purposes, the hub count computed. The landing pages: a site navigation bar and a hero that leads with Start here (eight buttons → five). Every page's navigation: one list, one order. `START-HERE.md`: a pointer to the new gateway. Mobile: the bar scrolls in one line |
| **Newly implemented** | `start.html` with six journeys and the finder; `quick-wins.html` with six experiences; `cases.html` with nine business problems and evidence labels (all in Arabic and English); `tools/site_nav.py`, `tools/founder_data.py`, `tools/build_founder.py`, `assets/site/founder.css`, `assets/site/finder.js`; `make founder` and a CI step; `tests/test_founder.py` (17 tests); two architecture documents and this report |
| **Deferred** | Semantic retrieval and any language model (see [the companion architecture](../ecosystem/founder-companion.md)); English versions of `tools.html` and the venture tool pages (Arabic only today, labelled as such in the library); difficulty and per-resource domain tags; moderated sessions to measure time to first value |
| **Requires a decision** | Section 6 |

## 4. Definition of done, item by item

| # | Criterion | State |
|---|---|---|
| 1 | A first-time visitor understands the academy immediately | The hero states what it is, for whom, and leads with Start here. **Not yet tested with visitors** |
| 2 | A founder finds a starting point without knowing the curriculum | Six intentions on Start here, each ending in a next step; plus the finder |
| 3 | All resource categories discoverable through one interface | Yes: the library holds every catalog type, the hub records and the venture tools |
| 4 | Search and meaningful filters | Search over titles, descriptions, problems, outputs and providers; filters by objective, role, pillar, type, stage, evidence, check date and language |
| 5 | Resources independently accessible and shareable | Every resource has its own address; every journey, experience and problem has an anchor; filtered library views are in the address |
| 6 | Practical activities with objectives and outputs | Six quick wins, each with an objective, ordered steps, resources and an output |
| 7 | Cases discoverable by business problem | Nine problems, every entry labelled |
| 8 | The academic experience fully functional | Unchanged; all course, journey and gate tests pass |
| 9 | Works well in Arabic and on mobile | Arabic-first pages; RTL linter clean; no overflow at 390 px. **Not yet tested with users** |
| 10 | All links, interactions and navigation work | Link, anchor and navigation tests pass; the finder exercised in a browser |
| 11 | No major functionality broken | Full suite passes |
| 12 | Maintainable documentation | [`ecosystem/founder-experience.md`](../ecosystem/founder-experience.md), [`ecosystem/founder-companion.md`](../ecosystem/founder-companion.md) |

## 5. Test and validation report

| Check | Result |
|---|---|
| Unit and integration tests (`python3 -m unittest discover -s tests`) | **549 passed** (532 before, 17 new in `tests/test_founder.py`) |
| Generated pages current (`make` targets: links, opportunities, evidence, twins, figures, diagnostic, hub, venture, founder, pages; `build_site`, `build_catalog`, `build_library` with `--check`) | all current |
| Markdown links, anchors and tables (`tools/check_repo.py`) | 0 problems |
| Figures quoted in the READMEs (`tools/check_figures.py`) | 81 claims, all match (the library count updated to 427) |
| Retired Arabic terminology (`tests/test_terminology.py`) | 0 occurrences; «المخرج الرئيس» and «تجربة تشغيلية مدفوعة» used in the new pages |
| Arabic direction (Bayan `bidi_lint --strict`) on landing, founder, library, hub, diagnostic, tools, venture and all static pages | 577 files, 0 errors, 0 warnings |
| Links into Riyada and Bayan (`tools/check_companion_links.py`) | 104 links, 0 problems |
| Browser (Chromium, Playwright) at 1280 px and 390 px on 17 pages including both languages of every founder page | no console error, no horizontal overflow |
| Finder, exercised with the brief's logistics example (English) and an online-store example (Arabic) | returns catalog resources only, each with the words that matched, and a journey hint |
| Keyboard | skip link on every new page; all controls are links, buttons or form fields with labels; visible focus outline |

## 6. Decisions for the owner

1. **Page counts.** Whether to add a cookie-less, self-hosted counter (for example GoatCounter or Plausible Community Edition) to measure visits to Start here and onward. It adds a third-party request to every page. Until then, measurement is moderated sessions only.
2. **The companion.** Whether to accept a browser model download (embeddings) or a server with a hosted model. The recommended next step needs neither: better lexical search with an Arabic stemmer and a glossary-based synonym list.
3. **Domain tagging.** Whether a reviewer should tag each lesson, template and tool with one of the twelve Saudi framework domains, which would allow a "business domain" filter.
4. **English tools.** Whether `tools.html` and the twelve venture tool pages should get English versions.

## 7. Prioritized future improvements

1. Five moderated sessions with founders, one task each, timed; results in the impact ledger.
2. BM25 search with an Arabic light stemmer for the library and the finder (no dependency).
3. English versions of the browser tools.
4. Descriptions for the 46 entries still without an Arabic one (Saudi guides, question guides and pathways), written from each page's own opening.
5. Domain tags after decision 3.

## 8. Follow-up the same day: the owner's decisions and the four items

After #131 was merged (10 December 2026) the owner approved the recommended search and left the other three decisions to Claude. All four items were then built:

| Item | Decision | Done |
|---|---|---|
| Search | Approved by the owner: lexical search, no dependency | `assets/site/search-core.js`: BM25 over title, problem and description; a light Arabic stemmer; 239 Arabic/English synonym pairs from the course glossaries and everyday words. Used by the library (inlined) and the Start here finder. `tests/test_search.py` runs seven founder queries against the real catalog in Node |
| Domain tags | Decided by Claude: by rule, not by hand | A resource gets a Saudi market domain only if it sits in that domain's folder or links to a file in one. 86 resources tagged; the library filters by domain. Tested in `tests/test_founder.py` |
| Visit counter | Decided by Claude: none for now | [`impact/founder-sessions.md`](../impact/founder-sessions.md): a protocol for five moderated sessions, five timed tasks, consent, a record template and how results reach the impact ledger. No session held yet |
| English tools | Decided by Claude: yes | `tools.en.html` and twelve `venture/<tool>.en.html` pages; `tools.js` and `venture.js` switch on the page language; English text in `tools/venture_en.py`. The English pages do not save to the venture workspace, which stays in Arabic. `tests/test_english_tools.py` |

This supersedes the "deferred" and "requires a decision" rows above for these four items. Still deferred: semantic retrieval or a language model, difficulty tags, the English venture workspace, and the sessions themselves.

<div dir="rtl">

## بالعربية باختصار

- **كان متاحاً:** الأكاديمية كاملة، وأدلة الأسئلة العشرة، والتشخيص، والمركز، ورحلة المشروع، ووسوم الدليل على الحالات، وصفحة ثابتة لكل ملف.
- **حُسّن:** مكتبة الموارد صارت موحّدة (427 مورداً)، وبحثها يشمل المشكلة والمخرج والجهة، ولها مرشح للغة. والرئيسية تبدأ بـ«ابدأ من هنا». وشريط التنقل واحد في كل الصفحات.
- **جديد:** «ابدأ من هنا» بست رحلات ومطابِق للكلمات، و«إنجازات عملية سريعة» بست تجارب، و«الحالات بحسب المشكلة» بتسع مشكلات، بالعربية والإنجليزية.
- **مؤجل:** المرشد بالذكاء الاصطناعي، والنسخ الإنجليزية لأدوات المتصفح، ووسوم الصعوبة والمجال، وجلسات القياس.
- **ينتظر قرارك:** عدّاد زيارات بلا ملفات تعريف، وخيار المرشد، ومراجع لوسوم المجالات، والنسخ الإنجليزية للأدوات.

</div>
