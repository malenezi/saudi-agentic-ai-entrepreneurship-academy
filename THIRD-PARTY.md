# Third-party components and attribution

What this repository uses that it did not write, and under what terms. The repository's own licences are [Apache-2.0](LICENSE) for code and [CC BY 4.0](LICENSE-CONTENT.md) for content.

## Runtime dependencies

**None.** Every script, test, calculator and lab runs on Python 3.9 or newer with the standard library only. Nothing is installed with `pip`, and no service, account or key is needed to read, teach or test the materials.

One exception, outside teaching and testing: the builder of the video series in `tools/video_series/` needs packages and programs listed in its README. It is not run by `make check` or by CI.

## Bundled or derived

| Component | Where | Origin and licence |
|---|---|---|
| Slide deck engine and page template | `tools/slides/template.html`, and every built deck in `03-courses/*/slides/*.html` | From [Bayan](https://github.com/malenezi/bayan) (`arabic-html-slides`), by the same author, MIT |
| Markdown renderer for the site's reader | `assets/vendor/marked.min.js`, loaded by `read.html` | [marked](https://github.com/markedjs/marked) 15.0.12, copied unchanged from the npm package, MIT; its copyright notice is kept at the top of the file |
| Web fonts, served by the site itself | `assets/fonts/*.woff2`, declared in `assets/site/fonts.css` | IBM Plex Sans Arabic, IBM Plex Sans and IBM Plex Mono (© IBM Corp.) and Noto Kufi Arabic (© The Noto Project Authors), copied unchanged from the [Fontsource](https://fontsource.org) npm packages on 26 December 2026; SIL Open Font License 1.1, kept in `assets/fonts/OFL-*.txt` |
| Academy brand assets | `assets/brand/` | Made for this repository; CC BY 4.0 with the rest of the content |
| Video series | `assets/videos/*.mp4` | Made for this repository from `tools/video_series/`; CC BY 4.0. Three outside components are inside the rendered files: see the next table |
| Opening photograph of one reference article | `assets/articles/low-fidelity-design-sketchbook.jpg` | Supplied by the Academy's author on 16 December 2026 as a licensed image (original file name `licensed-image.jpeg`). **Not covered by CC BY 4.0**; source and licence terms not yet recorded. See [`assets/articles/README.md`](assets/articles/README.md) |

## Adapted text

Passages rewritten in Arabic for the Saudi context, and two ideas recreated in code, from two MIT-licensed courses and one MIT-licensed tool. Nothing is copied verbatim; each adapted section carries a one-line credit, and the licences' notices are kept below as MIT requires. Read at the commits named on 5 December 2026; Planning with Files on 17 December 2026.

| Where in SAAEA | Adapted from | Licence |
|---|---|---|
| [`journey/gates.md`](journey/gates.md), "the four honest exits from Gate 1" | Panaversity, *The AI-Native Founders Academy*, `step-15-the-idea-gate/README.md` ([learn-ai-native-startup](https://github.com/panaversity/learn-ai-native-startup) at `b955303`) | MIT, © 2026 Panaversity |
| [`04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md`](04-entrepreneur-toolkit/14-paid-pilot-terms-sheet.md), section 0 (sponsor and success agreement) | Same course, `step-26-first-users/README.md`, "The sponsor and the contract of success" | MIT, © 2026 Panaversity |
| [`03-courses/01-opportunity/templates/interview-evidence-pack.md`](03-courses/01-opportunity/templates/interview-evidence-pack.md), section 9 (consent and where evidence is kept) | Same course, `docs/privacy-and-evidence.md` | MIT, © 2026 Panaversity |
| [`04-entrepreneur-toolkit/15-founding-team-sheet.md`](04-entrepreneur-toolkit/15-founding-team-sheet.md) | Same course, `step-08-the-founding-pair/README.md` | MIT, © 2026 Panaversity |
| [Lesson 2.2](03-courses/02-build/lessons/2-2-context-engineering-in-arabic.md), section 7 (four context failures) | Microsoft, *AI Agents for Beginners*, `12-context-engineering/README.md` ([ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) at `aab2f40`) | MIT, © Microsoft Corporation |
| [Lesson 2.5](03-courses/02-build/lessons/2-5-evaluation.md), section 8 (offline and online evaluation) | Same course, `10-ai-agents-production/README.md`, "Agent Evaluation" | MIT, © Microsoft Corporation |
| [Methodology card: platform-first market entry](09-methodology-library/cards/platform-first-entry.md): the three moves, four questions and pivot triggers | Panaversity, `docs/piggyback-protocol-pivot.md` (at `b955303`) | MIT, © 2026 Panaversity |
| [Exercise A4: prototype session](05-agentic-ai-lab/exercises/a4-prototype-session.md) | Panaversity, `step-14-the-prototype-as-a-prop/README.md` | MIT, © 2026 Panaversity |
| [Exercise A5: handover check](05-agentic-ai-lab/exercises/a5-handover-check.md): the idea of judging a handover against a recorded state, where a check passed, the file changed and the next check was cut short. Scenario, files, fingerprint step and script are SAAEA's own: no text or code copied | Planning with Files, `examples/check-handoff/` ([planning-with-files](https://github.com/OthmanAdi/planning-with-files) at `2013e66`), suggested by its author | MIT, © 2026 Ahmad Adi |
| [Lesson 4.4](03-courses/04-scale-and-govern/lessons/4-4-security-for-agentic-systems.md), knowledge-base poisoning and cascading errors; [exercise R7](05-agentic-ai-lab/exercises/r7-agent-red-teaming.md), three added families | Microsoft, `06-building-trustworthy-agents/README.md`, "Understanding Threats" | MIT, © Microsoft Corporation |
| Hash chain, `verify` and `approve` in [`tools/reality_run.py`](tools/reality_run.py) | The idea of tamper-evident receipts and an approval bound to the exact action, from Microsoft, `18-securing-ai-agents/` (at `aab2f40`). Recreated with the standard library: no code copied; the lesson's Ed25519 signatures (`pynacl`, `jcs`) are not used | MIT, © Microsoft Corporation |
| [Weekly KPI sheet](03-courses/04-scale-and-govern/templates/weekly-kpi-sheet-and-change-log.md), section 6 (the fit verdict) | Panaversity, `step-27-the-pmf-verdict/README.md` | MIT, © 2026 Panaversity |
| [Reference venture: switching to another sector](06-case-studies/reference-ventures/saudi-sme-order-operations/switch-sector.md) | Panaversity, `docs/domain-switch-fork.md` | MIT, © 2026 Panaversity |
| [Lesson 2.4](03-courses/02-build/lessons/2-4-choosing-a-model.md), "a small model on your own laptop": the general idea and the hybrid pattern; the figures are SAAEA's own runs | Microsoft, `17-creating-local-ai-agents/README.md` | MIT, © Microsoft Corporation |

Panaversity's course builds on Anthropic's *The Founder's Playbook*, which its licence excludes; nothing from the playbook is adapted here. The SAAEA versions use SAAEA's own examples (Saudi online stores, SAAEA's gates and templates) and make no legal statement the sources did not.

<details><summary>MIT licence notices of the adapted sources</summary>

```text
MIT License

Copyright (c) 2026 Panaversity

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```text
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE
```

```text
MIT License

Copyright (c) 2026 Ahmad Adi

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>

## Inside the rendered videos

| Component | How it is used | Terms |
|---|---|---|
| Piper voice `ar_JO-kareem-medium` | The narration is this voice's output. The voice file itself is not in the repository | Published in the [Piper voices](https://github.com/rhasspy/piper) collection. Its model card names the training data and says only "License: See URL"; no licence file was found at that address on 25 November 2026. **The terms of the training data are therefore not established.** Replace the narration if that is not acceptable for your use |
| `piper-tts` 1.8.0 | Runs the voice | GPL-3.0. It is a tool used to make the files; none of its code is in the repository |
| IBM Plex Sans Arabic, IBM Plex Sans | The lettering in the picture | SIL Open Font License 1.1. The font files are not in the repository |

The music was generated by `tools/video_series/prepare.py` and contains no recording. The logo is cut from the Academy's banner.

## Described, not bundled

The [methodology library](09-methodology-library/README.md) explains frameworks that belong to others. None of their canvases, figures or text is in this repository; each card says so and links to the owner.

| Work | Terms as read | How the library treats it |
|---|---|---|
| Business Model Canvas, Strategyzer | CC BY-SA 3.0 (`SOURCES.md` A187) | Described and linked. Share-alike material is not merged into CC BY 4.0 files |
| Value Proposition Canvas, Strategyzer AG | Copyright; use with credit; adaptations and inclusion in software reserved (A187) | Described and linked. No adapted canvas, and none inside an agent or tool |
| Lean Canvas, Ash Maurya | CC BY-SA 3.0 (A188) | No card yet; will be described and linked |
| The Kanban Guide | CC BY-SA 4.0 (A192) | Described in the Academy's words and linked |
| UML and BPMN, Object Management Group | Published specifications (A197, A200, A44) | Described in the Academy's words. The library's diagrams are its own drawings and reproduce no figure from either specification |
| C4 model, Simon Brown | CC BY 4.0 (A238) | Described in the Academy's words; the library's context diagram is its own drawing |
| Semantic Versioning 2.0.0 | CC BY 3.0 (A249) | Described and linked |
| Google, *Site Reliability Engineering* | CC BY-NC-ND 4.0 (A251) | Described and linked only. No derivative, and nothing from it bundled |
| ISO/IEC/IEEE 29148:2018 | Paid standard (A239) | Named and linked; not read, not reproduced |
| GitHub Spec Kit | A vendor's open-source toolkit (A204) | Named as the source of the method's four phases; not bundled, not tried |
| OpenStax *Entrepreneurship* | CC BY-NC-SA 4.0 on its live pages (A196) | Cited and linked only |

## Loaded at view time, not bundled

| Component | Where | Terms |
|---|---|---|
| IBM Plex Sans Arabic, IBM Plex Sans, Noto Kufi Arabic | The decks, the landing page and the workbook request them from Google Fonts and fall back to system Arabic fonts offline | Published by their projects under the SIL Open Font License 1.1. Check the font's own licence file before redistributing font files |

Opening a deck online therefore contacts Google's font servers. Offline, or where that is not acceptable, the pages work with system fonts.

## Used in automation only

| Component | Where | Terms |
|---|---|---|
| `actions/checkout`, `actions/setup-python` | `.github/workflows/` | GitHub's own actions, under their repository licences |
| Bayan `bidi_lint.py` | Optional local check of Arabic text direction; not required by CI. Run on `read.html` and `index.html` on 21 November 2026: no errors, no warnings | MIT |
| Headless Chrome with Playwright | Used by the authors to render decks and check for overflow; not required to build, test or teach | Their own licences; nothing from them is in the repository |

## Optional services named in the labs

The Course 2 labs run with a built-in simulator and need no service. They can call any chat endpoint that follows the OpenAI chat-completions format. One free local runtime is named as an example ([SOURCES.md](SOURCES.md), A125). Naming it is not a recommendation, and no provider's software or model weights are included here. A model's own licence governs its use.

## Optional tools named in the low-code lab and the runnable templates

The n8n workflow files (`*.n8n.json`) are written for this repository and licensed with its code. They are data for [n8n](https://docs.n8n.io), which is not bundled, not required by `make check`, and installed by the learner under n8n's own licence. Naming it is not a recommendation. The logic tests of the workflows use Node.js when it is installed and are skipped when it is not.

## Names, marks and sources

Company names, product names, standards and official documents referred to in the lessons belong to their owners. Facts taken from them are listed with links in [SOURCES.md](SOURCES.md). Nothing here is endorsed by, or affiliated with, any government body, standards project or company named.

## Examples

Every business, person, message and figure in the worked examples, labs and practice records is invented for teaching and labelled as such. Published cases in `06-case-studies/` are from public sources, cited there.
