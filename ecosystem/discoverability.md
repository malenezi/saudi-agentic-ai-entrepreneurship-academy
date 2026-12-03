# قابلية الاكتشاف · Search and discoverability

**Status:** 3 December 2026 · Updated the same day: static pages built (the first Horizon 2 item)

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

## Still to do

Show verification dates in the directory and filter by them; measure which questions bring visitors (once level 1 measurement exists); submit `sitemap.xml` to Google Search Console and Bing Webmaster Tools, which needs the owner's accounts.
