# خارطة الآفاق الخمسة · Five horizons

**Status:** four horizons set 3 December 2026; rebuilt as five on 4 December 2026 (v0.16) · A plan, not a promise · No partnership, contributor, funding, user or adoption is assumed · [ROADMAP.md](../ROADMAP.md) carries the current status, the 90-day plan and the outcome KPIs; this page keeps the cards, one per horizon. The v0.15 cards for Horizons 3 and 4 are kept at the end as a record

<div dir="rtl">

تنتقل المبادرة من بناء الموارد إلى تمكين نتائج ريادية حقيقية، على خمسة آفاق تُفتح بالدليل لا بالموعد: إعادة التموضع (أُنجز)، ثم النفع والتبنّي (أُنجز)، ثم التحقق الميداني والتفعيل، ثم توسيع المنظومة وأثر الشبكة، ثم نضج المنظومة. لكل أفق ما لا يُحاوَل فيه بعد، لأن تجاوز الترتيب أسرع طريق إلى ادعاء ما لم يحدث.

</div>

## Horizon 1: Strategic repositioning (done, 3 December 2026)

| | |
|---|---|
| **Objective** | A visitor understands in one screen that SAAEA is an open resource usable today, and reaches the right resource from their question or role |
| **Deliverables** | Positioning, mission, vision; new landing pages; resource catalog and directory; ten question guides; knowledge base by topic; migration record; governance and evidence levels; impact model; sitemap |
| **Dependencies** | None outside the repository |
| **Effort** | One pull request |
| **Success indicators** | All checks pass; no file deleted or moved; every counted asset reachable from the directory; every landing-page link resolves |
| **Risks** | Looking bigger than it is. Mitigated by evidence levels on every resource and the zeros kept visible |
| **Not yet** | Any claim of users, partners or impact; renaming folders; a backend |

## Horizon 2: Utility and adoption (done, 4 December 2026)

| | |
|---|---|
| **Objective** | Every resource is easy to use alone and findable from a search engine |
| **Deliverables** | Pre-rendered static pages for every Markdown file (**done 3 December 2026**); usage fields for each toolkit item (**done 3 December 2026**: what you need, what you get, time and browser tool for all fourteen templates in the toolkit README; then the same for the twelve founder agents and the five runnable templates in their own READMEs); browser versions of the calculators and the opportunity assessment (**done 3 December 2026**, `tools.html`, tested against the scripts); a readiness line and feedback links on every static page (**done 3 December 2026**); a "Start today" section in each question guide (**done 3 December 2026**); verification dates surfaced and filterable (**done 3 December 2026**: on each framework page's readiness line and as a directory filter by age); reconciliation of the 13 `.md`/`.ar.md` framework twins (**done 3 December 2026**: two drifts fixed, `tools/check_twins.py` in CI); GitHub traffic record (**first recording 3 December 2026**, `tools/record_traffic.py`); an "I used this" issue form (**done 3 December 2026**); a specialist review programme (**opened 3 December 2026**, `ecosystem/expert-review.md`); the Saudi Startup Readiness Diagnostic as the main entry point (**built 3 December 2026**, `diagnostic.html`; calibration against real founders' reports still to come); the Founder Resource Hub (**built 3 December 2026**, `hub.html`, 72 verified external resources); the diagnostic and the hub connected into one founder support loop, the report's gaps leading to hub resources and SAAEA tools (**built 3 December 2026**, see [ROADMAP](../ROADMAP.md#the-founder-support-loop-the-diagnostic-and-the-resource-hub-together)); first community activation with the [adoption kit](../08-community/adoption-kit.md) (written, not yet sent) |
| **Dependencies** | Maintainer time; no outside party |
| **Effort** | Several pull requests over weeks |
| **Success indicators** | Pages indexed individually; first level-1 and level-2 numbers recorded with their source; at least one outside correction merged |
| **Risks** | Turning utility work into new curriculum. Usage fields describe existing tools; they are not new lessons |
| **Not yet** | Expert-review claims; adoption announcements; new courses |

