# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The Venture Toolkit (venture/): its arithmetic, its documented examples, its compliance data, its pages
and its privacy rules.

assets/site/venture-core.js is run under Node. Each calculator is checked against values worked out by hand
here (in Python, independently of the JavaScript), at boundaries and on invalid input; every tool's documented
Saudi example is recomputed from the page defaults; the compliance screen may only show instruments that are
rows of the regulatory register with sources in SOURCES.md; and no Venture Toolkit script may make a request.
Needs Node 18 or newer, like tools/build_pages.py.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_venture  # noqa: E402
import venture_data as VD  # noqa: E402

CORE = os.path.join(ROOT, "assets", "site", "venture-core.js")
WS = os.path.join(ROOT, "assets", "site", "workspace.js")
NODE = shutil.which("node")


def js(calls):
    """Run [function, args] pairs in venture-core.js; return results or {'error': en, 'ar': ar}."""
    program = """
const V = require(%s);
const calls = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = calls.map(([fn, args]) => { try { return typeof V[fn] === 'function' ? V[fn](...args) : V[fn]; } catch (e) { return {error: e.message, ar: e.ar}; } });
process.stdout.write(JSON.stringify(out, (k, v) => (typeof v === 'number' && !isFinite(v)) ? null : v));
""" % json.dumps(CORE)
    result = subprocess.run([NODE, "-e", program], input=json.dumps(calls), capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def one(fn, *args):
    return js([[fn, list(args)]])[0]


def defaults(tool_id):
    """The inputs a tool page starts with, as venture.js reads them."""
    t = build_venture.TOOLS[tool_id]
    fields = {f["k"]: f["d"] for f in t["fields"]}
    rows = [dict(r) for r in t["rows"]["defaults"]] if t.get("rows") else []
    return fields, rows


def compliance_data():
    with open(os.path.join(ROOT, "venture", "compliance.json"), encoding="utf-8") as fh:
        return json.load(fh)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Wilson(unittest.TestCase):
    def test_against_a_hand_computation(self):
        def wilson(x, n, z=1.96):
            p = x / n
            d = 1 + z * z / n
            c = (p + z * z / (2 * n)) / d
            h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
            return max(0, c - h), min(1, c + h)
        for x, n in [(51, 60), (0, 10), (10, 10), (1, 1), (300, 400)]:
            got = one("wilson", x, n)
            lo, hi = wilson(x, n)
            self.assertAlmostEqual(got["low"], lo, places=12)
            self.assertAlmostEqual(got["high"], hi, places=12)
        self.assertIsNone(one("wilson", 0, 0)["low"])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Discovery(unittest.TestCase):
    def iv(self, **kw):
        base = dict(confirmed="yes", last="week", workaround="none", pain=3, commitment="none", evidence="stated")
        base.update(kw)
        return base

    def test_score_by_hand(self):
        rows = [self.iv(workaround="pays", pain=5, evidence="observed"), self.iv(confirmed="partly", last="older", pain=2),
                self.iv(confirmed="no", last="never", pain=1, commitment="trial")]
        r = one("discovery", rows)
        confirm, recent, strong, pain = 1.5 / 3, 1 / 3, 2 / 3, 8 / 3
        self.assertAlmostEqual(r["score"], 100 * (0.3 * confirm + 0.2 * recent + 0.3 * strong + 0.2 * (pain - 1) / 4), places=10)
        self.assertEqual((r["strong"], r["paying"], r["verdict"]), (2, 1, "insufficient"))

    def test_verdicts_and_boundaries(self):
        five = [self.iv(workaround="built", pain=5)] * 5
        self.assertEqual(one("discovery", five)["verdict"], "continue")
        two_strong = [self.iv(workaround="built", pain=5)] * 2 + [self.iv(pain=5)] * 3  # high score, only 2 strong
        self.assertNotEqual(one("discovery", two_strong)["verdict"], "continue")
        self.assertEqual(one("discovery", [self.iv(confirmed="no", last="never", pain=1)] * 5)["verdict"], "change")
        self.assertEqual(one("discovery", [self.iv()] * 4)["verdict"], "insufficient")
        self.assertTrue(one("discovery", [self.iv()] * 5)["mostlyStated"])
        for bad in ([], [self.iv(pain=6)], [self.iv(pain=2.5)], [self.iv(confirmed="maybe")], [self.iv(evidence=None)]):
            self.assertIn("error", one("discovery", bad))
        self.assertTrue(one("discovery", [self.iv(pain=0)])["ar"])  # the page shows an Arabic message


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class AgentFit(unittest.TestCase):
    base = dict(steps="varying", input="unstructured", decisions="judgment", impact="low", licensed="no", rules="yes", volume=100, exceptions=0.1)

    def fit(self, **kw):
        return one("agentFit", dict(self.base, **kw))

    def test_each_rule_in_order(self):
        self.assertEqual(self.fit(licensed="yes")["recommendation"], "human")
        self.assertEqual(self.fit(impact="severe", rules="no")["recommendation"], "human")
        self.assertEqual(self.fit(volume=9)["recommendation"], "manual-now")
        self.assertEqual(self.fit(volume=10)["recommendation"], "agent")  # the threshold is "under 10"
        self.assertEqual(self.fit(steps="fixed", input="structured", decisions="lookup")["recommendation"], "automation")
        self.assertEqual(self.fit(steps="mostly", decisions="choose")["recommendation"], "workflow")
        r = self.fit()
        self.assertEqual((r["recommendation"], r["shape"], r["oversight"]), ("agent", "varying", "sample"))

    def test_oversight_and_warnings(self):
        self.assertEqual(self.fit(impact="severe")["oversight"], "approve-every")
        self.assertEqual(self.fit(exceptions=0.31)["oversight"], "shadow-then-sample")
        self.assertEqual(self.fit(exceptions=0.30)["oversight"], "sample")
        self.assertIn("no-rules", self.fit(rules="no")["warnings"])
        self.assertIn("many-exceptions", self.fit(steps="fixed", input="structured", decisions="lookup", exceptions=0.5)["warnings"])
        for bad in (dict(exceptions=1.5), dict(volume=-1), dict(steps="sometimes"), dict(licensed=True)):
            self.assertIn("error", self.fit(**bad))


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class MvpScope(unittest.TestCase):
    def test_rice_order_and_capacity(self):
        feats = [dict(name="a", reach=100, impact=1, confidence=1, effort=4), dict(name="core", must=True, reach=10, impact=0.25, confidence=0.5, effort=2),
                 dict(name="b", reach=100, impact=2, confidence=0.8, effort=1), dict(name="c", reach=50, impact=3, confidence=0.5, effort=1)]
        r = one("mvpScope", feats, 4)
        self.assertEqual([f["name"] for f in r["order"]], ["core", "b", "c", "a"])  # core first, then 160, 75, 25
        self.assertAlmostEqual(r["order"][1]["rice"], 160)
        self.assertEqual([f["inMvp"] for f in r["order"]], [True, True, True, False])
        self.assertEqual((r["used"], r["cut"], r["coreFits"]), (4, 1, True))

    def test_core_that_does_not_fit_and_bad_input(self):
        r = one("mvpScope", [dict(name="x", must=True, reach=1, impact=1, confidence=1, effort=5)], 3)
        self.assertFalse(r["coreFits"])
        good = dict(reach=1, impact=1, confidence=1, effort=1)
        for feats, cap in ([[good], 0], [[], 5], [[dict(good, impact=4)], 5], [[dict(good, confidence=0.7)], 5], [[dict(good, effort=0)], 5], [[dict(good, reach=-1)], 5]):
            self.assertIn("error", one("mvpScope", feats, cap))
        tie = one("mvpScope", [dict(good, name="first"), dict(good, name="second")], 10)
        self.assertEqual([f["name"] for f in tie["order"]], ["first", "second"])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Quality(unittest.TestCase):
    base = dict(stage="test-set", cases=100, correct=90, wrong_answer=8, wrong_action=0, errors=2, escalated=10, unneeded_escalations=1,
                interventions=5, safety_cases=10, safety_passed=10, p50=3, p95=8, target_success=0.8, max_escalation=0.2, max_intervention=0.1, target_p95=10)

    def q(self, **kw):
        return one("agentQuality", dict(self.base, **kw))

    def test_rates_by_hand(self):
        r = self.q()
        m = r["metrics"]
        self.assertAlmostEqual(m["success"], 0.9)
        self.assertAlmostEqual(m["accuracy"], 90 / 98)
        self.assertAlmostEqual(m["failure"], 0.1)
        self.assertAlmostEqual(m["unneeded"], 0.1)
        self.assertEqual((r["gate"], r["next"], r["small"]), ("advance", "shadow", False))

    def test_gate_order(self):
        self.assertEqual(self.q(safety_passed=9)["gate"], "stop-safety")
        self.assertEqual(self.q(correct=89, wrong_action=1)["gate"], "stop-action")
        self.assertEqual(self.q(cases=20, correct=17, wrong_answer=3, errors=0, escalated=2, interventions=1)["gate"], "more-cases")  # 85% but low bound < 80%
        self.assertEqual(self.q(correct=70, wrong_answer=28)["gate"], "fix")
        self.assertEqual(self.q(p95=12)["gate"], "fix")
        self.assertEqual(self.q(stage="sample")["next"], "limited-live")
        self.assertTrue(self.q(safety_cases=0, safety_passed=0)["noSafetyCases"])

    def test_inconsistent_counts_are_refused(self):
        for bad in (dict(correct=91), dict(escalated=101), dict(unneeded_escalations=11), dict(safety_passed=11), dict(cases=0, correct=0, wrong_answer=0, errors=0),
                    dict(cases=10.5), dict(p50=9, p95=8), dict(target_success=1.2), dict(stage="live")):
            self.assertIn("error", self.q(**bad), bad)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Market(unittest.TestCase):
    def test_sizes_claims_and_cross_check(self):
        r = one("marketSize", dict(som_customers=10, sam_customers=100, tam_customers=1000, tasks_per_month=50, price_per_task=2, som_source="list", top_down=600000))
        self.assertEqual((r["annual_per_customer"], r["som"], r["sam"], r["tam"]), (1200, 12000, 120000, 1200000))
        self.assertEqual(r["claims"]["som"], "sourced")
        self.assertEqual(r["claims"]["tam"], "assumption")
        self.assertAlmostEqual(r["ratio"], 2)
        for bad in (dict(som_customers=11, sam_customers=10, tam_customers=100), dict(som_customers=1, sam_customers=200, tam_customers=100), dict(som_customers=-1, sam_customers=1, tam_customers=1)):
            self.assertIn("error", one("marketSize", dict(bad, tasks_per_month=1, price_per_task=1)))
        self.assertIn("error", one("marketSize", dict(som_customers=1, sam_customers=1, tam_customers=1, tasks_per_month=1, price_per_task=1, top_down=0)))
        zero = one("marketSize", dict(som_customers=0, sam_customers=0, tam_customers=0, tasks_per_month=0, price_per_task=0))
        self.assertIsNone(zero["som_of_sam"])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Pricing(unittest.TestCase):
    def test_four_models_by_hand(self):
        r = one("pricing", dict(tasks=1000, cost_per_task=0.5, sub_fee=800, sub_included=900, sub_overage=1, usage_price=1, outcome_price=3,
                                outcome_rate=0.5, hyb_base=300, hyb_included=200, hyb_price=0.8, customer_cost_today=2000))["models"]
        self.assertAlmostEqual(r["subscription"]["base"]["revenue"], 900)      # 800 + 100 × 1
        self.assertAlmostEqual(r["subscription"]["rows"][0]["revenue"], 800)   # 500 tasks, under the cap
        self.assertAlmostEqual(r["usage"]["base"]["revenue"], 1000)
        self.assertAlmostEqual(r["outcome"]["base"]["revenue"], 1500)
        self.assertAlmostEqual(r["hybrid"]["base"]["revenue"], 940)            # 300 + 800 × 0.8
        self.assertAlmostEqual(r["subscription"]["base"]["margin"], 400)
        self.assertAlmostEqual(r["usage"]["value_share"], 0.5)
        self.assertAlmostEqual(r["subscription"]["worst"]["margin"], 400)     # 1.5×: 1300 − 750 = 550; 0.5×: 800 − 250

    def test_zero_volume_and_bad_input(self):
        r = one("pricing", dict(tasks=0, cost_per_task=1, usage_price=1))
        self.assertIsNone(r["models"]["usage"]["base"]["price_per_task"])
        self.assertIsNone(r["models"]["usage"]["base"]["margin_pct"])
        self.assertIn("error", one("pricing", dict(tasks=10, cost_per_task=-1)))
        self.assertIn("error", one("pricing", dict(tasks=10, cost_per_task=1, outcome_rate=2)))


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Forecast(unittest.TestCase):
    def py(self, p):
        cash, cust, rows = p["cash"], p["customers"], []
        for m in range(1, p["months"] + 1):
            new = p["new_customers"] * (1 + p["growth"]) ** (m - 1)
            cust = cust - cust * p["churn"] + new
            profit = cust * p["arpu"] - cust * p["variable_cost"] - p["fixed"] * (1 + p["fixed_growth"]) ** (m - 1)
            cash += profit + (p["funding"] if m == p["funding_month"] else 0)
            rows.append((profit, cash))
        return rows

    def test_month_by_month_against_python(self):
        p = dict(months=36, cash=50000, customers=2, new_customers=1.5, growth=0.03, churn=0.05, arpu=1200, variable_cost=500, fixed=9000, fixed_growth=0.005, funding=40000, funding_month=7)
        r = one("forecast", p)
        for (profit, cash), row in zip(self.py(p), r["rows"]):
            self.assertAlmostEqual(row["profit"], profit, places=6)
            self.assertAlmostEqual(row["cash"], cash, places=6)
        be = next((i + 1 for i, (pr, _) in enumerate(self.py(p)) if pr >= 0), None)
        ro = next((i + 1 for i, (_, c) in enumerate(self.py(p)) if c < 0), None)
        self.assertEqual((r["break_even"], r["run_out"]), (be, ro))

    def test_runway_and_limits(self):
        r = one("forecast", dict(months=12, cash=10000, customers=0, new_customers=0, arpu=0, fixed=3000))
        self.assertEqual((r["run_out"], r["runway_months"], r["break_even"]), (4, 3, None))
        self.assertEqual(one("forecast", dict(months=1, cash=0, new_customers=0, arpu=0, fixed=0))["break_even"], 1)
        for bad in (dict(months=0), dict(months=61), dict(months=12.5), dict(churn=1.1), dict(growth=-2), dict(funding=100, funding_month=13)):
            self.assertIn("error", one("forecast", dict(dict(months=12, cash=0, new_customers=1, arpu=1, fixed=1), **bad)), bad)


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Pilot(unittest.TestCase):
    crit = [dict(name="t", baseline=100, basis="measured", target=20, direction="down", must=True), dict(name="r", baseline=50, basis="estimate", target=60, direction="up", must=False)]

    def test_design_and_decisions(self):
        r = one("pilot", dict(weeks=6, fee=1200, price=1000, contract_months=12, criteria=self.crit))
        self.assertAlmostEqual(r["fee_share"], 0.1)
        self.assertAlmostEqual(r["criteria"][0]["change"], -0.8)
        self.assertAlmostEqual(r["criteria"][1]["change"], 0.2)
        self.assertEqual((r["unmeasured"], r["anyMust"], r["decision"]), (1, True, None))
        res = lambda a, b: one("pilot", dict(weeks=6, criteria=[dict(self.crit[0], result=a), dict(self.crit[1], result=b)]))["decision"]  # noqa: E731
        self.assertEqual(res(20, 60), "convert")          # the target exactly met counts
        self.assertEqual(res(15, 55), "convert-with-review")
        self.assertEqual(res(25, 70), "stop-or-redesign")
        self.assertEqual(one("pilot", dict(weeks=6, criteria=[dict(self.crit[0], result=10), self.crit[1]]))["decision"], "incomplete")
        self.assertIsNone(one("pilot", dict(weeks=6, criteria=[dict(self.crit[1], baseline=0, target=5)]))["criteria"][0]["change"])

    def test_targets_must_move_the_right_way(self):
        for bad in (dict(target=120), dict(direction="sideways"), dict(basis="guess"), dict(baseline=None)):
            self.assertIn("error", one("pilot", dict(weeks=6, criteria=[dict(self.crit[0], **bad)])), bad)
        self.assertIn("error", one("pilot", dict(weeks=0, criteria=self.crit)))
        self.assertIn("error", one("pilot", dict(weeks=6, criteria=[])))


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class InfraBuildRetention(unittest.TestCase):
    def test_infra_by_hand(self):
        r = one("infraCost", dict(tasks=1000, model_per_task=0.1, messaging_per_task=0.05, tools_per_task=0.05, hosting=100, data_store=50, monitoring=30, other_fixed=20))
        self.assertAlmostEqual(r["monthly"], 400)
        self.assertAlmostEqual(r["per_task"], 0.4)
        self.assertAlmostEqual(r["fixed_share"], 0.5)
        self.assertAlmostEqual(r["curve"][4]["per_task"], (200 + 4000 * 0.2) / 4000)
        self.assertIsNone(one("infraCost", dict(tasks=0))["per_task"])
        self.assertIn("error", one("infraCost", dict(tasks=10, hosting=-5)))
        self.assertIn("error", one("infraCost", dict(tasks=10, region="mars")))

    def test_build_vs_buy_by_hand(self):
        r = one("buildVsBuy", dict(months=12, build_months=1, engineer_month=10000, maintain=200, build_infra=0, buy_setup=1000, buy_monthly=1000, buy_per_task=0, tasks=0))
        self.assertAlmostEqual(r["payback_months"], 9000 / 800)
        self.assertEqual(r["crossing"], 12)           # 10000 + 200m <= 1000 + 1000m first at m = 11.25 → 12
        self.assertAlmostEqual(r["build_total"], 12400)
        self.assertAlmostEqual(r["buy_total"], 13000)
        self.assertEqual(r["cheaper"], "build")
        never = one("buildVsBuy", dict(months=24, build_months=2, engineer_month=18000, maintain=1500, build_infra=300, buy_setup=3000, buy_monthly=900, buy_per_task=0.02, tasks=6000))
        self.assertIsNone(never["payback_months"])
        self.assertEqual(one("buildVsBuy", dict(months=6, buy_setup=500, buy_monthly=10))["payback_months"], 0)
        for bad in (dict(months=0), dict(months=61), dict(months=6, maintain=-1)):
            self.assertIn("error", one("buildVsBuy", bad))

    def test_retention_by_hand(self):
        r = one("retention", dict(customers_start=20, customers_lost=2, customers_new=5, mrr_start=20000, expansion=1000, contraction=500, churned_mrr=2000, gross_margin=0.5, cac=3000))
        self.assertAlmostEqual(r["logo_churn"], 0.1)
        self.assertAlmostEqual(r["grr"], 0.875)
        self.assertAlmostEqual(r["nrr"], 0.925)
        self.assertAlmostEqual(r["lifetime_months"], 10)
        self.assertAlmostEqual(r["ltv"], 5000)
        self.assertAlmostEqual(r["ltv_cac"], 5000 / 3000)
        self.assertAlmostEqual(r["payback_months"], 6)
        self.assertEqual((r["customers_end"], r["small"]), (23, False))
        zero = one("retention", dict(customers_start=5, mrr_start=100))
        self.assertIsNone(zero["lifetime_months"])
        self.assertIsNone(zero["ltv_cac"])
        for bad in (dict(customers_start=0, mrr_start=1), dict(customers_start=2, customers_lost=3, mrr_start=1), dict(customers_start=2, mrr_start=10, churned_mrr=11), dict(customers_start=2, mrr_start=10, gross_margin=1.5)):
            self.assertIn("error", one("retention", bad))

    def test_extreme_values_stay_finite(self):
        big = 1e12
        self.assertAlmostEqual(one("infraCost", dict(tasks=big, model_per_task=1))["per_task"], 1)
        r = one("forecast", dict(months=60, cash=big, customers=big, new_customers=big, growth=0.5, churn=0, arpu=1, fixed=1))
        self.assertTrue(all(row["cash"] is not None for row in r["rows"]))
        self.assertIn("error", one("pricing", dict(tasks="lots", cost_per_task=1)))


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class DocumentedExamples(unittest.TestCase):
    """Every tool's Saudi example says what the page computes from its own defaults."""

    def test_examples_match_the_defaults(self):
        f, rows = defaults("discovery")
        d = one("discovery", [dict(r, pain=int(r["pain"])) for r in rows])
        self.assertEqual((round(d["score"]), d["strong"], d["verdict"]), (68, 3, "adjust"))
        self.assertIn("الدرجة 68", build_venture.TOOLS["discovery"]["example_ar"])
        f, _ = defaults("agent-fit")
        self.assertEqual(one("agentFit", f)["recommendation"], "workflow")
        f, rows = defaults("mvp")
        m = one("mvpScope", [dict(r, impact=float(r["impact"]), confidence=float(r["confidence"])) for r in rows], f["capacity"])
        self.assertEqual((m["used"], len(rows) - m["cut"]), (5, 4))
        f, _ = defaults("quality")
        q = one("agentQuality", f)
        self.assertEqual((q["gate"], round(q["metrics"]["ci"]["low"] * 100)), ("more-cases", 74))
        f, _ = defaults("market")
        self.assertEqual(one("marketSize", f)["som"], 864000)
        f, _ = defaults("pricing")
        p = one("pricing", f)["models"]
        self.assertEqual(round(p["subscription"]["base"]["revenue"]), 1800)
        self.assertEqual(round(p["subscription"]["base"]["margin_pct"]), 38)
        self.assertAlmostEqual(p["outcome"]["base"]["margin_pct"], 7.5)
        f, _ = defaults("forecast")
        fc = one("forecast", f)
        self.assertEqual((fc["break_even"], fc["run_out"], fc["lowest"]["month"], round(fc["lowest"]["cash"], -2)), (15, None, 14, 19500))
        fc8 = one("forecast", dict(f, churn=0.08))
        self.assertEqual((fc8["break_even"], round(fc8["lowest"]["cash"], -2)), (19, 9300))
        f, rows = defaults("pilot")
        pl = one("pilot", dict(f, criteria=rows))
        self.assertEqual((pl["fee_share"], pl["unmeasured"]), (0.1, 1))
        f, _ = defaults("infra")
        inf = one("infraCost", f)
        self.assertEqual((inf["monthly"], round(inf["per_task"], 3), round(inf["fixed_share"] * 100)), (1470, 0.245, 61))
        f, _ = defaults("build-buy")
        bb = one("buildVsBuy", f)
        self.assertEqual(round(bb["build_total"] - bb["buy_total"], -2), 51700)
        f, _ = defaults("retention")
        rt = one("retention", f)
        self.assertEqual((rt["logo_churn"], rt["nrr"], rt["lifetime_months"], rt["ltv"]), (0.125, 0.925, 8, 4560))

    def test_compliance_example(self):
        data = compliance_data()
        answers = {q["id"]: q["default"] for q in data["questions"]}
        r = one("compliance", data, answers, 54000, {1: True, 6: True, 7: True})
        groups = {k: len(v) for k, v in r["groups"].items()}
        self.assertEqual((len(r["hits"]), groups["binding"], groups["guidance"], groups["draft"]), (11, 7, 3, 1))
        self.assertEqual((len(r["have"]), len(r["needed"]), r["vat"]), (3, 7, "below"))
        self.assertEqual([l["when"] for l in r["lawyer"]], ["abroad"])
        self.assertIn("11 وثيقة", build_venture.TOOLS["compliance"]["example_ar"])


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class ComplianceScreen(unittest.TestCase):
    def test_vat_thresholds_and_triggers(self):
        data = compliance_data()
        self.assertEqual(data["vat"], {"mandatory": 375000, "voluntary": 187500})
        status = lambda rev: one("compliance", data, {}, rev, {})  # noqa: E731
        self.assertEqual(status(187500)["vat"], "below")
        self.assertEqual(status(187501)["vat"], "voluntary")
        self.assertEqual(status(375001)["vat"], "mandatory")
        self.assertIsNone(status(None)["vat"])
        self.assertEqual({i["id"] for i in status(200000)["hits"]}, {"vat", "einvoice"})
        self.assertEqual(status(None)["hits"], [])
        self.assertIsNone(status(None)["readiness"])
        self.assertIn("error", status(-1))

    def test_vat_figures_are_the_registers(self):
        with open(os.path.join(ROOT, "02-saudi-market-knowledge-framework", "regulatory-register.md"), encoding="utf-8") as fh:
            register = fh.read()
        self.assertIn("SAR 375,000 and SAR 187,500", register)


class ComplianceData(unittest.TestCase):
    def test_every_instrument_is_in_the_register_and_every_source_in_sources(self):
        data, problems = build_venture.compliance_data()
        self.assertEqual(problems, [])
        with open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8") as fh:
            sources = fh.read()
        for ins in data["instruments"]:
            self.assertIn(ins["status"], ("binding", "guidance", "draft", "program"))
            self.assertTrue(ins["sources"], ins["id"])
            for s in ins["sources"]:
                self.assertIn("| %s |" % s["id"], sources)
                self.assertTrue(s["url"].startswith("https://"), s)
                self.assertRegex(s["checked"], r"^\d{1,2} \w+ 20\d\d")

    def test_checked_dates_are_readings_not_content_dates(self):
        data, _ = build_venture.compliance_data()
        checked = {s["id"]: s["checked"] for i in data["instruments"] for s in i["sources"]}
        self.assertEqual(checked["A52"], "18 November 2026")   # its notes mention 5 November 2026, a consultation date
        self.assertEqual(checked["A266"], "4 December 2026")   # "Gazette pages read 4 Dec 2026"
        self.assertEqual(checked["A137"], "20 November 2026")  # "As returned by search, 20 Nov 2026"
        for date in checked.values():
            self.assertNotIn("2027", date)

    def test_an_unknown_instrument_is_refused(self):
        saved = VD.INSTRUMENTS
        try:
            VD.INSTRUMENTS = saved + [dict(saved[0], id="made-up", register="Digital Services Licensing Regulation", sources=["A99999"])]
            _, problems = build_venture.compliance_data()
        finally:
            VD.INSTRUMENTS = saved
        self.assertEqual(len(problems), 2)  # not a row of the register; source not in SOURCES.md


class BuilderAndPages(unittest.TestCase):
    def test_builder_is_up_to_date(self):
        result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_venture.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_journey_order_matches_the_core(self):
        if not NODE:
            self.skipTest("Node needed")
        self.assertEqual(js([["JOURNEY", []]])[0], {s["id"]: s["tools"] for s in VD.STAGES})
        listed = [t for s in VD.STAGES for t in s["tools"]]
        self.assertEqual(sorted(t for t in listed if not t.startswith("classic:")), sorted(build_venture.TOOLS))
        self.assertEqual(sorted(t for t in listed if t.startswith("classic:")), sorted(VD.CLASSIC))

    def test_next_tool(self):
        if not NODE:
            self.skipTest("Node needed")
        self.assertEqual(one("nextTool", {}), {"stage": "discover", "tool": "discovery"})
        self.assertEqual(one("nextTool", {"discovery": True, "classic:opportunity": True}), {"stage": "discover", "tool": "market"})
        everything = {t: True for s in VD.STAGES for t in s["tools"]}
        self.assertIsNone(one("nextTool", everything))

    def test_tool_pages(self):
        ids = set()
        for t in VD.TOOLS:
            with open(os.path.join(ROOT, "venture", t["id"] + ".html"), encoding="utf-8") as fh:
                page = fh.read()
            self.assertIn('lang="ar" dir="rtl"', page)
            order = [page.index(s) for s in ("venture-core.js", "workspace.js", "venture.js")]
            self.assertEqual(order, sorted(order), t["id"])
            self.assertIn('data-fn="%s"' % t["fn"], page)
            self.assertIn('aria-live="polite"', page)
            for label_for in re.findall(r'<label class="(?:fld|chk)[^"]*" for="([^"]+)"', page):
                self.assertIn('id="%s"' % label_for, page)
            page_ids = re.findall(r'\sid="([^"{]+)"', page)
            self.assertEqual(len(page_ids), len(set(page_ids)), t["id"] + " has a duplicate id")
            ids.add(t["id"])
            for when in ("مختبَر تقنياً", "لم يُجرَّب مع مستخدمين", "ليست استشارة"):
                self.assertIn(when, page)
        self.assertEqual(len(ids), 12)

    def test_every_repository_link_exists(self):
        for t in VD.TOOLS:
            for _, target in t["links"]:
                self.assertTrue(os.path.exists(os.path.join(ROOT, target.split("#")[0])), target)
            for tid, _ in t["next"]:
                self.assertTrue(tid in build_venture.TOOLS or tid in VD.CLASSIC, tid)
        for d in VD.DEFERRED:
            for _, target in d["use"]:
                self.assertTrue(os.path.exists(os.path.join(ROOT, target.split("#")[0])), target)
        for s in VD.STAGES:
            self.assertTrue(os.path.exists(os.path.join(ROOT, "journey", s["journey"])))

    def test_every_tool_is_documented(self):
        for t in VD.TOOLS:
            for key in ("summary_ar", "summary_en", "when_ar", "formulas_ar", "formulas_en", "assumptions_ar", "limitations_ar", "outputs_ar", "example_ar", "example_en", "links", "next"):
                self.assertTrue(t.get(key), "%s lacks %s" % (t["id"], key))
            path = os.path.join(ROOT, "04-entrepreneur-toolkit", "venture-tools", "%02d-%s.md" % (t["n"], t["id"]))
            with open(path, encoding="utf-8") as fh:
                doc = fh.read()
            for heading in ("## المدخلات", "## المعادلات", "## الافتراضات", "## الحدود", "## مثال سعودي", "## الخطوة التالية", "## English"):
                self.assertIn(heading, doc, t["id"])


class Privacy(unittest.TestCase):
    NETWORK = ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "EventSource", "import(", "new Image")

    def read(self, name):
        with open(os.path.join(ROOT, "assets", "site", name), encoding="utf-8") as fh:
            return fh.read()

    def test_no_script_makes_a_request(self):
        for name in ("venture-core.js", "venture.js", "workspace.js"):
            code = self.read(name)
            for call in self.NETWORK:
                self.assertNotIn(call, code, name)

    def test_only_the_workspace_touches_storage(self):
        for name in ("venture-core.js", "venture.js"):
            code = self.read(name)
            for call in ("localStorage", "sessionStorage", "indexedDB", "document.cookie"):
                self.assertNotIn(call, code, name)
        self.assertNotIn("document.cookie", self.read("workspace.js"))
        self.assertNotIn("indexedDB", self.read("workspace.js"))


