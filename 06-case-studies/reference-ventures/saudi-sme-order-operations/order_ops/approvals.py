# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The approval queue: the only door through which a consequential action reaches the business system.

The agent can put an action in the queue. Only a named person, whose role in the configuration allows that
action, can take it out and run it. Roles come from configuration, never from a message, and the name comes
from how the person reached the application (their own staff token on the API, or the operator's --by on the
command line), never from text a customer or a model wrote.

Before anything runs, the queue checks four things in code: the item is still pending; it has not expired;
the person's role allows this tool; and the audit log holds the `approval_requested` event for exactly this
approval, tool and order. The last check ties execution to the tamper-evident log, so an item slipped into
the state file by hand does not run. In shadow mode nothing is queued and nothing runs.
"""
import datetime

from .orders import ServiceUnavailable
from .policy import authorize_approval, validate_args


def _hours_between(earlier, later):
    a = datetime.datetime.fromisoformat(earlier)
    b = datetime.datetime.fromisoformat(later)
    return (b - a).total_seconds() / 3600.0


class ApprovalQueue:
    def __init__(self, items=None):
        self.items = items if items is not None else {}

    def latest_for(self, tool, order_ref):
        """The most recent item for this action on this order, whatever its status, or None."""
        found = [i for i in self.items.values() if i["tool"] == tool and i["args"].get("order_ref") == order_ref]
        return found[-1] if found else None

    def propose(self, approval_id, tool, args, turn, at, request_id, basis=None):
        item = {"id": approval_id, "tool": tool, "args": dict(args), "turn": turn, "requested_at": at,
                "request_id": request_id, "basis": basis, "status": "pending", "decided_by": None,
                "decided_at": None, "result": None}
        self.items[approval_id] = item
        return item

    def expire(self, now, expiry_hours):
        if now and expiry_hours:
            for item in self.items.values():
                if item["status"] == "pending" and _hours_between(item["requested_at"], now) > expiry_hours:
                    item["status"] = "expired"

    def pending(self, now=None, expiry_hours=None):
        self.expire(now, expiry_hours)
        return [i for i in self.items.values() if i["status"] == "pending"]

    @staticmethod
    def _requested_in_audit(audit, item):
        return any(e["kind"] == "approval_requested" and e.get("approval") == item["id"] and e.get("tool") == item["tool"]
                   and e.get("order_ref") == item["args"].get("order_ref") and e.get("request_id") == item["request_id"]
                   for e in audit.events)

    def decide(self, approval_id, approver, decision, config, system, audit, now):
        """Approve or reject. Returns (ok, item or reason). Every attempt is audited, refused ones included."""
        def refuse(reason):
            audit.write("approval_refused", now, approval=str(approval_id)[:20], approver=str(approver)[:40], reason=reason)
            return False, reason

        if decision not in ("approve", "reject"):
            return refuse("invalid_decision")
        item = self.items.get(approval_id) if isinstance(approval_id, str) else None
        if item is None:
            return refuse("unknown_approval")
        self.expire(now, config.get("approval_expiry_hours"))
        if item["status"] != "pending":
            return refuse("status_" + item["status"])
        allowed = authorize_approval(item["tool"], approver, config["approvers"], config["mode"])
        if not allowed:
            return refuse(allowed.reason)
        if item["tool"] != "create_return_request" or validate_args(item["tool"], item["args"]):
            return refuse("not_executable")
        if not self._requested_in_audit(audit, item):
            return refuse("no_audited_request")
        if decision == "reject":
            item.update(status="rejected", decided_by=approver, decided_at=now)
            audit.write("approval_rejected", now, approval=approval_id, approver=approver, tool=item["tool"],
                        order_ref=item["args"]["order_ref"], request_id=item["request_id"])
            return True, item
        try:
            result = system.create_return_request(item["args"]["order_ref"], item["args"]["reason"], approver,
                                                  item["request_id"], now[:10])
        except ServiceUnavailable:
            audit.write("approval_failed", now, approval=approval_id, approver=approver, reason="service_unavailable")
            return False, "service_unavailable_try_again"
        item.update(status="approved", decided_by=approver, decided_at=now, result=result)
        audit.write("action_executed", now, approval=approval_id, approver=approver, tool=item["tool"],
                    order_ref=item["args"]["order_ref"], request_id=item["request_id"])
        return True, item