**v0.16 (4 December 2026):** the hub was researched to 121 records (#97 to #111). Three items remain: the sitemap fetch and Bing; Safari and Firefox; the hub in maintenance mode (new records only for a gap a founder or the diagnostic shows). Calibrating the diagnostic and sending the adoption kit move to Horizon 3, since both need real founders. **Exit:** sitemap fetched and pages indexed; both browsers pass; the maintenance rule in the content policy.

**Closed 4 December 2026:** Search Console shows the home page and `sitemap.xml` indexed (the Sitemaps report still says "Couldn't fetch"; re-read after a week); Firefox and WebKit checks pass on eleven pages at two widths (`tools/check_browsers.py`, two layout fixes); the hub is in maintenance mode. **Outstanding, the owner's:** Bing Webmaster Tools. Details in [discoverability](discoverability.md).

## Horizon 3: Real-world validation and activation (next)

| | |
|---|---|
| **Objective** | From an available reference to demonstrated practical value: three to five priority assets climb the evidence ladder through real use |
| **Deliverables** | 3.1 a founder validation session kit and 10–15 sessions, an anonymized findings note, diagnostic v2 calibrated from 10+ reports; 3.2 specialist review of the regulatory register, PDPL guide, tax basics and the diagnostic's five Saudi questions; 3.3 pilot zero in stages (S0 exported messages offline → S1 shadow mode, no customer contact → S2 staff approve every draft → exit report), legal review before S1; 3.4 up to three owner-written cases and an anonymized Saudi-dialect evaluation set; 3.5 a contribution intake routine on the existing forms |
| **Dependencies** | Horizon 2 closed; founders and SME owners; one store; one lawyer; at least one specialist. **None secured today** |
| **SAAEA alone** | Kits, consent wording, templates, review packets, pilot tooling, triage rule, drafted invitations, diagnostic v2 once reports exist |
| **Needs outside actors** | The sessions, the reviews, the store and its data, the legal review, owner-written cases. Sending invitations is the owner's step |
| **Minimum gate to Horizon 4** | 10+ independent "I used this" reports naming an output; a pilot zero exit report (or documented stop); 1+ page at "specialist reviewed" |
| **Full exit** | Adds: 3+ founders applied a resource to a real decision; diagnostic v2 published; 3+ pages reviewed; 1+ owner-written case and 1+ outside contribution merged; pilot terms legally reviewed |
| **Risks and safeguards** | Network-biased demand (several channels, source recorded); pilot privacy (exported data until legal review, no autonomous customer action); small-sample overclaiming (n stated, no percentages below 20); specialist liability (scoped-review terms); owner bandwidth (all preparation in the repository) |
| **Not yet** | Cohort or Challenge; paid offers; opportunity matching; new courses; hub records no gap calls for; accounts or servers; agents acting alone toward a customer |
| **Sequencing** | Kits first, then invitations, sessions and store conversations in parallel, then diagnostic v2 and S0, then a midpoint note. Three to six months, paced by outside parties |

## Horizon 4: Ecosystem expansion and network effects (gated on Horizon 3)

| | |
|---|---|
| **Objective** | From one maintainer serving users to participants creating value for each other, with SAAEA as the open, trusted layer rather than a provider |
| **Deliverables** | 4.1 contributor roles (reviewer, case author, page steward, builder); 4.2 the Opportunity Exchange opened after three pilot-originated records pass validation, builders qualifying by evidence before seeing a real record, no brokering, ranking or money; 4.3 an e-commerce venture-building playbook from 3+ real engagements; 4.4 a second sector chosen from exchange records; 4.5 "route, don't replicate": the diagnostic and hub offered to existing programs as a free pre-intake tool, counted only by their public statement; 4.6 a cohort or Challenge only if a host organization delivers it |
| **Operating model** | One maintainer who owns governance and merges; two to four page stewards; a monthly digest; everything on GitHub |
| **Dependencies** | The Horizon 3 minimum gate; a lawyer for host terms; contributors willing to steward |
| **SAAEA alone** | Roles and host terms drafted; the exchange's validator and formats (built) |
| **Needs outside actors** | Contributors, stewards, businesses submitting problems, builders, programs choosing to link |
| **Exit** | 3+ regular contributors beyond the founder; 2+ page stewards; 5+ validated opportunity records, 2 matched under a signed host agreement, 1 reaching PILOTING; the playbook from 3+ engagements; 2+ external programs using SAAEA, by their own statement |
| **Risks and safeguards** | Matching liability (lawyer-reviewed host terms before the first MATCHED record); marketplace drift (no payments, rankings or accounts); duplicating Monsha'at or incubators (route to them); quality dilution (evidence levels in CI, stewards) |
| **Not yet** | Payments or escrow; rankings on self-claims; a second sector before the first playbook is proven; funding promises; any platform beyond the repository and its static site |

## Horizon 5: Ecosystem maturity · نضج المنظومة (long-term ambition)

| | |
|---|---|
| **Objective** | A sustainable, trusted, independently maintainable Saudi agentic AI entrepreneurship ecosystem: a condition seen in practice, not a feature set |
| **What it looks like** | SAAEA runs six months without its founder; 3+ maintainers with merge rights from 2+ unaffiliated backgrounds; a governance charter (decisions, conflicts of interest, succession); every regulatory page independently reviewed within twelve months, lapsed reviews demoted automatically; 10+ owner-written Saudi cases, 3+ with commercial outcomes evidenced; a periodic anonymized intelligence report from exchange records and pilots; near-zero running costs, funding disclosed and buying neither exclusivity nor editorial control; open access with no registration; the sector method forkable by another sector or a Gulf counterpart |
| **Dependencies** | Horizon 4's exit; maintainers and reviewers who are not the founder |
| **Long-term impact** | Venture survival at 12 and 24 months; solutions still in use at 6 and 12 months; paying customers; savings against a baseline; commercial adoption stated by adopters |
| **Risks and safeguards** | Capture (disclosure, no exclusivity, the charter); stale pages (automatic demotion); fragmentation across forks (one evidence ladder) |
| **Out of scope, permanently** | Certification or accreditation; paid membership; gated content; SAAEA becoming an institution or running regional programs |
| **Sequencing** | Reached by handing over, not adding: stewards become maintainers, review becomes routine, the founder becomes one maintainer among several |

## Record: Horizons 3 and 4 as set on 3 December 2026

*Superseded by v0.16 on 4 December 2026. Kept as written.*

### Horizon 3: Validation and partnerships (v0.15)

| | |
|---|---|
| **Objective** | Evidence above "technically tested" for the resources that matter most |
| **Deliverables** | Specialist review of the regulatory register, PDPL guide and tax basics (named reviewer, date, scope); real founder feedback on the guides and toolkit; the first opportunity records; a pilot with one real business (pilot zero, still unchosen); the first cohort or challenge if hosts and reviewers are secured; real Saudi cases contributed by founders; evidence-based impact reporting |
| **Dependencies** | A lawyer and a tax adviser; host businesses; reviewers; founders willing to report. **None is secured today** |
| **Effort** | Months, paced by outside parties |
| **Success indicators** | First resource at "specialist reviewed"; first at "tested with users"; first ledger row with evidence seen by a reviewer |
| **Risks** | Legal exposure when matching businesses to builders before review; demand starvation; overclaiming early results |
| **Not yet** | Institutional adoption claims; sector programmes; scale targets |

### Horizon 4: Ecosystem maturity (v0.15)

| | |
|---|---|
| **Objective** | A reference that is maintained by more than its founder and used by institutions |
| **Deliverables** | Maintained reference pages with review cycles; broader institutional use where it actually happens; growing contributions; more verified commercial cases; sector-specific opportunities; a governance and maintenance model that does not depend on one person |
| **Dependencies** | Horizon 3 evidence; co-maintainers |
| **Effort** | Ongoing |
| **Success indicators** | Contributors and reviewers beyond the founder; external programmes using the materials, by their own statement; commercial cases with evidence |
| **Risks** | Maintenance debt; stale regulatory pages; fragmentation across repositories |
| **Not yet** | Anything that needs servers, accounts or paid staff, unless a demonstrated need and a funder exist |