@unittest.skipUnless(NODE, "Node 18 or newer is needed to run the Venture Toolkit")
class Workspace(unittest.TestCase):
    """workspace.js under Node with stand-in storage: off by default, explicit modes, export escaping."""

    def run_ws(self, body):
        program = """
function mem(fail) { const d = {}; return { getItem: k => { if (fail) throw new Error('blocked'); return k in d ? d[k] : null; },
  setItem: (k, v) => { if (fail) throw new Error('blocked'); d[k] = String(v); }, removeItem: k => { delete d[k]; }, _d: d }; }
const fail = %s;
global.window = { localStorage: mem(fail), sessionStorage: mem(fail), SAAEAVenture: require(%s) };
global.document = { readyState: 'complete', getElementById: () => null, querySelector: () => null, querySelectorAll: () => [] };
require(%s);
const W = window.SAAEAWorkspace, out = {};
%s
process.stdout.write(JSON.stringify(out));
"""
        def go(code, fail=False):
            text = program % ("true" if fail else "false", json.dumps(CORE), json.dumps(WS), code)
            return json.loads(subprocess.run([NODE, "-e", text], capture_output=True, text=True, check=True).stdout)
        return go

    def test_off_by_default_and_nothing_written(self):
        go = self.run_ws(None)
        out = go("W.capture('market', {basis: 'assumption', summary: [['a', 'b']], shared: {arpu: 10}}); out.mode = W.mode(); out.keys = Object.keys(window.localStorage._d).concat(Object.keys(window.sessionStorage._d)); out.shared = W.shared();")
        self.assertEqual(out["mode"], "off")
        self.assertEqual(out["keys"], [])
        self.assertEqual(out["shared"]["arpu"]["value"], 10)  # kept in memory for this page only

    def test_device_mode_persists_and_clear_removes(self):
        go = self.run_ws(None)
        out = go("""W.setMode('device'); W.capture('pricing', {basis: 'estimate', summary: [], shared: {arpu: 1500, cost_per_resolved: 0.74}});
W.capture('retention', {basis: 'measured', summary: [], shared: {arpu: 1600}});
out.stored = JSON.parse(window.localStorage._d['saaea.venture.v1']).captures.pricing.basis; out.mode = W.mode();
const s = W.shared(); out.arpuTool = s.arpu.tool; out.done = W.done();
W.clear(); out.after = Object.keys(window.localStorage._d); out.modeAfter = W.mode();""")
        self.assertEqual((out["stored"], out["mode"]), ("estimate", "device"))
        self.assertIn(out["arpuTool"], ("pricing", "retention"))
        self.assertEqual(set(out["done"]), {"pricing", "retention"})
        self.assertEqual((out["after"], out["modeAfter"]), ([], "off"))

    def test_session_mode_and_corrupt_or_blocked_storage(self):
        go = self.run_ws(None)
        out = go("""W.setMode('session'); out.mode = W.mode(); out.inLocal = Object.keys(window.localStorage._d);
window.sessionStorage.setItem('saaea.venture.v1', '{not json'); out.recovered = W.load().version;""")
        self.assertEqual((out["mode"], out["inLocal"], out["recovered"]), ("session", [], 1))
        blocked = go("out.mode = W.mode(); out.saved = W.capture('mvp', {basis: 'estimate', summary: []}); out.setDevice = W.setMode('device');", fail=True)
        self.assertEqual((blocked["mode"], blocked["saved"], blocked["setDevice"]), ("off", True, False))

    def test_print_view_escapes_what_the_founder_typed(self):
        go = self.run_ws(None)
        out = go("out.html = window.SAAEAMarkdownLite('# <script>x</script>\\n| a | <img src=x onerror=1> |\\n|---|---|\\n| **b** | c |\\n- <b>i</b>');")
        self.assertNotIn("<script>", out["html"])
        self.assertNotIn("<img", out["html"])
        self.assertIn("&lt;script&gt;", out["html"])
        self.assertIn("<b>b</b>", out["html"])


if __name__ == "__main__":
    unittest.main()
