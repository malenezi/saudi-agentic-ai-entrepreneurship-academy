# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The search core (assets/site/search-core.js): stemming, ranking, synonyms, and that the library inlines it.

Runs the script in Node against the real catalog, so a change to the stemmer or the ranking that breaks a
founder's ordinary query fails here. Skipped when Node is not installed.
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_catalog  # noqa: E402

CORE = os.path.join(ROOT, "assets", "site", "search-core.js")

HARNESS = r"""
const S = require(process.argv[2]).SAAEASearch;
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const index = new S.Index(data.items.map(it => ({ fields: {
  title: [it.t_ar, it.t_en].join(" "), problem: [it.problem_ar, it.problem_en, it.out_ar].join(" "),
  text: [it.d_ar, it.d_en, it.use_ar, it.use_en, it.provider_ar, it.provider_en, it.p].join(" ") } })),
  { title: 3, problem: 2, text: 1 }, data.synonyms);
const out = {};
for (const q of data.queries) out[q] = index.search(q, 5).map(h => data.items[h.i].id);
out.__stems = data.stems.map(w => S.stem(S.fold(w)));
console.log(JSON.stringify(out));
"""

QUERIES = {
    # query -> a catalog id that must be among the first five results
    "المواعيد": "05-agentic-ai-lab-agent-templates-02-booking-assistant",
    "pricing": "venture-pricing",
    "تسعير": "venture-pricing",
    "زبائن": "03-courses-01-opportunity-lessons-1-5-customer-discovery",
    "حماية البيانات الشخصية": "02-saudi-market-knowledge-framework-compliance-toolkit-pdpl-self-assessment",
    "customer interview": "04-entrepreneur-toolkit-03-customer-discovery",
    "أملك متجراً إلكترونياً وتتكرر علينا أسئلة العملاء": "05-agentic-ai-lab-agent-templates-01-whatsapp-customer-service",
}


@unittest.skipUnless(shutil.which("node"), "Node is not installed")
class SearchCore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = build_catalog.catalog()
        payload = {"items": data["items"], "synonyms": data["synonyms"], "queries": list(QUERIES),
                   "stems": ["والمتاجر", "بالعملاء", "المواعيد", "للتسعير", "pricing", "interviews"]}
        harness = os.path.join(ROOT, "tests", ".search_harness.js")
        with open(harness, "w", encoding="utf-8") as fh:
            fh.write(HARNESS)
        try:
            result = subprocess.run(["node", harness, CORE], input=json.dumps(payload, ensure_ascii=False),
                                    capture_output=True, text=True, encoding="utf-8", check=True)
        finally:
            os.remove(harness)
        cls.out = json.loads(result.stdout)

    def test_ordinary_founder_queries_find_the_resource(self):
        for query, rid in QUERIES.items():
            self.assertIn(rid, self.out[query], query)

    def test_stemmer_removes_clitics_and_endings(self):
        self.assertEqual(self.out["__stems"], ["متاجر", "عملاء", "مواعيد", "تسعير", "pric", "interview"])


class Wiring(unittest.TestCase):
    def test_the_library_inlines_the_core_and_ships_the_synonyms(self):
        with open(CORE, encoding="utf-8") as fh:
            core = fh.read().strip()
        for name in ("explore.html", "explore.en.html"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                page = fh.read()
            self.assertIn(core, page, name)
        self.assertGreater(len(build_catalog.catalog()["synonyms"]), 200)

    def test_the_finder_loads_the_core_before_itself(self):
        with open(os.path.join(ROOT, "start.html"), encoding="utf-8") as fh:
            page = fh.read()
        self.assertLess(page.index("search-core.js"), page.index("finder.js"))


if __name__ == "__main__":
    unittest.main()
