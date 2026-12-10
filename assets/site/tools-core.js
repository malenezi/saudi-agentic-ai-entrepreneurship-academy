// SAAEA · arithmetic of the browser tools in tools.html. Licence: Apache-2.0.
//
// Each calculator here is a line-for-line port of the Python script in 04-entrepreneur-toolkit/ with the
// same name, so the page and the script give the same figures; tests/test_browser_tools.py runs both on
// the same inputs and fails if they drift. The opportunity scorer follows the table in
// 04-entrepreneur-toolkit/02-ai-opportunity-assessment.md, and the test checks the weights against it.
// No data leaves the browser: nothing here makes a request.
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SAAEATools = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function fail(message) { throw new Error(message); }

  // ---- 1. AI Opportunity Assessment (toolkit template 2) ------------------------------------------
  var CRITERIA = [
    { id: "volume", ar: "التكرار", en: "Volume", weight: 3, ask_ar: "كم مرة يحدث أسبوعياً؟", ask_en: "How often does it happen each week?" },
    { id: "pain", ar: "الألم", en: "Pain", weight: 3, ask_ar: "كم يكلّف من وقت ومال اليوم؟", ask_en: "How much time and money does it cost today?" },
    { id: "success", ar: "وضوح النجاح", en: "Clear success", weight: 3, ask_ar: "هل نعرف بسهولة أن المهمة أُنجزت صحيحة؟", ask_en: "Can we easily tell the task was done right?" },
    { id: "data", ar: "توفر البيانات والوصول", en: "Data and access", weight: 2, ask_ar: "هل نستطيع الوصول إلى الأنظمة والمعلومات اللازمة؟", ask_en: "Can we reach the systems and information it needs?" },
    { id: "rules", ar: "قواعد واضحة", en: "Rule-richness", weight: 2, ask_ar: "هل للعمل قواعد يمكن كتابتها؟", ask_en: "Does the work have rules that can be written down?" },
    { id: "tolerance", ar: "تحمّل الخطأ", en: "Error tolerance", weight: 3, ask_ar: "هل الخطأ قابل للتصحيح وتكلفته محتملة؟ (5 = محتمل جداً)", ask_en: "Can a mistake be corrected at a bearable cost? (5 = very bearable)" },
    { id: "pay", ar: "الاستعداد للدفع", en: "Willingness to pay", weight: 3, ask_ar: "هل قال عميل إنه سيدفع، أو يدفع الآن لبديل؟", ask_en: "Has a customer said they would pay, or do they pay for an alternative now?" },
    { id: "reach", ar: "الوصول للعملاء", en: "Reach", weight: 2, ask_ar: "هل نعرف كيف نصل إلى عشرة عملاء؟", ask_en: "Do we know how to reach ten customers?" },
    { id: "edge", ar: "الميزة", en: "Edge", weight: 2, ask_ar: "هل لدينا معرفة أو بيانات أو علاقات خاصة؟", ask_en: "Do we have special knowledge, data or relationships?" }
  ];
  var MAX_SCORE = CRITERIA.reduce(function (s, c) { return s + 5 * c.weight; }, 0);  // 115
  var STOPS = [
    "هل خطأ واحد قد يسبب ضرراً جسيماً لشخص، ولا توجد مراجعة بشرية؟",
    "هل العمل يتطلب ترخيصاً مهنياً لا نملكه (طبي، قانوني، مالي)؟",
    "هل يتطلب بيانات حساسة لا نستطيع معالجتها نظامياً الآن؟",
    "هل لا يوجد مالك واضح للقرار عند العميل؟"
  ];
  var STOPS_EN = [
    "Could a single mistake seriously harm a person, with no human review?",
    "Does the work need a professional licence we do not hold (medical, legal, financial)?",
    "Does it need sensitive data we cannot lawfully process today?",
    "Is there no clear owner of the decision at the customer?"
  ];
  var SHAPES = {
    fixed: { ar: "خطوات ثابتة لا تتغير", en: "Fixed steps that never change", use_ar: "أتمتة عادية بلا نموذج لغوي", use_en: "Plain automation, no language model" },
    "fixed-text": { ar: "خطوات ثابتة مع نص يحتاج فهماً", en: "Fixed steps with text that needs understanding", use_ar: "سير عمل فيه خطوة نموذج لغوي", use_en: "A workflow with a model step" },
    varying: { ar: "خطوات تتغير حسب الحالة وتحتاج قراراً واختيار أدوات", en: "Steps that change case by case and need decisions and tool choices", use_ar: "وكيل", use_en: "An agent" },
    multi: { ar: "أدوار متخصصة متعددة وتسليم بينها", en: "Several specialist roles with hand-offs between them", use_ar: "أكثر من وكيل، بعد إثبات الحاجة", use_en: "Multiple agents, once the need is proven" }
  };

  function assessOpportunities(candidates) {
    if (!candidates || !candidates.length) fail("add at least one candidate");
    var rows = candidates.map(function (c, i) {
      var total = 0, weakest = null;
      CRITERIA.forEach(function (k) {
        var s = Number(c.scores && c.scores[k.id]);
        if (!(s >= 1 && s <= 5 && Math.floor(s) === s)) fail("score for " + k.en + " must be a whole number from 1 to 5");
        total += s * k.weight;
        // What to prove first: the lowest-scored criterion, the heavier one on a tie.
        if (weakest === null || s < weakest.score || (s === weakest.score && k.weight > weakest.weight)) weakest = { id: k.id, score: s, weight: k.weight };
      });
      var stops = (c.stops || []).map(Boolean);
      var shape = SHAPES[c.shape] ? c.shape : null;
      return { index: i, name: c.name || String.fromCharCode(0x0623 + i), total: total, pct: total / MAX_SCORE * 100,
               stopped: stops.some(Boolean), stops: stops, shape: shape, weakest: weakest.id };
    });
    var open = rows.filter(function (r) { return !r.stopped; });
    var chosen = open.length ? open.reduce(function (a, b) { return b.total > a.total ? b : a; }) : null;
    return { rows: rows, chosen: chosen ? chosen.index : null, max: MAX_SCORE };
  }

  // ---- 2. Cost per resolved task (cost_per_resolved_task.py) ----------------------------------------
  function costPerResolvedTask(p) {
    if (!(p.success_rate > 0 && p.success_rate <= 1)) fail("success_rate must be greater than 0 and at most 1");
    [["review_rate", p.review_rate], ["escalation_rate", p.escalation_rate]].forEach(function (x) {
      if (!(x[1] >= 0 && x[1] <= 1)) fail(x[0] + " must be between 0 and 1");
    });
    var model_cost = p.calls * (p.in_tokens * p.in_price + p.out_tokens * p.out_price) / 1000000;
    var review_cost = p.review_rate * p.review_minutes * p.minute_cost;
    var cost_per_attempt = model_cost + p.tool_cost + review_cost;
    var cost_per_resolved = (cost_per_attempt + p.escalation_rate * p.escalation_cost) / p.success_rate;
    var margin = p.price - cost_per_resolved;
    return { model_cost: model_cost, review_cost: review_cost, cost_per_attempt: cost_per_attempt,
             cost_per_resolved: cost_per_resolved, margin: margin, margin_pct: p.price ? margin / p.price * 100 : NaN };
  }

  function costSensitivity(p) {
    return [0.50, 0.60, 0.70, 0.80, 0.85, 0.90, 0.95].map(function (s) {
      var q = Object.assign({}, p, { success_rate: s, escalation_rate: 1 - s });
      var r = costPerResolvedTask(q);
      return { success_rate: s, cost_per_resolved: r.cost_per_resolved, margin: r.margin, margin_pct: r.margin_pct };
    });
  }

  // ---- 3. The customer's return (buyer_return.py) ---------------------------------------------------
  function buyerReturn(p) {
    var returned_minutes = (p.returned_minutes === null || p.returned_minutes === undefined || p.returned_minutes === "") ? p.minutes_per_task : p.returned_minutes;
    var returned_tasks = p.returned_tasks || 0, approvals = p.approvals || 0, approval_minutes = p.approval_minutes || 0, setup = p.setup || 0;
    [["tasks", p.tasks], ["minutes_per_task", p.minutes_per_task], ["minute_cost", p.minute_cost]].forEach(function (x) {
      if (!(x[1] > 0)) fail(x[0] + " must be greater than 0");
    });
    [["fee", p.fee], ["returned_tasks", returned_tasks], ["returned_minutes", returned_minutes], ["approvals", approvals],
     ["approval_minutes", approval_minutes], ["setup", setup]].forEach(function (x) {
      if (!(x[1] >= 0)) fail(x[0] + " cannot be negative");
    });
    if (returned_tasks > p.tasks) fail("returned_tasks cannot be more than tasks");
    var cost_today = p.tasks * p.minutes_per_task * p.minute_cost;
    var returned_cost = returned_tasks * returned_minutes * p.minute_cost;
    var approval_cost = approvals * approval_minutes * p.minute_cost;
    var left_with_staff = returned_cost + approval_cost;
    var cost_with_service = p.fee + left_with_staff;
    var apparent = cost_today - p.fee, real = cost_today - cost_with_service, spare = cost_today - p.fee;
    return { cost_today: cost_today, returned_cost: returned_cost, approval_cost: approval_cost, left_with_staff: left_with_staff,
             cost_with_service: cost_with_service, apparent_saving: apparent, apparent_pct: apparent / cost_today * 100,
             real_saving: real, real_pct: real / cost_today * 100, payback_months: (setup && real > 0) ? setup / real : null,
             break_even_staff_minutes: spare > 0 ? spare / p.minute_cost : 0, staff_minutes_left: left_with_staff / p.minute_cost };
  }

  // ---- 4. First-customers funnel (first_customers_funnel.py) ----------------------------------------
  var STEPS = ["contacted", "replied", "meetings", "offers", "pilots", "paying"];
  function funnel(counts, target) {
    if (target === undefined) target = 10;
    var values = STEPS.map(function (s) { return Number(counts[s]); });
    if (values.some(function (v) { return v < 0; })) fail("counts cannot be negative");
    if (values[0] === 0) fail("contacted must be greater than 0");
    for (var i = 1; i < values.length; i++) if (values[i] > values[i - 1]) fail(STEPS[i] + " cannot be larger than the step before it");
    if (!(target > 0)) fail("target must be greater than 0");
    var rates = [];
    for (var j = 0; j < values.length - 1; j++) rates.push({ from: STEPS[j], to: STEPS[j + 1], rate: values[j] ? values[j + 1] / values[j] : null });
    var measured = rates.filter(function (r) { return r.rate !== null; });
    var weakest = measured.reduce(function (a, b) { return b.rate < a.rate ? b : a; });  // first minimum, as Python's min()
    var overall = values[values.length - 1] / values[0];
    return { rates: rates, weakest: weakest, overall: overall, contacts_needed: overall > 0 ? Math.ceil(target / overall) : null };
  }

  // ---- 5. Dilution across rounds (round_dilution.py) ------------------------------------------------
  function dilution(founders, rounds) {
    if (!(founders > 0 && founders <= 1)) fail("founders must be greater than 0 and at most 1");
    var ownership = founders;
    return rounds.map(function (r, i) {
      if (!(r.investment > 0 && r.pre_money > 0)) fail("investment and pre-money must be greater than 0");
      var pool = r.pool || 0;
      if (!(pool >= 0 && pool < 1)) fail("pool must be at least 0 and less than 1");
      ownership *= (1 - pool);
      var post_money = r.pre_money + r.investment, investor_share = r.investment / post_money;
      ownership *= (1 - investor_share);
      return { round: i + 1, investment: r.investment, pre_money: r.pre_money, pool: pool, post_money: post_money,
               investor_share: investor_share, founders_after: ownership, founders_value: ownership * post_money };
    });
  }

  return { CRITERIA: CRITERIA, MAX_SCORE: MAX_SCORE, STOPS: STOPS, STOPS_EN: STOPS_EN, SHAPES: SHAPES, STEPS: STEPS,
           assessOpportunities: assessOpportunities, costPerResolvedTask: costPerResolvedTask, costSensitivity: costSensitivity,
           buyerReturn: buyerReturn, funnel: funnel, dilution: dilution };
});
