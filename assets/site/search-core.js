// SAAEA · search core shared by the resource library (explore.html, inlined) and the Start here finder (start.html).
// BM25 ranking over a few weighted fields, a light Arabic stemmer, Arabic/English synonym pairs taken from the course
// glossaries, and a record of which of the visitor's words matched each result. No network call, no storage.
// Licence: Apache-2.0.
(function (root) {
  "use strict";
  var STOP = ("في من على عن الى إلى مع او أو ثم لا ما لم لن هل كيف اين أين متى هذا هذه ذلك تلك التي الذي الذين انا أنا نحن هو هي هم لدي لدينا عندي عندنا " +
    "اريد أريد نريد كل بعض كان يكون قد لقد عند اي أي بين بعد قبل حتى علينا لنا عليه عليها لها له منه منها فيه فيها كثير جدا اعرف أعرف ابدا أبدا " +
    "the and for with from that this have has our are was were you your want need how what which who into about can will would should " +
    "a an of to in on at is it my we not know dont don run use using small where start lot many very but also just like get do does").split(" ");

  function fold(s) {
    return (s || "").toLowerCase()
      .replace(/[ً-ْٰـ]/g, "")            // diacritics and tatweel
      .replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه").replace(/ؤ/g, "و").replace(/ئ/g, "ي")
      .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x660); });
  }
  var STOPF = {};
  STOP.forEach(function (w) { STOPF[fold(w)] = 1; });

  // A light stemmer: it removes the common clitics and endings, never letters of a three-letter root.
  function stem(w) {
    if (/[؀-ۿ]/.test(w)) {
      var p = w.replace(/^(وال|بال|فال|كال|ولل|لل|ال)/, "");
      if (p.length >= 3) w = p;
      if (w.length > 4) w = w.replace(/^[وف]/, "");
      if (w.length > 4) w = w.replace(/^[بلك]/, "");
      if (w.length > 5) w = w.replace(/(ات|ون|ين|ان|يه|ها|هم|هن|كم|نا|تم)$/, "");
      if (w.length > 4) w = w.replace(/[هيا]$/, "");
      return w;
    }
    if (w.length > 5) w = w.replace(/(ations|ation|ings|ing|ers|ies|ied|es|ed|ly)$/, "");
    if (w.length > 3) w = w.replace(/s$/, "");
    return w;
  }

  // Words of a text, folded and stemmed. With raw=true, each word keeps the form the visitor typed.
  function terms(text, raw) {
    var out = [];
    String(text || "").split(/[^\p{L}\p{N}\p{M}]+/u).forEach(function (r) {
      var f = fold(r);
      if (f.length < 2 || STOPF[f]) return;
      var s = stem(f);
      if (s.length < 2) return;
      out.push(raw ? { raw: r, stem: s } : s);
    });
    return out;
  }

  // docs: [{ fields: { name: text, ... } }]; weights: { name: number }; synonyms: [[a, b], ...] (either language).
  function Index(docs, weights, synonyms) {
    var self = this;
    self.docs = docs; self.N = docs.length; self.df = {}; self.tf = []; self.len = []; var total = 0;
    docs.forEach(function (d, i) {
      var tf = {}, len = 0;
      Object.keys(weights).forEach(function (f) {
        terms(d.fields[f]).forEach(function (t) { tf[t] = (tf[t] || 0) + weights[f]; len += weights[f]; });
      });
      Object.keys(tf).forEach(function (t) { self.df[t] = (self.df[t] || 0) + 1; });
      self.tf[i] = tf; self.len[i] = len; total += len;
    });
    self.avg = total / Math.max(1, self.N);
    // Synonyms: every stem of one side points to the whole other side, so "تسعير" also finds "pricing".
    self.syn = {};
    (synonyms || []).forEach(function (pair) {
      var a = terms(pair[0]), b = terms(pair[1]);
      if (!a.length || !b.length) return;
      a.forEach(function (t) { (self.syn[t] = self.syn[t] || []).push(b); });
      b.forEach(function (t) { (self.syn[t] = self.syn[t] || []).push(a); });
    });
  }
  Index.prototype.idf = function (t) {
    var n = this.df[t] || 0;
    return Math.log(1 + (this.N - n + 0.5) / (n + 0.5));
  };
  Index.prototype.weight = function (t, i) {
    var f = this.tf[i][t];
    if (!f) return 0;
    var k1 = 1.2, b = 0.75;
    return this.idf(t) * (f * (k1 + 1)) / (f + k1 * (1 - b + b * this.len[i] / this.avg));
  };
  // Returns [{ i, score, matched: [words as typed] }], best first. A synonym match counts at 0.6 of a direct one.
  Index.prototype.search = function (query, limit) {
    var self = this, words = terms(query, true), seen = {};
    words = words.filter(function (w) { if (seen[w.stem]) return false; seen[w.stem] = 1; return true; });
    if (!words.length) return [];
    var hits = [];
    for (var i = 0; i < self.N; i++) {
      var score = 0, matched = [];
      words.forEach(function (w) {
        var s = self.weight(w.stem, i);
        if (!s && self.syn[w.stem]) {
          self.syn[w.stem].forEach(function (group) {
            var g = 0; group.forEach(function (t) { g += self.weight(t, i); });
            s = Math.max(s, 0.6 * g / group.length);
          });
        }
        if (!s) {  // a prefix of a longer word: "سع" does not count, "تسعي" finds "تسعير"
          if (w.stem.length >= 4) Object.keys(self.tf[i]).some(function (t) { if (t.length > w.stem.length && t.indexOf(w.stem) === 0) { s = 0.5 * self.weight(t, i); return true; } return false; });
        }
        if (s) { score += s; matched.push(w.raw); }
      });
      if (score) hits.push({ i: i, score: score * (1 + 0.25 * (matched.length - 1)), matched: matched });
    }
    hits.sort(function (a, b) { return b.score - a.score; });
    return limit ? hits.slice(0, limit) : hits;
  };

  root.SAAEASearch = { fold: fold, stem: stem, terms: terms, Index: Index };
})(typeof window !== "undefined" ? window : this);
