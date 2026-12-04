// SAAEA · Saudi Startup Readiness Diagnostic (SSRD): the scoring engine. Licence: Apache-2.0.
//
// Deterministic and transparent: the same answers always give the same report, and every rule is
// written out in diagnostic/README.md. No request is made and nothing is stored; the model comes in as
// an argument (diagnostic/model.json, embedded in the page by tools/build_diagnostic.py).
// Tested by tests/test_diagnostic.py, which runs this file under Node.
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SSRD = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var WEEKS = 4, WEEK_CAPACITY = 5, SHOWN = 8;  // a plan of four weeks of about five working days of effort each

  function assess(model, stage, answers) {
    if (!model.stages.some(function (s) { return s.id === stage; })) throw new Error("unknown stage: " + stage);
    var dimOrder = model.dimensions.map(function (d) { return d.id; });
    var rows = model.questions.map(function (q, index) {
      var raw = answers[q.id], unknown = raw === "u" || raw === undefined || raw === null || raw === "";
      var a = unknown ? 0 : Number(raw);
      if (!(a >= 0 && a <= 3 && Math.floor(a) === a)) throw new Error("answer for " + q.id + " must be 0 to 3 or 'u'");
      var e = q.expect[stage], gap = Math.max(0, e - a);
      return { id: q.id, dim: q.dim, index: index, answer: a, unknown: unknown, answered: !unknown || raw === "u",
               expected: e, gap: gap, met: a >= e, critical: q.critical && gap > 0, weight: q.w,
               priority: gap > 0 ? gap * q.w * (q.critical ? 2 : 1) + (unknown ? 0.5 : 0) : 0, basis: q.basis || null };
    });

    var dims = model.dimensions.map(function (d) {
      var mine = rows.filter(function (r) { return r.dim === d.id; });
      var weight = mine.reduce(function (s, r) { return s + 3 * r.weight; }, 0);
      var got = mine.reduce(function (s, r) { return s + r.answer * r.weight; }, 0);
      var expected = mine.filter(function (r) { return r.expected > 0; });
      var met = expected.filter(function (r) { return r.met; }).length;
      var critical = mine.filter(function (r) { return r.critical; }).length;
      var share = expected.length ? met / expected.length : 1;
      var status = !expected.length ? "later" : critical ? "gap" : share >= 0.8 ? "ready" : share >= 0.5 ? "progress" : "gap";
      return { id: d.id, maturity: Math.round(got / weight * 100), expected: expected.length, met: met,
               criticalGaps: critical, status: status, unknown: mine.filter(function (r) { return r.unknown; }).length };
    });

    var gaps = rows.filter(function (r) { return r.gap > 0; }).sort(function (x, y) {
      return (y.priority - x.priority) || (dimOrder.indexOf(x.dim) - dimOrder.indexOf(y.dim)) || (x.index - y.index);
    });

    // The 30-day plan. (1) Take the gaps in priority order while they fit in four weeks of effort.
    // (2) Put them in working order: validate (P, C) before setting the model and the rules (B, S), and those
    // before building and selling (T, E), highest priority first within each step. (3) Fill the weeks in that
    // order; a task that does not fit in what is left of a week starts the next one.
    var byId = {};
    model.questions.forEach(function (q) { byId[q.id] = q; });
    var STEP = { P: 1, C: 1, B: 2, S: 2, T: 3, E: 3 }, budget = WEEKS * WEEK_CAPACITY, chosen = [];
    gaps.forEach(function (r) {
      var days = Math.min(byId[r.id].days, WEEK_CAPACITY);
      if (days <= budget) { chosen.push({ row: r, days: days }); budget -= days; }
    });
    chosen.sort(function (x, y) {
      return (STEP[x.row.dim] - STEP[y.row.dim]) || (y.row.priority - x.row.priority) || (x.row.index - y.row.index);
    });
    var plan = [], later = [], week = 1, used = 0;
    chosen.forEach(function (c) {
      if (used + c.days > WEEK_CAPACITY) { week++; used = 0; }
      if (week > WEEKS) { later.push(c.row.id); return; }
      plan.push({ week: week, id: c.row.id, days: c.days });
      used += c.days;
    });

    var expectedAll = rows.filter(function (r) { return r.expected > 0; });
    return {
      stage: stage,
      rows: rows,
      dimensions: dims,
      recommendations: gaps.slice(0, SHOWN).map(function (r) { return r.id; }),
      moreRecommendations: gaps.slice(SHOWN).map(function (r) { return r.id; }),
      criticalGaps: gaps.filter(function (r) { return r.critical; }).map(function (r) { return r.id; }),
      unknown: rows.filter(function (r) { return r.unknown; }).map(function (r) { return r.id; }),
      plan: plan,
      afterPlan: later.concat(gaps.filter(function (r) { return !chosen.some(function (c) { return c.row.id === r.id; }); }).map(function (r) { return r.id; })),
      met: expectedAll.filter(function (r) { return r.met; }).length,
      expected: expectedAll.length,
      saudi: rows.filter(function (r) { return r.dim === "S"; }).map(function (r) { return { id: r.id, basis: r.basis, met: r.met, gap: r.gap }; })
    };
  }

  // Answers in a link (#s=idea&a=1203u...): the order of the questions in the model, one character each.
  function encode(model, stage, answers) {
    return "s=" + stage + "&a=" + model.questions.map(function (q) {
      var v = answers[q.id];
      return v === undefined || v === null || v === "" ? "-" : String(v);
    }).join("");
  }

  function decode(model, hash) {
    var params = {};
    hash.replace(/^#/, "").split("&").forEach(function (kv) { var p = kv.split("="); if (p[0]) params[p[0]] = p[1] || ""; });
    var answers = {}, code = params.a || "";
    model.questions.forEach(function (q, i) {
      var c = code.charAt(i);
      if (c === "u") answers[q.id] = "u";
      else if (/[0-3]/.test(c)) answers[q.id] = Number(c);
    });
    var stage = model.stages.some(function (s) { return s.id === params.s; }) ? params.s : null;
    return { stage: stage, answers: answers };
  }

  // A plain-text report (Markdown), for copying, downloading or pasting into a founder's notes.
  function markdown(model, report, lang, site, hub) {
    var L = lang === "en" ? "en" : "ar", q = {}, d = {}, st = {};
    model.questions.forEach(function (x) { q[x.id] = x; });
    model.dimensions.forEach(function (x) { d[x.id] = x; });
    model.stages.forEach(function (x) { st[x.id] = x; });
    var T = L === "ar" ? {
      title: "تقرير جاهزية المشروع للسوق السعودي", stage: "المرحلة", met: "توقعات المرحلة المتحققة", dims: "النتيجة بحسب البعد",
      critical: "فجوات حرجة", recs: "التوصيات بحسب الأولوية", plan: "خطة 30 يوماً", week: "الأسبوع", target: "الهدف", res: "الموارد",
      ext: "موارد خارجية", checked: "تحقق", hubAll: "موارد فجواتك كلها في مركز موارد المؤسس", hubPage: "hub.html",
      none: "لا شيء", saudi: "اعتبارات السوق السعودي", last: "أعد التشخيص في نهاية الأسبوع الرابع وقارن.",
      status: { ready: "جاهز لمرحلتك", progress: "في الطريق", gap: "فجوة", later: "لا يُتوقع في مرحلتك بعد" }, maturity: "النضج",
      note: "هذا التقرير تقدير ذاتي بحسب إجاباتك، وليس قراراً استثمارياً ولا موافقة نظامية ولا ضماناً لنجاح المشروع. ما وُسم «يحتاج إلى مختص» يُعرض على محامٍ أو مستشار مرخّص."
    } : {
      title: "Saudi Startup Readiness Report", stage: "Stage", met: "Stage expectations met", dims: "Results by dimension",
      critical: "Critical gaps", recs: "Recommendations by priority", plan: "30-day plan", week: "Week", target: "Target", res: "Resources",
      ext: "External resources", checked: "checked", hubAll: "All the resources for your gaps in the Founder Resource Hub", hubPage: "hub.en.html",
      none: "None", saudi: "Saudi market considerations", last: "Run the diagnostic again at the end of week 4 and compare.",
      status: { ready: "Ready for your stage", progress: "On the way", gap: "Gap", later: "Not expected at your stage yet" }, maturity: "maturity",
      note: "This report is a self-assessment based on your answers. It is not an investment decision, a regulatory approval or a guarantee of success. Items marked 'needs a professional' are for a licensed lawyer or adviser."
    };
    function link(key) {
      var r = model.resources[key], p = r.p.replace(/\.md$/, ".html");
      return "[" + r[L] + "](" + site + (r.p.slice(-3) === ".md" ? "pages/" + p : r.p) + ")";
    }
    var out = ["# " + T.title, "", "**" + T.stage + ":** " + st[report.stage][L] + " · **" + T.met + ":** " + report.met + " / " + report.expected, "", "## " + T.dims, ""];
    report.dimensions.forEach(function (x) {
      out.push("- **" + d[x.id][L] + ":** " + T.status[x.status] + " (" + x.met + "/" + x.expected + (L === "ar" ? "؛ " : "; ") + T.maturity + " " + x.maturity + "%)");
    });
    out.push("", "## " + T.critical, "");
    if (!report.criticalGaps.length) out.push(T.none);
    report.criticalGaps.forEach(function (id) { out.push("- " + q[id][L]); });
    out.push("", "## " + T.recs, "");
    report.recommendations.forEach(function (id, n) {
      var x = q[id], r = report.rows[x ? model.questions.indexOf(x) : 0];
      out.push((n + 1) + ". **" + x[L] + "** " + x["action_" + L], "   " + T.target + ": " + x["levels_" + L][r.expected],
               "   " + T.res + ": " + x.res.map(link).join(" · "));
      var ext = hubFor(hub, id, report.stage);
      if (ext.length) out.push("   " + T.ext + ": " + ext.map(function (rid) {
        var h = hub.records[rid]; return "[" + h[L] + "](" + ((L === "ar" && h.url_ar) || h.url) + ") (" + T.checked + " " + h.date + ")";
      }).join(" · "));
    });
    var withExt = report.recommendations.concat(report.moreRecommendations).filter(function (id) { return hubFor(hub, id, report.stage).length; });
    if (withExt.length) out.push("", "[" + T.hubAll + "](" + site + T.hubPage + "#gaps=" + withExt.join(",") + "&stage=" + report.stage + ")");
    out.push("", "## " + T.plan, "");
    for (var w = 1; w <= WEEKS; w++) {
      var items = report.plan.filter(function (p) { return p.week === w; });
      out.push("**" + T.week + " " + w + "**");
      items.forEach(function (p) { out.push("- " + q[p.id]["levels_" + L][q[p.id].expect[report.stage]] + " (" + q[p.id][L] + ")"); });
      if (w === WEEKS) out.push("- " + T.last);
      out.push("");
    }
    out.push("## " + T.saudi, "");
    report.saudi.forEach(function (s) { out.push("- **" + q[s.id][L] + "** [" + model.bases[s.basis][L] + "] " + q[s.id]["note_" + L]); });
    out.push("", "---", "", T.note, "");
    return out.join("\n");
  }

  // The hub records the page embeds for a question at a stage (built by tools/build_hub.py); none without the index.
  function hubFor(hub, id, stage) {
    return hub && hub.byQuestion && hub.byQuestion[id] && hub.byQuestion[id][stage] ? hub.byQuestion[id][stage] : [];
  }

  return { assess: assess, encode: encode, decode: decode, markdown: markdown, hubFor: hubFor, WEEKS: WEEKS, WEEK_CAPACITY: WEEK_CAPACITY };
});
