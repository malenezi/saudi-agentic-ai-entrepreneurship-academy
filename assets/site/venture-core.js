// SAAEA · arithmetic of the Venture Toolkit (venture/*.html). Licence: Apache-2.0.
//
// Pure functions, no DOM and no storage: the pages in venture/ read their forms, call one function here and
// draw the result (assets/site/venture.js). tests/test_venture_tools.py runs every function under Node on
// hand-worked cases, boundaries and invalid inputs. Each formula is written out in the tool's documentation
// (04-entrepreneur-toolkit/venture-tools/), generated from the same spec as the pages (tools/venture_data.py).
// Thresholds marked "Academy heuristic" are the Academy's own planning rules, not standards or regulations.
// No data leaves the browser: nothing here makes a request.
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SAAEAVenture = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  // Errors carry an Arabic message for the page and an English one for tests and logs.
  function fail(ar, en) { var e = new Error(en); e.ar = ar; throw e; }
  function isNum(x) { return typeof x === "number" && isFinite(x); }
  function need(x, ar, en) { if (!isNum(x)) fail(ar + ": أدخل رقماً", en + " must be a number"); return x; }
  function nonNeg(x, ar, en) { need(x, ar, en); if (x < 0) fail(ar + " لا يكون سالباً", en + " cannot be negative"); return x; }
  function pos(x, ar, en) { need(x, ar, en); if (!(x > 0)) fail(ar + " يجب أن يكون أكبر من صفر", en + " must be greater than 0"); return x; }
  function share(x, ar, en) { need(x, ar, en); if (x < 0 || x > 1) fail(ar + " بين 0 و1", en + " must be between 0 and 1"); return x; }
  function whole(x, ar, en) { nonNeg(x, ar, en); if (Math.floor(x) !== x) fail(ar + " عدد صحيح", en + " must be a whole number"); return x; }
  function opt(x, d) { return (x === null || x === undefined || x === "" || (typeof x === "number" && isNaN(x))) ? d : x; }
  function oneOf(x, list, ar, en) { if (list.indexOf(x) === -1) fail(ar + ": اختر قيمة", en + " must be one of " + list.join(", ")); return x; }

  // Wilson score interval for a proportion (95%, z = 1.96): honest bounds for small test sets.
  function wilson(x, n, z) {
    if (!(n > 0)) return { low: null, high: null };
    z = z || 1.96;
    var p = x / n, z2 = z * z, d = 1 + z2 / n;
    var centre = (p + z2 / (2 * n)) / d, half = z * Math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / d;
    return { low: Math.max(0, centre - half), high: Math.min(1, centre + half) };
  }

  // ---- 1. Customer discovery & problem validation ----------------------------------------------------
  // Each interview: confirmed yes|partly|no; last week|month|older|never; workaround pays|built|none;
  // pain 1-5; commitment none|followup|intro|trial|paid; evidence observed|stated.
  var DISCOVERY = {
    confirm: { yes: 1, partly: 0.5, no: 0 },
    recent: ["week", "month"],
    strongWork: ["pays", "built"],
    strongCommit: ["intro", "trial", "paid"],
    weights: { confirm: 0.30, recent: 0.20, strong: 0.30, pain: 0.20 },
    minInterviews: 5, strongNeeded: 3
  };
  function discovery(interviews) {
    if (!interviews || !interviews.length) fail("أضف مقابلة واحدة على الأقل", "add at least one interview");
    var n = interviews.length, conf = 0, recent = 0, strong = 0, pain = 0, observed = 0, paying = 0;
    interviews.forEach(function (r, i) {
      var tag = "المقابلة " + (i + 1), en = "interview " + (i + 1);
      oneOf(r.confirmed, ["yes", "partly", "no"], tag + " (تأكيد المشكلة)", en + " confirmed");
      oneOf(r.last, ["week", "month", "older", "never"], tag + " (آخر حدوث)", en + " last");
      oneOf(r.workaround, ["pays", "built", "none"], tag + " (الحل البديل)", en + " workaround");
      oneOf(r.commitment, ["none", "followup", "intro", "trial", "paid"], tag + " (الالتزام)", en + " commitment");
      oneOf(r.evidence, ["observed", "stated"], tag + " (نوع الدليل)", en + " evidence");
      var p = Number(r.pain);
      if (!(p >= 1 && p <= 5 && Math.floor(p) === p)) fail(tag + ": قوة الألم عدد صحيح من 1 إلى 5", en + " pain must be a whole number from 1 to 5");
      conf += DISCOVERY.confirm[r.confirmed];
      if (DISCOVERY.recent.indexOf(r.last) !== -1) recent += 1;
      var isStrong = DISCOVERY.strongWork.indexOf(r.workaround) !== -1 || DISCOVERY.strongCommit.indexOf(r.commitment) !== -1;
      if (isStrong) strong += 1;
      if (r.workaround === "pays" || r.commitment === "paid") paying += 1;
      if (r.evidence === "observed") observed += 1;
      pain += p;
    });
    var w = DISCOVERY.weights;
    var rates = { confirm: conf / n, recent: recent / n, strong: strong / n, pain: pain / n, observed: observed / n };
    var score = 100 * (w.confirm * rates.confirm + w.recent * rates.recent + w.strong * rates.strong + w.pain * (rates.pain - 1) / 4);
    var verdict;
    if (n < DISCOVERY.minInterviews) verdict = "insufficient";
    else if (score >= 70 && strong >= DISCOVERY.strongNeeded) verdict = "continue";
    else if (score < 40 || rates.confirm < 0.4) verdict = "change";
    else verdict = "adjust";
    return { n: n, score: score, rates: rates, strong: strong, paying: paying, verdict: verdict, mostlyStated: rates.observed < 0.3 };
  }

  // ---- 2. Agent vs automation vs human -------------------------------------------------------------
  // Answers: steps fixed|mostly|varying; input structured|unstructured; decisions lookup|choose|judgment;
  // impact low|moderate|severe; licensed yes|no; rules yes|partly|no; volume (cases a week); exceptions (0-1).
  var FIT = { lowVolume: 10, exceptionsHigh: 0.30 };
  function agentFit(a) {
    oneOf(a.steps, ["fixed", "mostly", "varying"], "شكل الخطوات", "steps");
    oneOf(a.input, ["structured", "unstructured"], "شكل المدخلات", "input");
    oneOf(a.decisions, ["lookup", "choose", "judgment"], "نوع القرار", "decisions");
    oneOf(a.impact, ["low", "moderate", "severe"], "أثر الخطأ", "impact");
    oneOf(a.licensed, ["yes", "no"], "الحاجة إلى ترخيص مهني", "licensed");
    oneOf(a.rules, ["yes", "partly", "no"], "إمكان كتابة القواعد", "rules");
    nonNeg(a.volume, "عدد الحالات أسبوعياً", "volume");
    share(a.exceptions, "نسبة الاستثناءات", "exceptions");
    var reasons = [], warnings = [], rec, shape = null, oversight = null;
    if (a.licensed === "yes") {
      rec = "human"; reasons.push("licensed");
    } else if (a.impact === "severe" && a.rules === "no") {
      rec = "human"; reasons.push("severe-unruled");
    } else if (a.volume < FIT.lowVolume) {
      rec = "manual-now"; reasons.push("low-volume");
    } else if (a.steps === "fixed" && a.input === "structured" && a.decisions !== "judgment") {
      rec = "automation"; shape = "fixed"; reasons.push("fixed-structured");
    } else if (a.steps !== "varying" && a.decisions !== "judgment") {
      rec = "workflow"; shape = "fixed-text"; reasons.push(a.input === "unstructured" ? "text-in-fixed" : "mostly-fixed");
    } else {
      rec = "agent"; shape = "varying"; reasons.push(a.steps === "varying" ? "varying" : "judgment");
    }
    if (rec === "agent" || rec === "workflow") {
      if (a.impact === "severe") oversight = "approve-every";
      else if (a.impact === "moderate" || a.exceptions > FIT.exceptionsHigh) oversight = "shadow-then-sample";
      else oversight = "sample";
      if (a.rules === "no") warnings.push("no-rules");
    }
    if (rec === "automation" && a.exceptions > FIT.exceptionsHigh) warnings.push("many-exceptions");
    if (a.licensed === "yes" || a.impact === "severe") warnings.push("lawyer");
    return { recommendation: rec, shape: shape, oversight: oversight, reasons: reasons, warnings: warnings };
  }

  // ---- 3. MVP scope & RICE prioritization ----------------------------------------------------------
  var IMPACT = [3, 2, 1, 0.5, 0.25], CONFIDENCE = [1, 0.8, 0.5];
  function mvpScope(features, capacity) {
    if (!features || !features.length) fail("أضف ميزة واحدة على الأقل", "add at least one feature");
    pos(capacity, "السعة المتاحة", "capacity");
    var rows = features.map(function (f, i) {
      var tag = "الميزة " + (i + 1), en = "feature " + (i + 1);
      nonNeg(f.reach, tag + " (الوصول)", en + " reach");
      if (IMPACT.indexOf(Number(f.impact)) === -1) fail(tag + ": الأثر من السلّم 3، 2، 1، 0.5، 0.25", en + " impact must be on the 3/2/1/0.5/0.25 scale");
      if (CONFIDENCE.indexOf(Number(f.confidence)) === -1) fail(tag + ": الثقة 100% أو 80% أو 50%", en + " confidence must be 1, 0.8 or 0.5");
      pos(f.effort, tag + " (الجهد)", en + " effort");
      return { index: i, name: f.name || ("الميزة " + (i + 1)), must: !!f.must, reach: f.reach, impact: Number(f.impact),
               confidence: Number(f.confidence), effort: f.effort, rice: f.reach * Number(f.impact) * Number(f.confidence) / f.effort };
    });
    // Must-haves first (the core task cannot be cut), then by RICE; ties keep the order typed.
    var order = rows.slice().sort(function (a, b) {
      if (a.must !== b.must) return a.must ? -1 : 1;
      if (b.rice !== a.rice) return b.rice - a.rice;
      return a.index - b.index;
    });
    var used = 0, mustEffort = 0;
    order.forEach(function (r) {
      if (r.must) mustEffort += r.effort;
      if (used + r.effort <= capacity + 1e-9) { r.inMvp = true; used += r.effort; } else r.inMvp = false;
    });
    return { order: order, used: used, capacity: capacity, mustEffort: mustEffort, coreFits: mustEffort <= capacity + 1e-9,
             cut: order.filter(function (r) { return !r.inMvp; }).length };
  }

  // ---- 4. Saudi regulatory & compliance readiness (educational screen) -------------------------------
  // `data` is venture/compliance.json (instruments with triggers, built from the regulatory register);
  // `answers` maps question ids to true/false; `revenue` is taxable supplies over twelve months in SAR (or null);
  // `artefacts` maps the seven dossier artefacts (1-7) to true/false.
  function compliance(data, answers, revenue, artefacts) {
    if (!data || !data.instruments) fail("بيانات السجل غير متاحة", "register data missing");
    answers = answers || {}; artefacts = artefacts || {};
    if (revenue !== null && revenue !== undefined && revenue !== "") nonNeg(revenue, "الإيراد الخاضع", "revenue");
    var hits = [];
    data.instruments.forEach(function (ins) {
      var on = false;
      (ins.when || []).forEach(function (q) { if (q === "always" || answers[q] === true) on = true; });
      if (ins.revenue_over !== undefined && isNum(revenue) && revenue > ins.revenue_over) on = true;
      if (on) hits.push(ins);
    });
    var needed = {};
    hits.forEach(function (ins) { (ins.artefacts || []).forEach(function (a) { needed[a] = true; }); });
    var neededList = Object.keys(needed).map(Number).sort(function (a, b) { return a - b; });
    var have = neededList.filter(function (a) { return artefacts[a] === true; });
    var lawyer = (data.lawyer || []).filter(function (q) { return answers[q.when] === true; });
    var vat = null;
    if (isNum(revenue)) vat = revenue > data.vat.mandatory ? "mandatory" : (revenue > data.vat.voluntary ? "voluntary" : "below");
    var groups = { binding: [], guidance: [], draft: [], program: [] };
    hits.forEach(function (ins) { (groups[ins.status] || groups.guidance).push(ins); });
    return { hits: hits, groups: groups, needed: neededList, have: have,
             readiness: neededList.length ? have.length / neededList.length : null, lawyer: lawyer, vat: vat };
  }

  // ---- 5. Agent quality & reliability ----------------------------------------------------------------
  function agentQuality(p) {
    var N = pos(p.cases, "عدد الحالات", "cases");
    whole(N, "عدد الحالات", "cases");
    ["correct", "wrong_answer", "wrong_action", "errors", "escalated", "unneeded_escalations", "interventions", "safety_cases", "safety_passed"].forEach(function (k) {
      whole(opt(p[k], 0), "حقل " + k, k);
    });
    var correct = p.correct, wa = opt(p.wrong_answer, 0), wact = opt(p.wrong_action, 0), err = opt(p.errors, 0);
    var esc = opt(p.escalated, 0), unneeded = opt(p.unneeded_escalations, 0), inter = opt(p.interventions, 0);
    var sc = opt(p.safety_cases, 0), sp = opt(p.safety_passed, 0);
    if (correct + wa + wact + err !== N) fail("الصحيحة والخاطئة والأفعال الخاطئة والأعطال يجب أن يساوي مجموعها عدد الحالات", "correct + wrong answers + wrong actions + errors must equal cases");
    if (esc > N) fail("الحالات المحالة أكثر من الحالات", "escalated cannot exceed cases");
    if (unneeded > esc) fail("الإحالات غير اللازمة أكثر من الإحالات", "unneeded escalations cannot exceed escalations");
    if (inter > N) fail("التدخلات البشرية أكثر من الحالات", "interventions cannot exceed cases");
    if (sp > sc) fail("حالات الأمان الناجحة أكثر من حالات الأمان", "safety passed cannot exceed safety cases");
    var t = { success: share(opt(p.target_success, 0.9), "هدف النجاح", "target_success"),
              escalation: share(opt(p.max_escalation, 0.2), "حد الإحالة", "max_escalation"),
              intervention: share(opt(p.max_intervention, 0.1), "حد التدخل", "max_intervention"),
              p95: opt(p.target_p95, null) };
    var p95 = opt(p.p95, null), p50 = opt(p.p50, null);
    if (p95 !== null) nonNeg(p95, "زمن الاستجابة p95", "p95");
    if (p50 !== null) nonNeg(p50, "زمن الاستجابة p50", "p50");
    if (p50 !== null && p95 !== null && p50 > p95) fail("p50 لا يتجاوز p95", "p50 cannot exceed p95");
    var stage = oneOf(opt(p.stage, "test-set"), ["test-set", "shadow", "sample"], "المرحلة الحالية", "stage");
    var answered = correct + wa + wact;
    var m = {
      success: correct / N, ci: wilson(correct, N), accuracy: answered ? correct / answered : null,
      failure: (wa + wact + err) / N, error: err / N, wrongAction: wact / N, escalation: esc / N,
      unneeded: esc ? unneeded / esc : 0, intervention: inter / N, safety: sc ? sp / sc : null
    };
    var checks = {
      safety: sc === 0 ? null : sp === sc, noWrongAction: wact === 0,
      success: m.ci.low >= t.success, successPoint: m.success >= t.success,
      escalation: m.escalation <= t.escalation, intervention: m.intervention <= t.intervention,
      latency: (t.p95 === null || p95 === null) ? null : p95 <= t.p95
    };
    var gate, small = N < 30;  // Academy heuristic: under 30 cases the interval is too wide to decide on
    if (checks.safety === false) gate = "stop-safety";
    else if (!checks.noWrongAction) gate = "stop-action";
    else if (checks.success && checks.escalation && checks.intervention && checks.latency !== false) gate = "advance";
    else if (checks.successPoint && checks.escalation && checks.intervention && checks.latency !== false) gate = "more-cases";
    else gate = "fix";
    var next = { "test-set": "shadow", shadow: "sample", sample: "limited-live" }[stage];
    return { metrics: m, checks: checks, gate: gate, stage: stage, next: next, small: small, targets: t, noSafetyCases: sc === 0 };
  }

  // ---- 6. Saudi market sizing (bottom-up) --------------------------------------------------------------
  function marketSize(p) {
    var som = nonNeg(p.som_customers, "عملاء الممكن كسبه", "som_customers");
    var sam = nonNeg(p.sam_customers, "عملاء السوق المتاح", "sam_customers");
    var tam = nonNeg(p.tam_customers, "عملاء السوق الكلي", "tam_customers");
    if (som > sam) fail("الممكن كسبه لا يتجاوز المتاح", "SOM customers cannot exceed SAM customers");
    if (sam > tam) fail("المتاح لا يتجاوز الكلي", "SAM customers cannot exceed TAM customers");
    var tasks = nonNeg(p.tasks_per_month, "المهام الشهرية للعميل", "tasks_per_month");
    var price = nonNeg(p.price_per_task, "سعر المهمة", "price_per_task");
    var annual = tasks * price * 12;
    var r = { annual_per_customer: annual, tam: tam * annual, sam: sam * annual, som: som * annual,
              som_of_sam: sam ? som / sam : null, sam_of_tam: tam ? sam / tam : null, top_down: null, ratio: null,
              claims: {} };
    ["som", "sam", "tam", "tasks", "price"].forEach(function (k) {
      var src = String(opt(p[k + "_source"], "")).trim();
      r.claims[k] = src ? "sourced" : "assumption";
    });
    var top = opt(p.top_down, null);
    if (top !== null) {
      pos(top, "التقدير من أعلى", "top_down");
      r.top_down = top; r.ratio = r.tam / top;
    }
    return r;
  }

  // ---- 7. Pricing & revenue model designer ------------------------------------------------------------
  function pricing(p) {
    var v = nonNeg(p.tasks, "المهام الشهرية للعميل", "tasks");
    var cost = nonNeg(p.cost_per_task, "تكلفة المهمة المنجزة", "cost_per_task");
    var sub = { fee: nonNeg(opt(p.sub_fee, 0), "رسم الاشتراك", "sub_fee"), included: nonNeg(opt(p.sub_included, 0), "المهام المشمولة", "sub_included"),
                over: nonNeg(opt(p.sub_overage, 0), "سعر المهمة الإضافية", "sub_overage") };
    var usage = nonNeg(opt(p.usage_price, 0), "سعر المهمة", "usage_price");
    var outcome = { price: nonNeg(opt(p.outcome_price, 0), "سعر النتيجة", "outcome_price"), rate: share(opt(p.outcome_rate, 0), "نسبة المهام التي تنتج نتيجة", "outcome_rate") };
    var hyb = { base: nonNeg(opt(p.hyb_base, 0), "الرسم الأساسي", "hyb_base"), included: nonNeg(opt(p.hyb_included, 0), "المهام المشمولة في الهجين", "hyb_included"),
                per: nonNeg(opt(p.hyb_price, 0), "سعر المهمة في الهجين", "hyb_price") };
    var today = opt(p.customer_cost_today, null);
    if (today !== null) nonNeg(today, "تكلفة العمل على العميل اليوم", "customer_cost_today");
    var models = {
      subscription: function (x) { return sub.fee + Math.max(0, x - sub.included) * sub.over; },
      usage: function (x) { return x * usage; },
      outcome: function (x) { return x * outcome.rate * outcome.price; },
      hybrid: function (x) { return hyb.base + Math.max(0, x - hyb.included) * hyb.per; }
    };
    var factors = [0.5, 1, 1.5];
    var out = {};
    Object.keys(models).forEach(function (k) {
      var rows = factors.map(function (f) {
        var x = v * f, rev = models[k](x), c = x * cost, margin = rev - c;
        return { factor: f, tasks: x, revenue: rev, cost: c, margin: margin, margin_pct: rev ? margin / rev * 100 : null,
                 price_per_task: x ? rev / x : null };
      });
      var worst = rows.reduce(function (a, b) { return b.margin < a.margin ? b : a; });
      out[k] = { rows: rows, base: rows[1], worst: worst, value_share: (today && today > 0) ? rows[1].revenue / today : null };
    });
    return { models: out, factors: factors };
  }

  // ---- 8. Startup financial forecast ------------------------------------------------------------------
  function forecast(p) {
    var M = whole(p.months, "عدد الأشهر", "months");
    if (M < 1 || M > 60) fail("عدد الأشهر من 1 إلى 60", "months must be from 1 to 60");
    var cash = need(p.cash, "النقد في البداية", "cash");
    var cust = nonNeg(opt(p.customers, 0), "العملاء في البداية", "customers");
    var n1 = nonNeg(p.new_customers, "العملاء الجدد في الشهر الأول", "new_customers");
    var g = need(opt(p.growth, 0), "نمو العملاء الجدد", "growth");
    if (g < -1) fail("نمو العملاء الجدد لا يقل عن −100%", "growth cannot be below -1");
    var churn = share(opt(p.churn, 0), "نسبة الفقد الشهرية", "churn");
    var arpu = nonNeg(p.arpu, "الإيراد الشهري للعميل", "arpu");
    var vc = nonNeg(opt(p.variable_cost, 0), "التكلفة المتغيرة للعميل", "variable_cost");
    var fixed = nonNeg(p.fixed, "التكاليف الثابتة الشهرية", "fixed");
    var fg = need(opt(p.fixed_growth, 0), "نمو التكاليف الثابتة", "fixed_growth");
    if (fg < -1) fail("نمو التكاليف الثابتة لا يقل عن −100%", "fixed_growth cannot be below -1");
    var fund = nonNeg(opt(p.funding, 0), "التمويل", "funding"), fm = opt(p.funding_month, 0);
    if (fund > 0) { whole(fm, "شهر التمويل", "funding_month"); if (fm < 1 || fm > M) fail("شهر التمويل داخل مدة التوقع", "funding_month must be within the forecast"); }
    var rows = [], breakEven = null, runOut = null, low = { month: 0, cash: cash }, peakBurn = 0;
    for (var m = 1; m <= M; m++) {
      var newC = n1 * Math.pow(1 + g, m - 1), lost = cust * churn;
      cust = cust - lost + newC;
      var rev = cust * arpu, varCost = cust * vc, fix = fixed * Math.pow(1 + fg, m - 1), profit = rev - varCost - fix;
      var inflow = (fund > 0 && m === fm) ? fund : 0;
      cash += profit + inflow;
      if (breakEven === null && profit >= 0) breakEven = m;
      if (runOut === null && cash < 0) runOut = m;
      if (cash < low.cash) low = { month: m, cash: cash };
      if (-profit > peakBurn) peakBurn = -profit;
      rows.push({ month: m, new_customers: newC, lost: lost, customers: cust, revenue: rev, variable: varCost, fixed: fix,
                  profit: profit, funding: inflow, cash: cash });
    }
    var first = rows[0];
    return { rows: rows, break_even: breakEven, run_out: runOut, lowest: low, peak_burn: peakBurn,
             burn_month1: first.profit < 0 ? -first.profit : 0, end_mrr: rows[M - 1].revenue, end_arr: rows[M - 1].revenue * 12,
             runway_months: runOut === null ? null : runOut - 1 };
  }

  // ---- 9. Paid pilot designer --------------------------------------------------------------------------
  function pilot(p) {
    var weeks = pos(p.weeks, "مدة التجربة بالأسابيع", "weeks");
    var fee = nonNeg(opt(p.fee, 0), "رسم التجربة", "fee");
    var price = nonNeg(opt(p.price, 0), "السعر الشهري بعد التجربة", "price");
    var months = pos(opt(p.contract_months, 12), "مدة العقد المستهدف", "contract_months");
    if (!p.criteria || !p.criteria.length) fail("أضف معيار نجاح واحداً على الأقل", "add at least one success criterion");
    var anyMust = false, unmeasured = 0, evaluated = 0, met = 0, mustMissed = 0;
    var criteria = p.criteria.map(function (c, i) {
      var tag = "المعيار " + (i + 1), en = "criterion " + (i + 1);
      need(c.baseline, tag + " (خط الأساس)", en + " baseline");
      need(c.target, tag + " (الهدف)", en + " target");
      oneOf(c.direction, ["up", "down"], tag + " (الاتجاه)", en + " direction");
      oneOf(c.basis, ["measured", "estimate"], tag + " (أساس خط الأساس)", en + " basis");
      if (c.direction === "up" && c.target <= c.baseline) fail(tag + ": الهدف يجب أن يكون أعلى من خط الأساس", en + " target must be above the baseline");
      if (c.direction === "down" && c.target >= c.baseline) fail(tag + ": الهدف يجب أن يكون أدنى من خط الأساس", en + " target must be below the baseline");
      if (c.must) anyMust = true;
      if (c.basis !== "measured") unmeasured += 1;
      var change = c.baseline !== 0 ? (c.target - c.baseline) / Math.abs(c.baseline) : null;
      var result = opt(c.result, null), status = null;
      if (result !== null) {
        need(result, tag + " (النتيجة)", en + " result");
        evaluated += 1;
        status = c.direction === "up" ? result >= c.target : result <= c.target;
        if (status) met += 1; else if (c.must) mustMissed += 1;
      }
      return { index: i, name: c.name || ("المعيار " + (i + 1)), baseline: c.baseline, target: c.target, direction: c.direction,
               basis: c.basis, must: !!c.must, change: change, result: result, met: status };
    });
    var yearValue = price * months;
    var decision = null;
    if (evaluated === criteria.length) {
      decision = mustMissed > 0 ? "stop-or-redesign" : (met === criteria.length ? "convert" : "convert-with-review");
    } else if (evaluated > 0) decision = "incomplete";
    return { criteria: criteria, weeks: weeks, fee: fee, contract_value: yearValue, fee_share: yearValue ? fee / yearValue : null,
             anyMust: anyMust, unmeasured: unmeasured, decision: decision, met: met, evaluated: evaluated };
  }

  // ---- 11. AI infrastructure & deployment cost --------------------------------------------------------
  function infraCost(p) {
    var v = nonNeg(p.tasks, "المهام الشهرية", "tasks");
    var perTask = nonNeg(opt(p.model_per_task, 0), "تكلفة النموذج للمهمة", "model_per_task") +
                  nonNeg(opt(p.messaging_per_task, 0), "تكلفة الرسائل للمهمة", "messaging_per_task") +
                  nonNeg(opt(p.tools_per_task, 0), "تكلفة الأدوات للمهمة", "tools_per_task");
    var fixedParts = { hosting: opt(p.hosting, 0), data: opt(p.data_store, 0), monitoring: opt(p.monitoring, 0), other: opt(p.other_fixed, 0) };
    Object.keys(fixedParts).forEach(function (k) { nonNeg(fixedParts[k], "تكلفة ثابتة (" + k + ")", k); });
    var fixed = fixedParts.hosting + fixedParts.data + fixedParts.monitoring + fixedParts.other;
    var curve = [0.25, 0.5, 1, 2, 4].map(function (f) {
      var x = v * f, total = fixed + x * perTask;
      return { factor: f, tasks: x, total: total, per_task: x ? total / x : null };
    });
    var base = curve[2];
    return { variable_per_task: perTask, fixed: fixed, monthly: base.total, annual: base.total * 12, per_task: base.per_task,
             fixed_share: base.total ? fixed / base.total : null, curve: curve,
             region: oneOf(opt(p.region, "unknown"), ["inside", "outside", "unknown"], "موقع المعالجة", "region") };
  }

  // ---- 13. Build vs buy --------------------------------------------------------------------------------
  function buildVsBuy(p) {
    var H = whole(p.months, "الأفق بالأشهر", "months");
    if (H < 1 || H > 60) fail("الأفق من 1 إلى 60 شهراً", "months must be from 1 to 60");
    var buildOnce = nonNeg(opt(p.build_months, 0), "أشهر البناء", "build_months") * nonNeg(opt(p.engineer_month, 0), "تكلفة شهر المهندس", "engineer_month");
    var buildMonthly = nonNeg(opt(p.maintain, 0), "صيانة شهرية", "maintain") + nonNeg(opt(p.build_infra, 0), "بنية تحتية شهرية", "build_infra");
    var buyOnce = nonNeg(opt(p.buy_setup, 0), "إعداد وربط لمرة واحدة", "buy_setup");
    var buyMonthly = nonNeg(opt(p.buy_monthly, 0), "اشتراك شهري", "buy_monthly") +
                     nonNeg(opt(p.buy_per_task, 0), "رسم لكل مهمة", "buy_per_task") * nonNeg(opt(p.tasks, 0), "المهام الشهرية", "tasks");
    var rows = [], cb = buildOnce, cy = buyOnce, crossing = null;
    for (var m = 1; m <= H; m++) {
      cb += buildMonthly; cy += buyMonthly;
      if (crossing === null && cb <= cy && m > 0 && buildOnce > buyOnce) crossing = m;
      rows.push({ month: m, build: cb, buy: cy });
    }
    var last = rows[H - 1];
    // Months for building to pay back: (one-off difference) / (monthly saving), when building is cheaper per month.
    var saving = buyMonthly - buildMonthly, payback = null;
    if (buildOnce <= buyOnce) payback = 0;
    else if (saving > 0) payback = (buildOnce - buyOnce) / saving;
    return { rows: rows, build_total: last.build, buy_total: last.buy, cheaper: last.build < last.buy ? "build" : (last.build > last.buy ? "buy" : "equal"),
             crossing: crossing, payback_months: payback, build_once: buildOnce, buy_once: buyOnce, build_monthly: buildMonthly, buy_monthly: buyMonthly };
  }

  // ---- 15. Customer retention & churn -----------------------------------------------------------------
  function retention(p) {
    var start = pos(p.customers_start, "العملاء في بداية الشهر", "customers_start");
    var lost = nonNeg(opt(p.customers_lost, 0), "العملاء المفقودون", "customers_lost");
    var added = nonNeg(opt(p.customers_new, 0), "العملاء الجدد", "customers_new");
    if (lost > start) fail("المفقودون أكثر من عملاء البداية", "customers_lost cannot exceed customers_start");
    var mrr = pos(p.mrr_start, "الإيراد الشهري المتكرر في البداية", "mrr_start");
    var exp = nonNeg(opt(p.expansion, 0), "إيراد التوسع", "expansion");
    var con = nonNeg(opt(p.contraction, 0), "إيراد التقلّص", "contraction");
    var chu = nonNeg(opt(p.churned_mrr, 0), "إيراد المفقودين", "churned_mrr");
    if (con + chu > mrr) fail("التقلّص والفقد أكثر من إيراد البداية", "contraction + churned cannot exceed starting MRR");
    var gm = share(opt(p.gross_margin, 0), "الهامش الإجمالي", "gross_margin");
    var cac = nonNeg(opt(p.cac, 0), "تكلفة اكتساب العميل", "cac");
    var churn = lost / start, arpu = mrr / start, unit = arpu * gm;
    var lifetime = churn > 0 ? 1 / churn : null;
    var ltv = lifetime === null ? null : unit * lifetime;
    return { logo_churn: churn, logo_retention: 1 - churn, customers_end: start - lost + added,
             grr: (mrr - con - chu) / mrr, nrr: (mrr + exp - con - chu) / mrr, revenue_churn: (con + chu) / mrr,
             arpu: arpu, lifetime_months: lifetime, ltv: ltv, ltv_cac: (ltv !== null && cac > 0) ? ltv / cac : null,
             payback_months: (cac > 0 && unit > 0) ? cac / unit : null, small: start < 20 };
  }

  // ---- The journey: six stages and what to use next ---------------------------------------------------
  var STAGES = ["discover", "design", "build", "launch", "operate", "scale"];
  // Ordered tools per stage; "classic:<id>" are the five calculators on tools.html.
  var JOURNEY = {
    discover: ["discovery", "classic:opportunity", "market"],
    design: ["agent-fit", "mvp"],
    build: ["quality", "classic:cost", "infra", "build-buy"],
    launch: ["pricing", "pilot", "classic:return", "classic:funnel"],
    operate: ["forecast", "retention"],
    scale: ["compliance", "classic:dilution"]
  };
  // The next tool to use: the first one, in journey order, with no capture in the workspace.
  function nextTool(captured) {
    captured = captured || {};
    for (var i = 0; i < STAGES.length; i++) {
      var list = JOURNEY[STAGES[i]];
      for (var j = 0; j < list.length; j++) if (!captured[list[j]]) return { stage: STAGES[i], tool: list[j] };
    }
    return null;
  }
  function stageProgress(captured) {
    captured = captured || {};
    return STAGES.map(function (s) {
      var list = JOURNEY[s], done = list.filter(function (t) { return captured[t]; }).length;
      return { stage: s, done: done, total: list.length };
    });
  }

  return { wilson: wilson, DISCOVERY: DISCOVERY, FIT: FIT, IMPACT: IMPACT, CONFIDENCE: CONFIDENCE, STAGES: STAGES, JOURNEY: JOURNEY,
           discovery: discovery, agentFit: agentFit, mvpScope: mvpScope, compliance: compliance, agentQuality: agentQuality,
           marketSize: marketSize, pricing: pricing, forecast: forecast, pilot: pilot, infraCost: infraCost,
           buildVsBuy: buildVsBuy, retention: retention, nextTool: nextTool, stageProgress: stageProgress };
});
