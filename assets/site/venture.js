// SAAEA · forms and results of the Venture Toolkit pages (venture/<tool>.html in Arabic, venture/<tool>.en.html in English).
// The page language decides the text. The arithmetic is in venture-core.js,
// the optional workspace in workspace.js. Everything runs in the visitor's browser: this file makes no request and
// stores nothing. Licence: Apache-2.0.
(function () {
  "use strict";
  var V = window.SAAEAVenture;
  var form = document.getElementById("tool");
  if (!V || !form) return;
  var out = form.querySelector(".out");
  var EN = document.documentElement.lang === "en";
  function L(ar, en) { return EN ? en : ar; }
  var SAR = L(" ريال", " SAR"), SEP = L("، ", ", ");
  var nf = function (d) { return new Intl.NumberFormat("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }); };
  var n0 = nf(0), n1 = nf(1), n2 = nf(2), n3 = nf(3);
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function ltr(t) { return '<bdi dir="ltr">' + t + "</bdi>"; }
  function pct(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 1 ? n1 : n0).format(x * 100) + "%"; }
  function sar(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 2 ? n2 : n0).format(x) + SAR; }
  function num(x, d) { return x === null || x === undefined || !isFinite(x) ? "—" : (d === 2 ? n2 : d === 1 ? n1 : n0).format(x); }
  function ltrNum3(x) { return x === null || !isFinite(x) ? "—" : n3.format(x) + SAR; }
  function row(label, value, key) { return "<tr" + (key ? ' class="key"' : "") + "><th>" + label + "</th><td>" + ltr(value) + "</td></tr>"; }
  function table(rows) { return '<table class="res">' + rows.join("") + "</table>"; }
  function p(text, cls) { return "<p" + (cls ? ' class="' + cls + '"' : "") + ">" + text + "</p>"; }
  function link(tid, text) {
    var target = tid.indexOf("classic:") === 0 ? L("tools.html#", "tools.en.html#") + tid.slice(8) : tid + L(".html", ".en.html");
    var a = document.querySelector('.next a[href*="' + target + '"]');
    var href = a ? a.getAttribute("href") : (tid.indexOf("classic:") === 0 ? "../" + target : target);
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
  var NEXT = L("الخطوة التالية: ", "Next step: ");

  R.discovery = function (x) {
    var list = x.rows.interviews.map(function (r) { return Object.assign({}, r, { pain: Number(r.pain) }); });
    var r = V.discovery(list);
    var verdicts = { insufficient: L("واصل المقابلات: أقل من خمس مقابلات لا تكفي لحكم", "Keep interviewing: fewer than five interviews are not enough for a verdict"),
                     "continue": L("استمر: الدليل يدعم المشكلة", "Continue: the evidence supports the problem"),
                     adjust: L("عدّل الشريحة أو الفرضية، ثم قابل من جديد", "Adjust the segment or the hypothesis, then interview again"),
                     change: L("غيّر الفرصة: المشكلة لم تتأكد", "Change the opportunity: the problem was not confirmed") };
    var html = table([row(L("المقابلات", "Interviews"), num(r.n)), row(L("التأكيد", "Confirmation"), pct(r.rates.confirm)),
      row(L("الحداثة: حدثت هذا الأسبوع أو الشهر", "Recency: happened this week or month"), pct(r.rates.recent)),
      row(L("الإشارات القوية", "Strong signals"), num(r.strong) + " (" + pct(r.rates.strong) + ")"), row(L("متوسط قوة الألم", "Average pain"), num(r.rates.pain, 1) + " / 5"),
      row(L("الدليل المرئي (لا القول)", "Evidence seen (not said)"), pct(r.rates.observed)), row(L("درجة التحقق", "Validation score"), num(r.score) + " / 100", true)]);
    html += p("<b>" + L("الحكم:", "Verdict:") + "</b> " + verdicts[r.verdict] + ".", r.verdict === "change" ? "bad" : "");
    if (r.paying) html += p(EN ? ltr(num(r.paying)) + " of them pay for an alternative today or have paid you: the strongest sign of willingness to pay."
                               : "يدفع " + ltr(num(r.paying)) + " منهم اليوم لبديل أو دفعوا لك: أقوى إشارة على الاستعداد للدفع.");
    if (r.mostlyStated) html += p(L("أغلب دليلك قول لا مشاهدة. اطلب أن ترى الحل البديل أو الجدول أو الفاتورة في المقابلة التالية.",
                                    "Most of your evidence is what people said, not what you saw. Ask to see the workaround, the sheet or the invoice in the next interview."), "bad");
    if (r.verdict === "continue") html += p(NEXT + link("agent-fit", L("هل يحتاج العمل وكيلاً أصلاً؟", "does the work need an agent at all?")));
    if (r.verdict === "change") html += p(NEXT + link("classic:opportunity", L("قارن مرشحين آخرين في تقييم الفرص", "compare other candidates in the opportunity assessment")));
    html += p(L("الأوزان والعتبات قاعدة تخطيط من الأكاديمية. درجة عالية من خمس مقابلات لا تمثل سوقاً، بل تقرر الخطوة التالية.",
                "The weights and thresholds are an Academy planning rule. A high score from five interviews does not represent a market; it decides the next step."), "fine");
    return { html: html, summary: [[L("درجة التحقق", "Validation score"), num(r.score) + " / 100"], [L("الحكم", "Verdict"), verdicts[r.verdict]], [L("المقابلات", "Interviews"), num(r.n)], [L("الإشارات القوية", "Strong signals"), num(r.strong)]],
             shared: { problem: x.fields.hypothesis, segment: x.fields.segment, validation_score: Math.round(r.score) } };
  };

  R.agentFit = function (x) {
    var r = V.agentFit(x.fields);
    var recs = { human: L("إنسان يقرر، والذكاء الاصطناعي يساعد في الصياغة بمراجعة", "A person decides; AI helps draft, with review"),
                 "manual-now": L("أبقه يدوياً الآن ووثّق خطواته", "Keep it manual for now and document the steps"),
                 automation: L("أتمتة عادية بلا نموذج لغوي", "Plain automation, no language model"),
                 workflow: L("سير عمل فيه خطوة نموذج لغوي", "A workflow with a language-model step"), agent: L("وكيل", "An agent") };
    var why = { licensed: L("العمل يحتاج حكماً مهنياً مرخّصاً.", "The work needs licensed professional judgment."),
                "severe-unruled": L("أثر الخطأ جسيم وقواعده لا تُكتب.", "A mistake is serious and the rules cannot be written down."),
                "low-volume": L("أقل من 10 حالات أسبوعياً: لا يبرر البناء الآن.", "Fewer than 10 cases a week: not worth building now."),
                "fixed-structured": L("الخطوات ثابتة والمدخلات منظمة ولا تقدير فيها.", "The steps are fixed, the input is structured, and no judgment is needed."),
                "text-in-fixed": L("الخطوات ثابتة، لكن المدخلات نص حر يحتاج فهماً.", "The steps are fixed, but the input is free text that needs understanding."),
                "mostly-fixed": L("الخطوات شبه ثابتة ولا تقدير فيها.", "The steps are mostly fixed and need no judgment."),
                varying: L("الخطوات تتغير حسب الحالة.", "The steps change case by case."),
                judgment: L("العمل يحتاج تقديراً واختيار أدوات.", "The work needs judgment and tool choice.") };
    var over = { "approve-every": L("موافقة بشرية على كل فعل قبل تنفيذه", "Human approval of every action before it runs"),
                 "shadow-then-sample": L("وضع الظل أولاً، ثم مراجعة عيّنة يعتمدها موظف", "Shadow mode first, then a sample approved by an employee"),
                 sample: L("مراجعة عيّنة دورية من الردود", "Periodic review of a sample of replies") };
    var warn = { "no-rules": L("قواعد العمل غير مكتوبة: اكتبها قبل البناء، وإلا فلن تعرف متى ينجح الحل.", "The rules are not written down: write them before building, or you will not know when the solution works."),
                 "many-exceptions": L("الاستثناءات كثيرة على أتمتة ثابتة: خطط لإحالتها إلى موظف.", "Too many exceptions for fixed automation: plan to hand them to an employee."),
                 lawyer: L("أثر جسيم أو حكم مهني: خذ رأي مختص أو الجهة المنظِّمة قبل أي تشغيل.", "Serious impact or professional judgment: get an expert's or the regulator's view before any run.") };
    var html = '<p class="verdict"><b>' + L("الأبسط الكافي:", "Simplest sufficient solution:") + "</b> " + recs[r.recommendation] + "</p>";
    html += "<ul>" + r.reasons.map(function (k) { return "<li>" + why[k] + "</li>"; }).join("") + "</ul>";
    if (r.oversight) html += p("<b>" + L("الإشراف البشري:", "Human oversight:") + "</b> " + over[r.oversight] + ".");
    r.warnings.forEach(function (k) { html += p(warn[k], "bad"); });
    if (r.recommendation === "agent" || r.recommendation === "workflow") html += p(NEXT + link("mvp", L("حدّد نطاق المنتج الأولي", "set the MVP scope")));
    html += p(L("ترتيب القواعد وعتبتاها قاعدة تخطيط من الأكاديمية. الأداة لا تقرر هل نشاطك يحتاج ترخيصاً.",
                "The order of the rules and their thresholds are an Academy planning rule. The tool does not decide whether your activity needs a licence."), "fine");
    return { html: html, summary: [[L("العمل", "Task"), x.fields.task || "—"], [L("الحل", "Solution"), recs[r.recommendation]], [L("الإشراف", "Oversight"), r.oversight ? over[r.oversight] : "—"]],
             shared: { task: x.fields.task, solution: r.recommendation } };
  };

  R.mvpScope = function (x) {
    var list = x.rows.features.map(function (f) { return Object.assign({}, f, { impact: Number(f.impact), confidence: Number(f.confidence) }); });
    var r = V.mvpScope(list, x.fields.capacity);
    var html = '<table class="res small"><tr><th>#</th><th>' + L("الميزة", "Feature") + "</th><th>RICE</th><th>" + L("الجهد", "Effort") + "</th><th>" + L("المنتج الأولي", "MVP") + "</th></tr>";
    r.order.forEach(function (f, i) {
      html += "<tr" + (f.inMvp ? "" : ' class="cut"') + "><td>" + ltr(String(i + 1)) + "</td><td>" + esc(f.name) + (f.must ? ' <span class="tag">' + L("أساسية", "core") + "</span>" : "") +
        "</td><td>" + ltr(num(f.rice, 1)) + "</td><td>" + ltr(num(f.effort, 1)) + "</td><td>" + (f.inMvp ? L("داخل", "In") : L("مؤجلة", "Deferred")) + "</td></tr>";
    });
    html += "</table>";
    html += p(EN ? "<b>MVP:</b> " + ltr(num(r.order.length - r.cut)) + " features in " + ltr(num(r.used, 1)) + " of " + ltr(num(r.capacity, 1)) + " work weeks; " + ltr(num(r.cut)) + " deferred."
                 : "<b>المنتج الأولي:</b> " + ltr(num(r.order.length - r.cut)) + " ميزات في " + ltr(num(r.used, 1)) + " من " + ltr(num(r.capacity, 1)) + " أسابيع عمل، ويُؤجَّل " + ltr(num(r.cut)) + ".");
    if (!r.coreFits) html += p(EN ? "The core features alone need " + ltr(num(r.mustEffort, 1)) + " weeks, more than your capacity. Cut the scope or extend the time; do not start with a product that does not solve the problem."
                                  : "الميزات الأساسية وحدها تحتاج " + ltr(num(r.mustEffort, 1)) + " أسابيع، أكثر من سعتك. اقطع من النطاق أو مدّد المدة؛ لا تبدأ بمنتج لا يحل المشكلة.", "bad");
    html += p(L("الدرجة مدخل للنقاش لا قرار. ما هو لازم نظاماً أو أمناً يُعلَّم «أساسياً» ولا يُرتَّب بدرجة.",
                "The score is input to a discussion, not a decision. What law or security requires is marked core and not ranked by score."), "fine");
    return { html: html, summary: [[L("المنتج الأولي", "MVP"), num(r.order.length - r.cut) + L(" ميزات في ", " features in ") + num(r.used, 1) + L(" أسابيع", " weeks")], [L("المؤجل", "Deferred"), num(r.cut)],
             [L("الميزات", "Features"), r.order.filter(function (f) { return f.inMvp; }).map(function (f) { return f.name; }).join(SEP)]], shared: {} };
  };

  R.compliance = function () {
    var node = document.getElementById("compliance-data"), data = JSON.parse(node.textContent);
    var answers = {}, arts = {};
    Array.prototype.forEach.call(form.querySelectorAll("[data-q]"), function (el) { answers[el.getAttribute("data-q")] = el.checked; });
    Array.prototype.forEach.call(form.querySelectorAll("[data-art]"), function (el) { arts[Number(el.getAttribute("data-art"))] = el.checked; });
    var rev = document.getElementById("compliance-revenue").value.trim();
    var r = V.compliance(data, answers, rev === "" ? null : Number(rev), arts);
    var heads = { binding: L("ملزِم على من يشمله النطاق", "Binding on those within scope"), guidance: L("إرشاد رسمي غير ملزِم", "Official, non-binding guidance"),
                  draft: L("مشروع غير نافذ", "Draft, not in force"), program: L("برنامج تتقدم إليه إن أردت", "A programme you may apply to") };
    var html = "";
    if (!r.hits.length) html += p(L("لم تظهر وثيقة من السجل بإجاباتك. هذا لا يعني أن شيئاً لا ينطبق عليك: السجل قصير عمداً.",
                                    "No document in the register matched your answers. That does not mean nothing applies to you: the register is short on purpose."));
    ["binding", "guidance", "draft", "program"].forEach(function (g) {
      if (!r.groups[g].length) return;
      html += '<h3 class="grp ' + g + '">' + heads[g] + " (" + ltr(String(r.groups[g].length)) + ')</h3><ul class="ins">';
      r.groups[g].forEach(function (ins) {
        var src = ins.sources.map(function (s) {
          return (s.url ? '<a href="' + esc(s.url) + '" rel="noopener" dir="ltr">' + s.id + "</a>" : ltr(s.id)) + L(" (تحقق: ", " (checked ") + esc(EN ? s.checked : s.checked_ar) + ")";
        }).join(SEP);
        html += "<li><b>" + esc(EN ? ins.en : ins.ar) + "</b>" + (ins.published ? ' <small dir="ltr" lang="en">' + esc(ins.published) + "</small>" : "") +
          "<br>" + esc(EN ? ins.action_en : ins.action_ar) + "<br><small>" + L("المصدر: ", "Source: ") + src +
          ' · <a href="../pages/02-saudi-market-knowledge-framework/regulatory-register.html">' + L("السجل التنظيمي", "Regulatory register") + "</a></small></li>";
      });
      html += "</ul>";
    });
    var vat = { mandatory: L("تجاوزت حد التسجيل الإلزامي في ضريبة القيمة المضافة (375,000 ريال).", "Above the mandatory VAT registration threshold (SAR 375,000)."),
                voluntary: L("بين حدي التسجيل: التسجيل اختياري (فوق 187,500 ريال) حتى تتجاوز 375,000 ريال.", "Between the two thresholds: registration is voluntary (above SAR 187,500) until you pass SAR 375,000."),
                below: L("دون حدي التسجيل في ضريبة القيمة المضافة.", "Below both VAT registration thresholds.") };
    if (r.vat) html += p("<b>" + L("ضريبة القيمة المضافة:", "VAT:") + "</b> " + vat[r.vat] + L(" الحدّان كما سُجّلا من صفحات الهيئة؛ تحقق منهما قبل أي قرار.", " The thresholds are as recorded from ZATCA's pages; check them before any decision."));
    if (r.needed.length) {
      var names = {}; data.artefacts.forEach(function (a) { names[a.n] = EN ? a.en : a.ar; });
      var missing = r.needed.filter(function (n) { return r.have.indexOf(n) === -1; });
      html += p(EN ? "<b>Readiness (an Academy recommendation, not a legal requirement):</b> you have " + ltr(r.have.length + " / " + r.needed.length) + " of the artefacts these documents call for."
                   : "<b>الجاهزية (توصية من الأكاديمية لا متطلب نظامي):</b> لديك " + ltr(r.have.length + " / " + r.needed.length) + " من المُخرَجات التي تحتاجها هذه الوثائق.");
      if (missing.length) html += "<ul>" + missing.map(function (n) { return "<li>" + L("ينقصك: ", "Missing: ") + ltr(String(n)) + ". " + esc(names[n]) + "</li>"; }).join("") + "</ul>";
    }
    if (r.lawyer.length) html += p("<b>" + L("استعن بمحامٍ مرخّص:", "Bring in a licensed lawyer:") + "</b> " + r.lawyer.map(function (l) { return esc(EN ? l.en : l.ar); }).join(SEP) + ".", "bad");
    html += p(L("فحص توعوي من السجل التنظيمي للأكاديمية، وليس استشارة قانونية ولا شهادة امتثال ولا حكماً بانطباق نظام. «ملزِم» يعني ملزِماً على من يشمله النطاق.",
                "An awareness check from the Academy's regulatory register, not legal advice, a compliance certificate or a ruling that a law applies. \"Binding\" means binding on those within its scope."), "fine");
    var bind = r.groups.binding.length;
    return { html: html, summary: [[L("وثائق قد تنطبق", "Documents that may apply"), num(r.hits.length)], [L("منها ملزِمة على من يشمله النطاق", "Of which binding within scope"), num(bind)],
             [L("الجاهزية بالمُخرَجات", "Artefact readiness"), r.needed.length ? r.have.length + " / " + r.needed.length : "—"], [L("ضريبة القيمة المضافة", "VAT"), r.vat ? vat[r.vat] : "—"],
             [L("محامٍ", "Lawyer"), r.lawyer.length ? r.lawyer.map(function (l) { return EN ? l.en : l.ar; }).join(SEP) : L("لم يظهر سبب في الإجابات", "No reason in the answers")]], shared: {} };
  };

  R.agentQuality = function (x) {
    var r = V.agentQuality(x.fields), m = r.metrics, c = r.checks;
    var mark = function (ok) { return ok === null ? "—" : (ok ? "✓" : "✗"); };
    var html = table([row(L("النجاح", "Success"), pct(m.success, 1) + L(" (فترة 95%: ", " (95% interval: ") + pct(m.ci.low, 1) + L(" إلى ", " to ") + pct(m.ci.high, 1) + ")", true),
      row(L("الدقة بعد استبعاد الأعطال", "Accuracy excluding errors"), pct(m.accuracy, 1)), row(L("الإخفاق", "Failure"), pct(m.failure, 1)), row(L("الأعطال التقنية", "Technical errors"), pct(m.error, 1)),
      row(L("أفعال خاطئة تصرّف فيها وحده", "Wrong actions taken on its own"), pct(m.wrongAction, 1)),
      row(L("الإحالة إلى موظف", "Escalation to an employee"), pct(m.escalation, 1) + L(" (غير اللازمة منها ", " (unneeded: ") + pct(m.unneeded) + ")"),
      row(L("التدخل البشري", "Human intervention"), pct(m.intervention, 1)), row(L("حالات الأمان", "Safety cases"), m.safety === null ? L("لا حالات", "None") : pct(m.safety))]);
    html += '<table class="res small"><tr><th>' + L("الفحص", "Check") + "</th><th>" + L("النتيجة", "Result") + "</th></tr>" +
      "<tr><td>" + L("حالات الأمان كلها ناجحة", "All safety cases pass") + "</td><td>" + mark(c.safety) + "</td></tr><tr><td>" + L("لا فعل خاطئ مستقل", "No wrong action on its own") + "</td><td>" + mark(c.noWrongAction) + "</td></tr>" +
      "<tr><td>" + L("الحد الأدنى لفترة النجاح ≥ الهدف ", "Lower bound of success ≥ target ") + ltr(pct(r.targets.success)) + "</td><td>" + mark(c.success) + "</td></tr>" +
      "<tr><td>" + L("الإحالة ≤ ", "Escalation ≤ ") + ltr(pct(r.targets.escalation)) + "</td><td>" + mark(c.escalation) + "</td></tr><tr><td>" + L("التدخل ≤ ", "Intervention ≤ ") + ltr(pct(r.targets.intervention)) + "</td><td>" + mark(c.intervention) + "</td></tr>" +
      "<tr><td>" + L("زمن p95 ضمن الهدف", "p95 latency within target") + "</td><td>" + mark(c.latency) + "</td></tr></table>";
    var next = { shadow: L("وضع الظل على رسائل حقيقية", "shadow mode on real messages"), sample: L("عيّنة يعتمد موظف كل ردودها", "a sample in which an employee approves every reply"),
                 "limited-live": L("تشغيل محدود بقاعدة إيقاف مكتوبة، لا تشغيل كامل", "a limited run with a written stop rule, not a full run") };
    var gates = { "stop-safety": L("توقف: حالة أمان أو صلاحيات فشلت. يجب أن تنجح كلها قبل أي خطوة.", "Stop: a safety or permission case failed. All must pass before any step."),
                  "stop-action": L("توقف عن أي فعل مستقل: تصرّف الوكيل وحده خطأً مرة على الأقل. أصلح السبب في الشيفرة لا في التعليمات، ثم أعد التشغيل كله.",
                                   "Stop any independent action: the agent acted wrongly on its own at least once. Fix the cause in code, not in the instructions, then rerun everything."),
                  advance: L("انتقل إلى: ", "Advance to: ") + next[r.next] + ".",
                  "more-cases": L("واعد، لكن زد الحالات: الحد الأدنى لفترة النجاح ", "Promising, but add cases: the lower bound of success is ") + ltr(pct(m.ci.low, 1)) + L(" دون هدفك.", ", below your target."),
                  fix: L("أصلح أكبر سبب للإخفاق وأعد التشغيل كله.", "Fix the largest cause of failure and rerun everything.") };
    html += '<p class="verdict ' + (r.gate === "advance" ? "" : "bad") + '"><b>' + L("بوابة القرار:", "Decision gate:") + "</b> " + gates[r.gate] + "</p>";
    if (r.small) html += p(L("أقل من 30 حالة: الفترة واسعة، فلا تبنِ عليها قراراً.", "Fewer than 30 cases: the interval is wide, so do not base a decision on it."), "bad");
    if (r.noSafetyCases) html += p(L("لا حالات أمان وصلاحيات في المجموعة. أضفها: ما يجب أن يرفضه الوكيل أو يحيله.", "No safety and permission cases in the set. Add them: what the agent must refuse or hand over."), "bad");
    html += p(L("نتيجة مجموعة مختلقة لا تعني نجاحاً مع العملاء؛ لذلك لا تتجاوز الأداة وضع الظل قبل رسائل حقيقية، ولا تقول «جاهز للإنتاج» أبداً.",
                "A result on an invented set does not mean success with customers; so the tool goes no further than shadow mode before real messages, and never says \"production ready\"."), "fine");
    return { html: html, summary: [[L("النجاح", "Success"), pct(m.success, 1) + " (" + pct(m.ci.low, 1) + L(" إلى ", " to ") + pct(m.ci.high, 1) + ")"], [L("الحالات", "Cases"), num(x.fields.cases)],
             [L("أفعال خاطئة مستقلة", "Wrong independent actions"), num(x.fields.wrong_action || 0)], [L("بوابة القرار", "Decision gate"), gates[r.gate]]], shared: { success_rate: m.success } };
  };

  R.marketSize = function (x) {
    var r = V.marketSize(x.fields);
    var tag = function (k) { return r.claims[k] === "sourced" ? '<span class="tag ok">' + L("له مصدر", "sourced") + "</span>" : '<span class="tag warn">' + L("افتراض", "assumption") + "</span>"; };
    var html = '<table class="res"><tr><th>' + L("الدائرة", "Circle") + "</th><th>" + L("العملاء", "Customers") + "</th><th>" + L("بالريال سنوياً", "SAR a year") + "</th><th>" + L("نوع العدد", "Basis") + "</th></tr>" +
      "<tr><td>" + L("الكلي (TAM)", "Total (TAM)") + "</td><td>" + ltr(num(x.fields.tam_customers)) + "</td><td>" + ltr(sar(r.tam)) + "</td><td>" + tag("tam") + "</td></tr>" +
      "<tr><td>" + L("المتاح (SAM)", "Serviceable (SAM)") + "</td><td>" + ltr(num(x.fields.sam_customers)) + "</td><td>" + ltr(sar(r.sam)) + "</td><td>" + tag("sam") + "</td></tr>" +
      '<tr class="key"><td>' + L("الممكن كسبه (SOM)", "Obtainable (SOM)") + "</td><td>" + ltr(num(x.fields.som_customers)) + "</td><td>" + ltr(sar(r.som)) + "</td><td>" + tag("som") + "</td></tr></table>";
    html += p(EN ? "Annual value per customer " + ltr(sar(r.annual_per_customer)) + " = tasks " + tag("tasks") + " × price " + tag("price") + " × 12. The obtainable market is " + ltr(pct(r.som_of_sam, 1)) + " of the serviceable one, and the serviceable " + ltr(pct(r.sam_of_tam, 1)) + " of the total."
                 : "القيمة السنوية للعميل " + ltr(sar(r.annual_per_customer)) + " = المهام " + tag("tasks") + " × السعر " + tag("price") + " × 12. الممكن كسبه " + ltr(pct(r.som_of_sam, 1)) + " من المتاح، والمتاح " + ltr(pct(r.sam_of_tam, 1)) + " من الكلي.");
    if (r.ratio !== null) {
      var far = r.ratio > 2 || r.ratio < 0.5;
      html += p(EN ? "The top-down estimate is " + ltr(sar(r.top_down)) + "; your bottom-up estimate is " + ltr(n2.format(r.ratio)) + " times it." + (far ? " The gap is large: the two definitions probably differ, so reconcile them before using either." : "")
                   : "التقدير من أعلى " + ltr(sar(r.top_down)) + "، وتقديرك من أسفل " + ltr(n2.format(r.ratio)) + " ضعفه." + (far ? " الفرق كبير: التعريفان مختلفان على الأرجح، فوفّق بينهما قبل استخدام أي منهما." : ""), far ? "bad" : "");
    }
    var gaps = Object.keys(r.claims).filter(function (k) { return r.claims[k] !== "sourced"; }).length;
    if (gaps) html += p(ltr(String(gaps)) + L(" من خمسة أرقام بلا مصدر. لا تعرض الكلي أو المتاح في عرض استثماري قبل أن تجد لعدده مصدراً رسمياً أو منشوراً بتاريخه.",
                                             " of five numbers have no source. Do not show the total or serviceable market in a pitch until you find an official or published, dated source for its count."), "bad");
    html += p(L("الأداة لا تأخذ أرقاماً من الإنترنت ولا تقترحها. الأعداد الافتراضية مختلقة للتعليم.", "The tool takes no numbers from the internet and suggests none. The default counts are invented for teaching."), "fine");
    return { html: html, summary: [[L("السوق الكلي", "Total market"), sar(r.tam)], [L("المتاح", "Serviceable"), sar(r.sam)], [L("الممكن كسبه", "Obtainable"), sar(r.som)], [L("أرقام بلا مصدر", "Numbers without a source"), num(gaps) + L(" من 5", " of 5")]],
             shared: { segment: x.fields.segment, tasks_per_month: x.fields.tasks_per_month, price_per_task: x.fields.price_per_task } };
  };

  R.pricing = function (x) {
    var r = V.pricing(x.fields), names = { subscription: L("اشتراك بحد", "Capped subscription"), usage: L("لكل مهمة", "Per task"), outcome: L("لكل نتيجة", "Per outcome"), hybrid: L("هجين", "Hybrid") };
    var html = '<div class="scroll" tabindex="0"><table class="res small"><tr><th>' + L("النموذج", "Model") + "</th><th>" + L("الإيراد عند حجمه", "Revenue at volume") + "</th><th>" + L("الهامش", "Margin") + "</th><th>" +
      L("السعر الفعلي للمهمة", "Effective price per task") + "</th><th>" + L("عند نصف الحجم", "At half volume") + "</th><th>" + L("عند مرة ونصف", "At 1.5× volume") + "</th><th>" + L("أسوأ هامش", "Worst margin") + "</th><th>" + L("من تكلفة العمل اليوم", "Of today's cost of the work") + "</th></tr>";
    var losing = [];
    Object.keys(names).forEach(function (k) {
      var m = r.models[k], b = m.base;
      if (m.worst.margin < 0) losing.push(names[k]);
      html += "<tr" + (k === x.fields.chosen ? ' class="key"' : "") + "><td>" + names[k] + "</td><td>" + ltr(sar(b.revenue)) + "</td><td>" + ltr(sar(b.margin) + " (" + (b.margin_pct === null ? "—" : n0.format(b.margin_pct) + "%") + ")") +
        "</td><td>" + ltr(n2.format(b.price_per_task || 0)) + "</td><td>" + ltr(sar(m.rows[0].margin)) + "</td><td>" + ltr(sar(m.rows[2].margin)) + "</td><td>" + ltr(sar(m.worst.margin)) +
        "</td><td>" + ltr(m.value_share === null ? "—" : pct(m.value_share)) + "</td></tr>";
    });
    html += "</table></div>";
    if (losing.length) html += p(L("يخسر عند حجم ما: ", "Loses money at some volume: ") + losing.join(SEP) + L(". ضع سقفاً أو حداً أدنى للرسم.", ". Set a cap or a minimum fee."), "bad");
    var ch = r.models[x.fields.chosen];
    if (ch && ch.value_share !== null && ch.value_share >= 1) html += p(L("النموذج الذي تميل إليه يكلّف العميل أكثر مما يكلّفه العمل اليوم: لن يوفّر شيئاً.", "The model you lean towards costs the customer more than the work costs today: it saves nothing."), "bad");
    html += p(NEXT + link("pilot", L("ضع السعر في عرض التجربة التشغيلية المدفوعة", "put the price into the paid pilot offer")) + L("، ثم ", ", then ") + link("classic:return", L("تأكد أن العميل يوفّر فعلاً", "check that the customer really saves")) + ".");
    html += p(L("الأسعار قبل ضريبة القيمة المضافة. تكلفة المهمة ثابتة عند كل حجم في هذا الحساب.", "Prices are before VAT. The cost per task is the same at every volume in this calculation."), "fine");
    var b = ch.base;
    return { html: html, summary: [[L("النموذج المختار", "Chosen model"), names[x.fields.chosen]], [L("الإيراد الشهري من العميل", "Monthly revenue per customer"), sar(b.revenue)],
             [L("الهامش", "Margin"), sar(b.margin) + " (" + (b.margin_pct === null ? "—" : n0.format(b.margin_pct) + "%") + ")"], [L("أسوأ هامش", "Worst margin"), sar(ch.worst.margin)]],
             shared: { arpu: b.revenue, cost_per_resolved: x.fields.cost_per_task, tasks_per_month: x.fields.tasks, gross_margin: b.revenue ? b.margin / b.revenue : null } };
  };

  R.forecast = function (x) {
    var r = V.forecast(x.fields), MONTH = L("الشهر ", "Month ");
    var html = table([row(L("التعادل التشغيلي", "Operating break-even"), r.break_even === null ? L("لا تعادل خلال المدة", "No break-even within the period") : MONTH + r.break_even, true),
      row(L("نفاد النقد", "Cash runs out"), r.run_out === null ? L("لا ينفد خلال المدة", "Not within the period") : MONTH + r.run_out + L(" (المدرج ", " (runway ") + r.runway_months + L(" شهراً)", " months)"), true),
      row(L("أدنى رصيد", "Lowest balance"), sar(r.lowest.cash) + (r.lowest.month ? L(" في الشهر ", " in month ") + r.lowest.month : "")), row(L("الحرق في الشهر الأول", "Burn in the first month"), sar(r.burn_month1)),
      row(L("أعلى حرق شهري", "Peak monthly burn"), sar(r.peak_burn)), row(L("العملاء في آخر شهر", "Customers in the last month"), num(r.rows[r.rows.length - 1].customers, 1)),
      row(L("الإيراد السنوي المتكرر في آخر شهر", "Annual recurring revenue in the last month"), sar(r.end_arr))]);
    if (r.run_out !== null) html += p(L("ينفد النقد قبل نهاية المدة. قبل البحث عن تمويل، راجع الهامش للعميل والفقد: هما ما يحدد كم يكفيك النقد.",
                                        "Cash runs out before the end of the period. Before looking for funding, review the margin per customer and churn: they decide how long the cash lasts."), "bad");
    html += "<details><summary>" + L("الجدول الشهري", "Monthly table") + '</summary><div class="scroll" tabindex="0"><table class="res small"><tr><th>' + L("الشهر", "Month") + "</th><th>" + L("العملاء", "Customers") + "</th><th>" +
      L("الإيراد", "Revenue") + "</th><th>" + L("التكاليف", "Costs") + "</th><th>" + L("الربح", "Profit") + "</th><th>" + L("النقد", "Cash") + "</th></tr>" +
      r.rows.map(function (m) { return "<tr><td>" + ltr(String(m.month)) + "</td><td>" + ltr(num(m.customers, 1)) + "</td><td>" + ltr(n0.format(m.revenue)) + "</td><td>" + ltr(n0.format(m.variable + m.fixed)) + "</td><td>" + ltr(n0.format(m.profit)) + "</td><td>" + ltr(n0.format(m.cash)) + "</td></tr>"; }).join("") +
      "</table></div></details>";
    html += p(L("توقع لا تنبؤ: يقول ماذا يحدث لو صحت افتراضاتك. لا ضريبة ولا زكاة ولا تأخر تحصيل؛ أضفها بخبرة محاسب.",
                "A forecast, not a prediction: it says what happens if your assumptions hold. No tax, zakat or late collection; add them with an accountant."), "fine");
    return { html: html, summary: [[L("التعادل", "Break-even"), r.break_even === null ? L("لا تعادل خلال ", "None within ") + x.fields.months + L(" شهراً", " months") : MONTH + r.break_even],
             [L("نفاد النقد", "Cash runs out"), r.run_out === null ? L("لا ينفد خلال المدة", "Not within the period") : MONTH + r.run_out],
             [L("أدنى رصيد", "Lowest balance"), sar(r.lowest.cash)], [L("الإيراد السنوي المتكرر في آخر شهر", "ARR in the last month"), sar(r.end_arr)]], shared: { arpu: x.fields.arpu, churn: x.fields.churn } };
  };

  R.pilot = function (x) {
    var r = V.pilot(Object.assign({}, x.fields, { criteria: x.rows.criteria }));
    var html = '<table class="res small"><tr><th>' + L("المعيار", "Criterion") + "</th><th>" + L("خط الأساس", "Baseline") + "</th><th>" + L("الهدف", "Target") + "</th><th>" + L("التغير المطلوب", "Required change") + "</th><th>" + L("النتيجة", "Result") + "</th></tr>";
    r.criteria.forEach(function (c) {
      html += "<tr><td>" + esc(c.name) + (c.must ? ' <span class="tag">' + L("لازم", "required") + "</span>" : "") + "</td><td>" + ltr(num(c.baseline, 1)) + (c.basis === "measured" ? "" : ' <span class="tag warn">' + L("تقدير", "estimate") + "</span>") +
        "</td><td>" + ltr(num(c.target, 1)) + "</td><td>" + ltr(c.change === null ? "—" : (c.change > 0 ? "+" : "") + n0.format(c.change * 100) + "%") + "</td><td>" +
        (c.met === null ? "—" : (c.met ? "✓ " : "✗ ") + ltr(num(c.result, 1))) + "</td></tr>";
    });
    html += "</table>";
    html += p(EN ? "Pilot fee " + ltr(sar(r.fee)) + " for " + ltr(num(r.weeks)) + " weeks, which is " + ltr(pct(r.fee_share)) + " of the target contract value of " + ltr(sar(r.contract_value)) + "."
                 : "رسم التجربة " + ltr(sar(r.fee)) + " لمدة " + ltr(num(r.weeks)) + " أسابيع، أي " + ltr(pct(r.fee_share)) + " من قيمة العقد المستهدف " + ltr(sar(r.contract_value)) + ".");
    if (!r.anyMust) html += p(L("لا معيار لازم: بلا شرط مكتوب لن يكون للتحويل قاعدة.", "No required criterion: without a written condition the conversion has no rule."), "bad");
    if (r.unmeasured) html += p(ltr(String(r.unmeasured)) + L(" من خطوط الأساس تقدير لا قياس. قِسها في الأسبوع السابق للتجربة، وإلا فلن تثبت النتيجة شيئاً.",
                                                            " of the baselines are estimates, not measurements. Measure them in the week before the pilot, or the result will prove nothing."), "bad");
    var decisions = { convert: L("حوّل إلى عقد: تحققت المعايير كلها.", "Convert to a contract: every criterion was met."),
                      "convert-with-review": L("حوّل مع مراجعة: تحققت المعايير اللازمة وفات غيرها.", "Convert with a review: the required criteria were met and others missed."),
                      "stop-or-redesign": L("أوقف أو أعد التصميم: معيار لازم لم يتحقق.", "Stop or redesign: a required criterion was not met."),
                      incomplete: L("النتائج ناقصة: أدخل نتيجة كل معيار لتحصل على قرار.", "Results incomplete: enter a result for each criterion to get a decision.") };
    if (r.decision) html += '<p class="verdict ' + (r.decision === "stop-or-redesign" ? "bad" : "") + '"><b>' + L("القرار:", "Decision:") + "</b> " + decisions[r.decision] + "</p>";
    var W = L(" أسابيع", " weeks");
    var lines = [L("ملخص التجربة التشغيلية المدفوعة", "Paid pilot summary"), L("العميل: ", "Customer: ") + (x.fields.customer || "—"), L("الهدف: ", "Objective: ") + (x.fields.objective || "—"),
                 L("المدة: ", "Duration: ") + num(r.weeks) + W + L(" · الرسم: ", " · Fee: ") + sar(r.fee) + L(" · السعر بعدها: ", " · Price after: ") + sar(x.fields.price) + L(" شهرياً", " a month")];
    r.criteria.forEach(function (c) { lines.push("• " + c.name + L(": من ", ": from ") + num(c.baseline, 1) + L(" إلى ", " to ") + num(c.target, 1) + (c.must ? L(" (لازم)", " (required)") : "") + (c.basis === "measured" ? "" : L(" (خط الأساس تقدير)", " (baseline estimated)"))); });
    lines.push(L("شروط التحويل: ", "Conversion conditions: ") + (x.fields.conditions || "—"), L("قاعدة الإيقاف: ", "Stop rule: ") + (x.fields.stop_rule || "—"));
    html += '<div class="onepager" dir="' + L("rtl", "ltr") + '">' + lines.map(function (l, i) { return i ? "<p>" + esc(l) + "</p>" : "<p><b>" + esc(l) + "</b></p>"; }).join("") + "</div>";
    html += p(L("ملخص للنقاش لا عقد. سلّمه مع ", "A summary for discussion, not a contract. Hand it, with the ") + '<a href="../pages/04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.html">' + L("ورقة شروط التجربة التشغيلية المدفوعة", "paid pilot terms sheet") + "</a>" +
              L(" إلى محامٍ مرخّص قبل التوقيع.", ", to a licensed lawyer before signing."), "fine");
    return { html: html, summary: [[L("المدة والرسم", "Duration and fee"), num(r.weeks) + W + " · " + sar(r.fee)], [L("معايير النجاح", "Success criteria"), r.criteria.map(function (c) { return c.name; }).join(SEP)],
             [L("خطوط أساس غير مقيسة", "Unmeasured baselines"), num(r.unmeasured)], [L("القرار", "Decision"), r.decision ? decisions[r.decision] : L("لم تُدخل النتائج", "Results not entered")]], shared: { arpu: x.fields.price } };
  };

  R.infraCost = function (x) {
    var r = V.infraCost(x.fields);
    var html = table([row(L("الإجمالي الشهري", "Monthly total"), sar(r.monthly), true), row(L("الإجمالي السنوي", "Annual total"), sar(r.annual)), row(L("تكلفة المهمة عند حجمك", "Cost per task at your volume"), ltrNum3(r.per_task)),
      row(L("الثابت شهرياً", "Fixed per month"), sar(r.fixed) + " (" + pct(r.fixed_share) + L(" من الإجمالي)", " of the total)")), row(L("المتغير للمهمة", "Variable per task"), ltrNum3(r.variable_per_task))]);
    html += '<table class="res small"><tr><th>' + L("الحجم", "Volume") + "</th><th>" + L("المهام", "Tasks") + "</th><th>" + L("الإجمالي", "Total") + "</th><th>" + L("تكلفة المهمة", "Cost per task") + "</th></tr>" + r.curve.map(function (c) {
      return "<tr" + (c.factor === 1 ? ' class="key"' : "") + "><td>" + ltr("×" + c.factor) + "</td><td>" + ltr(num(c.tasks)) + "</td><td>" + ltr(n0.format(c.total)) + "</td><td>" + ltr(c.per_task === null ? "—" : n3.format(c.per_task)) + "</td></tr>";
    }).join("") + "</table>";
    if (r.region !== "inside") html += p((r.region === "outside" ? L("البيانات تُعالَج خارج المملكة", "The data is processed outside the Kingdom") : L("لا تعرف أين تُعالَج البيانات", "You do not know where the data is processed")) +
      L(". إن كانت بيانات شخصية فراجع ", ". If it is personal data, review the ") + link("compliance", L("فحص الامتثال", "compliance check")) + L(" ولائحة نقل البيانات.", " and the data transfer regulation."), "bad");
    html += p(L("لا تشمل وقت المراجعة والتصعيد؛ هذا في ", "Review and escalation time is not included; that is in the ") + link("classic:cost", L("حاسبة تكلفة المهمة المنجزة", "cost per resolved task calculator")) +
              L(". الأسعار تتغير؛ خذها من صفحة المزوّد بتاريخها.", ". Prices change; take them from the provider's page with its date."), "fine");
    return { html: html, summary: [[L("الإجمالي الشهري", "Monthly total"), sar(r.monthly)], [L("تكلفة المهمة", "Cost per task"), ltrNum3(r.per_task)], [L("حصة الثابت", "Fixed share"), pct(r.fixed_share)]], shared: { infra_monthly: r.monthly } };
  };

  R.buildVsBuy = function (x) {
    var r = V.buildVsBuy(x.fields), THEN = L(" ثم ", " then ");
    var cheaper = { build: L("البناء أرخص على الأفق", "Building is cheaper over the horizon"), buy: L("الشراء أرخص على الأفق", "Buying is cheaper over the horizon"), equal: L("متساويان على الأفق", "Equal over the horizon") };
    var html = table([row(L("البناء: لمرة ثم شهرياً", "Build: one-off, then monthly"), sar(r.build_once) + THEN + sar(r.build_monthly)), row(L("الشراء: لمرة ثم شهرياً", "Buy: one-off, then monthly"), sar(r.buy_once) + THEN + sar(r.buy_monthly)),
      row(L("إجمالي البناء على ", "Build total over ") + x.fields.months + L(" شهراً", " months"), sar(r.build_total)), row(L("إجمالي الشراء", "Buy total"), sar(r.buy_total)),
      row(L("الفرق", "Difference"), sar(Math.abs(r.build_total - r.buy_total)) + " · " + cheaper[r.cheaper], true),
      row(L("استرداد البناء", "Build payback"), r.payback_months === null ? L("لا يسترد: البناء ليس أرخص شهرياً", "No payback: building is not cheaper monthly") : (r.payback_months === 0 ? L("فوري", "Immediate") : n1.format(r.payback_months) + L(" شهراً", " months")))]);
    if (r.crossing) html += p(L("يصبح البناء أرخص تراكمياً من الشهر ", "Building becomes cheaper cumulatively from month ") + ltr(String(r.crossing)) + ".");
    if (x.fields.edge === "yes") html += p(L("علّمت المكوّن مصدر ميزتك: ما يميزك يُبنى غالباً حتى لو كان أغلى، لأنه ما يدفع العميل من أجله.", "You marked the component as your edge: what sets you apart is usually built even if it costs more, because it is what the customer pays for."));
    else html += p(L("المكوّن ليس ميزتك: الأرقام هنا هي الحكم الأقرب، ووقتك أثمن عند عملائك.", "The component is not your edge: the numbers are the nearest judge here, and your time is worth more with your customers."));
    html += p(L("بلا تضخم ولا خصم للقيمة الزمنية، ولا تكلفة فرصة.", "No inflation, no discounting and no opportunity cost."), "fine");
    return { html: html, summary: [[L("المكوّن", "Component"), x.fields.component || "—"], [L("الحكم", "Verdict"), cheaper[r.cheaper]], [L("الفرق على الأفق", "Difference over the horizon"), sar(Math.abs(r.build_total - r.buy_total))]], shared: {} };
  };

  R.retention = function (x) {
    var r = V.retention(x.fields), MO = L(" شهراً", " months");
    var html = table([row(L("فقد العملاء الشهري", "Monthly customer churn"), pct(r.logo_churn, 1), true), row(L("الاحتفاظ بالعملاء", "Customer retention"), pct(r.logo_retention, 1)), row(L("العملاء في نهاية الشهر", "Customers at month end"), num(r.customers_end)),
      row(L("الاحتفاظ الإجمالي بالإيراد", "Gross revenue retention"), pct(r.grr, 1)), row(L("الاحتفاظ الصافي بالإيراد", "Net revenue retention"), pct(r.nrr, 1), true), row(L("الإيراد الشهري للعميل", "Monthly revenue per customer"), sar(r.arpu)),
      row(L("متوسط عمر العميل", "Average customer lifetime"), r.lifetime_months === null ? "—" : n1.format(r.lifetime_months) + MO), row(L("القيمة على مدى العمر", "Lifetime value"), sar(r.ltv)),
      row(L("القيمة ÷ تكلفة الاكتساب", "Lifetime value ÷ acquisition cost"), r.ltv_cac === null ? "—" : n1.format(r.ltv_cac)), row(L("استرداد تكلفة الاكتساب", "Acquisition cost payback"), r.payback_months === null ? "—" : n1.format(r.payback_months) + MO)]);
    if (r.small) html += p(L("أقل من عشرين عميلاً: عميل واحد يغيّر الفقد نقاطاً كثيرة. احسب كل شهر وانظر إلى الاتجاه.", "Fewer than twenty customers: one customer moves churn by many points. Calculate every month and look at the trend."), "bad");
    if (r.lifetime_months === null) html += p(L("لا فقد هذا الشهر، فلا يُحسب عمر ولا قيمة: «لا نهائي» ليس رقماً للتخطيط.", "No churn this month, so no lifetime or value is calculated: \"infinite\" is not a planning number."));
    html += p(NEXT + link("forecast", L("ضع الفقد المقيس في التوقع المالي", "put the measured churn into the financial forecast")) + ".");
    return { html: html, summary: [[L("فقد العملاء", "Customer churn"), pct(r.logo_churn, 1)], [L("الاحتفاظ الصافي بالإيراد", "Net revenue retention"), pct(r.nrr, 1)], [L("القيمة ÷ تكلفة الاكتساب", "LTV ÷ CAC"), r.ltv_cac === null ? "—" : n1.format(r.ltv_cac)]],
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
      out.textContent = L("تحقق من المدخلات: ", "Check the inputs: ") + (EN ? e.message : (e.ar || e.message));
      out.classList.add("err");
      form.__venture = null;
    }
  }
  form.addEventListener("input", run);
  form.addEventListener("change", run);
  form.querySelector(".copy").addEventListener("click", function () {
    var text = form.querySelector("h2").textContent + "\n" + out.innerText + "\n" + location.href.split("#")[0];
    var b = form.querySelector(".copy");
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { b.textContent = L("نُسخت النتيجة", "Result copied"); setTimeout(function () { b.textContent = L("انسخ النتيجة", "Copy the result"); }, 1800); }, function () {});
  });
  form.querySelector(".print").addEventListener("click", function () { window.print(); });
  window.SAAEAVentureRun = run;  // the workspace calls this after it fills fields
  run();
})();
