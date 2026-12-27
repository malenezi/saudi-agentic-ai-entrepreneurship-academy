# دليل المهارات والأدوات المفتوحة للمؤسس · Open skills and tools directory for founders

Last reviewed: 27 December 2026 · 19 installable skills and 2 skill directories from six outside repositories, 7 outside open-source tools and 2 Saudi validation resources · every entry read from its own repository or page on that date · links only, nothing copied · not yet tried with founders

<div dir="rtl">

## ما هذا الدليل

يجمع هذا الدليل ثلاثة أشياء في موضع واحد: **مهارات جاهزة تُثبَّت في وكيلك البرمجي** (Agent Skills)، و**خريطة لعشرين مهارة ريادية** تدلّك في كل واحدة منها على مورد المرجع أولاً ثم على ما يكمله من خارجه، و**أدوات مفتوحة المصدر** يشغّلها المؤسس على حاسبه. الغاية أن ينتقل المؤسس من فكرة إلى مشروع متحقَّق منه وقابل للتمويل، لا أن يتعلم الذكاء الاصطناعي لذاته.

**ما دخل الدليل وما لم يدخله.** لا يُدرج هنا إلا ما فُتح مستودعه أو صفحته في 27 ديسمبر 2026 وقُرئ منه ترخيصه وما يفعله وما يحتاجه ليعمل. وما ورد في المسودة ولم نجد له رابطاً أو لم يثبت وصفه مذكور في [آخر الصفحة](#ما-لم-يُضف-ولماذا) بسببه. والمصادر في [`SOURCES.md`](../SOURCES.md) بالأرقام A324 إلى A338.

**ما لا يعنيه الإدراج.** قرأنا المستودعات ولم نشغّل الأدوات الخارجية ولم نجرّب المهارات مع مؤسسين. الإدراج يعني أن المورد موجود ومرخّص وموصوف بدقة في ذلك اليوم، لا أنه مُجرَّب أو مُوصى به دون غيره.

## كيف تستعمله

1. **ابدأ بما في المرجع.** لكل مهارة ريادية قالب أو درس أو بطاقة منهجية هنا، مكتوبة للسوق السعودي. الخريطة في [القسم 2](#2-خريطة-المهارات-الريادية-العشرين) تدلّك عليها.
2. **ثبّت مهارة حين تتكرر المهمة.** إن كان وكيلك يقرأ مجلدات `SKILL.md` (Claude Code و Codex و Cursor و Gemini CLI وغيرها)، فمهارات [القسم 1](#1-مهارات-تُثبَّت-في-وكيلك) تجعله يؤدي المهمة بالطريقة نفسها كل مرة.
3. **استعن بأداة خارجية للبحث الثقيل.** أدوات [القسم 4](#4-أدوات-مفتوحة-المصدر-من-خارج-المرجع) تجمع المصادر وتبني النماذج، وكلها تحتاج نموذجاً لغوياً تدفع تكلفته أنت.
4. **الوكيل يقترح وأنت تقرر.** كل رقم يخرجه وكيل عن حجم سوق أو منافس أو نظام يُراجَع على مصدره قبل أن يدخل عرضاً أو قراراً. وما يخص الأنظمة السعودية مرجعه [إطار المعرفة بالسوق السعودي](../02-saudi-market-knowledge-framework/README.md)، لا مخرجات أداة عامة.

## 1. مهارات تُثبَّت في وكيلك

المهارة مجلد فيه ملف `SKILL.md` يقرؤه الوكيل حين تنطبق المهمة. المهارات الاثنتا عشرة في [مختبر المرجع](../05-agentic-ai-lab/skills/README.md) تُلصق في أي مساعد دون تثبيت؛ وما في الجداول أدناه يُثبَّت.

**ابدأ بمستودعي المرجع المرافقين:** [«ريادة»](https://github.com/malenezi/riyada) (مهارات المؤسس بالعربية والإنجليزية مع قوالبها ومدققاتها) و[«بيان»](https://github.com/malenezi/bayan) (العربية والاتجاه في الواجهات والعروض). تفصيل ما يُستخدم منهما في [المستودعات المرافقة](companion-repositories.md). وما يلي يكملهما ولا يكررهما.

### أ. من الفكرة إلى خطة

| المهارة | المصدر والترخيص | ما تفعله للمؤسس |
|---|---|---|
| [`brainstorming`](https://github.com/obra/superpowers/tree/main/skills/brainstorming) | obra/superpowers · MIT | تحوّل فكرة أولية إلى تصوّر منظم بأسئلة مركّزة قبل أي تنفيذ؛ وصفها يشمل ما هو خارج البرمجيات، ومنه المشروع التجاري |
| [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | mattpocock/skills · MIT | مقابلة لا تجامل، تمتحن الخطة أو التصميم حتى تظهر المتطلبات الغامضة والمخاطر المسكوت عنها |
| [`writing-plans`](https://github.com/obra/superpowers/tree/main/skills/writing-plans) | obra/superpowers · MIT | تكتب خطة تنفيذ متعددة الخطوات من مواصفات أو متطلبات قبل لمس الكود |

### ب. بناء المنتج

| المهارة | المصدر والترخيص | ما تفعله للمؤسس |
|---|---|---|
| [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | anthropics/skills · Apache-2.0 | توجّه الوكيل إلى واجهات مقصودة التصميم، وتبعده عن القوالب المكررة التي تُعرف بها الواجهات المولَّدة |
| [Impeccable](https://github.com/pbakaus/impeccable) | pbakaus/impeccable · Apache-2.0 | مفردات تصميم يقود بها المؤسس وكيله، مع أمرَي `critique` و`audit`، وكاشف من 63 قاعدة ثابتة يعمل دون نموذج لغوي |
| [`systematic-debugging`](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) | obra/superpowers · MIT | تُلزم الوكيل بالبحث عن السبب الجذري عند أي خطأ قبل اقتراح إصلاح |
| [`test-driven-development`](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) | obra/superpowers · MIT | الاختبار قبل الكود في كل ميزة أو إصلاح |
| [`verification-before-completion`](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) | obra/superpowers · MIT | تمنع الوكيل من إعلان الإنجاز قبل تشغيل أوامر التحقق وقراءة نتائجها: الدليل قبل الادعاء |
| [`webapp-testing`](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | anthropics/skills · Apache-2.0 | اختبار تطبيق ويب محلي عبر Playwright: التحقق من الواجهة والتقاط لقطات الشاشة |
| [`mcp-builder`](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) | anthropics/skills · Apache-2.0 | دليل بناء خادم MCP يصل الوكيل بخدمة خارجية؛ يكمل [بطاقة البروتوكول](../09-methodology-library/cards/model-context-protocol.md) في مكتبة المنهجيات |

### ج. المستندات والتشغيل وجمع التمويل

| المهارة | المصدر والترخيص | ما تفعله للمؤسس |
|---|---|---|
| [`xlsx`](https://github.com/anthropics/skills/tree/main/skills/xlsx) | anthropics/skills · Apache-2.0 | جداول Excel بمعادلاتها وتنسيقها: نموذج مالي أو تقرير تشغيلي |
| [`pptx`](https://github.com/anthropics/skills/tree/main/skills/pptx) | anthropics/skills · Apache-2.0 | إنشاء عروض PowerPoint وتحريرها، ومنها العرض الاستثماري |
| [`docx`](https://github.com/anthropics/skills/tree/main/skills/docx) | anthropics/skills · Apache-2.0 | مستندات Word وقوالبها |
| [`pdf`](https://github.com/anthropics/skills/tree/main/skills/pdf) | anthropics/skills · Apache-2.0 | قراءة ملفات PDF وإنشاؤها، وتعبئة النماذج واستخراج الجداول |
| [`internal-comms`](https://github.com/anthropics/skills/tree/main/skills/internal-comms) | anthropics/skills · Apache-2.0 | تقارير الحالة وتحديثات القيادة وأصحاب المصلحة من ملاحظات أولية |
| [`doc-coauthoring`](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) | anthropics/skills · Apache-2.0 | مسار منظم لكتابة مقترح أو مواصفات أو وثيقة قرار مع الوكيل |

للعرض الاستثماري بالعربية استعمل مهارة [`arabic-html-slides`](https://github.com/malenezi/bayan/tree/main/skills/arabic-html-slides) في «بيان» و[تمرين B3](../05-agentic-ai-lab/exercises/b3-pitch-deck.md)؛ مهارة `pptx` لا تعالج اتجاه النص العربي بذاتها.

### د. ابنِ مهاراتك

| المهارة | المصدر والترخيص | ما تفعله للمؤسس |
|---|---|---|
| [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | anthropics/skills · Apache-2.0 | تحوّل قائمة تحقق أو إجراء متكرر في منشأتك إلى مهارة، وتقيس أداءها بحالات اختبار |
| [قالب المهارة](https://github.com/anthropics/skills/blob/main/template/SKILL.md) | anthropics/skills | أصغر نقطة بداية: حقلا `name` و`description` ثم التعليمات |
| [`writing-skills`](https://github.com/obra/superpowers/tree/main/skills/writing-skills) | obra/superpowers · MIT | تُستعمل عند إنشاء مهارة أو تعديلها، وللتحقق من أنها تعمل قبل اعتمادها |

من يكتب مهارة عربية يراجع نصها بمهارة [`arabic-ux-writing`](https://github.com/malenezi/bayan/tree/main/skills/arabic-ux-writing) في «بيان»، ويجد أمثلة مكتملة بالعربية والإنجليزية في [مهارات «ريادة»](https://github.com/malenezi/riyada/tree/main/skills).

### هـ. أدلّة تبحث فيها عن غيرها

| الدليل | الترخيص | ما فيه |
|---|---|---|
| [Awesome Claude Skills](https://github.com/ComposioHQ/awesome-claude-skills) | ComposioHQ · Apache-2.0 | قائمة يحررها المجتمع لمهارات في سير عمل الخدمات السحابية والأتمتة وأدوات المطورين. آخر تعديل فيها 24 يوليو 2026 |
| [Awesome Agent Skills](https://github.com/kodustech/awesome-agent-skills) | kodustech · CC0 | قائمة مهارات مصنفة (واجهات، خلفيات، اختبار، أمن، مراجعة كود، ذكاء اصطناعي). منها [`fact-check-x-complete`](https://github.com/ASI2030/Fact-Check-X/tree/main/skills/fact-check-x-complete) لتدقيق الادعاءات بالمصادر، وهي في مستودع صاحبها لا في القائمة |

القائمتان فهرسان لا ضمانان: كل مهارة فيهما لصاحبها، فاقرأ ملفها وترخيصها قبل تثبيتها، فالمهارة تعليمات ينفذها وكيلك على حاسبك.

**التثبيت.** لكل مستودع طريقته، وهي في ملف README عنده وتتغير: Superpowers إضافة (plugin) في متجر Claude الرسمي ومتجر Codex؛ ومهارات Matt Pocock إضافة أو `npx skills@latest add mattpocock/skills`؛ و Impeccable عبر `npx impeccable install`؛ ومهارات Anthropic إضافة في Claude Code أو نسخ للمجلد. لا ننقل الأوامر هنا كاملة حتى لا تتقادم.

## 2. خريطة المهارات الريادية العشرين

عشرون مهارة يحتاجها المؤسس من الفكرة إلى الجاهزية للتمويل، مرتبة على المراحل الست التي تصنَّف بها [مكتبة الموارد](../explore.html). العمود الثاني موطن المهارة في المرجع، والثالث ما يقابلها في «ريادة»، والرابع أداة خارجية من [القسم 4](#4-أدوات-مفتوحة-المصدر-من-خارج-المرجع) إن وُجدت. الخانة الفارغة تعني أننا لم نجد أداة خارجية تحققنا منها.

### اكتشف

| المهارة | في المرجع | في «ريادة» | أداة خارجية |
|---|---|---|---|
| توليد الأفكار وتقييمها · Startup idea generation | [لوحة فكرة المشروع](../04-entrepreneur-toolkit/01-startup-idea-canvas.md)، [تقييم فرص الوكلاء](../04-entrepreneur-toolkit/02-ai-opportunity-assessment.md)، مهارة [ماسح الفرص](../05-agentic-ai-lab/skills/README.md#1-opportunity-scanner) | [`opportunity-discovery`](https://github.com/malenezi/riyada/tree/main/skills/opportunity-discovery) | AI Startup Launchpad |
| بحث السوق · Market research | [تمرين R5](../05-agentic-ai-lab/exercises/r5-market-intelligence.md)، [مجال معلومات السوق](../02-saudi-market-knowledge-framework/11-market-intelligence/README.md) | [`market-research`](https://github.com/malenezi/riyada/tree/main/skills/market-research) | GPT Researcher |
| تقدير حجم السوق · TAM/SAM/SOM | بطاقة [TAM/SAM/SOM](../09-methodology-library/cards/tam-sam-som.md) | [ورقة تقدير السوق](https://github.com/malenezi/riyada/blob/main/templates/market/market-sizing.ar.md) | CaseKit، DeepRecon |
| تحليل المنافسين · Competitor analysis | [مقارنة المنافسين](../04-entrepreneur-toolkit/04-competitor-benchmark.md)، مهارة [مسح المنافسين](../05-agentic-ai-lab/skills/README.md#4-competitor-scan)، [سجل الشركات السعودية](../02-saudi-market-knowledge-framework/11-market-intelligence/saudi-agentic-ai-landscape.md) | [مصفوفة المنافسين](https://github.com/malenezi/riyada/blob/main/templates/market/competitor-matrix.ar.md) | DeepRecon، OpenBusiness |

### تحقّق

| المهارة | في المرجع | في «ريادة» | أداة خارجية |
|---|---|---|---|
| اكتشاف العملاء · Customer discovery | [اكتشاف العملاء](../04-entrepreneur-toolkit/03-customer-discovery.md)، مهارات [دليل المقابلة](../05-agentic-ai-lab/skills/README.md#2-interview-guide-builder) و[ملخّص المقابلات](../05-agentic-ai-lab/skills/README.md#3-interview-synthesiser) و[بروفة المقابلة](../05-agentic-ai-lab/skills/README.md#11-interview-rehearsal)، بطاقة [The Mom Test](../09-methodology-library/cards/the-mom-test.md) | [`opportunity-discovery`](https://github.com/malenezi/riyada/tree/main/skills/opportunity-discovery) | preseed-lab |
| شخصية العميل والعميل المثالي · Persona and ICP | بطاقتا [خريطة التعاطف](../09-methodology-library/cards/empathy-map.md) و[المهام المطلوب إنجازها](../09-methodology-library/cards/jobs-to-be-done.md) | [ملف العميل المثالي](https://github.com/malenezi/riyada/blob/main/templates/gtm/icp-profile.ar.md) | |
| ملاءمة المنتج للسوق · Product-market fit | بطاقة [ملاءمة المنتج للسوق](../09-methodology-library/cards/product-market-fit.md)، [ورقة المؤشرات الأسبوعية](../03-courses/04-scale-and-govern/templates/weekly-kpi-sheet-and-change-log.md) | | |
| التحقق من المشروع · Business validation | [تشخيص الجاهزية](../diagnostic.html)، [بوابات الرحلة](../journey/gates.md)، بطاقة [خريطة الافتراضات](../09-methodology-library/cards/assumption-mapping.md)، [ورقة التخطيط الهجين](../04-entrepreneur-toolkit/13-hybrid-planning-sheet.md) | [بطاقة التجربة](https://github.com/malenezi/riyada/blob/main/templates/discovery/experiment-card.ar.md) | CaseKit، ومهارة `grill-me` |

### ابنِ

| المهارة | في المرجع | في «ريادة» | أداة خارجية |
|---|---|---|---|
| تصميم عرض القيمة · Value proposition | بطاقة [لوحة عرض القيمة](../09-methodology-library/cards/value-proposition-canvas.md)، مقال [بناء المشاريع حول الاحتياجات الحقيقية](../01-academy/building-around-real-needs.md) | [التموضع والرسائل](https://github.com/malenezi/riyada/blob/main/templates/gtm/positioning-messaging.ar.md) | OpenBusiness |
| نموذج العمل التجاري · Business Model Canvas | [نموذج العمل للمشاريع الوكيلية](../04-entrepreneur-toolkit/05-ai-business-model-canvas.md)، بطاقة [نموذج العمل التجاري](../09-methodology-library/cards/business-model-canvas.md) | [`business-planning`](https://github.com/malenezi/riyada/tree/main/skills/business-planning) | OpenBusiness، preseed-lab |
| المخطط المختصر · Lean Canvas | بطاقة [Lean Canvas](../09-methodology-library/cards/lean-canvas.md) | [مخطط النموذج المختصر](https://github.com/malenezi/riyada/blob/main/templates/planning/lean-canvas.ar.md) | |
| تحليل SWOT | بطاقة [تحليل SWOT](../09-methodology-library/cards/swot-analysis.md) | | AI Startup Launchpad |
| تحديد نطاق المنتج الأولي · MVP scoping | [مخطط المنتج الأولي](../04-entrepreneur-toolkit/07-ai-mvp-blueprint.md)، بطاقة [المنتج الأولي](../09-methodology-library/cards/minimum-viable-product.md)، مقال [التصميم منخفض الدقة](../03-courses/low-fidelity-design-guide.md) | | مهارة `brainstorming` |

### سوّق

| المهارة | في المرجع | في «ريادة» | أداة خارجية |
|---|---|---|---|
| تصميم نموذج الإيراد · Revenue model | مهارة [مدرّب التسعير](../05-agentic-ai-lab/skills/README.md#8-pricing-coach)، [دليل التسعير والاقتصاديات](../guides/05-price-an-agent-and-estimate-economics.md)، بطاقة [نماذج التسعير والإيراد](../09-methodology-library/cards/pricing-and-revenue-models.md) | | OpenBusiness |
| دخول السوق · Go-to-market | [دليل طرح المنتج](../guides/10-take-an-agentic-product-to-market.md)، [خطة أول عشرة عملاء](../04-entrepreneur-toolkit/11-first-ten-customers-plan.md)، مقال [Founder Closer](../03-courses/founder-closer-guide.md) | [`go-to-market`](https://github.com/malenezi/riyada/tree/main/skills/go-to-market) | |
| تموضع العلامة · Brand positioning | بطاقة [دخول السوق](../09-methodology-library/cards/go-to-market.md) | [التموضع والرسائل](https://github.com/malenezi/riyada/blob/main/templates/gtm/positioning-messaging.ar.md)؛ وللنص العربي [`arabic-ux-writing`](https://github.com/malenezi/bayan/tree/main/skills/arabic-ux-writing) في «بيان» | |

### شغّل وتوسّع

| المهارة | في المرجع | في «ريادة» | أداة خارجية |
|---|---|---|---|
| خطة العمل · Business plan | [دليل تخطيط المؤسس](../03-courses/founder-planning-guide.md) | [خطة العمل](https://github.com/malenezi/riyada/blob/main/templates/planning/business-plan.ar.md) | |
| النمذجة المالية · Financial modelling | [اقتصاديات الوحدة](../04-entrepreneur-toolkit/06-unit-economics.md) وحاسباتها، [تمرين R4](../05-agentic-ai-lab/exercises/r4-financial-model.md) | [`financial-modeling`](https://github.com/malenezi/riyada/tree/main/skills/financial-modeling) | CaseKit، ومهارة `xlsx` |
| العرض الاستثماري · Pitch deck | [هيكل العرض الاستثماري](../04-entrepreneur-toolkit/08-pitch-deck-outline.md)، مهارة [غرفة العرض](../05-agentic-ai-lab/skills/README.md#10-pitch-challenger)، [تمرين B3](../05-agentic-ai-lab/exercises/b3-pitch-deck.md) | [`fundraising`](https://github.com/malenezi/riyada/tree/main/skills/fundraising) | VentureValuator، preseed-lab |
| الجاهزية لجمع التمويل · Fundraising readiness | [ملف الفحص التقني](../04-entrepreneur-toolkit/12-agentic-due-diligence-pack.md)، [دليل التمويل الموثّق](../02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md)، [تمويل الذكاء الاصطناعي في المملكة](../02-saudi-market-knowledge-framework/06-funding-investment/saudi-ai-vc-funding.ar.md) | [قائمة غرفة البيانات](https://github.com/malenezi/riyada/blob/main/templates/fundraising/data-room-checklist.ar.md) | preseed-lab |

## 3. موارد سعودية للتحقق من الطلب

| المورد | الجهة | ما هو | ما تحققنا منه |
|---|---|---|---|
| [سلوك البحث](https://salla.com/tools/search-behavior) | سلة، ضمن «أدوات التجار» | ما يبحث عنه المشتري في المملكة في 12 قطاعاً (العبايات، العطور، الأزياء، الجمال، الأغذية والقهوة، الإلكترونيات، المنزل والديكور، الأطفال، الهدايا، الرياضة، المجوهرات، الحيوانات الأليفة): متوسط البحث الشهري وعبارات البحث الصاعدة | الصفحة تذكر مصادرها (بيانات إعلانات Google للمملكة، و Google Trends، واقتراحات الإكمال، و Semrush لمجاميع القطاعات)، وأنها تُحدَّث شهرياً، وأنها مجانية بلا تسجيل. قُرئت آلياً في 27 ديسمبر 2026 (A337) |
| [نموذج دراسة الجدوى](https://www.monshaat.gov.sa/en/node/13993) | «منشآت» | نموذج يوضح مكونات دراسة الجدوى للمشروع، بملف عربي وآخر إنجليزي | الصفحة قُرئت من نسخة محفوظة؛ التنزيل يتطلب الدخول بالملف الموحد، فلم نفتح الملف نفسه ولا نصف أقسامه (A338) |

حجم البحث دليل اهتمام لا دليل شراء: استعمله لاختيار القطاع وصياغة أسئلة المقابلات، ثم تحقق بـ[مقابلات العملاء](../04-entrepreneur-toolkit/03-customer-discovery.md) و[بوابات الرحلة](../journey/gates.md). وبقية الموارد السعودية الخارجية، ومنها سبعة للتحقق من الفكرة، في [مركز موارد المؤسس](../hub.html).

## 4. أدوات مفتوحة المصدر من خارج المرجع

تطبيقات وحزم يشغّلها المؤسس بنفسه، وليست مهارات. **كلها تحتاج نموذجاً لغوياً بمفتاح أو حساب، ولم نشغّل أياً منها.** الصف الأول والثاني مشروعان موثّقان بترخيص واضح؛ والخمسة بعدهما مشاريع فردية ناشئة تُذكر لفكرتها، فاقرأ كودها قبل الاعتماد عليها.

| الأداة | نوعها | الترخيص | ما تفعله | ما تحتاجه | آخر تعديل |
|---|---|---|---|---|---|
| [GPT Researcher](https://github.com/assafelovic/gpt-researcher) | وكيل بحث معمّق، تطبيق كامل | Apache-2.0 | يبحث في الويب والمصادر المحلية ويكتب تقريراً بمراجعه؛ ملف README متاح بالعربية | Python؛ مفتاح OpenAI ومفتاح Tavily في الإعداد الافتراضي | 26 ديسمبر 2026 |
| [OpenBusiness](https://github.com/wanikua/OpenBusiness) | أداة سطر أوامر (`openbusiness` على PyPI، الإصدار 0.1.0) | MIT | تأخذ اسم شركة ونطاقها وتخرج تقرير نموذج عمل (عرض القيمة، دخول السوق، اقتصاديات الوحدة، لوحة النموذج)، وتصنّف كل ادعاء: موثّق أو مستنتَج أو مفقود. تحلل شركة قائمة، فهي أنفع لدراسة منافس منها لصياغة فكرتك | مفتاح OpenAI أو Anthropic أو DeepSeek؛ Tavily و Firecrawl اختياريان | 2 يونيو 2026 |
| [CaseKit](https://github.com/Faeif/casekit) | حزمة مهارات وقوالب مع خادم MCP | MIT | سجل أدلة بمصادر أولية، وخمسة نماذج Excel، وتقدير سوق من الأسفل إلى الأعلى، ومهارات للتحقق والعرض؛ كُتبت لمسابقات الحالات وعروض المشاريع | Python ووكيل يقرأ المهارات | 2 سبتمبر 2026 |
| [preseed-lab](https://github.com/david-diazd/preseed-lab) | مجموعة وكلاء تعمل داخل Claude Code | MIT بنص README؛ لا ملف LICENSE في المستودع | وكلاء بأدوار (رئيس تنفيذي، تقني، تسويق، قانوني، مالي) لاكتشاف العملاء وتقدير السوق ونموذج العمل والعرض وغرفة البيانات، ووكلاء يحاكون ملاحظات المستثمر. من مبادرة Startup Canarias، فسياقه القانوني والتمويلي ليس سعودياً | Claude Code | 8 سبتمبر 2026 |
| [VentureValuator](https://github.com/riddhi2106/VentureValuator) | تطبيق كامل | MIT بنص README؛ لا ملف LICENSE في المستودع | يقرأ عرضاً استثمارياً بصيغة PDF ويستخرج بياناته، ويبني توقعاً لـ24 شهراً بثلاثة سيناريوهات، ويمتحنه بوكيل يؤدي دور مستثمر متشكك | Python، ومفتاح نموذج أو حساب ChatGPT | 31 يوليو 2026 |
| [AI Startup Launchpad](https://github.com/dakshita01/ai-startup-launchpad) | تطبيق ويب صغير | MIT | يحوّل وصف فكرة إلى ثمانية أقسام: المشكلة، الجمهور، عرض القيمة، SWOT، خصائص المنتج الأولي، نموذج الإيراد، عرض مختصر. ناتجه مسودة نقاش بلا مصادر | مفتاح Gemini | 24 سبتمبر 2026 |
| [DeepRecon](https://github.com/npow/deeprecon) | تطبيق ويب | MIT بنص README؛ لا ملف LICENSE في المستودع | خرائط تنافسية لقطاعات الشركات الناشئة، وفحص لفكرة يخرج تحليل فجوات وتقريراً فيه TAM/SAM/SOM | Node ومفاتيح نماذج | 9 مايو 2026 |

**قبل أن تعتمد على أي منها:** الأرقام التي تخرجها عن السوق السعودي تُراجَع على مصادرها؛ وبيانات عملائك لا تُرسل إلى نموذج خارجي قبل قراءة [دليل حماية البيانات للمؤسس](../02-saudi-market-knowledge-framework/03-data-protection-pdpl/pdpl-founder-guide.ar.md)؛ والمستودع الذي لا ملف ترخيص فيه لا يُبنى عليه منتج قبل سؤال صاحبه.

## ما لم يُضف ولماذا

| ما ورد في المسودة | السبب |
|---|---|
| نموذج دراسة الجدوى من بنك التنمية الاجتماعية | لم نجد الملف على موقع البنك. أُدرج بدله نموذج «منشآت» أعلاه |
| منشئ نموذج العمل التجاري بالعربية (ستة قوالب، تصدير PNG و PDF) | وصلت المسودة باسمه دون رابط، ولم يُعثر عليه بالبحث. في المرجع [قالب النموذج](../04-entrepreneur-toolkit/05-ai-business-model-canvas.md) و[أدوات المشروع في المتصفح](../tools.html) |
| لوحة عرض القيمة من Brand Code، وقالب تحليل المنافسين من Takteek | الاسمان دون رابط، ولم يُعثر على الصفحتين |
| «درب» Darb: منصة وكلاء مفتوحة للمؤسسين السعوديين | لم يُعثر على مستودع بهذا الوصف على GitHub. الموجود باسم Darb شركة بطاقات مصروفات، وليست المقصودة |
| مستودع Lean Canvas | الاسم دون رابط، وما وُجد بالبحث لا يصلح. قالب «ريادة» في الخريطة يغني عنه |
| Arabic.AI ومنصة «سدو» | Arabic.AI شركة مقرها دبي أعلنت منصة وكلاء للمؤسسات في أبريل 2025؛ لم نجد اسم «سدو» ولا مورداً مجانياً منها للمؤسس. منصة تجارية للمنشآت الكبيرة، فليست من هذا الدليل |
| «AI Skills for Founders» (التحقق من الفكرة، العرض والإطلاق) | العنوانان دون رابط ودون جهة. ما يصفانه موجود في [دليل اكتشاف الفرصة والتحقق منها](../guides/01-discover-and-validate-an-opportunity.md) و[دليل طرح المنتج](../guides/10-take-an-agentic-product-to-market.md) |
| مطابقة الأنظمة بالذكاء الاصطناعي، وهندسة التعليمات بالعربية واللهجات | ليسا مورداً خارجياً: الأول موطنه [إطار المعرفة](../02-saudi-market-knowledge-framework/README.md) ومهارة [الفحص الأولي لحماية البيانات](../05-agentic-ai-lab/skills/README.md#9-pdpl-pre-check)، والثاني [الدرس 2.2](../03-courses/02-build/lessons/2-2-context-engineering-in-arabic.md) |

من يعرف رابط أحدها [يفتح بلاغاً](https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=resource-update.md) به، فنقرؤه ونضيفه.

## قاعدة هذه الصفحة

يُذكر المورد لنفعه للمؤسس فقط: لا روابط تسويقية، ولا ترتيب مفاضلة، ولا ترويج. يدخل المورد بعد فتح مستودعه أو صفحته وقراءة ترخيصه، ويُكتب بجانبه ما لم نتحقق منه. تُراجَع الصفحة مع كل إصدار، ويُحذف ما أُرشف مستودعه أو تغيّر ترخيصه.

</div>

## In English

One page for three things: **agent skills a founder installs** in a coding agent, **a map of twenty founder skills** that points first to the Academy's own resource and then to what complements it, and **outside open-source tools** a founder runs. The aim is execution: from an idea to a validated, fundable venture.

**What is listed.** Only what was opened on 27 December 2026 and read for its licence, what it does and what it needs. The repositories were read, not run, and nothing was tried with founders. Listing means the resource exists, is licensed and is described accurately on that date. Sources are A324 to A338 in [`SOURCES.md`](../SOURCES.md); items from the draft that could not be found or confirmed are listed at the end with the reason.

**Use it in this order:** the Academy's own template, lesson or method card first (written for the Saudi market); an installable skill when a job repeats; an outside tool for heavy research. The agent proposes and the founder decides. Anything regulatory comes from the [Saudi market knowledge framework](../02-saudi-market-knowledge-framework/README.md), never from a general tool's output.

### Installable skills

Start with the Academy's companions, [Riyada](https://github.com/malenezi/riyada) and [Bayan](https://github.com/malenezi/bayan) ([how they map](companion-repositories.md)). The skills below add to them.

| Source | Licence | Skills listed | Read at |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0, stated per skill, the four document skills included | `frontend-design`, `webapp-testing`, `mcp-builder`, `xlsx`, `pptx`, `docx`, `pdf`, `internal-comms`, `doc-coauthoring`, `skill-creator`, and the `template/SKILL.md` starter | `719bc4d`, 22 Dec 2026 |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | `brainstorming`, `writing-plans`, `systematic-debugging`, `test-driven-development`, `verification-before-completion`, `writing-skills` | `522986d`, 11 Dec 2026 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | `grill-me` (it now calls the repository's `grilling` skill) | `688f28b`, 23 Dec 2026 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Design vocabulary, `critique` and `audit`, and a 63-rule detector that runs without a model | `6e77654`, 27 Dec 2026 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | Apache-2.0 | A community list; last commit 24 July 2026 | `be2a406` |
| [kodustech/awesome-agent-skills](https://github.com/kodustech/awesome-agent-skills) | CC0 | A categorised list; it links `fact-check-x-complete`, which lives in ASI2030/Fact-Check-X | `40b93f9`, 1 Oct 2026 |

The two lists are indexes, not endorsements: a skill is a set of instructions your agent carries out on your machine, so read it and its licence before installing. Install commands are in each repository's README and change; they are not repeated here. For Arabic decks use Bayan's `arabic-html-slides`; the `pptx` skill does not handle right-to-left text by itself.

### The twenty founder skills

The Arabic tables above map each skill to the Academy's resource, Riyada's counterpart and an outside tool where one was verified, across the six stages the Academy uses: **Discover** (idea generation, market research, market sizing, competitor analysis), **Validate** (customer discovery, persona and ICP, product-market fit, business validation), **Build** (value proposition, Business Model Canvas, Lean Canvas, SWOT, MVP scoping), **Commercialise** (revenue model, go-to-market, brand positioning), **Operate and scale** (business plan, financial modelling, pitch deck, fundraising readiness). An empty cell means no outside tool was verified for that skill.

### Saudi validation resources

- [Salla's search behaviour tool](https://salla.com/tools/search-behavior): what shoppers in the Kingdom search for in 12 sectors, with monthly volume and rising phrases; the page names its data sources, says it is updated monthly, and is free without sign-up (A337). Search volume shows interest, not purchase.
- [Monsha'at's feasibility study model](https://www.monshaat.gov.sa/en/node/13993): Arabic and English files; download needs the unified profile login, so the file itself was not opened (A338).

### Outside open-source tools

Seven tools, all needing a language model through a key or an account, none run by us. Two are documented projects with a licence file: [GPT Researcher](https://github.com/assafelovic/gpt-researcher) (Apache-2.0, deep research with citations, Arabic README) and [OpenBusiness](https://github.com/wanikua/OpenBusiness) (MIT, a CLI that reports a named company's business model and labels each claim verified, inferred or missing). Five are early personal projects listed for their idea: [CaseKit](https://github.com/Faeif/casekit) (MIT), [preseed-lab](https://github.com/david-diazd/preseed-lab), [VentureValuator](https://github.com/riddhi2106/VentureValuator), [AI Startup Launchpad](https://github.com/dakshita01/ai-startup-launchpad) (MIT) and [DeepRecon](https://github.com/npow/deeprecon). Three of the five state MIT in the README but carry no licence file; the Arabic table says which. Check any Saudi market figure they produce against its source, and read the [PDPL founder guide](../02-saudi-market-knowledge-framework/03-data-protection-pdpl/pdpl-founder-guide.md) before sending customer data to an outside model.

### Not added

Named in the draft without a link and not found by search: the Social Development Bank feasibility template (Monsha'at's model is listed instead), an Arabic Business Model Canvas builder, Brand Code's value proposition canvas, Takteek's competitor template, an open-source platform called Darb, and a Lean Canvas repository. Arabic.AI is a Dubai-based enterprise platform, not a free founder resource, and the name "Sadu" was not found. "AI Skills for Founders" had no link or publisher; the Academy's guides [1](../guides/01-discover-and-validate-an-opportunity.md) and [10](../guides/10-take-an-agentic-product-to-market.md) cover the same ground.

**Rule for this page.** Listed for usefulness to a founder only: no affiliate links, no rankings, no promotion. An entry goes in after its repository or page is opened and its licence read, and what was not checked is written beside it.
