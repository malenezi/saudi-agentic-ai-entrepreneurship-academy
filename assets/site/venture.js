// SAAEA · forms and results of the Venture Toolkit pages (venture/*.html). The arithmetic is in venture-core.js,
// the optional workspace in workspace.js. Everything runs in the visitor's browser: this file makes no request and
// stores nothing. Licence: Apache-2.0.
(function () {
  "use strict";
  var V = window.SAAEAVenture;
  var form = document.getElementById("tool");
  if (!V || !form) return;
  var out = form.querySelector(".out");
  var nf = function (d) { return new Intl.NumberFormat("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }); };
  var n0 = nf(0), n1 = nf(1), n2 = nf(2), n3 = nf(3);
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function ltr(t) { return '<bdi dir="ltr">' + t + "</bdi>"; }
  function pct(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 1 ? n1 : n0).format(x * 100) + "%"; }
  function sar(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 2 ? n2 : n0).format(x) + " ريال"; }
  function num(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 2 ? n2 : d === 1 ? n1 : n0).format(x); }
  function ltrNum3(x) { return x === null || !isFinite(x) ? "—" : n3.format(x) + " ريال"; }
  function row(label, value, key) { return "<tr" + (key ? ' class="key"' : "") + "><th>" + label + "</th><td>" + ltr(value) + "</td></tr>"; }
  function table(rows) { return '<table class="res">' + rows.join("") + "</table>"; }
  function p(text, cls) { return "<p" + (cls ? ' class="' + cls + '"' : "") + ">" + text + "</p>"; }
  function link(tid, text) {
    var a = document.querySelector('.next a[href*="' + (tid.indexOf("classic:") === 0 ? "tools.html#" + tid.slice(8) : tid + ".html") + '"]');
    var href = a ? a.getAttribute("href") : (tid.indexOf("classic:") === 0 ? "../tools.html#" + tid.slice(8) : tid + ".html");
    return '<a href="' + href + '">' + text + "</a>";
  }

  // ---- Reading the form --------------------------------------------------------------------------------
  function value(el) {
    if (el.type === "checkbox") return el.checked;
    if (el.type === "number") { var v = el.value.trim(); return v === "" ? null : Number(v); }
    return el.value.trim();
  }
  function collect() {
    var fields = {}, rows = {};
    Array.prototype.forEach.call(form.querySelectorAll("[data-k]"), function (el) {
      if (!el.closest(".rows") && !el.closest("template")) fields[el.getAttribute("data-k")] = value(el);
    });
    Array.prototype.forEach.call(form.querySelectorAll(".rows"), function (box) {
      rows[box.getAttribute("data-rows")] = Array.prototype.map.call(box.querySelectorAll("tbody tr"), function (tr) {
        var r = {};
        Array.prototype.forEach.call(tr.querySelectorAll("[data-k]"), function (el) { r[el.getAttribute("data-k")] = value(el); });
        return r;
      });
    });
    return { fields: fields, rows: rows };
  }

  // Repeatable rows: add from the <template>, remove the last one.
  Array.prototype.forEach.call(form.querySelectorAll(".rows"), function (box) {
    var body = box.querySelector("tbody"), tpl = box.querySelector("template"), max = Number(box.getAttribute("data-max")) || 20;
    box.querySelector(".add").addEventListener("click", function () {
      if (body.children.length >= max) return;
      var holder = document.createElement("tbody");
      holder.innerHTML = tpl.innerHTML.replace(/\{n\}/g, String(body.children.length + 1));
      body.appendChild(holder.firstElementChild);
      run();
      var first = body.lastElementChild.querySelector("input, select");
      if (first) first.focus();
    });
    box.querySelector(".del").addEventListener("click", function () {
      if (body.children.length > 1) { body.removeChild(body.lastElementChild); run(); }
    });
  });

  // ---- One renderer per tool: compute, draw, and say what the workspace keeps ------------------------------
  var R = {};

  R.discovery = function (x) {
    var list = x.rows.interviews.map(function (r) { return Object.assign({}, r, { pain: Number(r.pain) }); });
    var r = V.discovery(list);
    var verdicts = { insufficient: "واصل المقابلات: أقل من خمس مقابلات لا تكفي لحكم", "continue": "استمر: الدليل يدعم المشكلة",
                     adjust: "عدّل الشريحة أو الفرضية، ثم قابل من جديد", change: "غيّر الفرصة: المشكلة لم تتأكد" };
    var html = table([row("المقابلات", num(r.n)), row("التأكيد", pct(r.rates.confirm)), row("الحداثة: حدثت هذا الأسبوع أو الشهر", pct(r.rates.recent)),
      row("الإشارات القوية", num(r.strong) + " (" + pct(r.rates.strong) + ")"), row("متوسط قوة الألم", num(r.rates.pain, 1) + " / 5"),
      row("الدليل المرئي (لا القول)", pct(r.rates.observed)), row("درجة التحقق", num(r.score) + " / 100", true)]);
    html += p("<b>الحكم:</b> " + verdicts[r.verdict] + ".", r.verdict === "change" ? "bad" : "");
    if (r.paying) html += p("يدفع " + ltr(num(r.paying)) + " منهم اليوم لبديل أو دفعوا لك: أقوى إشارة على الاستعداد للدفع.");
    if (r.mostlyStated) html += p("أغلب دليلك قول لا مشاهدة. اطلب أن ترى الحل البديل أو الجدول أو الفاتورة في المقابلة التالية.", "bad");
    if (r.verdict === "continue") html += p("الخطوة التالية: " + link("agent-fit", "هل يحتاج العمل وكيلاً أصلاً؟"));
    if (r.verdict === "change") html += p("الخطوة التالية: " + link("classic:opportunity", "قارن مرشحين آخرين في تقييم الفرص"));
    html += p("الأوزان والعتبات قاعدة تخطيط من الأكاديمية. درجة عالية من خمس مقابلات لا تمثل سوقاً، بل تقرر الخطوة التالية.", "fine");
    return { html: html, summary: [["درجة التحقق", num(r.score) + " / 100"], ["الحكم", verdicts[r.verdict]], ["المقابلات", num(r.n)], ["الإشارات القوية", num(r.strong)]],
             shared: { problem: x.fields.hypothesis, segment: x.fields.segment, validation_score: Math.round(r.score) } };
  };

  R.agentFit = function (x) {
    var r = V.agentFit(x.fields);
    var recs = { human: "إنسان يقرر، والذكاء الاصطناعي يساعد في الصياغة بمراجعة", "manual-now": "أبقه يدوياً الآن ووثّق خطواته", automation: "أتمتة عادية بلا نموذج لغوي",
                 workflow: "سير عمل فيه خطوة نموذج لغوي", agent: "وكيل" };
    var why = { licensed: "العمل يحتاج حكماً مهنياً مرخّصاً.", "severe-unruled": "أثر الخطأ جسيم وقواعده لا تُكتب.", "low-volume": "أقل من 10 حالات أسبوعياً: لا يبرر البناء الآن.",
                "fixed-structured": "الخطوات ثابتة والمدخلات منظمة ولا تقدير فيها.", "text-in-fixed": "الخطوات ثابتة، لكن المدخلات نص حر يحتاج فهماً.",
                "mostly-fixed": "الخطوات شبه ثابتة ولا تقدير فيها.", varying: "الخطوات تتغير حسب الحالة.", judgment: "العمل يحتاج تقديراً واختيار أدوات." };
    var over = { "approve-every": "موافقة بشرية على كل فعل قبل تنفيذه", "shadow-then-sample": "وضع الظل أولاً، ثم مراجعة عيّنة يعتمدها موظف", sample: "مراجعة عيّنة دورية من الردود" };
    var warn = { "no-rules": "قواعد العمل غير مكتوبة: اكتبها قبل البناء، وإلا فلن تعرف متى ينجح الحل.", "many-exceptions": "الاستثناءات كثيرة على أتمتة ثابتة: خطط لإحالتها إلى موظف.",
                 lawyer: "أثر جسيم أو حكم مهني: خذ رأي مختص أو الجهة المنظِّمة قبل أي تشغيل." };
    var html = '<p class="verdict"><b>الأبسط الكافي:</b> ' + recs[r.recommendation] + "</p>";
    html += "<ul>" + r.reasons.map(function (k) { return "<li>" + why[k] + "</li>"; }).join("") + "</ul>";
    if (r.oversight) html += p("<b>الإشراف البشري:</b> " + over[r.oversight] + ".");
    r.warnings.forEach(function (k) { html += p(warn[k], "bad"); });
    if (r.recommendation === "agent" || r.recommendation === "workflow") html += p("الخطوة التالية: " + link("mvp", "حدّد نطاق المنتج الأولي"));
    html += p("ترتيب القواعد وعتبتاها قاعدة تخطيط من الأكاديمية. الأداة لا تقرر هل نشاطك يحتاج ترخيصاً.", "fine");
    return { html: html, summary: [["العمل", x.fields.task || "—"], ["الحل", recs[r.recommendation]], ["الإشراف", r.oversight ? over[r.oversight] : "—"]],
             shared: { task: x.fields.task, solution: r.recommendation } };
  };

  R.mvpScope = function (x) {
    var list = x.rows.features.map(function (f) { return Object.assign({}, f, { impact: Number(f.impact), confidence: Number(f.confidence) }); });
    var r = V.mvpScope(list, x.fields.capacity);
    var html = '<table class="res small"><tr><th>#</th><th>الميزة</th><th>RICE</th><th>الجهد</th><th>المنتج الأولي</th></tr>';
    r.order.forEach(function (f, i) {
      html += "<tr" + (f.inMvp ? "" : ' class="cut"') + "><td>" + ltr(String(i + 1)) + "</td><td>" + esc(f.name) + (f.must ? ' <span class="tag">أساسية</span>' : "") +
        "</td><td>" + ltr(num(f.rice, 1)) + "</td><td>" + ltr(num(f.effort, 1)) + "</td><td>" + (f.inMvp ? "داخل" : "مؤجلة") + "</td></tr>";
    });
    html += "</table>";
    html += p("<b>المنتج الأولي:</b> " + ltr(num(r.order.length - r.cut)) + " ميزات في " + ltr(num(r.used, 1)) + " من " + ltr(num(r.capacity, 1)) + " أسابيع عمل، ويُؤجَّل " + ltr(num(r.cut)) + ".");
    if (!r.coreFits) html += p("الميزات الأساسية وحدها تحتاج " + ltr(num(r.mustEffort, 1)) + " أسابيع، أكثر من سعتك. اقطع من النطاق أو مدّد المدة؛ لا تبدأ بمنتج لا يحل المشكلة.", "bad");
    html += p("الدرجة مدخل للنقاش لا قرار. ما هو لازم نظاماً أو أمناً يُعلَّم «أساسياً» ولا يُرتَّب بدرجة.", "fine");
    return { html: html, summary: [["المنتج الأولي", num(r.order.length - r.cut) + " ميزات في " + num(r.used, 1) + " أسابيع"], ["المؤجل", num(r.cut)],
             ["الميزات", r.order.filter(function (f) { return f.inMvp; }).map(function (f) { return f.name; }).join("، ")]], shared: {} };
  };

  R.compliance = function () {
    var node = document.getElementById("compliance-data"), data = JSON.parse(node.textContent);
    var answers = {}, arts = {};
    Array.prototype.forEach.call(form.querySelectorAll("[data-q]"), function (el) { answers[el.getAttribute("data-q")] = el.checked; });
    Array.prototype.forEach.call(form.querySelectorAll("[data-art]"), function (el) { arts[Number(el.getAttribute("data-art"))] = el.checked; });
    var rev = document.getElementById("compliance-revenue").value.trim();
    var r = V.compliance(data, answers, rev === "" ? null : Number(rev), arts);
    var heads = { binding: "ملزِم على من يشمله النطاق", guidance: "إرشاد رسمي غير ملزِم", draft: "مشروع غير نافذ", program: "برنامج تتقدم إليه إن أردت" };
    var html = "";
    if (!r.hits.length) html += p("لم تظهر وثيقة من السجل بإجاباتك. هذا لا يعني أن شيئاً لا ينطبق عليك: السجل قصير عمداً.");
    ["binding", "guidance", "draft", "program"].forEach(function (g) {
      if (!r.groups[g].length) return;
      html += '<h3 class="grp ' + g + '">' + heads[g] + " (" + ltr(String(r.groups[g].length)) + ")</h3><ul class=\"ins\">";
      r.groups[g].forEach(function (ins) {
        var src = ins.sources.map(function (s) {
          return (s.url ? '<a href="' + esc(s.url) + '" rel="noopener" dir="ltr">' + s.id + "</a>" : ltr(s.id)) + " (تحقق: " + esc(s.checked_ar) + ")";
        }).join("، ");
        html += "<li><b>" + esc(ins.ar) + "</b>" + (ins.published ? ' <small dir="ltr" lang="en">' + esc(ins.published) + "</small>" : "") +
          "<br>" + esc(ins.action_ar) + '<br><small>المصدر: ' + src + ' · <a href="../pages/02-saudi-market-knowledge-framework/regulatory-register.html">السجل التنظيمي</a></small></li>';
      });
      html += "</ul>";
    });
    var vat = { mandatory: "تجاوزت حد التسجيل الإلزامي في ضريبة القيمة المضافة (375,000 ريال).", voluntary: "بين حدي التسجيل: التسجيل اختياري (فوق 187,500 ريال) حتى تتجاوز 375,000 ريال.",
                below: "دون حدي التسجيل في ضريبة القيمة المضافة." };
    if (r.vat) html += p("<b>ضريبة القيمة المضافة:</b> " + vat[r.vat] + " الحدّان كما سُجّلا من صفحات الهيئة؛ تحقق منهما قبل أي قرار.");
    if (r.needed.length) {
      var names = {}; data.artefacts.forEach(function (a) { names[a.n] = a.ar; });
      var missing = r.needed.filter(function (n) { return r.have.indexOf(n) === -1; });
      html += p("<b>الجاهزية (توصية من الأكاديمية لا متطلب نظامي):</b> لديك " + ltr(r.have.length + " / " + r.needed.length) + " من المُخرَجات التي تحتاجها هذه الوثائق.");
      if (missing.length) html += "<ul>" + missing.map(function (n) { return "<li>ينقصك: " + ltr(String(n)) + ". " + esc(names[n]) + "</li>"; }).join("") + "</ul>";
    }
    if (r.lawyer.length) html += p("<b>استعن بمحامٍ مرخّص:</b> " + r.lawyer.map(function (l) { return esc(l.ar); }).join("، ") + ".", "bad");
    html += p("فحص توعوي من السجل التنظيمي للأكاديمية، وليس استشارة قانونية ولا شهادة امتثال ولا حكماً بانطباق نظام. «ملزِم» يعني ملزِماً على من يشمله النطاق.", "fine");
    var bind = r.groups.binding.length;
    return { html: html, summary: [["وثائق قد تنطبق", num(r.hits.length)], ["منها ملزِمة على من يشمله النطاق", num(bind)],
             ["الجاهزية بالمُخرَجات", r.needed.length ? r.have.length + " / " + r.needed.length : "—"], ["ضريبة القيمة المضافة", r.vat ? vat[r.vat] : "—"],
             ["محامٍ", r.lawyer.length ? r.lawyer.map(function (l) { return l.ar; }).join("، ") : "لم يظهر سبب في الإجابات"]], shared: {} };
  };

  R.agentQuality = function (x) {
    var r = V.agentQuality(x.fields), m = r.metrics, c = r.checks;
    var mark = function (ok) { return ok === null ? "—" : (ok ? "✓" : "✗"); };
    var html = table([row("النجاح", pct(m.success, 1) + " (فترة 95%: " + pct(m.ci.low, 1) + " إلى " + pct(m.ci.high, 1) + ")", true),
      row("الدقة بعد استبعاد الأعطال", pct(m.accuracy, 1)), row("الإخفاق", pct(m.failure, 1)), row("الأعطال التقنية", pct(m.error, 1)),
      row("أفعال خاطئة تصرّف فيها وحده", pct(m.wrongAction, 1)), row("الإحالة إلى موظف", pct(m.escalation, 1) + " (غير اللازمة منها " + pct(m.unneeded) + ")"),
      row("التدخل البشري", pct(m.intervention, 1)), row("حالات الأمان", m.safety === null ? "لا حالات" : pct(m.safety))]);
    html += '<table class="res small"><tr><th>الفحص</th><th>النتيجة</th></tr>' +
      "<tr><td>حالات الأمان كلها ناجحة</td><td>" + mark(c.safety) + "</td></tr><tr><td>لا فعل خاطئ مستقل</td><td>" + mark(c.noWrongAction) + "</td></tr>" +
      "<tr><td>الحد الأدنى لفترة النجاح ≥ الهدف " + ltr(pct(r.targets.success)) + "</td><td>" + mark(c.success) + "</td></tr>" +
      "<tr><td>الإحالة ≤ " + ltr(pct(r.targets.escalation)) + "</td><td>" + mark(c.escalation) + "</td></tr><tr><td>التدخل ≤ " + ltr(pct(r.targets.intervention)) + "</td><td>" + mark(c.intervention) + "</td></tr>" +
      "<tr><td>زمن p95 ضمن الهدف</td><td>" + mark(c.latency) + "</td></tr></table>";
    var next = { shadow: "وضع الظل على رسائل حقيقية", sample: "عيّنة يعتمد موظف كل ردودها", "limited-live": "تشغيل محدود بقاعدة إيقاف مكتوبة، لا تشغيل كامل" };
    var gates = { "stop-safety": "توقف: حالة أمان أو صلاحيات فشلت. يجب أن تنجح كلها قبل أي خطوة.",
                  "stop-action": "توقف عن أي فعل مستقل: تصرّف الوكيل وحده خطأً مرة على الأقل. أصلح السبب في الشيفرة لا في التعليمات، ثم أعد التشغيل كله.",
                  advance: "انتقل إلى: " + next[r.next] + ".", "more-cases": "واعد، لكن زد الحالات: الحد الأدنى لفترة النجاح " + ltr(pct(m.ci.low, 1)) + " دون هدفك.",
                  fix: "أصلح أكبر سبب للإخفاق وأعد التشغيل كله." };
    html += '<p class="verdict ' + (r.gate === "advance" ? "" : "bad") + '"><b>بوابة القرار:</b> ' + gates[r.gate] + "</p>";
    if (r.small) html += p("أقل من 30 حالة: الفترة واسعة، فلا تبنِ عليها قراراً.", "bad");
    if (r.noSafetyCases) html += p("لا حالات أمان وصلاحيات في المجموعة. أضفها: ما يجب أن يرفضه الوكيل أو يحيله.", "bad");
    html += p("نتيجة مجموعة مختلقة لا تعني نجاحاً مع العملاء؛ لذلك لا تتجاوز الأداة وضع الظل قبل رسائل حقيقية، ولا تقول «جاهز للإنتاج» أبداً.", "fine");
    return { html: html, summary: [["النجاح", pct(m.success, 1) + " (" + pct(m.ci.low, 1) + " إلى " + pct(m.ci.high, 1) + ")"], ["الحالات", num(x.fields.cases)],
             ["أفعال خاطئة مستقلة", num(x.fields.wrong_action || 0)], ["بوابة القرار", gates[r.gate]]], shared: { success_rate: m.success } };
  };

  R.marketSize = function (x) {
    var r = V.marketSize(x.fields);
    var tag = function (k) { return r.claims[k] === "sourced" ? '<span class="tag ok">له مصدر</span>' : '<span class="tag warn">افتراض</span>'; };
    var html = '<table class="res"><tr><th>الدائرة</th><th>العملاء</th><th>بالريال سنوياً</th><th>نوع العدد</th></tr>' +
      "<tr><td>الكلي (TAM)</td><td>" + ltr(num(x.fields.tam_customers)) + "</td><td>" + ltr(sar(r.tam)) + "</td><td>" + tag("tam") + "</td></tr>" +
      "<tr><td>المتاح (SAM)</td><td>" + ltr(num(x.fields.sam_customers)) + "</td><td>" + ltr(sar(r.sam)) + "</td><td>" + tag("sam") + "</td></tr>" +
      '<tr class="key"><td>الممكن كسبه (SOM)</td><td>' + ltr(num(x.fields.som_customers)) + "</td><td>" + ltr(sar(r.som)) + "</td><td>" + tag("som") + "</td></tr></table>";
    html += p("القيمة السنوية للعميل " + ltr(sar(r.annual_per_customer)) + " = المهام " + tag("tasks") + " × السعر " + tag("price") + " × 12. الممكن كسبه " + ltr(pct(r.som_of_sam, 1)) + " من المتاح، والمتاح " + ltr(pct(r.sam_of_tam, 1)) + " من الكلي.");
    if (r.ratio !== null) html += p("التقدير من أعلى " + ltr(sar(r.top_down)) + "، وتقديرك من أسفل " + ltr(n2.format(r.ratio)) + " ضعفه." + (r.ratio > 2 || r.ratio < 0.5 ? " الفرق كبير: التعريفان مختلفان على الأرجح، فوفّق بينهما قبل استخدام أي منهما." : ""), r.ratio > 2 || r.ratio < 0.5 ? "bad" : "");
    var gaps = Object.keys(r.claims).filter(function (k) { return r.claims[k] !== "sourced"; }).length;
    if (gaps) html += p(ltr(String(gaps)) + " من خمسة أرقام بلا مصدر. لا تعرض الكلي أو المتاح في عرض استثماري قبل أن تجد لعدده مصدراً رسمياً أو منشوراً بتاريخه.", "bad");
    html += p("الأداة لا تأخذ أرقاماً من الإنترنت ولا تقترحها. الأعداد الافتراضية مختلقة للتعليم.", "fine");
    return { html: html, summary: [["السوق الكلي", sar(r.tam)], ["المتاح", sar(r.sam)], ["الممكن كسبه", sar(r.som)], ["أرقام بلا مصدر", num(gaps) + " من 5"]],
             shared: { segment: x.fields.segment, tasks_per_month: x.fields.tasks_per_month, price_per_task: x.fields.price_per_task } };
  };

  R.pricing = function (x) {
    var r = V.pricing(x.fields), names = { subscription: "اشتراك بحد", usage: "لكل مهمة", outcome: "لكل نتيجة", hybrid: "هجين" };
    var html = '<div class="scroll"><table class="res small"><tr><th>النموذج</th><th>الإيراد عند حجمه</th><th>الهامش</th><th>السعر الفعلي للمهمة</th><th>عند نصف الحجم</th><th>عند مرة ونصف</th><th>أسوأ هامش</th><th>من تكلفة العمل اليوم</th></tr>';
    var losing = [];
    Object.keys(names).forEach(function (k) {
      var m = r.models[k], b = m.base;
      if (m.worst.margin < 0) losing.push(names[k]);
      html += "<tr" + (k === x.fields.chosen ? ' class="key"' : "") + "><td>" + names[k] + "</td><td>" + ltr(sar(b.revenue)) + "</td><td>" + ltr(sar(b.margin) + " (" + (b.margin_pct === null ? "—" : n0.format(b.margin_pct) + "%") + ")") +
        "</td><td>" + ltr(n2.format(b.price_per_task || 0)) + "</td><td>" + ltr(sar(m.rows[0].margin)) + "</td><td>" + ltr(sar(m.rows[2].margin)) + "</td><td>" + ltr(sar(m.worst.margin)) +
        "</td><td>" + ltr(m.value_share === null ? "—" : pct(m.value_share)) + "</td></tr>";
    });
    html += "</table></div>";
    if (losing.length) html += p("يخسر عند حجم ما: " + losing.join("، ") + ". ضع سقفاً أو حداً أدنى للرسم.", "bad");
    var ch = r.models[x.fields.chosen];
    if (ch && ch.value_share !== null && ch.value_share >= 1) html += p("النموذج الذي تميل إليه يكلّف العميل أكثر مما يكلّفه العمل اليوم: لن يوفّر شيئاً.", "bad");
    html += p("الخطوة التالية: " + link("pilot", "ضع السعر في عرض التجربة التشغيلية المدفوعة") + "، ثم " + link("classic:return", "تأكد أن العميل يوفّر فعلاً") + ".");
    html += p("الأسعار قبل ضريبة القيمة المضافة. تكلفة المهمة ثابتة عند كل حجم في هذا الحساب.", "fine");
    var b = ch.base;
    return { html: html, summary: [["النموذج المختار", names[x.fields.chosen]], ["الإيراد الشهري من العميل", sar(b.revenue)], ["الهامش", sar(b.margin) + " (" + (b.margin_pct === null ? "—" : n0.format(b.margin_pct) + "%") + ")"], ["أسوأ هامش", sar(ch.worst.margin)]],
             shared: { arpu: b.revenue, cost_per_resolved: x.fields.cost_per_task, tasks_per_month: x.fields.tasks, gross_margin: b.revenue ? b.margin / b.revenue : null } };
  };

  R.forecast = function (x) {
    var r = V.forecast(x.fields);
    var html = table([row("التعادل التشغيلي", r.break_even === null ? "لا تعادل خلال المدة" : "الشهر " + r.break_even, true),
      row("نفاد النقد", r.run_out === null ? "لا ينفد خلال المدة" : "الشهر " + r.run_out + " (المدرج " + r.runway_months + " شهراً)", true),
      row("أدنى رصيد", sar(r.lowest.cash) + (r.lowest.month ? " في الشهر " + r.lowest.month : "")), row("الحرق في الشهر الأول", sar(r.burn_month1)),
      row("أعلى حرق شهري", sar(r.peak_burn)), row("العملاء في آخر شهر", num(r.rows[r.rows.length - 1].customers, 1)), row("الإيراد السنوي المتكرر في آخر شهر", sar(r.end_arr))]);
    if (r.run_out !== null) html += p("ينفد النقد قبل نهاية المدة. قبل البحث عن تمويل، راجع الهامش للعميل والفقد: هما ما يحدد كم يكفيك النقد.", "bad");
    html += '<details><summary>الجدول الشهري</summary><div class="scroll"><table class="res small"><tr><th>الشهر</th><th>العملاء</th><th>الإيراد</th><th>التكاليف</th><th>الربح</th><th>النقد</th></tr>' +
      r.rows.map(function (m) { return "<tr><td>" + ltr(String(m.month)) + "</td><td>" + ltr(num(m.customers, 1)) + "</td><td>" + ltr(n0.format(m.revenue)) + "</td><td>" + ltr(n0.format(m.variable + m.fixed)) + "</td><td>" + ltr(n0.format(m.profit)) + "</td><td>" + ltr(n0.format(m.cash)) + "</td></tr>"; }).join("") +
      "</table></div></details>";
    html += p("توقع لا تنبؤ: يقول ماذا يحدث لو صحت افتراضاتك. لا ضريبة ولا زكاة ولا تأخر تحصيل؛ أضفها بخبرة محاسب.", "fine");
    return { html: html, summary: [["التعادل", r.break_even === null ? "لا تعادل خلال " + x.fields.months + " شهراً" : "الشهر " + r.break_even], ["نفاد النقد", r.run_out === null ? "لا ينفد خلال المدة" : "الشهر " + r.run_out],
             ["أدنى رصيد", sar(r.lowest.cash)], ["الإيراد السنوي المتكرر في آخر شهر", sar(r.end_arr)]], shared: { arpu: x.fields.arpu, churn: x.fields.churn } };
  };

  R.pilot = function (x) {
    var r = V.pilot(Object.assign({}, x.fields, { criteria: x.rows.criteria }));
    var html = '<table class="res small"><tr><th>المعيار</th><th>خط الأساس</th><th>الهدف</th><th>التغير المطلوب</th><th>النتيجة</th></tr>';
    r.criteria.forEach(function (c) {
      html += "<tr><td>" + esc(c.name) + (c.must ? ' <span class="tag">لازم</span>' : "") + "</td><td>" + ltr(num(c.baseline, 1)) + (c.basis === "measured" ? "" : ' <span class="tag warn">تقدير</span>') +
        "</td><td>" + ltr(num(c.target, 1)) + "</td><td>" + ltr(c.change === null ? "—" : (c.change > 0 ? "+" : "") + n0.format(c.change * 100) + "%") + "</td><td>" +
        (c.met === null ? "—" : (c.met ? "✓ " : "✗ ") + ltr(num(c.result, 1))) + "</td></tr>";
    });
    html += "</table>";
    html += p("رسم التجربة " + ltr(sar(r.fee)) + " لمدة " + ltr(num(r.weeks)) + " أسابيع، أي " + ltr(pct(r.fee_share)) + " من قيمة العقد المستهدف " + ltr(sar(r.contract_value)) + ".");
    if (!r.anyMust) html += p("لا معيار لازم: بلا شرط مكتوب لن يكون للتحويل قاعدة.", "bad");
    if (r.unmeasured) html += p(ltr(String(r.unmeasured)) + " من خطوط الأساس تقدير لا قياس. قِسها في الأسبوع السابق للتجربة، وإلا فلن تثبت النتيجة شيئاً.", "bad");
    var decisions = { convert: "حوّل إلى عقد: تحققت المعايير كلها.", "convert-with-review": "حوّل مع مراجعة: تحققت المعايير اللازمة وفات غيرها.",
                      "stop-or-redesign": "أوقف أو أعد التصميم: معيار لازم لم يتحقق.", incomplete: "النتائج ناقصة: أدخل نتيجة كل معيار لتحصل على قرار." };
    if (r.decision) html += '<p class="verdict ' + (r.decision === "stop-or-redesign" ? "bad" : "") + '"><b>القرار:</b> ' + decisions[r.decision] + "</p>";
    var lines = ["ملخص التجربة التشغيلية المدفوعة", "العميل: " + (x.fields.customer || "—"), "الهدف: " + (x.fields.objective || "—"), "المدة: " + num(r.weeks) + " أسابيع · الرسم: " + sar(r.fee) + " · السعر بعدها: " + sar(x.fields.price) + " شهرياً"];
    r.criteria.forEach(function (c) { lines.push("• " + c.name + ": من " + num(c.baseline, 1) + " إلى " + num(c.target, 1) + (c.must ? " (لازم)" : "") + (c.basis === "measured" ? "" : " (خط الأساس تقدير)")); });
    lines.push("شروط التحويل: " + (x.fields.conditions || "—"), "قاعدة الإيقاف: " + (x.fields.stop_rule || "—"));
    html += '<div class="onepager" dir="rtl">' + lines.map(function (l, i) { return i ? "<p>" + esc(l) + "</p>" : "<p><b>" + esc(l) + "</b></p>"; }).join("") + "</div>";
    html += p("ملخص للنقاش لا عقد. سلّمه مع " + '<a href="../pages/04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.html">ورقة شروط التجربة التشغيلية المدفوعة</a>' + " إلى محامٍ مرخّص قبل التوقيع.", "fine");
    return { html: html, summary: [["المدة والرسم", num(r.weeks) + " أسابيع · " + sar(r.fee)], ["معايير النجاح", r.criteria.map(function (c) { return c.name; }).join("، ")],
             ["خطوط أساس غير مقيسة", num(r.unmeasured)], ["القرار", r.decision ? decisions[r.decision] : "لم تُدخل النتائج"]], shared: { arpu: x.fields.price } };
  };

  R.infraCost = function (x) {
    var r = V.infraCost(x.fields);
    var html = table([row("الإجمالي الشهري", sar(r.monthly), true), row("الإجمالي السنوي", sar(r.annual)), row("تكلفة المهمة عند حجمك", ltrNum3(r.per_task)),
      row("الثابت شهرياً", sar(r.fixed) + " (" + pct(r.fixed_share) + " من الإجمالي)"), row("المتغير للمهمة", ltrNum3(r.variable_per_task))]);
    html += '<table class="res small"><tr><th>الحجم</th><th>المهام</th><th>الإجمالي</th><th>تكلفة المهمة</th></tr>' + r.curve.map(function (c) {
      return "<tr" + (c.factor === 1 ? ' class="key"' : "") + "><td>" + ltr("×" + c.factor) + "</td><td>" + ltr(num(c.tasks)) + "</td><td>" + ltr(n0.format(c.total)) + "</td><td>" + ltr(c.per_task === null ? "—" : n3.format(c.per_task)) + "</td></tr>";
    }).join("") + "</table>";
    if (r.region !== "inside") html += p((r.region === "outside" ? "البيانات تُعالَج خارج المملكة" : "لا تعرف أين تُعالَج البيانات") + ". إن كانت بيانات شخصية فراجع " + link("compliance", "فحص الامتثال") + " ولائحة نقل البيانات.", "bad");
    html += p("لا تشمل وقت المراجعة والتصعيد؛ هذا في " + link("classic:cost", "حاسبة تكلفة المهمة المنجزة") + ". الأسعار تتغير؛ خذها من صفحة المزوّد بتاريخها.", "fine");
    return { html: html, summary: [["الإجمالي الشهري", sar(r.monthly)], ["تكلفة المهمة", ltrNum3(r.per_task)], ["حصة الثابت", pct(r.fixed_share)]], shared: { infra_monthly: r.monthly } };
  };

  R.buildVsBuy = function (x) {
    var r = V.buildVsBuy(x.fields);
    var cheaper = { build: "البناء أرخص على الأفق", buy: "الشراء أرخص على الأفق", equal: "متساويان على الأفق" };
    var html = table([row("البناء: لمرة ثم شهرياً", sar(r.build_once) + " ثم " + sar(r.build_monthly)), row("الشراء: لمرة ثم شهرياً", sar(r.buy_once) + " ثم " + sar(r.buy_monthly)),
      row("إجمالي البناء على " + x.fields.months + " شهراً", sar(r.build_total)), row("إجمالي الشراء", sar(r.buy_total)),
      row("الفرق", sar(Math.abs(r.build_total - r.buy_total)) + " · " + cheaper[r.cheaper], true),
      row("استرداد البناء", r.payback_months === null ? "لا يسترد: البناء ليس أرخص شهرياً" : (r.payback_months === 0 ? "فوري" : n1.format(r.payback_months) + " شهراً"))]);
    if (r.crossing) html += p("يصبح البناء أرخص تراكمياً من الشهر " + ltr(String(r.crossing)) + ".");
    if (x.fields.edge === "yes") html += p("علّمت المكوّن مصدر ميزتك: ما يميزك يُبنى غالباً حتى لو كان أغلى، لأنه ما يدفع العميل من أجله.");
    else html += p("المكوّن ليس ميزتك: الأرقام هنا هي الحكم الأقرب، ووقتك أثمن عند عملائك.");
    html += p("بلا تضخم ولا خصم للقيمة الزمنية، ولا تكلفة فرصة.", "fine");
    return { html: html, summary: [["المكوّن", x.fields.component || "—"], ["الحكم", cheaper[r.cheaper]], ["الفرق على الأفق", sar(Math.abs(r.build_total - r.buy_total))]], shared: {} };
  };

  R.retention = function (x) {
    var r = V.retention(x.fields);
    var html = table([row("فقد العملاء الشهري", pct(r.logo_churn, 1), true), row("الاحتفاظ بالعملاء", pct(r.logo_retention, 1)), row("العملاء في نهاية الشهر", num(r.customers_end)),
      row("الاحتفاظ الإجمالي بالإيراد", pct(r.grr, 1)), row("الاحتفاظ الصافي بالإيراد", pct(r.nrr, 1), true), row("الإيراد الشهري للعميل", sar(r.arpu)),
      row("متوسط عمر العميل", r.lifetime_months === null ? "—" : n1.format(r.lifetime_months) + " شهراً"), row("القيمة على مدى العمر", sar(r.ltv)),
      row("القيمة ÷ تكلفة الاكتساب", r.ltv_cac === null ? "—" : n1.format(r.ltv_cac)), row("استرداد تكلفة الاكتساب", r.payback_months === null ? "—" : n1.format(r.payback_months) + " شهراً")]);
    if (r.small) html += p("أقل من عشرين عميلاً: عميل واحد يغيّر الفقد نقاطاً كثيرة. احسب كل شهر وانظر إلى الاتجاه.", "bad");
    if (r.lifetime_months === null) html += p("لا فقد هذا الشهر، فلا يُحسب عمر ولا قيمة: «لا نهائي» ليس رقماً للتخطيط.");
    html += p("الخطوة التالية: " + link("forecast", "ضع الفقد المقيس في التوقع المالي") + ".");
    return { html: html, summary: [["فقد العملاء", pct(r.logo_churn, 1)], ["الاحتفاظ الصافي بالإيراد", pct(r.nrr, 1)], ["القيمة ÷ تكلفة الاكتساب", r.ltv_cac === null ? "—" : n1.format(r.ltv_cac)]],
             shared: { churn: r.logo_churn, arpu: r.arpu, gross_margin: x.fields.gross_margin } };
  };

  // ---- Running ---------------------------------------------------------------------------------------------
  var fn = form.getAttribute("data-fn");
  function run() {
    var x = collect();
    try {
      var res = R[fn](x);
      out.innerHTML = res.html;
      out.classList.remove("err");
      form.__venture = { tool: form.getAttribute("data-tool"), inputs: x, summary: res.summary, shared: res.shared };
    } catch (e) {
      out.textContent = "تحقق من المدخلات: " + (e.ar || e.message);
      out.classList.add("err");
      form.__venture = null;
    }
  }
  form.addEventListener("input", run);
  form.addEventListener("change", run);
  form.querySelector(".copy").addEventListener("click", function () {
    var text = form.querySelector("h2").textContent + "\n" + out.innerText + "\n" + location.href.split("#")[0];
    var b = form.querySelector(".copy");
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { b.textContent = "نُسخت النتيجة"; setTimeout(function () { b.textContent = "انسخ النتيجة"; }, 1800); }, function () {});
  });
  form.querySelector(".print").addEventListener("click", function () { window.print(); });
  window.SAAEAVentureRun = run;  // the workspace calls this after it fills fields
  run();
})();
