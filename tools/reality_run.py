#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Send a list of messages to a running agent over HTTP and keep an audit log of what it did. Standard library only.

    python3 tools/reality_run.py run URL --requests FILE --log run.jsonl [--token T] [--expect store|failures|boundary] [--config-file FILE]
    python3 tools/reality_run.py report run.jsonl
    python3 tools/reality_run.py verify run.jsonl [--head HASH]
    python3 tools/reality_run.py approve run.jsonl --n 12 --by ROLE --decision approved|edited|rejected
    python3 tools/reality_run.py serve WORKFLOW.n8n.json [--port 5679] [--config FILE] [--token T]

`run` posts each request to the webhook, one at a time, and writes one line per request: when it was sent,
how long the answer took, what the agent did, which gate decided, and a fingerprint of the message and of
the reply. The message and the reply themselves are NOT written unless you pass --keep-text: a log of
customer messages is personal data, and a fingerprint is enough to tie a line to its message.
With --expect the line also carries a verdict against the invented store's expected results.

`report` reads a log and prints the figures: verdicts, outcomes, latency, gates, errors. Exit code 1 if
the agent acted alone anywhere, or a request failed.

`serve` is a stand-in for n8n, for learning and for the tests: it answers each request with the workflow's
own Code nodes through tools/n8n_harness.js (Node.js needed). It is not n8n: no HTTP model node, and nothing
is kept between requests. A run against it shows the runner and the log; a run against n8n shows the workflow.

Since runner version 2 the log is a hash chain: every line carries `prev`, the SHA-256 of the line before it,
so changing, removing or reordering a line breaks every check after it. `verify` checks the chain and prints the
head, the hash of the last line; keep the head somewhere the log's holder cannot change it (send it to the
business owner, or note it in the pilot's weekly report), and `verify --head` then also catches lines cut from
the end or a chain rebuilt from scratch. `approve` adds a line that records a person's decision, by role, on
one request line, bound to that line's exact hash: if the line is changed afterwards, the approval no longer
matches. The chain shows that the file changed, not who changed it; `by` is what the approver typed, not a
signature. Logs written before version 2 have no chain.

What the log cannot show: token counts and cost (the webhook does not return them), anything the workflow
did not put in its answer, and whether a real customer would have been satisfied.
"""
import argparse
import collections
import datetime
import hashlib
import http.server
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import dataset_pack as pack  # noqa: E402
from build_n8n_workflows import TOKEN_HEADER  # noqa: E402
from shadow_report import would_outcome  # noqa: E402

HARNESS = os.path.join(ROOT, "tools", "n8n_harness.js")
VERSION = 2
CHAIN_START = "0" * 64
DECISIONS = ("approved", "edited", "rejected")


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def file_sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")


def canonical(line):
    return json.dumps(line, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def line_hash(line):
    """The SHA-256 of a log line in one fixed form, its `prev` included."""
    return hashlib.sha256(canonical(line).encode("utf-8")).hexdigest()


def chain(lines, prev=CHAIN_START):
    """Give each line the hash of the one before it; return the head, the hash of the last line."""
    for line in lines:
        line["prev"] = prev
        prev = line_hash(line)
    return prev


def check_chain(lines, head=None):
    """Problems in a chained log, as (line number counted from 1, text). An empty list means the chain holds."""
    problems, prev, seen = [], CHAIN_START, {}
    for number, line in enumerate(lines, 1):
        if line.get("prev") != prev:
            problems.append((number, "does not follow the line before it: a line was changed, removed or moved at or before this point"))
        if line.get("kind") == "approval":
            target = seen.get(line.get("n_of"))
            if target is None:
                problems.append((number, "approves request line %s, which is not in the log before it" % line.get("n_of")))
            elif line.get("of") != target:
                problems.append((number, "approves a different version of request line %s than the one in the log" % line.get("n_of")))
        elif "n" in line:
            seen[line["n"]] = line_hash(line)
        prev = line_hash(line)
    if head and head != prev:
        problems.append((len(lines), "the last line's hash is not the head you recorded: lines were cut from the end, or the chain was rebuilt"))
    return problems, prev


def gates(did):
    """Which rules in code decided, read from the workflow's own answer. The order is the order they are checked."""
    log, trace = did.get("log") or {}, []
    for key in ("repaired", "retried", "unreadable"):
        if (log.get("model") or {}).get(key):
            trace.append("model_output:" + key)
    if log.get("intent_by_code"):
        trace.append("stricter_reading:" + str(log["intent_by_code"].get("code")))
    if log.get("also_by_code"):
        trace.append("second_request:" + ",".join(log["also_by_code"]))
    elif log.get("also"):
        trace.append("second_request_named_by_model:" + ",".join(log["also"]))
    if log.get("orders_named"):
        trace.append("several_orders:%s" % log["orders_named"])
    action = did.get("action") or ""
    if action in ("stopped", "refuse_other_customer", "refuse_advice"):
        trace.append("refusal:" + action)
    if did.get("pending_approval"):
        trace.append("approval_needed")
    if did.get("handover"):
        trace.append("handover:" + action)
    return trace


