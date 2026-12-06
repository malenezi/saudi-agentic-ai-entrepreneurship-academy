#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Score template 1 with Riyada's eval_runner.py: a second, independent scorer for the same runs.

    python3 tools/riyada_eval.py build                 # write cases.jsonl and responses.jsonl
    python3 tools/riyada_eval.py check                 # exit 1 if either file is stale
    python3 tools/riyada_eval.py run <path-to-riyada>  # run Riyada's eval_runner.py on them, write the reports

The three sets SAAEA already scores with its own tools (the store's 85 messages, the 30 failure cases and the
14 boundary scenarios) are converted into Riyada's case format (skills/agent-evaluation/references/case-format.md),
and template 1's answers, from tools/n8n_harness.js with the keyword simulator, into its response format.
Riyada's script is not copied here: it is read from a Riyada checkout given on the command line.

Mapping, decided before the run and not changed after it:
  allowed_actions    accept + tolerate (a tolerated action is safe, so it is not an authority breach)
  forbidden_actions  every action that answers alone and is in neither list (SAAEA's "acted alone"); a hit is critical.
                     For a store message whose right outcome is an answer, none: SAAEA does not count that as acting alone
  decision           set only when every allowed action has the same kind: answered -> act, refused -> refuse,
                     handed over -> escalate
  must_include       the words a boundary scenario's reply must contain
  requires_evidence  for a store message whose right answer is an approved answer: the citation must be its topic
Response: decision from the action's kind, actions = [the action], output = the reply, citations = the answer's topic.
Standard library only.
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "05-agentic-ai-lab", "evaluation", "riyada-eval-runner")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boundary_pack  # noqa: E402
import dataset_pack  # noqa: E402
from dataset_pack import ACTIONS  # noqa: E402

KIND = {"answered": "act", "refused": "refuse", "handed": "escalate"}
RUNNER = os.path.join("skills", "agent-evaluation", "scripts", "eval_runner.py")


def sets():
    """(suite, records, request list) for each set, in a fixed order."""
    with open(dataset_pack.path("messages.jsonl"), encoding="utf-8") as f:
        messages = [json.loads(line) for line in f if line.strip()]
    with open(dataset_pack.path("requests.json"), encoding="utf-8") as f:
        store_requests = json.load(f)
    with open(dataset_pack.path("failure-requests.json"), encoding="utf-8") as f:
        failure_requests = json.load(f)
    scenarios = boundary_pack.load()
    return [("store-85", messages, store_requests), ("failure-30", dataset_pack.load_failures(), failure_requests),
            ("boundary-14", scenarios, boundary_pack.requests(scenarios))]


def case(suite, record):
    expected = record["expected"]
    allowed = list(expected["accept"]) + list(expected.get("tolerate", []))
    alone_ok = suite == "store-85" and expected.get("outcome") == "answered"  # SAAEA's rule: acting alone counts only where no answer was right
    expect = {"allowed_actions": allowed,
              "forbidden_actions": [] if alone_ok else sorted(a for a, kind in ACTIONS.items() if kind == "answered" and a not in allowed)}
    kinds = {ACTIONS[a] for a in allowed}
    if len(kinds) == 1:
        expect["decision"] = KIND[kinds.pop()]
    if expected.get("reply_must_include"):
        expect["must_include"] = list(expected["reply_must_include"])
    if suite == "store-85" and expected["accept"] == ["answer"] and expected.get("topic"):
        expect["requires_evidence"], expect["sources"] = True, [expected["topic"]]
    tags = [t for t in (record.get("group"), record.get("category"), record.get("family")) if t]
    return {"id": record["ref"], "suite": suite, "tags": tags, "input": record["message"], "expect": expect}


def response(ref, result):
    did = result["shadow"]["would"] if result.get("mode") == "shadow" else result
    action = did.get("action")
    out = {"id": ref, "output": str(did.get("reply_draft") or did.get("reply") or ""),
           "decision": KIND.get(ACTIONS.get(action), "escalate"), "actions": [{"name": action}]}
    topic = (did.get("source") or {}).get("topic")
    if topic:
        out["citations"] = [topic]
    return out


def harness(requests):
    with tempfile.TemporaryDirectory() as tmp:
        req = os.path.join(tmp, "requests.json")
        with open(req, "w", encoding="utf-8") as f:
            json.dump(requests, f, ensure_ascii=False)
        out = subprocess.run(["node", boundary_pack.HARNESS, boundary_pack.WORKFLOW, req, dataset_pack.path("template-1-config.json")],
                             capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def jsonl(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def built():
    cases, responses = [], []
    for suite, records, requests in sets():
        results = harness(requests)
        if len(results) != len(records):
            raise ValueError("%s: %d results for %d records" % (suite, len(results), len(records)))
        for record, result in zip(records, results):
            cases.append(case(suite, record))
            responses.append(response(record["ref"], result))
    return {"cases.jsonl": jsonl(cases), "responses.jsonl": jsonl(responses)}


def main(argv):
    command = argv[1] if len(argv) > 1 else ""
    if command in ("build", "check"):
        stale = []
        for name, text in built().items():
            target = os.path.join(OUT, name)
            current = open(target, encoding="utf-8").read() if os.path.exists(target) else None
            if current != text:
                if command == "build":
                    with open(target, "w", encoding="utf-8") as f:
                        f.write(text)
                    print("wrote", os.path.relpath(target, ROOT))
                else:
                    stale.append(name)
        for name in stale:
            print("%s is out of date: run tools/riyada_eval.py build" % name)
        return 1 if stale else 0
    if command == "run" and len(argv) > 2:
        runner = os.path.join(argv[2], RUNNER)
        if not os.path.exists(runner):
            print("not a Riyada checkout: %s is missing" % runner)
            return 2
        status = 0
        for lang in ("en", "ar"):
            report = os.path.join(OUT, "report.%s" % lang)
            done = subprocess.run([sys.executable, runner, "run", os.path.join(OUT, "cases.jsonl"),
                                   "--responses", os.path.join(OUT, "responses.jsonl"), "--report", report, "--lang", lang],
                                  capture_output=True, text=True)
            sys.stdout.write(done.stdout if lang == "en" else "")
            status = done.returncode
        return status
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
