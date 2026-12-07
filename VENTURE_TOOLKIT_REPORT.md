# Venture Toolkit: audit, design and implementation report

7 December 2026 · Status: technically tested, not tried with users, no specialist review

<div dir="rtl">

**ملخص بالعربية.** طوّرنا حقيبة المؤسس إلى «رحلة المشروع»: اثنتا عشرة أداة جديدة في المتصفح مرتّبة في ست مراحل (اكتشف، صمّم، ابنِ، أطلق، شغّل، توسّع)، مع الحاسبات الخمس القديمة في مواضعها دون إعادة بناء، و«ملف مشروع» اختياري في المتصفح يُصدَّر Markdown أو PDF. أداة الامتثال لا تعرض إلا وثائق السجل التنظيمي بمصادرها وتواريخ التحقق منها. لم نبنِ ثلاث أدوات مقترحة لأن في الأكاديمية ما يغطيها، والأسباب أدناه. كل الحسابات مختبرة آلياً، ولم يستخدم الأدوات مؤسس حقيقي بعد.

</div>

## 1. Audit of the existing ecosystem

| Area | What exists | Bearing on this work |
|---|---|---|
| Browser tools (`tools.html`) | Five tools: opportunity assessment, cost per resolved task, the customer's return, first-customers funnel, dilution. Arithmetic in `tools-core.js`, line-for-line ports of four Python scripts, with parity tests | Kept untouched, tests included. Placed in the journey instead of rebuilt |
| Toolkit templates (`04-entrepreneur-toolkit/`) | Fifteen bilingual templates | Discovery (3), opportunity (2), MVP blueprint (7), pilot terms (14) define the logic several new tools compute |
| Readiness diagnostic (SSRD) | Thirty questions, six dimensions, 30-day plan | Answers "where am I"; the journey answers "what do I do next". Investor readiness left to it |
| Regulatory register and `SOURCES.md` | Verified-only rows; each claim has a numbered source | The only allowed input for the compliance screen |
| Compliance toolkit | Checklist with seven artefacts, PDPL self-assessment, security assessment, risk register, oversight matrix | Artefacts reused as the readiness measure; security tool not duplicated |
| Methodology library | Cards for RICE, TAM/SAM/SOM, pricing models, agent evaluation, shadow mode | Formulas and rules taken from the cards, cited on each tool |
| Course 3 worked example | Invented founder Reem, invented store Miska, worked numbers | Used as the default example across all tools, so figures agree with the course |
| 12-week journey | Four stages: find, build, sell, operate | Kept. The six toolkit stages map onto it |
| Venture evidence record | Evidence kinds and levels per stage | The workspace keeps the basis of each result (assumption, estimate, measured) and links to it |
| Conventions | Arabic-first RTL, `page.css` design, generators with `--check`, Bayan's strict `bidi_lint`, standard-library Python, Node for JS tests | All followed; no dependency added |

### Gaps found

1. No tool for the Discover-stage evidence itself (interview scoring) or for Design (agent vs automation, MVP scope).
2. No tool for agent quality beyond prose guidance; no gate tied to the shadow-mode rule.
3. Nothing for Operate: no forecast, runway or retention arithmetic.
4. Pricing guidance compared models only in prose.
5. Tools did not link to one another; no notion of "next step" across them; nothing kept between visits.
6. The compliance checklist was static; no screen that maps a venture's facts to register rows.

## 2. Architecture

- **One spec, two outputs.** `tools/venture_data.py` holds every tool's fields, documentation and example, the six stages, the deferred tools and the compliance screen. `tools/build_venture.py` writes `venture/*.html`, `venture/compliance.json` and `04-entrepreneur-toolkit/venture-tools/*.md`, with `--check` in `make check` and CI.
- **Pure arithmetic.** `assets/site/venture-core.js` (UMD; runs in the page and in Node) has one function per tool, deterministic, with Arabic and English error messages. Formulas are documented on the page and in the tool's documentation.
- **Forms.** `assets/site/venture.js` reads the generated form, calls the core, draws the result and says what the workspace may keep. No request, no storage.
- **Workspace.** `assets/site/workspace.js`, the only file that touches storage, off by default. Modes: off, session, device. Exports are built in the browser (Blob download, print view); no network.
- **Compliance data.** Built from the register and `SOURCES.md` at build time: the source's first link, and the date the Academy read it (a dated reading in the notes, else the date its batch was added). A test pins that content dates (for example a consultation end date) are never taken as verification dates.

