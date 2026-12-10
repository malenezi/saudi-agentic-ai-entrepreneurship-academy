# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""English browser tools: tools.en.html and venture/<tool>.en.html.

The English text lives in tools/venture_en.py and in the L(ar, en) calls of tools.js and venture.js. These tests
hold that every Arabic list has an English twin of the same length, that every option has an English label, and
that the English pages are English: no Arabic outside the language switch and the parts that name Arabic pages.
"""
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import venture_data as V  # noqa: E402
import venture_en as VE  # noqa: E402

ARABIC = re.compile(r"[؀-ۿ]")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


def visible_arabic(page):
    """Arabic letters a reader of the English page would see: scripts, styles, attributes and elements marked lang="ar" removed."""
    body = page[page.index("<body"):]
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", body, flags=re.S)
    body = re.sub(r'<(\w+)[^>]*\slang="ar"[^>]*>.*?</\1>', "", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    return ARABIC.findall(body)


class VentureText(unittest.TestCase):
    def test_every_tool_has_english_text_of_the_same_shape(self):
        self.assertEqual(set(VE.TOOLS), {t["id"] for t in V.TOOLS})
        for t in V.TOOLS:
            e = VE.TOOLS[t["id"]]
            for ar, en in (("when_ar", "when"), ("assumptions_ar", "assumptions"), ("limitations_ar", "limitations"),
                           ("outputs_ar", "outputs"), ("links", "links"), ("next", "next")):
                self.assertEqual(len(t[ar]), len(e[en]), "%s: %s" % (t["id"], en))
            self.assertTrue(e["q"] and e["time"], t["id"])
            if t.get("rows"):
                self.assertTrue(e["add"], t["id"])

    def test_every_option_and_text_default_has_an_english_label(self):
        for t in V.TOOLS:
            e = VE.TOOLS[t["id"]]
            fields = list(t["fields"]) + (list(t["rows"]["cols"]) if t.get("rows") else [])
            for fld in fields:
                if fld["kind"] == "sel" and any(ARABIC.search(label) for _v, label in fld["opts"]):
                    names = e.get("opts", {}).get(fld["k"]) or (VE.YESNO if sorted(v for v, _l in fld["opts"]) == ["no", "yes"] else {})
                    for value, _label in fld["opts"]:
                        self.assertIn(str(value), names, "%s.%s: %s" % (t["id"], fld["k"], value))
                if fld["kind"] in ("text", "area") and isinstance(fld["d"], str) and ARABIC.search(fld["d"]) and fld in t["fields"]:
                    self.assertIn(fld["k"], e.get("defaults", {}), "%s.%s" % (t["id"], fld["k"]))


class Pages(unittest.TestCase):
    def test_each_venture_tool_has_an_english_page_in_english(self):
        for t in V.TOOLS:
            name = "%s.en.html" % t["id"]
            page = read("venture", name)
            self.assertIn('<html lang="en" dir="ltr"', page, name)
            self.assertIn('hreflang="ar" href="https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/venture/%s.html"' % t["id"], page, name)
            self.assertNotIn("workspace.js", page, name)  # the English pages do not save results
            self.assertEqual(visible_arabic(page), [], name)
            self.assertIn('href="%s.en.html"' % t["id"], read("venture", "%s.html" % t["id"]), t["id"])

    def test_the_english_tools_page_mirrors_the_arabic_one(self):
        ar, en = read("tools.html"), read("tools.en.html")
        self.assertIn('<html lang="en" dir="ltr"', en)
        for fid in ("opportunity", "cost", "return", "funnel", "dilution"):
            self.assertIn('id="%s"' % fid, en)
        self.assertIn('href="tools.en.html"', ar)
        self.assertEqual(visible_arabic(en), [])

    def test_the_scripts_switch_on_the_page_language(self):
        for name in ("tools.js", "venture.js"):
            script = read("assets", "site", name)
            self.assertIn('document.documentElement.lang === "en"', script, name)
            self.assertIn("function L(ar, en)", script, name)


if __name__ == "__main__":
    unittest.main()
