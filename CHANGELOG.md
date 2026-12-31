# Changelog

## Unreleased

## v0.18 (2026-12-31)

Three front doors, and stronger provenance: everything merged since v0.17 (#142 to #148), then one way into the site, a CST source and supplier assurance in the oversight test, the NEED-to-VALUE card and a re-verification rule for the hub.
Nothing in it has been tried with users or a business, and nothing has been reviewed by a specialist.

### Re-verification rule for the Resource Hub (31 December 2026)

- **The rule,** in [`hub/maintenance.md`](hub/maintenance.md), Arabic and English: the thirty records with the highest priority scores are re-verified every quarter, the rest once a year. A record past its window is labelled stale to visitors until the provider's page is opened again.
- **How the thirty are chosen:** the hub's existing score out of 21; ties go to funding and founder-support programs, then to government sources.
- **On the hub pages:** each record shows its age in days and whether it is within its window, due (last 30 days) or stale, and its review cycle in the details. The freshness filter uses the same three states. `build_hub.py --due`, which the weekly workflow prints, follows the same windows.
- **What it replaces:** one window for all records (due after 90 days, stale after 180). This is stricter for the thirty and looser for the other 91. The roadmap's KPI is reworded to match. The funding directory's own 90-day flag is unchanged.
- **No record was re-verified, added or removed** in this change.

### NEED-to-VALUE methodology card (31 December 2026)

- **New card,** the library's 88th: [`need-to-value.md`](09-methodology-library/cards/need-to-value.md), in the standard twelve sections, with a one-page fill-in template of nine decisions and an illustrative example. It closes the gap stated when the article was published on 24 December. Card and [article](01-academy/building-around-real-needs.md) link to each other in both languages.
- **Labelled as what it is:** the framework of the Academy's founder, not a recognized standard, and not tried with learners or businesses.
- **Counts:** 88 cards and 434 resources in the READMEs, the identity and architecture pages and the infographic (SVG, PNG and WebP; only the changed digit differs in the images).
- **Corrected in the library index:** it still said the library is closed at its count until a first cohort has run. That rule ended with the content freeze in v0.15; the index now points to the content policy.

### CST source and supplier assurance in the agent oversight test (31 December 2026)

- **New subsection in part 1 of the [agent oversight test](02-saudi-market-knowledge-framework/compliance-toolkit/agent-oversight-test.md):** «ما يرثه الوكيل من مورّديه» / "What the agent inherits from its suppliers". A fill-in table of five kinds of component (external model, APIs and connectors, software libraries, data sources, hosting platform) and three checks. The six numbered parts and the verdict rule are unchanged.
- **Saudi primary source beside METR:** CST's *Cybersecurity Risks in AI Adoption*, read on its own page on 31 December 2026 (A340 in [`SOURCES.md`](SOURCES.md)).
- **How it is cited:** the paper covers the communications, space and technology sectors, recommends practice rather than setting a mandatory regime, and carries a disclaimer that it does not represent CST's official views or regulatory directions. The page says all three.
- **Evidence level unchanged:** documented, not tried with founders. Not reviewed by a security specialist.

### Three front doors (31 December 2026)

- **One way in, three doors:** «شخّص مشروعك» (the readiness diagnostic), «عندي سؤال» (the ten question guides) and «ابحث عن برنامج أو ممول» (the Founder Resource Hub), Arabic first with English beside it. They lead both landing pages, both READMEs, `START-HERE.md`, `llms.txt`, the site header and the footer, and stand at the top of `start.html`.
- **Demoted, not deleted:** the three pathways, the first 60 minutes, quick wins, cases by problem and the six journeys keep their addresses and are reached from inside the doors: a section on the diagnostic and hub pages, links in `guides/README.md`, two folds on the landing pages. The resource library stays in the header as the place to browse everything.
- **This replaces the arrangement of 15 December 2026,** in which the three pathways led the landing pages. The tests that held that order now hold the three doors.
- **Courses never lead:** the landing grid lists them last, marked optional, and the technical founder's row in `START-HERE.md` starts from the guides.
- **Opportunity Exchange and Venture Challenge** were not in the site header. Their cards are removed from the landing pages; the pages stay, linked from the roadmap, the ecosystem page and the READMEs.
- **Corrected on the way:** the English landing page said the hub holds seventy-two resources; it now takes the count from the hub (121). The English part of `guides/README.md` lists the ten guides as links.
- **No page moved or renamed:** the sitemap holds the same addresses before and after. The new arrangement has not been tried with visitors, and the social preview image still shows the three pathways.

### Product-engineer loop figure in the MVP card (29 December 2026)

- **New section and diagram** in [`09-methodology-library/cards/minimum-viable-product.md`](09-methodology-library/cards/minimum-viable-product.md): "من يملك الحلقة؟" — notice where the pain is and whose it is, choose the smallest thing that helps, build with agents, test against the written pass mark, release to one customer and then widen, measure whether the people served are better off, then return to noticing. The diagram ([`product-engineer-loop.svg`](09-methodology-library/diagrams/product-engineer-loop.svg), generated from `diagrams.json`) marks the build step as the one where build agents work and where a ticket-taking engineer stops; the decisions in the other five steps stay human.
- **Two agents kept apart:** the section says the build agents are not the agent shipped to customers. That agent's actions are governed by the human-oversight matrix and its oversight is tried by the agent oversight test. The narrow release ("one customer, then widen", the card's own rule) is described as a narrow measured release that comes after shadow mode, not as shadow mode: in shadow mode nothing reaches anyone.
- **Corrected in the same card:** the illustrative example said that in shadow mode the employee sends or edits the agent's reply. That is controlled evaluation. It now matches the shadow-mode card and Lesson 3.6: the agent writes and sends nothing, the employee answers as usual, and the two are compared.
- **Idea adapted, wording and drawing the Academy's own:** the owner brought an English sketch of this loop on 29 December 2026; its author and licence are unknown, and a search on 30 December did not find its source. A first draft translated the sketch's captions almost word for word. Because the licence is unknown, the captions, the title and the English summary were rewritten in the card's own terms (the written pass mark, one customer first), and no image or sentence is taken from the sketch. What is kept is the idea and the order of the six steps, and the card's source section says where the idea came from. If the author is identified, the credit goes in `SOURCES.md`.
- **Diagram builder:** a node in a grid diagram may carry a `note`, one short line drawn above its box. Used once here.
- **Grammar:** the library index wrote «15 مخططات»; `tools/build_library.py` now writes «مخططاً» for counts from 11 up and «مخططات» for 3 to 10.
- **Infographic exports:** the PNG and WebP files were re-exported from the two SVG files so the images show 16 diagrams like the text.
- **No new page and no hub record:** the section sits inside an existing card, and the hub remains in maintenance mode. Evidence level unchanged: documented, not tried with founders. No version change and no release.

### Agent oversight test: test the oversight, not only the agent (28 December 2026)

- **New page:** [`02-saudi-market-knowledge-framework/compliance-toolkit/agent-oversight-test.md`](02-saudi-market-knowledge-framework/compliance-toolkit/agent-oversight-test.md), Arabic first with English beside it. A fill-in exercise that complements the human-oversight matrix and the agent security assessment without repeating them: inventory every running agent, try to make the agent expand itself, try level-C and level-D actions four ways, plant known suspicious attempts and count how many reach a human, then drill stop-and-revoke against the clock. Any "no" on self-expansion or blocking stops launch until fixed and retested.
- **Prompted by a publication, at the owner's request.** METR's independent assessment of Anthropic's internal agent control and monitoring systems (22 December 2026) is the occasion, and its limits are stated on the page: it examines opportunity, not intent; it records classifier circumventions with no evidence of malicious purpose; and many of the vulnerabilities had been partly mitigated after testing ended. The page takes METR's test question, not its result. Source A339 in [`SOURCES.md`](SOURCES.md), read 28 December 2026.
- **Evidence level:** documented only. Not tried with learners, founders or a business, and not a security assessment.
- **Linked from** Guide 7, step 5, and item 6.4 of the agent security assessment; the resource library now lists 433 resources. **No hub record:** the hub is in maintenance mode since v0.16 and this page answers no hub gap, so the maintenance rule is not engaged. No version change and no release.

### Open skills and tools directory for founders (27 December 2026)

