// SAAEA · resource finder on the Start here page (start.html, built by tools/build_founder.py).
// Ranks the reference's own catalog by the words a visitor writes, and says which words matched. It can only
// suggest resources that exist: the index is the catalog embedded in the page. No network call, no storage.
// Licence: Apache-2.0.
(function () {
  "use strict";
  var node = document.getElementById("finder-data"), form = document.getElementById("finder");
  if (!node || !form) return;
  var D = JSON.parse(node.textContent), out = document.getElementById("finder-out"), box = document.getElementById("finder-q");
  var STOP = ("في من على عن الى إلى مع او أو ثم لا ما لم لن هل كيف اين أين متى هذا هذه ذلك التي الذي الذين انا أنا نحن لدي لدينا عندي عندنا " +
    "اريد أريد نريد كل بعض كان يكون قد لقد عند اي أي بين بعد قبل حتى علينا لنا عليه عليها لها له منه منها فيه فيها كثير كثيرا جدا اعرف أعرف ابدا أبدا استخدام " +
    "the and for with from that this have has our are was were you your want need how what which who into about can will would should " +
    "a an of to in on at is it my we not know dont don run use using small where start lot many very but also just like get").split(" ");
  function fold(s) {
    return (s || "").toLowerCase().replace(/[ً-ْـ]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه").replace(/ؤ/g, "و").replace(/ئ/g, "ي");
  }
  function stem(w) {
    // Light Arabic prefix stripping (و، ب، ل، ف، ك، ال) and a few English endings, so "المتجر" meets "متجر".
    if (/[؀-ۿ]/.test(w)) {
      w = w.replace(/^(وال|بال|فال|كال|لل|ال)/, "");
      if (w.length > 4) w = w.replace(/^[وفبل]/, "");
      if (w.length > 4) w = w.replace(/(ات|ون|ين|ها|هم|نا|يه|ه|ا)$/, "");
      return w;
    }
    return w.replace(/(ing|ers|er|es|s)$/, "");
  }
  var STOPF = STOP.map(fold);
  function words(s) {
    // Each word the visitor wrote, as written (shown in "why") and as stemmed (searched).
    var seen = {}, out = [];
    s.split(/[^\p{L}\p{N}\p{M}]+/u).forEach(function (raw) {
      var w = fold(raw);
      if (w.length < 3 || STOPF.indexOf(w) !== -1) return;
      var k = stem(w); if (k.length < 3 || seen[k]) return;
      seen[k] = 1; out.push({ raw: raw, stem: k });
    });
    return out;
  }
  var index = D.items.map(function (r) {
    return { id: r[0], t: r[1], d: r[2], href: r[3], type: r[4], title: fold(r[1]), text: fold(r[5]), tasks: r[6], kind: r[7] };
  });
  var PRACTICAL = ["question", "tool", "template", "calculator", "workflow", "compliance", "exercise", "agent"];
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function suggest() {
    var q = box.value.trim(), ws = words(q);
    out.textContent = "";
    if (!ws.length) return;
    // Rare words weigh more than common ones (inverse document frequency), and a word in a title more than in a description.
    var N = index.length;
    ws.forEach(function (w) {
      var df = 0; index.forEach(function (r) { if (r.text.indexOf(w.stem) !== -1 || r.title.indexOf(w.stem) !== -1) df++; });
      w.idf = df ? Math.log(1 + N / df) : 0;
    });
    var ranked = [];
    index.forEach(function (r) {
      var score = 0, hit = [];
      ws.forEach(function (w) {
        var inTitle = r.title.indexOf(w.stem) !== -1, inText = r.text.indexOf(w.stem) !== -1;
        if (inTitle || inText) { score += w.idf * (inTitle ? 2 : 1); hit.push(w.raw); }
      });
      if (score && PRACTICAL.indexOf(r.kind) !== -1) score *= 1.25;  // something to do now ranks above something to read
      if (score) ranked.push({ r: r, score: score * (1 + 0.3 * (hit.length - 1)), hit: hit });
    });
    ranked.sort(function (a, b) { return b.score - a.score || a.r.t.length - b.r.t.length; });
    // The journey: the one whose words appear most in what the visitor wrote.
    var folded = fold(q), best = null, bestN = 0;
    D.journeys.forEach(function (j) {
      var n = (D.words[j[0]] || []).filter(function (w) { return folded.indexOf(fold(w)) !== -1; }).length;
      if (n > bestN) { best = j; bestN = n; }
    });
    if (best) {
      var p = el("p", D.ui.journey + " ", "journey-hint"), a = el("a", best[1]);
      a.href = "#" + best[0]; p.appendChild(a); out.appendChild(p);
    }
    if (!ranked.length) { out.appendChild(el("p", D.ui.none, "none")); }
    var list = el("ul", "", "cards");
    ranked.slice(0, 8).forEach(function (x) {
      var li = el("li"), a = el("a");
      a.href = x.r.href;
      var meta = el("span", "", "meta"); meta.appendChild(el("span", x.r.type, "kind")); a.appendChild(meta);
      a.appendChild(el("span", x.r.t, "t"));
      if (x.r.d) a.appendChild(el("span", x.r.d, "d"));
      var o = D.lang === "ar" ? ["«", "»، «", "»"] : ["“", "”, “", "”"];
      a.appendChild(el("span", D.ui.why + " " + o[0] + x.hit.join(o[1]) + o[2], "why"));
      li.appendChild(a); list.appendChild(li);
    });
    if (ranked.length) out.appendChild(list);
    var more = el("p", "", "more"), m = el("a", D.ui.more);
    m.href = D.ui.library + "?q=" + encodeURIComponent(ws[0].raw);
    more.appendChild(m); out.appendChild(more);
  }
  form.addEventListener("submit", function (ev) { ev.preventDefault(); suggest(); });
  box.addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); suggest(); } });
})();
