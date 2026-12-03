// SAAEA · search box of the static pages in pages/ (built by tools/build_pages.py).
// Searches the titles and section headings in site-index.json, as the reader does, and opens the static page.
// Licence: Apache-2.0.
(function () {
  "use strict";
  var root = document.documentElement.getAttribute("data-root") || "";
  var q = document.getElementById("q"), results = document.getElementById("results"), index = null;
  if (!q || !results) return;
  function slug(text) { return text.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N} _-]/gu, "").replace(/ /g, "-"); }
  function fold(s) { return s.toLowerCase().replace(/[ً-ْـ]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه"); }
  function page(p, h) { return root + "pages/" + encodeURI(p.replace(/\.md$/, ".html")) + (h ? "#" + encodeURIComponent(slug(h)) : ""); }
  function el(tag, text, attrs) {
    var node = document.createElement(tag);
    if (text) node.textContent = text;
    Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    return node;
  }
  function show(items, term) {
    results.textContent = "";
    if (!items.length) results.appendChild(el("li", term ? "لا توجد نتائج مطابقة." : "", { "class": "none" }));
    items.forEach(function (it) {
      var li = el("li"), a = el("a", "", { href: page(it.p, it.h) });
      a.appendChild(el("span", it.h || it.t, { dir: "auto" }));
      a.appendChild(el("small", it.h ? it.t : it.p, { dir: "auto" }));
      li.appendChild(a); results.appendChild(li);
    });
    results.hidden = !term;
  }
  function search() {
    var term = fold(q.value.trim());
    if (term.length < 2 || !index) { results.hidden = true; return; }
    var hits = [];
    index.some(function (p) {
      if (fold(p.t).indexOf(term) !== -1) hits.push({ p: p.p, t: p.t });
      p.h.forEach(function (h) { if (fold(h).indexOf(term) !== -1) hits.push({ p: p.p, t: p.t, h: h }); });
      return hits.length >= 40;
    });
    show(hits.slice(0, 40), term);
  }
  q.addEventListener("focus", function load() {
    q.removeEventListener("focus", load);
    fetch(root + "site-index.json").then(function (r) { return r.json(); }).then(function (d) { index = d.pages; search(); }).catch(function () {});
  });
  q.addEventListener("input", search);
  q.addEventListener("keydown", function (e) { if (e.key === "Escape") { results.hidden = true; q.blur(); } });
  document.addEventListener("click", function (e) { if (!e.target.closest(".search")) results.hidden = true; });
})();
