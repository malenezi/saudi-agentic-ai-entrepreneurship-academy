// SAAEA · the Venture Workspace: an optional, private venture file kept in this browser only.
//
// Nothing here makes a network request. The workspace is off until the visitor chooses where to keep it:
// sessionStorage (until the browser closes) or localStorage (on this device until deleted). It holds a venture
// profile, the results the visitor saves from each tool (with their basis: assumption, estimate or measured),
// assumptions and evidence, milestones and decisions; and exports Markdown, print-to-PDF and a JSON backup.
// Every storage call is wrapped, because storage can be missing, full or blocked. Licence: Apache-2.0.
(function () {
  "use strict";
  var KEY = "saaea.venture.v1", MODE_KEY = "saaea.venture.mode", VERSION = 1;
  var memory = null;  // the state when the visitor keeps nothing

  function store(kind) { try { return kind === "device" ? window.localStorage : (kind === "session" ? window.sessionStorage : null); } catch (e) { return null; } }
  function readMode() {
    var m = null;
    try { m = window.localStorage.getItem(MODE_KEY); } catch (e) { /* storage blocked */ }
    if (m !== "device") { try { if (window.sessionStorage.getItem(MODE_KEY) === "session") m = "session"; } catch (e) { /* blocked */ } }
    return m === "device" || m === "session" ? m : "off";
  }
  function empty() { return { version: VERSION, venture: {}, captures: {}, marks: {}, assumptions: [], log: [], created: today() }; }
  function today() { return new Date().toISOString().slice(0, 10); }
  function valid(s) { return s && typeof s === "object" && s.version === VERSION && typeof s.captures === "object" && Array.isArray(s.assumptions) && Array.isArray(s.log); }

  function load() {
    var mode = readMode();
    if (mode === "off") return memory || (memory = empty());
    var s = store(mode), raw = null;
    try { raw = s && s.getItem(KEY); } catch (e) { raw = null; }
    if (!raw) return empty();
    try { var parsed = JSON.parse(raw); return valid(parsed) ? Object.assign(empty(), parsed) : empty(); } catch (e) { return empty(); }
  }
  function save(state) {
    state.updated = today();
    var mode = readMode();
    if (mode === "off") { memory = state; return true; }
    try { store(mode).setItem(KEY, JSON.stringify(state)); return true; } catch (e) { return false; }
  }
  function setMode(mode) {
    var state = load();
    try { window.localStorage.removeItem(KEY); window.localStorage.removeItem(MODE_KEY); } catch (e) { /* blocked */ }
    try { window.sessionStorage.removeItem(KEY); window.sessionStorage.removeItem(MODE_KEY); } catch (e) { /* blocked */ }
    if (mode === "device" || mode === "session") {
      try { store(mode).setItem(MODE_KEY, mode); } catch (e) { return false; }
      memory = null;
      return save(state);
    }
    memory = state;
    return true;
  }
  function clearAll() {
    try { window.localStorage.removeItem(KEY); window.localStorage.removeItem(MODE_KEY); } catch (e) { /* blocked */ }
    try { window.sessionStorage.removeItem(KEY); window.sessionStorage.removeItem(MODE_KEY); } catch (e) { /* blocked */ }
    memory = empty();
  }
  function capture(tool, data) {
    var state = load();
    state.captures[tool] = { at: today(), basis: data.basis, summary: data.summary, shared: data.shared || {}, inputs: data.inputs };
    return save(state);
  }
  // Values tools can reuse: the most recent capture wins for each key.
  function shared(state) {
    state = state || load();
    var out = {};
    Object.keys(state.captures).forEach(function (tool) {
      var c = state.captures[tool];
      Object.keys(c.shared || {}).forEach(function (k) {
        var v = c.shared[k];
        if (v === null || v === undefined || v === "") return;
        if (!out[k] || out[k].at <= c.at) out[k] = { value: v, tool: tool, basis: c.basis, at: c.at };
      });
    });
    return out;
  }
  function done(state) {
    state = state || load();
    var d = {};
    Object.keys(state.captures).forEach(function (t) { d[t] = true; });
    Object.keys(state.marks || {}).forEach(function (t) { d[t] = true; });
    return d;
  }

  var BASIS = { assumption: "افتراض", estimate: "تقدير", measured: "قياس فعلي" };
  var API = { load: load, save: save, mode: readMode, setMode: setMode, clear: clearAll, capture: capture, shared: shared, done: done, BASIS: BASIS };
  window.SAAEAWorkspace = API;

  function esc(s) { return String(s === null || s === undefined ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text !== undefined) n.textContent = text;
    return n;
  }

  // ---- On a tool page: the bar above the form -----------------------------------------------------------
  function toolBar() {
    var form = document.getElementById("tool"), bar = form && form.querySelector(".wsbar");
    if (!bar) return;
    bar.hidden = false;
    var note = bar.querySelector(".ws-note"), tool = form.getAttribute("data-tool");
    var existing = load().captures[tool];
    if (existing) bar.querySelector("#basis").value = existing.basis || bar.getAttribute("data-basis-default");
    function say(html) { note.innerHTML = html; }
    bar.querySelector(".ws-fill").addEventListener("click", function () {
      var values = shared(), filled = [];
      Array.prototype.forEach.call(form.querySelectorAll("[data-share]"), function (input) {
        var v = values[input.getAttribute("data-share")];
        if (!v || v.tool === tool) return;
        input.value = typeof v.value === "number" ? String(Math.round(v.value * 10000) / 10000) : v.value;
        var label = input.closest("label"), name = label ? label.querySelector("span").textContent : input.getAttribute("data-share");
        filled.push(esc(name) + " (" + (BASIS[v.basis] || "—") + ")");
      });
      if (window.SAAEAVentureRun) window.SAAEAVentureRun();
      say(filled.length ? "مُلئ من ملف المشروع: " + filled.join("، ") + "." : 'لا قيم مرتبطة في ملف المشروع بعد. <a href="workspace.html">ما ملف المشروع؟</a>');
    });
    bar.querySelector(".ws-save").addEventListener("click", function () {
      var result = form.__venture;
      if (!result) { say("صحّح المدخلات أولاً، ثم احفظ."); return; }
      function commit() {
        var ok = capture(tool, { basis: bar.querySelector("#basis").value, summary: result.summary, shared: result.shared, inputs: result.inputs });
        say(ok ? 'حُفظت النتيجة في <a href="workspace.html">ملف المشروع</a>.' : "تعذّر الحفظ: التخزين في هذا المتصفح ممتلئ أو محجوب.");
      }
      if (readMode() !== "off") { commit(); return; }
      say("");
      var box = el("span", { "class": "ws-ask" });
      box.appendChild(document.createTextNode("ملف المشروع غير مفعّل. أين نحفظه؟ "));
      [["session", "حتى أغلق المتصفح"], ["device", "في هذا المتصفح"]].forEach(function (m) {
        var b = el("button", { type: "button" }, m[1]);
        b.addEventListener("click", function () { setMode(m[0]); commit(); });
        box.appendChild(b);
      });
      var more = el("a", { href: "workspace.html" }, "ما الفرق؟");
      box.appendChild(more);
      note.appendChild(box);
    });
  }

  // ---- On the journey page: what is done and what is next ------------------------------------------------
  function journey() {
    var nextBox = document.querySelector(".ws-next");
    if (!nextBox || !window.SAAEAVenture) return;
    var state = load(), d = done(state);
    Array.prototype.forEach.call(document.querySelectorAll(".cards li[data-tool]"), function (li) {
      if (d[li.getAttribute("data-tool")]) { li.classList.add("is-done"); li.querySelector(".done").hidden = false; }
    });
    if (readMode() === "off" || !Object.keys(d).length) return;
    var next = window.SAAEAVenture.nextTool(d);
    var en = document.documentElement.lang === "en";
    if (!next) { nextBox.textContent = en ? "Every tool in the journey is in your workspace." : "كل أدوات الرحلة في ملف مشروعك."; nextBox.hidden = false; return; }
    var a = document.querySelector('.cards li[data-tool="' + next.tool + '"] a');
    if (!a) return;
    nextBox.innerHTML = (en ? "<b>Next for your venture:</b> " : "<b>التالي لمشروعك:</b> ") + '<a href="' + a.getAttribute("href") + '">' + esc(a.querySelector(".t").textContent) + "</a>";
    nextBox.hidden = false;
  }

  // ---- The workspace page ---------------------------------------------------------------------------------
  var PROFILE = [["name", "اسم المشروع", "text"], ["sector", "القطاع", "text"], ["city", "المدينة", "text"],
                 ["stage", "المرحلة", "sel", [["", "اختر"], ["idea", "فكرة أتحقق منها"], ["mvp", "أستعد لإطلاق منتج أولي"], ["launched", "أطلقت ولدي عملاء أوائل"], ["sme", "منشأة قائمة تضيف خدمة بالذكاء الاصطناعي"]]],
                 ["problem", "المشكلة", "area"], ["customer", "العميل", "area"], ["value", "القيمة المقدمة", "area"], ["notes", "ملاحظات", "area"]];
  var STATUS = { open: "مفتوح", confirmed: "تأكد", refuted: "ثبت خطؤه" };
  var KIND = { milestone: "محطة", decision: "قرار" };

  function workspacePage() {
    var app = document.getElementById("ws-app");
    if (!app) return;
    var meta = JSON.parse(document.getElementById("ws-meta").textContent);
    var status = document.querySelector(".ws-status");
    var radios = document.querySelectorAll('input[name="ws-mode"]');
    var state = load();
    function persist(msg) { var ok = save(state); if (!ok) status.textContent = "تعذّر الحفظ: التخزين ممتلئ أو محجوب."; else if (msg) status.textContent = msg; }
    function showMode() {
      var m = readMode();
      Array.prototype.forEach.call(radios, function (r) { r.checked = r.value === m; });
      status.textContent = { off: "لا يُحفظ شيء: ما تكتبه هنا يختفي حين تغلق الصفحة.", session: "يُحفظ في هذا التبويب حتى تغلق المتصفح.", device: "يُحفظ في هذا المتصفح على هذا الجهاز حتى تحذفه." }[m];
    }
    Array.prototype.forEach.call(radios, function (r) {
      r.addEventListener("change", function () {
        var from = readMode();
        if (from === "device" && r.value !== "device" && !window.confirm("سيُحذف الملف من التخزين الدائم في هذا المتصفح. متابعة؟")) { showMode(); return; }
        setMode(r.value); state = load(); showMode(); render();
      });
    });

    function render() {
      // Profile
      var prof = document.getElementById("ws-profile"); prof.textContent = "";
      PROFILE.forEach(function (f) {
        var lab = el("label", { "class": "fld" + (f[2] === "area" ? " wide" : "") }); lab.appendChild(el("span", {}, f[1]));
        var input;
        if (f[2] === "sel") { input = el("select"); f[3].forEach(function (o) { var op = el("option", { value: o[0] }, o[1]); input.appendChild(op); }); }
        else if (f[2] === "area") input = el("textarea", { rows: "2", dir: "auto" });
        else input = el("input", { type: "text", dir: "auto" });
        input.value = state.venture[f[0]] || "";
        input.addEventListener("input", function () { state.venture[f[0]] = input.value; persist(); });
        lab.appendChild(input); prof.appendChild(lab);
      });
      // Progress
      var prog = document.getElementById("ws-progress"); prog.textContent = "";
      var d = done(state), V = window.SAAEAVenture;
      var list = el("ol", { "class": "progress" });
      V.stageProgress(d).forEach(function (sp) {
        var st = meta.stages.filter(function (s) { return s.id === sp.stage; })[0];
        var li = el("li"); li.appendChild(el("b", {}, st.ar + " (" + sp.done + " / " + sp.total + ")"));
        var ul = el("ul");
        V.JOURNEY[sp.stage].forEach(function (tid) {
          var t = meta.tools[tid], item = el("li"), a = el("a", { href: t.href }, t.ar);
          item.appendChild(a);
          if (state.captures[tid]) item.appendChild(el("span", { "class": "tag ok" }, "محفوظة"));
          else if (state.marks[tid]) item.appendChild(el("span", { "class": "tag" }, "استُخدمت"));
          if (tid.indexOf("classic:") === 0) {
            var b = el("button", { type: "button", "class": "mini" }, state.marks[tid] ? "ألغِ العلامة" : "علّمها مستخدمة");
            b.addEventListener("click", function () { if (state.marks[tid]) delete state.marks[tid]; else state.marks[tid] = today(); persist(); render(); });
            item.appendChild(b);
          }
          ul.appendChild(item);
        });
        li.appendChild(ul); list.appendChild(li);
      });
      prog.appendChild(list);
      var next = V.nextTool(d);
      if (next) { var np = el("p"); np.innerHTML = "<b>التالي:</b> "; np.appendChild(el("a", { href: meta.tools[next.tool].href }, meta.tools[next.tool].ar)); prog.appendChild(np); }
      // Captures
      var caps = document.getElementById("ws-captures"); caps.textContent = "";
      var ids = Object.keys(state.captures);
      if (!ids.length) caps.appendChild(el("p", { "class": "fine" }, "لا نتائج محفوظة بعد. في أي أداة اضغط «أضف النتيجة إلى ملف المشروع»."));
      ids.forEach(function (tid) {
        var c = state.captures[tid], t = meta.tools[tid] || { ar: tid, href: "#" }, box = el("div", { "class": "cap" });
        var h = el("h3"); h.appendChild(el("a", { href: t.href }, t.ar)); box.appendChild(h);
        var info = el("p", { "class": "fine" });
        info.appendChild(el("span", { "class": "tag basis-" + c.basis }, BASIS[c.basis] || "—"));
        info.appendChild(document.createTextNode(" حُفظت " + c.at));
        box.appendChild(info);
        var tb = el("table", { "class": "res small" });
        (c.summary || []).forEach(function (r) { var tr = el("tr"); tr.appendChild(el("th", {}, r[0])); tr.appendChild(el("td", { dir: "auto" }, r[1])); tb.appendChild(tr); });
        box.appendChild(tb);
        var del = el("button", { type: "button", "class": "mini" }, "احذف هذه النتيجة");
        del.addEventListener("click", function () { delete state.captures[tid]; persist(); render(); });
        box.appendChild(del); caps.appendChild(box);
      });
      // Assumptions and evidence
      editable("ws-assumptions", state.assumptions, [["text", "الجملة", "text"], ["basis", "الأساس", "sel", BASIS], ["evidence", "الدليل أو مصدره", "text"], ["status", "الحالة", "sel", STATUS], ["date", "التاريخ", "date"]],
               function () { return { text: "", basis: "assumption", evidence: "", status: "open", date: today() }; }, "أضف افتراضاً أو دليلاً");
      editable("ws-log", state.log, [["date", "التاريخ", "date"], ["type", "النوع", "sel", KIND], ["text", "ما حدث أو ما قُرِّر ولماذا", "text"]],
               function () { return { date: today(), type: "decision", text: "" }; }, "أضف محطة أو قراراً");
    }

    function editable(id, list, cols, blank, addLabel) {
      var box = document.getElementById(id); box.textContent = "";
      var wrap = el("div", { "class": "scroll", tabindex: "0" }), tb = el("table", { "class": "grid" }), head = el("tr");
      cols.forEach(function (c) { head.appendChild(el("th", { scope: "col" }, c[1])); });
      head.appendChild(el("td", {}, ""));
      var thead = el("thead"); thead.appendChild(head); tb.appendChild(thead);
      var body = el("tbody");
      list.forEach(function (item, i) {
        var tr = el("tr");
        cols.forEach(function (c) {
          var td = el("td"), input;
          if (c[2] === "sel") { input = el("select", { "aria-label": c[1] + " " + (i + 1) }); Object.keys(c[3]).forEach(function (k) { input.appendChild(el("option", { value: k }, c[3][k])); }); }
          else input = el("input", { type: c[2] === "date" ? "date" : "text", dir: c[2] === "date" ? "ltr" : "auto", "aria-label": c[1] + " " + (i + 1) });
          input.value = item[c[0]] || "";
          input.addEventListener("input", function () { item[c[0]] = input.value; persist(); });
          input.addEventListener("change", function () { item[c[0]] = input.value; persist(); });
          td.appendChild(input); tr.appendChild(td);
        });
        var td = el("td"), del = el("button", { type: "button", "class": "mini", "aria-label": "احذف السطر " + (i + 1) }, "احذف");
        del.addEventListener("click", function () { list.splice(i, 1); persist(); render(); });
        td.appendChild(del); tr.appendChild(td); body.appendChild(tr);
      });
      tb.appendChild(body); wrap.appendChild(tb); box.appendChild(wrap);
      var add = el("button", { type: "button" }, addLabel);
      add.addEventListener("click", function () { list.push(blank()); persist(); render(); var inputs = box.querySelectorAll("tbody tr:last-child input"); if (inputs.length) inputs[inputs.length > 1 && cols[0][2] === "date" ? 1 : 0].focus(); });
      var p = el("p", { "class": "btns" }); p.appendChild(add); box.appendChild(p);
    }

    // Export
    function markdown() {
      var v = state.venture, lines = [], V = window.SAAEAVenture, d = done(state);
      var cell = function (s) { return String(s === null || s === undefined || s === "" ? "—" : s).replace(/\|/g, "/").replace(/\n/g, " "); };
      lines.push("# ملف المشروع: " + (v.name || "بلا اسم"), "");
      lines.push("> صُدِّر من أدوات رحلة المشروع في الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي بتاريخ " + today() + ". المحتوى كله أدخله المؤسس؛ كل رقم موسوم بأساسه، وما وُسم «افتراضاً» أو «تقديراً» لم يُقَس. ليس استشارة قانونية أو مالية أو تنظيمية.", "");
      lines.push("## تعريف المشروع", "", "| البند | القيمة |", "|---|---|");
      PROFILE.forEach(function (f) { var val = v[f[0]]; if (f[2] === "sel") { var o = f[3].filter(function (x) { return x[0] === val; })[0]; val = o && val ? o[1] : ""; } lines.push("| " + f[1] + " | " + cell(val) + " |"); });
      lines.push("", "## التقدم في الرحلة", "");
      V.stageProgress(d).forEach(function (sp) {
        var st = meta.stages.filter(function (s) { return s.id === sp.stage; })[0];
        lines.push("- **" + st.n + ". " + st.ar + "** (" + sp.done + " / " + sp.total + "): " + V.JOURNEY[sp.stage].map(function (t) { return meta.tools[t].ar + (d[t] ? " ✓" : ""); }).join("، "));
      });
      var nx = V.nextTool(d);
      if (nx) lines.push("", "التالي: " + meta.tools[nx.tool].ar);
      lines.push("", "## نتائج الأدوات", "");
      var ids = Object.keys(state.captures);
      if (!ids.length) lines.push("لا نتائج محفوظة.");
      ids.forEach(function (tid) {
        var c = state.captures[tid];
        lines.push("### " + (meta.tools[tid] ? meta.tools[tid].ar : tid), "", "حُفظت " + c.at + " · الأساس: **" + (BASIS[c.basis] || "—") + "**", "", "| البند | القيمة |", "|---|---|");
        (c.summary || []).forEach(function (r) { lines.push("| " + cell(r[0]) + " | " + cell(r[1]) + " |"); });
        lines.push("");
      });
      lines.push("## الافتراضات والأدلة", "");
      var groups = [["ما قِيس فعلاً", function (a) { return a.basis === "measured"; }], ["ما زال افتراضاً أو تقديراً", function (a) { return a.basis !== "measured"; }]];
      groups.forEach(function (g) {
        var rows = state.assumptions.filter(g[1]);
        lines.push("### " + g[0], "");
        if (!rows.length) { lines.push("لا شيء.", ""); return; }
        lines.push("| الجملة | الأساس | الدليل | الحالة | التاريخ |", "|---|---|---|---|---|");
        rows.forEach(function (a) { lines.push("| " + [cell(a.text), BASIS[a.basis] || "—", cell(a.evidence), STATUS[a.status] || "—", cell(a.date)].join(" | ") + " |"); });
        lines.push("");
      });
      lines.push("## المحطات والقرارات", "");
      if (!state.log.length) lines.push("لا شيء.");
      state.log.slice().sort(function (a, b) { return (a.date || "") < (b.date || "") ? -1 : 1; }).forEach(function (l) { lines.push("- " + cell(l.date) + " · " + (KIND[l.type] || "") + ": " + cell(l.text)); });
      lines.push("", "---", "", "Venture dossier exported from the SAAEA Venture Toolkit. Every figure carries its basis (assumption, estimate or measured); entries were typed by the founder. Not legal, financial or regulatory advice.", "");
      return lines.join("\n");
    }
    function download(name, text, type) {
      var blob = new Blob([text], { type: type }), url = URL.createObjectURL(blob), a = el("a", { href: url, download: name });
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    }
    document.getElementById("ws-md").addEventListener("click", function () { download("venture-dossier-" + today() + ".md", markdown(), "text/markdown;charset=utf-8"); });
    document.getElementById("ws-json").addEventListener("click", function () { download("venture-workspace-" + today() + ".json", JSON.stringify(state, null, 1), "application/json"); });
    document.getElementById("ws-import").addEventListener("change", function (e) {
      var file = e.target.files && e.target.files[0];
      if (!file) return;
      var reader = new FileReader();
      reader.onload = function () {
        var parsed = null;
        try { parsed = JSON.parse(reader.result); } catch (err) { parsed = null; }
        if (!valid(parsed)) { status.textContent = "الملف ليس نسخة احتياطية صالحة من ملف المشروع."; return; }
        if (!window.confirm("ستستبدل النسخة الملف الحالي. متابعة؟")) return;
        state = Object.assign(empty(), parsed); persist("استُعيدت النسخة."); render();
      };
      reader.readAsText(file);
      e.target.value = "";
    });
    document.getElementById("ws-print").addEventListener("click", function () {
      var box = document.getElementById("ws-dossier");
      box.innerHTML = window.SAAEAMarkdownLite(markdown());
      document.body.classList.add("ws-printing");
      window.addEventListener("afterprint", function off() { document.body.classList.remove("ws-printing"); window.removeEventListener("afterprint", off); });
      window.print();
    });
    document.getElementById("ws-clear").addEventListener("click", function () {
      if (!window.confirm("سيُحذف ملف المشروع كله من هذا المتصفح، ولا يمكن التراجع. متابعة؟")) return;
      clearAll(); state = load(); showMode(); render(); status.textContent = "حُذف ملف المشروع.";
    });
    showMode();
    app.hidden = false;
    render();
  }

  // A small Markdown-to-HTML for the print view: headings, tables, lists, quotes and paragraphs, all escaped.
  window.SAAEAMarkdownLite = function (md) {
    var out = [], lines = md.split("\n"), i = 0;
    var inline = function (s) { return esc(s).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>"); };
    while (i < lines.length) {
      var line = lines[i];
      if (/^#{1,3} /.test(line)) { var lvl = line.match(/^#+/)[0].length; out.push("<h" + (lvl + 1) + ">" + inline(line.replace(/^#+ /, "")) + "</h" + (lvl + 1) + ">"); i++; continue; }
      if (/^\|/.test(line)) {
        var rows = [];
        while (i < lines.length && /^\|/.test(lines[i])) { if (!/^\|[-| ]+\|$/.test(lines[i])) rows.push(lines[i]); i++; }
        out.push("<table>" + rows.map(function (r, k) { var tag = k ? "td" : "th"; return "<tr>" + r.slice(1, -1).split("|").map(function (c) { return "<" + tag + ">" + inline(c.trim()) + "</" + tag + ">"; }).join("") + "</tr>"; }).join("") + "</table>");
        continue;
      }
      if (/^- /.test(line)) { var items = []; while (i < lines.length && /^- /.test(lines[i])) { items.push("<li>" + inline(lines[i].slice(2)) + "</li>"); i++; } out.push("<ul>" + items.join("") + "</ul>"); continue; }
      if (/^> /.test(line)) { out.push("<blockquote>" + inline(line.slice(2)) + "</blockquote>"); i++; continue; }
      if (line === "---") { out.push("<hr>"); i++; continue; }
      if (line.trim()) out.push("<p>" + inline(line) + "</p>");
      i++;
    }
    return out.join("\n");
  };

  function start() { toolBar(); journey(); workspacePage(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
