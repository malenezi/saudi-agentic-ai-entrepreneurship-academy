# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The Saudi Startup Readiness Diagnostic: the model is sound, the scoring follows the published rules,
the three sample scenarios give the reports the methodology describes, and the pages are wired correctly.

The scoring engine (assets/site/ssrd-core.js) is run under Node, as the browser runs it.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_diagnostic  # noqa: E402

CORE = os.path.join(ROOT, "assets", "site", "ssrd-core.js")
NODE = shutil.which("node")
MODEL = json.load(open(os.path.join(ROOT, "diagnostic", "model.json"), encoding="utf-8"))
SCENARIOS = {s["id"]: s for s in json.load(open(os.path.join(ROOT, "diagnostic", "scenarios.json"), encoding="utf-8"))["scenarios"]}
Q = {q["id"]: q for q in MODEL["questions"]}


def run(calls):
    program = """
const S = require(%s), model = JSON.parse(require('fs').readFileSync(%s, 'utf8'));
const calls = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(calls.map(([fn, args]) => { try { return S[fn](model, ...args); } catch (e) { return {error: e.message}; } })));
""" % (json.dumps(CORE), json.dumps(os.path.join(ROOT, "diagnostic", "model.json")))
    result = subprocess.run([NODE, "-e", program], input=json.dumps(calls), capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def assess(stage, answers):
    return run([["assess", [stage, answers]]])[0]


class Model(unittest.TestCase):
    def test_model_is_valid_and_outputs_are_current(self):
        model, scenarios = build_diagnostic.load()
        self.assertEqual(build_diagnostic.validate(model, scenarios), [])
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_diagnostic.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_every_level_reads_on_its_own(self):
        """Levels appear alone as plan targets, so none may continue the previous one."""
        for q in MODEL["questions"]:
            for text in q["levels_ar"]:
                self.assertIsNone(re.match(r"و(ال|أ|إ|ج|سجل|قمع|راجع)", text), (q["id"], text))  # "and ..." continuations
            for text in q["levels_en"]:
                self.assertFalse(text.startswith(("And ", "Plus ")), (q["id"], text))

    def test_six_dimensions_five_questions_each_and_every_saudi_question_labelled(self):
        self.assertEqual([d["en"] for d in MODEL["dimensions"]],
                         ["Problem and market validation", "Customer and value proposition", "Business model",
                          "Product and technology", "Saudi market readiness", "Execution and growth"])
        for d in MODEL["dimensions"]:
            self.assertEqual(sum(1 for q in MODEL["questions"] if q["dim"] == d["id"]), 5, d["id"])
        for q in MODEL["questions"]:
            if q["dim"] == "S":
                self.assertIn(q["basis"], MODEL["bases"])
        self.assertEqual({q["basis"] for q in MODEL["questions"] if q["dim"] == "S"}, {"verified", "official", "guidance", "professional"})

    def test_the_validator_catches_a_broken_model(self):
        model, scenarios = build_diagnostic.load()
        broken = json.loads(json.dumps(model))
        broken["questions"][0]["res"] = ["nope"]
        broken["questions"][1]["levels_ar"] = ["a", "b"]
        broken["resources"]["guide1"]["p"] = "guides/missing.md"
        problems = build_diagnostic.validate(broken, scenarios)
        self.assertTrue(any("unknown or missing resource" in p for p in problems))
        self.assertTrue(any("four ar levels" in p for p in problems))
        self.assertTrue(any("does not exist" in p for p in problems))

    def test_saudi_figures_match_the_framework(self):
        """The VAT thresholds quoted in S4 must be the ones the tax page records."""
        with open(os.path.join(ROOT, "02-saudi-market-knowledge-framework", "05-tax-accounting-finance", "tax-basics-for-founders.md"), encoding="utf-8") as f:
            tax = f.read()
        for figure in re.findall(r"\d{3},\d{3}", Q["S4"]["note_ar"]) + re.findall(r"\d{3},\d{3}", Q["S4"]["note_en"]):
            self.assertIn(figure, tax)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the diagnostic")
class Scoring(unittest.TestCase):
    def test_all_top_answers_leave_no_gap_at_any_stage(self):
        best = {q: 3 for q in Q}
        for stage in ("idea", "mvp", "launched", "sme"):
            r = assess(stage, best)
            self.assertEqual((r["criticalGaps"], r["recommendations"], r["plan"]), ([], [], []))
            self.assertEqual(r["met"], r["expected"])
            self.assertTrue(all(d["status"] in ("ready", "later") and d["maturity"] == 100 for d in r["dimensions"]))

    def test_gap_priority_and_criticality_follow_the_published_rules(self):
        answers = {q: 3 for q in Q}
        answers.update({"P1": 0, "B5": 0, "C3": "u"})  # P1 critical w3, B5 w1, C3 w1 unknown
        r = assess("launched", answers)
        rows = {x["id"]: x for x in r["rows"]}
        self.assertEqual(rows["P1"]["gap"], 3)
        self.assertEqual(rows["P1"]["priority"], 3 * 3 * 2)
        self.assertEqual(rows["B5"]["priority"], 2 * 1)
        self.assertEqual(rows["C3"]["priority"], 2 * 1 + 0.5)
        self.assertEqual(r["recommendations"], ["P1", "C3", "B5"])
        self.assertEqual(r["criticalGaps"], ["P1"])
        self.assertEqual(r["unknown"], ["C3"])
        dims = {d["id"]: d for d in r["dimensions"]}
        self.assertEqual(dims["P"]["status"], "gap")       # a critical gap
        self.assertEqual(dims["C"]["status"], "ready")     # 4 of 5 met = 80%, nothing critical
        self.assertEqual(dims["P"]["maturity"], round((0 * 3 + 3 * 2 + 3 * 2 + 3 * 1 + 3 * 2) / (3 * 10) * 100))

    def test_unanswered_counts_as_unknown_and_bad_input_is_refused(self):
        r = assess("idea", {})
        self.assertEqual(len(r["unknown"]), 30)
        self.assertIn("error", assess("idea", {"P1": 4}))
        self.assertIn("error", assess("nowhere", {}))

    def test_the_plan_fits_four_weeks_and_puts_validation_before_building(self):
        step = {"P": 1, "C": 1, "B": 2, "S": 2, "T": 3, "E": 3}
        for s in SCENARIOS.values():
            r = assess(s["stage"], s["answers"])
            per_week = {}
            for item in r["plan"]:
                per_week[item["week"]] = per_week.get(item["week"], 0) + item["days"]
                self.assertTrue(1 <= item["week"] <= 4)
            self.assertTrue(all(days <= 5 for days in per_week.values()), (s["id"], per_week))
            steps = [step[Q[i["id"]]["dim"]] for i in r["plan"]]
            self.assertEqual(steps, sorted(steps), s["id"])
            planned = {i["id"] for i in r["plan"]}
            self.assertEqual(planned | set(r["afterPlan"]), set(r["recommendations"] + r["moreRecommendations"]), s["id"])

    def test_the_same_answers_always_give_the_same_report(self):
        s = SCENARIOS["mvp"]
        a, b = run([["assess", [s["stage"], s["answers"]]], ["assess", [s["stage"], s["answers"]]]])
        self.assertEqual(a, b)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the diagnostic")
class Scenarios(unittest.TestCase):
    def test_idea_founder_is_sent_to_interviews_and_willingness_to_pay_first(self):
        r = assess("idea", SCENARIOS["idea"]["answers"])
        self.assertTrue({"P1", "C2"} <= set(r["recommendations"][:3]))
        self.assertEqual(r["plan"][0]["id"], "P1")  # the plan starts with interviews
        self.assertIn("S1", r["unknown"])
        self.assertEqual({d["id"]: d["status"] for d in r["dimensions"]}["T"], "later")  # no product expected yet
        self.assertFalse(any(Q[i["id"]]["dim"] == "T" for i in r["plan"]))

    def test_mvp_founder_must_test_and_guard_the_agent(self):
        r = assess("mvp", SCENARIOS["mvp"]["answers"])
        for gap in ("T3", "T4", "S2", "C2"):
            self.assertIn(gap, r["criticalGaps"])
        self.assertIn("T3", [i["id"] for i in r["plan"]])

    def test_sme_is_asked_whether_it_needs_an_agent_before_building_one(self):
        r = assess("sme", SCENARIOS["sme"]["answers"])
        self.assertEqual(r["recommendations"][0], "T4")  # the largest gap: nothing stops the agent
        plan = [i["id"] for i in r["plan"]]
        self.assertLess(plan.index("P5"), plan.index("T4"))  # but the plan checks the need first
        dims = {d["id"]: d for d in r["dimensions"]}
        self.assertEqual(dims["T"]["met"], 0)
        saudi = {x["id"]: x for x in r["saudi"]}
        self.assertTrue(saudi["S3"]["met"] and saudi["S4"]["met"])  # registered and invoicing already
        self.assertFalse(saudi["S2"]["met"])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the diagnostic")
class Report(unittest.TestCase):
    def test_link_round_trip(self):
        s = SCENARIOS["sme"]
        code = run([["encode", [s["stage"], s["answers"]]]])[0]
        self.assertRegex(code, r"^s=sme&a=[0-3u]{30}$")
        back = run([["decode", ["#" + code]]])[0]
        self.assertEqual(back, {"stage": "sme", "answers": s["answers"]})

    def test_markdown_report_has_every_section_links_and_the_disclaimer_in_both_languages(self):
        s = SCENARIOS["idea"]
        r = assess(s["stage"], s["answers"])
        ar, en = run([["markdown", [r, "ar", "https://x/"]], ["markdown", [r, "en", "https://x/"]]])
        for heading in ("النتيجة بحسب البعد", "فجوات حرجة", "التوصيات بحسب الأولوية", "خطة 30 يوماً", "اعتبارات السوق السعودي"):
            self.assertIn(heading, ar)
        for heading in ("Results by dimension", "Critical gaps", "Recommendations by priority", "30-day plan", "Saudi market considerations"):
            self.assertIn(heading, en)
        self.assertIn("ليس قراراً استثمارياً", ar)
        self.assertIn("not an investment decision", en)
        self.assertIn("https://x/pages/04-entrepreneur-toolkit/03-customer-discovery.html", en)
        self.assertIn("[" + MODEL["bases"]["professional"]["en"] + "]", en)


class Pages(unittest.TestCase):
    def read(self, name):
        with open(os.path.join(ROOT, name), encoding="utf-8") as f:
            return f.read()

    def test_arabic_page_is_rtl_and_english_page_ltr_and_both_load_the_engine_offline(self):
        ar, en = self.read("diagnostic.html"), self.read("diagnostic.en.html")
        self.assertIn('<html lang="ar" dir="rtl"', ar)
        self.assertIn('<html lang="en" dir="ltr"', en)
        for page in (ar, en):
            self.assertLess(page.index("ssrd-core.js"), page.index("ssrd.js\""))
            self.assertIn('id="ssrd-model"', page)
            self.assertIn('aria-live="polite"', page)
        for name in ("ssrd.js", "ssrd-core.js"):
            code = self.read(os.path.join("assets", "site", name))
            for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage"):
                self.assertNotIn(call, code, name)

    def test_disclaimers_are_on_the_page(self):
        ar, en = self.read("diagnostic.html"), self.read("diagnostic.en.html")
        self.assertIn("ليس قراراً استثمارياً، ولا موافقة نظامية", ar)
        self.assertIn("not an investment decision, a regulatory approval", en)
        self.assertIn("لم يراجعها محامٍ أو مستشار ضريبي", ar)

    def test_every_question_is_reachable_from_the_generated_reference(self):
        md = self.read(os.path.join("diagnostic", "questions.md"))
        for q in MODEL["questions"]:
            self.assertIn("### %s · " % q["id"], md)

    def test_the_diagnostic_is_linked_from_the_landing_pages_tools_and_guides(self):
        self.assertIn("diagnostic.html", self.read("index.html"))
        self.assertIn("diagnostic.en.html", self.read("index.en.html"))
        self.assertIn("diagnostic.html", self.read("tools.html"))
        self.assertIn("diagnostic.html", self.read(os.path.join("guides", "README.md")))
        self.assertIn("diagnostic.html", self.read("sitemap.xml"))


if __name__ == "__main__":
    unittest.main()
