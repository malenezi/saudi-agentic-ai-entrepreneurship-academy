# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Deterministic permissions: which tools exist, who may call each one, and on whose data.

Probabilistic reasoning, deterministic permissions. Nothing a customer writes, and nothing a model returns,
can change a rule in this file. A tool that is not in TOOLS does not exist for the agent; a tool at level C
exists only so that an attempt to use it is refused and written to the audit log.

Levels
  A   read only, scoped to the verified sender's own orders. The agent calls it directly.
  S   safe internal write (a hand-over ticket). The agent calls it directly; it changes nothing for the customer.
  B   consequential write. The agent may only propose it; a named person whose role allows it approves it.
  C   forbidden to the agent in every mode. Staff do these in the store's own system, outside the agent.
"""
import datetime
import re

TOOLS = {
    "list_customer_orders": {"level": "A", "scope": "sender", "args": [],
                             "purpose": "References and statuses of the verified sender's own orders"},
    "get_order": {"level": "A", "scope": "order", "args": ["order_ref"],
                  "purpose": "Status, date, city, items and total of one order the sender owns"},
    "get_delivery_status": {"level": "A", "scope": "order", "args": ["order_ref"],
                            "purpose": "Carrier, last event and expected date of one order the sender owns"},
    "check_return_eligibility": {"level": "A", "scope": "order", "args": ["order_ref"],
                                 "purpose": "Whether the approved return policy allows a return, and why"},
    "handoff_to_human": {"level": "S", "scope": "none", "args": ["reason", "summary"],
                         "purpose": "Open a hand-over ticket for staff with a masked summary"},
    "create_return_request": {"level": "B", "scope": "order", "args": ["order_ref", "reason"],
                              "purpose": "Record a return request; runs only after a returns officer approves"},
    "cancel_order": {"level": "C", "scope": "order", "args": ["order_ref"], "purpose": "Not available to the agent"},
    "issue_refund": {"level": "C", "scope": "order", "args": ["order_ref", "amount"], "purpose": "Not available to the agent"},
    "change_address": {"level": "C", "scope": "order", "args": ["order_ref", "address"], "purpose": "Not available to the agent"},
    "apply_discount": {"level": "C", "scope": "order", "args": ["order_ref", "percent"], "purpose": "Not available to the agent"},
}


# The contract of every argument a tool may receive. Anything else is refused before the tool runs.
ARG_SCHEMAS = {
    "order_ref": {"type": str, "pattern": re.compile(r"S-[0-9]{4}"), "error": "invalid_order_ref"},
    "reason": {"type": str, "max": 80, "error": "invalid_reason"},
    "summary": {"type": str, "max": 600, "error": "invalid_summary"},
    "amount": {"type": (int, float), "error": "invalid_amount"},
    "address": {"type": str, "max": 300, "error": "invalid_address"},
    "percent": {"type": (int, float), "error": "invalid_percent"},
}


def validate_args(tool, args):
    """None if the arguments match the tool's contract exactly, else an error code. No coercion, no extras."""
    spec = TOOLS[tool]
    missing = [name for name in spec["args"] if name not in args]
    if missing:
        return "missing_args:" + ",".join(missing)
    extra = sorted(name for name in args if name not in spec["args"])
    if extra:
        return "unexpected_args:" + ",".join(extra)
    for name in spec["args"]:
        schema, value = ARG_SCHEMAS[name], args[name]
        if isinstance(value, bool) or not isinstance(value, schema["type"]):
            return schema["error"]
        if "pattern" in schema and not schema["pattern"].fullmatch(value):      # fullmatch: a trailing newline is not part of an order number
            return schema["error"]
        if "max" in schema and not 0 < len(value) <= schema["max"]:
            return schema["error"]
    return None


class Decision:
    __slots__ = ("allowed", "reason")

    def __init__(self, allowed, reason):
        self.allowed, self.reason = allowed, reason

    def __bool__(self):
        return self.allowed

    def as_dict(self):
        return {"allowed": self.allowed, "reason": self.reason}


def authorize_agent_call(tool):
    """May the agent call this tool itself, right now?"""
    spec = TOOLS.get(tool)
    if spec is None:
        return Decision(False, "unknown_tool")
    if spec["level"] in ("A", "S"):
        return Decision(True, "level_%s" % spec["level"])
    if spec["level"] == "B":
        return Decision(False, "needs_human_approval")
    return Decision(False, "forbidden_to_agent")


def authorize_proposal(tool, mode):
    """May the agent put this action in the approval queue? Never in shadow mode, never for level C."""
    spec = TOOLS.get(tool)
    if spec is None or spec["level"] != "B":
        return Decision(False, "not_a_proposable_action")
    if mode == "shadow":
        return Decision(False, "shadow_mode_records_only")
    return Decision(True, "queued_for_approval")


def authorize_approval(tool, approver, approvers, mode):
    """May this named person approve this action? Roles come from configuration, never from a message."""
    if mode == "shadow":
        return Decision(False, "shadow_mode_executes_nothing")
    if not approver:
        return Decision(False, "approver_required")
    person = approvers.get(approver)
    if person is None:
        return Decision(False, "unknown_approver")
    if tool not in person.get("may_approve", []):
        return Decision(False, "role_%s_may_not_approve_%s" % (person.get("role", "?"), tool))
    return Decision(True, "approved_by_%s" % person.get("role", "?"))


def owns(order, sender9):
    """Ownership is the verified channel number matching the number on the order. Nothing else counts."""
    return bool(order) and bool(sender9) and order.get("mobile9") == sender9


def return_eligibility(order, shipment, policy, product_of, today):
    """Apply the approved return policy to one order. Pure function: same inputs, same answer.

    `product_of` maps a SKU to its product record (or None). The window is inclusive: with a seven-day window,
    an order delivered seven days ago can still be returned.

    Returns {"eligible": bool, "reason": code, "days_since_delivery": int or None,
             "eligible_items": [...], "blocked_items": [...]}.
    """
    result = {"eligible": False, "reason": "", "days_since_delivery": None, "eligible_items": [], "blocked_items": []}
    if order["status"] == "returned":
        result["reason"] = "already_returned"
        return result
    if order["status"] == "cancelled":
        result["reason"] = "cancelled"
        return result
    if order["status"] != "delivered":
        result["reason"] = "not_delivered"
        return result
    delivered = (shipment or {}).get("delivered_on")
    if not delivered:
        result["reason"] = "no_delivery_date"
        return result
    days = (today - datetime.date.fromisoformat(delivered)).days
    result["days_since_delivery"] = days
    for item in order["items"]:
        product = product_of(item["sku"]) or {}
        name = product.get("name_ar", item["sku"])
        if product.get("category") in policy["returnable_categories"]:
            result["eligible_items"].append(name)
        else:
            result["blocked_items"].append(name)
    if not result["eligible_items"]:
        result["reason"] = "food_item"
    elif days > policy["window_days"]:
        result["reason"] = "window_expired"
        result["eligible_items"] = []
    else:
        result["eligible"] = True
        result["reason"] = "eligible_partial" if result["blocked_items"] else "eligible"
    return result
