# تقرير التحقق · Verification report

**3 December 2026, updated 4 December 2026** · Scope: the 111 records and 8 journeys of the [Resource Hub](README.md) v1.4 (72 in round 1, 10 in round 2, 4 in round 3, 4 in round 4, 15 in round 5, 6 in round 6) · Checked by the maintainer's assistant; **no specialist and no user has reviewed the hub**

<div dir="rtl">

## الخلاصة

كل سجل مأخوذ من صفحة الجهة نفسها، بتاريخ وطريقة مذكورين. فُتح 53 سجلاً في 3 ديسمبر 2026، ونُقل 19 من دليل التمويل الموثّق بتواريخه (18 إلى 20 نوفمبر 2026). 68 موثّقة، و3 موثّقة جزئياً، وواحد يحتاج إعادة تحقق. **لا سجل يقول إن برنامجاً يستقبل طلبات.** والتقييم حكم محرري معلن لم يراجعه أحد غير كاتبه.

</div>

## Round 2: 4 December 2026 (v1.1)

Ten records added (SFH-108 to SFH-117), one for each of the eight diagnostic questions that had no external resource, the critical T3 first. Nine were read by automated fetch on 4 December 2026 and are verified. SFH-117 (GASTAT Labor Market Statistics) was opened in Chrome and is **partly verified**: the category page lists the issues up to Q2 2026, but the wage indicator is taken from GASTAT's methodology report and the wage figures of the latest issue were not opened. Totals now: 82 records, 77 verified, 4 partly verified, 1 needing recheck. The coverage table shows 30 of 30 questions with an external resource.

What this round does not change: seven of the ten are international guides, so the Saudi questions they serve (pricing, metrics, alternatives) still lack a Saudi source; BALSAM (SFH-111) does not mention dialects, so C5 is met for model choice only, not for dialect testing.

## Round 3: Saudi sources (4 December 2026)

Four Saudi government records added to replace or sit beside international guides: SFH-118 Monsha'at Tool Kit (B3, E5; **partly verified**: the service page and listing were read, the guides need a unified-profile login and were not opened), SFH-119 Monsha'at SME Support Centers and SFH-120 the Nawafth app (mentoring and consultations, E4; verified by fetch), and SFH-121 SADA, SDAIA's Saudi-dialect speech dataset (C5; opened in Chrome on Kaggle, verified). SADA's licence is CC BY-NC-SA 4.0, which bars commercial use; the record says so. Totals: 86 records, 80 verified, 5 partly verified, 1 needing recheck.

SFH-117 stays partly verified: the Q2 2026 issue could not be opened from GASTAT's category page in Chrome (the publication link did not open), and its press coverage was not used as a source.

## Arabic pages: 4 December 2026

Every record that listed English only was opened again in the owner's Chrome. For the Saudi ones, the Arabic page was opened and confirmed in Arabic before it was recorded.

- **23 records gained an Arabic page** (`url_ar`), now linked from the Arabic hub and the Arabic diagnostic report: the Ministry of Commerce, MISA, GASTAT, SVC, SIDF, RDIA, JADA, the CMA FinTech Lab, TAQADAM, Falak, ZATCA, GOSI, the Local Content and Government Procurement Authority, Saudi Exports, NCA, SAIP, HRDF, CST's sandbox, three Monsha'at pages, the Business Facilitation Offices, and WIPO's business pages.
- **15 records already open in Arabic or switch on the same page:** the eleven NTDP products (an in-page language switch), the National Data Governance Platform, Riyadh Valley Company and 9/10ths (Arabic by default, with English), and CODE (Arabic).
- **No Arabic page found:** Invest Saudi (SFH-012), Misk Accelerator (SFH-040) and Sanabil's 500 Global application page (SFH-102). The 19 international guides are in English.
- **SFH-042 Wa'ed:** Chrome showed a certificate (privacy) error for waed.net and www.waed.net. Set to needs recheck, which also keeps it out of diagnostic reports.

Totals: 90 records, 84 verified, 5 partly verified, 1 needing recheck. Language: 62 with Arabic, 23 English only, 5 Arabic only.

## Audit: 4 December 2026

A full check of all 90 records after round 4, by the maintainer's assistant (not an independent reviewer).

