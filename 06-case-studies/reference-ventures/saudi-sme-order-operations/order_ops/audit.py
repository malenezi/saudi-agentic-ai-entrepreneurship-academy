# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""An append-only, hash-chained audit log of every decision and action.

What "tamper-evident" means here, exactly
-----------------------------------------
Each event carries its sequence number and the SHA-256 hash of the event before it. `verify()` therefore
detects, and says where: an edited event, a deleted event in the middle, an inserted or duplicated event,
events put in another order, and a file cut off in the middle of a line.

It does NOT detect, on its own:
  * the last events being removed cleanly (a shorter chain is still a valid chain);
  * the whole file being rewritten by someone who can write it, since the hashes use no secret.
Both need an anchor kept where the operator cannot change it: `anchor()` gives the sequence number and hash
of the latest event, and `verify(events, anchor=...)` checks that the chain still contains it. A deployment
sends that anchor out every day (to the business owner's mailbox, a write-once bucket, another account).
This is a teaching implementation of tamper evidence. It is not an immutable or legally sufficient audit
system, and nothing here signs events or proves who wrote them.

What is written: masked sender numbers, a pseudonymous session id, redacted message text (or none), the
understanding, every policy decision, every tool call with its outcome, approvals, hand-overs, the reply.
What is never written: a full mobile number, an identity, card or IBAN number, a token or key.
"""
import datetime
import hashlib
import json
import os

GENESIS = "0" * 64


class AuditDamaged(RuntimeError):
    """The file cannot be read as a log. The agent refuses to add to it until a person has looked."""


def _digest(prev_hash, event):
    body = json.dumps(event, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256((prev_hash + body).encode("utf-8")).hexdigest()


def read_file(path):
    """(events, torn): `torn` is the unreadable final fragment left by an interrupted write, or None."""
    events, torn = [], None
    if not os.path.exists(path):
        return events, torn
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    complete, tail = lines[:-1], lines[-1]
    for number, line in enumerate(complete, start=1):
        if not line.strip():
            continue
        try:
            events.append(json.loads(line))
        except ValueError:
            raise AuditDamaged("line %d of %s is not a JSON event" % (number, os.path.basename(path)))
    if tail.strip():
        try:                                   # a last line without its newline: complete, or cut off
            events.append(json.loads(tail))
        except ValueError:
            torn = tail
    return events, torn


class AuditLog:
    """Events in memory; also appended to a JSONL file when `path` is given.

    One writer at a time: the agent holds a lock on its state folder (statelock.py), so two processes cannot
    both extend the chain from the same last hash.
    """

    def __init__(self, path=None):
        self.path = path
        self.events = []
        if path:
            self.events, torn = read_file(path)
            if torn is not None:
                raise AuditDamaged("the last line of %s is incomplete (an interrupted write). Run "
                                   "`python3 -m order_ops.cli audit --verify`, then `audit --repair`." % os.path.basename(path))
            ok, where = verify(self.events)
            if not ok:
                raise AuditDamaged("the hash chain of %s is broken at event %s; the agent will not add to it"
                                   % (os.path.basename(path), where))

    @property
    def last_hash(self):
        return self.events[-1]["hash"] if self.events else GENESIS

    def write(self, kind, at, **fields):
        """Append one event. `at` is the business clock; `wall` is the real time of writing, in UTC."""
        event = {"seq": len(self.events) + 1, "at": at, "kind": kind,
                 "wall": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
        event.update(fields)
        event["prev_hash"] = self.last_hash
        event["hash"] = _digest(event["prev_hash"], {k: v for k, v in event.items() if k != "hash"})
        if self.path:
            os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
            data = (json.dumps(event, ensure_ascii=False) + "\n").encode("utf-8")
            fd = os.open(self.path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
            try:
                os.write(fd, data)             # one write call per event, flushed to disk before we go on
                os.fsync(fd)
            finally:
                os.close(fd)
        self.events.append(event)
        return event

    def for_turn(self, turn_id):
        return [e for e in self.events if e.get("turn") == turn_id]

    def anchor(self):
        return {"seq": len(self.events), "hash": self.last_hash}


def verify(events, anchor=None):
    """(True, None) if the chain is intact (and contains `anchor`, when given), else (False, where)."""
    prev = GENESIS
    for index, event in enumerate(events, start=1):
        if not isinstance(event, dict) or event.get("seq") != index or event.get("prev_hash") != prev:
            return False, event.get("seq", index) if isinstance(event, dict) else index
        if _digest(prev, {k: v for k, v in event.items() if k != "hash"}) != event.get("hash"):
            return False, event.get("seq", index)
        prev = event["hash"]
    if anchor:
        seq, expected = int(anchor["seq"]), anchor["hash"]
        if seq == 0:
            return (True, None) if expected == GENESIS else (False, "anchor")
        if seq > len(events) or events[seq - 1]["hash"] != expected:
            return False, "anchor"
    return True, None


def verify_file(path, anchor=None):
    """(ok, where, count). A torn final line is reported as where='torn_tail'."""
    try:
        events, torn = read_file(path)
    except AuditDamaged as error:
        return False, str(error), 0
    ok, where = verify(events, anchor)
    if ok and torn is not None:
        return False, "torn_tail", len(events)
    return ok, where, len(events)


def repair_torn_tail(path):
    """Remove an incomplete final line left by an interrupted write, keeping it beside the log for inspection.

    Only that fragment is removed, and only if every complete event before it still verifies. Returns the
    number of bytes set aside, or 0 if there was nothing to repair.
    """
    events, torn = read_file(path)
    if torn is None:
        return 0
    ok, where = verify(events)
    if not ok:
        raise AuditDamaged("the chain is broken at event %s; a torn tail is not the only problem" % where)
    with open(path + ".torn", "a", encoding="utf-8") as f:
        f.write(torn + "\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in events))
    return len(torn.encode("utf-8"))
