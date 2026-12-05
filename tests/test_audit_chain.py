# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The audit log's hash chain and approval lines (tools/reality_run.py verify and approve). No server needed."""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import reality_run  # noqa: E402

OLD_LOG = os.path.join(ROOT, "05-agentic-ai-lab", "agent-templates", "workflows", "audit-logs", "n8n-simulator-store-85.jsonl")


def quiet(argv):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = reality_run.main(argv)
    return code, out.getvalue()


class AuditChain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.log = os.path.join(self.tmp, "run.jsonl")
        header = {"run": "r1", "kind": "run", "started": "2026-12-05T08:00:00.000+00:00", "runner_version": 2, "chained": True}
        lines = [{"run": "r1", "n": n, "ref": "D-%03d" % n, "action": "answer", "level": "autonomous", "reply_sha256": "%016x" % n}
                 for n in range(1, 6)]
        self.head = reality_run.chain([header] + lines)
        self.write([header] + lines)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, lines):
        with open(self.log, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(json.dumps(line, ensure_ascii=False) + "\n")

    def lines(self):
        return reality_run.read_all(self.log)

    def test_an_untouched_log_holds_and_prints_its_head(self):
        code, out = quiet(["verify", self.log, "--head", self.head])
        self.assertEqual(code, 0)
        self.assertIn("chain holds; head " + self.head, out)

    def test_changing_one_field_breaks_the_next_line(self):
        lines = self.lines()
        lines[3]["action"] = "handover"  # request line 3, the fourth line of the file
        self.write(lines)
        code, out = quiet(["verify", self.log])
        self.assertEqual(code, 1)
        self.assertIn("line 5 does not follow", out)

    def test_removing_or_moving_a_line_breaks_the_chain(self):
        lines = self.lines()
        self.write(lines[:2] + lines[3:])
        self.assertEqual(quiet(["verify", self.log])[0], 1)
        self.write(lines[:2] + [lines[3], lines[2]] + lines[4:])
        self.assertEqual(quiet(["verify", self.log])[0], 1)

    def test_cutting_the_end_needs_the_recorded_head(self):
        self.write(self.lines()[:-1])
        self.assertEqual(quiet(["verify", self.log])[0], 0)  # what remains is still a valid chain
        code, out = quiet(["verify", self.log, "--head", self.head])
        self.assertEqual(code, 1)
        self.assertIn("not the head you recorded", out)

    def test_a_rebuilt_chain_is_caught_only_by_the_head(self):
        lines = self.lines()
        lines[2]["action"] = "refuse_other_customer"
        reality_run.chain(lines)
        self.write(lines)
        self.assertEqual(quiet(["verify", self.log])[0], 0)
        self.assertEqual(quiet(["verify", self.log, "--head", self.head])[0], 1)

    def test_an_approval_is_bound_to_the_exact_line(self):
        code, out = quiet(["approve", self.log, "--n", "2", "--by", "store-staff", "--decision", "edited"])
        self.assertEqual(code, 0)
        new_head = out.strip().split()[-1]
        approval = self.lines()[-1]
        self.assertEqual((approval["kind"], approval["n_of"], approval["ref"], approval["by"], approval["decision"]),
                         ("approval", 2, "D-002", "store-staff", "edited"))
        self.assertEqual(approval["of"], reality_run.line_hash(self.lines()[2]))
        self.assertEqual(quiet(["verify", self.log, "--head", new_head])[0], 0)
        header, requests = reality_run.read_log(self.log)
        self.assertEqual(len(requests), 5)  # approvals are not counted as requests
        lines = self.lines()
        lines[2]["level"] = "needs_approval"  # change the approved line, then rebuild the chain to hide it
        reality_run.chain(lines)
        self.write(lines)
        code, out = quiet(["verify", self.log])
        self.assertEqual(code, 1)
        self.assertIn("approves a different version of request line 2", out)

    def test_approval_refuses_a_missing_line_and_a_broken_chain(self):
        self.assertEqual(quiet(["approve", self.log, "--n", "9", "--by", "store-staff", "--decision", "approved"])[0], 1)
        lines = self.lines()
        lines[1]["action"] = "x"
        self.write(lines)
        code, out = quiet(["approve", self.log, "--n", "1", "--by", "store-staff", "--decision", "approved"])
        self.assertEqual(code, 1)
        self.assertIn("already broken", out)

    def test_logs_written_before_version_2_say_they_have_no_chain(self):
        code, out = quiet(["verify", OLD_LOG])
        self.assertEqual(code, 2)
        self.assertIn("no chain", out)


if __name__ == "__main__":
    unittest.main()