- **Automated:** the build, 429 tests and the CI checks pass; every `related` path and journey link resolves; no duplicate IDs; no record says applications are open; the hub and the diagnostic render at 1280 and 390 px without errors, and a diagnostic report's "open in the hub" link shows the matching records.
- **External links (GitHub's weekly workflow, run by hand):** JADA's address had moved; SFH-038 now points to jada.com.sa (the home page states 47 portfolio funds, as recorded).
- **Re-read against their pages:** ten records with figures were sampled. Three corrected: **SFH-041** TAQADAM (USD 40,000 is for teams that pass the bootcamp, not for every accepted team), **SFH-065** Microsoft for Startups (credits unlock over time, up to USD 5,000 first; eligibility now stated, so verified), **SFH-111** BALSAM (its page does not name a lead body). SFH-030, SFH-075, SFH-112 and SFH-121 matched.
- **Duplicate addresses:** SFH-031 Kafalah shared the SME Bank's home page with SFH-013; it now points to the programme's own page. SFH-044 and SFH-101 share CODE's page, which describes both.
- **Scoring:** SFH-060 had freshness 2 though its page was opened on its date; set to 3 by the anchor, which moves it to A.
- **Language field:** it records the language of the page we read, not whether the provider serves in Arabic. The label now says so; 60 records list English only (see [gaps](gaps.md)).

Totals after the audit: 90 records, 85 verified, 5 partly verified, none needing recheck; A 22, B 66, C 2.

## Round 4: rechecks and practical gaps (4 December 2026)

Four Saudi government records added, all opened in the owner's Chrome on 4 December 2026: SFH-122 ZATCA's E-invoicing Solution Providers Directory (S4; verified; about 140 pages of eight providers; the page calls the list indicative and not an approval), SFH-123 Monsha'at's Business Facilitation Offices (E4; **partly verified**: the service page was read but did not render its branch list; the Tabuk office and the Jazan, Al-Baha, Aseer and Qassim offices are taken from Monsha'at's news pages of 4 February 2025 and 19 November 2025, read by fetch), SFH-124 Jadarat (verified; home page only, employer steps not checked) and SFH-125 SABER (S1; verified; costs not checked).

Rechecks: SFH-107 The Garage opened and is **verified** (home page and FAQ; operator still not named). Badir (badir.com.sa) and Biban (biban.sa) still did not load. SAMA's licensed-entities page for finance companies opened but lists 32 names with no activity column, so no crowdfunding record could be written from it; the regulator's own count in its July 2026 news is 78 finance companies.

Totals: 90 records, 84 verified, 6 partly verified, none needing recheck.

## Round 5: debt crowdfunding (4 December 2026)

SAMA publishes no list of licensed debt crowdfunding companies that we could read: on 4 December 2026 its licensed-entities address returned a 404 and the finance page a server error. So each platform was taken from its own site, read in the owner's Chrome, and its licence from the licence number the site states and, where it was opened, SAMA's licensing news.

- **SFH-126, SAMA's rules for debt crowdfunding (Chapter IV, Articles 23 to 29):** read by fetch on SAMA's rulebook; verified. Finance only for commercial enterprises registered in the Kingdom; a SAR 7.5 million cap on an SME's existing finance; a raise of up to 60 days; funds within five working days; repayment up to 60 months, electronically; the contract must state fees, APR, security and early repayment. It sets no prices or fee caps. Added to the "funding" journey after Kafalah.
- **First eight platforms, all "company", all scored B except Themar (C):** Lendo (SFH-127), Funding Souq (SFH-129), Dnaneer (SFH-130) and Tameed (SFH-131) are verified; Raqamyah (SFH-128), Forus (SFH-132) and Manafa (SFH-133) are partly verified (eligibility not stated or not displayed; Forus's pricing page is dated May 2025); Themar (SFH-134) is partly verified, its page giving no amounts, eligibility or prices.
- **SAMA news opened:** Manafa (news-801, 8 Dec 2022), Raqamyah (news-818, 1 Feb 2023), Themar (news-862, 1 Aug 2023, seventh), Dnaneer (news-995, 22 Nov 2023, eighth), Funding Souq (news-1018, 3 Apr 2024, tenth). Lendo, Tameed and Forus rest on their own sites' statements of licence.
- **Five more, from addresses the owner supplied the same day:** Hala Financing (SFH-136), Madd Plus (SFH-138) and Himma (SFH-139) are verified; Thara (SFH-135, real estate development and contractor invoices) is partly verified, with no fees or conditions on its page; Tal Finance (SFH-137) is partly verified and scored C, its page giving no borrower terms. Hala's merchant page was read in English and shows no licence number; its licence rests on SAMA's news-1024. SAMA's news for Thara (news-1008), Tal (news-1064), Madd Plus (news-1122) and Himma (news-1162) had been opened earlier the same day.
- **CMA side (SFH-140):** the CMA's list of FinTech experimental permit holders, read in Chrome in Arabic and English: 47 companies, 12 of them for offering and investment in debt instruments. Verified as a list; the 12 platforms' own sites were not read (Alamin Capital's still showed its former name, Mudaraba). The CMA's announcement of 8 September 2025 says permit holders continue until their permits expire and that arranging-licensed institutions may now run such platforms; those institutions, and equity crowdfunding, are not covered. In [gaps](gaps.md).
- **What the records do not say:** that a platform will finance you, that its rates are current, or that it is the cheapest. Every platform record tells the founder to confirm the licence on SAMA's site and compare written offers.

Totals: 105 records, 93 verified, 12 partly verified, none needing recheck. Thirteen debt crowdfunding platforms: seven verified, six partly verified.

## Round 6: the CMA's debt-instrument platforms (4 December 2026)

Each of the 12 platforms on the CMA's permit list (SFH-140) was opened in the owner's Chrome from the address the list gives.

- **Published, six:** Rakeez (SFH-141) and Ajdar (SFH-142) are verified, with eligibility, amounts and timing on their pages. Owais Capital (SFH-143, read in English), Kafaa (SFH-144), Arat (SFH-145) and Safqah (SFH-146) are partly verified: no written eligibility, and only Owais states fees (2% to 5% of the issue). Arat and Safqah serve real estate developers only; Safqah gives no amounts and scores C.
- **Not published, six:** Alamin Capital (its site still shows the former name, Mudaraba, and an outdated market figure), CFC (no borrower terms), Tarmeez (borrowers go straight to a login; its footer says it now holds a CMA arranging licence, 32-25330, with arranging approved to start on 16 Nov 2026), Qarar (the page did not load), Trh (a login page only) and Sahem (a request form only). In the [research inventory](research-inventory.md).

Totals: 111 records, 95 verified, 16 partly verified, none needing recheck. Nineteen debt crowdfunding platforms in all: thirteen licensed by SAMA and six permitted by the CMA, plus the CMA's list itself.

## Round 7: rechecks (4 December 2026)

- **SFH-042 Wa'ed:** waed.net still showed a certificate error in Chrome. The record now follows Aramco's own Wa'ed Ventures page and is **verified**: a venture capital fund for local tech start-ups (tickets up to USD 20 million, a USD 500 million fund as of 2022) with a 12-month incubation programme. That page no longer mentions the collateral-free loans and the non-repayable seed funding the earlier record listed, so they were removed, in the funding directory too (new source A267).
- **Four platforms now verified**, their conditions found on pages not read before: Raqamyah (SFH-128: two years of financial statements, profitable), Forus (SFH-132: at least a year of operation; documents listed), Manafa (SFH-133: the SME Bank programme page, revenue of at least SAR 1 million, audited statements, B2B or B2G customers) and Thara (SFH-135: the borrower page, up to 70% of the property value, Murabaha from 0.7% a month).
- **Still partly verified:** Themar, Tal, Owais, Kafaa (its FAQ answers did not load), Arat and Safqah. Qarar's site still did not load.
- **Count corrected:** rounds 5 and 6 above started from round 4's totals and missed that the Arabic-pages pass had set Wa'ed to needs recheck. The right totals were 95 verified, 15 partly verified and 1 needing recheck after round 6.

Totals: 111 records, 100 verified, 11 partly verified, none needing recheck.

## Round 8: angel networks (4 December 2026)

- **SFH-147 OQAL** (verified): an endowment connecting angels with startups from seed to Series A; its acceptance criteria are on the entrepreneurs page. **SFH-148 Riyadh Angel Investors** (partly verified): thesis and 50+ members on its English home page, no written criteria.
- **Not found:** Badir (badir.com.sa) and Biban (biban.sa, www.biban.sa) still did not load in Chrome, and no current official page for Badir turned up.

Totals: 113 records, 101 verified, 12 partly verified, none needing recheck.

## Round 9: incubator directory (4 December 2026)

- **SFH-149 SIAN, Monsha'at's Saudi Incubators & Accelerators portal** (verified): read in Chrome in Arabic and English; 155 members, filterable by type, region, city and rating. Added to the "accelerator or mentor" journey after the facilitation offices.
- **Not found:** Numu Angels' own site (numu.sa is an unrelated training platform; numuangels.com did not load) and riyadah.ksu.edu.sa.

Totals: 114 records, 102 verified, 12 partly verified, none needing recheck.

## Round 10: regional incubators (4 December 2026)

All 155 SIAN member pages were read in Chrome to find each member's city: 82 in Riyadh, Jeddah, Al Khobar or Madinah, 35 elsewhere, 38 with no city. Five regional members whose pages describe a programme are published, one per region: Al-Hudaib in Al Baha (SFH-150), Vibes AlUla (SFH-151, Royal Commission for AlUla), Work Corner in Abha (SFH-152), Dour Al-Riyadah in Taif (SFH-153) and the Industrial Development Centre in Yanbu (SFH-154, Royal Commission). All are **partly verified**: their SIAN pages, written by the members, state no admission criteria or costs, and their own sites were not opened.

Totals: 119 records, 102 verified, 17 partly verified, none needing recheck.

## Round 11: north and south (4 December 2026)

SIAN was searched for members in Qassim, Hail, Al Jouf, Jazan, Najran and Tabuk, by city and in the text of members with no city. Two physical incubators with a described programme are published, partly verified: the Innovation and Entrepreneurship Centre in Sakaka (SFH-155; its contact email is at Jouf University) and Ten Times in Jazan (SFH-156). Not published: a Buraidah coworking space with a three-month period, and virtual incubators that only name Arar, Tabuk or Qassim. No member gives Hail, Najran or Tabuk as its city.

Totals: 121 records, 102 verified, 19 partly verified, none needing recheck.

## How records were checked (round 1, 3 December 2026)

| Method | Records | Why this method |
|---|---|---|
| Opened in a browser (Chrome), page text read | 33 | Most Saudi government sites refused automated reading ("robots.txt could not be read") or render with JavaScript |
| Read by automated fetch | 20 | International sites and the Saudi sites that allow it |
| Carried from the funding directory | 19 | Verified there on 18 to 20 November 2026; within the 90-day freshness window |

| Status | Records |
|---|---|
| Verified | 68 |
| Partly verified | 3: SFH-022 (GV Sprint: cost of materials not stated), SFH-065 (Microsoft for Startups: eligibility not stated), SFH-066 (SDAIA: home page opened, the AI ethics page refused) |
| Needs recheck | 1: SFH-107 (The Garage: its site returned an error on 3 December 2026) |

## What a check confirms, and what it does not

**Confirms:** the address opens; who runs it, where the page says so; and every service, amount, condition or date written in the record, as the page stated it that day. Where the page did not state something, the record says "not stated" instead of filling it in.

**Does not confirm:** that a service works as described; that a founder qualifies; that a programme is taking applications; that the Arabic and English versions of a provider's page agree (only one was read for most records, and the `language` field lists only the versions seen).

## Facts found during the checks

- **Addresses that moved:** business.sa now opens scbc.gov.sa; freelance.sa opens freelance.qiwa.sa; etimad.sa redirects to a login error page (portal.etimad.sa works); lcgpa.gov.sa/en returns a 404 while the root opens the English site; GOSI moved to beta.gosi.gov.sa during the visit. All are recorded in the [research inventory](research-inventory.md).
- **Figures read today, beyond the funding directory:** the Social Development Bank's entrepreneur loan states a 90-working-day service level; the SME Bank's revenue thresholds (micro to SAR 3 million, small 3 to 40, medium 40 to 200); MVPLAB's grant of up to SAR 150,000; TAQADAM's USD 40,000 for accepted teams; AWS, Google and Microsoft credit ceilings with their stated conditions. Each is quoted only in its record.
- **Dated items that will age:** Estrdad's registration window is stated as ending with 2026 (SFH-033); the Sanabil batch shown ran 27 September to 9 December 2026 (SFH-102); Doroob's MLOps session is on 7 December 2026 (SFH-082). Each record says so.
- **Not found open:** RDIA states no open call; Misk and TAQADAM do not say applications are open (TAQADAM offers registration of interest only).

## Automated checks (run on every change)

`tools/build_hub.py --check` fails if any record: misses a required field; reuses an ID or repeats a resource; has a non-https address; uses an unknown category, stage, audience, cost type, source type or verification method; has a malformed date; marks applications as anything but `not-stated`, `closed` or `open-verified:DATE`; says in Arabic that applications are open; lacks the seven scores, each 1 to 3; links to a SAAEA file that does not exist; or mirrors a funding directory entry that is missing, on a different site, or carried with a different date. It also fails if a journey names an unknown record or a missing SAAEA file, or if the generated pages are stale. `tests/test_hub.py` runs these rules, the tier thresholds and the page wiring, and checks that the hub's script makes no network call and uses no storage.

The weekly external-link workflow now covers every hub address through the generated [catalogue](catalogue.md), and lists records due for review with `--due`.

## Page checks

Opened in Chromium (Playwright) at 1280 px and 390 px, Arabic and English: no script errors; no horizontal overflow at 390 px; 72 cards shown; the category "funding" with the stage "idea" leaves 3; a search for "قوى" or "qiwa" leaves 1; each card shows its freshness ("within 90 days"), worked out in the browser. Every card and filter is in the HTML, so the page reads without JavaScript.

## Limits

- One person chose the resources and set the scores. The scores are judgements with published anchors, not measurements.
- 19 records were not re-opened in this round, and the funding directory's own dates apply to them.
- No resource was tried by a founder, and no provider was asked to confirm its record.
- Most English-only records were read on the provider's English page; the Arabic version was not compared.