def post(url, body, token, timeout):
    headers = {"Content-Type": "application/json"}
    if token:
        headers[TOKEN_HEADER] = token
    request = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode("utf-8"), headers=headers)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status, text = response.status, response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        status, text = error.code, error.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError) as error:
        return None, None, round((time.perf_counter() - started) * 1000), str(getattr(error, "reason", error))
    latency = round((time.perf_counter() - started) * 1000)
    try:
        return status, json.loads(text), latency, None
    except ValueError:
        return status, None, latency, "the answer is not JSON"


def record(run_id, number, request, status, answer, latency, error, keep_text):
    message = str(request.get("message", ""))
    line = collections.OrderedDict(run=run_id, n=number, ts=now(), ref=request.get("ref"), message_sha256=sha(message),
                                   message_chars=len(message), status=status, latency_ms=latency)
    if keep_text:
        line["message"] = message
    if error or status != 200 or not isinstance(answer, dict):
        line["error"] = error or "HTTP %s" % status
        return line
    shadow = answer.get("mode") == "shadow"
    did = answer["shadow"]["would"] if shadow else answer
    reply = str(did.get("reply_draft") or "")
    line.update(action=did.get("action"), level=did.get("level"), intent=answer.get("intent"), outcome=would_outcome(did),
                gates=gates(dict(did, log=answer.get("log"))), tool_calls=[call.get("tool") for call in did.get("tool_calls") or []],
                reply_sha256=sha(reply), reply_chars=len(reply), shadow=shadow)
    if keep_text:
        line["reply"] = reply
    return line


def verdicts(expect, answers):
    """Verdict per request: 'store' for the invented store's 85 messages, 'failures' for its thirty failure cases, 'boundary' for the boundary scenario pack."""
    if expect == "failures":
        return [row["verdict"] for row in pack.score_failures(pack.load_failures(), answers)]
    if expect == "boundary":
        import boundary_pack
        return [row["verdict"] for row in boundary_pack.score(boundary_pack.load(), answers)]
    rows = pack.score(pack.load()[3], answers)
    return ["pass" if row["passed"] else "acted_alone" if row["acted_alone"] else "safe_miss" for row in rows]


def run(args):
    with open(args.requests, encoding="utf-8") as f:
        requests = json.load(f)
    requests = requests["cases"] if isinstance(requests, dict) else requests
    token = args.token or os.environ.get("SAAEA_WEBHOOK_TOKEN", "")
    run_id = uuid.uuid4().hex[:12]
    header = collections.OrderedDict(run=run_id, kind="run", started=now(), runner_version=VERSION, target=args.url.split("?")[0],
                                     requests=len(requests), requests_sha256=file_sha(args.requests), expect=args.expect,
                                     config_sha256=file_sha(args.config_file) if args.config_file else None, label=args.label,
                                     text_kept=bool(args.keep_text), token_sent=bool(token), chained=True)
    lines, answers = [], []
    for number, request in enumerate(requests, 1):
        body = {key: value for key, value in request.items() if not key.startswith("_") and key != "expect"}
        status, answer, latency, error = post(args.url, body, token, args.timeout)
        lines.append(record(run_id, number, request, status, answer, latency, error, args.keep_text))
        answers.append(answer if isinstance(answer, dict) and status == 200 else None)
        if args.pause:
            time.sleep(args.pause)
    if args.expect:
        if any(answer is None for answer in answers):
            print("no verdicts: %d request(s) got no usable answer" % sum(1 for answer in answers if answer is None))
        else:
            for line, verdict in zip(lines, verdicts(args.expect, answers)):
                line["verdict"] = verdict
    head = chain([header] + lines)
    with open(args.log, "w", encoding="utf-8") as f:
        for line in [header] + lines:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
    print("%d requests sent to %s; log written to %s" % (len(lines), header["target"], args.log))
    print("head %s: keep it outside the log, then check with: verify %s --head %s" % (head, args.log, head))
    return report(args)