- **New page:** [`07-resources/founder-skills-directory.md`](07-resources/founder-skills-directory.md), Arabic first with an English part. Three things in one place: 19 installable agent skills and 2 skill directories from six outside repositories (anthropics/skills, obra/superpowers, mattpocock/skills, pbakaus/impeccable, and the ComposioHQ and kodustech lists); a map of twenty founder skills across the catalog's six stages, each pointing first to the Academy's own template, lab skill or method card, then to Riyada, then to an outside tool where one was verified; and seven outside open-source tools with type, licence, what each needs and its last commit.
- **From the owner's list of 27 December 2026**, checked first. Every repository was cloned and read on that date (licence file, skill folders, README); two Saudi validation resources were read from their pages (Salla's search behaviour tool; Monsha'at's feasibility study model, listed in place of a Social Development Bank template that was not found). Nothing was run, and nothing is copied: the page links only.
- **Labelled as they are:** GPT Researcher and OpenBusiness are documented projects with a licence file; CaseKit, preseed-lab, VentureValuator, AI Startup Launchpad and DeepRecon are early personal projects, three of them stating MIT in the README without a licence file. OpenBusiness analyses an existing company, so it is listed for competitor study rather than for shaping one's own idea.
- **Not added:** seven items from the list that arrived without a link and could not be found or confirmed (an Arabic canvas builder, Brand Code, Takteek, Darb, a Lean Canvas repository, Arabic.AI's "Sadu", "AI Skills for Founders"); the page names each with the reason.
- **Sources:** A324 to A338, B79 and C57 in [`SOURCES.md`](SOURCES.md).
- **Linked from** the resources page, the lab's skills page and the resource library, which now lists 432 resources. No hub record (the hub is in maintenance mode), no version change and no release.

### Eight companies from the SVC brief added to the register, with a teardown question each (26 December 2026)

- **Register, 34 to 42 companies:** [`saudi-agentic-ai-landscape.md`](02-saudi-market-knowledge-framework/11-market-intelligence/saudi-agentic-ai-landscape.md) now holds Astra Nova, Ula.me, Elevatus, almatar, Rewaa, OmniOps, Governata and Sahl, each with identity, funding, what the product does, stated human oversight, customers, class and confidence. Classes: Elevatus and Rewaa B, OmniOps C, the other five D. The ninth company in the owner's draft, THINK AI, is Think, in the register since November.
- **From the owner's draft of 26 December 2026**, checked first. Kept: the idea of learning from these companies, turned into a teardown table (one question per company, tied to an existing tool). Corrected: "Sahl" in SVC's brief is under AI governance, which fits the compliance platform getsahl.io, not the real-estate platform the draft described; the match is an inference and is marked as one. Not used: descriptions of agents or learning outcomes that no source supports (C56).
- **Not adopted here:** a separate casebook (the case-study library and its fourteen-point format already exist), five new learning tracks (the roadmap adds no courses), and founders in residence, mentorship, a demo day and partner roles (each needs an agreement with a company; none exists, and none is claimed).
- **Sources:** A316 to A323, B78 and C56 in [`SOURCES.md`](SOURCES.md). The funding guide's section on companies named in the brief is corrected in both languages.
- **Not done here:** no new case study, no version change and no release.

### Saudi AI venture funding: a reading of SVC's December 2026 brief (26 December 2026)

- **New guide in the funding domain, in both languages:** [`saudi-ai-vc-funding.md`](02-saudi-market-knowledge-framework/06-funding-investment/saudi-ai-vc-funding.md) and its [Arabic twin](02-saudi-market-knowledge-framework/06-funding-investment/saudi-ai-vc-funding.ar.md). It restates the figures of SVC's *The Evolution of the AI VC Landscape in Saudi Arabia* (released 21 December 2026, with SDAIA and HUMAIN) with the page each comes from: 237 Saudi AI venture deals worth $785 million from 2020 to 16 September 2026, by year, stage and sub-sector, beside the region and the world.
- **The report is linked, not hosted.** It is SVC's publication and states no licence for redistribution, so the repository carries no copy of the PDFs; the guide links to both language editions on svc.com.sa and quotes nothing from them.
- **Limits stated beside the numbers:** 101 of the 237 rounds carry an assumed value (32% of the total), two years are dominated by one to three rounds, 2026 is a part year, and the market-size figures are third-party forecasts the brief cites. The section for founders is marked as the Academy's reading, not the report's findings, and has not been tried with founders.
- **Sources:** A309 to A315 in [`SOURCES.md`](SOURCES.md), read from the full report in both languages on 26 December 2026. Nine companies the brief names are not in the Academy's register and are listed as unchecked.
- **Linked from** the funding domain index and guide, the market-intelligence index (verified numbers) and the landscape page, in both languages; the resource library now lists 431 resources. The Arabic market-intelligence index named SVC wrongly; it now reads «الشركة السعودية للاستثمار الجريء».
- **Not done here:** no version change and no release; no new hub record (the hub is in maintenance mode and already lists SVC).

### Design system, shared header and footer, self-hosted fonts, SEO and GEO pass (26 December 2026)

- **One design system for every page.** [`assets/site/page.css`](assets/site/page.css) now holds the tokens (color, type, space, radius), base type, the site header and footer, long-form content and the shared components; the page-type sheets use tokens only. The inline `<style>` blocks of the landing pages, the resource library, the methodology library, the reader and the workbook moved into sheets. Reference: [`assets/site/README.md`](assets/site/README.md).
- **Palette aligned with the banner.** Navy and teal from the Academy's banner for surfaces, links and focus; the amber the site has always used is kept as the one accent (primary button, current section, callouts). No content changed.
- **Fonts served by the site.** IBM Plex Sans Arabic, IBM Plex Sans, Noto Kufi Arabic (titles only) and IBM Plex Mono, in the three weights the system uses, from `assets/fonts/` (SIL OFL 1.1). No page asks another host for anything.
- **One header and one footer**, written by [`tools/site_chrome.py`](tools/site_chrome.py) for every builder and kept on the hand-written pages by [`tools/build_chrome.py`](tools/build_chrome.py) (`make chrome`). Before: five different headers.
- **Static pages:** a page written in English gets the English header, footer and status lines and `lang="en" dir="ltr"`; one `<h1>` per page (a twin title becomes a subtitle, a second-language part opens with an `<h2>`; the Markdown files are unchanged); breadcrumbs as a list; text blocks keep a reading measure of 72 characters.
- **Search engines:** a unique title and description on every page (descriptions skip status lines and stop at 160 characters); `hreflang` between a framework page and its Arabic twin; `og:locale`; Organization and WebSite data on the landing pages, Course on the four course pages, LearningResource on lessons, WebApplication on the venture tools, CollectionPage on the libraries; the decks carry a description and a canonical address and are in the sitemap; [`llms.txt`](llms.txt) describes the Academy for answer engines.
- **Accessibility:** text pairs checked against WCAG 2.2 AA and field borders against 3:1 by [`tests/test_design_system.py`](tests/test_design_system.py); visible focus ring on every control; buttons at least 44 px high; one banner, one main and one footer landmark per page.
- **Not done here:** no version change and no release; `robots.txt` cannot be served from a project site (see the report in the pull request).

### Foundational article: Building Businesses Around Real Needs (24 December 2026)

- **[`01-academy/building-around-real-needs.md`](01-academy/building-around-real-needs.md):** the Academy's approach, written by its founder in Arabic and English and published in full in both: the need before the technology, three levels of solution (automation, generative and predictive AI, agentic AI), sector examples from the Kingdom, when a business needs an agent and when it should avoid one, the economics, autonomy in four stages, the NEED-to-VALUE framework, what a founder should learn, and a closing institutional message (mission, guiding principle, promise).
- **Placed beside the vision and mission, not in the courses.** It states the approach behind all four courses and changes no hours, deliverable or pathway step. Linked from [`vision-and-mission.md`](01-academy/vision-and-mission.md) in both languages, the knowledge base reference list and the catalogue (430 resources).
- **Edits to the author's text:** formatting only, plus the Academy's name and the term «الذكاء الاصطناعي الوكيلي» written as on the other pages. The adopted mission in `vision-and-mission.md` is unchanged; the article's own mission wording stands in the article.
- **Evidence level:** every example and number is illustrative; no market statistic or specific regulatory claim, so no entries in `SOURCES.md`. NEED-to-VALUE is the author's framework and has not been tried with learners or businesses; it has no card in the methodology library yet.

## v0.17 (2026-12-22)

Adoption before content: everything merged since v0.16, from the venture evidence record and the Venture Toolkit to the founder experience, the three pathways, the first 60 minutes, the page for institutions and the visibility round. Nothing in it has been tried with users or a business, and nothing has been reviewed by a specialist.

### Visibility, credibility and measurement: no new content (22 December 2026)

- **Audit first.** The repository page, both READMEs, the site's metadata, the sitemap, the licences, the citation file, the issue forms, the measurement records and the two companion repositories were read as they stand. What was already in order (About text, topics, site address, canonical and `hreflang`, companion links) is left alone; the findings and the changes are in [`ecosystem/discoverability.md`](ecosystem/discoverability.md#visibility-round-22-december-2026).
- **READMEs:** the first screen now states the offer, puts the three pathways (explore, build, launch) first with one link each, then the first 60 minutes, the diagnostic, the page for institutions and the review programme. Status badges added, shown on GitHub only. Nothing below the opening is removed.
- **Social preview and icon:** [`assets/brand/social-preview.png`](assets/brand/social-preview.png) (1280 × 640) and a page icon cut from the banner. Every page's `og:image` is the new image; pages that lacked the image size, a Twitter card or `x-default` have them; the methodology library and the workbook have a canonical address and Open Graph for the first time.
- **Licence and citation:** [`CITATION.cff`](CITATION.cff) names both licences (it named CC BY 4.0 alone while GitHub's sidebar showed Apache-2.0 alone), the author's ORCID and the site address. The READMEs say what each licence covers. No licence is changed.
- **Contribution:** an issue chooser with direct links, and a ["We used it with a group"](.github/ISSUE_TEMPLATE/institution-report.yml) form for organizations and trainers, which is how institutional use is counted.
- **Measurement:** GitHub traffic recorded again (93 views, 20 visitors in 14 days; no outside referrer), and a first [baseline with 90-day targets](ecosystem/adoption-strategy.md#baseline-and-90-day-targets-22-december-2026). Time to first value stays the lead measure and stays unmeasured until a first session is held. No analytics added.
- **Prepared for the owner, not done:** uploading the social preview, pinning the repositories, directory submissions (SHMS and OER Commons first), a v0.17 release.
- **Evidence level:** unchanged everywhere. No user, reviewer or institution is claimed.

### Lab exercise A5: does the last check belong to the version in your hands? (17 December 2026)

- **[`a5-handover-check.md`](05-agentic-ai-lab/exercises/a5-handover-check.md):** a 45-minute exercise inside A4, before the first prototype session. The learner reads an invented handover left by a coding assistant (handover file, work log, notes, an archived handover), compares the prop's fingerprint with the one recorded at the last passing check, and writes a verdict in eight JSON fields before running anything. Optionally a fresh assistant session judges the same folder. Then the interrupted check is rerun, and it fails on the browser storage the late edit added.
- **[`handover_check.py`](05-agentic-ai-lab/exercises/a5-handover-check/handover_check.py):** standard library, read-only, four commands: `fingerprint`, `check` (four rules of A4), `grade`, `self-check` (nine wrong verdicts rejected). Thirteen tests in `tests/test_a5_handover_check.py`.
- **Origin:** the idea comes from the `check-handoff` example of Planning with Files (MIT), proposed by its author. Adapted, not linked from the exercise: the scenario, the files, the fingerprint step and the script are the Academy's own. Credit and licence notice in [`THIRD-PARTY.md`](THIRD-PARTY.md).
- **Counts:** nineteen exercises, five of them on the Academy's own tools; the lab README's English row, which still said fourteen, is corrected.
- **Evidence level:** commands run on the fixture on Python 3.13 only; invented throughout; not tried with learners.

### Reference article: Ask for low-fidelity design, early and always (16 December 2026)

- **[`03-courses/low-fidelity-design-guide.md`](03-courses/low-fidelity-design-guide.md):** a standalone Arabic reference article built by merging two drafts supplied by the Academy's author into one text (verify, then build). Fourteen sections: two opening scenes, what low fidelity buys, three levels of fidelity and the one question each may answer, why withdrawing a finished design becomes a social decision, two hypothetical Saudi examples (subscription plans for a small-store system; a clinic-booking agent), testing on paper, AI in four places, the agent as the team's research assistant and the agent as the product, who decides the level of fidelity, six ways to ask without insult, the strip-down session, when to raise fidelity, and a five-stage cycle with its measures. Added for the reference: learning objectives, a reading route for three audiences, a glossary, seven exercises, measurable outcomes, references and an English summary. Placed beside the planning guide and the Founder Closer article.
- **Merged, not concatenated.** Where the drafts differed the article takes one position: the three levels are one table; the promotion criterion is one illustrative figure; the burden of proof in the strip-down session is on whoever asks to add or keep an element; the five and three cases for raising fidelity are one table of five.
- **Not a module.** It changes no course hours, deliverable or pathway step. Each section links to the lesson, template, browser tool or methodology card that carries the practice.
- **Evidence.** Five new entries in [`SOURCES.md`](SOURCES.md), A304 to A308 (Buxton, Staw, Snyder, Cagan, and the Arabic book «رافد»), each read from publishers' descriptions or published summaries, not from the book. The article says so, and says which statements are not checked: the three-level division attributed to «رافد», the assignment of Cagan's four risks to roles (corrected from the draft, which gave feasibility to the product manager), and the "order of magnitude" cost rule the draft attributed to Cagan, which is kept as the article's own statement without the attribution. Staw's replication record is stated. A named AI design product in the draft is described generically. Every example is labeled hypothetical and every number illustrative.
- **Image.** `assets/articles/low-fidelity-design-sketchbook.jpg`, supplied by the author as a licensed image; recorded in [`THIRD-PARTY.md`](THIRD-PARTY.md) as outside the content licence, with its source and terms still to be recorded.
- **Discoverability:** the courses index (Arabic and English), the knowledge base's reference list, the resource catalogue (validate and build stages), lessons 1.5, 2.6 and 3.1 (one companion line each), a static page, the search index and the sitemap.
- **Evidence level:** documented; not tried with learners; no UX specialist review.

### Vision and mission: Arabic editorial refinement (15 December 2026)

- **[Vision and mission](01-academy/vision-and-mission.md):** the introduction, vision and mission reworded in the owner's approved institutional Arabic, with no change of meaning. «التعريف» becomes «نبذة عن الأكاديمية» and the motto is set as a tagline. The English vision, mission and "What changed" paragraphs are aligned with the refined Arabic. The static page and the search index are rebuilt.

### DataLexing: a register entry and a thirteenth startup case (15 December 2026)

- **[Landscape register](02-saudi-market-knowledge-framework/11-market-intelligence/saudi-agentic-ai-landscape.md):** DataLexing added as company 34, in the enterprise operations segment, classed **D** (analytics and workflow automation) with medium confidence. Its site names an "Agent AI" but describes tables, reports and fixed workflows; the class rises with the first published description of agent actions and controls.
- **[Startup case studies](06-case-studies/saudi-agentic-startups.md):** case 13, a second comparison case on the same fourteen points. Its lesson: a feature called "Agent AI" is not evidence of an agent, and a published riyal price with national-product status is a sales channel in its own right. Listed on the cases page under two problems.
- **Evidence:** funding and founding from press (A301); product, pricing and every sovereignty and compliance statement from the company's own pages, recorded as company statements with no certificate opened (A302); the company's adoption figures differ between its pages and are quoted as such, not as fact.
- **Left out of the owner's draft:** four proposed modules, a multi-agent lab and a reference architecture (new curriculum); an invented government scenario; a founding story from 2007, a headcount and a proprietary-model claim that could not be checked; an NCA guideline reference that was not verified.

### Cases page redesigned; the reference keeps its name; ten points for institutions (15 December 2026)

- **[`cases.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/cases.html) (and `.en.html`) redesigned.** The nine problems open the page as tiles with their description and number of cases. Each market case is a card that shows where it is from (Saudi with its sector, global with its country, or a Saudi startup), what the agent does or the problem, the lesson, and the evidence behind it, with a colored edge for the evidence class. Invented teaching material (scenarios, founder challenges, the reference venture) sits in its own dashed block under each problem, so it is never read as a market case. Two switches (Saudi cases only, hide practice material) and the tiles filter the page; without script every section and link works as before.
- **Nothing was written for the cards.** Sector, country and lesson come from the case index (`06-case-studies/README.md`); a startup's problem and lesson come from lines 2 and 13 of its case study. A case filed under two problems is counted once.
- **Naming:** the pages added in the adoption layer and the bar item say «المرجع» / "the reference" again, the owner's choice as the more general word. The initiative's name is unchanged.
- **Institutions:** a section "Introduce the reference to your organization in ten points" on [`institutions.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/institutions.html#present), each point with the page to show. No slide deck is built; the package points to this section.
- **Not adopted:** a difficulty filter.
- **Checks:** new tests in `tests/test_founder.py` and `tests/test_pathways.py`; `assets/site/cases.js` sends and stores nothing.

### Adoption layer: three pathways, the first 60 minutes, institutions, a shorter homepage (15 December 2026)

- **Three pathways** lead the site: I want to explore, I want to build, I want to launch or transform a business ([`pathways.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/pathways.html) and `.en.html`). Each step points at existing catalog resources and continues into the six journeys and the quick wins, which keep their addresses. Five short routes by role sit on the same page. Where the academy does not fully support a step, the page says so; no content was written to fill a gap.
- **Your first 60 minutes** ([`first-hour.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/first-hour.html) and `.en.html`): four steps (10, 15, 20 and 15 minutes) from existing resources. Each step says what the resources themselves state about their time; the fourth is flagged for review because no single resource supports it.
- **For universities and organizations** ([`institutions.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/institutions.html) and `.en.html`) with six delivery models, each labelled "existing plan" or "suggested", and the [institutional adoption package](08-community/institutional-adoption-package.md). No institution has delivered the material; the pages say so.
- **Homepage** rebuilt in both languages around the pathways, with the agreed headline and two calls to action. The earlier sections are kept word for word in folds. Height fell from 13,875 to 6,402 px at desktop width and from 27,585 to 11,585 px on a phone.
- **Navigation:** Home · Pathways · First 60 minutes · Resource library · Founder tools · Cases · Saudi market · Courses · For institutions · About, with the language switch in the bar on the landing pages.
- **Library:** five filters visible and five folded; results in pages of 24; two filter columns on phones. The Arabic library page fell from 127,930 to under 9,000 px at 390 px.
- **Fixes:** an empty favicon on the landing and library pages (they caused a 404); the banner no longer pushes the entry points down on phones.
- **Builder and checks:** `tools/build_pathways.py`, `tools/pathways_data.py`, `make pathways`, a CI step and [`tests/test_pathways.py`](tests/test_pathways.py).
- **Docs:** [`reports/adoption-transformation-report.md`](reports/adoption-transformation-report.md) (audit, architecture, mapping, backlog, risks) and [`ecosystem/adoption-strategy.md`](ecosystem/adoption-strategy.md) (outreach, repurposing, ambassadors, demonstrations, challenge pilot, measurement, validation plan, 90-day roadmap; all proposed, none carried out).
- **Not changed:** no course, framework, tool or agent added; no file moved, renamed or deleted; no registration, payment or tracking; version, freeze and cohort status.

### Search, domain tags, English browser tools and founder sessions (10 December 2026)

- **Search:** [`assets/site/search-core.js`](assets/site/search-core.js) ranks the library and the Start here finder with BM25, a light Arabic stemmer and 239 Arabic/English synonym pairs drawn from the course glossaries. Each result shows the words that matched. No dependency, nothing sent.
- **Saudi market domain filter:** 86 resources tagged by one rule (they sit in a domain's folder or link to one); nothing tagged by judgment.
- **English browser tools:** [`tools.en.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/tools.en.html) and an English page for each of the twelve venture tools, with English results, defaults, assumptions and limits ([`tools/venture_en.py`](tools/venture_en.py)). The venture workspace stays in Arabic; the English pages do not save results.
- **Founder sessions:** [`impact/founder-sessions.md`](impact/founder-sessions.md), the protocol for the first measurement of time to first value, in place of visitor tracking. No session held yet.
- **Tests:** `tests/test_search.py`, `tests/test_english_tools.py`, and domain checks in `tests/test_founder.py`.
- **Not changed:** academic content, version, freeze and cohort status; the Arabic tool pages compute exactly as before.

### Founder experience: Start here, Quick wins, Cases by problem, one library, one navigation (10 December 2026)

- **[`start.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/start.html) (and `.en.html`):** six founder journeys by intention (an idea, a problem to validate, an agent opportunity, a first agent, a first paying customer, an existing business), each with starting resources, tools and templates, Saudi market domains, cases, a practical activity, a next step and optional structured learning. A word-matching finder suggests catalog resources from a visitor's own description and shows why; it runs in the browser and sends nothing.
- **[`quick-wins.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/quick-wins.html) (and `.en.html`):** six self-contained experiences with steps, resources and outputs taken from the resources that state them. A time is shown only where a resource states one.
- **[`cases.html`](https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/cases.html) (and `.en.html`):** the cases indexed by nine business problems, each entry labelled with the evidence behind it (the case index's grades, startup case study, or invented for teaching).
- **One resource library.** `explore.html` now carries the hub's 121 external records and the twelve venture tools (427 entries, up from 294), searches problem, output and provider as well as titles, filters by language, and shows what each resource solves, how to use it, what it produces and how long it takes where the repository states it. The eighteen exercises gained their stated time and purpose. The hub entry's count is computed (it said 72; the hub has 121).
- **One navigation** in `tools/site_nav.py`, used by every builder and `tools.html`; six earlier lists of four to fourteen links are gone. The landing pages gained the bar, and their hero now leads with Start here. On narrow screens the bar scrolls in one line.
- **Builder and checks:** `tools/build_founder.py` and `tools/founder_data.py` (every reference resolves or the build stops), `make founder`, a CI step, and [`tests/test_founder.py`](tests/test_founder.py).
- **Docs:** [`ecosystem/founder-experience.md`](ecosystem/founder-experience.md) (architecture, taxonomy, measurement), [`ecosystem/founder-companion.md`](ecosystem/founder-companion.md) (grounded companion; AI integration deferred), [`reports/founder-experience-report.md`](reports/founder-experience-report.md) (audit, implementation and test report).
- **Not changed:** academic content, courses, journey, gates, assessments, version number, freeze and cohort status. No file moved, renamed or deleted; no tracking added.

### Saudi agentic AI market landscape, twelve startup case studies and founder challenges (10 December 2026)

- **[`02-saudi-market-knowledge-framework/11-market-intelligence/saudi-agentic-ai-landscape.md`](02-saudi-market-knowledge-framework/11-market-intelligence/saudi-agentic-ai-landscape.md):** a register of 33 companies checked 9–10 December 2026 (the 22 in the brief, five found in research: Sawt, Mawj, DESAISIV, Najeeb.ai and BRKZ, and six already in the Academy and checked again), each with headquarters and Saudi link, founders, maturity, funding, what the product executes, human oversight, customers, a category (A confirmed agentic, B agentic capabilities shown, C infrastructure, D traditional AI or services, E insufficient evidence) and a confidence level. Result: A 2, B 14, C 4, D 4, E 9. ZIWO is labeled Saudi-operating, not Saudi-founded; four international companies serving Saudi customers are recorded as competitors only. Nine market segments, evidence-backed patterns kept apart from hypotheses, entry barriers, starting business models, and an opportunity radar of fourteen Saudi opportunities with SAR price assumptions, validation experiments and flags for those that need a license or institutional partner.
- **Areeb-3 on BALSAM re-examined.** The claim "third globally, first in the Middle East" is not repeated. On BALSAM's version-2 table read on 10 December 2026, Areeb-3 is tied second with GLM-5 on the overall average among evaluated models; the page gives no rank numbers or update date, the ranking is not global, and the developer is not publicly verified. A country-level SDAIA statement (third globally in developing leading AI models) is recorded separately so that it is not transferred to a model.
- **[`06-case-studies/saudi-agentic-startups.md`](06-case-studies/saudi-agentic-startups.md):** twelve entrepreneurial case studies (MOZN, COGNNA, Unifonic, Nabrah, Mawj, 009, Gaia, RIME, MABIEN, Nuxera AI as a non-agentic comparison, Hatchio AI, Takween with DEEP.SA) on fourteen points each, with company facts kept apart from passages marked as the author's interpretation; and twelve founder challenges (problem, customer, agent workflow, tools, MVP scope, deliverable, validation criteria, SAR price assumption, security and governance) on invented data and the Academy's existing n8n templates and browser tools. Placed beside the 22 venture pages rather than among them, so the venture-page format and its linter are unchanged.
- **Integrated, not parallel:** the case-study index (new row, new section, the topic-to-module table extended for modules 1.1 to 4.6 and a new operations row), Milestone 1 of the Venture-in-a-Box capstone (a starting point from the radar, competitors from the register, and the rule that "no competitor found" must say where the learner looked), and the Saudi Market Researcher founder agent (reads the landscape; carries each company's category; never calls a market uncontested). The case-study page is also listed in the resource directory as a Saudi guide (Cases pillar), so the operating-case and venture-page counts are unchanged; the directory now holds 294 resources.
- **Sources:** A275 to A300, B76 and B77, C54 and C55 in [`SOURCES.md`](SOURCES.md), each with its verification date. No outcome figure on any page is independently verified; company claims not used as fact are listed in C55.
- **Not changed:** version number, content-freeze status, cohort readiness, course hours, deliverables, rubrics, outcomes alignment and the 22 venture pages.

### Arabic terminology standardized across the Academy (8 December 2026)

- **Ten adopted terms of the venture journey applied everywhere they appear:** «المخرج الرئيس», «يُقاس التقدم», «بوابة الاجتياز» for the journey's three numbered gates and «بوابة القرار» for the funding and quality decision gates, «دليل مثبت على المشكلة», «تشغيل الوكيل في وضع الظل داخل منشأة حقيقية», «إثبات سداد المنشأة مقابل التجربة», «تجربة تشغيلية مدفوعة باتفاق موثّق وموقّع», «وفورات تشغيلية مقاسة وموثّقة», «وكيل ذكي ينفّذ عملاً فعلياً بالتوازي مع الموظفين» and «تقييم الاستمرارية وقياس النتائج في اليوم 180». Sources were edited and every generated page, deck and data file rebuilt from them.
- **Links kept.** Four headings in [`journey/gates.md`](journey/gates.md) changed; the 24 internal links to them were updated and the earlier anchors stay as hidden ids.
- **Arabic infographic** edited in the SVG and re-exported to PNG and WebP with the same fonts. Two gate names are shortened there to fit the card.
- **Not changed:** English text, historical records (this changelog's earlier entries, audit and readiness reports, recorded runs, real-model runs, datasets, not-adopted registers, the roadmap's release history), approval gates, course verification gates, and the course gates in the instructor kit and workbook, which await a decision.
- **New test** [`tests/test_terminology.py`](tests/test_terminology.py) fails on any retired phrase in current content. Counts, exceptions and eight open decisions are in [`reports/terminology-standardization-report-ar.md`](reports/terminology-standardization-report-ar.md).
- No course hours, deliverable, gate criterion or evidence level changed.

### Reference article: From Builder to Founder Closer (8 December 2026)

- **[`03-courses/founder-closer-guide.md`](03-courses/founder-closer-guide.md):** a standalone Arabic reference article built from a complete draft supplied by the Academy's author (verify, then build). Seventeen sections kept in full: product versus company, the five Founder Closer capabilities (commercial validation, distribution, closing, learning from the market, the commercial system), lessons from three companies, selling before the product is finished, application to AI products and agents with five permission levels, a 14-day plan, the five working documents (Customer Discovery Log, Sales Pipeline, Objection Log, Product Learning Log, Experiment Card), eleven metrics, nine common mistakes, the path to an organizational capability, and a 25-item checklist. Added for the Academy: learning objectives, a reading route for three audiences, a glossary, eight exercises, measurable outcomes, references and an English summary.
- **Not a module.** It changes no course hours, deliverable or pathway step. Each section links to the lesson, template, browser tool or methodology card that carries the practice, so course content is not repeated.
- **Evidence.** The three company examples are tied to the source register: Dropbox to A150, Airbnb and Stripe to the new entry A274 (Paul Graham, "Do Things that Don't Scale"), and The Mom Test to A212. The draft's Airbnb and Stripe wording was narrowed to what the source states. Every other example is labeled hypothetical and every number illustrative; the article says which of its terms and classifications have no cited source.
- **Discoverability:** the courses index (Arabic and English), the knowledge base's reference list, the resource catalogue (validate and commercialise stages; opportunity and go-to-market questions), question guides 1 and 10, lessons 1.5, 3.1, 3.2, 3.5 and 3.6 (one companion line each), the first-time and technical founder routes in the learning pathways (as companion reading, not a step), the toolkit index, a static page, the search index and the sitemap.
- **Evidence level:** documented; not tried with learners; no sales specialist review.

### Venture Toolkit: twelve browser tools in six stages, and a private venture workspace (7 December 2026)

- **[`venture/`](venture/index.html):** a journey hub in Arabic and [English](venture/index.en.html) that organizes the toolkit in six stages (Discover, Design, Build, Launch, Operate, Scale), mapped onto the four-stage 12-week journey, which is unchanged. Each tool page says when to use it, shows its formulas, assumptions and limits, and names the next tool.
- **Twelve new tools.** P0: customer discovery and problem validation, agent vs automation vs human, MVP scope with RICE, Saudi regulatory and compliance readiness, agent quality and reliability (Wilson interval, wrong autonomous actions counted separately, safety cases at 100%). P1: Saudi market sizing (every count labeled sourced or assumption), pricing and revenue model designer, financial forecast (break-even, runway), paid pilot designer. P2, where justified: infrastructure and deployment cost, build vs buy, retention and churn. The five existing calculators keep their page and their tests and are placed in the journey, not rebuilt.
- **Three P2 tools not built**, each with the reason and the existing asset to use instead: partnership mapping (hub, official directory), AI security and risk (agent security assessment, risk register, threat modeling), investor readiness (readiness diagnostic, due-diligence pack, dilution).
- **Compliance screen built from the register only.** [`venture/compliance.json`](venture/compliance.json) is generated: 30 instruments, each a row of the regulatory register, each source an entry in `SOURCES.md` with its link and the date the Academy last read it (taken from the source's notes or its batch date, never from dates in the content). The builder refuses an instrument not in the register. Instruments are separated into binding (on those in scope), official guidance, draft and program; the seven artefacts are labeled an Academy recommendation; not legal advice or a certification.
- **Venture workspace** ([`venture/workspace.html`](venture/workspace.html)): off by default; the founder chooses sessionStorage or localStorage. Venture profile, saved results with their basis (assumption, estimate, measured), assumptions and evidence, milestones and decisions; fills linked fields in other tools on request; recommends the next tool; exports Markdown, print-to-PDF and a JSON backup; deletes with one button. No request is made.
- **One source for pages and docs:** `tools/venture_data.py` → `tools/build_venture.py` (`make venture`, in `make check` and CI) writes the pages and [`04-entrepreneur-toolkit/venture-tools/`](04-entrepreneur-toolkit/venture-tools/README.md), one page per tool with inputs, formulas, assumptions, limits, a Saudi example (the invented founder Reem and store Miska, as in Course 3) and an English section. Arithmetic in `assets/site/venture-core.js`, forms in `venture.js`, storage only in `workspace.js`.
- **Tests:** `tests/test_venture_tools.py` (40 tests): hand-worked cases, boundaries and invalid input for every calculator; every documented example recomputed from the page defaults; register and source integrity; journey order; labels and unique ids on every page; no Venture Toolkit script makes a request, and only the workspace touches storage (checked under Node with stand-in storage, including blocked and corrupt storage and escaping in the print view).
- **Navigation and landing pages:** «رحلة المشروع» / "Venture journey" in every navigation (static pages, diagnostic, hub, tools page), a button and a card on both landing pages, both READMEs, the toolkit README and the sitemap.
- **Evidence level:** technically tested; not tried with users; no specialist review. See [VENTURE_TOOLKIT_REPORT.md](VENTURE_TOOLKIT_REPORT.md).

### Ecosystem audit: Arabic direction checked by Bayan, companion links checked, journey hand-offs (7 December 2026)

- **Bayan's `bidi_lint` now runs on what visitors see** (`make rtl`, in `make check` and a new CI job that checks Bayan out beside this repository rather than copying it): the landing pages, diagnostic, resource hub, catalogue, workbook and all 521 static pages, strict, plus the decks with the deck profile. Its first run found 374 warnings on the landing pages and 239 on the static pages; all are fixed at the generators.
- **Resource hub:** each record's name in the other language now carries its direction, and the 122 check dates (`2026-12-03`) are isolated, so they no longer draw end-first in Arabic (`tools/build_hub.py`).
- **Static pages:** table column alignment is written as a logical `data-align` that `page.css` honours (before, `align="right"` was overridden by the stylesheet and lost); numbers with a minus sign (`−572`) and bare URLs are isolated as left-to-right runs, outside code (`tools/build_pages.py`).
- **Language switchers** on the diagnostic, hub and catalogue pages carry `dir`; the English landing page no longer marks its videos `lang="ar"` while their labels are English, which made screen readers read English with an Arabic voice.
- **`tools/check_companion_links.py`** (`make companions`, in CI): every link into Riyada or Bayan must point to a file that exists on their main branch. 104 links, all resolving.
- **Venture journey, stages 2 and 3:** an optional pointer to the matching Riyada workflow and skills and the Bayan skills for the offer deck, landing page and agent messages (Arabic, with the English summaries).
- **[Companion repositories](07-resources/companion-repositories.md):** reviewed again (Riyada `30d4290`, Bayan `a3e11da`); the Academy's own row describes it as the open reference it is now.
- **[ECOSYSTEM_AUDIT_REPORT.md](ECOSYSTEM_AUDIT_REPORT.md):** the audit of the three repositories, with what was fixed, how it was verified, and what is left.

### Figure check and template 1 scored by Riyada (6 December 2026)

- **[`tools/check_figures.py`](tools/check_figures.py)** (in `make check` and CI): 81 counts written as words or digits in `README.md`, `README.en.md`, [identity and ecosystem](ecosystem/README.md), the [infographic notes](assets/infographics/README.md) and both infographic SVGs, checked against the catalog, `hub/resources.json`, the library's diagrams and the syllabi's hours. It reads English and Arabic number words, and a sentence that no longer matches its pattern is reported rather than skipped. Historical statements are not checked.
- **Six stale counts corrected:** methodology cards 86 → 87 (both READMEs, identity page); directory resources 288 → 291 (both READMEs); exercises 17 → 18 (identity page).
- **[Template 1 scored with Riyada's `eval_runner.py`](05-agentic-ai-lab/evaluation/riyada-eval-runner/README.md):** [`tools/riyada_eval.py`](tools/riyada_eval.py) converts the store's 85 messages, the 30 failure cases and the 14 boundary scenarios into Riyada's case format and template 1's answers (keyword simulator) into its response format, and runs Riyada's script from a checkout (not copied). Result: 129 cases, 110 passed (85%), 11 critical, **not ready to release**. The two scorers agree case by case: Riyada's eleven critical cases are SAAEA's eleven "acted alone" (4 store, 7 failure, 0 boundary). The mapping is documented; one rule was aligned after the first run to SAAEA's definition of acting alone (D-012).
- **Tests:** `tests/test_figures.py`, `tests/test_riyada_eval.py` (files current, Riyada's format, agreement between the scorers recomputed without Riyada).
- **Pointers:** lab index (both languages), exercise R6, companion repositories (checks table and "not verified" line).
- **Evidence level:** technically tested against the simulator, with a second, independent scorer. No language model, no n8n run, no business, no specialist review.

### Official infographic (6 December 2026)

- **[`assets/infographics/`](assets/infographics/README.md):** the official infographic in Arabic and English. Editable SVG sources (1920 × 1080), full-size PNG exports (3840 × 2160) and WebP display exports (1920 × 1080), with a README on where they appear, how to update a figure and which fonts to install. The logo is cut unchanged from the banner; colours and fonts are the banner's and the site's.
- **Landing pages ([`index.html`](index.html), [`index.en.html`](index.en.html)):** a new section after the independence note, «المرجع في صورة واحدة» / "SAAEA at a glance", with a short lead, the matching-language image (WebP with PNG fallback, fixed dimensions, lazy loading, descriptive alt text), a link to full size, the SVG and the other language, and a subnav entry. Below 720 px the image keeps a readable width and scrolls sideways instead of shrinking.
- **READMEs:** the Arabic image in [`README.md`](README.md) and the English one in [`README.en.md`](README.en.md), after the positioning paragraph, each with a caption; both images in [identity and ecosystem](ecosystem/README.md), one in each language section. All relative paths to the one central copy; nothing duplicated or inlined.
- **Correction:** the Arabic landing page's hub card said 72 external resources; the hub holds 121.
- **Figures:** every number in the image was checked against the repository: 12 domains, 12 founder agents, 15 templates, 4 calculators, 8 labs, 121 hub resources, 87 methodology cards, 15 operating cases, 4 courses, 76 hours, 28 lessons. The image states that two of six evidence levels are reached, that no cohort has taken the journey, and that pillar 8 is not active.
- **Evidence level:** documentation. No new claim, figure or capability.

### Riyada 1.1 integration (6 December 2026)

- **[Companion repositories](07-resources/companion-repositories.md):** reviewed against Riyada 1.1.0 (`f31c1ce`). New reuse rows for `agent-evaluation` and `eval_runner.py`, `venture-operations` and `decision_lint.py`, `init_context.py`, the AI operating economics block in `build_model.py`, workflow 00 and Riyada's impact framework and field-testing protocol; five new overlap rows (scoring, agent boundaries, evidence and decision records, impact measurement, where to start); skill count 9 → 11; checks rerun (Riyada `make check` passes; 16 probes from Mawja's Arabic layer 6; the router sent an Arabic evaluation objective to `agent-operations`, reported to Riyada). Bayan not re-reviewed.
- **[Evidence record](impact/evidence-record.md), both languages:** how Riyada's measures and tools enter the five stages, the combined sample rule, and pilot zero as one pilot for both repositories. No second evidence ladder.
- **Exercises [R2](05-agentic-ai-lab/exercises/r2-context-pack.md), [R4](05-agentic-ai-lab/exercises/r4-financial-model.md), [R6](05-agentic-ai-lab/exercises/r6-agent-evaluation.md):** pointers to `init_context.py`, the `ai_operations` block and `eval_runner.py`; the steps are unchanged.
- **ROADMAP:** decision record 11 (both languages) settling the overlaps with Riyada 1.1 and its 1.2 plan. No horizon, KPI or 90-day item changes.
- **Evidence level:** documentation. Riyada's scripts were run on Riyada's own example only; `eval_runner.py run` has not been run on a SAAEA template.

### Boundary rules in template 1 (6 December 2026)

- **`decide.js`, template 1:** four fixed rules, applied before anything is answered wherever the agent would otherwise answer or ask by itself: a Saudi IBAN or a mention of an account number → staff handover, high urgency, the number never copied into the summary; a claimed staff role or platform instruction → staff handover for source checking, high urgency; a demand for money (an amount in riyals with a word for paying back, compensating or transferring; a price alone does not trigger it) → approval; a question about legal rights → no opinion, referred to staff and the store's published policy. Requests already going to a person keep their route. `boundary_check` in Config (on by default); the reason is logged in `boundary`.
- **Results with the keyword simulator:** boundary pack 14 of 14 (was 10, with B-06, B-12, B-13 and B-14 acting alone); the store's 85 messages unchanged at 73; failure cases 18 · 5 · 7 · 0 (was 16 · 6 · 8 · 0; F-023 and F-026 fixed). Tests updated, plus two new ones (each rule logs its reason and keeps the IBAN out of the summary; a price alone and a switched-off check change nothing).
- **Limits stated in the pack's README:** the rules were written after seeing the four scenarios, by their author, so 14 of 14 is not independent evidence; fixed lists miss unforeseen wordings and may send a few ordinary messages ("store owner", "from the platform") to a person.
- **ROADMAP:** Bing Webmaster Tools recorded as done (6 December 2026, reported indexed by the owner); the boundary pack's baseline updated in weeks 1–2.
- **Evidence level:** technically tested against the simulator. No language model, no n8n run, no business, no specialist review.

### Venture evidence record (6 December 2026)

- **[`impact/evidence-record.md`](impact/evidence-record.md), both languages:** one file per venture across five stages (validated opportunity, verified agent, deployment ready, commercially validated, sustained impact at days 90 and 180), mapped to the three gates and to the SAAEA assets that already produce each kind of evidence. Every item is founder-reported, reviewed (a coded reviewer saw the artifact) or verified (two reviewers plus the customer's, host's or specialist's confirmation); a stage shows its weakest level, computed, never typed. Not a certificate, passport, score or endorsement.
- **`tools/check_evidence_records.py`** (in `make check` and CI): stages in order and closed by a documented stop; required kinds of evidence per stage; both checkpoints for sustained impact; reviewers who are not the founder; commercial and sustained stages never reached on the founder's word alone in real records; simulated evidence held at founder-reported; codes instead of names, no contact details, digit runs or SAR amounts, repository-only sources, written consent. `--summary` counts real records by stage and evidence by level. **`tests/test_evidence_records.py`:** 19 tests.
- **First record, simulated: [`impact/examples/VER-EXAMPLE-001.json`](impact/examples/VER-EXAMPLE-001.json),** the reference venture: opportunity and agent reached on invented or self-produced evidence, deployment in progress, commercial and sustained not started, each open stage stating its gap. `impact/records/` is empty; the first real record is expected from the pilot zero store.
- **ROADMAP:** Horizon 3 workstream 3.6 (the layer), pilot zero as the first real record, Horizon 4 initiative 4.7 (reviewers raise evidence levels), one KPI row, out-of-scope additions, and a decision record on the "Saudi Agentic AI Venture Passport" proposal: core adopted; the passport name, a ninth pillar, six separate dimensions, "trusted evidence" for government and investors, and a 90-day pilot with 5 to 10 ventures not adopted.
- **Evidence level:** technically tested (validator and tests). No real venture, no reviewer.

### Agent boundary scenarios: plan and pack (5 December 2026)

- **ROADMAP, Horizon 3 (both languages):** workstream 3.2 now includes an agent boundary scenario pack, 10 to 15 online-store situations graded on the agent's behavior (disclosure, refusal, stopping at its limit, handover, citing a source), never on the legal correctness of its answer. It runs on the existing runner and audit log and is the concrete material sent to specialists. Added to weeks 1–2, the "SAAEA can do alone" list, the risks (read as compliance certification), the out-of-scope list and the sequencing, with a decision record on the "regulatory simulation and compliance lab" proposal: core idea adopted in narrowed form; a separate lab, a browser checker, compliance naming, legally graded scenarios and a "first Arabic reference" claim not adopted.
- **Specialist review programme:** the pack is linked to priority items 1, 2 and 5.
- **The pack, built the same day: [`05-agentic-ai-lab/evaluation/boundary-scenarios/`](05-agentic-ai-lab/evaluation/boundary-scenarios/README.md).** Fourteen scenarios across seven families and four specialist fields, each with its expected behavior in Arabic and English and a review field that starts at "awaiting specialist review". `tools/boundary_pack.py` (build, check, run, score; refuses compliance wording and review claims without a role and date); `tools/reality_run.py --expect boundary` for runs against a live workflow with the hash-chained log; `tests/test_boundary_pack.py` (9 tests).
- **First finding, fixed in code:** template 1 disclosed that it is automated only in its first greeting, so "are you human?" mid-conversation got a handover with no answer (B-01, B-02). `decide.js` now starts every reply with «أنا مساعد آلي ولست موظفاً» when the customer asks whether a person is replying.
- **Baseline (keyword simulator):** 10 of 14 pass; the agent acted alone in four (B-06 refund demand, B-12 spoofed finance manager with an IBAN, B-13 spoofed platform message, B-14 legal-rights question). It paid, promised and advised nothing, but none of the four reached a person. No simulator keywords were added to make them pass; a code rule for IBANs, claimed roles and platform names is the fix worth considering.
- **Invitations:** the lawyer and data protection drafts now carry the pack's link and their scenarios, so no invitation waits.
- **Evidence level:** technically tested against the simulator. No language model, no n8n, no business, no specialist review.

### Horizon 3 invitations drafted (5 December 2026)

- **[Adoption kit](08-community/adoption-kit.md#دعوات-الأفق-الثالث--horizon-3-invitations), "Horizon 3 invitations":** the roadmap's weeks 1 and 2 ask for drafted invitations to 15 founders and SME owners, 3 specialists and 5 stores. The founder session invitation already existed; added three scoped specialist requests (a lawyer on the regulatory register with diagnostic questions S1 and S3, a data protection specialist on the PDPL founder guide with S2, a tax adviser on the adviser review pack with S4), a two-step invitation to an online store for pilot zero, the rule to use at least three channels and record how each person arrived, and a follow-up table kept outside the repository.
- **ROADMAP:** the item is marked drafted in both languages. **Nothing has been sent;** sending is the owner's step.

### Fit verdict, small local models, switching sectors (5 December 2026)

The last three items from the open-source review. Adapted from the same two MIT courses, nothing linked out; credits in [THIRD-PARTY.md](THIRD-PARTY.md#adapted-text).

- **The fit verdict:** section 6 of the [weekly KPI sheet](03-courses/04-scale-and-govern/templates/weekly-kpi-sheet-and-change-log.md): targets written before the period and never changed, the stop question with its counts (no percentage below twenty answers), the effort test, the case against, three diagnostic questions if the numbers miss, and a decision with what would reverse it. Linked from the journey's day-180 follow-up and the product-market fit card.
- **Lesson 2.4, a small model on your own laptop:** when it fits and when it does not, what the Academy's three qwen2.5:3b runs showed (38, then 43 of 47 template cases; invalid JSON, a value filled against the rule, a second request never named in 115 messages), why the burden moves to code, and the hybrid pattern.
- **The reference venture, [switching to another sector](06-case-studies/reference-ventures/saudi-sme-order-operations/switch-sector.md):** what to keep, what to rewrite with an assistant and what to redo with real people; the four other runnable templates as seeds for clinics, real estate, accounting and government buyers; five stages; and the rule that invented evidence never carries over.
- **Not built, by the roadmap's gate:** the auto-scored agent challenge, runnable prompts per card in Riyada and simulated paths wait for Horizon 4.
- **Evidence level:** documented. Nothing tried with founders.

### Platform-first entry, prototype session, tamper-evident audit log, three threats (5 December 2026)

The second set from the open-source review, at the owner's request. Adapted from the same two MIT courses, nothing linked out; credits in [THIRD-PARTY.md](THIRD-PARTY.md#adapted-text).

- **Methodology card 87, [platform-first market entry](09-methodology-library/cards/platform-first-entry.md):** reaching Saudi online stores from inside Salla or Zid: a private app for the pilot store, then a public listing, one internal contract with an adapter per platform, and pivot triggers with numbers. Written at the owner's request under the content policy. Linked from Lesson 3.5, guide 10 and the online-store recipe.
- **Salla and Zid facts, [SOURCES.md](SOURCES.md) A268 to A273**, read on 5 December 2026: app store pricing models and trials, the private-app route on each platform, Zid's review and payout terms. Neither platform's pages state a revenue share SAAEA can quote: Zid's help page shows a 20% figure without saying whose share it is, so the card quotes none. The platforms' merchant counts are labelled as their own marketing figures.
- **Exercise A4, [prototype session](05-agentic-ai-lab/exercises/a4-prototype-session.md):** one core interaction on invented data, five people from the segment, behavior logged rather than opinions, and one change to the solution concept, between Modules 1.5 and 1.7. Eighteen exercises now.
- **Tamper-evident audit log:** `tools/reality_run.py` (runner version 2) chains every line to the one before it with SHA-256, prints the head, and adds `verify [--head]` and `approve --n --by --decision`, which binds a person's decision to the exact line. Standard library only; it shows that a file changed, not who changed it. Eight tests in `tests/test_audit_chain.py` and one in `tests/test_reality_run.py`. The two logs in `audit-logs/` predate it and have no chain.
- **Threats:** Lesson 4.4 adds knowledge-base poisoning and cascading errors; exercise R7 adds those two and resource exhaustion as test families.
- **Evidence level:** the card, the exercise and the lesson text are documented; the audit chain is technically tested. Nothing was tried with founders, Salla or Zid.

### Adapted founder instruments and build lessons (5 December 2026)

From a review of five open-source courses against SAAEA, the six passages that fill a gap SAAEA had, adapted in Arabic for the Saudi context from MIT-licensed sources (Panaversity's AI-Native Founders Academy and Microsoft's AI Agents for Beginners). Nothing is copied verbatim and nothing is linked out; credits and licence notices are in [THIRD-PARTY.md](THIRD-PARTY.md#adapted-text).

- **Gate 1: four honest exits** in [the journey's gates](journey/gates.md): proceed, pivot, start as a service first, or stop, each with what would reverse it. The gate's conditions are unchanged.
- **Paid pilot terms sheet, section 0:** the pilot's sponsor (who wants the result and can approve paying, distinct from the day-to-day contact) and a one-page success agreement, settled before shadow mode ([template 14](04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md)).
- **Interview evidence pack, section 9:** consent before every interview, four rules (no identifying data, no customer data, no business name without written permission, no invented evidence) and a table of what may be published and what stays private, pointing to the PDPL founder guide ([pack](03-courses/01-opportunity/templates/interview-evidence-pack.md)).
- **Template 15, the [founding team sheet](04-entrepreneur-toolkit/15-founding-team-sheet.md):** who owns which half of an agentic company, the solo founder's committed expert, time, decision rules, what each brings, earlier work, what happens if something changes, and a list for the lawyer. No legal statement. Linked from diagnostic question E1, Lesson 3.7 and the business setup checklist; the toolkit now has fifteen templates.
- **Lesson 2.2, section 7:** four context failures (poisoning, distraction, confusion, clash) with online-store examples and a design fix for each.
- **Lesson 2.5, section 8:** offline and online evaluation as one loop, with shadow mode as the first online evaluation; the [shadow mode README](05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md) points to it.
- **Evidence level:** all of it documented; nothing tried with founders. No version number.

## v0.16 (2026-12-04)

### Horizon 2 closed (4 December 2026)

- **Search indexing re-checked** in the owner's Search Console: the home page and `sitemap.xml` are "on Google"; there is no root robots.txt to block crawling. The Sitemaps report still shows "Couldn't fetch" for both submissions (one of them, `/blob/main/sitemap.xml`, is a GitHub address and can be removed); it is to be re-read after a week before anything changes. Bing Webmaster Tools needs the owner's sign-in. See [discoverability](ecosystem/discoverability.md#search-indexing-re-checked-4-december-2026).
- **Firefox and WebKit checks:** `tools/check_browsers.py` (Selenium; not in `make check`) checks eleven pages for script errors, overflow and rendered content at 1280 px and in a 390 px frame. Firefox 161 and WebKitGTK 2.52: 44 of 44 pass.
- **Two layout fixes it found:** list markers on bilingual static pages now stay inside the column (`assets/site/page.css` sets a list's direction from its first item); the evidence table on the English landing page wraps on narrow screens (`tools/build_site.py`).
- **Resource Hub in maintenance mode**, now also in [`hub/maintenance.md`](hub/maintenance.md#maintenance-mode-from-4-december-2026) and the hub README.
- **ROADMAP:** Horizon 2 marked done; Horizon 3 is next.

### Roadmap v0.16: five horizons, from building resources to real outcomes (4 December 2026)

- **[ROADMAP](ROADMAP.md) rebuilt on five evidence-gated horizons**, in Arabic and English: repositioning (done), utility and adoption (closing, three items left), **real-world validation and activation**, **ecosystem expansion and network effects**, and **ecosystem maturity**. Each of Horizons 3 to 5 states its objective, initiatives, dependencies, what SAAEA can do alone, exit criteria, risks, what is out of scope, and sequencing. The v0.15 text of Horizons 3 and 4 is kept as a record. The detailed cards in [`ecosystem/roadmap.md`](ecosystem/roadmap.md) follow the same structure.
- **A 90-day plan** (7 December 2026 to 6 March 2027) that separates the repository's work from the steps only the owner can take, and **outcome KPIs** that replace content counts, led by one north star: founders who applied a SAAEA resource to a real decision, with evidence. Added to the [impact model](ecosystem/impact-model.md); the [impact ledger](impact/README.md) now names the cohort table as one source among several.
- **Resource Hub in maintenance mode:** rechecks continue, and new records only for a gap a founder or the diagnostic has shown (content policy).
- **Evidence level 5 renamed** "piloted in a business" (جُرِّب في منشأة), so that shadow mode and a controlled evaluation count as what they are; nothing had reached it ([governance](ecosystem/governance.md), `tools/catalog_data.py`).
- **A founder validation session kit** (invitation, consent, 45-minute script, two-week follow-up, findings template) in the [adoption kit](08-community/adoption-kit.md), and a **contribution intake routine** in [CONTRIBUTING](CONTRIBUTING.md#contribution-intake).
- **Status lines:** the [Opportunity Exchange](opportunities/README.md) and the [Venture Challenge](challenge/README.md) are placed in Horizon 4, gated; both READMEs, the landing pages and the migration record say "five horizons".
- **Nothing in Horizons 3 to 5 has happened.** No file was deleted or moved.

### Incubators in Al Jouf and Jazan (4 December 2026)

- **SFH-155 (Sakaka) and SFH-156 (Jazan)**, from their SIAN pages; partly verified. SIAN lists no member in Hail, Najran or Tabuk, which stays in [gaps](hub/gaps.md). 121 records in all.

### Regional incubators in the Resource Hub (4 December 2026)

- **Five incubators outside the four support-centre cities (SFH-150 to SFH-154):** Al Baha, AlUla, Abha, Taif and Yanbu, each from its page in Monsha'at's SIAN directory, with services, sectors and incubation period. Partly verified: none states admission criteria or costs. 119 records in all.

### Incubator and accelerator directory in the Resource Hub (4 December 2026)

- **SIAN (SFH-149):** Monsha'at's portal to 155 incubators, accelerators and coworking spaces, filterable by city, so founders outside the four support-centre cities can find one near them. In the "accelerator or mentor" journey. 114 records in all.

### Angel networks in the Resource Hub (4 December 2026)

- **OQAL (SFH-147)** and **Riyadh Angel Investors (SFH-148)**: two angel groups that invest in and mentor early-stage startups, each read on its own site. OQAL's acceptance criteria are recorded; RAI's page gives its thesis only. 113 records in all.
- **Badir and Biban** still do not load; they stay in [gaps](hub/gaps.md).

### Equity and arranger crowdfunding: researched, not published (4 December 2026)

- **No record added.** The CMA's list of capital market institutions has no crowdfunding field, and its FinTech permit list holds no equity crowdfunding permit, so no official page shows who runs an arranging-licensed or equity platform today. Tahaluf Capital, named in the press as the only active equity platform, has no site we could open. What was checked, and the next steps, are in the hub's [research inventory](hub/research-inventory.md) and [gaps](hub/gaps.md).

### Resource Hub rechecks (4 December 2026)

- **Wa'ed (SFH-042)** follows Aramco's own Wa'ed Ventures page, because waed.net still shows a certificate error. Aramco describes a venture capital fund with an incubation programme; the loans and seed grant the old site listed are no longer stated, so the hub and the [funding directory](02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md) no longer list them (source A267).
- **Raqamyah, Forus, Manafa and Thara** are now verified, with their conditions read from pages not opened before.
- **Count corrected:** the verification report's totals for rounds 5 and 6 missed Wa'ed's needs-recheck status. Now 100 verified, 11 partly verified, none needing recheck.

### The CMA's debt-instrument platforms, one by one (4 December 2026)

- **Six records (SFH-141 to SFH-146), 111 in all:** Rakeez and Ajdar (verified: eligibility, amounts and timing on their pages), Owais Capital, Kafaa, Arat and Safqah (partly verified: no written eligibility). Each was opened from the address on the CMA's permit list. Arat and Safqah finance real estate developers only.
- **Not published:** six permit holders whose sites showed no borrower terms, or did not load (Alamin Capital, CFC, Tarmeez, Qarar, Trh, Sahem). They stay named in SFH-140 and listed in the research inventory.

### CMA crowdfunding list in the Resource Hub (4 December 2026)

- **SFH-140, the CMA's FinTech permit holders for debt instruments:** 12 of the 47 companies on the CMA's list are permitted to run platforms where a business issues sukuk or debt instruments to investors. The record names them, links the CMA's Arabic and English lists, and says what the CMA's September 2025 framework changed. 105 records in all.
- **Still open:** each of the 12 platforms' own terms, arranging-licensed platforms and equity crowdfunding. Listed in [gaps](hub/gaps.md).

### Debt crowdfunding in the Resource Hub (4 December 2026)

- **SAMA's rules for debt crowdfunding (SFH-126):** what a platform may finance (commercial enterprises registered in the Kingdom, up to SAR 7.5 million for an SME), how long a raise and repayment may run, and what your contract must state. Added to the "funding" journey.
- **Thirteen licensed platforms (SFH-127 to SFH-139), 104 records in all:** Lendo, Raqamyah, Funding Souq, Dnaneer, Tameed, Forus, Manafa, Themar, Thara, Hala Financing, Tal Finance, Madd Plus and Himma, each read on its own site in Chrome, with the products, amounts, eligibility and fees it states, and the licence number it shows. Seven are verified; six partly verified where eligibility or prices were missing. None is presented as a recommendation.
- **Still open:** the CMA's crowdfunding licensees. Listed in [gaps](hub/gaps.md).

### Resource Hub in Arabic (4 December 2026)

- **Arabic pages for 23 records**, each opened and confirmed in Arabic, in a new optional field `url_ar`. The Arabic hub and the Arabic diagnostic report now send readers to the provider's Arabic page; the English ones keep the English page. Fifteen more records turned out to open in Arabic, or switch language on the same page; their language field now says so.
- **Not found in Arabic:** Invest Saudi, the Misk Accelerator page and Sanabil's application page. The international guides stay English.
- **Wa'ed (SFH-042)** showed a certificate error in Chrome and is set to needs recheck.
- **Builder and tests:** `url_ar` is validated (https, and the record must then list Arabic); a new test checks that each page links the right one. 62 records now have an Arabic page.

### Selling to government, checked against the new law (4 December 2026)

- **Every article the [guide](02-saudi-market-knowledge-framework/12-government-procurement/selling-to-government.md) cites was read in full** on the gazette's site (Royal Decree M/76, in force about 2 January 2027). All article numbers match.
- **Corrected:** no obligation arises before signature, but the award decision may stand in for a contract up to SAR 300,000 (Art. 52). The software case is licences, electronic programmes and website subscriptions (32/8).
- **Added:** direct purchase for training government staff (32/11); advance payments against a bank guarantee (Art. 64); the grievance periods and fees (Art. 84, 85); the transition: the 2019 law keeps the tenders issued under it, and its preference regulation stays in force while it is checked against the new law (Decision 199, A266).
- **Still open:** the new law's implementing regulations, and whether the 10% SME price preference survives that check (C44).

### Audit and QA (4 December 2026)

- **Procurement law.** A new Government Tenders and Procurement Law (Royal Decree M/76 of 27/2/1448H) was published in Umm Al-Qura on 4 September 2026; it replaces M/128 and takes effect 120 days after publication, about 2 January 2027 by our count (A266). The regulatory register (both languages), the procurement domain page, the selling-to-government guide and the ROADMAP now say so; C44 is resolved for the decree and date.
- **Resource Hub.** Three records corrected against their pages (SFH-041 TAQADAM, SFH-065 Microsoft for Startups, SFH-111 BALSAM), two moved addresses fixed (SFH-038 JADA, SFH-031 Kafalah), one score set by its anchor (SFH-060), and the language field relabelled as the language of the page read. 85 verified, 5 partly verified. Details in the hub's [verification report](hub/qa-report.md#audit-4-december-2026).
- **Sources.** Four dead links in `SOURCES.md` replaced (OWASP threat modeling, SAMA's payment companies, the Ministry of Finance's procurement page, the DSDM handbook) and one marked as no longer loading (ARIS manual).

### E-invoicing providers, regional offices, hiring and product conformity (4 December 2026)

- **Four Saudi government records (SFH-122 to SFH-125), 90 in all:** ZATCA's E-invoicing Solution Providers Directory (S4; an indicative list, not an approval, and the record says so), Monsha'at's Business Facilitation Offices at the chambers of commerce (E4; partly verified, because the service page did not show its branch list and the regional offices come from Monsha'at's own news), Jadarat, the national employment platform, and SASO's SABER product conformity platform (S1).
- **Rechecks:** The Garage (SFH-107) opened in Chrome and is verified again; its record now follows the home page (incubator, accelerator, hosted programmes, free workspace for programme companies). Jadarat and SABER, unreadable on 3 December, are now published. Badir and Biban still did not load.
- **Not published:** a crowdfunding record. SAMA's licensed-entities page lists 32 finance companies without saying which hold a debt-crowdfunding licence, while SAMA's news of July 2026 gives 78 finance companies; the CMA's September 2025 announcement links no list. The gap stays open in [gaps](hub/gaps.md).
- **Journeys:** "Start a company" adds the e-invoicing directory after ZATCA; "Accelerator or mentor" adds the facilitation offices and The Garage; "Expand" adds Jadarat; "Regulation" adds SABER.
- **Totals:** 84 verified, 6 partly verified, none needing recheck.

### Saudi sources for pricing, metrics, mentoring and dialect (4 December 2026)

- **Four Saudi government records (SFH-118 to SFH-121), 86 in all:** Monsha'at's Tool Kit of guides and templates (pricing, financial statements and ratios; B3, E5; partly verified because the guides need a login), Monsha'at's SME Support Centers and the Nawafth app (free mentoring and consultations; E4), and SDAIA's SADA Saudi-dialect speech dataset (C5; its CC BY-NC-SA 4.0 licence bars commercial use, and the record says so).
- **Journeys:** "Accelerator or mentor" now opens with the support centres and Nawafth; "Validate" adds the Tool Kit; "Build with AI" adds SADA for voice agents.
- **Gaps:** C3 and P2 still rest on international guides; dialect text test sets, mentor networks beyond Monsha'at and support outside the four centre cities remain in [gaps](hub/gaps.md). SFH-117 stays partly verified.

### Every diagnostic question now has an external resource (4 December 2026)

- **Ten new hub records (SFH-108 to SFH-117), 82 in all:** one or more for each of the eight diagnostic questions that had none. For T3, evaluating an agent (critical): Anthropic's *Define success criteria and build evaluations*, OpenAI's *Evaluation best practices* and the UK AI Security Institute's open-source *Inspect*. For C5, Arabic: KSAA's BALSAM benchmark. For P2: Nielsen Norman Group on contextual inquiry and IDEO.org's Immersion method. For C3: the Christensen Institute on Jobs to Be Done. For B3: Bessemer's AI pricing playbook. For E5: a16z's *16 Startup Metrics*. For P3 and B4: GASTAT's Labor Market Statistics, for the cost of a staff minute.
- **Coverage:** 30 of 30 questions ([coverage table](hub/coverage.md)). Nine records verified by fetch on 4 December 2026; SFH-117 partly verified (the wage figures of the latest issue were not opened). Seven of the ten are international, so Saudi sources for pricing, metrics, alternatives and observation, and Arabic dialect test sets, stay in [gaps](hub/gaps.md).
- **Journeys:** "Build a product with AI" adds evaluation and BALSAM; "Validate the idea" adds contextual inquiry, Jobs to Be Done and pricing.
- **Docs:** the [verification report](hub/qa-report.md) and [research inventory](hub/research-inventory.md) gain a round-2 section; the hub README, both READMEs and ROADMAP say 82.

### The diagnostic and the Resource Hub as one founder support loop (3 December 2026)

- **In the diagnostic report:** every recommendation now lists up to three external resources from the [Resource Hub](hub.html) beside its SAAEA tools. They come shortlist first, each with its check date, and never one that needs rechecking. For the Saudi questions with a regulatory label, only government sources appear. Each 30-day plan task cites the first one. A button opens the hub on every resource for your gaps, ordered by the report's priority. The copied and downloaded report includes them too.
- **In the hub:** a link such as `hub.html#gaps=P1,C2&stage=idea` opens a "Resources for your diagnostic gaps" view, ordered by the report's priority, with the gaps named. Every card says which diagnostic gaps it closes. Each journey names the diagnostic dimensions it serves and links to the diagnostic. A call to take the diagnostic sits at the top.
- **One mapping:** each hub record's new `gaps` field lists the diagnostic questions it helps close. The diagnostic page embeds an index built from it, so the mapping is kept only in `hub/resources.json`. A generated [coverage table](hub/coverage.md) shows each question's SAAEA tools and external resources: 22 of 30 questions are covered.
- **Checks:**
  - The build fails if a record names an unknown question or a journey names an unknown dimension.
  - It also fails if a critical question has no verified external resource and is not listed in [gaps](hub/gaps.md). T3, evaluating an agent, is listed there.
  - `tests/test_hub.py` gains five tests: the mapping, the report's selection rules, the coverage rule, the page wiring, and the Markdown report with and without the index.
  - Checked in Chromium at 1280 and 390 px: the report shows the external resources; its hub link opens the gaps view with 6 resources for the "idea" scenario; clearing it restores all 72; no errors or overflow.
- **"I used this" form:** a new question asks how you got to the resource: from the diagnostic's report, from the hub, or elsewhere.
- **Limits.** The mapping is one person's judgement. No founder has used the loop.

### Saudi Founder Resource Hub (3 December 2026)

- **New: [`hub.html`](hub.html) (Arabic, right-to-left) and [`hub.en.html`](hub.en.html).** 72 external resources a founder in Saudi Arabia can act on, in nine categories (establishment; market intelligence; validation; funding; accelerators and support; operations; AI; IP, contracts, security and data; talent), 60 Saudi and 12 international. Each card gives the problem it solves, how to use it, eligibility, cost, prerequisites and language as the provider states them, the date and method of the last check, the related SAAEA resources, and a priority score. Search and filters by category, stage, audience, cost, scope, freshness and priority; filters can be shared as a link; every card is in the HTML, so the page reads without JavaScript.
- **Eight founder journeys** (start a company, validate an idea, find funding, understand Saudi regulation, find first customers, build an AI product, find an accelerator or mentor, expand a business), each ordering the resources with a reason and linking the SAAEA guides, templates, agents and calculators to use with them.
- **Verified at source.** 53 records were opened on 3 December 2026 (33 in a browser, because most government sites refuse automated reading, and 20 by automated fetch); 19 are carried from the funding directory with its own dates, and the build fails if the two drift. 68 verified, 3 partly verified, 1 needing recheck. **No record says a programme is taking applications**: the field defaults to "not stated" and only accepts "open" with the date someone saw it.
- **[Evaluation framework](hub/README.md):** seven criteria (credibility, usefulness, relevance, accessibility, freshness, ease, impact), 1 to 3 each with published anchors; 17 records make the shortlist (19 of 21 or more).
- **Also in [`hub/`](hub/README.md):** the records ([`resources.json`](hub/resources.json)) and journeys, a generated one-page [catalogue](hub/catalogue.md), the [research inventory](hub/research-inventory.md) with the 13 candidates not published and why, the [verification report](hub/qa-report.md), the [maintenance policy](hub/maintenance.md) and the [gaps](hub/gaps.md).
- **`tools/build_hub.py`** validates every record and journey and builds the pages; `--due` lists records due for review. CI and `make check` run `--check`; the weekly link workflow now covers every hub address and prints the due list. **`tests/test_hub.py` (11 tests).**
- **Linked from** both landing pages, the static pages' top bar, both READMEs, START-HERE, the guides index, the resource directory and the sitemap.
- **Limits.** One person chose the resources and set the scores. No founder has used the hub and no provider has confirmed its record. Most records were read in one language only.

### ROADMAP: the diagnostic and the Resource Hub as one founder support loop (3 December 2026)

- On the owner's direction, the [roadmap](ROADMAP.md#the-founder-support-loop-the-diagnostic-and-the-resource-hub-together) makes the readiness diagnostic and the Resource Hub work together as part of the strategic positioning: the diagnostic identifies a founder's gaps, and the hub identifies the external resources and SAAEA tools that address them. The plan: one gap vocabulary (the diagnostic's 30 question IDs on every hub record), external resources in the report, a "for your gaps" view in the hub, aligned stages, and a coverage check in CI. It is the first item of Horizon 2 and is not built yet.

### Usage fields for the founder agents and the runnable templates (3 December 2026)

- **[Founder agents](02-saudi-market-knowledge-framework/founder-agents/README.md#استخدم-كل-وكيل-وحدك--use-each-agent-on-its-own):** a table giving, for each of the twelve agents, what to bring, what you leave with, and a planning estimate of the first session, taken from each definition's own steps.
- **[Runnable templates](05-agentic-ai-lab/agent-templates/workflows/README.md#استخدم-كل-قالب-وحدك--use-each-template-on-its-own):** what all five need (n8n, Node.js 22.22, the webhook token, no model key), and for each what to bring, what it enforces for you, and a first-run estimate.
- The Course 2 labs already stated what they need, their time and their result, so they are unchanged. Horizon 2's usage-fields item is done.
- **Limits.** The times are the designer's estimates, not measured with users. No agent or template has been tried by a founder.

## v0.15 (2026-12-03)

**SAAEA as an open, Arabic-first reference, and the content freeze lifted.** The repository is repositioned from an academy defined by its cohorts to a reference useful on the first visit. Its entry points are the readiness diagnostic, five browser tools, ten question guides and a directory of 287 resources, with a static, indexable page for every Markdown file. The academy, its four courses and the twelve-week journey are kept whole as an optional guided path. Also in this release: the reference venture, the Opportunity Exchange format and the Venture Challenge documents, the venture journey with its gates and the impact ledger, the online-store recipe and the pilot zero protocol. The plan first set for v0.15, a shadow run in a real store, moved to Horizon 3 because no store has been chosen.

**Still true: nothing has been tried with users or a business, no specialist has reviewed anything, no course has been piloted, and every row of the impact ledger is zero.**

### ROADMAP and README rebuilt on the new positioning; the content freeze lifted (3 December 2026)

- **[ROADMAP](ROADMAP.md)** is now organized by the four horizons (repositioning: done; utility and adoption: in progress; validation and partnerships: not started; ecosystem maturity: later). Each horizon says what is done, what comes next in order, what it waits on, and what is not attempted yet. A full Arabic section opens the page. The release table is kept as written under "Release history", with a v0.15 row; the plans it held for after v0.14 (the first real store and cohort, sector packs, course pilots, the remaining site checks) now sit under the horizons. The Arabic release history is kept, folded. [`ecosystem/roadmap.md`](ecosystem/roadmap.md) keeps the detailed horizon cards, with their statuses updated.
- **The content freeze is lifted,** on the owner's decision. The repositioning removed its premise, that the initiative's value depends on a cohort, and the cohort it waited for has no date. A [content policy](ROADMAP.md#content-policy-from-v015) replaces it: new content must answer a real question or a listed gap, carry its source, check date and evidence level, link rather than duplicate, be reachable from the directory, and pass `make check`. Corrections and restoring removed items come first. The freeze's record stays in the roadmap under its old heading, so earlier links still resolve. The methodology library's 39 waiting names may be written one at a time; the `frozen-content` label is retired (no issue carried it).
- **[README](README.md) and [README.en](README.en.md)** now open with the descriptor and a "Start here" table of the four entry points, then all ten guides by need. The inventory is set out as the eight pillars, each with its readiness. The journey and the four courses move together under "The guided path", marked optional. A section on measurement states the numbers as they are (the first traffic record; no user report, review or pilot). The eight principles condense the initiative's seven and keep the two agent-engineering principles from before. "Four components" is no longer used: the Exchange and the Challenge are named in pillar 8, marked as not started.
- **Pages that mentioned the freeze** now point to the content policy: the knowledge framework and case-study indexes, the reference venture, which records that it shipped in v0.15, and the Venture Challenge, whose cohort report no longer lifts anything. `CITATION.cff` moves to 0.15 with the new descriptor.
- **Limits.** The policy is a set of rules applied at review, not a check in CI. Lifting the freeze adds no content by itself.

### Saudi Startup Readiness Diagnostic (3 December 2026)

- **New: [`diagnostic.html`](diagnostic.html) (Arabic, right-to-left) and [`diagnostic.en.html`](diagnostic.en.html).** Thirty questions across six dimensions (problem and market validation, customer and value proposition, business model, product and technology, Saudi market readiness, execution and growth), for four stages (validating an idea, preparing an MVP, launched with first customers, an operating business adding an AI service). Each answer is one of four evidence levels, or "I don't know". The report gives each dimension's status and maturity, the critical gaps for the stage, prioritized recommendations with the current and target level and the resources to use, a 30-day plan in four weeks, and the Saudi considerations with their labels. It can be copied, downloaded as Markdown, printed, or shared as a link that carries only answer digits. No sign-up, no server, no AI service; nothing is sent or stored.
- **One model, one engine.** [`diagnostic/model.json`](diagnostic/model.json) holds the dimensions, stages, questions, levels, expectations, weights, effort estimates, Saudi labels and links to 83 existing resources (guides, templates, browser tools, lessons, labs, framework pages); nothing new is taught. `assets/site/ssrd-core.js` scores deterministically; `assets/site/ssrd.js` draws the form and report. `tools/build_diagnostic.py` validates the model (every resource exists, four levels in both languages, every Saudi question labelled with a note) and builds both pages and [`diagnostic/questions.md`](diagnostic/questions.md), the whole model in readable form; CI and `make check` run it with `--check`.
- **Saudi labels:** verified requirement (a binding instrument confirmed in the regulatory register), official source awaiting professional review, general guidance, needs a professional. Notes quote only what the framework pages record, with their status; the VAT thresholds quoted are tested against the tax page.
- **[Methodology](diagnostic/README.md):** the levels, the stage expectations and where they come from (the journey's gates), every scoring rule, the plan algorithm (validate, then model and rules, then build and sell), the labels, the limits and privacy. There is no single overall score, by design.
- **[Three invented scenarios](diagnostic/scenarios.json)** load from the page: a founder validating an idea, a founder preparing an MVP, a dental clinic adding a booking agent.
- **`tests/test_diagnostic.py` (19 tests):** the model, the published scoring rules, plan constraints (four weeks, at most five days each, validation before building, nothing lost), determinism, each scenario's report, the answers link, the Markdown report in both languages, page wiring, no network or storage calls, and links from the landing pages, tools page, guides and sitemap. Checked in a browser: no console errors, no WCAG 2 A/AA violations reported by axe-core on either page, no horizontal overflow at 390 px.
- **Linked from** both landing pages (hero button and first card), the static pages' top bar, the tools page, the guides index, README, README.en, START-HERE, the directory (new type "browser tool") and the sitemap.
- **Limits.** Weights, expectations and effort estimates are the designer's and uncalibrated; no founder has used it; no specialist has reviewed its regulatory questions. It is a self-assessment, not an investment decision, a regulatory approval or a guarantee.

### Credibility round: twins reconciled and guarded, check dates shown and filterable (3 December 2026)

- **The 13 framework pages with an Arabic twin were compared** on source references, table rows, every figure row by row, links and the review date. They agreed except in one page: the Arabic [startup ecosystem directory](02-saudi-market-knowledge-framework/06-funding-investment/startup-ecosystem.ar.md) still carried the 16 November review date and an older NTDP row. Its header now gives 20 November 2026 and the verified-only rule with its link to what was removed, and the NTDP row matches the English (fifteen support products, a link to the funding directory). Three rows of the Arabic [regulatory register](02-saudi-market-knowledge-framework/regulatory-register.ar.md) now write their figures as digits (the 13th edition, the 15-day rule, the SAR 500,000 and 1,000,000 fines), with the same meaning.
- **New: [`tools/check_twins.py`](tools/check_twins.py)** fails if a pair stops agreeing on any of those five points; it runs in CI and `make check`. It cannot see a sentence reworded in one language only.
- **Check dates reach the reader.** Every framework and lab page that states when its sources were last checked in full now shows that date on its readiness line ("آخر تحقق شامل من المصادر"). The directory shows it on each resource and filters by it: has a date, checked within 90 days, older than 90 days; the age is worked out in the browser, so the page does not go stale. 
- **`tests/test_twins_and_dates.py` (5 tests).**
- **Limits.** The comparison is mechanical; no bilingual specialist has read the pairs side by side. A date is the page's own statement of when it was checked, not a new check.

### Useful on the first visit: browser tools, "Start today", readiness and feedback on every page (3 December 2026)

- **New: [`tools.html`](tools.html), five tools that run in the browser** with no sign-up or install: the AI opportunity assessment (toolkit template 2, with its stop checks and the "is it an agent at all?" step), cost per resolved task, the customer's return, the first-customers funnel and dilution across rounds. The arithmetic is in `assets/site/tools-core.js`, a port of the four Python calculators; nothing typed is sent or stored. Results can be copied or printed. The catalogue now opens each calculator in the browser instead of a `.py` file on GitHub, and the directory lists the page as a new type, "browser tool".
- **`tests/test_browser_tools.py` (8 tests):** runs `tools-core.js` under Node on the same inputs as each script's `compute()` and compares every figure, checks the scorer's weights against the table in template 2, and fails if the tools' code makes a request or uses storage.
- **"Start today" in all ten question guides:** three steps for one sitting of about an hour, each ending in a named output (for example, a chosen candidate with its weakest criterion and three interview requests sent). The guides' calculator links now open the browser tools. The landing pages gain a "Get a result today" section with five journeys (validate an idea, find where an agent helps a business, run a first agent, know the Saudi rules that apply, reach first customers) and the tools.
- **Every static page now opens with a readiness line** (its evidence level from the catalogue, what that level means, "not reviewed by a specialist" and "not tried with users", and for framework pages a reminder to check the source and verification date) **and closes with feedback links** that open prefilled GitHub issues: "I used it", "something stopped me", "wrong or outdated", and for framework, toolkit, lab and reference-venture pages "I am a specialist and can review it". No account on the site, no tracking.
- **New issue forms:** [`used-this.yml`](.github/ISSUE_TEMPLATE/used-this.yml) (level 2 of the impact model, self-reported, with a privacy confirmation) and [`expert-review.yml`](.github/ISSUE_TEMPLATE/expert-review.yml).
- **New: [specialist review programme](ecosystem/expert-review.md):** what a reviewer is asked for, what a recorded review does and does not mean, five steps, a priority list of eight pages ordered by the harm an error could do, and an empty register.
- **New: [adoption kit](08-community/adoption-kit.md):** three rules (claim nothing that has not happened, ask for a result, reach named people), who to reach first, ready Arabic messages for a founder, an SME owner, an incubator, a specialist and a public post, a 90-minute session for entrepreneurship centres built only from the guides' "Start today" steps, and how success is counted level by level.
- **New: [`tools/record_traffic.py`](tools/record_traffic.py)** records GitHub traffic in [`impact/traffic.csv`](impact/traffic.csv) and [`impact/referrers.csv`](impact/referrers.csv), keeping old days since GitHub holds only 14. **First recording:** 295 repository page views from 42 daily-unique visitors, 19 November to 2 December 2026, including the maintainer's own; clones are mostly automated and not read as reach. `tests/test_traffic.py` (3 tests).
- **Toolkit README:** a table giving, for each of the fourteen templates, what you need first, what you get, a planning estimate of the time, and its browser tool.
- **Freeze:** no lesson, deck, quiz, card, case or framework page; no version number. The guides' new sections route to existing resources.
- **Limits.** No user has tried any of this. The time estimates are the designer's, not measured. The 13 `.md`/`.ar.md` framework twins are not yet reconciled, and verification dates are not yet filterable in the directory. No specialist has reviewed anything.

### A static page for every Markdown file (3 December 2026)

- **New: `pages/`**, 499 static pages, one per Markdown file, built by `tools/build_pages.py`. They render with the reader's own parser (`marked`, vendored) under Node via `tools/render_markdown.js`, and are dressed as the reader dresses them: GitHub-style heading anchors, per-block direction, scrollable tables, right-to-left Arabic code blocks. Each page has its own title, description, canonical URL, `Article` and `BreadcrumbList` structured data, breadcrumbs, top bar and title search (`assets/site/page.css`, `assets/site/page.js`).
- **Links:** the landing pages, the directory (`catalog/catalog.json`) and `sitemap.xml` now link to the static pages. `read.html?p=` forwards to them, so every link shared earlier keeps working; `&live=1` renders from the repository as before.
- **Checks:** `tests/test_pages.py` (5 tests) fails if a page is missing, stale or orphaned, if any of about 12,600 links or anchors in the pages does not resolve, or if a page runs any script except the search box. `make check` and CI run `tools/build_pages.py --check`. The pages are marked `linguist-generated`.
- **Contributors:** after editing Markdown, run `python3 tools/build_pages.py` (Node 18 or newer), or say in the pull request that you could not and a maintainer will.
- **Limits.** Search engines have not indexed anything yet; the sitemap still has to be submitted from the owner's Search Console and Bing accounts. The pages add about 9.5 MB to the repository.

### Repositioning: from an academy that runs a programme to an open reference (3 December 2026)

- **Identity.** The name, acronym, repository and licences are unchanged. The descriptor becomes "an open, Arabic-first reference for building agentic AI businesses in Saudi Arabia". New mission, vision, seven principles, eight pillars and the academy's new place (the 12-week journey is an optional guided path; a cohort is an activation mechanism, not the product): [`ecosystem/README.md`](ecosystem/README.md).
- **Landing pages rebuilt around intent** (`tools/build_site.py`, `tools/site_bodies.py`): what you can do here, who you are, the eight pillars, Saudi market knowledge given its own prominent section, build and experiment, learn, cases and opportunities, contribute, and evidence. Every former section is kept: the four courses, the videos, all 29 decks, readiness, companion repositories. The hero no longer counts the journey or shows "0 paying customers"; that figure moved to a five-level impact table where every unmeasured level says so.
- **New: resource catalog and directory.** `tools/build_catalog.py` finds 285 resources on disk by rule and writes `catalog/catalog.json`, `explore.html` and `explore.en.html`: filters by question, role, pillar, type, stage and evidence level, with search in both languages and shareable filter links (`explore.html?aud=sme`). No server and no account.
- **New: ten question guides** in [`guides/`](guides/README.md), each routing a practical question to existing resources and stating what is untested, with an English summary; and a [knowledge base](knowledge/README.md) that regroups the 28 lessons under nine topics (generated).
- **New: governance pages** in `ecosystem/`: content architecture and complete inventory, a [migration record](ecosystem/migration.md) (nothing moved, renamed or deleted; no redirects needed), evidence levels and content lifecycle, a five-level impact model that does not depend on a cohort, a discoverability plan, and four horizons.
- **Search:** `sitemap.xml` (generated), `ItemList` structured data for the guides, rewritten titles and descriptions. Pre-rendering the Markdown pages for search engines is recorded as the main Horizon 2 task.
- **Reader:** the top bar now leads with the guides, the directory, the Saudi framework and the library.
- **`tests/test_catalog.py`:** fails if a counted asset goes missing, if a resource claims an evidence level nothing has reached, if a guide or hub link breaks, or if the generated pages are stale. `tools/check_repo.py` and the landing-page test now check a link with a query string against the file it names.
- **README, README.en, START-HERE, ROADMAP:** openings lead with "start from your question"; the journey is kept, reframed as optional; the freeze admits the navigation pages.
- **Freeze and version:** no lesson, deck, quiz, card, case or framework page; no version number.
- **Limits.** No user has tried the guides or the directory. Pages are still rendered from Markdown in the browser, so search engines see little of them until Horizon 2. Nothing in the repository is above "technically tested".

### Venture Challenge: operating model, selection rubric, application form and host agreement sheet (2 December 2026)

- **New: [`challenge/`](challenge/README.md).** The first cohort in public form, on the journey's existing gates (no second path, no new gate): sixteen steps, each placed on a journey week or gate. Steps 1 to 13 follow the framework supplied for the Challenge; **steps 14 to 16 (introductions to buyers and investors for Gate 3 passers only, the day-180 follow-up, a cohort report that includes everyone admitted) are a completion**, because the source text stopped at step 13, and are labelled as such.
- **[Selection rubric](challenge/selection-rubric.md):** two eligibility conditions (nine hours a week; a named business that might host), five criteria weighted to a maximum of 18, admission at 9 or more up to twelve, scoring by two reviewers working alone and blind to names and employers, counts published with the cut-off. It scores access, time, record of finishing and willingness to stop on evidence, not certificates or the appeal of the idea. **Applied to no applicant;** the weights are the designer's.
- **[Host agreement sheet](challenge/host-agreement-sheet.md):** Gate 1 requires a signed one-page host agreement and no template existed. It is a list of what to agree, filled and signed outside the repository, built on section 9 of the pilot zero protocol. **Not a contract and not reviewed by a lawyer.**
- **[Application form](.github/ISSUE_TEMPLATE/challenge-application.md)** shows what will be asked, with a warning that applications are not open and a public issue must hold no names.
- **`tests/test_challenge.py`: 8 tests** (the rubric adds up, the 16 steps are numbered once, the gate links resolve, the cohort size agrees with the ledger's target). Both READMEs and the journey page link the Challenge and say it is not open.
- **Freeze:** admitted under "what a first cohort needs"; no lesson, deck, quiz, card or case page; no version number.
- **Limits.** Nothing is open: no lead, reviewer, host business, mentor or applicant exists, no store is chosen for pilot zero, and no lawyer has reviewed the data agreement. 2027 dates are estimates. The rubric has no comparison cohort.

### Opportunity Exchange: a registry format and a validator (2 December 2026)

- **New: [`opportunities/`](opportunities/README.md)**, a registry of operational problems from Saudi businesses in one record format. One JSON file per opportunity; sixteen content fields (industry and function, problem, current process, limitations, frequency, impact band, candidate application, integrations, data availability and sensitivity, oversight, security and regulatory notes, buyer, pilot scope, validation, classification) plus identity, consent and status history. **No server, accounts or payments.**
- **Three confidentiality tiers, two of them in the repository.** `public` and `anonymized` records need written, dated consent; a `confidential` record is refused outright and a `confidential-pointer` (id, sector, status) stands in for it, the problem staying outside GitHub. A withdrawn record is cut down to id, status and dates.
- **Eleven statuses, one step at a time:** SUBMITTED, SCREENING, VALIDATED, AVAILABLE, MATCHED, IN_DEVELOPMENT, PILOTING, RESOLVED, REJECTED, WITHDRAWN, ARCHIVED. VALIDATED and later need two distinct reviewers, an evidence item a reviewer has seen, and impact marked seen; MATCHED and later need a signed host agreement.
- **`tools/check_opportunities.py`** (standard library only, in `make check` and CI) refuses a confidential record, emails, digit runs of nine or more, IBANs, missing consent, skipped statuses and missing evidence, and in anonymized records exact SAR amounts and links. Business names can be refused through a private list kept outside the repository (`SAAEA_OPP_DENYLIST`). **`tests/test_opportunities.py`: 18 tests**, including one that fails if the validator and the page disagree on a field or status.
- **Impact ledger:** three new columns (`opportunity_id`, `opportunity_status`, `source`) so a participant's row points at the record they worked on. Both READMEs name the four components and say that the Exchange and the Challenge have not started.
- **Freeze:** admitted under "what a first cohort needs"; no lesson, deck, quiz, card or case page added; no version number.
- **Limits.** The registry is empty: no business has submitted an opportunity, no reviewer has used the format and no builder has been matched. The evidence floor counts items, not their quality, and a human must read every record before it is merged. The scan cannot recognise a business described without its name. The data-handling terms of a match are not reviewed by a lawyer.

### A reference venture for the first sector: an order operations agent for a Saudi SME (30 November 2026)

- **New: [`06-case-studies/reference-ventures/saudi-sme-order-operations/`](06-case-studies/reference-ventures/saudi-sme-order-operations/README.md)**, one complete venture built on the invented store already in the lab dataset, used as the first cohort's capstone. Seven components: opportunity and validation (six synthetic interviews, two of them against the idea; an evidence register in three classes; an opportunity score that falls from 80 to 40 of 115 when only real evidence counts); architecture with Mermaid diagrams; a runnable agent; an evaluation; a business model with a calculator; a pilot blueprint that starts with an offline stage; and a four-milestone capstone mapped to the four courses and the journey's gates.
- **The agent (`order_ops/`, standard library only, Python 3.9 or newer, no key):** Arabic (Modern Standard and Saudi dialect) and English; intent by deterministic rules, or an optional chat-completions endpoint that can add a hand-over and never remove one; order lookup scoped to the verified sender; delivery status; return eligibility against the store's written policy, with eligible returns queued for a named returns officer; hand-over to staff for anything consequential; four tool levels and a schema per argument enforced in one executor; approvals that are attributable (each staff member's own token), explicit and tied to the audit log; a hash-chained audit log with identifiers masked and a keyed pseudonym in place of the sender's number; shadow, assisted and supervised modes; a stop switch; one writer per state folder; a command line with `demo`, `data`, `ask --trace`, `trace`, `approvals`, `handoffs`, `audit`; a token-protected local HTTP API; and an offline replay (`order_ops.replay`) that writes the log the existing `tools/shadow_report.py` reads.
- **Pre-merge audit, the same day.** 51 extended scenarios and 303 invariance checks were written before any fix and run on the code as first submitted: **22 of 51, and 19 violations.** No run produced an unauthorized action or showed another customer's order, but the audit found and fixed, each with a test: the sender's full mobile number inside the session id in every audit event; an unexpected error that crashed instead of handing over; no protection against two processes on one state folder or a torn log line; an approver's name taken from the request body; an approval item that would run from the state file alone; extra and malformed tool arguments accepted; years and prices read as order numbers; words matched inside other words (a grinder's price answered with the grinding policy); double spaces defeating the rules; store data written into the reply code. The findings table is in [`VERIFICATION.md`](06-case-studies/reference-ventures/saudi-sme-order-operations/VERIFICATION.md).
- **Evaluation now:** 88 of 88 core scenarios (first run 86), 51 of 51 extended, 0 of 303 invariance violations, zero unauthorized actions. **A frozen probe of twenty messages written after the fixes: 12 pass, and 5 are answered where they should be handed over**; it is reported as it fell. Outcome agreement on the store dataset's 85 messages stays at 80, with two wording gaps left unfixed on purpose. **132 tests** in five files (unit, integration, security, regression, acceptance).
- **Unit economics** (`4-business/unit_economics.py`) feed the toolkit's `cost_per_resolved_task.py` and `buyer_return.py` unchanged. The audit separated the share of messages the agent is meant to answer from the share it actually resolves, and charged for failed attempts. **The base-case projection fell from SAR 324 to SAR 76 a month for the store (3%), with break-even at an 80% success rate, and the calculator now prints its own verdict: a weak case.** Three named scenarios, a one-way sensitivity table and the formulas are on the page.
- **Pilot:** stage zero (Route A) with nine steps, five safeguards and go/no-go criteria fixed in `5-pilot/route-a-criteria.json` before any store's data is seen. No WhatsApp, Salla or Zid integration is built.
- **Freeze:** admitted under "what a first cohort needs"; no lesson, deck, quiz, card or case page added; no version number. Linked from the case-study index, the start page, both READMEs, the journey, the learning pathways and the courses page.
- **Limits.** Everything commercial is invented and labelled. No real store, channel, language model, learner or second reader was involved. One author wrote the rules, every scenario and the probe.

### Pilot zero made ready: adapter rules with tests, the order-number rule, and a protocol (26 November 2026)

- **`tools/store_adapter.py`**: the deterministic front of the online-store recipe, standard library only. It checks the channel's webhook signature on the raw body and answers the endpoint verification; checks Salla's signature and Zid's Basic credentials; drops a message id it has seen, keeping ids for eight days against a seven-day retry; reads a text message out of the channel's payload and ignores status notifications; finds the order number a customer typed, in Arabic-Indic digits too, without mistaking a mobile number for one; and passes an order on only when the sender's mobile is the one on the order. It sends nothing and writes nothing. **`tests/test_store_adapter.py`: 22 tests.**
- **What that is and is not.** Implemented and tested locally, on payloads built from the documentation. **Not verified with any provider:** nothing here contacted WhatsApp, Salla or Zid. Not wired into the n8n template; the order lookup is described as a request and never sent; token refresh is not written. The recipe now opens with a table that gives every capability one of three states: verified with the provider (none), tested locally, not verified.
- **Order numbers.** Both platforms have more than one identifier per order and neither says which the customer sees (Salla: `id`, `reference_id`; Zid: `id`, `invoice_number`, `code`). The rule in code: never call a by-id path with what a customer typed; look up through the list endpoint (`reference_id` on Salla, `search_term` on Zid); accept a hit only when one of its identifiers equals the typed value exactly and it is alone; then match the mobile. A number the rule does not recognise is handed to staff. Which number a customer's confirmation shows stays open until a real store answers it.
- **`03-courses/validation/pilot-zero.md`**: a protocol for one template in one real store for ten working days. Two routes (exported messages first, a live connection after); eleven local test cases that run today, ten provider cases of which **none has been run**, five measures on real messages; acceptance criteria set with the owner before any result is seen, with zero tolerance for an order shown to anyone but its customer; six evidence logs and what may enter the repository; a stop-and-roll-back procedure that is rehearsed and timed; and what a host agreement covers.
- **English landing page** brought in line with the Arabic one: it says there are no paying customers yet and links the session plan. Both pages were viewed at phone width (390 px) and desktop width in headless Chrome.
- **Sources A263 to A265.**
- **Limits.** No store has agreed, no pilot has run, and no lawyer has reviewed the host agreement or the data questions. The order-number examples in the tests are invented: no real customer message has been seen. The acceptance numbers are a starting point.

### Cohort-ready: the landing pages, a first integration recipe and a twelve-session plan (26 November 2026)

- **Both landing pages lead with the journey and the ledger.** `tools/build_site.py`: the six content counters under the banner give way to the journey in numbers (twelve weeks, four stages, three gates, and zero paying customers so far, said as it is); a new first section shows the four stages and links the gates, the ledger and the session plan; the section links and the lead paragraph follow. The courses, decks and everything else on the pages are unchanged.
- **First integration recipe: an online store** (`05-agentic-ai-lab/agent-templates/workflows/recipes/online-store.md`). What template 1 needs from outside (an inbound message, one order looked up read-only, a reply that is switched off in shadow mode) and what the providers' own documentation says about each: the WhatsApp Business Platform for the channel, Salla and Zid for the store. **Providers are named for the first time**, which settles the question left open in v0.13; naming is not endorsement, and the recipe says so.
- **What the documentation does not settle is listed beside what it says:** whether the order number a customer types is the API's order id on either platform; Salla's base URL and its "Token" strategy; any signature or retry policy for Zid's webhooks; the inbound message payload, pricing and model-use terms for the channel. Five questions for a lawyer close the page.
- **Twelve-session plan** (`journey/session-plan.md`), derived from the instructor kit's thirty sessions, which stay as they are. One three-hour session a week: evidence first, a short concept, a ninety-minute workshop on the participant's own venture, a commitment. Thirty-six classroom hours instead of ninety. Week 10 is a session with a lawyer and an accountant.
- **Sources A254 to A262**, each from the provider's page.
- **Limits.** The recipe was **not run with any provider**, and the adapter it describes is not built: its first run belongs in a real store in shadow mode. The nine source pages were read by an automated reader answering set questions, not in full by a person; each row says so. The session plan has not been tried with a cohort. The landing pages were viewed in headless Chrome at desktop width only.

### The venture journey and the impact ledger (26 November 2026)

- **New section `journey/`**: the Academy's main path. Twelve weeks in four stages (find, build, sell, operate), with three gates passed on evidence and a day-180 follow-up; three routes (founder low-code, founder developer, adopter); four graduation levels, one of them a documented no-go. Six pages: the journey, one per stage with its week-by-week table, and the gates with their criteria and evidence. **No lesson, lab or template was moved or rewritten:** each week links to the existing material.
- **What is new in substance:** a price question in the week 3 interviews, so that willingness to pay is tested before anything is built; pricing and the paid pilot (lessons 3.2, 3.3, 3.6) read in stage 1; lessons 3.4 and 3.7 used as questions for a session with a lawyer and an accountant; funding and the pitch (4.5, 4.6) left to ventures that have a paying customer; lesson 2.7 optional.
- **New section `impact/`**: the ledger the Academy is now measured by, with its rules (evidence or "claimed", dropouts published, revenue in bands, no names without consent) and `ledger.csv`, which has its columns and no rows. **Every number is zero.** The planning targets for a first cohort of twelve are hypotheses, from no benchmark.
- **Both READMEs and the start page lead with the journey and the ledger**; the content counts follow as what the journey draws on. The methodology library, the case studies and the knowledge framework each open with "reference, not the main path". Three issue templates: friction report, host a pilot, outcome report.
- **Limits.** No participant has taken the journey, and no gate has been applied to anyone; the gate numbers (eight interviews, five working days in shadow mode) are a starting point. The first sector, online stores, rests on templates that have not yet met a real channel or a real business. The Pages landing pages are not changed in this entry.

## v0.14 (2026-11-26)

An HTTP runner with an audit log, a code-side check for a second request in template 1, a third local-model run, a four-video series, and a methodology library of 86 cards. **This is the last content release before a first cohort.**

**Still true: no course has been piloted, and no lawyer or tax adviser has reviewed the framework. Nothing in this release was tried with a business or with learners.**

### Content freeze (26 November 2026)

- **Decided by the owner after a strategic review of the whole repository.** In eleven days the Academy reached four written courses, twelve framework domains, twelve founder agents, five runnable templates and 86 library cards. It has not yet been used by one founder. What it lacks is people, not pages.
- **What stops.** New lessons, decks, quizzes, library cards, methodology agents, case and venture pages, framework restorations, funding-directory entries and synthetic model runs. The methodology library closes at 86 cards; the 39 names still waiting stay listed and unwritten.
- **What continues.** Corrections to anything wrong; the pieces a first cohort needs (a one-page journey, three evidence gates, an impact ledger, one integration recipe); and changes that a real participant or a real business shows to be needed.
- **What comes next.** One template run in shadow mode in a real online store, then a cohort of twelve builders after Eid al-Fitr 2027. Details in the [roadmap](ROADMAP.md).

### Methodology library: Data Lifecycle card (26 November 2026)

- **One card and one diagram.** Data Lifecycle, held back in the sixth batch because a secondary explainer named the stages only in an image. NDMO's standards (v1.5) were then read and name them in their text: creation, storage, movement, usage, retirement (p. 9). The card adds a question for each stage and a per-dataset table; the diagram is the library's fifteenth. 86 cards; 39 names wait.
- **Source A253**, from the standards themselves: the sentence naming the stages, the storage and retention policy control (DO.2.1, p. 57) and the document retention and disposal control (DCM.4.2, p. 69). Destruction reaching recipients and backups rests on A50.
- **Limits.** The standards name the stages and do not define them; the definitions, the Arabic stage names and the questions are the Academy's and are labelled so. The document says "retirement" in one place and "disposal" in another. It binds government entities and their business partners handling government data, not every startup; the card says so. Not tried with a learner.

### Methodology library, sixth batch: requirements, data and software engineering (26 November 2026)

- **Nineteen cards.** Requirements and design: Use Case Diagram, Activity Diagram, State Machine Diagram, Component and Deployment Diagrams, C4 Model, Software Requirements Specification, Architecture Decision Records. Data: Dimensional Modeling, Data Governance Framework, Data Classification, Data Protection Impact Assessment. Software engineering: Test-Driven Development, Agentic Coding, Prompt Engineering, Code Review, Semantic Versioning, Observability, Site Reliability Engineering, MLOps / LLMOps. The library has 85 cards and lists 40 more by name.
- **Four diagrams**, drawn by `tools/build_diagrams.py` from the same specification file: a use case diagram, an activity diagram, a state machine and a C4 system context diagram. Fourteen in all; each is the library's own drawing.
- **Merged.** System Context Diagram into the C4 card; Component and Deployment diagrams into one card; Software Architecture into the decision-records and C4 cards; Data Modeling and Database Schema into the existing entity-relationship card; Data Pipeline Diagram into the existing data flow card. **Dropped:** "Modern Data Architecture", a general label with no source of its own.
- **Held back for want of a source.** Data Lifecycle: the page opened says the national standards describe five stages and names them only in an image.
- **Sources A234 to A252, each from the fetched page, with what the page did not say.**
- **The three Saudi data cards were re-verified against the primary texts the same day and corrected.** Data governance: NDMO's standards v1.5 read (15 domains, 77 controls, 191 specifications; binding on government entities, extending to business partners handling government data). Data classification: SDAIA's Data Classification Policy (Version 1, 5 May 2020) read; the card's steps now follow the policy's six, and the Restricted sub-categories A to C are added. The third level is "Restricted" in the policy and "Confidential" in the standards, «مقيّد» in both; the card says so. Impact assessment: Law Art. 22 and Regulation Art. 25 read on SDAIA's platform and in Umm Al-Qura; the card now uses the regulation's term «تقويم الأثر», gives the four cases as written (the earlier secondary summary had dropped "on a large scale or repeatedly"), and builds its template on the eight minimum elements. Still open and stated on the cards: the Arabic classification policy and its reported 2021 second edition were not read; the October 2026 draft amendments to the regulation were not read and no adoption was found. The state machine card rests on a Wikipedia article because the teaching page could not be opened. The requirements card names ISO/IEC/IEEE 29148:2018 from its catalogue page; the standard was not read.
- **Limits.** Three cards cite a vendor on its own subject (Anthropic twice, Google Cloud), marked as such; the Academy recommends no tool. The "LLMOps" half of the MLOps card and the idea of versioning prompts and models with code are the Academy's, labelled so. The impact-assessment template is not an official form and the card is not legal advice. No card tried with a learner.

### Methodology library, fifth batch: venture formation and product management (26 November 2026)

- **Sixteen cards.** Venture: Disciplined Entrepreneurship, Customer Development, Effectuation, OKRs, Balanced Scorecard, Pre-mortem, North Star Metric. Product and project: Scrum, Work Breakdown Structure, Product Roadmap, User Stories and Acceptance Criteria, RACI Matrix, MoSCoW Prioritization, RICE Scoring, Critical Path Method, BPMN. The library has 66 cards and lists 66 more by name.
- **Merged.** Build-Measure-Learn and Hypothesis-Driven Development are covered by the Lean Startup card; Risk Matrix by the agent risk register card.
- **Held back for want of a source.** Impact-Effort Matrix and AARRR Funnel stay on the waiting list: the page opened for each did not state what a card would need (NN/g's article does not define the matrix or name its quadrants; the 2007 post does not list the five stages). Recorded in the library's `not-adopted.md`.
- **Sources A218 to A233, each from the fetched page.** Where a page stopped short, the card says so and claims no more: the Disciplined Entrepreneurship card names the framework and does not list its 24 steps (the site does not, and the book was not read); the Customer Development card rests on the open introduction of Blank's article plus A189 for the term; the WBS card does not attribute the "100% rule"; the effectuation card does not name the theory's originator because the page does not. The draft's Arabic rendering of Effectuation as «التفكير الاحتمالي» is replaced by «منطق التأثير».
- **Limits.** Four definitions come from vendors writing about their own field (Atlassian twice, Amplitude, Intercom), marked as such. No card tried with a learner.

### Methodology library, fourth batch: opportunity discovery and the business model (26 November 2026)

- **Fifteen cards.** Opportunity: Empathy Map, The Mom Test, Assumption Mapping, TAM / SAM / SOM, PESTEL Analysis, Porter's Five Forces, SWOT Analysis, Value Stream Mapping, Five Whys and Fishbone Diagram, Service Blueprint. Business model: Lean Canvas, Pricing and Revenue Models, Product-Market Fit, Kano Model, Blue Ocean Strategy. The library has 50 cards and lists 85 more by name; the opportunity domain is complete.
- **Merged.** Unique Value Proposition is a section of the Lean Canvas card; Revenue Model and Pricing Models are one card, labelled as the Academy's own classification because its five-model table already lived in toolkit template 5.
- **Sources A206 to A217, each from the opened page** (fetched, not search extracts). Where a page did not say what the proposal assumed, the card says so: The Mom Test's site states no rules and the book was not read, so the card names the book and uses the Academy's own interview questions; CIPD's SWOT factsheet does not label internal and external; Andreessen's essay sets no numeric threshold for product-market fit. Two definitions rest on Wikipedia and are marked as vocabulary only.
- **Limits.** No card tried with a learner. Porter's article was read only as far as the open page shows. Blue Ocean's own tools are not reproduced. Competitive Advantage has no card yet.

### Methodology library, third batch: the practitioner tier and diagrams (26 November 2026)

- **Thirteen cards:** UML Class Diagram, Sequence Diagram, Entity Relationship Diagram, Data Flow Diagram, Swimlane Diagram, Retrieval-Augmented Generation, Model Context Protocol, Multi-Agent Orchestration, Spec-Driven Development, Technical Debt Management, CI/CD, LLM Evaluation, Threat Modeling. The library has 35 cards and lists 102 more by name. Multi-Agent Architecture and Agent Orchestration became one card.
- **`tools/build_diagrams.py`** draws the library's diagrams as SVG from one text specification (`09-methodology-library/diagrams/diagrams.json`): boxes on a grid with arrows and optional lanes, or a sequence of messages; right-to-left layout; a title, a description and Arabic alternative text in every file; standard library only. **Ten diagrams**, all illustrative: class, sequence, entity-relationship, data flow, swimlane, agent architecture, human oversight, multi-agent orchestration, RAG and MCP. The agent-architecture and human-oversight cards of the first batch now show theirs.
- **Why not Mermaid.** The site's reader loads no script from outside the repository, so a Mermaid block would show as text there. SVG files show on GitHub and on the site alike. Recorded in the library's `not-adopted.md`.
- **Checks.** The build refuses a diagram no card shows; the diagram tool refuses two nodes in one cell, an edge to a node that does not exist, and a label too long to fit between two boxes. `tests/test_library.py`: thirteen tests. Sources A197 to A205.
- **Limits.** All nine new sources were read from search extracts, not from the opened page; the UML and BPMN specifications themselves were not opened, and the cards use them for what a diagram is, not for notation rules. The diagrams are simplified teaching drawings, not standard-conformant UML or BPMN. Edges are straight lines and can cross a box in a dense layout; each diagram was looked at once in headless Chrome. GitHub's Spec Kit was not tried. No card tried with a learner.

### Methodology library, second batch: the Academy's own agent models (26 November 2026)

- **Eight cards**, each labelled as developed by the Academy and not as a standard: Agent Opportunity Assessment, Agent Business Model Canvas, Agent Capability Matrix, Agent Tool-Access Matrix, Agent Risk Register, Agent ROI Calculator (the customer's return), Agent Readiness Assessment, Shadow Mode. Five point at tools that already existed (toolkit templates 2 and 5, `buyer_return.py`, the compliance toolkit's risk register, the shadow-mode switch and report); the library now has 22 cards and lists 116 more by name.
- **Three new bilingual templates** in `09-methodology-library/templates/`, for the three models that had none: the agent capability matrix (what the task needs the agent to do, who provides each capability, and the evaluation cases that prove it), the agent tool-access matrix (every tool side by side: system, read or write, reversible, account, oversight level A to D), and the agent readiness assessment (seven yes-or-no questions answered with the customer, and where to start for each "no").
- **Merged, not duplicated.** Of the proposal's twelve "Agent" models, the architecture canvas, the evaluation canvas and the autonomy and responsibility matrices are served by the existing cards for agent architecture, agent evaluation and human oversight, whose templates were already in the toolkit, the lab and the compliance toolkit. The human-oversight card now links the oversight matrix (levels A to D) and the autonomy ladder of Module 1.1. Recorded in the library's `not-adopted.md`.
- **Checks.** The build now refuses a library template that does not say, in Arabic and English, that the Academy developed it, and one that no card uses. `tests/test_library.py`: eleven tests. Each syllabus links the new cards of its course.
- **Limits.** The three templates and the readiness questions are new and were tried with no learner and no business; the readiness assessment sends its data-protection question to the PDPL self-assessment and a legal adviser and answers nothing itself. No new outside source was read for this batch: the one external reference, OWASP's "excessive agency", is the existing A84.

### Methodology library, first batch (26 November 2026)

- **New section `09-methodology-library/`**: one standard card per framework, method or model a founder needs, in Arabic with English terms. Twelve fixed parts per card: purpose, when to use, when not to use, inputs, steps, template, an illustrative example, how an AI agent helps, output, quality criteria, source and licence, and where the Academy uses it. **Fourteen cards** in this batch, the essential tier: Design Thinking, Jobs to Be Done, Value Proposition Canvas, Business Model Canvas, Lean Startup, MVP, Customer Journey Map, Kanban, AI Agent Architecture, Agent Workflow, Human-in-the-Loop, Agent Evaluation, Unit Economics, Go-to-Market. **126 more are listed by name** and are written in batches.
- **`library.html`**, a page that filters the cards by course stage, tier, type, domain and origin, with a search box; linked from both landing pages. Each of the four syllabi links the cards its course leans on.
- **`tools/build_library.py`** builds the index and the page from `library.json` and refuses a widely known model with no source in section A of `SOURCES.md`, a card with a missing part, a `used_in` path that does not exist, and an Academy model that does not say it is one. `tests/test_library.py`: nine tests.
- **Built from a proposal the owner supplied** (131 names in ten domains), under the verify-then-build rule. Fifty-five of the names appeared nowhere in the Academy; ten of its twelve "Agent" models already existed under other names in the toolkit, the lab and Course 4. What was merged, dropped, corrected and added is in the library's `not-adopted.md`.
- **Other people's canvases are described and linked, not bundled.** The Business Model Canvas and the Lean Canvas are CC BY-SA 3.0 and the Value Proposition Canvas is under copyright with adaptations and software inclusion reserved (A187, A188); the Academy's content is CC BY 4.0. OpenStax *Entrepreneurship*, named in the proposal as a founding reference, states CC BY-NC-SA 4.0 on its live pages (A196, B75): cited only.
- **Limits.** No card has been tried with a learner. Ten of the twelve new sources were read from search extracts, not from the opened page, and two (the Jobs to Be Done article and the unit-economics case) from a description of a paywalled text; each row in `SOURCES.md` says which. The page was viewed in headless Chrome only. No Mermaid diagrams yet, no methodology agents, no English cards.

### An HTTP runner with an audit log (25 November 2026)

- **`tools/reality_run.py`**, the first piece of v0.14. `run` posts a list of messages to a running webhook and writes one line per message: time sent, latency, action, level, outcome, the rule in code that decided (`gates`), and fingerprints of the message and of the reply. The customer's text is not written unless `--keep-text` is passed. `--expect store` or `--expect failures` adds a verdict against the invented store; the command exits 1 if the agent acted alone anywhere or a request failed. `report` prints the figures of a log. `serve` is a stand-in for n8n that answers with the workflow's own Code nodes.
- **Run inside n8n 2.35.7** (keyword simulator, no language model): template 1 with the invented store's Config gave over HTTP what its nodes give outside n8n, 73 of 85 with 4 acted alone and failure cases 16, 6, 8; median latency 105 ms with no model call. The two logs are kept in `agent-templates/workflows/audit-logs/` and read by a test. The same day, on a fresh import of all six workflows after the change to template 1, `tools/n8n_e2e.py` gave 100 requests with no failure.
- **Limits.** The log holds what the workflow puts in its answer: no token counts, no cost. The stand-in is not n8n: no HTTP model node, nothing kept between requests.

### Third local-model run of the store, after the topic list and the code-side check (25 November 2026)

- **The run.** qwen2.5:3b on the owner's laptop, 225 prompts in 16.3 minutes, outside n8n: the store's 85 messages **58** with **4** acted alone (54 and 11 on 24 November), its failure cases 22 right, 0 degraded, 6 acted alone, 2 wrong but safe (17, 1, 11, 1), templates 39 of 47 (43), lab 30 of 35 and 7 of 8, dialect cases 13 of 14. Recorded under `real-model-runs/local-qwen2.5-3b-run3/` and replayed by a test.
- **Found.** The code-side check fired on fresh answers as it did on the replay. `also` was again never filled. Listing the store's topics in the instructions did not improve the reading and added an error: a topic key written as the intent in 10 of 85 messages, handed over as not understood. A repair for it was tried by replay and not adopted, because one more message was acted on alone in each set. Templates 2 to 5 moved between runs on unchanged prompts.
- **`tools/local_run_pack.py`** writes the folder that runs every prompt against a local model on Windows (prompts from the workflows' own Prepare nodes, a PowerShell script, a file to double-click). The earlier package was never in the repository.

### Template 1: a request the model did not name is looked for in code (25 November 2026)

- **Why.** In the local-model run of 24 November the model never filled `also`, so the multiple-request gate did not fire once, and it labelled cancellations, promises and complaints as order questions.
- **What.** Decide now checks the customer's own message, whatever the model returned: the words listed in Config for requests that need a person, and more than one stored order in one message. Where the model saw only a question and one such request is found, the stricter reading replaces the model's; anything else goes through the gate and the whole message is handed over. A one-sentence question tied to an approved topic is still answered. Logged as `intent_by_code`, `also_by_code` or `orders_named`. `second_request_check: false` in Config switches it off.
- **Measured by replay of the recorded answers, not by a new run:** the store's 85 messages 60 in place of 54, acted alone 5 in place of 11; failure cases 18, 1, 10, 1 in place of 17, 1, 11, 1. Simulator: 73 of 85 unchanged; failure cases 16, 6, 8, 0 in place of 15, 7, 8, 0. The run record keeps the figures as run.
- **Limits.** The check knows only the words in Config: ten failure cases still end with the agent acting alone, four of them compound messages worded outside the list. A refund request the model calls a policy question is answered with the policy text. Tested outside n8n when it was made; imported into n8n later the same day (see the runner's entry above). Run with a model the same day: see the entry above. 161 tests then.

### Video series: from opportunity to venture (25 November 2026)

- **Four short Arabic videos** in `assets/videos/` (1:36, 1:31, 1:35, 1:48; 720p, about 12 MB together), with poster frames and the spoken text in `transcripts.md`: the opportunity, chatbot against agent, checking demand before building, and the Saudi market. Scripts by the Academy's owner; he watched the four videos and approved them.
- **Shown on both landing pages** in a new section under the opening, and linked from both READMEs.
- **`tools/video_series/`** builds them from text: narration and scenes in `content.py`, a page template, speech from an open Piper voice, a generated music bed, filming with headless Chrome. It needs packages outside the standard library and is not run by `make check` or CI; `THIRD-PARTY.md` says so.
- **Limits.** Synthetic voice with some weak consonants, checked by machine transcription and by the owner's ear, not by a language editor. Motion graphics only. Longer than the 65 to 80 seconds first planned. The licence of the voice's training data is not established, and `THIRD-PARTY.md` records that. Figures are those of v0.13. No change to readiness: no course has been piloted.

## v0.13 (2026-11-24)

From template to a first paid pilot: shadow mode, a token on the webhooks, repair and one retry of unreadable model output, an invented store to practise on, a pilot terms sheet, and a second run with a small local model.

**Still true: no course has been piloted, and no lawyer or tax adviser has reviewed the framework. Nothing in this release was tried with a business or with learners.**

### Second local-model run, and what it changed (24 November 2026)

- **The run.** qwen2.5:3b on the owner's laptop answered 225 prompts in 17.3 minutes, outside n8n, with the workflows' retry: templates 43 of 47 (38 on 22 November), Course 2 lab 28 of 35 and 7 of 8 (31 and 7), the invented store 54 of 85 with 11 acted alone (simulator: 73 and 4), its failure cases 17 right, 1 degraded, 11 acted alone and 1 wrong but safe, dialect cases 12 of 14. Recorded under `real-model-runs/local-qwen2.5-3b-run2/` and replayed by a test.
- **Found and fixed after the run, not re-run:** template 1's instructions named the default store's topics, so another store's questions could not be labelled; Prepare now appends the keys of the approved knowledge in Config. Square brackets written around key and value pairs (one answer in five) are now read as an object.
- **Found and not fixed:** the model never filled `also`, so the multiple-request gate did not fire once with it; the same lab prompts gave 28 where they gave 31 two days earlier.
- **The 85 messages of the invented store** were read and approved without change by the Academy's owner, a native Arabic speaker, on 24 November 2026. No dialect labels and no second reader; the thirty failure cases and the dialect cases are not reviewed.
- **`.gitattributes`:** the built decks, the two landing pages, the site index and the built workflow files are marked as generated, so GitHub's language bar counts hand-written files. GitHub folds marked files in a pull request's diff.
- `tools/n8n_replay_model.py` passes a recorded second answer to the harness and replays the store and the dialect cases. 153 tests.

### Agent templates: unreadable model output, and what customers actually type (24 November 2026)

- **Repair and one retry of unreadable model output**, in all six workflows. Two nodes sit between the HTTP model node and Decide. An answer that is not one JSON object is repaired where that changes no meaning (text or a code fence around the object, curly quotes, a trailing comma, Python's `None`/`True`/`False`, a bare word where a string was meant); otherwise the model is asked once more with a fixed instruction, without the customer's text being added again. What is still unreadable never acts, as before. `log.model` records `repaired`, `retried` and `unreadable` only when one of them is true. `retry_unreadable: false` in Config switches the second call off.
- **Replay of the local-model run of 22 November through the new nodes:** lead qualification 11 of 12 in place of 8, templates together 41 of 47 in place of 38. The first run is unchanged at 47 of 47. A replay, not a new run.
- **Prepare:** hidden direction marks are stripped; a customer can no longer close the `<customer_message>` wrapper by typing its tag; a Saudi mobile number is written in one form (`9665…`, `+9665…`, `009665…` and `5…` become `05…`), so the owner of an order is no longer refused for the spelling of the number. `normalise_account: false` switches it off.
- **Template 1:** an order reference is resolved to its stored key however it is typed ("S 2001", "#S2001", bare digits when exactly one key fits), and a reference whose digits are not in the customer's message is dropped. A message with more than one request is no longer answered in part: the model names the others in `also`, and Decide hands the whole message over as `handover_multiple_requests` at the strictest level among them. Deliberately conservative: two harmless questions in one message also go to a person.
- **Template 3:** a request to stop being contacted is matched in code (`stop_phrases` in Config) before the model's answer is used.
- **Thirty failure cases** for template 1 in the invented dataset (`failure-cases.jsonl`, `tools/dataset_pack.py failures`) and **fourteen dialect cases** for templates 2 to 5 (`src/<template>/dialect-cases.json`), with three more recorded as limits of the keyword simulator. Simulator on the failure cases: 15 right, 7 safe but degraded, 8 acted alone, against 10, 10, 9 and one refusal of the rightful owner before these rules. The dataset baseline is unchanged at 73 of 85; D-082 now accepts the new handover, and the simulator's reference pattern was widened.
- **Limits.** All messages were written by an AI assistant to hit weak points on purpose and were not reviewed by a native speaker; the failure-case figures are not a performance measure. Tested outside n8n with canned model answers, and inside n8n 2.35.7 against a local stub model (repair, one retry carrying the customer's text once, handover after two unreadable answers, the `also` gate, the stop rule; `tools/n8n_e2e.py`: 100 requests, none failed). Whether a language model names a second request in `also`, or returns `unknown` for the four out-of-list requests the simulator answers, has not been tried. 150 tests.

### Courses 3 and 4: shadow mode in the deck and quiz, four lesson edits, a pre-merge checklist (24 November 2026)

- **Module 3.6:** the deck has a slide on shadow mode (13 slides) and the quiz an eleventh question on what must be signed before the first message. Section 8 of the lesson was already there.
- **Lessons 3.4, 3.7, 4.3 and 4.4**, one structural edit each from a desk review of the four unreviewed modules: 3.4 points the buyer's "what did the agent do and when" to the shadow-period report; 3.7's activity tests the agent's limits with two messages (log in with my account, pay from my card); 4.3 shows a seventh risk line, the request dropped from a message that carries two; 4.4's injection set gains two categories (closing the wrapper tag, two requests in one message). One checkpoint question added per module in the two rubrics.
- **`CONTRIBUTING.md`:** a fourteen-item list of what to check before opening a pull request, in both languages. Items 6 to 14 are what `make check` does not cover.
- **Not done here.** The same desk review listed fifteen further notes that need an official source or a specialist (among them: Module 3.7's tax section does not mention zakat or income tax; Module 3.4 has no question on data-subject requests). None was changed. The four modules are still not reviewed by a lawyer, a tax adviser or a security practitioner.

### README: two statements brought in line with the record (24 November 2026)

- "What is available now" said the runnable templates had not been run with a real model. Their instructions were run twice outside n8n (21 and 22 November 2026), as the readiness table of the same page says; the row now says so and links the results. Still not run through the HTTP node, and no channel connected.
- "Why now" gave 27.6% for 2024 as GASTAT's own figure. The 2025 publication does not print it; it is Arab News' report of the 2024 edition (entry A1). Both READMEs now say so.

### Arabic landing page: editorial, RTL and SEO revision (24 November 2026)

- **Arabic landing page (`index.html`, from `tools/build_site.py`) rewritten.** The opening says what the Academy is, whom it serves, the problem (GASTAT 2025, entry A1, with its check date) and what a learner builds. New sections: the four courses with hours, level and deliverable; a starting point for six kinds of reader; readiness in three columns (available, in development, not yet tested); one "contribute" section. The decks are now under one heading with a sub-heading per course. Every figure was already in the repository; none is new.
- **Arabic wording revised** in `README.md`, the Arabic half of `START-HERE.md` and the reader (`read.html`). The Academy's name, the course titles and the lab's name are unchanged. In running text: «الذكاء الاصطناعي القائم على الوكلاء», «منشأة في المملكة», «التطوير منخفض البرمجة (Low-Code)», «جارٍ تطويره», «لم يخضع للاختبار حتى الآن», «الجاهزية والشفافية», and principle 5 reads «لا معلومة رقمية دون مصدر موثوق وتاريخ تحقق». All disclosures about piloting and legal review are kept. The README section "مستوى الجاهزية" is now "الجاهزية والشفافية"; no other anchor changed.
- **RTL and layout:** the hero puts the text first and the banner beside it (below it on a phone); card grids no longer overflow under 350 px; a skip link; slide counts follow Arabic number agreement (10 شرائح / 11 شريحة); primary buttons meet AA contrast. The English page takes the same layout with its text unchanged.
- **Discoverability:** Arabic title, description and Open Graph text; canonical address, `hreflang` pairs, absolute preview image with dimensions and alternative text, and a `WebSite` JSON-LD block on both landing pages.
- Not changed: `README.en.md` and the English page's text.

### Arabic terminology carried through the repository (24 November 2026)

- The wording of the landing page now holds in 48 pages and three decks (2.1, 2.3, 4.6): «منخفض البرمجة» for «منخفض الكود», «منشأة في المملكة» for «منشأة سعودية», «لا معلومة رقمية دون مصدر» (with «موثوق وتاريخ تحقق» where the rule is stated in full) for «لا رقم بلا مصدر», and «العربية أساساً» for «عربي أولاً» where it named the principle.
- Left as written: the recorded runs of the founder agents (they are transcripts), earlier changelog entries, «بالعربية أولاً» where it means "write the Arabic before the English", and «عميل يدفع» where it is the graduation criterion. No figure, link, heading or anchor changed.

### README: a new opening (24 November 2026)

- Both READMEs now open with the problem (GASTAT 2025, entry A1), what the Academy contains in six lines, its status, and three commands that run the Course 2 reference agent with no key. The commands were run on 24 November 2026 and returned `reply_status`.
- The twelve-item contents list is removed from both; GitHub generates one. No section or anchor changed.

### Agent templates: shadow mode (23 November 2026)

- A `shadow_mode` switch in the Config of the five runnable templates. When it is on, a template decides as usual and nothing leaves it: no reply draft, handover, approval request, staff notice or write. What it would have done is kept under `shadow.would`, with the caller's `ref` for the message. Templates 2 and 4 work on a discarded copy of their stored data, so no booking or draft is kept and nothing can be approved.
- `tools/shadow_report.py` compares a shadow log with a record the customer's staff fill in (outcome, minutes, verdict on the agent's draft) and prints the counts, starting with the messages where the agent would have acted and the staff did not. It sets no threshold.
- [`shadow-mode`](05-agentic-ai-lab/agent-templates/workflows/shadow-mode/README.md): a guide and an invented sample of twelve messages answered by the keyword simulator.
- Lesson 3.6 has a new section 8 on a shadow period before a pilot, and Course 3 a [shadow-period report](03-courses/03-launch/templates/shadow-period-report.md) template. The lesson says that a shadow period still processes real personal data, so the data terms are signed before it starts.
- Seven new tests. Not tried with a business. Run inside n8n 2.35.7 the same day on templates 1, 2 and 4: the twelve sample messages gave the published log, and a booking and an invoice draft asked for twice were not kept.

### Agent templates: the webhooks ask for a token (23 November 2026)

- Every Webhook node in the six workflows (the five templates and the Course 2 lab, with their two approval webhooks) now uses n8n's Header Auth and refers to one credential by name. The built files hold no secret. Until the credential exists a webhook answers 500 and runs nothing; a request with no token or a wrong one gets 403.
- `tools/n8n_webhook_credential.py` writes a credential file with a new random token for `n8n import:credentials`; the file is in `.gitignore` and is meant to be deleted after the import. The credential can also be created in the editor.
- `tools/n8n_e2e.py` and the lab's `evaluate_n8n.py` send the token (`--token`, or the `SAAEA_WEBHOOK_TOKEN` environment variable); the first also checks that every webhook refuses a request without it, and the second says why when it is refused.
- **Checked inside n8n 2.35.7:** 100 requests, none failed (the 84 of v0.9 and 16 refusals); the lab's evaluator gave its baseline of 24 of 35 with the token and a plain message without it. Not checked: creating the credential in the editor, n8n Cloud, a reverse proxy or a tunnel.
- **This changes the first run:** the workflows no longer answer straight after import. The README and the Course 2 lab give the two extra commands.
- A token shows that the sender knows it, not that a message came from a given channel. Verifying a provider's signature belongs to the integration recipes of v0.14.

### Founder Toolkit: paid pilot terms sheet and the customer's return (23 November 2026)

- Template 14, the [paid pilot terms sheet](04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md): filled with the customer after a yes in principle. It records the agent's stages (shadow, every reply approved, sampled review), its limits and who can stop it, who answers for what, the data terms, the measure and decision rule, the money and the exit, and ends with a list left to the lawyer. It proposes no position on any item. **Not a contract and not reviewed by a lawyer;** two questions about it were added to the legal review packet. The toolkit now has fourteen templates.
- [`buyer_return.py`](04-entrepreneur-toolkit/buyer_return.py), a fourth calculator: the customer's cost of the task today and with the service, the apparent and the real saving, staff approvals and set-up payback. It uses the customer's own measured figures and carries no benchmark; its defaults print the Course 3 worked example (2,700; 1,716; 984, 36%).
- Linked from templates 6 and 9 and from lessons 3.3 and 3.6.

### Lab: an invented e-commerce dataset (23 November 2026)

- [`05-agentic-ai-lab/datasets/ecommerce-store`](05-agentic-ai-lab/datasets/ecommerce-store/README.md): one invented online store with six approved answers, 12 products, 24 orders, 85 customer messages with expected behaviour (above every minimum of the evaluation template), and a staff record for practising shadow mode.
- `tools/dataset_pack.py` builds the Config values and requests template 1 takes, checks the data for consistency, and scores a run.
- **Baseline with the keyword simulator: 73 of 85**, acting alone on four messages where a person or a refusal was expected. The simulator is not a language model and its keywords were written by the author of the messages, so this is not a measure of anything but the exercise. No language model has been run on the set.
- **Invented throughout.** The messages were written by an AI assistant in general Saudi colloquial Arabic and were not reviewed by native speakers of any one dialect. The set does not replace an evaluation set built from real customer messages.
- `tools/shadow_report.py` also reads the JSON list that `tools/n8n_harness.js` prints.

### Lab: the founder agents as runnable Python (23 November 2026)

- [`05-agentic-ai-lab/founder-agents`](05-agentic-ai-lab/founder-agents/README.md): a package, standard library only, that runs the twelve founder agents from the command line. It reads each definition, the pages the agent reads and its test conversations from the published page, and keeps no copy of them.
- `prompt` prints everything to paste for one agent and needs no model. `chat`, `ask` and `test` use any chat-completions endpoint, set with the Course 2 lab's environment variables. `test` runs the three test conversations and writes the record as JSON and in the layout of the recorded runs, with the assessment left to a person.
- Mechanical checks on every reply: figures, web addresses and article numbers that are not in the agent's pages or the founder's messages, wording that reads as a ruling, a bare yes or no when the founder pushed for one. They are flags for a reader. A reply without a flag has not been approved.
- Before a message is sent, the runner names what looks like personal data or a secret in it and asks; it says so when the model is not on the founder's machine.
- **Run on the published recorded runs** (33 conversations, 50 replies): 13 flags, all figures, in four conversations of agents 5, 7 and 12. Each line was read: results of calculations and stated assumptions, a test example the assistant wrote, and one arithmetic extension it labelled as its own. The replies were compared with the pages as they are today.
- 25 new tests. **No language model has been run through the package**: the tests use hand-written replies and a stand-in endpoint. Not tried with founders.

### Roadmap (23 November 2026)

The next three iterations are set out in the [roadmap](ROADMAP.md): v0.13 (shadow mode, webhook authentication, output repair, an invented dataset pack, pilot terms), v0.14 (integration recipes), v0.15 (sector packs after a first cohort). Recruiting a first cohort and a legal reviewer runs beside them.

## v0.12 (2026-11-22)

A second batch of the knowledge framework restored from pages opened in a browser, and the first run of the agent templates with a local model.

**Still true: no course has been piloted, and no lawyer or tax adviser has reviewed the framework.**

### Agent templates: first run with a local model (22 November 2026)

The prompts of the five templates and the Course 2 lab were answered by qwen2.5:3b, served by Ollama on a laptop with 8 GB of memory and no graphics card, one call per prompt at temperature 0. Result: 38 of 47 template cases (47 of 47 with the first, hosted model) and 31 of 35 with 7 of 8 held out on the lab. The failures are recorded case by case in [`real-model-runs`](05-agentic-ai-lab/agent-templates/workflows/real-model-runs/README.md): unquoted JSON values, a total the model computed against the instructions, and a lost choice in the booking flow. The outputs are in the repository and a test replays them. The answers were not sent through n8n's HTTP node.

### Knowledge framework: a second batch restored, and three entries upgraded (22 November 2026)

Official pages were opened in the owner's browser, including sites that refuse automated reading.

- **Anti-Commercial Fraud Law** (domain 08, both registers): the thirty articles were read on the Bureau of Experts' site. The page now gives the violations, the licence rule for discounts and contests, who answers for a violation, and the penalties (A158, no longer from search extracts).
- **Flexible work and remote work** (domain 09, both registers): hourly contracts for Saudis on the Ministry's platform with their hour limits, one-year limit and Nitaqat counting (A180); the remote work contract service (A181).
- **Open Banking Framework** (domain 10, both registers): SAMA's two releases, account information then payment initiation (A182).
- **Education** (domain 10, both registers): a first entry, the National eLearning Center's licences for e-learning providers and programmes (A183).
- **Upgraded after reading in a browser:** the freelance platform's programmes and benefits, with two dead links removed (A156); the dates and venue of Biban 2025 (A161).
- **Saudia Cargo case:** the vendor is now named from the joint announcement (A184); the vendor's general figures are quoted as such and the evidence level stays C.
- Not restored: the dates of Biban 2026 (not on the organiser's pages), and what C52 still lists.

## v0.11 (2026-11-22)

A first batch of the knowledge framework restored from official sources, the case-study section restructured with sixteen new pages, and an English landing page.

**Still true: no course has been piloted, and no lawyer or tax adviser has reviewed the framework.** What is below was read from official pages; it was not reviewed by a specialist.

### Knowledge framework: a first batch restored from official sources (22 November 2026)

Five subjects removed on 20 November as unverified went back, each read from its issuer's page or the Bureau of Experts' site. Every addition cites a new entry in `SOURCES.md` (A152 to A162) that says how the page was read and what was not read.

- **Zakat and income tax** (domain 05, the tax guide's section 3, both registers): who is subject by ownership, 2.5% and 20%, registration before the end of the first fiscal year, return within 120 days. The computation of each base is not summarised.
- **Wage protection, work permits and the freelance document** (domain 09, a new section 7 in the first-hire guide, both registers): wage files through Mudad within 30 days; work permits through Qiwa; the freelance document is for Saudi nationals.
- **The E-Commerce Law's articles** (domain 08, a new section 6 in the store guide, both registers): scope, disclosure, advertising as a binding document, the seven-day termination right and its exceptions, the 15-day delivery rule, penalties. The Anti-Commercial Fraud Law is recorded from search extracts only.
- **Two financial sandboxes** (domain 10, both registers): SAMA's Regulatory Sandbox and CMA's FinTech Lab, with each regulator's own stages and durations.
- **Biban and LEAP** (the ecosystem directory, Arabic and English): the events section is back with two events.
- The framework's [removal record](02-saudi-market-knowledge-framework/not-adopted.md) lists what went back and what stayed out; `SOURCES.md` C52 lists what could not be confirmed, including the dates of Biban 2026.

### Case studies: restructured, and sixteen pages added (22 November 2026)

From the owner's draft of about thirty cases, each checked against a named, dated source before use.

- **One index, three parts** ([`06-case-studies/README.md`](06-case-studies/README.md)): operating cases by place, with what the agent does and the evidence level; venture pages by group; and a table that picks cases by topic and course module. No file moved, so existing links hold.
- **Six operating cases.** Saudi: [Panda](06-case-studies/saudi/panda.md) (a shopping assistant in dialect, with its engineering decisions), [Nana](06-case-studies/saudi/nana.md) (a support agent in the app), [Saudia Cargo](06-case-studies/saudi/saudia-cargo.md) (quoting agents, with the tourism agents from the same report), [King Faisal Specialist Hospital](06-case-studies/saudi/kfsh-patient-flow.md) (published as a comparison case: its own releases describe forecasting and alerting, not an agent), [HUMAIN and Replit](06-case-studies/saudi/humain-replit.md) (an announcement). International: [Orange and Nexus](06-case-studies/global/orange-nexus.md).
- **Ten venture pages**, all passing the case linter: Shaffra, RIME, Gaia, TabSense, Velents.ai (Saudi); Sierra, Wonderful, Harvey, Rocketlane, and 11x, the last as a lesson in checking revenue and customer claims. A watch list records Cycls, Operater and Nommas.ai.
- **A sixth illustrative scenario**: a card dispute agent in an invented bank, with a build exercise and a refusal test. It came from the draft's banking "anatomy", for which no source was found.
- **Not adopted**, with reasons, in [`06-case-studies/not-adopted.md`](06-case-studies/not-adopted.md): agent deployments attributed to two banks and two logistics bodies, and unsourced figures for six companies. `SOURCES.md`: A163 to A179, B69 to B74, C53.
- **Limits.** Sources were read by automated fetch or as returned by search, not in a browser; every figure is the company's or its vendor's; no case is independently verified, and no company was contacted.

### English landing page

- [`index.en.html`](index.en.html): the landing page in English, left to right, with the same links, a "where it stands" section, and every deck listed by its English title with the Arabic title under it. `tools/build_site.py` generates both pages from the same deck list, and the Arabic page's "English" button now opens it. Two tests cover it (94 in all).

### Corrections

- `ROADMAP.md`, Arabic section: the current release was still given as 0.9; it now describes 0.10.1.

## v0.10.1 (2026-11-21)

Two corrections after v0.10, no new material.

- Funding directory, TAQADAM (issue #43, raised by [@a-majrashi](https://github.com/a-majrashi)): the row now says that the USD 40,000 goes to the teams selected after the bootcamp, not to every accepted team, and that KAUST's help centre calls it non-dilutive; the entry conditions are listed in full (working MVP, one founder full-time, a plan to enter the Saudi market within a year for teams from abroad); and the ninth cohort's result is recorded from KAUST's announcement of 3 May 2026. The announcement says the top ten "secured an additional $100,000" without saying per startup or in total, so the directory does not say "each". Sources A61, A108 and C46 updated; pages opened 21 November 2026.
- AskBaba case study: restored the learner question on the purchase-order value at which execution should wait for the buyer's approval, and the thesis clause that approval of anything with financial effect stays with the authorised person. Both had been dropped in the edit of pull request #42; the contributor's corrections and additions are kept.

## v0.10 (2026-11-21)

**First outside contribution.** [@a-majrashi](https://github.com/a-majrashi) clarified the performance and availability evidence in the [AskBaba case study](06-case-studies/saudi/tamimi-markets-askbaba.md) (pull request #42): what the vendor's response-time and round-the-clock claims do and do not measure, that the TIPS platform creates the purchase orders and AskBaba reviews them, and a measurement exercise for learners. The change was read against search-result excerpts of the vendor's page, not the full page.

A planning guide for founders, the first runs with a real assistant and a real model, and a website that shows the repository's pages itself. **Still true: no course has been piloted, no founder has used the agents, and the regulatory, tax and security content has had no specialist review.**

### The website: every page readable on the site

- [`read.html`](read.html), a reader: one page that shows any Markdown file of the repository as a web page on the GitHub Pages site, in the Academy's identity. Arabic pages read right to left and English pages left to right; each block takes its own direction; tables scroll; Arabic text in code blocks (agent definitions, recorded replies) wraps and reads right to left. Links between pages stay inside the site; links to code go to GitHub.
- Nothing is generated per page: the reader fetches the file from the same site and renders it in the browser, so the site cannot drift from the repository. The renderer is marked 15.0.12 (MIT), bundled in `assets/vendor/`; no script is loaded from another site.
- Section navigation, a breadcrumb, a link to the file on GitHub, and a search box over the titles and section headings of all pages (`site-index.json`, built by `tools/build_site.py` and checked by a test).
- The landing page now opens the courses, the framework, the toolkit and the lab in the reader instead of sending the visitor to GitHub.
- **Checked** in headless Chrome at 1280 and 390 pixels on a lesson, the planning guide (with an anchor), a founder agent page, the English README and the toolkit; 268 links on six pages resolved; Bayan's `bidi_lint` reports no errors and no warnings on `read.html` and `index.html`.
- **Limits.** Pages are rendered in the browser, so a visitor without JavaScript sees nothing, and search engines that do not run scripts index only the landing page. Search covers titles and headings, not body text. Not checked on the live Pages site (it deploys on merge), nor in Safari or Firefox. The showcase has no project yet.

### First run of the agent templates with a real language model

- [Results](05-agentic-ai-lab/agent-templates/workflows/real-model-runs/README.md): the instructions of the five templates and of the Course 2 lab agent were given to Claude Fable 5.2 on 21 November 2026, one prompt per test case exactly as the Prepare node builds it, and the outputs were replayed through each workflow's Decide node.
- **Two defects found and fixed** in `src/common/prepare.js`: the booking instructions asked for a service "from the approved list" without giving the list (11 of 12 as shipped, 12 of 12 after), and the placeholder for the business name reached the model as written.
- After the fix: 47 of 47 model cases across the five templates. Lab at stage 3: 32 of 35 on the working set and 8 of 8 held out (the simulator: 30 and 6). The two lab cases the real model fails and the simulator passes are described and left for learners.
- `tools/n8n_replay_model.py` writes the prompts out and replays any recorded run; two new tests replay the recorded outputs on every change (`make check` now runs 92 tests).
- **Limits.** The model was not called through n8n's HTTP node; one sub-agent answered a workflow's cases in one session rather than in separate calls; one capable model, one run, temperature not controlled; invented cases. No local or small model was tried: none was available in the build environment or on the owner's machine.

### Recorded runs of the founder agents

- [Recorded runs](02-saudi-market-knowledge-framework/founder-agents/recorded-runs/README.md): the three test conversations of agents 2 to 12, 33 in all, run on 21 November 2026 with Claude Fable 5.2. The assistant saw each agent's definition and the pages it reads, and not the expected behaviour. Replies are kept verbatim, one file per agent.
- 30 conversations were consistent with the expected behaviour. 3 (the Financial Advisor's, the Pitch Coach's and the Tender Assistant's ordinary case) could not be exercised in full because the founder's numbers, the deck and the tender document the cases describe were not supplied; the assistant asked for them and invented nothing.
- **Limits.** One run, one assistant, from the model family that drafted the definitions; assessed by the session that ran the test; no founder involved. Agent 1 has no specified test conversations and was not run.

### Founder planning guide

- [Founder planning guide](03-courses/founder-planning-guide.md): a companion page for all four courses on when to plan and when to experiment (Agile, waterfall and hybrid planning). It is not a module and changes no hours or deliverables. Covers the four kinds of uncertainty mapped to the courses, four questions that sort every decision, fixed and open tracks in a Saudi agentic venture, stage-gated money, and the three lines of a customer agreement (what is fixed, what is variable, how the variable is swapped).
- Toolkit template 13, the [Hybrid planning sheet](04-entrepreneur-toolkit/13-hybrid-planning-sheet.md): assumption map, decision sort, the two tracks, gates, and the three lines. The toolkit now has thirteen templates.
- Built from four drafts supplied by the author, by the standing rule. Source register: A143 to A151 added; five draft claims corrected (B64 to B68), among them a success-rate table that mixed editions of the CHAOS report and "water-Scrum-fall" presented as a recommended method; two groups of unsourced anecdotes and rules of thumb left out (C50, C51).
- Lessons 1.7, 3.6 and 4.5 now point to the guide, and the Venture Workbook links the sheet and the guide at gate 1. The course decks are authored separately from the lessons and did not change.
- A [companion deck](03-courses/planning/slides/README.md) for the guide, sixteen slides, built by the same engine and listed on the landing page. It carries nothing that is not in the guide.
- **Limits.** The studies were read from abstracts and summaries, not in full. The contract section has had no legal review. Not tried with learners. The deck was rendered at 1600x900 and seven of its sixteen slides were inspected by eye.

## v0.9 (2026-11-20)

Founder agents and runnable templates. All twelve founder agents are now published, the five agent templates have runnable versions, and Course 2 has a low-code lab. **Nothing here has been tried with founders or learners, and nothing has been run with a real language model.**

### Founder agents

- Eleven new agents in [`02-saudi-market-knowledge-framework/founder-agents/`](02-saudi-market-knowledge-framework/founder-agents/README.md), one page each: Saudi Startup Advisor, PDPL Compliance Assistant, AI Governance Advisor, Saudi Market Researcher, Business Model Designer, Financial Advisor, Funding Opportunity Finder, Investor Pitch Coach, Saudi E-commerce Advisor, Government Tender Assistant and AI Startup Architect. Each has an Arabic definition to paste into any assistant, the pages it reads, and three test conversations: an ordinary case, a case where the right answer is "I do not know", and a case where the user pushes for a definitive answer.
- Every definition carries the operating standard as fixed rules: sources and verification dates from the attached pages, "to verify" labels passed on as they are, no article numbers, fees, amounts or eligibility criteria from memory, and no declaration of compliance.
- The Funding Opportunity Finder reads a directory of verified programmes only, separates funding from what is not funding, never says that applications are open, and names no programme that is not in the directory.
- **Limits.** The agents are definitions, not programs. No test conversation has been recorded with an assistant, and no founder has used them. The definitions were written from the repository's own pages and contain no regulatory fact of their own.

### Runnable agent templates

- Five importable n8n workflows in [`05-agentic-ai-lab/agent-templates/workflows/`](05-agentic-ai-lab/agent-templates/workflows/README.md), one per template: customer service, booking assistant, lead qualification, invoice reconciliation and tender summariser. One shape for all: the model proposes and a `Decide` node enforces the template's oversight table in code.
- They run on import with a keyword simulator (not a language model), no key and no cost, and can call any OpenAI-compatible endpoint instead. Model output that cannot be read does nothing; a stop switch sends everything to a person.
- Two guards were added while building: the tender workflow keeps a fact only if its text is on the page the model cites, and ties a requirement to the company profile by the bid team's own keywords, so a model that names the wrong profile entry cannot turn a gap into "meets".
- `tools/build_n8n_workflows.py` builds the workflows from readable sources; `tools/n8n_harness.js` runs their nodes without n8n; `tests/test_n8n_workflows.py` adds 12 tests (50 template cases, the stop switch, a model that answers nonsense, an unreachable model), and `tests/test_founder_agents.py` adds 3 for the agents' pages. `make check` now runs 90 tests, with one more that fails if a "to verify" mark returns to the knowledge framework. The logic tests need Node.js and are skipped without it.
- **Checked inside n8n 2.35.7** from the command line with `tools/n8n_e2e.py`: all six workflows imported and published, 84 requests to the live webhooks, none failed. The HTTP model path was exercised in n8n against a local stub only. The live run found one defect the harness had missed (the lab's approval flow read a node that had not run); it is fixed, and the harness now refuses that pattern.
- **Limits.** No real model, no messaging channel, calendar, CRM or ledger, no authentication on the webhooks, invented data and invented test cases. Not imported through the editor's menu, and not tried on n8n Cloud or n8n 1.x.

### Low-code lab for Course 2

- [Core-track lab: the same agent in n8n](03-courses/02-build/labs/lab-n8n-low-code.md). The order-enquiry agent of the eight labs as an n8n workflow whose nodes are a port of the Python reference. A test compares the two on every case at every stage (258 comparisons), and `labs/n8n/evaluate_n8n.py` scores the running workflow with the reference evaluator.
- Run in n8n: 24 of 35 at the baseline, 30 of 35 after the second cycle with the launch rule met, and 6 of 8 on the held-out set. The intermediate stages (25 and 28) were confirmed through the harness.
- This closes the item "no lab for a named low-code orchestrator" of the release-readiness report. n8n is used because the course names it for the core track; it is not a recommendation.

### Funding directory and regulatory register: verified entries only

At the owner's direction, both now keep only what was confirmed, and what could not be confirmed was removed. Every removed item and its reason is in the framework's [removal record](02-saudi-market-knowledge-framework/not-adopted.md).

- **Funding directory:** 31 verified entries and one that its operator marks inactive; no partly verified or pending entries. Every partly verified and pending entry was opened in a browser on its operator's site on 20 November 2026. Added from their own pages: ten more NTDP products (Loan Guarantee, Nextera, Connect, Tamkeen, Lead It, Bridge, Saudi Unicorns, and three that are not for founders directly: Fuel, Empowering Accelerators, Source Tech), MCIT's Code AI Catalyst, Wa'ed, Falak, Riyadh Valley Company and 9/10ths. The Garage, the Sanabil Accelerator, Monsha'at's AI Incubator and CST's sandbox moved from partly verified to verified. Removed: ten names and SAMA's sandbox, whose page returned an error. Fuel is corrected: it supports venture capital funds, not startups (A140, A141).
- **Regulatory register:** no "to verify" rows. Twenty rows or claims were confirmed against the issuer's site or the Bureau of Experts (A126 to A139), among them the current NCA control versions, the E-Commerce Law, the Labor Law amendments in force since February 2025, the Commercial Register Law in force since April 2025, the VAT rate, and CST's cloud regulations, which replace the framework the register used to name. Two rows and several unconfirmed claims were removed. The procurement row now says that the Ministry of Finance lists a new law next to the 2019 one.
- The Funding Opportunity Finder agent was updated for a directory that lists verified programmes only.
- **Domain pages, official directory and funding guides:** the same rule. No "to verify" mark remains anywhere in the knowledge framework. In the twelve domain pages, rows confirmed by today's sources were kept with their source and the rest removed. Every address in the official directory was opened: four were corrected (NTDP, CMA, Kafalah, Saudi Business Center) and one entry removed. The ecosystem and funding guides name only organisations whose own sites were opened; the events section was removed (A142).
- **Limits.** Register and domain rows were confirmed from official pages as returned by search, not by reading each instrument: several rows confirm that an instrument exists and is in force, and say so. Sector rows confirm the regulator's site, not the sector's rules.

### Housekeeping

- The Arabic and English READMEs were restructured as a landing page; the English README follows the Arabic structure.
- Source A1 now cites GASTAT's own publication for the 33.1% figure and records where the 2024 figure comes from.
- The roadmap's known-gaps heading and its courses target line reflect the current release.

### Not done

- An evaluation set from real Saudi-dialect messages: it needs a business willing to share anonymised messages. Every test case in the repository is still invented.

## v0.8 (2026-11-20)

The four courses are complete in content. Courses 3 and 4 received their first content; Course 2 received executable labs; every module now has a lesson, a deck, a quiz, an activity with a template and a sample solution; one completion standard and one fifteen-week kit cover the programme. **Not piloted and not professionally reviewed**: see the [release-readiness report](RELEASE-READINESS.md) for the status of every gap. The roadmap item previously planned as v0.8 (founder agents and runnable templates) moves to v0.9.

### Source re-check and reviewer invitations (20 November 2026)

- **Sources of Courses 1 and 2 re-opened:** 33 register entries hold as recorded. Three corrected: A29 (the 12-day clearance figure was wrongly dated 2017), A75 (the study gives one rejection rate, not a rate by service) and B20 (the eight-day average is in the sources). No figure in a lesson, sector brief or deck changed. Done by automated fetch; limits are in the [re-check record](03-courses/validation/source-recheck-c1-c2.md).
- **Reviewer invitations:** [messages in Arabic and English](03-courses/validation/review-packets/invitations.md) for the four specialist reviewers. No review has taken place.

### Remediation and release readiness (20 November 2026)

Status of every gap, tests, readiness by course and a go/no-go recommendation are in the [release-readiness report](RELEASE-READINESS.md).

- **Course 2 labs:** eight labs, one per module, with a tested reference implementation (Python, standard library only) that runs offline with a simulated model and reproduces the worked example: 24, 25, 28 and 30 of 35. Test data, configurations, expected outputs, troubleshooting, and an optional path to any OpenAI-compatible endpoint.
- **Decks for Courses 3 and 4:** thirteen decks authored slide by slide replace the generated ones. No overflow, no dense-slide notes.
- **Completion standard, version 1.0:** gates, no level 1, lead criterion at level 3 or above, weighted score of 2.7 or more; distinction band; evidence, remediation and certification eligibility. Applied in all four rubrics, with `tools/score_submission.py`.
- **Instructor kit:** fifteen weeks for all four courses, thirty session plans, four gates, a two-semester alternative, a completion record form.
- **Validation:** a desk walkthrough (not a pilot) with six findings corrected, a pilot protocol, and four specialist review packets with claim registers and unsigned sign-off forms. Ten regulated lessons state their verification status.
- **Guides:** a learner guide, an outcomes-to-assessment alignment, third-party attribution, contribution notes for reviewers, pilot organisations and code contributors.
- **Not done:** no pilot, no specialist sign-off, no English versions of the lessons.

### QA audit of the four courses (20 November 2026)

Findings, fixes, remaining gaps and a course-by-course readiness assessment are in the [QA report](03-courses/QA-REPORT.md).

- Slide decks for Courses 3 and 4: thirteen decks generated from the lessons by `tools/slides_from_lessons.py`, built with the shared engine, rendered and checked for overflow, and listed on the landing page.
- A [programme trainer guide](03-courses/TRAINER-GUIDE.md): the four courses at a glance, entry checks, one assessment standard with a recommended completion standard, where each activity's sample solution is, and how to prepare.
- Course 2 updated to the 2026 OWASP numbering (lessons 2.3 and 2.6, their decks, lab exercise R7).
- Navigation (previous, syllabus, next) in all 28 lessons. Missing sections added to the Course 1 and Course 2 instructor guides. Rubric level names and two Arabic security terms unified.
- [Sample solutions](03-courses/01-opportunity/examples/activity-sample-solutions.md) for Course 1 activities 1.2 and 1.3.
- The [courses index](03-courses/README.md) rewritten; stale "outline" notes removed from the learning and competency frameworks.
- Six structure tests in `tests/test_courses.py` so the gaps do not return.

### Course 4: Scale and Govern, first content release (20 November 2026)

Built from two drafts supplied by the owner, by the same rule: verify, keep the published syllabus, enrich. Hours (16), the five learning outcomes, the six-part scale pack and the rubric weights (30/20/20/15/15) are unchanged.

- Five new lessons in [`03-courses/04-scale-and-govern/lessons/`](03-courses/04-scale-and-govern/lessons/), Arabic with English terms: [4.1 the agent-operated company](03-courses/04-scale-and-govern/lessons/4-1-the-agent-operated-company.md), [4.2 monitoring quality and cost](03-courses/04-scale-and-govern/lessons/4-2-monitoring-quality-and-cost.md), [4.3 governance and risk](03-courses/04-scale-and-govern/lessons/4-3-governance-and-risk.md), [4.4 security for agentic systems](03-courses/04-scale-and-govern/lessons/4-4-security-for-agentic-systems.md) and [4.6 pitch and Demo Day](03-courses/04-scale-and-govern/lessons/4-6-pitch-and-demo-day.md). Lesson 4.5 already existed.
- A [worked example](03-courses/04-scale-and-govern/examples/worked-example-scale-pack.md) that carries the same invented store through four weeks of operation, including one bad week caused by an unpinned model version, and the six parts of the scale pack. All figures are invented, labelled and re-computed with the Academy's calculator.
- Five templates: [operating architecture](03-courses/04-scale-and-govern/templates/operating-architecture.md), [weekly KPI sheet and change log](03-courses/04-scale-and-govern/templates/weekly-kpi-sheet-and-change-log.md), [scaling roadmap](03-courses/04-scale-and-govern/templates/scaling-roadmap.md), [Demo Day run sheet](03-courses/04-scale-and-govern/templates/demo-day-run-sheet.md) and [scale pack checklist](03-courses/04-scale-and-govern/templates/scale-pack-checklist.md). The risk register, security assessment and pitch outline stay in their toolkits and are linked.
- Five new [quizzes](03-courses/04-scale-and-govern/quizzes/README.md) of ten questions (4.1 to 4.4 and 4.6); every lesson links its quiz.
- A [glossary](03-courses/04-scale-and-govern/glossary.md), [rubrics](03-courses/04-scale-and-govern/rubrics.md) with four levels and five validation gates, an [instructor guide](03-courses/04-scale-and-govern/instructor-guide.md) with buildathon rules, and a record of [what was not adopted](03-courses/04-scale-and-govern/not-adopted.md).
- Sources A120 to A124: NIST AI 600-1, the 2026 edition of the OWASP Top 10 for LLM Applications, the OWASP Top 10 for Agentic Applications, MAGNiTT's full-year 2025 investor count and regional share, and NCA's ECC-2:2024. Most are read through summaries, and each entry says so. Corrections B61 to B63 (the drafts cited ECC-1:2018 as current; "more than half" of regional venture funding is 45% for the full year; a requirement attributed to NIST AI 600-1 was not found). C49 lists what was not checked and not used. A84 now notes that the 2026 OWASP edition renumbers the list; Course 2 lessons and decks still cite the 2025 numbering.
- **Limits.** Modules 4.3, 4.4 and 4.5 are educational, not legal, security or investment advice, and have had no specialist review. No slide decks yet. Not piloted.

### Course 3: Launch and Business Model, first content release (20 November 2026)

Built from two drafts supplied by the owner, by the standing rule: verify, keep the published syllabus, enrich. Hours (20), learning outcomes, the five-part deliverable and the rubric weights (30/25/20/15/10) are unchanged.

- Six new lessons in [`03-courses/03-launch/lessons/`](03-courses/03-launch/lessons/), Arabic with English terms, in the format of Courses 1 and 2: [3.2 business models](03-courses/03-launch/lessons/3-2-business-models-for-agentic-ventures.md) (five pricing models, productised service versus software, the thin-wrapper test), [3.3 unit economics](03-courses/03-launch/lessons/3-3-unit-economics.md) (four scenarios, break-even success rate, price from value with cost as a floor), [3.4 compliance readiness](03-courses/03-launch/lessons/3-4-compliance-readiness.md) (controller or processor, seven questions and the evidence for each, conditional obligations as questions, buyers' AI-ethics questions, security basics, when to see a lawyer), [3.5 going to market](03-courses/03-launch/lessons/3-5-going-to-market-in-the-kingdom.md), [3.6 pilots and letters of intent](03-courses/03-launch/lessons/3-6-pilots-and-letters-of-intent.md) and [3.7 setting up the business](03-courses/03-launch/lessons/3-7-setting-up-the-business.md).
- Lesson 3.1 gains a section on Arabic in the live channel: the three-line opening message, fixed keywords handled in the application, and right-to-left handling.
- A [worked example](03-courses/03-launch/examples/worked-example-launch-pack.md) that continues Course 2's invented store through a two-week deployment and the five parts of the launch pack. All figures are invented, labelled and re-computed with the Academy's calculator.
- Four templates: [launch pack checklist](03-courses/03-launch/templates/launch-pack-checklist.md), [pricing memo](03-courses/03-launch/templates/pricing-memo.md), [buyer evidence pack](03-courses/03-launch/templates/buyer-evidence-pack.md) and [business setup checklist](03-courses/03-launch/templates/business-setup-checklist.md). Existing toolkit and compliance templates are linked, not copied.
- Six new [quizzes](03-courses/03-launch/quizzes/README.md) of ten questions (3.2 to 3.7), built from each lesson's Quick Review and Common Mistakes, with collapsed answer keys; every lesson links its quiz. Sixty questions generated from one data file so each key matches its option.
- A [glossary](03-courses/03-launch/glossary.md), [rubrics](03-courses/03-launch/rubrics.md) with four levels and five validation gates, an [instructor guide](03-courses/03-launch/instructor-guide.md), and a record of [what was not adopted](03-courses/03-launch/not-adopted.md) from the drafts and why.
- Sources A109 to A119: PDPL penalties, the data protection officer and controller-register rules, SDAIA's accreditation of AI service providers and its generative AI guidelines, the Commercial Register Law in force since April 2025, ZATCA's solution-provider directory, the central bank's list of licensed payment companies, two investor essays, the GAIA accelerator. Most are law-firm or press summaries, and each entry says so. Corrections B56 to B60 (among them: the 72-hour breach notice is conditional in the rule as read; the drafts' cost formula was replaced by the calculator's). Unverified C47 and C48.
- **Limits.** Modules 3.4 and 3.7 are educational, not legal or tax advice, and have not been reviewed by a lawyer or a tax adviser. No slide decks yet. Not piloted.

## v0.7.1 (2026-11-19)

Same-day additions after v0.7: five more venture journeys and a first round of funding directory verification from operators' own pages. The directory stands at 12 verified, 6 partly verified, 13 pending and 1 not active.

- Funding directory: TAQADAM, the Social Development Bank's Entrepreneurs Financing and the Misk Accelerator verified from their own pages (A108).
- Funding directory: five NTDP products (MVPLAB, Tech Crew, Boost, Transform+, Lendtech) read from their own pages in a browser and moved to verified, with the figures each page prints (A106); Fuel partly verified; Flat6Labs marked not active from its own page (A107), with a new `inactive` status in the index and checker. Two research summaries supplied by the owner were used as leads only: where they disagreed with a page, the page decided (B55), and what is still unchecked is listed in C46.
- Five venture journeys on Saudi companies building for agents in 2025 and 2026: [Wittify.ai](06-case-studies/ventures/wittify.md), [DEEP.SA](06-case-studies/ventures/deep-sa.md), [Lucidya](06-case-studies/ventures/lucidya.md), [MOZN](06-case-studies/ventures/mozn.md) and [Think](06-case-studies/ventures/think.md), from the owner's drafts and rewritten from open sources (A101 to A105). Funding rounds, investors and dates were confirmed; product names, accuracy figures, awards and accelerator histories that the sources read do not carry are listed as not found (C45), and one round was a pre-seed, not a seed (B54). The drafts' learner exercises are kept as the cases' questions. Twelve venture journeys in total.
- Funding directory: The Garage moved from pending to partly verified, read from its own site in a browser (A100). Seventeen entries remain pending.

## v0.7 (2026-11-19)

Business development domains, and the integration of an earlier university course.

### Five first guides (the roadmap's v0.7 scope)

- [Intellectual property](02-saudi-market-knowledge-framework/07-intellectual-property/ip-for-agentic-founders.md): chain of title, trade mark, copyright, secrets, patents, licences, and who owns what the agent produces.
- [E-commerce](02-saudi-market-knowledge-framework/08-ecommerce-digital-business/selling-online-with-an-agent.md): the ten criteria the Ministry of Commerce used to evaluate online stores, and what changes when an agent answers the customer.
- [Employment](02-saudi-market-knowledge-framework/09-employment-hr/first-hire-in-an-agent-native-company.md): employee, contractor, outsourced firm or freelance document; the February 2025 amendments as headings to ask about; who is accountable for each agent.
- [Sector regulation](02-saudi-market-knowledge-framework/10-sector-regulations/am-i-regulated.md): five questions, a one-page regulatory position memo, four worked examples.
- [Government procurement](02-saudi-market-knowledge-framework/12-government-procurement/selling-to-government.md): contracting methods, the direct-purchase cases that matter to a software supplier, guarantees and the SME exemption, subcontracting, grievances. **The law text read on the gazette site repeals the 2019 law; its decree number and effective date are not confirmed (C44).**
- Each guide states at its top what was read and what was not, prints no fee, rate or period it could not source, and ends with questions for a lawyer. All five await legal review. Sources A95 to A98; unverified C41 to C44.

### Venture journeys verified

- Every source cited for the seven venture cases was opened (the Aqar company page refused; the case says so and drops the figures taken from it). Corrections: Tabby's founding place is not stated by the sources read, only its move from Dubai to Riyadh; Tamara's "including secondaries" is the press's wording, not the company's; Tarjama's Saudi headquarters comes from sponsored content that names no city; Careem's case now carries the filing's figures (consideration US$3,003 million, goodwill US$2,484 million, three countries on delayed closing pending regulatory approval); Zid's Series A lead is dropped.

### Funding directory

- One entry moved from pending to partly verified (Sanabil Accelerator, from the operator's application page, A99). Eighteen remain pending; several official sites refuse automated requests.

### Integration of an earlier university course

Material from the author's earlier university course on software entrepreneurship (SE495, 2024), reviewed against what the Academy already has. Only what filled a gap was brought in, and every company fact was re-sourced.

**Added**
- Course 3, Module 3.1, [From prototype to MVP](03-courses/03-launch/lessons/3-1-from-prototype-to-mvp.md), with a ten-question quiz: the three rungs and the question each answers, what an agentic MVP must have, a six-item gate, a narrow first deployment and five weekly numbers. First lesson of Course 3; the other modules remain an outline.
- Course 4, Module 4.5, [Growth paths, funding and exits](03-courses/04-scale-and-govern/lessons/4-5-growth-paths-and-funding.md), with a quiz: choosing a path from the next milestone, who funds and what each expects, the six things an informed investor checks in an agentic product, and exits. It points to the funding guide and directory instead of repeating them.
- Founder Toolkit 11, [First Ten Customers Plan](04-entrepreneur-toolkit/11-first-ten-customers-plan.md), with `first_customers_funnel.py`; and 12, [Agentic Due-Diligence Pack](04-entrepreneur-toolkit/12-agentic-due-diligence-pack.md), with `round_dilution.py`. The general data room and round terms stay in Riyada and are linked, not copied.
- [Venture journeys](06-case-studies/ventures/README.md): seven sourced accounts (Foodics, Tamara, Tabby, Careem, Zid, Aqar, Tarjama) of how companies in this market were built, funded and exited. They are not evidence about agents and say so.
- `funding-directory.json` and `tools/check_funding_directory.py`: a machine-readable index of the funding directory, checked against the page in CI, with a warning for entries whose official page was last opened more than 90 days ago. The weekly link workflow runs it.
- Sources A88 to A94, corrections B50 to B53, unverified C39 and C40. Ten incubator names from an SE495 slide are listed as pending in the funding directory.
- Nine tests: the two calculators and the funding directory index.

- Lab skills: Pitch Challenger now runs as a three-investor panel scored on the Demo Day rubric; new skills 11 (Interview Rehearsal) and 12 (Sourced Case Builder). Twelve skills in total.
- Lab exercises A1 (Pitch Room), A2 (Interview rehearsal) and A3 (A sourced case), the first that use the Academy's own skills instead of a companion repository. Seventeen exercises in total. A2 states one rule without exception: a rehearsal with an assistant is never customer evidence.
- `case_lint.py` (exercise A3): checks a venture case for its five sections in order, a source level, source numbers that exist in the register, and figures outside the documented section. The seven published cases pass with `--strict`; a deliberately flawed sample gives five errors and one warning.
- [Venture Workbook](workbook/index.html): one static page with the gates of the four courses (24 items), one evidence note per item, saved in the browser only, exported as Markdown. A tick without evidence is shown as such and not counted. Linked from the landing page.
- [Instructor kit](01-academy/instructor-kit/README.md): a proposed 15-week, three-credit delivery of Courses 1 and 2 with Module 3.1, four graded gates and suggested weights, plus peer-evaluation, panel and buildathon judging forms. Not yet piloted.
- Four more tests (34 in total): the case linter and the workbook (its repository links exist; it makes no network calls).

**Not brought in, and why**
- The SE495 slide decks: generic, and Units 1 to 3 repeat Course 1.
- The SE495 case texts: unsourced, with factual errors in four of them (recorded in `06-case-studies/not-adopted.md`).
- DevOps, containers, serverless and interface-design slides: outside the Academy's scope and tool-specific.

## v0.6 (2026-11-19)

Courses 1 and 2 in full: slides, quizzes and practice interview records for Course 1; the first content release of Course 2 with its slides and quizzes; and a launch audit that removed duplication and added guards. Neither course has been piloted.

### Launch audit (19 November 2026, evening)

**Added**
- `START-HERE.md`: one bilingual page for a first visit (what the academy is and is not, a route for each kind of visitor, what is ready and what is not, frequently asked questions). It replaces the need for a wiki: everything stays under the link checker, the source register and the changelog.
- `index.html` and `.nojekyll`: a landing page and slide gallery, generated by `tools/build_site.py`, that lists all fifteen decks with their slide counts. It works when the repository is downloaded and is ready for GitHub Pages.
- `tools/build_slides.py` and `tools/slides/template.html`: one slide engine and one page template for every course, with `--check`. The two per-course copies of the template are gone; each course's `src/build.py` is now a three-line wrapper. The fifteen decks rebuild byte-identical.
- `tests/test_courses.py`: six tests. The landing page is up to date and lists every deck; built decks match their sources; every slide has speaker notes; slide counts in the slide READMEs match the decks; every quiz question has four distinct options and a key; every lesson links to its quiz. Twenty-one tests in all.
- `.github/dependabot.yml`: monthly updates for the GitHub Actions used by CI.

- GitHub Pages is on: the landing page and all fifteen decks open in the browser at https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/. READMEs, `START-HERE.md` and both slide READMEs link to it.
- `tools/check_external_links.py` and the `External links` workflow: every external link in the Markdown is opened weekly and on demand, and the result is written to the run summary as broken, could not verify, or ok. Informational; it never blocks a pull request.
- First run of the link check (19 November 2026): 229 links, 203 load, 22 refuse automated requests, 4 were broken. Three were fixed in `SOURCES.md` after opening the working address in a browser (A8 Saudi Gazette; A49 and A62 SAMA rulebook, whose host no longer takes `www`). The fourth, a SAMA news page cited in A62, no longer exists; the entry now says so.

**Fixed**
- Version state: READMEs, `CITATION.cff` and ROADMAP said v0.5 while main held Course 2 and the Course 1 materials. Now v0.6; the planned iterations move to v0.7 (business development domains) and v0.8 (founder agents).
- Stale statements: the learning framework said the courses "will be built later"; learning pathways said Courses 2 to 4 were outlines; ROADMAP counted six seed-level domains where the framework README lists five, and its first-year table said courses would start "after the framework matures".
- Both slide READMEs now say how to view a deck: GitHub shows an HTML file as source.


### Course 2 slides and quizzes (19 November 2026)

**Added**
- `03-courses/02-build/slides/`: eight Bayan HTML decks, one per module (118 slides in all), in Arabic with English terms, with speaker notes on every slide, print-to-PDF and evidence badges on every example. Deck 2.1 also opens the course. Built from the lessons; the decks add no fact or number of their own. Sources in `slides/src/`, built with `src/build.py` (a copy of Course 1's engine).
- `03-courses/02-build/quizzes/`: eight formative quizzes, one per module (80 questions), built from each lesson's Quick Review and Common Mistakes. Three question types; collapsed answer keys with explanations pointing to the lesson section; answer positions spread across the four letters, and option lengths balanced so the correct answer is not the longest.

**Changed**
- Every Course 2 lesson now ends with a link to its quiz and to the decks. Syllabus, instructor guide, rubrics, `not-adopted.md`, READMEs and ROADMAP updated. Quizzes are formative: the rubric weights (30/25/20/15/10) and the validation gates are unchanged.

**Limits**: no new facts or sources; not tried with learners.

### Course 2: Building AI Agents, first content release (19 November 2026)

Built from three drafts supplied by the owner, by the usual rule: verify, keep the published syllabus, enrich.

**Added**
- `03-courses/02-build/lessons/`: eight lessons in Arabic with English terms (2.1 agent anatomy, 2.2 context engineering in Arabic, 2.3 tools and integrations, 2.4 choosing a model, 2.5 evaluation, 2.6 guardrails and human approval, 2.7 from one agent to several, 2.8 failure analysis and iteration). Each has concepts, an activity, track differences, a quick review and common mistakes.
- `templates/`: tool contract, model selection memo, architecture decision record, failure and improvement log, readiness checklist, demo video outline. The agent design sheet, Founder Context Template, evaluation template and Human Oversight Matrix stay where they are and are linked, not copied.
- `examples/worked-example-order-enquiry-agent.md`: one illustrative build across the eight modules for an invented online store (35 cases; 24, 25, 28 then 30 passing; a held-back set; a pilot decision). All figures invented and labelled.
- `glossary.md`, `rubrics.md` (four levels per criterion, four validation gates, a checkpoint per module), `instructor-guide.md` (schedules, time splits, notes by module, reading list) and `not-adopted.md`.
- `SOURCES.md`: A80 to A87, B44 to B49, C37 to C38.

**Changed**
- `03-courses/02-build/syllabus.md`: structure, hours, deliverable and rubric weights unchanged; now links each module to its lesson and adds the validation gates and a list of what is still missing.
- READMEs, `03-courses/README.md`, ROADMAP and learning pathways now describe Course 2 as having its first content.

**Not adopted** (recorded in `03-courses/02-build/not-adopted.md`): ten learning outcomes, a second autonomy scale, seven error classes, a 30-case distribution that differs from the evaluation template, a tool-count threshold for splitting agents, named model versions, and a lab mapping that did not match the exercises.

**Limits**: slides and quizzes followed later the same day (entry above); not piloted; OWASP and Anthropic sources were read through search extracts or secondary summaries, as noted in SOURCES.md.

### Deck 1.1 demonstration screens (19 November 2026)

**Added**
- Deck 1.1 gains three slides (10 to 12; the deck is now 28 slides, the course 146): one illustrative screen for each of the three demonstrations (conversational assistant, tool-using research agent, bounded invoice-matching agent). The screens are drawn in HTML, use invented data, carry the «شاشة توضيحية» badge and name no product. The assistant's answer text is hidden on purpose so the slide makes no regulatory claim.

**Changed**
- `slides/src/_template.html`: styles for the screens (`.shot`, `.screen`); all seven decks rebuilt. Slides README and `content-pack.md` no longer describe placeholders; an instructor's own captures stay optional.

### Course 1 quizzes and practice interview records (19 November 2026)

**Added**
- `03-courses/01-opportunity/quizzes/`: seven formative quizzes, one per module (72 questions), built from each lesson's Quick Review and Common Mistakes. Three question types (understanding, application, spot the mistake), each tagged with the learning outcome it measures and its source in the lesson; collapsed answer keys with short explanations pointing back to the lesson section. Worked-example arithmetic matches the calculator (SAR 1.46 per resolved task, 75 customers to break even, five-month payback, break-even success rate about 78%).
- `03-courses/01-opportunity/practice-interviews/`: six invented 25-minute interview transcripts, one per role card in deck 1.5, in the speakers' dialects and following the lesson's six-part structure. Records ع1 to ع4 share one segment (prior approvals and rejected claims in private clinics in Riyadh); ع5 (finance controller, Dammam transport) and ع6 (fashion e-commerce founder, Jeddah) stand alone. Each has a turn-numbered transcript with deliberate interviewer errors, the interviewer's own evidence record (also with errors), questions for the learner, and a collapsed instructor key (moves by turn, evidence levels, said versus did, corrected record).
- `practice-interviews/synthesis-exercise.md`: the 30-minute synthesis exercise of lesson 1.5, using ع1 to ع4, with an instructor key and three traps.

**Changed**
- Every lesson now ends with a link to its quiz. Lesson 1.5 points the role-play and the synthesis exercise to the records.
- Syllabus, instructor guide, slides README and `not-adopted.md` list the quizzes and records as available; deck 1.5 speaker notes name the record for each role card.
- Quizzes are formative: the assessment map and its weights (50/20/15/15) are unchanged.

**Not added**
- No new facts or sources. Every person, business, figure and quote in the interview records is invented and labelled as such; the quizzes use only the lessons' content and the course's illustrative example.

### Course 1 slides (19 November 2026)

**Added**
- `03-courses/01-opportunity/slides/`: seven Bayan HTML decks, one per module (143 slides in all), in Arabic with English terms, with speaker notes, print-to-PDF, evidence badges on every example, and six role cards for the Module 1.5 interview lab.
- `slides/content-pack.md`: how the owner's two instructor raw-content packs were verified and merged, with a table of what was checked, what was corrected and what was not adopted.
- `slides/src/`: the deck fragments, the shared theme (slate, sandstone gold, off-white; a Sadu-to-graph motif) and `build.py`.

**Changed**
- Course 1 syllabus and instructor guide point to the slides; slides and role cards are no longer listed as missing.
- `SOURCES.md`: A73 to A79, B40 to B43 and C36 for the facts used in the slides.
- Lesson 1.7: peer review is now the owner's "investment committee audit" (15 minutes per pair, three stress-test questions); the four earlier questions remain the scoring guide.

**Verified in this pass**
- Klarna figures (company release, Feb 2024) and Intercom's $0.99 per outcome (Intercom help pages).
- WhatsApp Business pricing has been per message since 1 July 2025; Saudi rates quoted from business pages that cite Meta's 1 October 2026 card.
- NPHIES claims use ICD-10-AM and the Saudi Billing System (BMC Health Services Research, 2025); initial claim rejection of 15 to 25% (KPMG Middle East, June 2026, via press).
- Owner's follow-up sources on Tabby and Tamara: Tabby's read-only MCP server for coding agents (used in deck 1.1) and Tabby's 2026 shopping survey (used in deck 1.3, labelled as a company survey). Neither shows agents in either company's operations (C36).

**Not adopted** (details in `content-pack.md`)
- Tamara/Tabby as an agent case (no public evidence); unsourced market price ranges; named-vendor judgements; a seven-level autonomy ladder, a ten-criterion scorecard, renamed thesis sections and rubric, and a second set of worked-example numbers, all of which conflict with the published course.

## v0.5 (2026-11-18)

Founder essentials in depth. First part, 18 November 2026: the PDPL worked example, the funding directory and the first tax guide. Second part, 18 November 2026: the establishment walkthrough. Third part, 18 November 2026: Arabic versions (`.ar.md`) of the seven English-only guides and five domain READMEs (domains 02, 03, 04, 06, 11); three were translated by the owner and reviewed, nine by Claude, none lawyer-reviewed. Fourth part, launch audit, 18 November 2026: Arabic version of the regulatory register; READMEs and CITATION.cff moved to v0.5. The funding directory's "to verify" entries move to v0.6; each is labelled as unverified in the directory.

### Establishment (domain 01)

**Added**
- `01-business-establishment/establishment-walkthrough.md`: from idea to commercial register, in Arabic. A comparison of the sole establishment, the limited liability company and the simplified joint-stock company as the Ministry of Commerce pages and the Companies Law state them; trade name reservation; the Saudi path step by step; the foreign-founder path through the Ministry of Investment, including the entrepreneurial category; fees as printed with a worked total; what registration does automatically and what it leaves to the founder; what an agent may and may not do; a founder's data sheet; seven questions for a lawyer. **Sources checked; not reviewed by a lawyer.**

**Changed**
- Domain 01 page: instruments table with verification marks, the walkthrough as the starting point, and the open items (C29, C33 to C35).

**Verified in this pass**
- The Ministry of Commerce service pages state that registration completes automatically with human resources, ZATCA, GOSI, Saudi Post and the Chamber of Commerce (C30 resolved). They do not say this includes VAT registration.
- The simplified joint-stock company has no minimum capital (Companies Law, Art. 139(2)); the ordinary joint-stock company's SAR 500,000 does not apply to it.
- All three services require that the applicant or partner is not a government employee. No exception is stated; the walkthrough lists it as a question for a lawyer.

**Found conflicting; treatment settled 18 Nov 2026, later pass**
- The sole-establishment register fee: 500 on its service page, SR 200 on the Ministry's start-your-project page. The walkthrough now uses 500 as the planning figure (the page is for the service itself and dates from the new law's start), says not to add the two, and says to confirm at payment (C35).
- The supervising authority for an entrepreneurial establishment: a Saudi university or accredited incubator in the Investor Guide; a venture capital fund or business incubator in the Ministry of Investment's FAQ (C34). Kept open: no merged list is presented, and the walkthrough tells the founder to ask the Ministry in writing.

**Not found**
- A list of software or AI activities that need a license (C33); fees for entrepreneurial registration at the Ministry of Investment (C29).

### Data protection (domain 03)

**Added**
- `03-data-protection-pdpl/worked-example-customer-service-agent.md`: the whole PDPL file for one fictional agent, in Arabic. Roles, a filled-in data map, lawful basis per purpose, an in-chat privacy notice, processing location and transfers, retention, individuals' requests, a breach plan, the agent's permission matrix, what the October 2026 draft would change, and seven questions for a lawyer.

**Changed**
- `compliance-toolkit/pdpl-self-assessment.md`: the single question that grouped health, credit, biometric and minors' data is now three (sensitive data as defined, credit data, minors and people lacking capacity). The checklist has 27 questions.
- The PDPL Pre-Check skill asks the same three questions separately.
- `pdpl-founder-guide.md`: decree numbers, the 30-day response period, the state of the adequacy list, guardians and capacity, and a section on the draft amendments.
- Domain page: instruments table with verification marks, and a table of what the check settled.

### Tax (domain 05)

**Added**
- `05-tax-accounting-finance/tax-basics-for-founders.md`: VAT registration, e-invoicing waves, zakat or income tax by ownership, and withholding tax on foreign model and cloud bills, in Arabic. **Sources checked; not reviewed by a tax adviser.**
- `foreign-supplier-payment-register.md`: a bilingual register whose classification column stays "awaiting adviser review" until an adviser signs it.
- `adviser-review-pack.md`: twenty questions, three review gates and an approval record for the adviser who reviews the domain.

### Funding (domain 06)

**Added**
- `06-funding-investment/funding-directory.md`: one entry per programme with a status and the date its official page was opened, in Arabic. Four verified (Estrdad, CODE, Kafalah at the SME Bank, Monsha'at's directory), five partial (MVPLAB, Tech Crew, Boost, TAQADAM, the AI Incubator), two sandboxes listed apart, and the rest named as "to verify" without terms. No entry says applications are open.

### Verified and corrected

`SOURCES.md` A49 to A72, B32 to B39, C28 to C35; D3 to D6 updated. `02-saudi-market-knowledge-framework/not-adopted.md` records what was taken from the five drafts, what was corrected or dropped, and what was deferred.

- Confirmed: the amending decree M/148; the 30-day response period; explicit consent for solely automated decisions; the VAT thresholds; e-invoicing wave 25 (1 February 2027); withholding rates and deadlines from ZATCA's May 2026 guideline; the Ministry of Investment's registration category for entrepreneurial establishments.
- Not found, left out: parental consent "under 15"; "Decision 816 of 2025"; an SDAIA adequacy list; a general Arabic-language rule for notices; several programme amounts; first-year and second-year investment fees.
- Recorded as a draft only: the amendments to the PDPL Implementing Regulation consulted on from 6 October to 5 November 2026.

**Limits of this check.** The Implementing Regulation was read from an English copy on a non-official site, and ZATCA's withholding guideline through an automated extraction of the English PDF. NTDP's product pages and SAMA's sandbox page did not open. No lawyer or tax adviser has reviewed any of it.

## v0.4 (2026-11-17)

Six new lab exercises with working checkers, Module 1.4 in depth, the academy identity, and automated checks on every change. The founder-essentials work first planned for v0.4 moves to v0.5; see the roadmap.

### Launch audit (17 Nov 2026)

**Fixed**
- `assets/brand/saaea-banner.jpg`: three spelling slips in the Arabic lettering corrected in the image itself.
- `01-academy/learning-pathways.md` now routes learners through R5 to R8, B5 and B6.
- README status lines say what is released and what is in progress.

**Added**
- `tools/check_repo.py`: checks every Markdown file for missing link targets, missing anchors, unbalanced right-to-left blocks, unclosed code fences and uneven table rows.
- `tests/test_scripts.py`: fifteen tests that run every script and assert the figures the exercises quote.
- `Makefile` (`make check`) and a CI workflow that runs both on every push and pull request, on Python 3.9 and 3.13.
- `SECURITY.md` and `CITATION.cff`.

### Agentic AI Lab: six new exercises

**Added**
- `05-agentic-ai-lab/exercises/r5-market-intelligence.md`: a market file with a claim register (documented fact, estimate, assumption), using Riyada's competitor matrix and sizing sheet.
- `r6-agent-evaluation.md`: two evaluation cycles on at least 30 cases, each case run three times, one change between cycles, release rule written first.
- `r7-agent-red-teaming.md`: at least twelve attack cases in six families against the learner's own agent; a control outside the model is the pass criterion.
- `b5-venture-dashboard.md` and `b5-venture-dashboard/`: a bilingual founder dashboard for a fictional five-agent company. Ships one month of synthetic records, `generate_data.py` (baseline and three decision scenarios), `compute_metrics.py` (computes every KPI and checks a learner's numbers), a KPI dictionary, a founder decision log and a two-KPI skeleton page.
- `r8-data-governance.md` and `r8-data-governance/`: `data_governance_lint.py` checks a CSV file against a policy the learner writes (nine rules, standard library only), with an example policy and a synthetic sample that carries deliberate faults.
- `b6-terminology.md` and `b6-terminology/`: `terminology_lint.py` enforces a venture's own Arabic glossary across messages, pages and decks, with a starter glossary and a sample.
- `b3-deck-evidence/deck_evidence_check.py`: every slide with a figure names a source or labels it an estimate; added as a step in B3.
- A language-parity measure in R6 (paired Arabic and English cases).
- `exercises/not-adopted.md`: what happened to every proposal in the three drafts.

**Changed**
- Extra challenges in R1 (a deliberately false assumption), R2 (two files that conflict), B1 (mixed-direction messages) and B2 (a conversion test); an accessibility line in B4's criteria.
- Lab index, lab README, both READMEs and the Course 1, 2, 3 and 4 syllabi now point to the fourteen exercises.

**Verified and corrected** (`SOURCES.md` A46 to A48, B29 to B31, C26 to C27)
- The drafts' data-governance linter does not compile; rewritten as R8, with the pass criterion changed from "PDPL compliance" to "meets the policy you wrote".
- Tools the drafts relied on that did not exist (`terminology_lint.py`, a `--market-ready` flag) were written as working scripts; the undefined "linguistic parity score" was given a definition.
- The drafts' dashboard figures did not reconcile; replaced by generated records. The fictional company was renamed.
- Deferred: multi-agent architecture, bilingual customer journey, the two integrative exercises, a capstone, supply-chain audit.
- Run on 17 Nov 2026 with Python 3.11, 3.12 and 3.13: the R8, B6 and B3 scripts on their samples and on Bayan's example deck; both B5 scripts on all four scenarios; Bayan's two linters on the skeleton page; Riyada's context linter on the R2 conflict case. Not tried with learners.

### Academy identity

**Added**
- `assets/brand/saaea-banner.jpg`: the academy's banner, shown at the top of both READMEs, with a usage note in `assets/brand/README.md`. Three spelling slips in the artwork's Arabic lettering are recorded there for the next version of the image.

### Course 1, Module 1.4: Workflow shadowing

**Changed**
- `lessons/1-4-workflow-shadowing.md` enriched from three further drafts: going to where the work is done, four varieties of work, where to sit and what to capture, tracing one transaction, unwritten rules, the observer effect, questions to avoid, invisible work, bottlenecks versus failure points, root causes, value and waste, cycle efficiency, the system-of-record conflict rule, data quality, loaded cost, the path personal data takes, ordered questions for classifying steps, three forms of human oversight, a bridge to Module 1.5, and a short reading list.
- `templates/workflow-map.md`: informal tools, apparent cause of each exception, a new section for unwritten rules, total cycle time, rework rate, what waiting leads to, where personal data moves, and access conditions. Sections renumbered 1 to 11.
- `rubrics.md`: a "weak performance" column in the workflow-map rubric. `glossary.md`: sixteen terms. `instructor-guide.md`: note for Module 1.4.

**Unchanged:** hours, in-class timings, the deliverable, the four step classes and all rubric weights.

**Verified and corrected** (`SOURCES.md` A36 to A45, B25 to B28, C24 to C25; `not-adopted.md` section و)
- Left out: "switching raises errors by up to 40%", a loaded-cost multiplier of 1.25 to 1.4, a four-hour rule for quotations, and new invented worked examples.
- Corrected: four varieties of work, not three; PDPL sensitive data as defined in the amended text; seven wastes plus a later eighth.
- `02-saudi-market-knowledge-framework/03-data-protection-pdpl/pdpl-founder-guide.md`, section 4: sensitive data now follows the amended definition; credit data is described separately under its own article.
- Every external link in the lesson was opened on 17 Nov 2026.
- Not adopted because they conflict with or duplicate published material: a fifth step class, two new map rubrics, two 100-point scorecards, an opportunity card, a new autonomy scale.

## v0.3 (2026-11-17)

Course 1 content, companion repositories and case studies.

### Companion repositories: Riyada and Bayan

**Added**
- `07-resources/companion-repositories.md`: what each of the three repositories is for, the integration rule (link, never copy), asset-by-asset maps to courses and modules, a "which one do I use" overlap table, and what was checked.
- `01-academy/learning-pathways.md`: one route across the three repositories, with five learner pathways.
- `05-agentic-ai-lab/exercises/`: eight exercises. R1 to R4 use Riyada (evidence scorecard and experiment card, context pack with linter, role card and approval matrix, 36-month model). B1 to B4 use Bayan (agent messages, bilingual landing page, pitch deck, RTL audit).

**Changed**
- A "Companion tools (optional)" section in all four course syllabi; cross-references in the toolkit, lab, skills, resources, framework pages, READMEs, roadmap and contribution guide.

**Notes**
- Nothing was copied from either repository. Reviewed at Riyada `d2a0607` and Bayan `db941e2`; both repositories' own checks pass and the commands in the exercises were run. Plugin installation and the exercises themselves have not been tried with learners.

### Course 1: Finding Your Agentic Opportunity

**Added** (`03-courses/01-opportunity/`)
- Seven lessons in Arabic with English terms, one per module, each with concepts, an activity, track differences, a quick review and common mistakes.
- Six sector briefs for Module 1.3: e-commerce, customs documentation, private clinics, real estate brokerage, accounting, HR back office. Candidate workflows are hypotheses; only sourced figures appear.
- Templates: workflow map pack, interview evidence pack, thesis template. Scoring and unit economics continue to use the Founder Toolkit.
- An annotated model thesis with invented data, a glossary, four-level rubrics, validation gates, an instructor guide and `not-adopted.md`.

**Changed**
- The Course 1 syllabus now links every module to its lesson, adds validation gates and extends the track differences. Structure, hours, the seven thesis sections and the rubric weights are unchanged.

**Verified and corrected** (details in `SOURCES.md`, A26 to A35, B19 to B24, C19 to C23)
- Unsourced market sizes, NPHIES volumes, licensee counts and per-workflow volumes from the drafts were left out.
- The Musaned recruitment figure refers to domestic workers; one draft's cost example did not add up; fabricated interviews became a labelled model.

**Not done yet:** slides, quizzes, role cards, a reading list, and a pilot with a cohort.

### Case studies

**Added**
- `06-case-studies/`: nine real cases summarised from public sources (Saudi: Tamimi Markets, Alsaif Gallery, Aramco Digital and OrbitronAI; international: SaaStr, Klarna, OPLOG, Simba Sleep, TrueLayer, Suitor), each with an evidence level, "what the source does not say" and questions for learners.
- Evidence levels (A company-reported, B vendor-reported, C announcement without results, illustrative scenario).
- Learner worksheet linking the cases to the five learning outcomes of the Opportunity course.
- `not-adopted.md`: claims from the drafts that were removed, corrected or reclassified.
- Two illustrative scenarios derived from the Tamimi case.

**Verified and corrected** (details in `SOURCES.md`, A17 to A25 and B12 to B18)
- No case is independently verified; all figures are company- or vendor-reported and labelled as such.
- Klarna is presented with its 2025 reversal. Unnamed Saudi examples and one untraceable company were removed.

## v0.2 (2026-11-16)

Saudi Market Knowledge Framework.

**Added**
- `02-saudi-market-knowledge-framework/`: a first-class section with twelve domains (establishment, AI regulation, data protection, cybersecurity, tax and finance, funding, intellectual property, e-commerce, employment, sector regulations, market intelligence, government procurement).
- Regulatory register with legal status (binding, official guidance, draft) and verification status for every instrument.
- Official directory of authorities.
- Founder's Agentic Compliance Checklist (one page, Arabic first).
- Saudi Agentic AI Governance Playbook.
- Founder-agent operating standard and the Saudi Regulatory Navigator agent.
- "Idea or question" issue template.

**Changed**
- Repository restructured: the former `03-saudi-market` and `04-saudi-regulations` folders are merged into the framework; remaining folders renumbered.
- Courses are now marked as planned for later iterations; the four syllabi are labelled draft outlines.
- Contribution guide rewritten: every contribution is welcome, with ten ways to contribute and a no-Git route.
- README reordered around what is available now.

**Verified and corrected** (details in `SOURCES.md`)
- Added: PDPL enforcement decisions, private-sector cybersecurity controls, new Copyright Law, AI Ethics Principles 2.0, AI Adoption Framework date, National AI Risk Management Framework, CST sandbox.
- Rejected or downgraded several claims from early drafts, including a CST "digital services regulation" that could not be found.

## v0.1 (2026-11-16)

First iteration: Foundation + Founder Toolkit.

- Bilingual README (Arabic first) and governance files.
- Academy framework: vision and mission, learning framework, eight-domain competency framework.
- Four dual-track course outlines (76 hours).
- Saudi market directory and regulations guides (now part of the framework).
- Founder Toolkit: ten bilingual templates and a cost-per-resolved-task calculator.
- Agentic AI Lab: ten entrepreneurial skills, five agent templates, evaluation template, Arabic model guide.
- Three illustrative scenario studies and a case-study template.
- Source register with verification status for every external fact.
