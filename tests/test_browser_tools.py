# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The browser tools (tools.html) must give the same figures as the toolkit's Python scripts.

assets/site/tools-core.js is run under Node on the same inputs as each script's compute(), and every
figure is compared. The opportunity scorer has no Python twin, so its weights are checked against the
table in toolkit template 2 and its results against hand-worked cases. Needs Node 18 or newer, like
tools/build_pages.py.
"""
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLKIT = os.path.join(ROOT, "04-entrepreneur-toolkit")
CORE = os.path.join(ROOT, "assets", "site", "tools-core.js")
NODE = shutil.which("node")


def script(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(TOOLKIT, name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def js(calls):
    """Run a list of [function, args] in tools-core.js and return the results (or {'error': message})."""
    program = """
const T = require(%s);
const calls = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = calls.map(([fn, args]) => { try { return T[fn](...args); } catch (e) { return {error: e.message}; } });
process.stdout.write(JSON.stringify(out, (k, v) => (typeof v === 'number' && !isFinite(v)) ? null : v));
""" % json.dumps(CORE)
    result = subprocess.run([NODE, "-e", program], input=json.dumps(calls), capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def close(test, a, b, label):
    if b is None or (isinstance(b, float) and math.isnan(b)):
        test.assertIsNone(a, label)
    else:
        test.assertAlmostEqual(a, b, places=9, msg=label)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the browser tools")
class CalculatorParity(unittest.TestCase):
    def test_cost_per_resolved_task(self):
        py = script("cost_per_resolved_task")
        base = dict(calls=6, in_tokens=2500, out_tokens=300, in_price=11, out_price=45, tool_cost=0.25, review_rate=0.10,
                    review_minutes=2, minute_cost=0.75, success_rate=0.85, escalation_rate=0.15, escalation_cost=3.0, price=4.0)
        cases = [base, {**base, "success_rate": 0.5, "escalation_rate": 0.5, "price": 0}, {**base, "calls": 1, "review_rate": 1, "price": 25}]
        got = js([["costPerResolvedTask", [c]] for c in cases])
        for case, result in zip(cases, got):
            want = py.compute(**case)
            for key, value in want.items():
                close(self, result[key], value, key)
        sens = js([["costSensitivity", [base]]])[0]
        for row in sens:
            want = py.compute(**{**base, "success_rate": row["success_rate"], "escalation_rate": 1 - row["success_rate"]})
            close(self, row["cost_per_resolved"], want["cost_per_resolved"], "sensitivity")

    def test_cost_rejects_what_the_script_rejects(self):
        bad = dict(calls=6, in_tokens=2500, out_tokens=300, in_price=11, out_price=45, tool_cost=0.25, review_rate=1.5,
                   review_minutes=2, minute_cost=0.75, success_rate=0.85, escalation_rate=0.15, escalation_cost=3.0, price=4.0)
        self.assertIn("error", js([["costPerResolvedTask", [bad]]])[0])
        self.assertIn("error", js([["costPerResolvedTask", [{**bad, "review_rate": 0.1, "success_rate": 0}]]])[0])

    def test_buyer_return(self):
        py = script("buyer_return")
        cases = [dict(tasks=1500, minutes_per_task=3, minute_cost=0.60, fee=1500, returned_tasks=120),
                 dict(tasks=1500, minutes_per_task=3, minute_cost=0.60, fee=1500, returned_tasks=120, approvals=680, approval_minutes=1, setup=1800),
                 dict(tasks=1500, minutes_per_task=3, minute_cost=0.60, fee=2600, returned_tasks=120, returned_minutes=5)]
        got = js([["buyerReturn", [c]] for c in cases])
        for case, result in zip(cases, got):
            want = py.compute(**case)
            for key, value in want.items():
                close(self, result[key], value, key)
        self.assertIn("error", js([["buyerReturn", [dict(cases[0], returned_tasks=2000)]]])[0])

    def test_funnel(self):
        py = script("first_customers_funnel")
        cases = [({"contacted": 40, "replied": 18, "meetings": 10, "offers": 6, "pilots": 3, "paying": 2}, 10),
                 ({"contacted": 25, "replied": 5, "meetings": 5, "offers": 0, "pilots": 0, "paying": 0}, 3)]
        got = js([["funnel", [c, t]] for c, t in cases])
        for (counts, target), result in zip(cases, got):
            want = py.compute(counts, target)
            for (a, b, rate), row in zip(want["rates"], result["rates"]):
                self.assertEqual((a, b), (row["from"], row["to"]))
                close(self, row["rate"], rate, a + "->" + b)
            self.assertEqual((want["weakest"][0], want["weakest"][1]), (result["weakest"]["from"], result["weakest"]["to"]))
            close(self, result["overall"], want["overall"], "overall")
            self.assertEqual(result["contacts_needed"], want["contacts_needed"])
        self.assertIn("error", js([["funnel", [dict(cases[0][0], paying=7), 10]]])[0])

    def test_dilution(self):
        py = script("round_dilution")
        rounds = [(2000000, 8000000, 0.0), (8000000, 32000000, 0.10), (20000000, 120000000, 0.05)]
        result = js([["dilution", [0.9, [{"investment": i, "pre_money": p, "pool": q} for i, p, q in rounds]]]])[0]
        for want, row in zip(py.compute(0.9, rounds), result):
            for key, value in want.items():
                close(self, row[key], value, key)
        self.assertIn("error", js([["dilution", [1.2, [{"investment": 1, "pre_money": 1}]]]])[0])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the browser tools")
class OpportunityScorer(unittest.TestCase):
    def test_weights_match_template_two(self):
        with open(os.path.join(TOOLKIT, "02-ai-opportunity-assessment.md"), encoding="utf-8") as f:
            text = f.read()
        rows = re.findall(r"^\| \*\*[^|]*· ([^*|]+)\*\* \|[^|]*\| (\d) \|", text, re.M)
        criteria = js([["assessOpportunities", [[{"scores": {}}]]]])  # error, but proves the module loads
        self.assertIn("error", criteria[0])
        program = "process.stdout.write(JSON.stringify(require(%s).CRITERIA.map(c => [c.en, c.weight])))" % json.dumps(CORE)
        listed = json.loads(subprocess.run([NODE, "-e", program], capture_output=True, text=True, check=True).stdout)
        self.assertEqual([(en.strip(), int(w)) for en, w in rows], [tuple(x) for x in listed])
        self.assertIn("(max 115)", text)

    def test_ranking_stop_checks_and_weakest_criterion(self):
        ids = ["volume", "pain", "success", "data", "rules", "tolerance", "pay", "reach", "edge"]
        strong = dict.fromkeys(ids, 5)
        good = dict(dict.fromkeys(ids, 4), pay=2, data=2)
        weak = dict.fromkeys(ids, 2)
        r = js([["assessOpportunities", [[{"name": "A", "scores": strong, "stops": [False, True, False, False]},
                                          {"name": "B", "scores": good, "shape": "varying"},
                                          {"name": "C", "scores": weak}]]]])[0]
        self.assertEqual([row["total"] for row in r["rows"]], [115, 4 * 23 - 2 * 3 - 2 * 2, 46])
        self.assertTrue(r["rows"][0]["stopped"])
        self.assertEqual(r["chosen"], 1)  # the strongest is stopped, so the next one is chosen
        self.assertEqual(r["rows"][1]["weakest"], "pay")  # tied lowest; the heavier criterion wins
        none = js([["assessOpportunities", [[{"scores": strong, "stops": [True]}]]]])[0]
        self.assertIsNone(none["chosen"])
        self.assertIn("error", js([["assessOpportunities", [[{"scores": dict(strong, pain=6)}]]]])[0])


class PageWiring(unittest.TestCase):
    def test_tools_page_loads_the_core_and_has_every_tool(self):
        with open(os.path.join(ROOT, "tools.html"), encoding="utf-8") as f:
            page = f.read()
        for tool in ("opportunity", "cost", "return", "funnel", "dilution"):
            self.assertIn('id="%s"' % tool, page)
        self.assertLess(page.index("tools-core.js"), page.index("tools.js\""))
        for name in ("tools.js", "tools-core.js"):  # nothing typed into the tools leaves the browser
            with open(os.path.join(ROOT, "assets", "site", name), encoding="utf-8") as f:
                code = f.read()
            for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage"):
                self.assertNotIn(call, code, name)


if __name__ == "__main__":
    unittest.main()
