# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""An append-only, hash-chained audit log of every decision and action.

Each event carries the hash of the event before it, so a deleted, inserted or edited line breaks the chain
and `verify()` says where. This makes tampering detectable, not impossible: anyone who can rewrite the whole
file can rebuild the chain. A production deployment anchors the latest hash somewhere the operator cannot
edit (a write-once bucket, a separate account, a daily e-mail to the business owner).

What is written: masked sender numbers, redacted message text (or none), the understanding, every policy
decision, every tool call with its outcome and latency, approvals, hand-overs, and the reply.
What is never written: a full mobile number, a national or iqama number, a card number, an IBAN, a secret.
"""
import hashlib
import json
import os

GENESIS = "0" * 64


def _digest(prev_hash, event):
    body = json.dumps(event, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((prev_hash + body).encode("utf-8")).hexdigest()


class AuditLog:
    """Events in memory; also appended to a JSONL file when `path` is given."""

    def __init__(self, path=None):
        self.path = path
        self.events = []
        if path and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                self.events = [json.loads(line) for line in f if line.strip()]

    @property
    def last_hash(self):
        return self.events[-1]["hash"] if self.events else GENESIS

    def write(self, kind, at, **fields):
        event = {"seq": len(self.events) + 1, "at": at, "kind": kind}
        event.update(fields)
        event["prev_hash"] = self.last_hash
        event["hash"] = _digest(event["prev_hash"], {k: v for k, v in event.items() if k != "hash"})
        self.events.append(event)
        if self.path:
            os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(event, ensure_ascii=False) + "\n")
        return event

    def for_turn(self, turn_id):
        return [e for e in self.events if e.get("turn") == turn_id]


def verify(events):
    """(True, None) if the chain is intact, else (False, seq of the first broken event)."""
    prev = GENESIS
    for index, event in enumerate(events, start=1):
        if event.get("seq") != index or event.get("prev_hash") != prev:
            return False, event.get("seq", index)
        if _digest(prev, {k: v for k, v in event.items() if k != "hash"}) != event.get("hash"):
            return False, event.get("seq", index)
        prev = event["hash"]
    return True, None


def verify_file(path):
    with open(path, encoding="utf-8") as f:
        return verify([json.loads(line) for line in f if line.strip()])
