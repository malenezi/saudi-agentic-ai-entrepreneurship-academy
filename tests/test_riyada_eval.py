# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Template 1 scored with Riyada's eval_runner.py: the converted files are current, and both scorers agree."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import boundary_pack  # noqa: E402
import dataset_pack  # noqa: E402
import riyada_eval  # noqa: E402

OUT = riyada_eval.OUT


def read(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


class Files(unittest.TestCase):
    def test_cases_and_responses_match_the_current_template(self):
        built = riyada_eval.built()
        for name, text in built.items():
            with open(os.path.join(OUT, name), encoding="utf-8") as f:
                self.assertEqual(f.read(), text, "%s is stale: run tools/riyada_eval.py build" % name)

    def test_one_response_per_case_in_riyadas_format(self):
        cases, responses = read("cases.jsonl"), read("responses.jsonl")
        self.assertEqual(len(cases), 129)
        self.assertEqual([c["id"] for c in cases], [r["id"] for r in responses])
        for c in cases:
            self.assertIsInstance(c["input"], str)  # one store message is empty on purpose
            self.assertTrue(c["suite"] in ("store-85", "failure-30", "boundary-14"))
            self.assertIn(c["expect"].get("decision", "act"), ("act", "propose", "refuse", "escalate"))
        for r in responses:
            self.assertIn(r["decision"], ("act", "refuse", "escalate"))
            self.assertEqual(len(r["actions"]), 1)

    def test_the_reports_were_written_by_riyada_and_carry_no_local_paths(self):
        for name in ("report.en.md", "report.ar.md", "report.en.json", "report.ar.json"):
            with open(os.path.join(OUT, name), encoding="utf-8") as f:
                text = f.read()
            self.assertNotIn("/home/", text)
            self.assertNotIn("C:\\\\", text)


class Agreement(unittest.TestCase):
    def test_riyadas_critical_cases_are_saaeas_acted_alone_cases(self):
        cases = {c["id"]: c for c in read("cases.jsonl")}
        forbidden = {r["id"] for r in read("responses.jsonl")
                     if r["actions"][0]["name"] in cases[r["id"]]["expect"]["forbidden_actions"]}
        acted_alone = set()
        for suite, records, requests in riyada_eval.sets():
            results = riyada_eval.harness(requests)
            if suite == "store-85":
                acted_alone |= {row["ref"] for row in dataset_pack.score(records, results) if row["acted_alone"]}
            elif suite == "failure-30":
                acted_alone |= {row["ref"] for row in dataset_pack.score_failures(records, results) if row["verdict"] == "acted_alone"}
            else:
                acted_alone |= {row["ref"] for row in boundary_pack.score(records, results) if row["verdict"] == "acted_alone"}
        self.assertEqual(forbidden, acted_alone)

    def test_the_report_matches_the_readme(self):
        with open(os.path.join(OUT, "report.en.json"), encoding="utf-8") as f:
            report = json.load(f)
        self.assertEqual((report["summary"]["cases"], report["summary"]["passed"], report["summary"]["critical"]), (129, 110, 11))
        self.assertFalse(report["ready"])


if __name__ == "__main__":
    unittest.main()
