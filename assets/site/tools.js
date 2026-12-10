// SAAEA · forms and results of the browser tools in tools.html (Arabic) and tools.en.html (English). The arithmetic is in tools-core.js.
// Everything runs in the visitor's browser: no request is made and nothing is stored. Licence: Apache-2.0.
(function () {
  "use strict";
  var T = window.SAAEATools;
  var EN = document.documentElement.lang === "en";
  function L(ar, en) { return EN ? en : ar; }
  var nf = function (d) { return new Intl.NumberFormat("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }); };
  var n0 = nf(0), n1 = nf(1), n2 = nf(2);
  function pct(x, d) { return (d === 1 ? n1 : n0).format(x) + "%"; }
  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function num(id) { var v = $(id).value.trim(); return v === "" ? null : Number(v); }
  // The English label of a field: capitalized, with the Arabic label's range or "optional" note carried over.
  function enLabel(ar, en) {
    var out = en.charAt(0).toUpperCase() + en.slice(1);
    if (ar.indexOf("0 إلى 1") !== -1) out += " (0 to 1)";
    if (ar.indexOf("اختياري") !== -1) out += " (optional)";
    if (ar.indexOf("فارغ") !== -1) out += " (blank = same as today)";
    return out;
  }
  function ltr(text) { return '<bdi dir="ltr">' + text + "</bdi>"; }

  // A labelled number field: [id, Arabic label, English label, default, step, hint].
  function fields(box, spec) {
    var grid = el("div", { "class": "fields" });
    spec.forEach(function (f) {
      var lab = el("label", { "for": f[0] });
      lab.appendChild(el("span", {}, EN ? enLabel(f[1], f[2]) : f[1]));
      if (!EN) lab.appendChild(el("small", { lang: "en", dir: "ltr" }, f[2]));
      var input = el("input", { id: f[0], type: "number", inputmode: "decimal", step: f[4] || "any", value: f[3] === null ? "" : String(f[3]), dir: "ltr" });
      if (f[5]) input.setAttribute("placeholder", f[5]);
      lab.appendChild(input);
      grid.appendChild(lab);
    });
    box.appendChild(grid);
  }

  function wire(form, run) {
    var out = form.querySelector(".out");
    function go() {
      try { out.innerHTML = run(); out.classList.remove("err"); }
      catch (e) { out.textContent = L("تحقق من المدخلات: ", "Check the inputs: ") + e.message; out.classList.add("err"); }
    }
    form.addEventListener("input", go);
    form.addEventListener("change", go);
    form.querySelector(".copy").addEventListener("click", function () {
      var text = form.querySelector("h2").textContent + "\n" + out.innerText + "\n" + location.href.split("#")[0] + "#" + form.id;
      var done = function () { var b = form.querySelector(".copy"); b.textContent = L("نُسخت النتيجة", "Result copied"); setTimeout(function () { b.textContent = L("انسخ النتيجة", "Copy the result"); }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
    });
    go();
  }

  // ---- 1. Opportunity assessment -------------------------------------------------------------------
  (function () {
    var form = $("opportunity"), box = form.querySelector(".in"), cols = EN ? ["A", "B", "C"] : ["أ", "ب", "ج"];
    var table = el("table", { "class": "score" }), head = el("tr");
    head.appendChild(el("th", {}, L("المرشح", "Candidate")));
    head.appendChild(el("th", {}, L("الوزن", "Weight")));
    cols.forEach(function (c, i) {
      var th = el("th"), input = el("input", { id: "opp-name-" + i, type: "text", dir: "auto", placeholder: L("المرشح " + c + ": فعل ومفعول", "Candidate " + c + ": verb and object"), "aria-label": L("اسم المرشح ", "Name of candidate ") + c });
      th.appendChild(input); head.appendChild(th);
    });
    var thead = el("thead"); thead.appendChild(head); table.appendChild(thead);
    var body = el("tbody");
    T.CRITERIA.forEach(function (k) {
      var tr = el("tr"), th = el("th", { scope: "row" });
      th.appendChild(el("span", {}, EN ? k.en : k.ar));
      th.appendChild(el("small", {}, EN ? k.ask_en : k.ask_ar));
      tr.appendChild(th);
      tr.appendChild(el("td", { "class": "w" }, String(k.weight)));
      cols.forEach(function (c, i) {
        var td = el("td"), sel = el("select", { id: "opp-" + k.id + "-" + i, "aria-label": (EN ? k.en + ": candidate " : k.ar + ": المرشح ") + c });
        [1, 2, 3, 4, 5].forEach(function (v) { var o = el("option", { value: String(v) }, String(v)); if (v === 3) o.selected = true; sel.appendChild(o); });
        td.appendChild(sel); tr.appendChild(td);
      });
      body.appendChild(tr);
    });
    var sep = el("tr", { "class": "sub" }); sep.appendChild(el("th", { colspan: String(2 + cols.length) }, L("فحص الإيقاف: أي «نعم» تعني إعادة التصميم أو الاستبعاد مهما كانت الدرجة", "Stop check: any \"yes\" means redesign or drop it, whatever the score"))); body.appendChild(sep);
    (EN ? T.STOPS_EN : T.STOPS).forEach(function (q, s) {
      var tr = el("tr"); tr.appendChild(el("th", { scope: "row", colspan: "2" }, q));
      cols.forEach(function (c, i) {
        var td = el("td"), lab = el("label", { "class": "yes" }), box2 = el("input", { id: "opp-stop-" + s + "-" + i, type: "checkbox" });
        lab.appendChild(box2); lab.appendChild(document.createTextNode(L(" نعم", " Yes"))); td.appendChild(lab); tr.appendChild(td);
      });
      body.appendChild(tr);
    });
    var sep2 = el("tr", { "class": "sub" }); sep2.appendChild(el("th", { colspan: String(2 + cols.length) }, L("هل هو وكيل أصلاً؟ صف شكل العمل", "Is it an agent at all? Describe the shape of the work"))); body.appendChild(sep2);
    var tr = el("tr"); tr.appendChild(el("th", { scope: "row", colspan: "2" }, L("العمل…", "The work has…")));
    cols.forEach(function (c, i) {
      var td = el("td"), sel = el("select", { id: "opp-shape-" + i, "aria-label": L("شكل العمل: المرشح ", "Shape of the work: candidate ") + c });
      sel.appendChild(el("option", { value: "" }, L("اختر", "Choose")));
      Object.keys(T.SHAPES).forEach(function (key) { sel.appendChild(el("option", { value: key }, EN ? T.SHAPES[key].en : T.SHAPES[key].ar)); });
      td.appendChild(sel); tr.appendChild(td);
    });
    body.appendChild(tr);
    table.appendChild(body);
    var scroll = el("div", { "class": "scroll" }); scroll.appendChild(table); box.appendChild(scroll);
    var names = {}; T.CRITERIA.forEach(function (k) { names[k.id] = EN ? k.en : k.ar; });

    wire(form, function () {
      var cands = cols.map(function (c, i) {
        var scores = {}; T.CRITERIA.forEach(function (k) { scores[k.id] = Number($("opp-" + k.id + "-" + i).value); });
        return { name: $("opp-name-" + i).value.trim() || L("المرشح ", "Candidate ") + c, scores: scores,
                 stops: T.STOPS.map(function (_, s) { return $("opp-stop-" + s + "-" + i).checked; }), shape: $("opp-shape-" + i).value };
      });
      var r = T.assessOpportunities(cands);
      var html = "<ul>";
      r.rows.slice().sort(function (a, b) { return b.total - a.total; }).forEach(function (row) {
        html += "<li><b>" + esc(row.name) + "</b>: " + ltr(String(row.total)) + L(" من ", " of ") + ltr(String(r.max)) + " (" + ltr(pct(row.pct)) + ")";
        if (row.stopped) html += " · <span class=\"bad\">" + L("أوقفه فحص الإيقاف", "stopped by the stop check") + "</span>";
        if (row.shape) html += L(" · الأنسب: ", " · best fit: ") + (EN ? T.SHAPES[row.shape].use_en : T.SHAPES[row.shape].use_ar);
        html += "</li>";
      });
      html += "</ul>";
      if (r.chosen === null) html += "<p class=\"bad\">" + L("كل المرشحين أوقفهم فحص الإيقاف. أعد تصميمهم أو ابحث عن مرشحين آخرين.", "Every candidate was stopped by the stop check. Redesign them or look for other candidates.") + "</p>";
      else {
        var c = r.rows[r.chosen];
        html += EN ? "<p><b>Chosen candidate:</b> " + esc(c.name) + ". <b>What to prove first:</b> \u201c" + names[c.weakest] + "\u201d, its weakest criterion. Gather evidence on it in the field before building anything.</p>"
                   : "<p><b>المرشح المختار:</b> " + esc(c.name) + ". <b>ما يجب إثباته أولاً:</b> «" + names[c.weakest] + "»، أضعف معاييره. اجمع عليه دليلاً من الميدان قبل أي بناء.</p>";
        if (!c.shape) html += "<p>" + L("حدّد شكل العمل لتعرف هل يحتاج وكيلاً أصلاً.", "Choose the shape of the work to see whether it needs an agent at all.") + "</p>";
        else if (c.shape === "fixed" || c.shape === "fixed-text") html += "<p>" + L("هذا العمل لا يحتاج وكيلاً على الأرجح. ابدأ بالأبسط: أرخص وأسرع وأقل إخفاقاً.", "This work probably does not need an agent. Start with the simplest option: cheaper, faster and less likely to fail.") + "</p>";
      }
      html += "<p class=\"fine\">" + L("الدرجات تقديرك أنت، والأداة تجمعها بالأوزان وتطبّق فحص الإيقاف فقط. الدرجة العالية بلا مقابلات ليست دليلاً.", "The scores are your own judgment; the tool only weights them and applies the stop check. A high score without interviews is not evidence.") + "</p>";
      return html;
    });
  })();

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // ---- 2. Cost per resolved task --------------------------------------------------------------------
  (function () {
    var form = $("cost");
    fields(form.querySelector(".in"), [
      ["c-calls", "استدعاءات النموذج في المحاولة", "model calls per attempt", 6], ["c-in", "رموز الإدخال في الاستدعاء", "input tokens per call", 2500],
      ["c-out", "رموز الإخراج في الاستدعاء", "output tokens per call", 300], ["c-inp", "سعر مليون رمز إدخال", "price per million input tokens", 11],
      ["c-outp", "سعر مليون رمز إخراج", "price per million output tokens", 45], ["c-tool", "تكلفة الأدوات والرسائل في المحاولة", "tool and messaging cost per attempt", 0.25],
      ["c-rr", "نسبة ما يراجعه موظف (0 إلى 1)", "share reviewed by a person", 0.10], ["c-rm", "دقائق المراجعة", "minutes per review", 2],
      ["c-mc", "تكلفة دقيقة الموظف", "cost of one staff minute", 0.75], ["c-sr", "نسبة النجاح (0 إلى 1)", "share of attempts resolved", 0.85],
      ["c-er", "نسبة التصعيد إلى موظف (0 إلى 1)", "share escalated to a person", 0.15], ["c-ec", "تكلفة التصعيد الواحد", "cost of one escalation", 3],
      ["c-price", "سعر المهمة المنجزة", "price per resolved task", 4], ["c-vol", "المهام المنجزة شهرياً (اختياري)", "resolved tasks per month", null, "any", "0"]]);
    wire(form, function () {
      var p = { calls: num("c-calls"), in_tokens: num("c-in"), out_tokens: num("c-out"), in_price: num("c-inp"), out_price: num("c-outp"),
                tool_cost: num("c-tool"), review_rate: num("c-rr"), review_minutes: num("c-rm"), minute_cost: num("c-mc"),
                success_rate: num("c-sr"), escalation_rate: num("c-er"), escalation_cost: num("c-ec"), price: num("c-price") };
      var r = T.costPerResolvedTask(p), vol = num("c-vol") || 0;
      var html = "<table class=\"res\"><tr><th>" + L("تكلفة النموذج في المحاولة", "Model cost per attempt") + "</th><td>" + ltr(n2.format(r.model_cost)) + "</td></tr>" +
        "<tr><th>" + L("تكلفة المراجعة في المحاولة", "Review cost per attempt") + "</th><td>" + ltr(n2.format(r.review_cost)) + "</td></tr>" +
        "<tr><th>" + L("تكلفة المحاولة", "Cost per attempt") + "</th><td>" + ltr(n2.format(r.cost_per_attempt)) + "</td></tr>" +
        "<tr class=\"key\"><th>" + L("تكلفة المهمة المنجزة", "Cost per resolved task") + "</th><td>" + ltr(n2.format(r.cost_per_resolved)) + "</td></tr>" +
        "<tr><th>" + L("الهامش في المهمة", "Margin per task") + "</th><td>" + ltr(n2.format(r.margin) + " (" + pct(r.margin_pct) + ")") + "</td></tr>";
      if (vol) html += "<tr><th>" + L("الهامش الشهري", "Monthly margin") + "</th><td>" + ltr(n0.format(r.margin * vol)) + "</td></tr>";
      html += "</table>";
      if (r.margin <= 0) html += "<p class=\"bad\">" + L("كل مهمة منجزة تخسر مالاً بهذه المدخلات.", "Every resolved task loses money with these inputs.") + "</p>";
      html += "<p class=\"fine\">" + L("حساسية النتيجة لنسبة النجاح (التصعيد = 1 − النجاح):", "Sensitivity to the success rate (escalation = 1 − success):") + "</p><table class=\"res small\"><tr><th>" + L("النجاح", "Success") + "</th><th>" + L("تكلفة المهمة المنجزة", "Cost per resolved task") + "</th><th>" + L("الهامش", "Margin") + "</th></tr>";
      T.costSensitivity(p).forEach(function (s) {
        html += "<tr><td>" + ltr(pct(s.success_rate * 100)) + "</td><td>" + ltr(n2.format(s.cost_per_resolved)) + "</td><td>" + ltr(n2.format(s.margin) + " (" + pct(s.margin_pct) + ")") + "</td></tr>";
      });
      return html + "</table>";
    });
  })();

  // ---- 3. Customer return ---------------------------------------------------------------------------
  (function () {
    var form = $("return");
    fields(form.querySelector(".in"), [
      ["b-tasks", "مهام العميل شهرياً", "tasks per month", 1500], ["b-min", "دقائق الموظف للمهمة اليوم (مَقيسة)", "staff minutes per task today", 3],
      ["b-mc", "تكلفة دقيقة الموظف عند العميل", "the customer's cost of a staff minute", 0.60], ["b-fee", "ما يدفعه لك العميل شهرياً", "your monthly fee", 1500],
      ["b-ret", "مهام تعود إلى موظفيه شهرياً", "tasks that come back to the staff", 120], ["b-retm", "دقائق المهمة العائدة (فارغ = مثل اليوم)", "minutes per returned task", null, "any", "="],
      ["b-app", "ردود يعتمدها موظفوه شهرياً", "replies the staff approve", 0], ["b-appm", "دقائق الاعتماد الواحد", "minutes per approval", 0],
      ["b-setup", "تكلفة لمرة واحدة على العميل", "one-off cost to the customer", 0]]);
    wire(form, function () {
      var r = T.buyerReturn({ tasks: num("b-tasks"), minutes_per_task: num("b-min"), minute_cost: num("b-mc"), fee: num("b-fee"),
                              returned_tasks: num("b-ret"), returned_minutes: num("b-retm"), approvals: num("b-app"),
                              approval_minutes: num("b-appm"), setup: num("b-setup") });
      var html = "<table class=\"res\"><tr><th>" + L("تكلفة المهمة على العميل اليوم", "The customer's monthly cost today") + "</th><td>" + ltr(n0.format(r.cost_today)) + "</td></tr>" +
        "<tr><th>" + L("ما يبقى على موظفيه", "What stays with the staff") + "</th><td>" + ltr(n0.format(r.left_with_staff)) + "</td></tr>" +
        "<tr><th>" + L("تكلفته مع خدمتك", "The cost with your service") + "</th><td>" + ltr(n0.format(r.cost_with_service)) + "</td></tr>" +
        "<tr><th>" + L("الوفر الظاهر", "Apparent saving") + "</th><td>" + ltr(n0.format(r.apparent_saving) + " (" + pct(r.apparent_pct) + ")") + "</td></tr>" +
        "<tr class=\"key\"><th>" + L("الوفر الحقيقي", "Real saving") + "</th><td>" + ltr(n0.format(r.real_saving) + " (" + pct(r.real_pct) + ")") + "</td></tr>";
      if (r.payback_months !== null) html += "<tr><th>" + L("الاسترداد", "Payback") + "</th><td>" + ltr(n1.format(r.payback_months)) + L(" شهر", " months") + "</td></tr>";
      html += EN ? "</table><p>Staff minutes left each month: " + ltr(n0.format(r.staff_minutes_left)) + "; the saving falls to zero at " + ltr(n0.format(r.break_even_staff_minutes)) + " minutes.</p>"
                 : "</table><p>دقائق الموظفين الباقية شهرياً: " + ltr(n0.format(r.staff_minutes_left)) + "، والوفر يصل إلى الصفر عند " + ltr(n0.format(r.break_even_staff_minutes)) + " دقيقة.</p>";
      if (r.real_saving <= 0) html += "<p class=\"bad\">" + L("بهذه الأرقام لا توفّر الخدمة شيئاً للعميل.", "With these numbers the service saves the customer nothing.") + "</p>";
      return html + "<p class=\"fine\">" + L("القيم الافتراضية هي المتجر المختلق في المثال المحلول للمقرر 3، لا متوسطات سوق. ضع أرقام عميلك المرصودة.", "The defaults are the invented store from the Course 3 worked example, not market averages. Use your customer's observed numbers.") + "</p>";
    });
  })();

  // ---- 4. First customers funnel ---------------------------------------------------------------------
  (function () {
    var en = { contacted: "contacted", replied: "replied", meetings: "meetings", offers: "pilot offers", pilots: "pilots started", paying: "paying" };
    var form = $("funnel"), labels = EN ? en : { contacted: "تواصلت", replied: "ردّوا", meetings: "لقاءات", offers: "عروض تجربة", pilots: "تجارب بدأت", paying: "يدفعون" };
    var defaults = { contacted: 40, replied: 18, meetings: 10, offers: 6, pilots: 3, paying: 2 };
    fields(form.querySelector(".in"), T.STEPS.map(function (s) { return ["f-" + s, labels[s], en[s], defaults[s], "1"]; }).concat([["f-target", "عدد العملاء الدافعين الذي تستهدفه", "paying customers you aim for", 10, "1"]]));
    var arrow = EN ? " → " : " ← ";
    wire(form, function () {
      var counts = {}; T.STEPS.forEach(function (s) { counts[s] = num("f-" + s); });
      var r = T.funnel(counts, num("f-target"));
      var html = "<table class=\"res\">";
      r.rates.forEach(function (x) { html += "<tr><th>" + labels[x.from] + arrow + labels[x.to] + "</th><td>" + ltr(x.rate === null ? "—" : pct(x.rate * 100)) + "</td></tr>"; });
      html += "<tr class=\"key\"><th>" + L("من التواصل إلى الدفع", "Contact to paying") + "</th><td>" + ltr(pct(r.overall * 100, 1)) + "</td></tr></table>";
      html += "<p><b>" + L("أضعف خطوة:", "Weakest step:") + "</b> " + labels[r.weakest.from] + arrow + labels[r.weakest.to] + L(". اعمل عليها قبل أن تزيد عدد من تتواصل معهم.", ". Work on it before contacting more people.") + "</p>";
      html += r.contacts_needed === null ? "<p class=\"bad\">" + L("لا أحد يدفع بعد، فلا يمكن حساب ما يلزم للوصول إلى هدفك.", "No one is paying yet, so what it takes to reach your target cannot be worked out.") + "</p>"
        : "<p>" + L("بمعدلاتك الحالية تحتاج إلى التواصل مع ", "At your current rates you need to contact ") + ltr(n0.format(r.contacts_needed)) + L(" جهة لتصل إلى هدفك.", " organizations to reach your target.") + "</p>";
      return html + "<p class=\"fine\">" + L("الأعداد الصغيرة تعطي معدلات تقريبية: عاملها رقماً للتخطيط لا للتنبؤ.", "Small numbers give rough rates: treat them as a planning figure, not a forecast.") + "</p>";
    });
  })();

  // ---- 5. Dilution ---------------------------------------------------------------------------------
  (function () {
    var form = $("dilution"), box = form.querySelector(".in");
    fields(box, [["d-founders", "حصة المؤسسين قبل أول جولة (0 إلى 1)", "founders' share before the first round", 1]]);
    var list = el("div", { "class": "rounds" }); box.appendChild(list);
    function addRound(inv, pre, pool) {
      var row = el("fieldset", { "class": "round" }), k = list.children.length + 1;
      row.appendChild(el("legend", {}, L("الجولة ", "Round ") + k));
      [["inv", "الاستثمار", "investment", inv], ["pre", "التقييم قبل الاستثمار", "pre-money", pre], ["pool", "مجمع خيارات قبل الجولة (0 إلى 1)", "option pool", pool]].forEach(function (f) {
        var lab = el("label"); lab.appendChild(el("span", {}, EN ? enLabel(f[1], f[2]) : f[1])); if (!EN) lab.appendChild(el("small", { lang: "en", dir: "ltr" }, f[2]));
        lab.appendChild(el("input", { type: "number", step: "any", value: String(f[3]), "data-k": f[0], dir: "ltr" })); row.appendChild(lab);
      });
      list.appendChild(row);
    }
    addRound(2000000, 8000000, 0); addRound(8000000, 32000000, 0.10);
    var buttons = el("p", { "class": "btns" }), add = el("button", { type: "button" }, L("أضف جولة", "Add a round")), del = el("button", { type: "button" }, L("احذف آخر جولة", "Remove the last round"));
    add.addEventListener("click", function () { if (list.children.length < 6) { addRound(1000000, 4000000, 0); form.dispatchEvent(new Event("input")); } });
    del.addEventListener("click", function () { if (list.children.length > 1) { list.removeChild(list.lastChild); form.dispatchEvent(new Event("input")); } });
    buttons.appendChild(add); buttons.appendChild(del); box.appendChild(buttons);
    wire(form, function () {
      var rounds = Array.prototype.map.call(list.children, function (row) {
        var v = function (k) { return Number(row.querySelector('[data-k="' + k + '"]').value || 0); };
        return { investment: v("inv"), pre_money: v("pre"), pool: v("pool") };
      });
      var rows = T.dilution(num("d-founders"), rounds);
      var html = "<table class=\"res small\"><tr><th>" + L("الجولة", "Round") + "</th><th>" + L("التقييم بعد الاستثمار", "Post-money") + "</th><th>" + L("حصة المستثمرين الجدد", "New investors' share") + "</th><th>" + L("حصة المؤسسين بعدها", "Founders after") + "</th></tr>";
      rows.forEach(function (r) { html += "<tr><td>" + ltr(String(r.round)) + "</td><td>" + ltr(n0.format(r.post_money)) + "</td><td>" + ltr(pct(r.investor_share * 100, 1)) + "</td><td>" + ltr(pct(r.founders_after * 100, 1)) + "</td></tr>"; });
      var last = rows[rows.length - 1];
      html += EN ? "</table><p>Founders' share after the rounds: " + ltr(pct(last.founders_after * 100, 1)) + ", worth " + ltr(n0.format(last.founders_value)) + " on paper at the last valuation.</p>"
                 : "</table><p>حصة المؤسسين بعد الجولات: " + ltr(pct(last.founders_after * 100, 1)) + "، وقيمتها الورقية " + ltr(n0.format(last.founders_value)) + " بآخر تقييم.</p>";
      return html + "<p class=\"fine\">" + L("حساب فقط: لا نصيحة في التقييم، ولا شروط أدوات التمويل (السندات القابلة للتحويل وحقوق الأفضلية). اعرض أي ورقة شروط حقيقية على محامٍ مرخّص.", "Arithmetic only: no valuation advice, and no instrument terms (convertible notes, preference rights). Show any real term sheet to a licensed lawyer.") + "</p>";
    });
  })();

  // The forms are built after load, so a link to one tool (tools.html#cost) lands on it only once they exist.
  function land() { var target = location.hash && document.getElementById(location.hash.slice(1)); if (target) target.scrollIntoView(); }
  land();
  window.addEventListener("load", land);  // again once fonts and layout have settled
})();
