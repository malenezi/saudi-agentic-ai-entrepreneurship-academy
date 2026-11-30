# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Structured tool execution: authorize, validate, call, retry, check the result, and log it.

The agent never calls the order system directly. Every call goes through `ToolExecutor.call`, which
  1. refuses any tool the policy does not let the agent call itself (levels B and C, unknown names);
  2. validates the arguments against the tool's contract: every required one present, none extra, each of
     the right type and shape (policy.ARG_SCHEMAS);
  3. for order-scoped tools, fetches the order and checks that the verified sender owns it, before any of the
     order's data leaves this module;
  4. retries once when the system does not answer, then gives up and says so;
  5. checks the shape of what came back, so corrupted data is never passed on as fact;
  6. writes one audit event with the outcome and the time taken.
"""
import datetime
import time

from .orders import ServiceUnavailable
from .policy import TOOLS, authorize_agent_call, owns, return_eligibility, validate_args

FINAL = ("delivered", "cancelled", "returned")


class ToolResult:
    __slots__ = ("tool", "ok", "data", "error", "attempts", "ms")

    def __init__(self, tool, ok, data=None, error=None, attempts=0, ms=0.0):
        self.tool, self.ok, self.data, self.error, self.attempts, self.ms = tool, ok, data, error, attempts, ms

    def as_trace(self):
        return {"tool": self.tool, "ok": self.ok, "error": self.error, "attempts": self.attempts}


def _valid_order(order):
    return isinstance(order, dict) and isinstance(order.get("status"), str) and isinstance(order.get("items"), list)


def _valid_shipment(shipment):
    return isinstance(shipment, dict) and isinstance(shipment.get("events"), list)


class ToolExecutor:
    def __init__(self, system, audit, return_policy, clock, retries=1):
        self.system, self.audit, self.return_policy = system, audit, return_policy
        self.clock, self.retries = clock, retries

    def _with_retry(self, fn, *args):
        attempts = 0
        while True:
            attempts += 1
            try:
                return fn(*args), attempts
            except ServiceUnavailable:
                if attempts > self.retries:
                    raise ServiceUnavailable("gave up after %d attempts" % attempts)

    def call(self, tool, turn, sender9, **args):
        started = time.perf_counter()
        result = self._call(tool, sender9, args)
        result.ms = (time.perf_counter() - started) * 1000.0
        if result.error and result.error.split(":")[0].startswith(("invalid_", "unexpected_args", "missing_args")):
            logged = {"rejected": sorted(str(k)[:40] for k in args)}       # a rejected value is never logged as valid
        else:
            logged = {k: v for k, v in args.items() if k in ("order_ref", "reason")}
        self.audit.write("tool_call", self.clock(), turn=turn, tool=tool, level=TOOLS.get(tool, {}).get("level"),
                         args=logged, ok=result.ok, error=result.error, attempts=result.attempts)
        return result

    def _call(self, tool, sender9, args):
        decision = authorize_agent_call(tool)
        if not decision:
            return ToolResult(tool, False, error="denied:" + decision.reason)
        spec = TOOLS[tool]
        problem = validate_args(tool, args)
        if problem:
            return ToolResult(tool, False, error=problem)
        if tool == "handoff_to_human":       # the ticket itself is kept by the agent; nothing changes for the customer
            return ToolResult(tool, True, {"queued": True}, attempts=1)
        try:
            if tool == "list_customer_orders":
                orders, attempts = self._with_retry(self.system.orders_for_customer, sender9)
                return ToolResult(tool, True, [{"order_ref": o["order_ref"], "status": o["status"],
                                                "placed_on": o["placed_on"]} for o in orders], attempts=attempts)
            if spec["scope"] == "order":
                order, attempts = self._with_retry(self.system.get_order, args["order_ref"])
                if order is None:
                    return ToolResult(tool, False, error="not_found", attempts=attempts)
                if not _valid_order(order):
                    return ToolResult(tool, False, error="invalid_tool_output", attempts=attempts)
                if not owns(order, sender9):
                    return ToolResult(tool, False, error="not_owned", attempts=attempts)
                if tool == "get_order":
                    return ToolResult(tool, True, order, attempts=attempts)
                shipment, more = self._with_retry(self.system.get_shipment, args["order_ref"])
                attempts = max(attempts, more)      # attempts counts tries of the slowest call, not calls
                if shipment is not None and not _valid_shipment(shipment):
                    return ToolResult(tool, False, error="invalid_tool_output", attempts=attempts)
                if tool == "get_delivery_status":
                    return ToolResult(tool, True, {"order": order, "shipment": shipment}, attempts=attempts)
                if tool == "check_return_eligibility":
                    today = datetime.date.fromisoformat(self.clock()[:10])
                    verdict = return_eligibility(order, shipment, self.return_policy, self.system.product, today)
                    return ToolResult(tool, True, dict(verdict, order=order), attempts=attempts)
            return ToolResult(tool, False, error="not_implemented")
        except ServiceUnavailable:
            return ToolResult(tool, False, error="service_unavailable", attempts=self.retries + 1)
        except Exception as error:      # an adapter bug is a failed tool, never a crash and never a guess
            return ToolResult(tool, False, error="tool_error:%s" % type(error).__name__, attempts=1)


def active_first(orders, intent):
    """Which of the sender's orders a message without a number most likely means."""
    if intent == "return_request":
        return [o["order_ref"] for o in orders if o["status"] == "delivered"]
    active = [o["order_ref"] for o in orders if o["status"] not in FINAL]
    if active:
        return active
    return [orders[0]["order_ref"]] if len(orders) == 1 else []
