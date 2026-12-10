# قابلية الاكتشاف · Search and discoverability

**Status:** 3 December 2026 · Updated the same day: static pages built (the first Horizon 2 item) · Updated 4 December 2026: indexing re-checked in Search Console; Firefox and WebKit checks (the last Horizon 2 items)

<div dir="rtl">

يجب أن يجد الموقعَ من يبحث عن إجابة عملية، لا من يعرف اسمه فقط. كانت معظم الصفحات تُعرض في المتصفح من ملفات Markdown عبر `read.html`، فلا ترى محركات البحث نصها كاملاً. ومنذ 3 ديسمبر 2026 صار لكل ملف صفحة ثابتة بعنوانها في `pages/`.

</div>

## Done in this change

| Measure | Where |
|---|---|
| Landing pages that answer "what can I do here" in their first screen, in Arabic and English, with the questions as headings | `index.html`, `index.en.html` |
| A static, crawlable directory listing every major resource with titles and descriptions in both languages, embedded in the HTML | `explore.html`, `explore.en.html` |
| Canonical URLs, `hreflang` pairs, Open Graph and JSON-LD (`WebSite`, plus `ItemList` of the question guides) | Landing pages, directory |
| A sitemap of the landing pages, the directory, the library, the workbook and the static page of every Markdown file | `sitemap.xml`, built by `tools/build_site.py` |
| Ten question pages whose titles are the questions people type | `guides/` |
| Topic clusters linking lessons, framework pages, tools and cards around one question | `guides/`, `knowledge/` |
| Breadcrumbs (already in the reader) and related-resource links at the end of every guide | `read.html`, `guides/` |
| Client-side search: page titles and headings (reader), resource titles and descriptions (directory) | `read.html`, `explore.html` |

`robots.txt` is not added: on a GitHub Pages project site it would sit under the project path, where crawlers do not read it. Submit `sitemap.xml` through Google Search Console and Bing Webmaster Tools instead.

## Topic clusters

| Cluster (search intent) | Arabic phrasing people use | Hub |
|---|---|---|
| How to start an AI startup in Saudi Arabia | كيف أبدأ شركة ذكاء اصطناعي في السعودية | [Guide 6](../guides/06-start-an-ai-native-company.md) |
| How to build an AI agent in Arabic | بناء وكيل ذكاء اصطناعي بالعربي | [Guide 3](../guides/03-build-your-first-agent.md) |
| AI automation opportunities for Saudi SMEs | الذكاء الاصطناعي للمنشآت الصغيرة والمتوسطة | [Guide 2](../guides/02-agentic-ai-in-your-business.md) |
| Saudi AI regulations for entrepreneurs | أنظمة الذكاء الاصطناعي في السعودية، نظام حماية البيانات الشخصية | [Guide 4](../guides/04-saudi-regulations-for-ai-founders.md) |
| How to price an AI agent | تسعير الوكيل الذكي، تكلفة الذكاء الاصطناعي | [Guide 5](../guides/05-price-an-agent-and-estimate-economics.md) |
| Agentic AI business models | نماذج أعمال الذكاء الاصطناعي الوكيلي | [Lesson 3.2](../03-courses/03-launch/lessons/3-2-business-models-for-agentic-ventures.md) |
| How to evaluate an AI agent | تقييم الوكيل الذكي واختباره | [Guide 7](../guides/07-evaluate-an-agent-before-deployment.md) |
| How to deploy an AI agent in a business | تشغيل وكيل ذكي في منشأة | [Guide 8](../guides/08-integrate-an-agent-into-a-workflow.md) |
| How to build an AI-native company | المنشأة القائمة على الوكلاء | [Lesson 4.1](../03-courses/04-scale-and-govern/lessons/4-1-the-agent-operated-company.md) |
| Saudi AI entrepreneurship opportunities and cases | فرص ريادة الأعمال بالذكاء الاصطناعي في السعودية | [Guide 9](../guides/09-saudi-agentic-ai-cases.md) |

No page was written for a keyword alone. Each hub routes to material that already existed.

## Static pages (done, 3 December 2026)

Every Markdown file now has its own static page, `pages/<path>.html`, built by `tools/build_pages.py`. It renders with the same parser the reader uses (`marked`, vendored), run under Node through `tools/render_markdown.js`. Each page has its own title, a description taken from its first paragraph, a canonical URL, `Article` and `BreadcrumbList` structured data, breadcrumbs, the site's top bar and the title search box. Links between pages point at the static pages; code and data files open on GitHub.

