/* SAAEA · Founder Resource Hub: search, filters and freshness labels. Nothing is sent or stored. Licence: Apache-2.0. */
(function () {
  "use strict";
  var ui = JSON.parse(document.getElementById("hub-ui").textContent);
  var items = Array.prototype.slice.call(document.querySelectorAll("#hub-list > li"));
  var ids = ["f-q", "f-cat", "f-stage", "f-aud", "f-cost", "f-geo", "f-fresh", "f-tier"];
  var el = {};
  ids.forEach(function (id) { el[id] = document.getElementById(id); });
  var today = new Date();
  var list = document.getElementById("hub-list"), original = items.slice();
  var gaps = [];  // diagnostic question IDs in the report's priority order, from a link like #gaps=P1,C2&stage=idea

  function age(iso) {
    var d = new Date(iso + "T00:00:00");
    return Math.floor((today - d) / 86400000);
  }
  // Each record has its own re-verification window (hub/maintenance.md): 90 days for the thirty most relevant, 365 for the rest.
  function freshness(li) {
    var a = age(li.getAttribute("data-date")), w = Number(li.getAttribute("data-window"));
    return a > w ? "stale" : a > w - ui.dueDays ? "due" : "fresh";
  }
  function ago(n) {
    if (n < 1) return ui.lang === "ar" ? "اليوم" : "today";
    if (ui.lang !== "ar") return n === 1 ? "1 day ago" : n + " days ago";
    if (n === 1) return "قبل يوم";
    if (n === 2) return "قبل يومين";
    var r = n % 100;
    return "قبل " + n + (r >= 3 && r <= 10 ? " أيام" : r >= 11 ? " يوماً" : " يوم");
  }
  items.forEach(function (li) {
    var f = freshness(li);
    li.setAttribute("data-fresh", f);
    var span = li.querySelector(".fresh");
    if (span) { span.textContent = "· " + ago(age(li.getAttribute("data-date"))) + " · " + ui[f]; span.className = "fresh " + f; span.hidden = false; }
  });

  function norm(s) { return (s || "").toLowerCase().replace(/[ً-ْـ]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي"); }

  // In the gaps view, a resource for the growth stage also serves founders who are launched or run an operating business,
  // as in the diagnostic report.
  function stageOk(li, stage) {
    var st = li.getAttribute("data-stages").split(" ");
    return st.indexOf(stage) !== -1 || (gaps.length > 0 && (stage === "launched" || stage === "sme") && st.indexOf("growth") !== -1);
  }
  function rank(li) {
    var mine = (li.getAttribute("data-gaps") || "").split(" "), best = gaps.length;
    gaps.forEach(function (g, i) { if (i < best && mine.indexOf(g) !== -1) best = i; });
    return best;
  }
  function order() {
    var sorted = gaps.length ? original.slice().sort(function (a, b) { return rank(a) - rank(b) || original.indexOf(a) - original.indexOf(b); }) : original;
    sorted.forEach(function (li) { list.appendChild(li); });
    var box = document.getElementById("hub-foryou");
    box.hidden = !gaps.length;
    document.getElementById("hub-foryou-list").textContent = gaps.map(function (g) { return g + " " + (ui.q[g] || ""); }).join(" · ");
  }

  function apply(ev) {
    var q = norm(el["f-q"].value.trim()), n = 0;
    var want = { cat: el["f-cat"].value, stage: el["f-stage"].value, aud: el["f-aud"].value, cost: el["f-cost"].value,
      geo: el["f-geo"].value, fresh: el["f-fresh"].value, tier: el["f-tier"].value };
    items.forEach(function (li) {
      var ok = (!q || norm(li.getAttribute("data-text")).indexOf(q) !== -1) &&
        (!want.cat || li.getAttribute("data-cat") === want.cat) &&
        (!want.stage || stageOk(li, want.stage)) &&
        (!gaps.length || rank(li) < gaps.length) &&
        (!want.aud || li.getAttribute("data-aud").split(" ").indexOf(want.aud) !== -1) &&
        (!want.cost || li.getAttribute("data-cost") === want.cost) &&
        (!want.geo || li.getAttribute("data-geo") === want.geo) &&
        (!want.fresh || li.getAttribute("data-fresh") === want.fresh) &&
        (!want.tier || li.getAttribute("data-tier") === want.tier);
      li.hidden = !ok;
      if (ok) n++;
    });
    document.getElementById("hub-n").textContent = n;
    document.getElementById("hub-none").hidden = n !== 0;
    if (!ev) return;
    var params = [];
    if (gaps.length) params.push("gaps=" + gaps.join(","));
    ids.forEach(function (id) { if (el[id].value) params.push(id.slice(2) + "=" + encodeURIComponent(el[id].value)); });
    try { history.replaceState(null, "", params.length ? "#" + params.join("&") : location.pathname); } catch (e) { /* file:// or sandbox */ }
  }

  // Filters can be shared as a link: hub.html#cat=funding&stage=idea. A plain #SFH-001 anchor is left alone.
  if (location.hash.indexOf("=") !== -1) {
    location.hash.slice(1).split("&").forEach(function (kv) {
      var p = kv.split("="), box = el["f-" + p[0]];
      if (p[0] === "gaps") {
        gaps = decodeURIComponent(p[1] || "").split(",").filter(function (g) { return /^[PCBTSE][1-5]$/.test(g) && ui.q[g]; });
      } else if (box) box.value = decodeURIComponent(p[1] || "");
    });
  }
  ids.forEach(function (id) { el[id].addEventListener(id === "f-q" ? "input" : "change", apply); });
  document.getElementById("hub-reset").addEventListener("click", function (ev) {
    ids.forEach(function (id) { el[id].value = ""; });
    gaps = []; order(); apply(ev);
  });
  document.getElementById("hub-foryou-clear").addEventListener("click", function (ev) {
    gaps = []; el["f-stage"].value = ""; order(); apply(ev);
  });
  order();
  apply();
  if (gaps.length) document.getElementById("hub-foryou").scrollIntoView();
})();
