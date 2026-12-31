# نموذج الأثر · Impact model

**Status:** 3 December 2026; outcome KPIs added 4 December 2026 (v0.16) · Extends the [impact ledger](../impact/README.md); it does not replace it · **Level 1 recorded from 3 December 2026; nothing at levels 2 to 5 yet**

<div dir="rtl">

كان الأثر مقيساً بما ينجزه المشاركون في فوج، فإذا لم يُعقد فوج بدا أن لا أثر. والمرجع المفتوح ينتفع به من لم يسجّل في شيء، فيحتاج إلى مقياس لا يتوقف على فوج. هذا النموذج يقيس على خمسة مستويات، ويفصل بينها فصلاً صارماً: **الزيارة ليست استخداماً، والتنزيل ليس تطبيقاً، والتطبيق ليس نتيجة تجارية.**

الأصفار الحالية في سجل الأثر تبقى كما هي، شاهداً على نقطة البداية، لا تعريفاً دائماً لنجاح المبادرة.

</div>

## Five levels

| Level | Question | Indicators | How it could be measured without a backend | Status |
|---|---|---|---|---|
| 1. Reach | Do people find it? | Unique and returning visitors; Arabic versus English pages; country; organic search share; repository views and clones | GitHub repository traffic (14-day window, owner only); a privacy-respecting page counter only if adopted deliberately | **Recorded from 3 December 2026** in `impact/traffic.csv` and `impact/referrers.csv` by `tools/record_traffic.py`: 295 repository page views, 42 daily-unique, 19 Nov to 2 Dec, including the maintainer's own. GitHub Pages visits are not measured |
| 2. Use | Do they use a resource? | Guides and lessons read; templates copied; calculators run; agents adopted; labs completed; cases read; pathways started | Self-report (an issue form "I used this"); forks and stars as weak signals; workbook exports shared voluntarily | Form live from 3 December 2026 (`used-this.yml`, linked under every page and on the browser tools); **0 reports** |
| 3. Application | Did they apply it to a real problem? | Problems assessed; opportunities validated; prototypes built; agents evaluated; SME workflows assessed; experiments run; reference implementations adapted | Opportunity records; Gate 1 and Gate 2 evidence; contributed write-ups | 0 opportunity records; 0 gates passed |
| 4. Commercial outcome | Did it create economic value? | Validated customer problems; deployments in real businesses; paid pilots; paying customers; revenue; measured cost or time savings; businesses established | Impact ledger rows with evidence a reviewer has seen | 0 in every column |
| 5. Ecosystem contribution | Does it grow beyond its author? | Contributors; expert reviews; verified Saudi cases; institutional adopters; external programmes using the materials; framework contributions; joint projects | Git history; review records in pages; adopter statements published with consent | 1 outside contributor (case-study pull request #42); 0 expert reviews ([review programme](expert-review.md) open from 3 December 2026); 0 adopters |

## Rules

1. **Each level is reported separately.** No headline adds visitors to customers.
2. **Downloads are not implementations.** A cloned repository or a copied template counts at level 2, never at level 3.
3. **No saving without a baseline.** A cost or time saving is reported only with the before figure, the method, the period and who measured it.
4. **Evidence class on every number:** self-reported, documented, independently verified, or technically measured. The ledger already distinguishes claimed from seen; this extends the same rule upward.
5. **No fabricated numbers on any page.** Where a figure is not measured, the page says "not yet measured", not zero and not an estimate.
6. **A cohort is one source of level 3 and 4 evidence, not the only one.** An independent founder who reports a Gate 1 result with evidence counts the same way.

## Outcome KPIs (from v0.16)

The [roadmap](../ROADMAP.md#outcome-kpis) replaces content counts with these. Each sits on one level above and carries its evidence class; targets are hypotheses, set so that failure is visible.

| KPI | Level | Evidence class | Today (4 Dec 2026) | 90 days | Horizon 3 exit |
|---|---|---|---|---|---|
| **North star:** founders who applied a SAAEA resource to a real decision | 3 | Documented | 0 | 1 | 3+ |
| Independent "I used this" reports naming an output | 2 | Self-reported | 0 | 10 | 10+ |
| Pages at "specialist reviewed" | 5 | Documented | 0 | 1 | 3 |
| Pilot zero stage (S0, S1, S2, report) | 4 | Seen by a reviewer | none | S0 | Report |
| Saudi cases written by their owners | 5 | Documented | 0 | 0–1 | 1+ |
| Outside contributions merged | 5 | Git history | 1 | 2 | 2+ |
| Median first response to an issue | — | Measured | not yet measured | ≤ 7 days | ≤ 7 days |
| Hub records within their re-verification window (90 days for the top 30, a year for the rest; 180 days for all until 31 December 2026) | — | Measured | 100% | 100% | 100% |
| **Guardrails:** unverified claims; privacy incidents | — | — | 0 | 0 | 0 |

**The north star is level 3, not level 2,** because a report that someone opened a page says little; a decision taken with a resource is the first sign of real value. **Horizon 5's long-term measures** sit at level 4: venture survival at 12 and 24 months, solutions still in use at 6 and 12 months, paying customers, and savings against a baseline.

## A dashboard that can grow

The landing page's evidence section shows the five levels with their current status. It is generated from the same text as this page and the ledger, not from a live feed. When a level gets its first evidenced number, the number is added by pull request with its source, as every other fact in the repository is.

Planned order, as capacity allows (no date promised):

1. Record GitHub traffic monthly in `impact/` (level 1), since GitHub keeps only 14 days.
2. Add a bilingual "I used this resource" issue form (level 2, self-reported).
3. Count opportunity records and gate results from the registry and ledger automatically in CI (levels 3 and 4).
4. Publish expert reviews and adopter statements in the pages they concern (level 5).
