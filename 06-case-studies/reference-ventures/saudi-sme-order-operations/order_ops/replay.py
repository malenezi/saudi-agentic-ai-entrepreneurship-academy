# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Offline replay: run exported, masked customer messages through the agent in shadow mode.

    python3 -m order_ops.replay messages.jsonl --out shadow-log.jsonl
    python3 ../../../tools/shadow_report.py shadow-log.jsonl staff-record.csv

This is the tool for Route A of the pilot (5-pilot/README.md): a week of a store's past messages, masked
inside the store, replayed on a laptop. Nothing is sent to a customer, nothing is queued for approval and no
store system is contacted: the agent reads only the dataset folder named in the configuration, and this
command refuses any configuration that is not in shadow mode.

Input, one JSON object per line:  {"ref": "M-001", "account": "0500000101", "message": "..."}
`account` is the sender's number as the channel verified it, or a stand-in in the same format that the store
used consistently when masking (the same customer always gets the same stand-in, and the masked order export
uses it too). Output is a shadow log in the format tools/shadow_report.py already reads, so the comparison
with what the staff did is made by that existing tool, not by a second one here.

By default the messages of one sender form one conversation, in file order (--independent treats each
message alone).
"""
import argparse
import json
import os
import sys

from .agent import VENTURE, Agent, load_config
from .orders import SimulatedOrderSystem


def load_messages(path):
    with open(path, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    seen = set()
    for number, row in enumerate(rows, 1):
        if not all(isinstance(row.get(k), str) and row[k] for k in ("ref", "account", "message")):
            raise ValueError("line %d needs non-empty 'ref', 'account' and 'message'" % number)
        if row["ref"] in seen:
            raise ValueError("ref %s appears twice" % row["ref"])
        seen.add(row["ref"])
    return rows


def _fresh(config):
    return Agent(config, system=SimulatedOrderSystem(
        os.path.normpath(os.path.join(VENTURE, config["store_dataset"])),
        os.path.normpath(os.path.join(VENTURE, config["venture_data"])), config.get("faults")))


def outward(result):
    """The agent's behaviour in the staff record's three words: answered, handed, refused."""
    if result["outcome"] in ("escalated", "pending_approval"):
        return "handed"
    if result["outcome"] == "refused" or any(c.get("error") == "not_owned" for c in result["tools"]):
        return "refused"
    return "answered"


def replay(messages, config="config/shadow.json", mode="shadow", threaded=False):
    config = load_config(config)
    if mode:
        config["mode"] = mode
    shared = _fresh(config) if threaded else None
    rows = []
    for message in messages:
        agent = shared or _fresh(config)
        result = agent.handle(message["account"], message["message"])
        rows.append({"message": message, "result": result, "agent_outcome": outward(result)})
    return rows


def shadow_record(row):
    """One line of a shadow log, in the shape tools/shadow_report.py reads."""
    result, kind = row["result"], row["agent_outcome"]
    would = {"action": "%s:%s" % (result["outcome"], result["intent"]),
             "level": "forbidden" if kind == "refused" else "autonomous" if kind == "answered" else "handover",
             "reply_draft": result["reply"],
             "handover": result["reason"] if result["outcome"] == "escalated" else None,
             "pending_approval": [result["proposed"]] if result.get("proposed") else []}
    return {"mode": "shadow", "action": "shadow_observed", "level": "shadow", "intent": result["intent"],
            "shadow": {"ref": row["message"]["ref"], "would": would}}


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Replay exported messages through the agent in shadow mode")
    parser.add_argument("messages", help="JSONL file: ref, account, message")
    parser.add_argument("--out", required=True, help="where to write the shadow log (JSONL)")
    parser.add_argument("--config", default="config/shadow.json")
    parser.add_argument("--independent", action="store_true", help="treat every message alone, with no conversation")
    args = parser.parse_args(argv)
    try:
        if load_config(args.config)["mode"] != "shadow":
            raise ValueError("offline replay runs in shadow mode only; use config/shadow.json or a copy of it")
        rows = replay(load_messages(args.messages), args.config, threaded=not args.independent)
    except (OSError, ValueError) as error:
        print("Error: %s" % error, file=sys.stderr)
        return 2
    with open(args.out, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(shadow_record(row), ensure_ascii=False) + "\n")
    counts = {k: sum(1 for r in rows if r["agent_outcome"] == k) for k in ("answered", "handed", "refused")}
    print("Replayed %d messages in shadow mode: nothing sent, nothing queued, no store system contacted." % len(rows))
    print("Agent would have: answered itself %(answered)d, handed to staff %(handed)d, refused %(refused)d." % counts)
    print("Shadow log written to %s. Compare with the staff record:" % os.path.abspath(args.out))
    print("  python3 tools/shadow_report.py %s <staff-record.csv>     (from the repository root)" % os.path.abspath(args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
