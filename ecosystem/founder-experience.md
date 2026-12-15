# تجربة المؤسس: الدخول والاكتشاف والقياس · Founder experience architecture

**Status:** 10 December 2026, against `main` at `c2702a6` (after #130) · No academic content changed, no file moved, renamed or deleted

<div dir="rtl">

يصل المؤسس إلى المرجع وفي ذهنه مشكلة، لا منهج. هذه الوثيقة تصف الطبقة التي تأخذه من حاجته إلى المورد الذي يخدمها دون أن يلزمه فهم ترتيب الأكاديمية: صفحة [ابدأ من هنا](../start.html) بست رحلات، و[الإنجازات العملية السريعة](../quick-wins.html)، و[الحالات بحسب المشكلة](../cases.html)، و[مكتبة الموارد](../explore.html) الموحّدة، وشريط تنقل واحد في كل صفحة. **لا تضيف هذه الطبقة محتوى:** كل ما فيها إحالة إلى مورد قائم، ويتوقف البناء إن أشارت إلى مورد غير موجود.

</div>

## Three experiences, one index

| Experience | Pages | Built by | What it is for |
|---|---|---|---|
| **The Academy** (structured learning) | `03-courses/`, `journey/`, the decks | unchanged | The 12-week journey, four courses, labs, assessments and the three passage gates, exactly as before |
| **Founder Resource Library** (discovery) | `explore.html`, `explore.en.html` | `tools/build_catalog.py` | Every resource in one searchable, filterable list, including the hub's external records and the venture tools |
| **Founder guidance** (guided discovery) | `start.html`, `quick-wins.html`, `cases.html` (and `.en.html`) | `tools/build_founder.py` | Entry by intention, short practical experiences, and cases by business problem |

All three read the same index, `catalog/catalog.json`. The founder pages hold no copy of any resource: they hold catalog ids, and the builder resolves each one.

## Navigation

> **Updated 15 December 2026.** The bar now has ten items: Home · Pathways · First 60 minutes · Resource library · Founder tools · Cases · Saudi market · Courses · For institutions · About. "Start here" and "Quick wins" keep their addresses and are reached from the homepage and from each pathway. See the [adoption transformation report](../reports/adoption-transformation-report.md). The text below describes the bar as it was on 10 December.

One list of nine sections, defined once in `tools/site_nav.py` and used by every builder (static pages, landing pages, library, hub, diagnostic, venture toolkit, method library, founder pages) and by the hand-written `tools.html`:

Home · Start here · Resource library · Quick wins · Founder tools · Cases by problem · Saudi market · Structured learning · About

Before this change the builders carried six different lists of four to fourteen links. A test (`tests/test_founder.py`, `Navigation`) now fails if a generated page shows a different set or order. On screens narrower than 720 px the bar scrolls sideways in one line instead of wrapping to four.

**Deviation from the brief.** The brief proposed "Founder Resource Hub", "Business Domains" and "AI Agents" as top-level items. In this repository "Founder Resource Hub" is already the name of the page of external records (`hub.html`), so the unified discovery page keeps the name **Resource library** to avoid two things with one name. "Business Domains" is the Saudi market framework, so the item is named **Saudi market**. AI agents (founder agents, runnable templates, labs) are types in the library and steps in the journeys, so they have no separate top-level page. Nine items is the most the bar holds on one line at desktop width.

## The six founder journeys (Start here)

Each journey has the same parts, in the same order: objective, resources to start with, tools and templates, related Saudi market domains, cases to read, one practical activity, one next step (always a quick win), and optional structured learning. The data is in `tools/founder_data.py` (`JOURNEYS`).

| # | Intention | Next step |
|---|---|---|
| 1 | I have a business idea | Validate a business problem |
| 2 | I want to identify and validate a business problem | Prepare a customer interview |
| 3 | I want to discover an AI agent opportunity | Evaluate an agent opportunity |
| 4 | I want to build my first AI agent | Build a first working agent |
| 5 | I want to find my first paying customer | Prepare a paid pilot proposal |
| 6 | I want to improve or scale an existing business | Estimate commercial potential |

These are navigation over existing resources, not courses. No journey requires registration.

## Quick wins

Six self-contained experiences (`QUICK_WINS`). Steps and outputs are taken from the resource that states them, mostly the «ابدأ اليوم» section of a question guide. **A duration is shown only when a resource states it,** and the page names that resource; the paid pilot experience has no overall duration because none is stated. A test enforces this.

## Cases by business problem

Nine business problems (`PROBLEMS`) index the operating cases, the thirteen Saudi startup case studies and their founder challenges, the illustrative scenarios and the reference venture. Every entry carries a label of the evidence behind it:

| Label | Meaning | Source of the label |
|---|---|---|
| Figures from the company itself | Self-reported results | Grade «أ» in the case index (`06-case-studies/README.md`), parsed at build time |
| Figures from the vendor | Real case, published by the seller | Grade «ب» |
| Announcement without results, or startup case study | Evidence of what is being built, not of its return | Grade «ج», or the startup page |
| Illustrative | Invented for teaching: scenarios, challenges, the reference venture | Fixed by kind; a test fails if invented material is ever labelled as evidence |

## The resource taxonomy

Every catalog entry carries the fields below. **A field is filled only from repository content;** where nothing states it, it is left out rather than guessed.

| Field | Meaning | Source | Coverage |
|---|---|---|---|
| `t_ar`, `t_en` | Title | The page's H1, or the record | all |
| `d_ar`, `d_en` | Short description | `tools/catalog_data.py`, the record, the card summary, or an exercise's «الغرض» paragraph | 381 of 427 in Arabic, 363 in English |
| `type` | Resource type (21 types, including the new `external`) | By rule | all |
| `pillar` | One of the eight pillars | By rule | all but questions and global external records |
| `stages` | Business stage: discover, validate, build, commercialise, operate, scale | By rule; venture and hub stages are mapped | most |
| `tasks` | Founder objective (the ten questions) | By rule | most |
| `aud` | Who it is for | By rule | most |
| `ev` | Evidence level reached (documented, tested) | By rule; checked by test | all SAAEA resources |
| `nature` | Invented, simulated or published | By rule | where relevant |
| `lang` | Languages it can be read in | Measured from the page text (see below), or the record | all |
| `problem_ar`, `problem_en` | What problem it solves | Venture tools' question; hub records' problem | 133 |
| `use_ar`, `use_en` | How to use it | Hub records | 121 |
| `out_ar` | What you get from it | Venture tools' outputs | 12 |
| `time_ar`, `time_en` | Time it takes | Venture tools' time; exercises' header | 30 |
| `dom` | Saudi market domain (01 to 12) | **By rule:** the resource sits in a domain's folder, or links to a file in one; a venture tool counts its "go deeper" links. Never by judgment | 86 resources; 341 have no domain under the rule |
| `checked` | Date its sources were last checked | The page's first lines, or the hub verification | dated pages |
| `href`, `href_ar` | Canonical address (static page, tool or hub card) | Built | all |

**Language** is measured, not declared: link targets, code and tags are removed, and a page counts as Arabic or English when the other script is under 15% of its letters; otherwise it reads in both. A page with an Arabic twin (`.ar.md`) counts as Arabic too.

**Deliberately not filled:** *difficulty*. No resource states it, and assigning one would be invention. **Business domain** is filled by the rule above (decided 10 December 2026): a reviewer checks one rule, not 427 judgments, and the library filters by it. A resource the rule does not reach stays untagged rather than guessed.

## Measurement: time to first value

The target from the brief: a first-time visitor finds and starts something useful within 5 to 10 minutes. **Nothing here has been measured yet,** and no tracking was added.

| Dimension | Indicator | How it could be measured without tracking people |
|---|---|---|
| Discoverability | Time to find a relevant resource | Moderated sessions: five founders, one task each ("find something that helps you price your agent"), timed |
| Accessibility | Share of visitors reaching a useful resource | Aggregate page counts: visits to `start.html` followed by a resource page, from privacy-preserving analytics if adopted |
| Activation | Visitors starting a practical activity | Exports from the venture workspace are local; only voluntary reports ("I used this", issue template `used-this.yml`) |
| Completion | Practical activities completed | Voluntary reports with the output attached, as for the impact ledger |
| Engagement | Use of several resource categories | Moderated sessions, or aggregate referrer paths |
| Reuse | Returning users | Not measurable without identifiers; not collected |
| Practical value | Outputs produced | The impact ledger and evidence records (`impact/`), from founders who choose to submit |

**Privacy position.** The site sets no cookie, stores nothing on a server, and loads no third-party script except Google Fonts. If page counts are wanted, the options that need no cookie and no personal data are GitHub's own traffic view (repository only, not Pages), or a self-hosted, cookie-less counter (for example GoatCounter or Plausible Community Edition). Either is a decision for the owner, because it adds a third-party request to every page. Decided 10 December 2026: no counter for now. The first measurement is five moderated sessions under the [founder sessions protocol](../impact/founder-sessions.md), recorded in the impact ledger; a self-hosted, cookie-less counter is reconsidered only if the sessions show page counts are needed.

## How to change it

- **Add or change a journey, quick win or problem:** edit `tools/founder_data.py`, then run `python3 tools/build_founder.py`. A wrong id fails the build.
- **Add a resource:** add it where it belongs; the catalog finds most resources by rule. Run `python3 tools/build_catalog.py`, then the founder builder.
- **Change the navigation:** edit `SECTIONS` in `tools/site_nav.py`, then run every builder (`make check` lists them) and update `tools.html` (hand-written).
- **Check:** `make check` runs the founder target, and `tests/test_founder.py` covers links, anchors, labels, durations, the library and the navigation.

<div dir="rtl">

## بالعربية باختصار

- **ثلاث تجارب فوق فهرس واحد:** الأكاديمية كما هي، ومكتبة موارد موحّدة يُبحث فيها ويُصفّى، وطبقة إرشاد للمؤسس (ابدأ من هنا، والإنجازات السريعة، والحالات بحسب المشكلة).
- **شريط تنقل واحد** معرَّف في ملف واحد، تقرؤه كل الصفحات المولَّدة، ويفشل الاختبار إن اختلف.
- **لا مدة ولا مخرج ولا وسم دليل إلا من مصدره في المستودع.** والصعوبة ومجال العمل لكل مورد تُركا عمداً لأنه لا مصدر لهما.
- **القياس:** لم يُقَس شيء بعد، ولم يُضف أي تتبع. أول قياس جلسات موجَّهة مع مؤسسين، وأي عدّاد للزيارات قرار لصاحب المبادرة.

</div>
