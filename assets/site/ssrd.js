// SAAEA · Saudi Startup Readiness Diagnostic: the form and the report. The scoring is in ssrd-core.js.
// The model and the interface text are embedded in the page by tools/build_diagnostic.py.
// Nothing is sent or stored: answers live in the page, and in the link only if the visitor copies it.
// Licence: Apache-2.0.
(function () {
  "use strict";
  var model = JSON.parse(document.getElementById("ssrd-model").textContent);
  var scenarios = JSON.parse(document.getElementById("ssrd-scenarios").textContent).scenarios;
  var U = JSON.parse(document.getElementById("ssrd-ui").textContent);
  var hubEl = document.getElementById("ssrd-hub"), HUB = hubEl ? JSON.parse(hubEl.textContent) : null;
  var L = U.lang, ROOT = document.documentElement.getAttribute("data-root") || "";
  var form = document.getElementById("ssrd-form"), out = document.getElementById("ssrd-report");
  var dimName = {}, q = {}, stageName = {};
  model.dimensions.forEach(function (d) { dimName[d.id] = d[L]; });
  model.questions.forEach(function (x) { q[x.id] = x; });
  model.stages.forEach(function (s) { stageName[s.id] = s[L]; });

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }
  function href(key) {
    var p = model.resources[key].p;
    if (L === "en" && p.indexOf("tools.html") === 0) p = p.replace("tools.html", "tools.en.html");  // the English tools page
    return ROOT + (p.slice(-3) === ".md" ? "pages/" + p.replace(/\.md$/, ".html") : p);
  }
  function stage() { var c = form.querySelector('input[name="stage"]:checked'); return c ? c.value : null; }
  function answers() {
    var a = {};
    model.questions.forEach(function (x) {
      var c = form.querySelector('input[name="' + x.id + '"]:checked');
      if (c) a[x.id] = c.value === "u" ? "u" : Number(c.value);
    });
    return a;
  }

  // ---- the form ------------------------------------------------------------------------------------
  var stages = document.getElementById("ssrd-stages");
  model.stages.forEach(function (s) {
    var lab = el("label", { "class": "stage" }), input = el("input", { type: "radio", name: "stage", value: s.id, required: "" });
    lab.appendChild(input);
    var box = el("span"); box.appendChild(el("b", {}, s[L])); box.appendChild(el("small", {}, s["d_" + L]));
    lab.appendChild(box); stages.appendChild(lab);
  });
  var qbox = document.getElementById("ssrd-questions");
  model.dimensions.forEach(function (d, di) {
    var sec = el("section", { "class": "dim", id: "dim-" + d.id, "aria-labelledby": "h-dim-" + d.id });
    sec.appendChild(el("h3", { id: "h-dim-" + d.id }, (di + 1) + ". " + d[L]));
    model.questions.filter(function (x) { return x.dim === d.id; }).forEach(function (x) {
      var fs = el("fieldset", { "class": "q", id: "q-" + x.id });
      var lg = el("legend"); lg.appendChild(el("span", { "class": "qid", dir: "ltr" }, x.id)); lg.appendChild(document.createTextNode(" " + x[L]));
      if (x.basis) lg.appendChild(el("span", { "class": "basis " + x.basis }, model.bases[x.basis][L]));
      fs.appendChild(lg);
      x["levels_" + L].forEach(function (text, v) {
        var lab = el("label", { "class": "opt" });
        lab.appendChild(el("input", { type: "radio", name: x.id, value: String(v) }));
        lab.appendChild(el("span", {}, text));
        fs.appendChild(lab);
      });
      var lab = el("label", { "class": "opt unk" });
      lab.appendChild(el("input", { type: "radio", name: x.id, value: "u" }));
      lab.appendChild(el("span", {}, U.unknown));
      fs.appendChild(lab);
      sec.appendChild(fs);
    });
    qbox.appendChild(sec);
  });

  var progress = document.getElementById("ssrd-progress");
  function updateProgress() {
    var n = Object.keys(answers()).length;
    progress.textContent = U.progress.replace("{n}", n).replace("{t}", model.questions.length);
  }
  form.addEventListener("change", updateProgress);

  // ---- scenarios ------------------------------------------------------------------------------------
  var sbox = document.getElementById("ssrd-scenarios-list");
  scenarios.forEach(function (s) {
    var b = el("button", { type: "button", "class": "scenario" });
    b.appendChild(el("b", {}, s[L])); b.appendChild(el("small", {}, s["story_" + L]));
    b.addEventListener("click", function () { fill(s.stage, s.answers); show(); });
    sbox.appendChild(b);
  });
  function fill(st, ans) {
    form.reset();
    var sr = form.querySelector('input[name="stage"][value="' + st + '"]'); if (sr) sr.checked = true;
    Object.keys(ans).forEach(function (id) {
      var r = form.querySelector('input[name="' + id + '"][value="' + ans[id] + '"]'); if (r) r.checked = true;
    });
    updateProgress();
  }

  // ---- the report ------------------------------------------------------------------------------------
  var last = null;
  function show() {
    var st = stage();
    if (!st) { out.hidden = false; out.textContent = U.needStage; out.focus(); return; }
    var ans = answers(), r = window.SSRD.assess(model, st, ans);
    last = { stage: st, answers: ans, report: r };
    render(r, Object.keys(ans).length);
    out.hidden = false;
    out.scrollIntoView({ behavior: "smooth", block: "start" });
    out.focus({ preventScroll: true });
  }
  document.getElementById("ssrd-run").addEventListener("click", show);

  function render(r, answered) {
    out.textContent = "";
    out.appendChild(el("h2", { id: "h-report" }, U.reportTitle));
    var sum = el("p", { "class": "summary" });
    sum.appendChild(document.createTextNode(U.stage + ": "));
    sum.appendChild(el("b", {}, stageName[r.stage]));
    sum.appendChild(document.createTextNode(" · " + U.met.replace("{m}", r.met).replace("{e}", r.expected) + " · " + U.criticalCount.replace("{c}", r.criticalGaps.length)));
    out.appendChild(sum);
    if (r.unknown.length) out.appendChild(el("p", { "class": "warn" }, U.partial.replace("{n}", r.unknown.length)));
    out.appendChild(el("p", { "class": "disclaimer" }, U.disclaimer));

    // Dimensions
    out.appendChild(el("h3", {}, U.byDimension));
    var grid = el("ul", { "class": "dims" });
    r.dimensions.forEach(function (d) {
      var li = el("li", { "class": "dimcard " + d.status });
      li.appendChild(el("b", {}, dimName[d.id]));
      li.appendChild(el("span", { "class": "chip " + d.status }, U.status[d.status]));
      var bar = el("div", { "class": "bar", role: "img", "aria-label": U.maturity + " " + d.maturity + "%" });
      var fillEl = el("span"); fillEl.style.inlineSize = d.maturity + "%"; bar.appendChild(fillEl); li.appendChild(bar);
      li.appendChild(el("small", {}, d.expected ? U.dimLine.replace("{m}", d.met).replace("{e}", d.expected).replace("{p}", d.maturity) : U.dimLater.replace("{p}", d.maturity)));
      grid.appendChild(li);
    });
    out.appendChild(grid);

    // Critical gaps
    out.appendChild(el("h3", {}, U.critical));
    if (!r.criticalGaps.length) out.appendChild(el("p", {}, U.noCritical));
    else {
      out.appendChild(el("p", { "class": "fine" }, U.criticalWhy));
      var ul = el("ul", { "class": "crit" });
      r.criticalGaps.forEach(function (id) { ul.appendChild(el("li", {}, q[id][L] + " (" + dimName[q[id].dim] + ")")); });
      out.appendChild(ul);
    }

    // Recommendations
    out.appendChild(el("h3", {}, U.recommendations));
    if (!r.recommendations.length) out.appendChild(el("p", {}, U.noGaps));
    var ol = el("ol", { "class": "recs" });
    r.recommendations.forEach(function (id) { ol.appendChild(recItem(id, r)); });
    out.appendChild(ol);
    if (HUB && r.recommendations.length) {
      var hp = el("p", { "class": "hublink" });
      hp.appendChild(el("a", { "class": "btn line", href: hubHref(r) }, U.hubAll));
      hp.appendChild(el("small", {}, " " + U.hubAllWhy));
      out.appendChild(hp);
      out.appendChild(el("p", { "class": "fine" }, U.hubNote));
    }
    if (r.moreRecommendations.length) {
      var det = el("details"); det.appendChild(el("summary", {}, U.more.replace("{n}", r.moreRecommendations.length)));
      var ol2 = el("ol", { "class": "recs", start: String(r.recommendations.length + 1) });
      r.moreRecommendations.forEach(function (id) { ol2.appendChild(recItem(id, r)); });
      det.appendChild(ol2); out.appendChild(det);
    }

    // Plan
    out.appendChild(el("h3", {}, U.plan));
    out.appendChild(el("p", { "class": "fine" }, U.planWhy));
    var weeks = el("div", { "class": "weeks" });
    for (var w = 1; w <= window.SSRD.WEEKS; w++) {
      var col = el("section", { "class": "week", "aria-label": U.week + " " + w });
      col.appendChild(el("h4", {}, U.week + " " + w));
      var items = r.plan.filter(function (p) { return p.week === w; }), list = el("ul");
      items.forEach(function (p) {
        var li = el("li"), x = q[p.id];
        li.appendChild(el("b", {}, x["levels_" + L][x.expect[r.stage]]));
        li.appendChild(el("small", {}, x[L] + " · " + U.days.replace("{d}", p.days)));
        var a = el("a", { href: href(x.res[0]) }, model.resources[x.res[0]][L]); li.appendChild(a);
        var ext = external(p.id, r.stage);
        if (ext.length) {
          li.appendChild(document.createTextNode(" · "));
          li.appendChild(el("a", { href: (L === "ar" && HUB.records[ext[0]].url_ar) || HUB.records[ext[0]].url, rel: "noopener external" }, HUB.records[ext[0]][L]));
        }
        list.appendChild(li);
      });
      if (!items.length && w < window.SSRD.WEEKS) list.appendChild(el("li", { "class": "free" }, U.freeWeek));
      if (w === window.SSRD.WEEKS) list.appendChild(el("li", { "class": "rerun" }, U.rerun));
      col.appendChild(list); weeks.appendChild(col);
    }
    out.appendChild(weeks);
    if (r.afterPlan.length) out.appendChild(el("p", { "class": "fine" }, U.afterPlan.replace("{list}", r.afterPlan.map(function (id) { return q[id][L]; }).join(" · "))));

    // Saudi considerations
    out.appendChild(el("h3", {}, U.saudi));
    out.appendChild(el("p", { "class": "fine" }, U.saudiWhy));
    var sl = el("ul", { "class": "saudi" });
    r.saudi.forEach(function (s) {
      var li = el("li"), x = q[s.id];
      var head = el("p"); head.appendChild(el("span", { "class": "basis " + s.basis }, model.bases[s.basis][L]));
      head.appendChild(el("b", {}, " " + x[L])); head.appendChild(el("span", { "class": "chip " + (s.met ? "ready" : "gap") }, s.met ? U.saudiMet : U.saudiGap));
      li.appendChild(head);
      li.appendChild(el("p", {}, x["note_" + L]));
      var links = el("p", { "class": "links" });
      x.res.forEach(function (key, i) { if (i) links.appendChild(document.createTextNode(" · ")); links.appendChild(el("a", { href: href(key) }, model.resources[key][L])); });
      li.appendChild(links); sl.appendChild(li);
    });
    out.appendChild(sl);

    // Actions
    var act = el("p", { "class": "btns" });
    [["copyLink", copyLink], ["copyReport", copyReport], ["download", download], ["print", function () { window.print(); }]].forEach(function (b) {
      var btn = el("button", { type: "button" }, U[b[0]]); btn.addEventListener("click", function () { b[1](btn); }); act.appendChild(btn);
    });
    out.appendChild(act);
    out.appendChild(el("p", { "class": "fine" }, U.linkNote));
    var tell = el("p", { "class": "tell" });
    tell.appendChild(document.createTextNode(U.tell + " "));
    tell.appendChild(el("a", { href: "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/issues/new?template=used-this.yml&resource=diagnostic.html", rel: "noopener" }, U.tellLink));
    out.appendChild(tell);
  }

  function external(id, st) {
    return HUB && HUB.byQuestion[id] && HUB.byQuestion[id][st] ? HUB.byQuestion[id][st] : [];
  }
  function hubHref(r) {
    var ids = r.recommendations.concat(r.moreRecommendations).filter(function (id) { return external(id, r.stage).length; });
    return ROOT + U.hubHref + "#gaps=" + ids.join(",") + "&stage=" + r.stage;
  }

  function recItem(id, r) {
    var x = q[id], row = r.rows[model.questions.indexOf(x)], li = el("li");
    var head = el("p", { "class": "rh" });
    head.appendChild(el("b", {}, x[L]));
    if (row.critical) head.appendChild(el("span", { "class": "chip gap" }, U.criticalTag));
    if (x.basis) head.appendChild(el("span", { "class": "basis " + x.basis }, model.bases[x.basis][L]));
    li.appendChild(head);
    li.appendChild(el("p", { "class": "now" }, U.now + ": " + (row.unknown && last.answers[id] === "u" ? U.unknown : x["levels_" + L][row.answer]) + " " + U.arrow + " " + U.target + ": " + x["levels_" + L][row.expected]));
    li.appendChild(el("p", {}, x["action_" + L]));
    var links = el("p", { "class": "links" });
    x.res.forEach(function (key, i) { if (i) links.appendChild(document.createTextNode(" · ")); links.appendChild(el("a", { href: href(key) }, model.resources[key][L])); });
    li.appendChild(links);
    var ext = external(id, r.stage);
    if (ext.length) {
      var box = el("div", { "class": "ext" });
      box.appendChild(el("p", { "class": "exth" }, U.external));
      var ul = el("ul");
      ext.forEach(function (rid) {
        var rec = HUB.records[rid], item = el("li");
        item.appendChild(el("a", { href: (L === "ar" && rec.url_ar) || rec.url, rel: "noopener external" }, rec[L]));
        item.appendChild(el("small", {}, " · " + rec["p_" + L] + " · " + U.checked.replace("{d}", rec.date)));
        ul.appendChild(item);
      });
      box.appendChild(ul); li.appendChild(box);
    }
    return li;
  }

  function flash(btn, text) { var old = btn.textContent; btn.textContent = text; setTimeout(function () { btn.textContent = old; }, 1800); }
  function copy(text, btn) { if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { flash(btn, U.copied); }, function () {}); }
  function link() { return location.href.split("#")[0] + "#" + window.SSRD.encode(model, last.stage, last.answers); }
  function copyLink(btn) { copy(link(), btn); }
  function site() { return location.href.split("#")[0].replace(/[^/]*$/, ""); }
  function copyReport(btn) { copy(window.SSRD.markdown(model, last.report, L, site(), HUB) + "\n" + link() + "\n", btn); }
  function download() {
    var blob = new Blob([window.SSRD.markdown(model, last.report, L, site(), HUB) + "\n" + link() + "\n"], { type: "text/markdown;charset=utf-8" });
    var a = el("a", { href: URL.createObjectURL(blob), download: U.filename });
    document.body.appendChild(a); a.click(); a.remove();
  }

  // A link with answers (#s=...&a=...) opens the report directly.
  if (location.hash.indexOf("a=") !== -1) {
    var d = window.SSRD.decode(model, location.hash);
    if (d.stage) { fill(d.stage, d.answers); show(); }
  }
  updateProgress();
})();
