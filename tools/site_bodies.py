# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The bodies of the two landing pages, kept apart from tools/build_site.py so the generator stays readable.

Placeholders in braces are filled by tools/build_site.py: counts and lists come from the resource catalog
(tools/build_catalog.py), the deck cards from tools/build_slides.py. Edit here, then run
    python3 tools/build_site.py
"""

BODY_AR = r'''<body>
<a class="skip" href="#main">انتقل إلى المحتوى</a>
<nav class="sitenav" aria-label="أقسام المرجع"><div class="wrap">
{SITENAV}
</div></nav>
<header>
  <div class="wrap hero">
    <div>
      <p class="eyebrow">الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي <bdi dir="ltr" lang="en">(SAAEA)</bdi> · مرجع مفتوح</p>
      <h1>ابنِ مشروعك القائم على الوكلاء الأذكياء في السوق السعودي</h1>
      <p class="lead">مرجع مفتوح، محتواه باللغة العربية أساساً، لكل من يبني مشروعاً بالذكاء الاصطناعي القائم على الوكلاء <bdi dir="ltr" lang="en">(Agentic AI)</bdi> في المملكة أو يدعمه: معرفة موثّقة بأنظمة المملكة وسوقها، وأدوات وقوالب وحاسبات، ومختبرات هندسية، ودراسات حالة، ومقررات منظمة.</p>
      <p>استخدمه الآن، دون تسجيل ودون انتظار فوج. لا يلزمك أن تعرف كيف رُتّب المرجع: ابدأ مما تريد إنجازه، وستصل إلى المورد والأداة والخطوة التالية.</p>
      <div class="actions">
        <a class="btn" href="start.html">ابدأ من هنا</a>
        <a class="btn ghost" href="quick-wins.html">إنجازات سريعة</a>
        <a class="btn ghost" href="explore.html">ابحث في مكتبة الموارد</a>
        <a class="btn ghost" href="diagnostic.html">شخّص جاهزية مشروعك</a>
        <a class="btn ghost" href="index.en.html" lang="en" dir="ltr" hreflang="en">English</a>
      </div>
    </div>
    <img src="assets/brand/saaea-banner.jpg" alt="شعار الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي (SAAEA): تعلّم، ابنِ، انطلق" width="1024" height="576">
  </div>
  <div class="wrap">
    <ul class="stats" aria-label="ما المتاح اليوم">
      <li><b><bdi dir="ltr">{N_DOMAINS}</bdi></b><span>مجالاً في إطار السوق السعودي، لكل معلومة مصدر</span></li>
      <li><b><bdi dir="ltr">{N_TEMPLATES}</bdi></b><span>قالباً ثنائي اللغة، و<bdi dir="ltr">{N_CALC}</bdi> حاسبات</span></li>
      <li><b><bdi dir="ltr">{N_AGENTS}</bdi></b><span>وكيلاً مساعداً للمؤسس</span></li>
      <li><b><bdi dir="ltr">{N_LABS}</bdi></b><span>مختبرات تعمل دون مفتاح <bdi dir="ltr" lang="en">API</bdi></span></li>
      <li><b><bdi dir="ltr">{N_CARDS}</bdi></b><span>بطاقة منهجية</span></li>
      <li><b><bdi dir="ltr">{N_LESSONS}</bdi></b><span>درساً في أربعة مقررات</span></li>
    </ul>
  </div>
  <nav class="subnav" aria-label="أقسام الصفحة">
    <div class="wrap">
      <a href="#h-overview">المرجع في صورة</a>
      <a href="#h-today">ابدأ اليوم</a>
      <a href="#h-do">ماذا تريد أن تنجز؟</a>
      <a href="#h-who">من أنت؟</a>
      <a href="#h-pillars">المحاور</a>
      <a href="#h-saudi">السوق السعودي</a>
      <a href="#h-build">ابنِ وجرّب</a>
      <a href="#h-learn">تعلّم</a>
      <a href="#h-cases">الحالات والفرص</a>
      <a href="#h-join">ساهم</a>
      <a href="#h-state">الدليل والشفافية</a>
      <a href="#h-decks">العروض التقديمية</a>
    </div>
  </nav>
</header>
<main class="wrap" id="main">
  <p class="note">مبادرة شخصية مستقلة أسّسها ويشرف عليها أ.د. ممدوح العنزي. ليست جهة حكومية، ولا تمثل أي جهة، ولا تحمل اعتماد أي جهة. المحتوى تعليمي، وليس استشارة نظامية أو ضريبية أو مالية.</p>

  <section class="overview" aria-labelledby="h-overview">
    <h2 id="h-overview">المرجع في صورة واحدة</h2>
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
  </section>

  <section aria-labelledby="h-today">
    <h2 id="h-today">اخرج بنتيجة اليوم، في جلسة واحدة</h2>
    <p>مداخل لحاجات تتكرر، كل منها يبدأ بخطوات تنجزها في نحو ساعة وينتهي بمخرج ملموس تبني عليه غداً. لا تسجيل، ولا فوج، ولا مقرر سابق. ومن أراد تجربة كاملة بخطواتها وأدواتها فأمامه <a href="quick-wins.html">الإنجازات العملية السريعة</a>.</p>
    <ul class="grid">
      <li><a href="diagnostic.html"><span class="meta">لا تعرف من أين تبدأ؟</span><span class="t">شخّص جاهزية مشروعك للسوق السعودي</span><span class="d">ثلاثون سؤالاً عن الأدلة التي بين يديك في ستة أبعاد، وتقرير بالفجوات الحرجة لمرحلتك وخطة لثلاثين يوماً. نحو عشرين دقيقة، ولا يُرسل أي جواب.</span></a></li>
      <li><a href="pages/guides/01-discover-and-validate-an-opportunity.html"><span class="meta">لديك فكرة</span><span class="t">تحقّق من فكرة مشروع</span><span class="d">تخرج بمرشح مختار بدرجة موزونة، والمعيار الذي تختبره أولاً، وثلاثة طلبات مقابلة مرسلة.</span></a></li>
      <li><a href="pages/guides/02-agentic-ai-in-your-business.html"><span class="meta">تملك منشأة</span><span class="t">اعرف أين يفيدك الوكيل في منشأتك</span><span class="d">تخرج بعمل مرشح، وتقدير أولي للوفر تعرف ما يلزم لتأكيده، وحدود مكتوبة لما يُسمح للوكيل به.</span></a></li>
      <li><a href="pages/guides/03-build-your-first-agent.html"><span class="meta">تبني</span><span class="t">شغّل أول وكيل على جهازك</span><span class="d">تخرج بوكيل يعمل دون مفتاح <bdi dir="ltr" lang="en">API</bdi>، وملاحظات أول اختبار، وورقة تصميم لوكيلك.</span></a></li>
      <li><a href="pages/guides/04-saudi-regulations-for-ai-founders.html"><span class="meta">تسأل عن الأنظمة</span><span class="t">اعرف ما يلزمك نظامياً في المملكة</span><span class="d">تخرج بمذكرة موضع تنظيمي مبدئية، ومصدر كل ما يلزمك وتاريخ التحقق منه، وأسئلة جاهزة لمحاميك.</span></a></li>
      <li><a href="pages/guides/10-take-an-agentic-product-to-market.html"><span class="meta">تبيع</span><span class="t">ابدأ الوصول إلى أول عملائك</span><span class="d">تخرج بعشرة أسماء محددة، وثلاث رسائل مرسلة، وأضعف خطوة في قمعك.</span></a></li>
      <li><a href="hub.html"><span class="meta">تبحث عن جهة أو برنامج</span><span class="t">مركز موارد المؤسس السعودي</span><span class="d"><bdi dir="ltr">{N_HUB}</bdi> مورداً خارجياً موثّقاً بتاريخ: أين تؤسس، ومن يموّل، وأي منصة للتوظيف والضريبة والمنافسات، بثماني رحلات بحسب حاجتك.</span></a></li>
      <li><a href="venture/index.html"><span class="meta">تبني مشروعاً</span><span class="t">رحلة المشروع: اثنتا عشرة أداة في ست مراحل</span><span class="d">من التحقق من المشكلة إلى التسعير والتجربة التشغيلية المدفوعة والتوقع المالي والجاهزية التنظيمية، مع ملف مشروع في متصفحك يُصدَّر Markdown أو PDF.</span></a></li>
      <li><a href="tools.html"><span class="meta">تحسب</span><span class="t">أدوات تعمل في متصفحك</span><span class="d">تقييم الفرص، وتكلفة المهمة المنجزة، والعائد عند العميل، وقمع العملاء، وتخفيف الملكية. لا يُرسل أي رقم تدخله.</span></a></li>
    </ul>
    <p class="src">استخدمت شيئاً منها؟ <a href="https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=used-this.yml">أخبرنا بما حدث</a>، ولو لم يفد. هذه الرحلات لم تُجرَّب مع مستخدمين بعد، وبلاغك هو ما سيقول هل تنفع.</p>
  </section>

  <section class="start" aria-labelledby="h-do">
    <h2 id="h-do">ماذا تريد أن تنجز؟</h2>
    <p>كل سؤال يأخذك إلى دليل قصير يرتب لك الموارد التي تجيب عنه، ويقول بوضوح ما الذي لم يُختبر بعد. لا يُشترط أن تكون أتممت أي مقرر.</p>
    <ul class="grid">
{QUESTIONS}
    </ul>
    <p class="more"><a href="read.html?p=guides/README.md">كل أدلة الأسئلة</a><a href="explore.html">مكتبة الموارد</a><a href="read.html?p=knowledge/README.md">قاعدة المعرفة بحسب الموضوع</a><a href="start.html">ابدأ من هنا: ست رحلات بحسب حاجتك</a><a href="read.html?p=START-HERE.md">عن المرجع: الأسئلة الشائعة</a></p>
  </section>

  <section aria-labelledby="h-who">
    <h2 id="h-who">من أنت؟</h2>
    <p>مدخل لكل دور إلى المحتوى نفسه. اختر دورك لترى الموارد التي تناسبه.</p>
    <ul class="chips">
{AUDIENCES}
    </ul>
  </section>

  <section aria-labelledby="h-pillars">
    <h2 id="h-pillars">ثمانية محاور في مرجع واحد</h2>
    <p>تتصل المحاور بعضها ببعض، ويُستخدم كل منها وحده.</p>
    <ul class="grid">
{PILLARS}
    </ul>
  </section>

  <section class="start" aria-labelledby="h-saudi">
    <h2 id="h-saudi">المعرفة بالسوق السعودي: ما يميّز هذا المرجع</h2>
    <p>تفيد الهيئة العامة للإحصاء بأن <bdi dir="ltr">33.1%</bdi> من المنشآت في المملكة استخدمت تقنيات الذكاء الاصطناعي في عام 2025؛ أي أن نحو ثلثي المنشآت لم تبدأ بعد. وفي المقابل، يغلب على المحتوى المتاح لمن يسعى إلى بناء حلول لهذه المنشآت الطابع العام واللغة الإنجليزية، دون مراعاة كافية لأنظمة المملكة وسياقها.</p>
    <p class="src">المصدر: «إحصاءات نفاذ واستخدام تقنية المعلومات والاتصالات للمنشآت 2025»، الهيئة العامة للإحصاء. تاريخ التحقق: 20 نوفمبر 2026 (البند <bdi dir="ltr">A1</bdi> في <a href="read.html?p=SOURCES.md">سجل المصادر</a>).</p>
    <p>اثنا عشر مجالاً، لكل معلومة فيها مصدر رسمي وتاريخ تحقق. <strong>لا معلومة رقمية دون مصدر موثوق وتاريخ تحقق،</strong> وما لم يُوثَّق من مصدره حُذف وقُيِّد سبب حذفه.</p>
    <ul class="grid six">
{DOMAINS}
    </ul>
    <p class="more"><a href="read.html?p=02-saudi-market-knowledge-framework/regulatory-register.ar.md">السجل التنظيمي</a><a href="read.html?p=02-saudi-market-knowledge-framework/official-directory.md">دليل الجهات الرسمية</a><a href="read.html?p=02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md">دليل برامج التمويل</a><a href="read.html?p=02-saudi-market-knowledge-framework/founder-compliance-checklist.md">قائمة الامتثال للمؤسس</a><a href="read.html?p=guides/04-saudi-regulations-for-ai-founders.md">ما الأنظمة التي تنطبق على مشروعي؟</a></p>
    <p class="src">ملخصات تعليمية، وليست رأياً نظامياً. لم يراجعها محامٍ ولا مستشار ضريبي حتى الآن. وإن خالف النص الرسمي ما هنا، فالعبرة بالنص الرسمي.</p>
  </section>

  <section aria-labelledby="h-build">
    <h2 id="h-build">ابنِ وجرّب</h2>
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
  </section>

  <section class="start" aria-labelledby="h-learn">
    <h2 id="h-learn">تعلّم وطوّر قدراتك</h2>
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
  </section>

  <section aria-labelledby="h-videos">
    <h2 id="h-videos">شاهد: من الفرصة إلى المشروع</h2>
    <p>أربعة فيديوهات قصيرة، في كل منها معرفة قابلة للتطبيق: الفرصة، ثم التقنية، ثم التحقق من الطلب، ثم السوق السعودي.</p>
    <ul class="videos">
      <li><video controls preload="none" poster="assets/videos/01-opportunity.jpg" aria-label="الفيديو 1: أكبر فرصة تجارية قد تكون أمامك الآن"><source src="assets/videos/01-opportunity.mp4" type="video/mp4"><a href="assets/videos/01-opportunity.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 1 · <bdi dir="ltr">1:36</bdi></span><span class="t">أكبر فرصة تجارية قد تكون أمامك الآن</span><span class="d">ثلثا المنشآت في المملكة لم تبدأ بعد: أين الفرصة، وكيف تتحول عملية متكررة إلى منتج؟</span></div></li>
      <li><video controls preload="none" poster="assets/videos/02-chatbot-vs-agent.jpg" aria-label="الفيديو 2: ما الفرق بين Chatbot والوكيل الذكي؟"><source src="assets/videos/02-chatbot-vs-agent.mp4" type="video/mp4"><a href="assets/videos/02-chatbot-vs-agent.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 2 · <bdi dir="ltr">1:31</bdi></span><span class="t">ما الفرق بين <bdi dir="ltr" lang="en">Chatbot</bdi> والوكيل الذكي؟</span><span class="d">الفرق بين نموذج يجيب ووكيل ينفّذ، وعناصر الوكيل الأربعة، وحدود استقلاليته.</span></div></li>
      <li><video controls preload="none" poster="assets/videos/03-validate-before-build.jpg" aria-label="الفيديو 3: لا تبنِ منتجاً قبل أن تثبت أن أحداً يريد شراءه"><source src="assets/videos/03-validate-before-build.mp4" type="video/mp4"><a href="assets/videos/03-validate-before-build.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 3 · <bdi dir="ltr">1:35</bdi></span><span class="t">لا تبنِ منتجاً قبل أن تثبت أن أحداً يريد شراءه</span><span class="d">ثلاثة أسئلة قبل أول سطر برمجي، ومثال متجر إلكتروني من المقابلة إلى القياس.</span></div></li>
      <li><video controls preload="none" poster="assets/videos/04-saudi-market.jpg" aria-label="الفيديو 4: كيف تبني شركة ذكاء اصطناعي في السوق السعودي؟"><source src="assets/videos/04-saudi-market.mp4" type="video/mp4"><a href="assets/videos/04-saudi-market.mp4">نزّل الفيديو</a></video><div class="cap"><span class="meta">الفيديو 4 · <bdi dir="ltr">1:48</bdi></span><span class="t">كيف تبني شركة ذكاء اصطناعي في السوق السعودي؟</span><span class="d">أربعة أبعاد لا يستغني عنها مشروع وكلاء في المملكة، وما تتيحه الأكاديمية.</span></div></li>
    </ul>
    <p class="src">رسوم حركية وتعليق بصوت اصطناعي وموسيقى مولّدة؛ لا مشاهد مصوّرة. <a href="read.html?p=assets/videos/transcripts.md">نصوص التعليق</a> · <a href="read.html?p=assets/videos/README.md">كيف صُنعت وما حدودها</a></p>
  </section>

  <section aria-labelledby="h-cases">
    <h2 id="h-cases">الحالات والفرص</h2>
    <p>ما جرّبه غيرك في السوق، بمستوى الدليل في كل حالة؛ ومشكلات حقيقية تنتظر من يحلّها حين تصل.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/README.md"><span class="meta">من مصادر منشورة</span><span class="t">{N_CASES} حالة تشغيل، {N_SAUDI} منها سعودية</span><span class="d">مع مستوى الدليل في كل حالة. ما تعلنه شركة عن نفسها يُنسب إليها، ولا يُقدَّم نتيجةً تحقق منها أحد.</span></a></li>
      <li><a href="read.html?p=06-case-studies/ventures/README.md"><span class="meta">من مصادر منشورة</span><span class="t">مسارات شركات</span><span class="d">قرارات النمو والتمويل والتنظيم في شركات سعودية وإقليمية وعالمية تبني الوكلاء.</span></a></li>
      <li><a href="read.html?p=opportunities/README.md"><span class="meta">فارغة حتى الآن</span><span class="t">منصة فرص الذكاء الاصطناعي الوكيلي</span><span class="d">سجل لمشكلات حقيقية من منشآت سعودية، يُكتب كل منها بصيغة واحدة وبثلاث درجات للسرية. لم تُسجَّل فيه أي فرصة بعد.</span></a></li>
      <li><a href="read.html?p=challenge/README.md"><span class="meta">لم يُفتح بعد</span><span class="t">تحدي ريادة الأعمال في الذكاء الاصطناعي الوكيلي</span><span class="d">فوج يحوّل مشكلات المنصة إلى وكلاء يعملون ثم إلى عميل يدفع. لم يُنشر باب التسجيل، ولا مشاركين ولا منشآت مستضيفة بعد.</span></a></li>
    </ul>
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

  <section aria-labelledby="h-decks">
    <h2 id="h-decks">العروض التقديمية</h2>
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
  </section>

  <section class="start" aria-labelledby="h-co">
    <h2 id="h-co">ثلاثة مستودعات، لكل منها عمل</h2>
    <p>يعمل كل منها مستقلاً، ويكتمل هذا المرجع بدون الآخرَين. نربط ولا ننسخ. <a href="read.html?p=ecosystem/README.md">هوية المبادرة ومنظومتها</a></p>
    <ul class="grid">
      <li><a href="read.html?p=ecosystem/README.md"><span class="t">الأكاديمية</span><span class="d">هذا المرجع: المعرفة، وإطار السوق السعودي، والأدوات، والمختبرات، والحالات، والمنهجيات، والمقررات.</span></a></li>
      <li><a href="https://github.com/malenezi/riyada"><span class="t">ريادة</span><span class="d">مهارات وملفات سياق وقوالب لمؤسس يبني منشأته ويشغّلها بالوكلاء. اختياري.</span></a></li>
      <li><a href="https://github.com/malenezi/bayan"><span class="t">بيان</span><span class="d">مهارات ومدققات لواجهات وعروض ونصوص عربية سليمة. اختياري.</span></a></li>
    </ul>
  </section>
</main>
<footer>
  <div class="wrap">المحتوى برخصة <bdi dir="ltr" lang="en">CC BY 4.0</bdi>، والبرامج برخصة <bdi dir="ltr" lang="en">Apache-2.0</bdi>، ومحرك العروض من «بيان» برخصة <bdi dir="ltr" lang="en">MIT</bdi>. مبادرة شخصية مستقلة. لم تُجرَّب المقررات مع فوج حتى الآن، ولم يراجع المحتوى التنظيمي محامٍ ولا مستشار ضريبي ولا مختص أمني.</div>
</footer>
</body>'''


BODY_EN = r'''<body>
<a class="skip" href="#main">Skip to content</a>
<nav class="sitenav" aria-label="Sections"><div class="wrap">
{SITENAV}
</div></nav>
<header>
  <div class="wrap hero">
    <div>
      <p class="eyebrow">Saudi Agentic AI Entrepreneurship Academy (SAAEA) · an open reference</p>
      <h1>Build an agentic AI business in Saudi Arabia</h1>
      <p class="lead">An open, Arabic-first reference for anyone building or supporting an agentic AI business in the Kingdom: sourced knowledge of Saudi regulation and markets, templates and calculators, engineering labs, case studies and structured courses.</p>
      <p>Use it today, with no registration and no cohort to wait for. You do not need to know how the reference is organized: start from what you want to get done, and you will reach the resource, the tool and the next step.</p>
      <p class="ar" lang="ar" dir="rtl">الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي</p>
      <div class="actions">
        <a class="btn" href="start.en.html">Start here</a>
        <a class="btn ghost" href="quick-wins.en.html">Quick wins</a>
        <a class="btn ghost" href="explore.en.html">Search the resource library</a>
        <a class="btn ghost" href="diagnostic.en.html">Diagnose your readiness</a>
        <a class="btn ghost" href="index.html" lang="ar" dir="rtl" hreflang="ar">العربية</a>
      </div>
    </div>
    <img src="assets/brand/saaea-banner.jpg" alt="Saudi Agentic AI Entrepreneurship Academy (SAAEA): learn, build, launch" width="1024" height="576">
  </div>
  <div class="wrap">
    <ul class="stats" aria-label="Available today">
      <li><b>{N_DOMAINS}</b><span>Saudi framework domains, every fact sourced</span></li>
      <li><b>{N_TEMPLATES}</b><span>bilingual templates and {N_CALC} calculators</span></li>
      <li><b>{N_AGENTS}</b><span>founder-support agents</span></li>
      <li><b>{N_LABS}</b><span>labs that run without an API key</span></li>
      <li><b>{N_CARDS}</b><span>method cards</span></li>
      <li><b>{N_LESSONS}</b><span>lessons in four courses</span></li>
    </ul>
  </div>
  <nav class="subnav" aria-label="Sections">
    <div class="wrap">
      <a href="#h-overview">At a glance</a>
      <a href="#h-today">Start today</a>
      <a href="#h-do">What do you want to do?</a>
      <a href="#h-who">Who are you?</a>
      <a href="#h-pillars">Pillars</a>
      <a href="#h-saudi">Saudi market</a>
      <a href="#h-build">Build</a>
      <a href="#h-learn">Learn</a>
      <a href="#h-cases">Cases</a>
      <a href="#h-join">Contribute</a>
      <a href="#h-state">Evidence</a>
      <a href="#h-c1">Decks</a>
    </div>
  </nav>
</header>
<main class="wrap" id="main">
  <p class="note">An independent personal initiative, founded and maintained by Prof. Mamdouh Alenezi. It is not a government body and represents none. The content is educational, not legal, tax or financial advice. Most pages are written in Arabic with English terms; syllabi, the trainer guide, the framework's domain pages and the lab code are in English or in both.</p>

  <section class="overview" aria-labelledby="h-overview">
    <h2 id="h-overview">SAAEA at a glance</h2>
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
  </section>

  <section aria-labelledby="h-today">
    <h2 id="h-today">Get a result today, in one sitting</h2>
    <p>Entry points for needs that keep coming up. Each opens with steps for about an hour and ends in something concrete to build on tomorrow. No registration, no cohort, no prior course. The guides are in Arabic; the browser tools have English labels. For a complete experience with its steps and tools, see the <a href="quick-wins.en.html">quick wins</a>.</p>
    <ul class="grid">
      <li><a href="diagnostic.en.html"><span class="meta">Not sure where to start?</span><span class="t">Diagnose your venture's readiness for the Saudi market</span><span class="d">Thirty questions about the evidence you hold across six dimensions, and a report with the critical gaps for your stage and a 30-day plan. About twenty minutes; no answer is sent.</span></a></li>
      <li><a href="pages/guides/01-discover-and-validate-an-opportunity.html"><span class="meta">You have an idea</span><span class="t">Validate a business idea</span><span class="d">A chosen candidate with a weighted score, the criterion to test first, and three interview requests sent.</span></a></li>
      <li><a href="pages/guides/02-agentic-ai-in-your-business.html"><span class="meta">You run a business</span><span class="t">Find where an agent helps your business</span><span class="d">A candidate task, a first estimate of the saving and what it takes to confirm it, and written limits for the agent.</span></a></li>
      <li><a href="pages/guides/03-build-your-first-agent.html"><span class="meta">You build</span><span class="t">Run a first agent on your machine</span><span class="d">A working agent with no API key, notes from a first test, and a design sheet for your own agent.</span></a></li>
      <li><a href="pages/guides/04-saudi-regulations-for-ai-founders.html"><span class="meta">You ask about rules</span><span class="t">Know what Saudi regulation asks of you</span><span class="d">A first regulatory position note, the source and verification date of each obligation, and questions for your lawyer.</span></a></li>
      <li><a href="pages/guides/10-take-an-agentic-product-to-market.html"><span class="meta">You sell</span><span class="t">Start reaching your first customers</span><span class="d">Ten named prospects, three messages sent, and the weakest step in your funnel.</span></a></li>
      <li><a href="hub.en.html"><span class="meta">Looking for an authority or programme</span><span class="t">Saudi Founder Resource Hub</span><span class="d">Seventy-two verified, dated external resources: where to register, who funds what, which platforms handle hiring, tax and tenders, with eight journeys by need.</span></a></li>
      <li><a href="venture/index.en.html"><span class="meta">You build a venture</span><span class="t">The Venture Toolkit: twelve tools in six stages</span><span class="d">From validating the problem to pricing, paid pilots, a financial forecast and regulatory readiness, with a private workspace that exports Markdown or PDF.</span></a></li>
      <li><a href="tools.en.html"><span class="meta">You calculate</span><span class="t">Tools that run in your browser</span><span class="d">Opportunity assessment, cost per resolved task, the customer's return, the customer funnel and dilution. Nothing you type is sent.</span></a></li>
    </ul>
    <p class="src">Used one? <a href="https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=used-this.yml">Tell us what happened</a>, even if it did not help. These journeys have not been tried with users yet.</p>
  </section>

  <section class="start" aria-labelledby="h-do">
    <h2 id="h-do">What do you want to do?</h2>
    <p>Each question opens a short guide that puts the relevant resources in order and states plainly what has not yet been tested. No completed course is required. The guides are in Arabic, each with an English summary.</p>
    <ul class="grid">
{QUESTIONS}
    </ul>
    <p class="more"><a href="read.html?p=guides/README.md">All question guides</a><a href="explore.en.html">Resource library</a><a href="read.html?p=knowledge/README.md">Knowledge base by topic</a><a href="start.en.html">Start here: six journeys by need</a><a href="read.html?p=README.en.md">Read the overview</a></p>
  </section>

  <section aria-labelledby="h-who">
    <h2 id="h-who">Who are you?</h2>
    <p>One entry point per role into the same content. Pick yours to see the resources that fit.</p>
    <ul class="chips">
{AUDIENCES}
    </ul>
  </section>

  <section aria-labelledby="h-pillars">
    <h2 id="h-pillars">Eight pillars, one reference</h2>
    <p>The pillars link to each other, and each can be used on its own.</p>
    <ul class="grid">
{PILLARS}
    </ul>
  </section>

  <section class="start" aria-labelledby="h-saudi">
    <h2 id="h-saudi">Saudi market knowledge: what sets this reference apart</h2>
    <p>The General Authority for Statistics reports that 33.1% of businesses in the Kingdom used AI technologies in 2025, so about two thirds had not started. Most material for people building solutions for them is generic, in English, and pays little attention to Saudi regulation and context.</p>
    <p class="src">Source: "ICT access and usage statistics for establishments 2025", General Authority for Statistics. Checked 20 November 2026 (item A1 in the <a href="read.html?p=SOURCES.md">source register</a>).</p>
    <p>Twelve domains, every fact with an official source and a verification date. What could not be traced to its source was removed, and the removal recorded.</p>
    <ul class="grid six">
{DOMAINS}
    </ul>
    <p class="more"><a href="read.html?p=02-saudi-market-knowledge-framework/regulatory-register.md">Regulatory register</a><a href="read.html?p=02-saudi-market-knowledge-framework/official-directory.md">Official directory</a><a href="read.html?p=02-saudi-market-knowledge-framework/06-funding-investment/funding-directory.md">Funding directory</a><a href="read.html?p=02-saudi-market-knowledge-framework/founder-compliance-checklist.md">Founder compliance checklist</a><a href="read.html?p=guides/04-saudi-regulations-for-ai-founders.md">Which regulations apply to me?</a></p>
    <p class="src">Educational summaries, not legal advice. No lawyer or tax adviser has reviewed them yet. Where the official text differs, the official text governs.</p>
  </section>

  <section aria-labelledby="h-build">
    <h2 id="h-build">Build and experiment</h2>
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
  </section>

  <section class="start" aria-labelledby="h-learn">
    <h2 id="h-learn">Learn and build capability</h2>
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
  </section>

  <section aria-labelledby="h-videos">
    <h2 id="h-videos">Watch: from opportunity to venture</h2>
    <p>Four short videos in Arabic: the opportunity, the technology, checking demand before building, and the Saudi market. Motion graphics with a synthetic voice and generated music; no filmed footage. <a href="read.html?p=assets/videos/README.md">How they were made, and their limits</a>.</p>
    <ul class="videos">
      <li><video controls preload="none" poster="assets/videos/01-opportunity.jpg" aria-label="Video 1: The biggest business opportunity may be in front of you now"><source src="assets/videos/01-opportunity.mp4" type="video/mp4"><a href="assets/videos/01-opportunity.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 1 · 1:36 · Arabic</span><span class="t">The biggest business opportunity may be in front of you now</span></div></li>
      <li><video controls preload="none" poster="assets/videos/02-chatbot-vs-agent.jpg" aria-label="Video 2: What separates a chatbot from an AI agent?"><source src="assets/videos/02-chatbot-vs-agent.mp4" type="video/mp4"><a href="assets/videos/02-chatbot-vs-agent.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 2 · 1:31 · Arabic</span><span class="t">What separates a chatbot from an AI agent?</span></div></li>
      <li><video controls preload="none" poster="assets/videos/03-validate-before-build.jpg" aria-label="Video 3: Do not build before you have shown that someone will buy"><source src="assets/videos/03-validate-before-build.mp4" type="video/mp4"><a href="assets/videos/03-validate-before-build.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 3 · 1:35 · Arabic</span><span class="t">Do not build before you have shown that someone will buy</span></div></li>
      <li><video controls preload="none" poster="assets/videos/04-saudi-market.jpg" aria-label="Video 4: How to build an AI company in the Saudi market"><source src="assets/videos/04-saudi-market.mp4" type="video/mp4"><a href="assets/videos/04-saudi-market.mp4">Download the video</a></video><div class="cap"><span class="meta">Video 4 · 1:48 · Arabic</span><span class="t">How to build an AI company in the Saudi market</span></div></li>
    </ul>
  </section>

  <section aria-labelledby="h-cases">
    <h2 id="h-cases">Cases and opportunities</h2>
    <p>What others have tried in this market, with the evidence level of each case; and real problems waiting for builders, once they arrive.</p>
    <ul class="grid">
      <li><a href="read.html?p=06-case-studies/README.md#in-english"><span class="lang">Published sources</span><span class="t">{N_CASES} operating cases, {N_SAUDI} of them Saudi</span><span class="d">Each with its evidence level. What a company says about itself is attributed to it, not presented as verified.</span></a></li>
      <li><a href="read.html?p=06-case-studies/ventures/README.md"><span class="lang">Published sources</span><span class="t">Company paths</span><span class="d">Growth, funding and regulatory decisions in Saudi, regional and global companies building agents.</span></a></li>
      <li><a href="read.html?p=opportunities/README.md#in-english"><span class="lang">Empty so far</span><span class="t">Agentic AI Opportunity Exchange</span><span class="d">A registry of real problems from Saudi businesses, one format, three confidentiality tiers. No opportunity has been recorded yet.</span></a></li>
      <li><a href="read.html?p=challenge/README.md"><span class="lang">Not open</span><span class="t">Agentic AI Venture Challenge</span><span class="d">A cohort that turns problems from the exchange into working agents and then a paying customer. No call published; no participants or host businesses yet.</span></a></li>
    </ul>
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

  <section aria-labelledby="h-c1">
    <h2 id="h-c1">Course 1 decks: Finding your agentic opportunity</h2>
    <p>Seven decks, in Arabic. Inside a deck: left arrow or space to advance, <kbd>N</kbd> for speaker notes, <kbd>F</kbd> for full screen, <kbd>P</kbd> to print.</p>
    <ul class="grid">
{C1}
    </ul>
  </section>

  <section aria-labelledby="h-c2">
    <h2 id="h-c2">Course 2 decks: Building AI agents</h2>
    <p>Eight decks, in Arabic. Invented examples and figures are marked on each slide.</p>
    <ul class="grid">
{C2}
    </ul>
  </section>

  <section aria-labelledby="h-c3">
    <h2 id="h-c3">Course 3 decks: Launch and business model</h2>
    <p>Seven decks, in Arabic. Invented examples and figures are marked on their slides.</p>
    <ul class="grid">
{C3}
    </ul>
  </section>

  <section aria-labelledby="h-c4">
    <h2 id="h-c4">Course 4 decks: Scale and govern</h2>
    <p>Six decks, in Arabic. Invented examples and figures are marked on their slides.</p>
    <ul class="grid">
{C4}
    </ul>
  </section>

  <section aria-labelledby="h-cg">
    <h2 id="h-cg">Companion deck: Founder planning guide</h2>
    <p>One deck for all four courses: what to plan and what to test. It is not a course module.</p>
    <ul class="grid">
{CG}
    </ul>
  </section>

  <section class="start" aria-labelledby="h-co">
    <h2 id="h-co">Three repositories, one job each</h2>
    <p>Each works on its own, and this reference is complete without the other two. We link; we do not copy.</p>
    <ul class="grid">
      <li><a href="read.html?p=ecosystem/README.md#in-english"><span class="t">The Academy</span><span class="d">This reference: knowledge, the Saudi framework, tools, labs, cases, methods and courses.</span></a></li>
      <li><a href="https://github.com/malenezi/riyada"><span class="t">Riyada</span><span class="d">Skills, context files and templates for a founder who builds and runs a company with agents. Optional.</span></a></li>
      <li><a href="https://github.com/malenezi/bayan"><span class="t">Bayan</span><span class="d">Skills and linters for correct Arabic interfaces, presentations and text. Optional.</span></a></li>
    </ul>
  </section>
</main>
<footer>
  <div class="wrap">Content under CC BY 4.0; code under Apache-2.0. The slide engine is from Bayan, under MIT. An independent personal initiative. The courses have not been piloted with a cohort, and the regulatory content has not been reviewed by a lawyer, a tax adviser or a security specialist.</div>
</footer>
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