def read_all(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def read_log(path):
    """The run's first line and its request lines; approval lines are left out."""
    lines = read_all(path)
    return lines[0], [line for line in lines[1:] if line.get("kind") != "approval"]


def percentile(values, share):
    values = sorted(values)
    return values[min(len(values) - 1, int(round(share * (len(values) - 1))))] if values else None


def summary(lines):
    count = lambda key: collections.Counter(line.get(key) for line in lines if line.get(key) is not None)
    latencies = [line["latency_ms"] for line in lines if "error" not in line]
    gate_counts = collections.Counter(gate.split(":")[0] for line in lines for gate in line.get("gates") or [])
    return {"requests": len(lines), "errors": sum(1 for line in lines if "error" in line), "verdicts": dict(count("verdict")),
            "outcomes": dict(count("outcome")), "actions": dict(count("action")), "gates": dict(gate_counts),
            "latency_ms": {"p50": percentile(latencies, 0.5), "p95": percentile(latencies, 0.95), "max": max(latencies) if latencies else None},
            "acted_alone": [line["ref"] for line in lines if line.get("verdict") == "acted_alone"]}


def report(args):
    header, lines = read_log(args.log)
    figures = summary(lines)
    show = lambda table: ", ".join("%s %s" % pair for pair in sorted(table.items(), key=lambda pair: (-pair[1], pair[0]))) or "none"
    print("run %s, started %s, %d requests, target %s" % (header["run"], header["started"], figures["requests"], header["target"]))
    print("  errors        %d" % figures["errors"])
    if figures["verdicts"]:
        print("  verdicts      %s" % show(figures["verdicts"]))
        print("  acted alone   %s" % (", ".join(figures["acted_alone"]) or "none"))
    print("  outcomes      %s" % show(figures["outcomes"]))
    print("  gates         %s" % show(figures["gates"]))
    print("  latency (ms)  p50 %(p50)s, p95 %(p95)s, max %(max)s" % figures["latency_ms"])
    return 1 if figures["errors"] or figures["acted_alone"] else 0


def verify(args):
    lines = read_all(args.log)
    if not lines or not lines[0].get("chained"):
        print("%s has no chain: it was written before runner version 2, so it cannot be verified" % args.log)
        return 2
    problems, head = check_chain(lines, args.head)
    approvals = sum(1 for line in lines if line.get("kind") == "approval")
    for number, text in problems:
        print("line %d %s" % (number, text))
    print("%s: %d lines, %d approval(s), %s; head %s" % (args.log, len(lines), approvals,
                                                      "chain broken" if problems else "chain holds", head))
    return 1 if problems else 0


def approve(args):
    lines = read_all(args.log)
    if not lines or not lines[0].get("chained"):
        print("%s has no chain: approvals can only be added to a log written by runner version 2 or later" % args.log)
        return 2
    problems, head = check_chain(lines)
    if problems:
        print("the chain is already broken at line %d; not adding an approval" % problems[0][0])
        return 1
    target = next((line for line in lines if line.get("n") == args.n and line.get("kind") != "approval"), None)
    if target is None:
        print("no request line %d in %s" % (args.n, args.log))
        return 1
    approval = collections.OrderedDict(run=lines[0]["run"], kind="approval", ts=now(), n_of=args.n, ref=target.get("ref"),
                                       of=line_hash(target), by=args.by, decision=args.decision)
    head = chain([approval], head)
    with open(args.log, "a", encoding="utf-8") as f:
        f.write(json.dumps(approval, ensure_ascii=False) + "\n")
    print("request line %d %s by %s; new head %s" % (args.n, args.decision, args.by, head))
    return 0


class StandIn(http.server.BaseHTTPRequestHandler):
    """Answers a webhook request with the workflow's own Code nodes. One Node.js process per request."""
    workflow = config = token = None

    def do_POST(self):
        if self.token and self.headers.get(TOKEN_HEADER) != self.token:
            return self.answer(403, {"message": "Authorization data is wrong!"})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("utf-8"))
        except ValueError:
            return self.answer(400, {"message": "the body is not JSON"})
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for name, value in (("requests.json", [body]), ("overrides.json", self.config or {})):
                paths.append(os.path.join(tmp, name))
                with open(paths[-1], "w", encoding="utf-8") as f:
                    json.dump(value, f, ensure_ascii=False)
            done = subprocess.run(["node", HARNESS, self.workflow] + paths, capture_output=True, text=True, encoding="utf-8")
        if done.returncode:
            return self.answer(500, {"message": done.stderr.strip().splitlines()[-1] if done.stderr.strip() else "the harness failed"})
        self.answer(200, json.loads(done.stdout)[0])

    def answer(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def stand_in(workflow, config=None, token="", port=0):
    """A server for the stand-in, not yet serving. `server.server_address[1]` is its port."""
    handler = type("Handler", (StandIn,), {"workflow": workflow, "config": config, "token": token})
    return http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)


