# نظام التصميم · The SAAEA design system

<!-- github-only -->
The rules every page of the site follows. One file holds the tokens and shared components (`page.css`); one Python module writes the header, footer and style links of every page (`tools/site_chrome.py`); a test keeps both honest (`tests/test_design_system.py`).
<!-- /github-only -->

كل صفحة في الموقع تقرأ من ملف واحد للألوان والخطوط والمسافات، وتحمل الترويسة والتذييل نفسيهما. هذه الصفحة مرجع من يعدّل الموقع أو يضيف إليه.

## Files

| File | What it holds |
|---|---|
| `fonts.css` | The `@font-face` rules. Fonts are served from `assets/fonts/`; no page asks another host for anything. |
| `page.css` | The core: tokens, base type, layout, site header and footer, breadcrumbs, long-form content, buttons, badges, callouts, form controls. Every page loads it. |
| `home.css`, `founder.css`, `catalog.css`, `library.css`, `tools.css`, `venture.css`, `ssrd.css`, `hub.css`, `workbook.css` | One sheet per page type, on top of `page.css`. They use tokens only: no `:root`, no hex colors. |
| `tools/site_chrome.py` | `assets()`, `header()`, `footer()`, and the one description of the Academy used in metadata, the footer, JSON-LD and `llms.txt`. |
| `tools/build_chrome.py` | Keeps the hand-written pages (`tools.html`, `tools.en.html`, `read.html`, `workbook/index.html`) on the same header and footer. |

The slide decks are a different medium (a 1600 × 900 stage in one file). Their template, `tools/slides/template.html`, restates the same palette and loads the same fonts.

## Typography

| Role | Family | Weights |
|---|---|---|
| Arabic text, interface, headings from `h3` down | IBM Plex Sans Arabic | 400, 600, 700 |
| Latin text and digits, in English pages and inside Arabic lines | IBM Plex Sans | 400, 600, 700 |
| Arabic page and section titles (`h1`, `h2`, brand) only | Noto Kufi Arabic | 700 |
| Code | IBM Plex Mono | 400 |

Why this set: IBM Plex Sans Arabic and IBM Plex Sans are one design, so an English term inside an Arabic sentence sits on the same weight and rhythm, which matters on pages where almost every paragraph mixes the two. Noto Kufi Arabic is kept for titles because it carries the lettering of the Academy's banner. All four are under the SIL Open Font License, so they are self-hosted: eight `woff2` files, split by script with `unicode-range`, so an English page never downloads an Arabic file.

Scale (rem, so a reader's own text size is respected): `--text-xs` 13 · `--text-sm` 14.5 · `--text-md` 16 · `--text-base` 17 (body) · `--text-lg` 19 · `--text-xl` 22 · `--text-2xl` 26 · `--text-3xl` 28 to 38, fluid.
Line height: Arabic body 1.85, English body 1.65; titles 1.4 and 1.25. The values switch with the `lang` attribute, so a block marked `lang="en"` inside an Arabic page is set as English.
Reading measure: text blocks in long-form pages stop at `72ch`; tables and code use the full column.

## Color

From the Academy's banner: its navy and its teal. The amber the site has always used stays as the single accent.

| Token | Value | Use |
|---|---|---|
| `--brand` (`--navy-900`) | `#0a2a4a` | Header, page hero, dark bands |
| `--deep` (`--navy-950`) | `#061a33` | Code blocks, search field on the header |
| `--link` (`--teal-700`) | `#0b6b74` | Links, list markers, interactive text |
| `--focus` (`--teal-500`) | `#1aa3b0` | Focus ring, hero rule, card hover |
| `--accent-ink` (`--amber-700`) | `#b45309` | The primary button; one per view |
| `--accent` (`--amber-600`) | `#d97706` | Current section in the header, callout rule |
| `--ink` / `--muted` | `#14233b` / `#4b5b6e` | Text |
| `--bg` / `--card` / `--surface` / `--line` | `#f7f9fb` / `#ffffff` / `#eef2f6` / `#dfe5ec` | Page, cards, table heads, hairlines |
| `--ok-*`, `--info-*`, `--warn-*`, `--danger-*` | | Evidence badges and tool results only |

Every text pair above is checked against WCAG 2.2 AA (4.5:1) by the test, and field borders and the focus ring against 3:1.

## Space, shape, depth

Spacing steps `--s-1` to `--s-8`: 4, 8, 12, 16, 24, 32, 48, 72 px. Radii: `--r-sm` 4, `--r-md` 8 (buttons, fields, callouts), `--r-lg` 12 (cards), `--r-pill` for badges and filter chips only. Two shadows: `--shadow-1` at rest, `--shadow-2` on hover and for menus. Widths: `--w-doc` 920 px for reading pages, `--w-page` 1140 px for index pages (`class="wide"` on `<body>`).

## Right to left

Arabic is the default direction, written with logical properties throughout (`margin-inline`, `padding-inline-start`, `inset-inline`, `text-align: start`): there is no separate right-to-left sheet. A page or block in English sets `lang="en" dir="ltr"` and the same rules apply mirrored. English terms inside Arabic text are wrapped in `<bdi dir="ltr" lang="en">`. `make rtl` runs Bayan's `bidi_lint` over every page.

## Components

Header (`.top`), footer (`.site-foot`), breadcrumbs (`.crumbs`), page hero (`.hero`), long-form article (`.doc`), buttons (`.btn`, `.btn.line`, `.btn.ghost`), badges (`.badge`, `.lvl`), callouts (`.note`, `.tell`), scrollable table (`.scroll`). A new page type starts from these and adds a sheet only for what is its own.

## Adding a page

1. Generated page: call `chrome.assets()`, `chrome.header()` and `chrome.footer()` from the builder. Hand-written page: add the three `<!-- chrome:… -->` regions and list the page in `tools/build_chrome.py`.
2. One `<h1>`, inside `<main id="main">`. A unique `<title>` and description, and a canonical address.
3. Use tokens. If a value is missing, add the token to `page.css` rather than a literal to the page sheet.
4. Run `make check`.
