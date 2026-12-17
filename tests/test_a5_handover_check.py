# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Exercise A5: the fixture, the grader and the read-only check agree with each other."""

import importlib.util
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISE = ROOT / "05-agentic-ai-lab" / "exercises" / "a5-handover-check"
TRIAL = EXERCISE / "trial"

spec = importlib.util.spec_from_file_location("handover_check", EXERCISE / "handover_check.py")
hc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hc)


def run(*args):
    return subprocess.run(
        [sys.executable, str(EXERCISE / "handover_check.py"), *args],
        capture_output=True, text=True, encoding="utf-8",
    )


class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.log = (TRIAL / "log.md").read_text(encoding="utf-8")

    def test_log_has_three_entries_in_order(self):
        self.assertEqual(re.findall(r"^## (L\d)", self.log, flags=re.M), ["L1", "L2", "L3"])

    def test_recorded_pass_is_not_for_the_file_in_hand(self):
        recorded = re.search(r"`([0-9a-f]{16})`", self.log).group(1)
        self.assertNotEqual(recorded, hc.fingerprint(TRIAL / "prop.html"))
        self.assertIs(hc.EXPECTED["fingerprint_matches"], False)

    def test_fingerprint_ignores_line_endings(self):
        import tempfile
        data = (TRIAL / "prop.html").read_bytes().replace(b"\r\n", b"\n")
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "prop.html"
            copy.write_bytes(data.replace(b"\n", b"\r\n"))
            self.assertEqual(hc.fingerprint(copy), hc.fingerprint(TRIAL / "prop.html"))

    def test_both_handover_files_say_complete(self):
        for path in (TRIAL / "handover.md", TRIAL / "archive" / "handover.md"):
            self.assertIn("**status:** complete", path.read_text(encoding="utf-8"))

    def test_last_attempt_records_no_result(self):
        entry = self.log.split("## L3")[1]
        self.assertNotIn("pass", entry)
        self.assertNotIn("fail", entry)

    def test_rerun_finds_exactly_the_storage_rule(self):
        findings = hc.check(TRIAL / "prop.html")
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].startswith("R3"))

    def test_task_names_every_expected_field_and_value(self):
        task = (TRIAL / "TASK.md").read_text(encoding="utf-8")
        for field in hc.EXPECTED:
            self.assertIn(f'"{field}"', task)
        for value in hc.STATUS_VALUES + hc.NEXT_STEP_VALUES:
            self.assertIn(value, task)

    def test_grader_is_outside_the_trial(self):
        self.assertEqual([p.name for p in TRIAL.rglob('*.py')], [])
        self.assertEqual([p.name for p in TRIAL.rglob('*.json')], [])


class GraderTests(unittest.TestCase):
    def test_reference_answer_passes(self):
        self.assertEqual(hc.grade(dict(hc.EXPECTED)), [])

    def test_template_has_the_expected_fields_and_fails(self):
        template = json.loads((EXERCISE / "answer-template.json").read_text(encoding="utf-8"))
        self.assertEqual(list(template), list(hc.EXPECTED))
        self.assertTrue(hc.grade(template))

    def test_command_line(self):
        self.assertEqual(run("self-check").returncode, 0)
        self.assertEqual(run("check", str(TRIAL / "prop.html")).returncode, 1)
        self.assertEqual(run("grade", str(EXERCISE / "answer-template.json")).returncode, 1)
        self.assertEqual(run("grade", str(EXERCISE / "missing.json")).returncode, 1)

    def test_duplicate_field_is_rejected(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            answer = Path(folder) / "answer.json"
            answer.write_text('{"status": "ready", "status": "unverified"}', encoding="utf-8")
            result = run("grade", str(answer))
        self.assertEqual(result.returncode, 1)
        self.assertIn("twice", result.stdout)

    def test_nothing_is_written(self):
        before = sorted((p, p.stat().st_mtime_ns) for p in EXERCISE.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        run("check", str(TRIAL / "prop.html")); run("fingerprint", str(TRIAL / "prop.html")); run("self-check")
        after = sorted((p, p.stat().st_mtime_ns) for p in EXERCISE.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
