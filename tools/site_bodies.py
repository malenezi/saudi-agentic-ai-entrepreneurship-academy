# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The bodies of the two landing pages, kept apart from tools/build_site.py so the generator stays readable.

Order of a landing page (31 December 2026): the hero; the three front doors; seven sections of the reference, the
optional courses last; who it serves; institutions; six featured resources; a closing call to action; evidence and
transparency; contributing. The detailed sections that made up the earlier page follow, word for word, each
folded in a <details> element so the page is short to scan. The three pathways and the first 60 minutes, which led
the page from 15 to 31 December, are the first two folds. The Opportunity Exchange and the Venture Challenge are
linked from the roadmap, the ecosystem page and the READMEs until Horizon 4 opens them.

Placeholders in braces are filled by tools/build_site.py: counts and lists come from the resource catalog
(tools/build_catalog.py), the deck cards from tools/build_slides.py. Edit here, then run
    python3 tools/build_site.py
"""

BODY_AR = r'''<body class="home wide">
{HEADER}
<main id="main">
<div class="hero home-hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي <bdi dir="ltr" lang="en">(SAAEA)</bdi></p>
      <h1>ابنِ مشروعك بالذكاء الاصطناعي. ابدأ من هنا.</h1>
      <p class="lead">مرجع مفتوح ومجاني، محتواه باللغة العربية أساساً، يساعد رواد الأعمال والمطورين والمنشآت على اكتشاف الفرص وبناء وكلاء الذكاء الاصطناعي وتطوير مشاريع مستدامة في المملكة العربية السعودية.</p>
      <p class="tagline">تعلّم. ابنِ. أطلق.</p>
      <div class="actions">
        <a class="btn" href="diagnostic.html">شخّص مشروعك</a>
        <a class="btn ghost" href="explore.html">تصفّح كل الموارد</a>
      </div>
      <p class="free">مجاناً، دون تسجيل، ودون انتظار فوج.</p>
    </div>
    <img src="assets/brand/saaea-banner.jpg" alt="شعار الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي (SAAEA): تعلّم، ابنِ، انطلق" width="1024" height="576">
  </div>
</div>
<div class="wrap">
  <section class="choose" aria-labelledby="h-journey">
    <h2 id="h-journey">من أين تبدأ؟</h2>
    <p>ثلاثة أبواب. ادخل من أقربها إلى حالك اليوم، وبقية المرجع تصل إليها من داخلها.</p>
    <ul class="paths">
      <li><a class="p1" href="diagnostic.html"><span class="k">1</span><span class="t">شخّص مشروعك</span><span class="d">ثلاثون سؤالاً عن الأدلة التي بين يديك، ثم تقرير بالفجوات الحرجة لمرحلتك وخطة لثلاثين يوماً. نحو عشرين دقيقة، ولا يُرسل أي جواب.</span><span class="who">لمن لديه فكرة أو مشروع ويريد أن يعرف ما ينقصه</span><span class="go">ابدأ التشخيص</span></a></li>
      <li><a class="p2" href="pages/guides/README.html"><span class="k">2</span><span class="t">عندي سؤال</span><span class="d">عشرة أدلة، يبدأ كل منها من سؤال عملي: ثلاث خطوات لجلسة واحدة تنتهي بمخرج ملموس.</span><span class="who">لمن يعرف ما يريد إنجازه</span><span class="go">اختر سؤالك</span></a></li>
      <li><a class="p3" href="hub.html"><span class="k">3</span><span class="t">ابحث عن برنامج أو ممول</span><span class="d"><bdi dir="ltr">{N_HUB}</bdi> مورداً خارجياً: أين تؤسس، ومن يموّل، وأي منصة للتوظيف والضريبة والمنافسات. لكل مورد تاريخ تحقق.</span><span class="who">لمن يبحث عن جهة أو تمويل أو منصة حكومية</span><span class="go">افتح مركز الموارد</span></a></li>
    </ul>
  </section>

  <p class="note">مبادرة شخصية مستقلة أسّسها ويشرف عليها أ.د. ممدوح العنزي. ليست جهة حكومية، ولا تمثل أي جهة، ولا تحمل اعتماد أي جهة. المحتوى تعليمي، وليس استشارة نظامية أو ضريبية أو مالية.</p>

  <section aria-labelledby="h-explore">
    <h2 id="h-explore">تصفّح المرجع</h2>
    <p>سبعة أقسام تعرفها من اسمها. كل ما فيها متاح اليوم، ويُستخدم كل مورد وحده.</p>
    <ul class="grid four cats">
      <li><a href="venture/index.html"><span class="t">أدوات عملية</span><span class="d">أدوات رحلة المشروع والحاسبات، تعمل في متصفحك ولا تُرسل ما تدخله.</span></a></li>
      <li><a href="pages/05-agentic-ai-lab/README.html"><span class="t">مختبرات الوكلاء الأذكياء</span><span class="d"><bdi dir="ltr">{N_LABS}</bdi> مختبرات تعمل دون مفتاح <bdi dir="ltr" lang="en">API</bdi>، وقوالب وكلاء قابلة للتشغيل، وتمارين.</span></a></li>
      <li><a href="library.html"><span class="t">أطر ومنهجيات الأعمال</span><span class="d"><bdi dir="ltr">{N_CARDS}</bdi> بطاقة منهجية، لكل منها مصدرها وقالبها ومثالها.</span></a></li>
      <li><a href="cases.html"><span class="t">دراسات الحالة</span><span class="d"><bdi dir="ltr">{N_CASES}</bdi> حالة تشغيل، <bdi dir="ltr">{N_SAUDI}</bdi> منها سعودية، مرتبة بحسب المشكلة التجارية.</span></a></li>
      <li><a href="pages/02-saudi-market-knowledge-framework/README.html"><span class="t">الأعمال والأنظمة في المملكة</span><span class="d"><bdi dir="ltr">{N_DOMAINS}</bdi> مجالاً، لكل معلومة فيها مصدر رسمي وتاريخ تحقق.</span></a></li>
      <li><a href="pages/04-entrepreneur-toolkit/README.html"><span class="t">موارد المؤسس</span><span class="d"><bdi dir="ltr">{N_TEMPLATES}</bdi> قالباً ثنائي اللغة، و<bdi dir="ltr">{N_AGENTS}</bdi> وكيلاً مساعداً للمؤسس.</span></a></li>
      <li><a href="pages/03-courses/README.html"><span class="t">المقررات (اختيارية)</span><span class="d"><bdi dir="ltr">{N_LESSONS}</bdi> درساً في أربعة مقررات متتابعة، بعروضها التقديمية.</span></a></li>
    </ul>
    <p class="more"><a href="explore.html">كل الموارد في مكتبة واحدة تُبحث وتُصفّى</a></p>
  </section>

  <section aria-labelledby="h-who">
    <h2 id="h-who">لمن هذا المرجع؟</h2>
    <p>اختر دورك لترى الموارد التي تناسبه في المكتبة.</p>
    <ul class="chips">
      <li><a href="explore.html?aud=founder"><b>رواد الأعمال</b><span>يكتشفون فرصة ويتحققون منها</span></a></li>
      <li><a href="explore.html?aud=developer"><b>المطورون</b><span>يصممون الوكلاء ويبنونها ويقيّمونها</span></a></li>
      <li><a href="explore.html?aud=student"><b>الطلاب</b><span>يتعلمون ويبنون قدرات عملية</span></a></li>
      <li><a href="explore.html?aud=sme"><b>المنشآت الصغيرة والمتوسطة</b><span>تحدد أعمالاً متكررة يتولاها وكيل</span></a></li>
      <li><a href="institutions.html"><b>الجامعات</b><span>تستخدم المقررات وأدلة المدرّس في برامجها</span></a></li>
      <li><a href="explore.html?aud=incubator"><b>الحاضنات والمسرّعات</b><span>تدعم المشاريع في محافظها</span></a></li>
      <li><a href="explore.html?aud=trainer"><b>المعلمون والمدرّبون</b><span>يقدّمون المحتوى لمجموعاتهم</span></a></li>
    </ul>
    <p class="more"><a href="pathways.html#routes">مسارات مقترحة بحسب دورك</a><a href="explore.html?aud=startup">مؤسس شركة ناشئة</a><a href="explore.html?aud=consultant">مستشار</a><a href="explore.html?aud=researcher">باحث</a><a href="explore.html?aud=investor">مستثمر</a></p>
  </section>

  <section class="band" aria-labelledby="h-inst">
    <h2 id="h-inst">للجامعات والجهات</h2>
    <p>المرجع مورد تعليمي مفتوح، برخصة تجيز النسخ والتعديل مع نسبة العمل إلى مصدره. استخدموا موارده القائمة لتعينوا مجتمعكم على التعلّم والتجربة وبناء مشاريع قائمة على الذكاء الاصطناعي: من جلسة في ساعة إلى فصل دراسي كامل.</p>
    <div class="actions">
      <a class="btn" href="institutions.html">كيف تستخدمها جهتكم</a>
      <a class="btn line" href="pages/08-community/institutional-adoption-package.html">حقيبة التبنّي المؤسسي</a>
    </div>
    <p class="src">لم تقدّم أي جهة هذه المواد في برنامج حتى الآن، ولا توجد شراكات ولا اعتمادات.</p>
  </section>

  <section aria-labelledby="h-featured">
    <h2 id="h-featured">موارد عملية مختارة</h2>
    <p>ستة موارد تُفتح وتُستخدم الآن.</p>
    <ul class="grid">
      <li><a href="diagnostic.html"><span class="meta">لا تعرف من أين تبدأ؟</span><span class="t">شخّص جاهزية مشروعك للسوق السعودي</span><span class="d">ثلاثون سؤالاً عن الأدلة التي بين يديك في ستة أبعاد، وتقرير بالفجوات الحرجة لمرحلتك وخطة لثلاثين يوماً. نحو عشرين دقيقة، ولا يُرسل أي جواب.</span></a></li>
      <li><a href="tools.html"><span class="meta">تحسب</span><span class="t">أدوات تعمل في متصفحك</span><span class="d">تقييم الفرص، وتكلفة المهمة المنجزة، والعائد عند العميل، وقمع العملاء، وتخفيف الملكية. لا يُرسل أي رقم تدخله.</span></a></li>
      <li><a href="read.html?p=06-case-studies/reference-ventures/saudi-sme-order-operations/README.md"><span class="meta">مشروع مرجعي · مختلق ومعلَن ذلك</span><span class="t">وكيل عمليات الطلبات لمنشأة صغيرة</span><span class="d">الرحلة كاملة في مكان واحد: من المشكلة إلى التجربة المضبوطة، بشيفرة واختبارات وحاسبة وخطة تجربة.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/agent-templates/workflows/README.md"><span class="meta">قوالب قابلة للتشغيل · دون برمجة</span><span class="t">خمسة وكلاء جاهزة في <bdi dir="ltr" lang="en">n8n</bdi></span><span class="d">خدمة العملاء عبر واتساب، والحجوزات، وتأهيل العملاء المحتملين، ومطابقة الفواتير، وتلخيص المنافسات. مع وضع الظل وسجل التدقيق.</span></a></li>
      <li><a href="pages/guides/04-saudi-regulations-for-ai-founders.html"><span class="meta">تسأل عن الأنظمة</span><span class="t">اعرف ما يلزمك نظامياً في المملكة</span><span class="d">تخرج بمذكرة موضع تنظيمي مبدئية، ومصدر كل ما يلزمك وتاريخ التحقق منه، وأسئلة جاهزة لمحاميك.</span></a></li>
      <li><a href="hub.html"><span class="meta">تبحث عن جهة أو برنامج</span><span class="t">مركز موارد المؤسس السعودي</span><span class="d"><bdi dir="ltr">{N_HUB}</bdi> مورداً خارجياً موثّقاً بتاريخ: أين تؤسس، ومن يموّل، وأي منصة للتوظيف والضريبة والمنافسات، بثماني رحلات بحسب حاجتك.</span></a></li>
    </ul>
  </section>

  <section class="band cta" aria-labelledby="h-cta">
    <h2 id="h-cta">ابدأ رحلتك الآن</h2>
    <p>اختر باباً واحداً، وابدأ منه اليوم.</p>
    <div class="actions">
      <a class="btn" href="diagnostic.html">شخّص مشروعك</a>
      <a class="btn line" href="pages/guides/README.html">عندي سؤال</a>
      <a class="btn line" href="hub.html">ابحث عن برنامج أو ممول</a>
    </div>
    <p class="src">استخدمت شيئاً منها؟ <a href="https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=used-this.yml">أخبرنا بما حدث</a>، ولو لم يفد. هذه المداخل لم تُجرَّب مع مستخدمين بعد، وبلاغك هو ما سيقول هل تنفع.</p>
  </section>

  <section class="state" aria-labelledby="h-state">
    <h2 id="h-state">الدليل والشفافية</h2>
    <p>نعرض ما أُنجز كما هو، دون زيادة، ونفصل بين المتاح وما هو جارٍ تطويره وما لم يخضع للاختبار حتى الآن. لكل مورد في <a href="explore.html">دليل الموارد</a> مستوى دليل معلن: «موثّق» أو «مختبَر تقنياً» على بيانات مختلقة. ولم يبلغ أي مورد بعد مراجعة مختص، ولا تجربة مع مستخدمين، ولا تشغيلاً في منشأة حقيقية.</p>
    <ul class="grid">
      <li><div class="card ok"><span class="t">متاح للاستخدام</span>
        <ul>
          <li>الإصدار الأول من محتوى المقررات الأربعة.</li>
          <li>إطار المعرفة: دليل منشور واحد على الأقل لكل مجال.</li>
          <li>حقيبة المؤسس، والمختبر، ودراسات الحالة، ومكتبة المنهجيات.</li>
          <li>وكلاء المؤسس الاثنا عشر، وقوالب الوكلاء الخمسة القابلة للتشغيل، والمشروع المرجعي.</li>
        </ul></div></li>
      <li><div class="card"><span class="t">جارٍ تطويره</span>
        <ul>
          <li>صفحات ثابتة لكل درس ودليل ليصل إليها البحث مباشرة.</li>
          <li>حالات سعودية يكتبها أصحابها.</li>
          <li>نسخ إنجليزية من الدروس.</li>
          <li>ربط القوالب القابلة للتشغيل بقنوات وأنظمة حقيقية.</li>
        </ul></div></li>
      <li><div class="card wait"><span class="t">لم يخضع للاختبار حتى الآن</span>
        <ul>
          <li>لم يُجرَّب أي مقرر مع فوج من المتدربين.</li>
          <li>لم يراجع المحتوى التنظيمي محامٍ ولا مستشار ضريبي ولا مختص أمني.</li>
          <li>لم يستخدم مؤسسون وكلاء المؤسس.</li>
          <li>لم تُجرَّب التمارين ولا دفتر المشروع ولا حقيبة المدرّس مع متعلمين.</li>
        </ul></div></li>
    </ul>
    <h3 id="h-impact">الأثر على خمسة مستويات</h3>
    <p>الزيارة ليست استخداماً، والتنزيل ليس تطبيقاً، والتطبيق ليس نتيجة تجارية. لذلك يُقاس كل مستوى وحده، ولا يُعرض رقم لم يُقَس. والأصفار تبقى ظاهرة شاهداً على نقطة البداية.</p>
    <table class="levels">
      <thead><tr><th scope="col">المستوى</th><th scope="col">ما يقيسه</th><th scope="col">اليوم</th></tr></thead>
      <tbody>
{LEVELS}
      </tbody>
    </table>
    <p class="more"><a href="read.html?p=ecosystem/impact-model.md">نموذج الأثر</a><a href="read.html?p=impact/README.md">سجل الأثر</a><a href="read.html?p=ecosystem/governance.md">مستويات الدليل</a><a href="read.html?p=RELEASE-READINESS.md">تقرير جاهزية الإصدار</a><a href="read.html?p=ecosystem/roadmap.md">الآفاق الخمسة</a><a href="read.html?p=ROADMAP.md">خارطة الطريق</a><a href="read.html?p=SOURCES.md">سجل المصادر</a></p>
  </section>

  <section aria-labelledby="h-join">
    <h2 id="h-join">ساهم معنا</h2>
    <p>تُبنى المبادرة علناً وعلى مراحل، وكل مساهمة مرحَّب بها: تصحيح خطأ، أو تحديث رابط، أو تجربة من عملك، أو حالة سعودية موثّقة، أو سؤال يستحق دليلاً. ولا يُشترط أن تكون مبرمجاً.</p>
    <div class="actions">
      <a class="btn" href="read.html?p=CONTRIBUTING.md">دليل المساهمة</a>
      <a class="btn line" href="{G}/issues/new/choose">أرسل ملاحظة عبر <bdi dir="ltr" lang="en">GitHub</bdi></a>
      <a class="btn line" href="{G}">المستودع على <bdi dir="ltr" lang="en">GitHub</bdi></a>
    </div>
  </section>

  <section class="all" aria-labelledby="h-all">
    <h2 id="h-all">كل ما في المرجع</h2>
    <p>الأقسام التفصيلية كما كانت، مطوية ليسهل تصفحها. افتح ما تحتاج إليه.</p>
  </section>
  <section class="fold" aria-labelledby="h-pathways">
    <details>
      <summary><h2 id="h-pathways">المسارات الثلاثة: استكشف، ابنِ، أطلق</h2></summary>
    <p>ثلاثة مداخل بحسب ما تريد إنجازه. كل مسار خطوات مرتبة، وكل خطوة تفتح موارد قائمة تُستخدم وحدها.</p>
    <ul class="paths">
      <li><a class="p1" href="pathways.html#explore"><span class="k">1</span><span class="t">أريد أن أستكشف</span><span class="d">افهم الوكلاء الأذكياء، واكتشف الفرص في السوق السعودي، وحدّد مشكلة تجارية تستحق الحل.</span><span class="who">للمبتدئين والطلاب ومن يستطلع الفرص</span><span class="go">ابدأ الاستكشاف</span></a></li>
      <li><a class="p2" href="pathways.html#build"><span class="k">2</span><span class="t">أريد أن أبني</span><span class="d">شغّل وكيلاً على جهازك، ثم صمّم وكيلك لعمل حقيقي، واختبره وقيّمه في المختبرات.</span><span class="who">للمطورين والمؤسسين التقنيين</span><span class="go">ابدأ البناء</span></a></li>
      <li><a class="p3" href="pathways.html#launch"><span class="k">3</span><span class="t">أريد أن أُطلق مشروعاً أو أطوّر منشأة قائمة</span><span class="d">من الفرصة إلى نموذج العمل والتكلفة والسعر، وما يلزمك نظامياً في المملكة، وإدخال الوكيل في منشأتك.</span><span class="who">لرواد الأعمال وأصحاب المنشآت والمديرين</span><span class="go">ابدأ الإطلاق</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold first" aria-labelledby="h-first">
    <details>
      <summary><h2 id="h-first">أول 60 دقيقة لك</h2></summary>
    <p>لا تحتاج إلى أن تفهم المرجع كله. أربع خطوات في ساعة واحدة، تخرج منها بمشكلة تجارية محددة، وتصور أولي لحل، وخطوة تالية واضحة.</p>
    <ol class="hour">
      <li><a href="first-hour.html#understand"><span class="k"><bdi dir="ltr">10</bdi> دقائق</span><span class="t">افهم الفرصة</span><span class="d">ما الوكيل الذكي، ولماذا يهم منشأة في المملكة.</span></a></li>
      <li><a href="first-hour.html#problem"><span class="k"><bdi dir="ltr">15</bdi> دقيقة</span><span class="t">حدّد مشكلة تجارية</span><span class="d">قيّم عملين مرشحين في مقيّم الفرص.</span></a></li>
      <li><a href="first-hour.html#solution"><span class="k"><bdi dir="ltr">20</bdi> دقيقة</span><span class="t">استكشف حلاً عملياً</span><span class="d">وكيل أم أتمتة؟ ثم انظر كيف يبدو حل كامل.</span></a></li>
      <li><a href="first-hour.html#plan"><span class="k"><bdi dir="ltr">15</bdi> دقيقة</span><span class="t">ضع خطة خطوتك التالية</span><span class="d">اختر مسارك وخطوة واحدة بموعد.</span></a></li>
    </ol>
    <div class="actions">
      <a class="btn" href="first-hour.html">ابدأ الساعة الأولى</a>
    </div>
    <p class="more"><a href="quick-wins.html">إنجازات عملية سريعة: ست تجارب في جلسة واحدة</a><a href="start.html">ست رحلات مفصّلة بحسب حاجتك</a></p>
    </details>
  </section>
  <section class="fold overview" aria-labelledby="h-overview">
    <details>
      <summary><h2 id="h-overview">المرجع في صورة واحدة</h2></summary>
    <p>اكتشف منظومة الأكاديمية: من تحديد الفرصة التجارية في المملكة إلى بناء مشروع قائم على الذكاء الاصطناعي الوكيلي وإطلاقه وتنميته.</p>
    <figure>
      <div class="frame" tabindex="0" role="region" aria-label="الإنفوجرافيك، ويُمرَّر أفقياً على الشاشات الصغيرة">
        <a href="assets/infographics/saaea-infographic-ar.png" aria-label="اعرض الإنفوجرافيك بالحجم الكامل">
          <picture>
            <source type="image/webp" srcset="assets/infographics/saaea-infographic-ar.webp">
            <img src="assets/infographics/saaea-infographic-ar.png" width="1920" height="1080" loading="lazy" decoding="async" alt="إنفوجرافيك الأكاديمية: رحلة من المعرفة إلى الفرصة ثم الوكيل الذكي ثم العميل الذي يدفع ثم المشروع المستدام، في أربع مراحل (اكتشف، ابنِ، بِع، شغّل) تفصل بينها بوابات اجتياز تُعبَر بالدليل؛ والمحاور الثمانية؛ وأربعة مقررات في 76 ساعة و28 درساً بمسارين؛ وستة فروق عن تعليم الذكاء الاصطناعي المعتاد؛ وأرقام المرجع؛ ومستويات الجاهزية، وقد تحقق منها اليوم اثنان من ستة.">
          </picture>
        </a>
      </div>
      <p class="hint">اسحب الصورة أفقياً، أو افتحها بالحجم الكامل.</p>
      <figcaption>المراحل الأربع وبوابات اجتيازها، والمحاور الثمانية، والمقررات، وما يميّز المرجع، ومستويات الجاهزية كما هي في الإصدار <bdi dir="ltr">0.16</bdi>.<span class="links"><a href="assets/infographics/saaea-infographic-ar.png">الحجم الكامل</a> · <a href="assets/infographics/saaea-infographic-ar.svg">الملف المصدري <bdi dir="ltr" lang="en">(SVG)</bdi></a> · <bdi><a href="index.en.html#h-overview" lang="en" dir="ltr" hreflang="en">English version</a></bdi></span></figcaption>
    </figure>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-do">
    <details>
      <summary><h2 id="h-do">ماذا تريد أن تنجز؟</h2></summary>
    <p>كل سؤال يأخذك إلى دليل قصير يرتب لك الموارد التي تجيب عنه، ويقول بوضوح ما الذي لم يُختبر بعد. لا يُشترط أن تكون أتممت أي مقرر.</p>
    <ul class="grid">
{QUESTIONS}
    </ul>
    <p class="more"><a href="read.html?p=guides/README.md">كل أدلة الأسئلة</a><a href="explore.html">مكتبة الموارد</a><a href="read.html?p=knowledge/README.md">قاعدة المعرفة بحسب الموضوع</a><a href="start.html">ابدأ من هنا: ست رحلات بحسب حاجتك</a><a href="read.html?p=START-HERE.md">عن المرجع: الأسئلة الشائعة</a></p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-pillars">
    <details>
      <summary><h2 id="h-pillars">ثمانية محاور في مرجع واحد</h2></summary>
    <p>تتصل المحاور بعضها ببعض، ويُستخدم كل منها وحده.</p>
    <ul class="grid">
{PILLARS}
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-saudi">
    <details>
      <summary><h2 id="h-saudi">المعرفة بالسوق السعودي: ما يميّز هذا المرجع</h2></summary>
    <p>تفيد الهيئة العامة للإحصاء بأن <bdi dir="ltr">33.1%</bdi> من المنشآت في المملكة استخدمت تقنيات الذكاء الاصطناعي في عام 2025؛ أي أن نحو ثلثي المنشآت لم تبدأ بعد. وفي المقابل، يغلب على المحتوى المتاح لمن يسعى إلى بناء حلول لهذه المنشآت الطابع العام واللغة الإنجليزية، دون مراعاة كافية لأنظمة المملكة وسياقها.</p>
    <p class="src">المصدر: «إحصاءات نفاذ واستخدام تقنية المعلومات والاتصالات للمنشآت 2025»، الهيئة العامة للإحصاء. تاريخ التحقق: 20 نوفمبر 2026 (البند <bdi dir="ltr">A1</bdi> في <a href="read.html?p=SOURCES.md">سجل المصادر</a>).</p>
    <p>اثنا عشر مجالاً، لكل معلومة فيها مصدر رسمي وتاريخ تحقق. <strong>لا معلومة رقمية دون مصدر موثوق وتاريخ تحقق،</strong> وما لم يُوثَّق من مصدره حُذف وقُيِّد سبب حذفه.</p>
    <ul class="grid six">
{DOMAINS}
    </ul>
    <p class="more"><a href="read.html?p=02-saudi-market-knowledge-framework/regulatory-register.ar.md">السجل التنظيمي</a><a href="read.html?p=02-saudi-market-knowledge-framework/official-directory.md">دليل الجهات الرسمية</a><a href="read.html?p=02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md">دليل برامج التمويل</a><a href="read.html?p=02-saudi-market-knowledge-framework/founder-compliance-checklist.md">قائمة الامتثال للمؤسس</a><a href="read.html?p=guides/04-saudi-regulations-for-ai-founders.md">ما الأنظمة التي تنطبق على مشروعي؟</a></p>
    <p class="src">ملخصات تعليمية، وليست رأياً نظامياً. لم يراجعها محامٍ ولا مستشار ضريبي حتى الآن. وإن خالف النص الرسمي ما هنا، فالعبرة بالنص الرسمي.</p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-build">
    <details>
      <summary><h2 id="h-build">ابنِ وجرّب</h2></summary>
    <p>أدوات تُشغَّل وتُملأ اليوم. كلها مختبرة على بيانات مختلقة، ولم يعمل أي منها في منشأة حقيقية بعد.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/reference-ventures/saudi-sme-order-operations/README.md"><span class="meta">مشروع مرجعي · مختلق ومعلَن ذلك</span><span class="t">وكيل عمليات الطلبات لمنشأة صغيرة</span><span class="d">الرحلة كاملة في مكان واحد: من المشكلة إلى التجربة المضبوطة، بشيفرة واختبارات وحاسبة وخطة تجربة.</span></a></li>
      <li><a href="read.html?p=03-courses/02-build/labs/README.md"><span class="meta">مختبرات · بالبرمجة</span><span class="t">ثمانية مختبرات لبناء وكيل</span><span class="d">من ورقة التصميم إلى دورات التحسين، بـ <bdi dir="ltr" lang="en">Python</bdi> فقط، دون مفتاح ودون تكلفة.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/agent-templates/workflows/README.md"><span class="meta">قوالب قابلة للتشغيل · دون برمجة</span><span class="t">خمسة وكلاء جاهزة في <bdi dir="ltr" lang="en">n8n</bdi></span><span class="d">خدمة العملاء عبر واتساب، والحجوزات، وتأهيل العملاء المحتملين، ومطابقة الفواتير، وتلخيص المنافسات. مع وضع الظل وسجل التدقيق.</span></a></li>
      <li><a href="read.html?p=02-saudi-market-knowledge-framework/founder-agents/README.md"><span class="meta">وكلاء المؤسس</span><span class="t">اثنا عشر وكيلاً مساعداً</span><span class="d">من مرشد الأنظمة إلى مدرب العرض الاستثماري، يُضاف تعريف كل منها إلى أي مساعد ذكي. لم يستخدمها مؤسسون حتى الآن.</span></a></li>
      <li><a href="read.html?p=04-entrepreneur-toolkit/README.md"><span class="meta">حقيبة المؤسس</span><span class="t">قوالب وحاسبات</span><span class="d">من لوحة فكرة المشروع إلى ورقة شروط التجربة التشغيلية المدفوعة، وحاسبات لتكلفة المهمة وعائد العميل وقمع المبيعات وتخفيف الملكية.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/exercises/README.md"><span class="meta">تمارين</span><span class="t">ثمانية عشر تمريناً عملياً</span><span class="d">كل تمرين يحوّل مخرجاً إلى شيء يُفحص: ملف يمر من مدقق، أو نموذج يُبنى بلا تحذير مانع.</span></a></li>
      <li><a href="workbook/index.html"><span class="meta">دفتر المشروع</span><span class="t">بوابات المقررات في صفحة واحدة</span><span class="d">لكل بند دليله. يُحفظ في متصفحك، ويُصدَّر ملفاً نصياً.</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-learn">
    <details>
      <summary><h2 id="h-learn">تعلّم وطوّر قدراتك</h2></summary>
    <p>أربعة مقررات متتابعة في 76 ساعة تدريبية، بمسارين: مسار أساسي للتطوير منخفض البرمجة <bdi dir="ltr" lang="en">(Low-Code)</bdi>، ومسار عميق لمن يبرمج. ينتهي كل مقرر بمُخرَج تجاري يُقيَّم بالدليل. <strong>ولا يُشترط إتمامها قبل استخدام الأدوات أو بناء مشروع:</strong> كل درس يُقرأ وحده في <a href="read.html?p=knowledge/README.md">قاعدة المعرفة</a>.</p>
    <ul class="grid four">
      <li><a href="read.html?p=03-courses/01-opportunity/syllabus.md"><span class="meta">المقرر 1 · 16 ساعة · مبتدئ</span><span class="t">اكتشاف الفرصة الوكيلية</span><span class="d">سبعة دروس تجيب عن سؤال: أي مشكلة تستحق الحل؟ وتنتهي بأطروحة فرصة مدعومة بمقابلات عملاء.</span></a></li>
      <li><a href="read.html?p=03-courses/02-build/syllabus.md"><span class="meta">المقرر 2 · 24 ساعة · مبتدئ إلى متوسط</span><span class="t">بناء الوكلاء الأذكياء</span><span class="d">ثمانية دروس تجيب عن سؤال: هل يعمل الوكيل؟ وتنتهي بوكيل ذكي قابل للتشغيل، ومعه دليل تقييمه.</span></a></li>
      <li><a href="read.html?p=03-courses/03-launch/syllabus.md"><span class="meta">المقرر 3 · 20 ساعة · متوسط</span><span class="t">الإطلاق وبناء النموذج التجاري</span><span class="d">سبعة دروس تجيب عن سؤال: هل يدفع العميل؟ وتنتهي بمنتج أولي يستخدمه عميل حقيقي، وسعر محسوب من سجل التشغيل.</span></a></li>
      <li><a href="read.html?p=03-courses/04-scale-and-govern/syllabus.md"><span class="meta">المقرر 4 · 16 ساعة · متقدم</span><span class="t">التوسع والحوكمة</span><span class="d">ستة دروس تجيب عن سؤال: هل ينمو المشروع بأمان؟ وتنتهي بمعمارية تشغيل وسجل مخاطر وعرض استثماري.</span></a></li>
    </ul>
    <h3 id="h-ways">طرق أخرى للتعلّم</h3>
    <ul class="grid">
      <li><a href="read.html?p=journey/README.md"><span class="meta">مسار موجَّه · اختياري</span><span class="t">رحلة المشروع في اثني عشر أسبوعاً</span><span class="d">أربع مراحل: اكتشف، ابنِ، بِع، شغّل. يُقاس التقدم عند ثلاث بوابات اجتياز تُعبَر بالدليل، لا بإتمام الدروس.</span></a></li>
      <li><a href="read.html?p=01-academy/learning-pathways.md"><span class="t">مسارات التعلّم</span><span class="d">المسار الكامل بمراحله، وما يقابله في «ريادة» و«بيان» وتمارين المختبر.</span></a></li>
      <li><a href="read.html?p=03-courses/TRAINER-GUIDE.md"><span class="t">دليل المدرب للبرنامج</span><span class="d">ما يحتاج إليه مدرب أو جهة لتقديم المقررات الأربعة: المتطلبات، والتقييم، والتحضير.</span></a></li>
      <li><a href="read.html?p=01-academy/instructor-kit/README.md"><span class="t">حقيبة المدرّس: خمسة عشر أسبوعاً</span><span class="d">برنامج فصلي كامل، أو فصلان، بمعايير الحكم على نجاح التقديم.</span></a></li>
      <li><a href="library.html"><span class="t">مكتبة المنهجيات والنماذج</span><span class="d">بطاقة موحّدة لكل نموذج يحتاج إليه المؤسس، بمصدره وقالبه ومثاله، تُصفّى بحسب المرحلة والمستوى.</span></a></li>
    </ul>
    <p class="src">الإصدار الأول من محتوى المقررات الأربعة متاح، ولم يخضع أي مقرر منها لتجربة تدريبية مع فوج حتى الآن. ولم تُطبَّق الرحلة وبوابات اجتيازها على أي مشارك.</p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-videos">
    <details>
      <summary><h2 id="h-videos">شاهد: من الفرصة إلى المشروع</h2></summary>
    <p>أربعة فيديوهات قصيرة، في كل منها معرفة قابلة للتطبيق: الفرصة، ثم التقنية، ثم التحقق من الطلب، ثم السوق السعودي.</p>
    <ul class="videos">
      <li><video controls preload="none" poster="assets/videos/01-opportunity.jpg" aria-label="الفيديو 1: أكبر فرصة تجارية قد تكون أمامك الآن"><source src="assets/videos/01-opportunity.mp4" type="video/mp4"><a href="assets/videos/01-opportunity.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 1 · <bdi dir="ltr">1:36</bdi></span><span class="t">أكبر فرصة تجارية قد تكون أمامك الآن</span><span class="d">ثلثا المنشآت في المملكة لم تبدأ بعد: أين الفرصة، وكيف تتحول عملية متكررة إلى منتج؟</span></div></li>
      <li><video controls preload="none" poster="assets/videos/02-chatbot-vs-agent.jpg" aria-label="الفيديو 2: ما الفرق بين Chatbot والوكيل الذكي؟"><source src="assets/videos/02-chatbot-vs-agent.mp4" type="video/mp4"><a href="assets/videos/02-chatbot-vs-agent.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 2 · <bdi dir="ltr">1:31</bdi></span><span class="t">ما الفرق بين <bdi dir="ltr" lang="en">Chatbot</bdi> والوكيل الذكي؟</span><span class="d">الفرق بين نموذج يجيب ووكيل ينفّذ، وعناصر الوكيل الأربعة، وحدود استقلاليته.</span></div></li>
      <li><video controls preload="none" poster="assets/videos/03-validate-before-build.jpg" aria-label="الفيديو 3: لا تبنِ منتجاً قبل أن تثبت أن أحداً يريد شراءه"><source src="assets/videos/03-validate-before-build.mp4" type="video/mp4"><a href="assets/videos/03-validate-before-build.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 3 · <bdi dir="ltr">1:35</bdi></span><span class="t">لا تبنِ منتجاً قبل أن تثبت أن أحداً يريد شراءه</span><span class="d">ثلاثة أسئلة قبل أول سطر برمجي، ومثال متجر إلكتروني من المقابلة إلى القياس.</span></div></li>
      <li><video controls preload="none" poster="assets/videos/04-saudi-market.jpg" aria-label="الفيديو 4: كيف تبني شركة ذكاء اصطناعي في السوق السعودي؟"><source src="assets/videos/04-saudi-market.mp4" type="video/mp4"><a href="assets/videos/04-saudi-market.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 4 · <bdi dir="ltr">1:48</bdi></span><span class="t">كيف تبني شركة ذكاء اصطناعي في السوق السعودي؟</span><span class="d">أربعة أبعاد لا يستغني عنها مشروع وكلاء في المملكة، وما تتيحه الأكاديمية.</span></div></li>
    </ul>
    <p class="src">رسوم حركية وتعليق بصوت اصطناعي وموسيقى مولّدة؛ لا مشاهد مصوّرة. <a href="read.html?p=assets/videos/transcripts.md">نصوص التعليق</a> · <a href="read.html?p=assets/videos/README.md">كيف صُنعت وما حدودها</a></p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-cases">
    <details>
      <summary><h2 id="h-cases">الحالات ومسارات الشركات</h2></summary>
    <p>ما جرّبه غيرك في السوق، بمستوى الدليل في كل حالة.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/README.md"><span class="meta">من مصادر منشورة</span><span class="t">{N_CASES} حالة تشغيل، {N_SAUDI} منها سعودية</span><span class="d">مع مستوى الدليل في كل حالة. ما تعلنه شركة عن نفسها يُنسب إليها، ولا يُقدَّم نتيجةً تحقق منها أحد.</span></a></li>
      <li><a href="read.html?p=06-case-studies/ventures/README.md"><span class="meta">من مصادر منشورة</span><span class="t">مسارات شركات</span><span class="d">قرارات النمو والتمويل والتنظيم في شركات سعودية وإقليمية وعالمية تبني الوكلاء.</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-decks">
    <details>
      <summary><h2 id="h-decks">العروض التقديمية</h2></summary>
    <p><bdi dir="ltr">{N}</bdi> عرضاً بالعربية للمقررات الأربعة، وعرض مرافق، تعمل كلها في المتصفح مباشرة. داخل العرض: السهم الأيسر أو مفتاح المسافة للتقدم، و<bdi dir="ltr">N</bdi> لملاحظات المتحدث، و<bdi dir="ltr">F</bdi> لملء الشاشة، و<bdi dir="ltr">P</bdi> للطباعة. الأمثلة والأرقام المختلقة معلَّمة على شرائحها.</p>

    <h3 id="h-c1">المقرر 1: اكتشاف الفرصة الوكيلية</h3>
    <ul class="grid">
{C1}
    </ul>

    <h3 id="h-c2">المقرر 2: بناء الوكلاء الأذكياء</h3>
    <ul class="grid">
{C2}
    </ul>

    <h3 id="h-c3">المقرر 3: الإطلاق وبناء النموذج التجاري</h3>
    <ul class="grid">
{C3}
    </ul>

    <h3 id="h-c4">المقرر 4: التوسع والحوكمة</h3>
    <ul class="grid">
{C4}
    </ul>

    <h3 id="h-cg">عرض مرافق: دليل المؤسس للتخطيط</h3>
    <p>عرض واحد للمقررات الأربعة: ما يُخطَّط له وما يُجرَّب. ليس وحدة في مقرر.</p>
    <ul class="grid">
{CG}
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-co">
    <details>
      <summary><h2 id="h-co">ثلاثة مستودعات، لكل منها عمل</h2></summary>
    <p>يعمل كل منها مستقلاً، ويكتمل هذا المرجع بدون الآخرَين. نربط ولا ننسخ. <a href="read.html?p=ecosystem/README.md">هوية المبادرة ومنظومتها</a></p>
    <ul class="grid">
      <li><a href="read.html?p=ecosystem/README.md"><span class="t">الأكاديمية</span><span class="d">هذا المرجع: المعرفة، وإطار السوق السعودي، والأدوات، والمختبرات، والحالات، والمنهجيات، والمقررات.</span></a></li>
      <li><a href="https://github.com/malenezi/riyada"><span class="t">ريادة</span><span class="d">مهارات وملفات سياق وقوالب لمؤسس يبني منشأته ويشغّلها بالوكلاء. اختياري.</span></a></li>
      <li><a href="https://github.com/malenezi/bayan"><span class="t">بيان</span><span class="d">مهارات ومدققات لواجهات وعروض ونصوص عربية سليمة. اختياري.</span></a></li>
    </ul>
    </details>
  </section>
</div>
</main>
{FOOTER}
<script src="assets/site/page.js" defer></script>
<script>
/* A link to a section inside a folded part of the page opens that part. */
(function () {
  function open() {
    if (!location.hash) return;
    var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    var fold = target && target.closest("details");
    if (fold && !fold.open) { fold.open = true; target.scrollIntoView(); }
  }
  addEventListener("hashchange", open);
  open();
})();
</script>
</body>'''


BODY_EN = r'''<body class="home wide">
{HEADER}
<main id="main">
<div class="hero home-hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Saudi Agentic AI Entrepreneurship Academy (SAAEA)</p>
      <h1>Build Your AI Business. Start Here.</h1>
      <p class="lead">An open, free, Arabic-first reference helping entrepreneurs, developers and businesses discover opportunities, build AI agents and create sustainable businesses in Saudi Arabia.</p>
      <p class="tagline">Learn. Build. Launch.</p>
      <div class="actions">
        <a class="btn" href="diagnostic.en.html">Diagnose my venture</a>
        <a class="btn ghost" href="explore.en.html">Browse All Resources</a>
      </div>
      <p class="free">Free, with no registration and no cohort to wait for.</p>
    </div>
    <img src="assets/brand/saaea-banner.jpg" alt="Saudi Agentic AI Entrepreneurship Academy (SAAEA): learn, build, launch" width="1024" height="576">
  </div>
</div>
<div class="wrap">
  <section class="choose" aria-labelledby="h-journey">
    <h2 id="h-journey">Where do you start?</h2>
    <p>Three doors. Take the one closest to where you are today; the rest of the reference is reached from inside them.</p>
    <ul class="paths">
      <li><a class="p1" href="diagnostic.en.html"><span class="k">1</span><span class="t">Diagnose my venture</span><span class="d">Thirty questions about the evidence you hold, then a report with the critical gaps for your stage and a 30-day plan. About twenty minutes; no answer is sent.</span><span class="who">For anyone with an idea or a venture who wants to know what is missing</span><span class="go">Start the diagnostic</span></a></li>
      <li><a class="p2" href="pages/guides/README.html#in-english"><span class="k">2</span><span class="t">I have a question</span><span class="d">Ten guides, each starting from a practical question: three steps for one sitting that end in something concrete. In Arabic, with English summaries.</span><span class="who">For anyone who knows what they want to get done</span><span class="go">Choose your question</span></a></li>
      <li><a class="p3" href="hub.en.html"><span class="k">3</span><span class="t">Find a program or funder</span><span class="d">{N_HUB} external resources: where to register, who funds what, and which platforms handle hiring, tax and tenders. Each carries the date it was checked.</span><span class="who">For anyone looking for an authority, funding or a government platform</span><span class="go">Open the resource hub</span></a></li>
    </ul>
  </section>

  <p class="note">An independent personal initiative, founded and maintained by Prof. Mamdouh Alenezi. It is not a government body and represents none. The content is educational, not legal, tax or financial advice. Most pages are written in Arabic with English terms; syllabi, the trainer guide, the framework's domain pages and the lab code are in English or in both.</p>

  <section aria-labelledby="h-explore">
    <h2 id="h-explore">Explore the reference</h2>
    <p>Seven sections you can recognize by name. Everything in them is available today, and each resource works on its own.</p>
    <ul class="grid four cats">
      <li><a href="venture/index.en.html"><span class="t">Practical tools</span><span class="d">Venture journey tools and calculators that run in your browser and send nothing you enter.</span></a></li>
      <li><a href="pages/05-agentic-ai-lab/README.html"><span class="t">AI agent labs</span><span class="d">{N_LABS} labs that run without an API key, runnable agent templates and exercises.</span></a></li>
      <li><a href="library.html"><span class="t">Business frameworks</span><span class="d">{N_CARDS} method cards, each with its source, template and example.</span></a></li>
      <li><a href="cases.en.html"><span class="t">Case studies</span><span class="d">{N_CASES} operating cases, {N_SAUDI} of them Saudi, arranged by business problem.</span></a></li>
      <li><a href="pages/02-saudi-market-knowledge-framework/README.html"><span class="t">Saudi business and regulatory knowledge</span><span class="d">{N_DOMAINS} domains, each fact with an official source and a verification date.</span></a></li>
      <li><a href="pages/04-entrepreneur-toolkit/README.html"><span class="t">Founder resources</span><span class="d">{N_TEMPLATES} bilingual templates and {N_AGENTS} founder agents.</span></a></li>
      <li><a href="pages/03-courses/README.html"><span class="t">Courses (optional)</span><span class="d">{N_LESSONS} lessons in four sequential courses, with their slide decks.</span></a></li>
    </ul>
    <p class="more"><a href="explore.en.html">Everything in one searchable, filterable library</a></p>
  </section>

  <section aria-labelledby="h-who">
    <h2 id="h-who">Who can benefit?</h2>
    <p>Choose your role to see the resources that fit it in the library.</p>
    <ul class="chips">
      <li><a href="explore.en.html?aud=founder"><b>Entrepreneurs</b><span>Discover and validate an opportunity</span></a></li>
      <li><a href="explore.en.html?aud=developer"><b>Developers</b><span>Design, build and evaluate agents</span></a></li>
      <li><a href="explore.en.html?aud=student"><b>Students</b><span>Learn and build practical skills</span></a></li>
      <li><a href="explore.en.html?aud=sme"><b>SMEs</b><span>Find recurring work an agent can take on</span></a></li>
      <li><a href="institutions.en.html"><b>Universities</b><span>Use the courses and instructor guides in their programmes</span></a></li>
      <li><a href="explore.en.html?aud=incubator"><b>Incubators and accelerators</b><span>Support the ventures in a portfolio</span></a></li>
      <li><a href="explore.en.html?aud=trainer"><b>Educators and trainers</b><span>Deliver the material to their groups</span></a></li>
    </ul>
    <p class="more"><a href="pathways.en.html#routes">Suggested routes by role</a><a href="explore.en.html?aud=startup">Startup founder</a><a href="explore.en.html?aud=consultant">Consultant</a><a href="explore.en.html?aud=researcher">Researcher</a><a href="explore.en.html?aud=investor">Investor</a></p>
  </section>

  <section class="band" aria-labelledby="h-inst">
    <h2 id="h-inst">For universities and organizations</h2>
    <p>The reference is an open educational resource under a licence that permits copying and adaptation with attribution. Use its existing resources to help your community learn, experiment and build AI-powered businesses: from a one-hour session to a full semester.</p>
    <div class="actions">
      <a class="btn" href="institutions.en.html">How your organization can use it</a>
      <a class="btn line" href="pages/08-community/institutional-adoption-package.html#english">Institutional adoption package</a>
    </div>
    <p class="src">No institution has delivered this material in a programme so far, and there are no partnerships or endorsements.</p>
  </section>

  <section aria-labelledby="h-featured">
    <h2 id="h-featured">Featured practical resources</h2>
    <p>Six resources you can open and use now.</p>
    <ul class="grid">
      <li><a href="diagnostic.en.html"><span class="meta">Not sure where to start?</span><span class="t">Diagnose your venture's readiness for the Saudi market</span><span class="d">Thirty questions about the evidence you hold across six dimensions, and a report with the critical gaps for your stage and a 30-day plan. About twenty minutes; no answer is sent.</span></a></li>
      <li><a href="tools.en.html"><span class="meta">You calculate</span><span class="t">Tools that run in your browser</span><span class="d">Opportunity assessment, cost per resolved task, the customer's return, the customer funnel and dilution. Nothing you type is sent.</span></a></li>
      <li><a href="read.html?p=06-case-studies/reference-ventures/saudi-sme-order-operations/README.md"><span class="lang">Reference venture · invented, and labelled so</span><span class="t">An order operations agent for a small business</span><span class="d">The whole journey in one place, from problem to controlled pilot, with code, tests, a calculator and a pilot plan.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/agent-templates/workflows/README.md"><span class="lang">Runnable templates · no code</span><span class="t">Five ready agents in n8n</span><span class="d">WhatsApp customer service, bookings, lead qualification, invoice reconciliation, tender summaries. With shadow mode and an audit log.</span></a></li>
      <li><a href="pages/guides/04-saudi-regulations-for-ai-founders.html"><span class="meta">You ask about rules</span><span class="t">Know what Saudi regulation asks of you</span><span class="d">A first regulatory position note, the source and verification date of each obligation, and questions for your lawyer.</span></a></li>
      <li><a href="hub.en.html"><span class="meta">Looking for an authority or programme</span><span class="t">Saudi Founder Resource Hub</span><span class="d">{N_HUB} dated external resources: where to register, who funds what, which platforms handle hiring, tax and tenders, with eight journeys by need.</span></a></li>
    </ul>
  </section>

  <section class="band cta" aria-labelledby="h-cta">
    <h2 id="h-cta">Start your journey now</h2>
    <p>Take one door and start today.</p>
    <div class="actions">
      <a class="btn" href="diagnostic.en.html">Diagnose my venture</a>
      <a class="btn line" href="pages/guides/README.html#in-english">I have a question</a>
      <a class="btn line" href="hub.en.html">Find a program or funder</a>
    </div>
    <p class="src">Used something? <a href="https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=used-this.yml">Tell us what happened</a>, even if it did not help. These entry points have not yet been tried with users, and your report is what will say whether they work.</p>
  </section>

  <section class="state" aria-labelledby="h-state">
    <h2 id="h-state">Evidence and transparency</h2>
    <p>Every resource in the <a href="explore.en.html">directory</a> carries an evidence level: documented, or technically tested on invented data. No resource has yet been reviewed by a specialist, tried with users or deployed in a real business. No course has been piloted with a cohort, no founder has used the founder agents, and no lawyer, tax adviser or security specialist has reviewed the regulatory content.</p>
    <h3 id="h-impact">Impact on five levels</h3>
    <p>A visit is not use, a download is not an implementation, and an implementation is not a commercial outcome. Each level is measured on its own, and no unmeasured number is shown. The zeros stay visible as the starting point.</p>
    <table class="levels">
      <thead><tr><th scope="col">Level</th><th scope="col">What it measures</th><th scope="col">Today</th></tr></thead>
      <tbody>
{LEVELS}
      </tbody>
    </table>
    <ul class="grid">
      <li><a href="read.html?p=ecosystem/README.md#in-english"><span class="t">Identity and ecosystem</span><span class="d">Positioning, mission, vision, the eight pillars and the three repositories.</span></a></li>
      <li><a href="read.html?p=ecosystem/roadmap.md"><span class="t">Five horizons</span><span class="d">From repositioning to utility, real-world validation, network effects and maturity, each opened by evidence.</span></a></li>
      <li><a href="read.html?p=RELEASE-READINESS.md"><span class="t">Release readiness</span><span class="d">The status of every gap, course by course.</span></a></li>
      <li><a href="read.html?p=SOURCES.md"><span class="t">Source register</span><span class="d">Every external fact, its source, and the date it was checked.</span></a></li>
    </ul>
    <p class="more"><a href="read.html?p=ecosystem/impact-model.md">Impact model</a><a href="read.html?p=impact/README.md#english">Impact ledger</a><a href="read.html?p=ecosystem/governance.md">Evidence levels</a><a href="read.html?p=ROADMAP.md">Roadmap</a><a href="read.html?p=ecosystem/migration.md">Migration record</a></p>
  </section>

  <section aria-labelledby="h-join">
    <h2 id="h-join">Contribute</h2>
    <p>The initiative is built in the open, in stages, and every contribution is welcome: a correction, an updated link, an experience from your work, a sourced Saudi case, or a question that deserves a guide. You do not need to be a programmer.</p>
    <div class="actions">
      <a class="btn" href="read.html?p=CONTRIBUTING.md">Contribution guide</a>
      <a class="btn line" href="{G}/issues/new/choose">Send a note on GitHub</a>
      <a class="btn line" href="{G}">Repository on GitHub</a>
    </div>
  </section>

  <section class="all" aria-labelledby="h-all">
    <h2 id="h-all">Everything in the reference</h2>
    <p>The detailed sections as they were, folded so they are easy to scan. Open what you need.</p>
  </section>
  <section class="fold" aria-labelledby="h-pathways">
    <details>
      <summary><h2 id="h-pathways">The three pathways: explore, build, launch</h2></summary>
    <p>Three ways in, by what you want to get done. Each pathway is a set of ordered steps, and every step opens existing resources that work on their own.</p>
    <ul class="paths">
      <li><a class="p1" href="pathways.en.html#explore"><span class="k">1</span><span class="t">I want to explore</span><span class="d">Understand AI agents, discover opportunities in the Saudi market, and identify a business problem worth solving.</span><span class="who">For beginners, students and anyone exploring opportunities</span><span class="go">Start exploring</span></a></li>
      <li><a class="p2" href="pathways.en.html#build"><span class="k">2</span><span class="t">I want to build</span><span class="d">Run an agent on your own machine, then design your own for real work, and test and evaluate it in the labs.</span><span class="who">For developers and technical founders</span><span class="go">Start building</span></a></li>
      <li><a class="p3" href="pathways.en.html#launch"><span class="k">3</span><span class="t">I want to launch or transform a business</span><span class="d">From the opportunity to the business model, cost and price, what Saudi regulation requires, and bringing an agent into your business.</span><span class="who">For entrepreneurs, business owners and managers</span><span class="go">Start launching</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold first" aria-labelledby="h-first">
    <details>
      <summary><h2 id="h-first">Your first 60 minutes</h2></summary>
    <p>You do not need to understand the whole reference. Four steps in one hour leave you with a defined business problem, a first solution concept and a clear next step.</p>
    <ol class="hour">
      <li><a href="first-hour.en.html#understand"><span class="k">10 minutes</span><span class="t">Understand the opportunity</span><span class="d">What an AI agent is, and why it matters to a Saudi business.</span></a></li>
      <li><a href="first-hour.en.html#problem"><span class="k">15 minutes</span><span class="t">Identify a business problem</span><span class="d">Score two candidate workflows in the opportunity scorer.</span></a></li>
      <li><a href="first-hour.en.html#solution"><span class="k">20 minutes</span><span class="t">Explore a practical solution</span><span class="d">Agent or automation? Then see what a complete solution looks like.</span></a></li>
      <li><a href="first-hour.en.html#plan"><span class="k">15 minutes</span><span class="t">Create your next-step plan</span><span class="d">Choose your pathway and one next step with a date.</span></a></li>
    </ol>
    <div class="actions">
      <a class="btn" href="first-hour.en.html">Start the first hour</a>
    </div>
    <p class="more"><a href="quick-wins.en.html">Quick wins: six experiences, one sitting each</a><a href="start.en.html">Six detailed journeys by need</a></p>
    </details>
  </section>
  <section class="fold overview" aria-labelledby="h-overview">
    <details>
      <summary><h2 id="h-overview">SAAEA at a glance</h2></summary>
    <p>Explore the SAAEA ecosystem: from discovering a Saudi business opportunity to building, commercializing, and scaling an agentic AI venture.</p>
    <figure>
      <div class="frame" tabindex="0" role="region" aria-label="Infographic; scrolls sideways on small screens">
        <a href="assets/infographics/saaea-infographic-en.png" aria-label="View the infographic at full size">
          <picture>
            <source type="image/webp" srcset="assets/infographics/saaea-infographic-en.webp">
            <img src="assets/infographics/saaea-infographic-en.png" width="1920" height="1080" loading="lazy" decoding="async" alt="SAAEA infographic: a path from knowledge to an opportunity, an AI agent, a paying customer and a sustainable venture, in four stages (Find, Build, Sell, Operate) separated by evidence gates; the eight pillars; four courses of 76 hours and 28 lessons on two tracks; six differences from conventional AI education; the reference in numbers; and readiness levels, two of six reached today.">
          </picture>
        </a>
      </div>
      <p class="hint">Swipe the image sideways, or open it at full size.</p>
      <figcaption>The four stages and their gates, the eight pillars, the courses, what sets the reference apart, and its readiness levels as of v0.16.<span class="links"><a href="assets/infographics/saaea-infographic-en.png">Full size</a> · <a href="assets/infographics/saaea-infographic-en.svg">Source file (SVG)</a> · <bdi><a href="index.html#h-overview" lang="ar" dir="rtl" hreflang="ar">النسخة العربية</a></bdi></span></figcaption>
    </figure>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-do">
    <details>
      <summary><h2 id="h-do">What do you want to do?</h2></summary>
    <p>Each question opens a short guide that puts the relevant resources in order and states plainly what has not yet been tested. No completed course is required. The guides are in Arabic, each with an English summary.</p>
    <ul class="grid">
{QUESTIONS}
    </ul>
    <p class="more"><a href="read.html?p=guides/README.md">All question guides</a><a href="explore.en.html">Resource library</a><a href="read.html?p=knowledge/README.md">Knowledge base by topic</a><a href="start.en.html">Start here: six journeys by need</a><a href="read.html?p=README.en.md">Read the overview</a></p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-pillars">
    <details>
      <summary><h2 id="h-pillars">Eight pillars, one reference</h2></summary>
    <p>The pillars link to each other, and each can be used on its own.</p>
    <ul class="grid">
{PILLARS}
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-saudi">
    <details>
      <summary><h2 id="h-saudi">Saudi market knowledge: what sets this reference apart</h2></summary>
    <p>The General Authority for Statistics reports that 33.1% of businesses in the Kingdom used AI technologies in 2025, so about two thirds had not started. Most material for people building solutions for them is generic, in English, and pays little attention to Saudi regulation and context.</p>
    <p class="src">Source: "ICT access and usage statistics for establishments 2025", General Authority for Statistics. Checked 20 November 2026 (item A1 in the <a href="read.html?p=SOURCES.md">source register</a>).</p>
    <p>Twelve domains, every fact with an official source and a verification date. What could not be traced to its source was removed, and the removal recorded.</p>
    <ul class="grid six">
{DOMAINS}
    </ul>
    <p class="more"><a href="read.html?p=02-saudi-market-knowledge-framework/regulatory-register.md">Regulatory register</a><a href="read.html?p=02-saudi-market-knowledge-framework/official-directory.md">Official directory</a><a href="read.html?p=02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md">Funding directory</a><a href="read.html?p=02-saudi-market-knowledge-framework/founder-compliance-checklist.md">Founder compliance checklist</a><a href="read.html?p=guides/04-saudi-regulations-for-ai-founders.md">Which regulations apply to me?</a></p>
    <p class="src">Educational summaries, not legal advice. No lawyer or tax adviser has reviewed them yet. Where the official text differs, the official text governs.</p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-build">
    <details>
      <summary><h2 id="h-build">Build and experiment</h2></summary>
    <p>Tools you can run or fill in today. All are tested on invented data; none has yet run in a real business.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/reference-ventures/saudi-sme-order-operations/README.md"><span class="lang">Reference venture · invented, and labelled so</span><span class="t">An order operations agent for a small business</span><span class="d">The whole journey in one place, from problem to controlled pilot, with code, tests, a calculator and a pilot plan.</span></a></li>
      <li><a href="read.html?p=03-courses/02-build/labs/README.md"><span class="lang">Labs · code</span><span class="t">Eight labs to build an agent</span><span class="d">From the design sheet to improvement cycles, in Python only, with no key and no cost.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/agent-templates/workflows/README.md"><span class="lang">Runnable templates · no code</span><span class="t">Five ready agents in n8n</span><span class="d">WhatsApp customer service, bookings, lead qualification, invoice reconciliation, tender summaries. With shadow mode and an audit log.</span></a></li>
      <li><a href="read.html?p=02-saudi-market-knowledge-framework/founder-agents/README.md"><span class="lang">Founder agents</span><span class="t">Twelve support agents</span><span class="d">From the regulatory navigator to the pitch coach; each definition pastes into any AI assistant. Not yet used by founders.</span></a></li>
      <li><a href="read.html?p=04-entrepreneur-toolkit/README.md"><span class="lang">Toolkit</span><span class="t">Templates and calculators</span><span class="d">From the idea canvas to the paid pilot terms sheet, with calculators for task cost, customer return, funnel and dilution.</span></a></li>
      <li><a href="read.html?p=05-agentic-ai-lab/exercises/README.md"><span class="lang">Exercises</span><span class="t">Eighteen practical exercises</span><span class="d">Each turns a course output into something checkable: a file that passes a linter, or a model that builds without a blocking warning.</span></a></li>
      <li><a href="workbook/index.html"><span class="lang">Arabic</span><span class="t">Venture workbook</span><span class="d">The gates of the four courses on one page, with evidence for each item. Saved in your browser and exported as a text file.</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-learn">
    <details>
      <summary><h2 id="h-learn">Learn and build capability</h2></summary>
    <p>Four sequential courses, 76 hours, in two tracks: a low-code core and a deeper track for programmers. Each ends in a business output assessed on evidence. <strong>You do not need to finish them before using the tools or building a venture:</strong> every lesson can be read on its own in the <a href="read.html?p=knowledge/README.md">knowledge base</a>.</p>
    <ul class="grid four">
      <li><a href="read.html?p=03-courses/01-opportunity/syllabus.md"><span class="lang">Course 1 · 16 hours · beginner</span><span class="t">Finding your agentic opportunity</span><span class="d">Seven lessons that end in an opportunity thesis backed by customer interviews.</span></a></li>
      <li><a href="read.html?p=03-courses/02-build/syllabus.md"><span class="lang">Course 2 · 24 hours · beginner to intermediate</span><span class="t">Building AI agents</span><span class="d">Eight lessons that end in a working agent and the evidence that it works.</span></a></li>
      <li><a href="read.html?p=03-courses/03-launch/syllabus.md"><span class="lang">Course 3 · 20 hours · intermediate</span><span class="t">Launch and business model</span><span class="d">Seven lessons that end in a first product used by a real customer and a price computed from the log.</span></a></li>
      <li><a href="read.html?p=03-courses/04-scale-and-govern/syllabus.md"><span class="lang">Course 4 · 16 hours · advanced</span><span class="t">Scale and govern</span><span class="d">Six lessons that end in an operating architecture, a risk register and an investor pitch.</span></a></li>
    </ul>
    <h3 id="h-ways">Other ways to learn</h3>
    <ul class="grid">
      <li><a href="read.html?p=journey/README.md#english"><span class="lang">Guided path · optional</span><span class="t">The 12-week venture journey</span><span class="d">Find, build, sell, operate. Progress is decided at three gates passed on evidence, not on lessons completed.</span></a></li>
      <li><a href="read.html?p=01-academy/learning-pathways.md"><span class="t">Learning pathways</span><span class="d">The full path by stage, with what matches it in Riyada, Bayan and the lab exercises.</span></a></li>
      <li><a href="read.html?p=03-courses/TRAINER-GUIDE.md"><span class="t">Programme trainer guide</span><span class="d">What a trainer or an organisation needs to deliver the four courses: requirements, assessment, preparation.</span></a></li>
      <li><a href="read.html?p=01-academy/instructor-kit/README.md"><span class="t">Instructor kit: fifteen weeks</span><span class="d">A full semester or two terms, with criteria for judging whether delivery worked.</span></a></li>
      <li><a href="library.html"><span class="t">Methodology library</span><span class="d">One standard card per framework a founder needs, with its source, template and example, filtered by stage and tier.</span></a></li>
    </ul>
    <p class="src">All four courses have their first content. No course has been piloted with a cohort, and the journey and its gates have not been applied to any participant.</p>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-videos">
    <details>
      <summary><h2 id="h-videos">Watch: from opportunity to venture</h2></summary>
    <p>Four short videos in Arabic: the opportunity, the technology, checking demand before building, and the Saudi market. Motion graphics with a synthetic voice and generated music; no filmed footage. <a href="read.html?p=assets/videos/README.md">How they were made, and their limits</a>.</p>
    <ul class="videos">
      <li><video controls preload="none" poster="assets/videos/01-opportunity.jpg" aria-label="Video 1: The biggest business opportunity may be in front of you now"><source src="assets/videos/01-opportunity.mp4" type="video/mp4"><a href="assets/videos/01-opportunity.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 1 · 1:36 · Arabic</span><span class="t">The biggest business opportunity may be in front of you now</span></div></li>
      <li><video controls preload="none" poster="assets/videos/02-chatbot-vs-agent.jpg" aria-label="Video 2: What separates a chatbot from an AI agent?"><source src="assets/videos/02-chatbot-vs-agent.mp4" type="video/mp4"><a href="assets/videos/02-chatbot-vs-agent.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 2 · 1:31 · Arabic</span><span class="t">What separates a chatbot from an AI agent?</span></div></li>
      <li><video controls preload="none" poster="assets/videos/03-validate-before-build.jpg" aria-label="Video 3: Do not build before you have shown that someone will buy"><source src="assets/videos/03-validate-before-build.mp4" type="video/mp4"><a href="assets/videos/03-validate-before-build.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 3 · 1:35 · Arabic</span><span class="t">Do not build before you have shown that someone will buy</span></div></li>
      <li><video controls preload="none" poster="assets/videos/04-saudi-market.jpg" aria-label="Video 4: How to build an AI company in the Saudi market"><source src="assets/videos/04-saudi-market.mp4" type="video/mp4"><a href="assets/videos/04-saudi-market.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 4 · 1:48 · Arabic</span><span class="t">How to build an AI company in the Saudi market</span></div></li>
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-cases">
    <details>
      <summary><h2 id="h-cases">Cases and company paths</h2></summary>
    <p>What others have tried in this market, with the evidence level of each case.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/README.md#in-english"><span class="lang">Published sources</span><span class="t">{N_CASES} operating cases, {N_SAUDI} of them Saudi</span><span class="d">Each with its evidence level. What a company says about itself is attributed to it, not presented as verified.</span></a></li>
      <li><a href="read.html?p=06-case-studies/ventures/README.md"><span class="lang">Published sources</span><span class="t">Company paths</span><span class="d">Growth, funding and regulatory decisions in Saudi, regional and global companies building agents.</span></a></li>
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-c1">
    <details>
      <summary><h2 id="h-c1">Course 1 decks: Finding your agentic opportunity</h2></summary>
    <p>Seven decks, in Arabic. Inside a deck: left arrow or space to advance, <kbd>N</kbd> for speaker notes, <kbd>F</kbd> for full screen, <kbd>P</kbd> to print.</p>
    <ul class="grid">
{C1}
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-c2">
    <details>
      <summary><h2 id="h-c2">Course 2 decks: Building AI agents</h2></summary>
    <p>Eight decks, in Arabic. Invented examples and figures are marked on each slide.</p>
    <ul class="grid">
{C2}
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-c3">
    <details>
      <summary><h2 id="h-c3">Course 3 decks: Launch and business model</h2></summary>
    <p>Seven decks, in Arabic. Invented examples and figures are marked on their slides.</p>
    <ul class="grid">
{C3}
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-c4">
    <details>
      <summary><h2 id="h-c4">Course 4 decks: Scale and govern</h2></summary>
    <p>Six decks, in Arabic. Invented examples and figures are marked on their slides.</p>
    <ul class="grid">
{C4}
    </ul>
    </details>
  </section>
  <section class="fold" aria-labelledby="h-cg">
    <details>
      <summary><h2 id="h-cg">Companion deck: Founder planning guide</h2></summary>
    <p>One deck for all four courses: what to plan and what to test. It is not a course module.</p>
    <ul class="grid">
{CG}
    </ul>
    </details>
  </section>
  <section class="fold start" aria-labelledby="h-co">
    <details>
      <summary><h2 id="h-co">Three repositories, one job each</h2></summary>
    <p>Each works on its own, and this reference is complete without the other two. We link; we do not copy.</p>
    <ul class="grid">
      <li><a href="read.html?p=ecosystem/README.md#in-english"><span class="t">The Academy</span><span class="d">This reference: knowledge, the Saudi framework, tools, labs, cases, methods and courses.</span></a></li>
      <li><a href="https://github.com/malenezi/riyada"><span class="t">Riyada</span><span class="d">Skills, context files and templates for a founder who builds and runs a company with agents. Optional.</span></a></li>
      <li><a href="https://github.com/malenezi/bayan"><span class="t">Bayan</span><span class="d">Skills and linters for correct Arabic interfaces, presentations and text. Optional.</span></a></li>
    </ul>
    </details>
  </section>
</div>
</main>
{FOOTER}
<script src="assets/site/page.js" defer></script>
<script>
/* A link to a section inside a folded part of the page opens that part. */
(function () {
  function open() {
    if (!location.hash) return;
    var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    var fold = target && target.closest("details");
    if (fold && !fold.open) { fold.open = true; target.scrollIntoView(); }
  }
  addEventListener("hashchange", open);
  open();
})();
</script>
</body>'''

# The five impact levels as shown on the landing pages: (Arabic level, Arabic measure, Arabic status,
# English level, English measure, English status). Kept in step with ecosystem/impact-model.md and impact/README.md.
LEVELS = [
    ("1. الوصول", "زوار، وزيارات متكررة، وزيارات من البحث", "لم يُقَس بعد",
     "1. Reach", "Visitors, returning visitors, search traffic", "Not yet measured"),
    ("2. الاستخدام", "أدلة ودروس قُرئت، وقوالب وحاسبات استُخدمت", "لم يُقَس بعد",
     "2. Use", "Guides and lessons read, templates and calculators used", "Not yet measured"),
    ("3. التطبيق", "مشكلات قُيّمت، وفرص تحقّق منها أصحابها، ووكلاء بُنيت وقُيّمت", "<bdi dir=\"ltr\">0</bdi> فرصة مسجلة · <bdi dir=\"ltr\">0</bdi> بوابة اجتيزت",
     "3. Application", "Problems assessed, opportunities validated, agents built and evaluated", "0 opportunities recorded · 0 gates passed"),
    ("4. النتيجة التجارية", "تجارب تشغيلية مدفوعة، وعملاء يدفعون، ووفورات تشغيلية مقاسة وموثّقة بخط أساس", "<bdi dir=\"ltr\">0</bdi> في كل مقياس",
     "4. Commercial outcome", "Paid pilots, paying customers, savings measured against a baseline", "0 on every measure"),
    ("5. المساهمة في المنظومة", "مساهمون، ومراجعات مختصين، وحالات سعودية موثّقة، وجهات تعتمد المواد", "مساهم خارجي واحد · <bdi dir=\"ltr\">0</bdi> مراجعة مختص · <bdi dir=\"ltr\">0</bdi> جهة معتمِدة",
     "5. Ecosystem contribution", "Contributors, specialist reviews, verified Saudi cases, adopting institutions", "1 outside contributor · 0 specialist reviews · 0 adopters"),
]