- The landing pages, the directory and the sitemap link to the static pages directly.
- `read.html?p=<path>` forwards to the static page, so every link shared before 3 December still works. `&live=1` renders from the repository in the browser as before.
- `tests/test_pages.py` fails if a page is missing, stale or orphaned, or if any link or anchor in the 499 pages does not resolve. CI runs `tools/build_pages.py --check` with the runner's Node.
- The pages are marked `linguist-generated`, so GitHub's language bar still counts only hand-written files.

## Search indexing (re-checked 4 December 2026)

Read in the owner's Search Console on 4 December 2026:

| What | Finding |
|---|---|
| The sitemap file | Served as valid XML with 521 URLs, over HTTPS. `malenezi.github.io/robots.txt` does not exist (404), which crawlers read as "everything allowed" |
| URL inspection of the home page | **"URL is on Google"**: indexed, served over HTTPS |
| URL inspection of `sitemap.xml` | **"URL is on Google"**: Googlebot has fetched the file itself |
| Sitemaps report | Two submissions: `/sitemap.xml` (4 December) and `/blob/main/sitemap.xml` (3 December, a GitHub file address that is not on the site). Both still show "Couldn't fetch", 0 pages discovered |
| Overview | 4 pages served over HTTPS; one valid breadcrumb; page indexing "processing data" |

**Reading.** The site is crawlable and already indexed; nothing in the repository blocks Google. "Couldn't fetch" on a newly verified property usually clears once Google processes the submission, so **nothing is changed in the repository.** Re-read the Sitemaps report after a week. If `/sitemap.xml` still shows "Couldn't fetch" then, remove it and submit it again. The `/blob/main/sitemap.xml` entry can be removed now; it will never resolve.

**Bing Webmaster Tools** needs the owner to sign in, accept Microsoft's terms and, for the quickest route, let it import the verified site from Search Console. That is the owner's step (about five minutes). Once the site is added there, submit the same sitemap address.

## Browser checks (4 December 2026)

`tools/check_browsers.py` serves the repository locally, adds an error catcher to every page, and checks eleven pages (both landing pages, both diagnostics running a sample scenario to a report that links to the hub, both hubs opened on a "for your gaps" link, the browser tools, both directories, the roadmap and a guide) for script errors, horizontal overflow and rendered content. Each page is checked at 1280 px and inside a 390 px frame, because desktop browsers will not shrink a window to phone width.

| Browser | Engine | Result |
|---|---|---|
| Firefox 161 | Gecko | 22 of 22 pass |
| WebKitGTK MiniBrowser 2.52 | WebKit, the engine Safari uses | 22 of 22 pass |
| Chromium (Playwright) | Blink | Roadmap, English landing page and adoption kit re-checked at 390 px after the fixes: no overflow |

**Found and fixed on the way:** (1) on static pages, a list whose items read in the other direction (an English list on an Arabic page) placed its markers outside the text column; a CSS rule now sets the list's direction from its first item (`assets/site/page.css`), which affected every bilingual page. (2) The evidence-levels table on the English landing page ran 2 px past a 390 px screen; its cells now wrap on narrow screens (`tools/build_site.py`).

**Limits.** WebKitGTK shares Safari's engine but is not Safari: no check ran on macOS or an iPhone. The checks are automated and look for errors and layout, not for how comfortable a page is to read. Re-run with `xvfb-run -a python3 tools/check_browsers.py` after changes to the site's scripts or styles.

## Founder pages and shareable resources (10 December 2026)

- Six new indexable pages (`start`, `quick-wins`, `cases`, each in Arabic and English) with canonical, hreflang, Open Graph, Twitter card and `ItemList` structured data, listed in the sitemap.
- Every section of those pages has a stable anchor (`start.html#build`, `quick-wins.html#pilot`, `cases.html#appointments`), so one journey, one experience or one problem can be shared on WhatsApp or LinkedIn without the homepage.
- The library's filters are in the address (`explore.html?type=external&q=تمويل`), so a filtered view is shareable too. Every resource already had its own static page; external records open on their hub card (`hub.html#SFH-001`).
- One navigation on every generated page gives search engines and visitors the same internal links. Details in [the founder experience architecture](founder-experience.md).

## Still to do

Measure which questions bring visitors (once level 1 measurement allows it); add the site to Bing Webmaster Tools (the owner's sign-in); re-read the Search Console sitemap status after a week.