## 3. Prioritization and what was delivered

| # | Tool | Priority | Stage | Delivered | Notes |
|---|---|---|---|---|---|
| 1 | Customer discovery & problem validation | P0 | Discover | Yes | Thresholds from template 3 (five interviews, three recurring signals); weights are an Academy heuristic |
| 2 | Agent vs automation vs human | P0 | Design | Yes | Shapes match template 2 |
| 3 | MVP scope & RICE | P0 | Design | Yes | Scales from the RICE card |
| 4 | Saudi regulatory & compliance readiness | P0 | Scale | Yes | Register-only; 30 instruments |
| 5 | Agent quality & reliability | P0 | Build | Yes | Never says "production ready"; highest outcome is limited live with a written stop rule |
| 6 | Saudi market sizing | P1 | Discover | Yes | No market figures supplied; unsourced counts labeled assumptions |
| 7 | Pricing & revenue model | P1 | Launch | Yes | Four of the card's five models |
| 8 | Financial forecast | P1 | Operate | Yes | No tax, zakat or collection delay |
| 9 | Paid pilot designer | P1 | Launch | Yes | Summary for discussion, handed to a lawyer with template 14 |
| 10 | Partnership & ecosystem mapping | P2 | Scale | **Deferred** | Qualitative; hub and official directory cover it; a map without verified partners would be invented |
| 11 | Infrastructure & deployment cost | P2 | Build | Yes | Adds fixed costs to the per-task calculator |
| 12 | AI security & risk | P2 | Scale | **Deferred** | Duplicates the agent security assessment, risk register and threat-modeling card |
| 13 | Build vs buy | P2 | Build | Yes | |
| 14 | Investor readiness | P2 | Scale | **Deferred** | Readiness diagnostic, due-diligence pack and dilution cover it |
| 15 | Retention & churn | P2 | Operate | Yes | Fills the empty Operate stage |

## 4. Files

**New:** `venture/` (12 tool pages, `index.html`, `index.en.html`, `workspace.html`, `compliance.json`), `04-entrepreneur-toolkit/venture-tools/` (README and 12 tool documents), `assets/site/venture-core.js`, `venture.js`, `workspace.js`, `venture.css`, `tools/venture_data.py`, `tools/build_venture.py`, `tests/test_venture_tools.py`, this report, and the static pages of the new documents.

**Changed:** `tools.html` (navigation, pointer to the journey), `tools/build_pages.py`, `tools/build_hub.py`, `tools/build_diagnostic.py` (navigation), `tools/site_bodies.py` and `tools/build_site.py` (landing pages, sitemap), regenerated `index*.html`, `diagnostic*.html`, `hub*.html`, `sitemap.xml`, `site-index.json` and `pages/`, `04-entrepreneur-toolkit/README.md`, `README.md`, `README.en.md`, `CHANGELOG.md`, `Makefile`, `.github/workflows/ci.yml`.

## 5. Validation

- `make check`: links, opportunities, evidence records, twins, figures, diagnostic, hub, venture, pages, 526 unit tests (486 before plus 40 new), Bayan `bidi_lint --strict` on every page including `venture/`, companion links. All pass.
- Headless Chrome: all 15 pages load with no script error and compute on their defaults; the workspace flow was exercised end to end (consent prompt, save, fill a linked field in another tool, next-tool recommendation, profile, assumptions, Markdown export).
- Every documented example is recomputed from the page defaults by a test, so the documentation cannot drift from the arithmetic.

## 6. Limitations

- Not tried with real founders. Weights and thresholds marked "Academy heuristic" are planning rules from the author, not standards.
- The compliance screen knows only what the register knows; the register is short on purpose. It is not legal advice and not a certification.
- No market statistics are provided anywhere; founders must source their counts.
- Tool pages are Arabic with English labels; the English journey page and each tool's English documentation section are summaries.
- The five classic calculators cannot save into the workspace; the founder marks them as used on the workspace page.
- Arabic text has not had an independent editor's review.

## 7. Remaining work

1. First real users: two founders through Discover and Design, results recorded under the governance levels.
2. Workspace capture for the five classic calculators (needs a change to `tools.js` and its privacy test).
3. Specialist review of the compliance screen's wording by a licensed Saudi lawyer.
4. Arabic editorial review of the new pages.
5. Reconsider the three deferred tools only if users ask for them and the underlying assets prove insufficient.
