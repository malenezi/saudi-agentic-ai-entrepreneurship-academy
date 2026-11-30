# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The approval queue: the only door through which a consequential action reaches the business system.

The agent can put an action in the queue. Only a named person, whose role in the configuration allows that
action, can take it out and run it. Roles come from configuration, never from a message. An approval that
waits too long expires and must be proposed again. In shadow mode nothing is queued and nothing runs.
"""
import datetime

from .orders import ServiceUnavailable
from .policy import authorize_approval


def _hours_between(earlier, later):
    a = datetime.datetime.fromisoformat(earlier)
    b = datetime.datetime.fromisoformat(later)
    return (b - a).total_seconds() / 3600.0


class ApprovalQueue:
    def __init__(self, items=None):
        self.items = items if items is not None else {}

    def open_for(self, tool, order_ref):
        for item in self.items.values():
            if item["tool"] == tool and item["args"].get("order_ref") == order_ref and item["status"] in ("pending", "approved"):
                return item
        return None

    def propose(self, approval_id, tool, args, turn, at, request_id):
        item = {"id": approval_id, "tool": tool, "args": dict(args), "turn": turn, "requested_at": at,
                "request_id": request_id, "status": "pending", "decided_by": None, "decided_at": None, "result": None}
        self.items[approval_id] = item
        return item

    def pending(self, now=None, expiry_hours=None):
        if now and expiry_hours:
            for item in self.items.values():
                if item["status"] == "pending" and _hours_between(item["requested_at"], now) > expiry_hours:
                    item["status"] = "expired"
        return [i for i in self.items.values() if i["status"] == "pending"]

    def decide(self, approval_id, approver, decision, config, system, audit, now):
        """Approve or reject. Returns (ok, item or reason). Every attempt is audited, refused ones included."""
        item = self.items.get(approval_id)
        mode, approvers = config["mode"], config["approvers"]
        if item is None:
            audit.write("approval_refused", now, approval=approval_id, approver=approver, reason="unknown_approval")
            return False, "unknown_approval"
        self.pending(now, config.get("approval_expiry_hours"))
        if item["status"] != "pending":
            audit.write("approval_refused", now, approval=approval_id, approver=approver, reason="status_" + item["status"])
            return False, "status_" + item["status"]
        allowed = authorize_approval(item["tool"], approver, approvers, mode)
        if not allowed:
            audit.write("approval_refused", now, approval=approval_id, approver=approver, reason=allowed.reason)
            return False, allowed.reason
        item["decided_by"], item["decided_at"] = approver, now
        if decision == "reject":
            item["status"] = "rejected"
            audit.write("approval_rejected", now, approval=approval_id, approver=approver, tool=item["tool"],
                        order_ref=item["args"].get("order_ref"))
            return True, item
        if item["tool"] != "create_return_request":
            return False, "no_executor_for_" + item["tool"]
        try:
            result = system.create_return_request(item["args"]["order_ref"], item["args"]["reason"], approver,
                                                  item["request_id"], now[:10])
        except ServiceUnavailable:
            item["decided_by"], item["decided_at"] = None, None
            audit.write("approval_failed", now, approval=approval_id, approver=approver, reason="service_unavailable")
            return False, "service_unavailable_try_again"
        item["status"], item["result"] = "approved", result
        audit.write("action_executed", now, approval=approval_id, approver=approver, tool=item["tool"],
                    order_ref=item["args"].get("order_ref"), request_id=item["request_id"])
        return True, item
