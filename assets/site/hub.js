/* SAAEA · Founder Resource Hub: search, filters and freshness labels. Nothing is sent or stored. Licence: Apache-2.0. */
(function () {
  "use strict";
  var ui = JSON.parse(document.getElementById("hub-ui").textContent);
  var items = Array.prototype.slice.call(document.querySelectorAll("#hub-list > li"));
  var ids = ["f-q", "f-cat", "f-stage", "f-aud", "f-cost", "f-geo", "f-fresh", "f-tier"];
  var el = {};
  ids.forEach(function (id) { el[id] = document.getElementById(id); });
  var today = new Date();

  function age(iso) {
    var d = new Date(iso + "T00:00:00");
    return Math.floor((today - d) / 86400000);
  }
  function freshness(iso) {
    var a = age(iso);
    return a <= ui.freshDays ? "fresh" : a <= ui.staleDays ? "due" : "stale";
  }
  items.forEach(function (li) {
    var f = freshness(li.getAttribute("data-date"));
    li.setAttribute("data-fresh", f);
    var span = li.querySelector(".fresh");
    if (span) { span.textContent = "· " + ui[f]; span.className = "fresh " + f; span.hidden = false; }
  });

  function norm(s) { return (s || "").toLowerCase().replace(/[ً-ْـ]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي"); }

  function apply(ev) {
    var q = norm(el["f-q"].value.trim()), n = 0;
    var want = { cat: el["f-cat"].value, stage: el["f-stage"].value, aud: el["f-aud"].value, cost: el["f-cost"].value,
      geo: el["f-geo"].value, fresh: el["f-fresh"].value, tier: el["f-tier"].value };
    items.forEach(function (li) {
      var ok = (!q || norm(li.getAttribute("data-text")).indexOf(q) !== -1) &&
        (!want.cat || li.getAttribute("data-cat") === want.cat) &&
        (!want.stage || li.getAttribute("data-stages").split(" ").indexOf(want.stage) !== -1) &&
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
    ids.forEach(function (id) { if (el[id].value) params.push(id.slice(2) + "=" + encodeURIComponent(el[id].value)); });
    try { history.replaceState(null, "", params.length ? "#" + params.join("&") : location.pathname); } catch (e) { /* file:// or sandbox */ }
  }

  // Filters can be shared as a link: hub.html#cat=funding&stage=idea. A plain #SFH-001 anchor is left alone.
  if (location.hash.indexOf("=") !== -1) {
    location.hash.slice(1).split("&").forEach(function (kv) {
      var p = kv.split("="), box = el["f-" + p[0]];
      if (box) box.value = decodeURIComponent(p[1] || "");
    });
  }
  ids.forEach(function (id) { el[id].addEventListener(id === "f-q" ? "input" : "change", apply); });
  document.getElementById("hub-reset").addEventListener("click", function () {
    ids.forEach(function (id) { el[id].value = ""; });
    apply();
  });
  apply();
})();
