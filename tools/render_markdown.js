#!/usr/bin/env node
// Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
// Licensed under the Apache License, Version 2.0
//
// Render the repository's Markdown pages to HTML with the same parser the reader uses (marked, MIT,
// vendored in assets/vendor), and dress them the way read.html does in the browser: heading anchors in
// GitHub's form, links rewritten to the static pages, per-block direction, scrollable tables, Arabic
// code blocks right to left. Called by tools/build_pages.py; not meant to be run by hand.
//
//   stdin:  {"pages": [{"path": "a/b.md", "text": "..."}], "known": ["a/b.md", ...], "repo": "https://github.com/..."}
//   stdout: {"a/b.md": {"html": "...", "title": "...", "description": "...", "lang": "ar"}}
//
// Node 18 or newer, no packages.
"use strict";
const path = require("path");
const { Marked } = require(path.join(__dirname, "..", "assets", "vendor", "marked.min.js"));

const ARABIC = /[؀-ۿ]/g;

function decode(s) {
  return s.replace(/&(amp|lt|gt|quot|#39|#x27);/g, (m, e) => ({ amp: "&", lt: "<", gt: ">", quot: '"', "#39": "'", "#x27": "'" })[e]);
}
function textOf(html) { return decode(html.replace(/<[^>]+>/g, "")); }

// GitHub's heading anchors, as in read.html and tools/check_repo.py.
function slug(text) {
  return text.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N} _-]/gu, "").replace(/ /g, "-");
}

function render(page, known, repo) {
  const depth = page.path.split("/").length;          // pages/<path>.html sits this many folders below the root
  const up = "../".repeat(depth);
  const toPage = (md) => up + "pages/" + encodeURI(md.replace(/\.md$/i, ".html"));
  const toRepo = (p) => up + encodeURI(p);

  // Where a link written in the Markdown file points, seen from the repository root.
  function resolve(href) {
    const url = new URL(href, "https://repo.invalid/" + page.path);
    if (url.host !== "repo.invalid") return null;
    return { path: decodeURIComponent(url.pathname.slice(1)), hash: url.hash };
  }
  function link(href) {
    if (!href || /^[a-z][a-z0-9+.-]*:/i.test(href) || href.charAt(0) === "#") return href;
    const to = resolve(href);
    if (!to) return href;
    if (/\.md$/i.test(to.path)) return known.has(to.path) ? toPage(to.path) + to.hash : repo + "/blob/main/" + encodeURI(to.path) + to.hash;
    if (to.path === "" || /\/$/.test(to.path) || !/\.[A-Za-z0-9]+$/.test(to.path)) {
      const folder = to.path.replace(/\/+$/, ""), readme = (folder ? folder + "/" : "") + "README.md";
      return known.has(readme) ? toPage(readme) + to.hash : repo + "/tree/main/" + encodeURI(folder);
    }
    // Files the site serves itself (pages, pictures, the reader with a query) stay on the site; code and data open on GitHub.
    if (/\.(html?|png|jpe?g|svg|gif|webp|pdf|mp4|csv|json|txt)$/i.test(to.path) || /\.html\?/.test(href)) return toRepo(to.path) + (href.match(/\?[^#]*/) || [""])[0] + to.hash;
    return repo + "/blob/main/" + encodeURI(to.path);
  }
  function source(src) {
    if (!src || /^[a-z][a-z0-9+.-]*:/i.test(src)) return src;
    const to = resolve(src);
    return to ? toRepo(to.path) : src;
  }

  const used = {};
  const marked = new Marked({ gfm: true });
  marked.use({
    walkTokens(token) {
      if (token.type === "link") token.href = link(token.href);
      if (token.type === "image") token.href = source(token.href);
      if (token.type === "html") {
        token.text = token.text.replace(/(<a\b[^>]*\shref=")([^"]*)(")/gi, (m, a, h, b) => a + link(h) + b)
                               .replace(/(<img\b[^>]*\ssrc=")([^"]*)(")/gi, (m, a, s, b) => a + source(s) + b);
        if (token.raw) token.raw = token.text;
      }
    },
    renderer: {
      heading({ tokens, depth }) {
        const inner = this.parser.parseInline(tokens);
        const base = slug(textOf(inner)), n = used[base] || 0;
        used[base] = n + 1;
        return `<h${depth} id="${n ? base + "-" + n : base}">${inner}</h${depth}>\n`;
      },
    },
  });

  let html = marked.parse(page.text);

  // Code blocks: Arabic prose reads right to left and wraps; everything else left to right.
  const blocks = [];
  html = html.replace(/<pre><code([^>]*)>([\s\S]*?)<\/code><\/pre>/g, (m, attrs, body) => {
    const text = decode(body), arabic = (text.match(ARABIC) || []).length;
    const pre = arabic > text.length * 0.3 ? '<pre data-rtl="" dir="rtl">' : '<pre dir="ltr">';
    blocks.push(`${pre}<code${attrs}>${body}</code></pre>`);
    return `\u0000${blocks.length - 1}\u0000`;
  });
  html = html.replace(/<code>/g, '<code dir="ltr">');
  // Each block takes its direction from its own first strong character.
  html = html.replace(/<(h[1-6]|p|li|td|th|blockquote|dt|dd)((?:\s[^>]*)?)>/g, (m, tag, attrs) =>
    /\sdir=/.test(attrs) ? m : `<${tag}${attrs} dir="auto">`);
  html = html.replace(/<table>/g, '<div class="scroll" tabindex="0" role="region" aria-label="جدول قابل للتمرير"><table>').replace(/<\/table>/g, "</table></div>");
  html = html.replace(/\u0000(\d+)\u0000/g, (m, i) => blocks[+i]);
  // Nothing that runs: no scripts, frames, forms or event attributes.
  html = html.replace(/<(script|iframe|object|embed|form)\b[\s\S]*?<\/\1>/gi, "").replace(/<(script|iframe|object|embed|form)\b[^>]*>/gi, "");
  html = html.replace(/(<[a-z][^>]*?)\s+on[a-z]+="[^"]*"/gi, "$1");

  const h1 = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/);
  const title = h1 ? textOf(h1[1]).trim() : page.path;
  let description = "";
  const paras = html.match(/<p[^>]*>([\s\S]*?)<\/p>/g) || [];
  for (const p of paras) {
    const t = textOf(p).replace(/\s+/g, " ").trim();
    if (t.length > 40) { description = t; break; }
  }
  if (description.length > 200) description = description.slice(0, 197).replace(/\s+\S*$/, "") + "…";
  const sample = textOf(html).slice(0, 1200);
  const arabic = (sample.match(ARABIC) || []).length, latin = (sample.match(/[A-Za-z]/g) || []).length;
  return { html, title, description, lang: latin > arabic * 1.5 ? "en" : "ar" };
}

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (d) => { input += d; });
process.stdin.on("end", () => {
  const req = JSON.parse(input), known = new Set(req.known), out = {};
  for (const page of req.pages) out[page.path] = render(page, known, req.repo);
  process.stdout.write(JSON.stringify(out));
});
