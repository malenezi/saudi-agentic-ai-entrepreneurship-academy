/* SAAEA · Cases by problem: filters over cards that are already on the page (built by tools/build_founder.py).
   Without this script the page is complete: every problem is a section and every problem tile is a link to it.
   With it, a tile shows one problem at a time, and two switches narrow the cards. Nothing is sent or stored.
   Licence: Apache-2.0. */
(function () {
  "use strict";
  var form = document.getElementById("casefilter");
  if (!form) return;
  var saudi = document.getElementById("f-saudi"), practice = document.getElementById("f-practice");
  var all = document.getElementById("f-all"), count = document.getElementById("f-count");
  var sections = Array.prototype.slice.call(document.querySelectorAll("section.problem"));
  var tiles = Array.prototype.slice.call(document.querySelectorAll(".problems a[data-problem]"));
  var picked = "";

  function apply() {
    var seen = {}, shown = 0;  // a case filed under two problems is counted once
    sections.forEach(function (section) {
      var visible = [];
      Array.prototype.forEach.call(section.querySelectorAll("li.case"), function (card) {
        var hide = saudi.checked && card.getAttribute("data-saudi") !== "1";
        card.hidden = hide;
        if (!hide) visible.push(card.querySelector("h4 a").getAttribute("href"));
      });
      var block = section.querySelector(".practice");
      if (block) block.hidden = practice.checked;
      var off = (picked && section.id !== picked) || visible.length === 0;
      section.hidden = off;
      if (!off) visible.forEach(function (href) { if (!seen[href]) { seen[href] = true; shown++; } });
    });
    tiles.forEach(function (a) {
      if (a.getAttribute("data-problem") === picked) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
    all.hidden = !picked;
    count.textContent = shown ? count.getAttribute("data-label") + " " + shown : count.getAttribute("data-none");
  }

  tiles.forEach(function (a) {
    a.addEventListener("click", function () { picked = a.getAttribute("data-problem"); apply(); });
  });
  all.addEventListener("click", function () { picked = ""; apply(); document.getElementById("problems").scrollIntoView(); });
  saudi.addEventListener("change", apply);
  practice.addEventListener("change", apply);
  // A link straight to one problem (cases.html#appointments) shows everything, as before.
  form.hidden = false;
  apply();
})();
