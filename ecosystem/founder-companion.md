# مرشد المؤسس: معمارية مقترحة · Founder Companion architecture

**Status:** 10 December 2026 · Foundations implemented (index, retrieval interface, word-matching finder); AI integration **deferred** pending an owner decision

<div dir="rtl">

الغاية مرشد يكتب له المؤسس «أدير منشأة لوجستية صغيرة وأريد استخدام الوكلاء ولا أعرف من أين أبدأ»، فيفهم سياقه، ويقترح موارد من المرجع، ويشرح سبب كل اقتراح، ويقترح تمريناً وخطوة تالية. **الشرط الذي لا استثناء له:** لا يقترح مورداً غير موجود، ولا يدّعي قدرة ليست في المرجع. ما بُني الآن هو الأساس الذي يضمن ذلك: فهرس موحّد، وواجهة استرجاع، ومطابقة بالكلمات تعمل في المتصفح دون خادم. أما الفهم الدلالي بنموذج لغوي فمؤجل حتى يتخذ صاحب المبادرة قرار التكلفة والاعتمادية الموضح أدناه.

</div>

## What exists now

| Layer | Status | Where |
|---|---|---|
| Resource index with metadata | **Implemented** | `catalog/catalog.json` (427 resources, built by `tools/build_catalog.py`) |
| Problem and output fields for retrieval | **Implemented** where the repository states them | `problem_*`, `use_*`, `out_ar`, `time_*` in the catalog |
| Intent routing to six journeys | **Implemented** | `tools/founder_data.py` (`INTENT_WORDS`) |
| Word-matching finder | **Implemented** | `assets/site/finder.js` on `start.html` |
| Semantic retrieval | Not implemented | Options below |
| Language-model explanation | Not implemented, deferred | Options below |

The finder is honest about what it is: the page says it is word matching, not AI, that it only suggests existing resources, and that it may miss a relevant one described in different words. It weights rare words above common ones (inverse document frequency), a title match above a description match, and something to do (a guide, tool, template, calculator, workflow or exercise) slightly above something to read. Each suggestion shows the words that matched it. It runs entirely in the browser and sends nothing.

## The grounding contract

Whatever produces recommendations in future, it must return only this structure, and the page must render nothing else:

```json
{
  "journey": "opportunity",
  "recommendations": [
    {
      "id": "guides-02-agentic-ai-in-your-business",
      "why": "You described recurring work in an existing business; this guide starts from listing those tasks.",
      "matched": ["business", "recurring"]
    }
  ],
  "activity": "05-agentic-ai-lab-exercises-r5-market-intelligence",
  "next": "quick-wins.html#agent-opportunity"
}
```

Rules the page enforces before rendering:

1. Every `id` must exist in the catalog; an unknown id is dropped, never shown.
2. Title, link, type and evidence level come from the catalog, never from the model. The model may write only `why`.
3. `journey` must be one of the six ids; `next` must be a quick-win anchor that exists.
4. If nothing survives the checks, the page shows the six journeys and the library search, as it does without script.
5. No figure, date, programme or regulation may appear in `why` unless it is in the resource's own catalog fields.

## Options for semantic retrieval

| Option | How | Cost and dependencies | Grounding | Arabic quality |
|---|---|---|---|---|
| **A. Word matching** (current) | `finder.js`, inverse document frequency | None | Complete | Fair; misses synonyms and dialect |
| **B. Better lexical search** | BM25 with an Arabic light stemmer and a synonym list built from the glossaries, computed at build time | None; standard library only | Complete | Good for formal Arabic; dialect still weak |
| **C. Embeddings computed at build time** | A small open multilingual embedding model run in CI produces a vector per resource; the browser embeds the query with the same model through a WebAssembly runtime | One model download (tens of MB) for each visitor who uses it; a JavaScript runtime dependency; CI time | Complete: retrieval only returns catalog ids | Good, including some dialect |
| **D. Language model on top of C** | Retrieve the top 10 with C, then ask a model to choose and explain, constrained to the contract above | A paid API or a hosted model, an API key that cannot sit in a static page, so a small server; per-query cost; a privacy notice for what visitors type | Enforced by the contract, not by the model | Very good |

**Recommendation.** Do B next: it needs no dependency, keeps the site static, and improves Arabic recall. Run moderated sessions with founders (see the [measurement framework](founder-experience.md#measurement-time-to-first-value)) before deciding on C, because the evidence for whether word matching is good enough does not exist yet. Option D changes the project's nature (a server, a key, visitor text leaving the browser) and is a decision for the owner.

## Decisions needed from the owner

1. Whether the project accepts a third-party model download in the browser (option C).
2. Whether the project accepts a server and a paid or hosted model, and the privacy terms for what visitors type (option D).
3. Who reviews recommendation quality, and against which test questions. A starting set: the six journey intentions, the brief's logistics example, and ten real founder questions collected through the "I used this" form.

<div dir="rtl">

## بالعربية باختصار

- **بُني الآن:** فهرس موحّد بحقوله، وتوجيه إلى الرحلات الست، ومطابقة بالكلمات في المتصفح تقول لماذا اقترحت كل مورد، ولا تقترح إلا ما في الفهرس.
- **عقد الإسناد:** أي نموذج مستقبلاً يعيد معرّفات من الفهرس وجملة تعليل فقط، والعنوان والرابط ومستوى الدليل تأتي من الفهرس لا من النموذج.
- **التوصية:** بحث معجمي أفضل دون اعتماديات أولاً، ثم جلسات مع مؤسسين، ثم قرار التضمينات أو النموذج اللغوي، وهذا الأخير قرار لصاحب المبادرة لأنه يتطلب خادماً ومفتاحاً وإشعار خصوصية.

</div>
