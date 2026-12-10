// SAAEA · resource finder on the Start here page (start.html, built by tools/build_founder.py).
// Ranks the reference's own catalog by the words a visitor writes (search-core.js), and says which words matched. It can only
// suggest resources that exist: the index is the catalog embedded in the page. No network call, no storage.
// Licence: Apache-2.0.
(function () {
  "use strict";
  var node = document.getElementById("finder-data"), form = document.getElementById("finder");
  if (!node || !form) return;
  var D = JSON.parse(node.textContent), out = document.getElementById("finder-out"), box = document.getElementById("finder-q");
  var S = window.SAAEASearch;
  if (!S) return;
  // The same ranked search as the resource library (search-core.js): BM25 over title, problem and description, with
  // the glossary synonyms; something to do now (a guide, tool, template...) ranks slightly above something to read.
  var PRACTICAL = ["question", "tool", "template", "calculator", "workflow", "compliance", "exercise", "agent"];
  var rows = D.items.map(function (r) { return { id: r[0], t: r[1], d: r[2], href: r[3], type: r[4], kind: r[7] }; });
  var index = new S.Index(D.items.map(function (r) { return { fields: { title: r[1], problem: r[2], text: r[5] } }; }),
                          { title: 3, problem: 2, text: 1 }, D.synonyms);
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function suggest() {
    var q = box.value.trim();
    out.textContent = "";
    if (!S.terms(q).length) return;
    var hits = index.search(q).map(function (h) {
      return { r: rows[h.i], score: h.score * (PRACTICAL.indexOf(rows[h.i].kind) !== -1 ? 1.25 : 1), hit: h.matched };
    }).sort(function (a, b) { return b.score - a.score; });
    // The journey: the one whose words appear most in what the visitor wrote.
    var folded = S.fold(q), best = null, bestN = 0;
    D.journeys.forEach(function (j) {
      var n = (D.words[j[0]] || []).filter(function (w) { return folded.indexOf(S.fold(w)) !== -1; }).length;
      if (n > bestN) { best = j; bestN = n; }
    });
    if (best) {
      var p = el("p", D.ui.journey + " ", "journey-hint"), a = el("a", best[1]);
      a.href = "#" + best[0]; p.appendChild(a); out.appendChild(p);
    }
    if (!hits.length) out.appendChild(el("p", D.ui.none, "none"));
    var list = el("ul", "", "cards"), o = D.lang === "ar" ? ["«", "»، «", "»"] : ["“", "”, “", "”"];
    hits.slice(0, 8).forEach(function (x) {
      var li = el("li"), a = el("a");
      a.href = x.r.href;
      var meta = el("span", "", "meta"); meta.appendChild(el("span", x.r.type, "kind")); a.appendChild(meta);
      a.appendChild(el("span", x.r.t, "t"));
      if (x.r.d) a.appendChild(el("span", x.r.d, "d"));
      a.appendChild(el("span", D.ui.why + " " + o[0] + x.hit.join(o[1]) + o[2], "why"));
      li.appendChild(a); list.appendChild(li);
    });
    if (hits.length) out.appendChild(list);
    var more = el("p", "", "more"), m = el("a", D.ui.more);
    m.href = D.ui.library + "?q=" + encodeURIComponent(q.slice(0, 80));
    more.appendChild(m); out.appendChild(more);
  }
  form.addEventListener("submit", function (ev) { ev.preventDefault(); suggest(); });
  box.addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); suggest(); } });
})();