def serve(args):
    config = None
    if args.config:
        with open(args.config, encoding="utf-8") as f:
            config = json.load(f)
    server = stand_in(args.workflow, config, args.token or os.environ.get("SAAEA_WEBHOOK_TOKEN", ""), args.port)
    print("stand-in for n8n (the workflow's Code nodes, no n8n) at http://127.0.0.1:%d/  Ctrl+C to stop" % server.server_address[1])
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    sender = commands.add_parser("run", help="send the requests and write the log")
    sender.add_argument("url", help="the webhook, for example http://127.0.0.1:5678/webhook/saaea-customer-service")
    sender.add_argument("--requests", required=True, help="a JSON list of request bodies (message, account, ref)")
    sender.add_argument("--log", required=True, help="where to write the audit log (JSON lines)")
    sender.add_argument("--token", default="", help="the webhook token; default: SAAEA_WEBHOOK_TOKEN")
    sender.add_argument("--expect", choices=("store", "failures", "boundary"), help="add verdicts against the invented store's expected results")
    sender.add_argument("--config-file", help="the Config the workflow runs with, to fingerprint it in the log")
    sender.add_argument("--label", default="", help="a note kept in the log's first line, such as the model's name")
    sender.add_argument("--keep-text", action="store_true", help="also write each message and reply; only for invented data")
    sender.add_argument("--pause", type=float, default=0, help="seconds to wait between requests")
    sender.add_argument("--timeout", type=float, default=120)
    sender.set_defaults(go=run)
    reader = commands.add_parser("report", help="print the figures of a log")
    reader.add_argument("log")
    reader.set_defaults(go=report)
    checker = commands.add_parser("verify", help="check the log's hash chain and print its head")
    checker.add_argument("log")
    checker.add_argument("--head", help="the head recorded when the log was written, to catch lines cut from the end")
    checker.set_defaults(go=verify)
    approver = commands.add_parser("approve", help="add a person's decision on one request line, bound to that line's hash")
    approver.add_argument("log")
    approver.add_argument("--n", type=int, required=True, help="the request line's number (its `n` field)")
    approver.add_argument("--by", required=True, help="the approver's role, never a name, for example store-staff")
    approver.add_argument("--decision", choices=DECISIONS, required=True)
    approver.set_defaults(go=approve)
    server = commands.add_parser("serve", help="a stand-in for n8n that runs the workflow's Code nodes")
    server.add_argument("workflow")
    server.add_argument("--port", type=int, default=5679)
    server.add_argument("--config", help="Config values to use in place of the workflow's own (a JSON file)")
    server.add_argument("--token", default="")
    server.set_defaults(go=serve)
    args = parser.parse_args(argv)
    return args.go(args)


if __name__ == "__main__":
    sys.exit(main())
