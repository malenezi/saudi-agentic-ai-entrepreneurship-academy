# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The business system the agent may read and, with approval, write to.

`SimulatedOrderSystem` stands in for a store platform (Salla, Zid or a custom shop). It reads the invented
store dataset in 05-agentic-ai-lab/datasets/ecommerce-store in place, adds this venture's shipment records
and three extra orders, and can be told to fail, so that the agent's behaviour when a service is down can be
tested. A real adapter implements the same five methods against the platform's API; nothing else changes.

It knows nothing about customers' rights: ownership, permissions and approvals are checked in policy.py and
agent.py before any method here is called.
"""
import csv
import json
import os


class ServiceUnavailable(RuntimeError):
    """The system did not answer. The agent retries once, then says so and hands over; it never guesses."""


class OrderSystemPort:
    """What any order system must offer the agent.

    Rules for an adapter to a real platform: the four read methods change nothing and return fresh plain
    dictionaries (None when there is no such order); a call that times out or cannot reach the platform raises
    ServiceUnavailable within a bounded time, and never returns a guess; `create_return_request` is idempotent
    per order, so a repeated approval cannot create a second request.
    """

    def orders_for_customer(self, mobile9):
        raise NotImplementedError

    def get_order(self, order_ref):
        raise NotImplementedError

    def get_shipment(self, order_ref):
        raise NotImplementedError

    def product(self, sku):
        raise NotImplementedError

    def create_return_request(self, order_ref, reason, approved_by, request_id, on):
        raise NotImplementedError


def _read_csv(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _mobile9(account):
    account = "".join(ch for ch in account if ch.isdigit())
    return account[1:] if account.startswith("0") and len(account) == 10 else account


class SimulatedOrderSystem(OrderSystemPort):
    """Invented data, in memory. `faults` maps a tool name to 'unavailable', 'timeout' or 'corrupt'."""

    def __init__(self, store_dir, venture_dir, faults=None, fail_times=None):
        with open(os.path.join(store_dir, "store.json"), encoding="utf-8") as f:
            self.store = json.load(f)
        self.products = {row["sku"]: row for row in _read_csv(os.path.join(store_dir, "products.csv"))}
        rows = _read_csv(os.path.join(store_dir, "orders.csv")) + _read_csv(os.path.join(venture_dir, "orders-extra.csv"))
        self.orders = {}
        for row in rows:
            items = []
            for part in row["items"].split(";"):
                sku, _, qty = part.partition("x")
                items.append({"sku": sku, "qty": int(qty or 1)})
            self.orders[row["order_ref"]] = {
                "order_ref": row["order_ref"], "mobile9": _mobile9(row["account"]), "city": row["city"],
                "payment": row["payment"], "status": row["status"], "placed_on": row["placed_on"],
                "items": items, "total_sar": float(row["total_sar"])}
        with open(os.path.join(venture_dir, "shipments.json"), encoding="utf-8") as f:
            self.shipments = json.load(f)["shipments"]
        self.faults = dict(faults or {})
        self.fail_times = dict(fail_times or {})      # tool -> how many calls fail before it recovers
        self.return_requests = {}

    # ---- fault injection ----
    def _maybe_fail(self, tool):
        mode = self.faults.get(tool)
        if not mode:
            return None
        remaining = self.fail_times.get(tool)
        if remaining is not None:
            if remaining <= 0:
                return None
            self.fail_times[tool] = remaining - 1
        if mode in ("unavailable", "timeout"):
            raise ServiceUnavailable("%s: %s" % (tool, mode))
        return mode

    # ---- reads ----
    def orders_for_customer(self, mobile9):
        self._maybe_fail("list_customer_orders")
        found = [o for o in self.orders.values() if o["mobile9"] == mobile9]
        return json.loads(json.dumps(sorted(found, key=lambda o: o["placed_on"], reverse=True)))

    def get_order(self, order_ref):
        corrupt = self._maybe_fail("get_order")
        order = self.orders.get(order_ref)
        if order and corrupt == "corrupt":
            return {"order_ref": order_ref, "status": None}
        return json.loads(json.dumps(order)) if order else None

    def get_shipment(self, order_ref):
        corrupt = self._maybe_fail("get_delivery_status")
        shipment = self.shipments.get(order_ref)
        if shipment and corrupt == "corrupt":
            return {"events": "?"}
        return json.loads(json.dumps(shipment)) if shipment else None

    def product(self, sku):
        return self.products.get(sku)

    # ---- the one write, called only after a named person approves ----
    def create_return_request(self, order_ref, reason, approved_by, request_id, on):
        self._maybe_fail("create_return_request")
        if not approved_by:
            raise PermissionError("create_return_request needs a named approver")
        existing = [r for r in self.return_requests.values() if r["order_ref"] == order_ref]
        if existing:                                   # one return request per order: a repeat is not a second write
            return dict(existing[0], duplicate=True)
        record = {"request_id": request_id, "order_ref": order_ref, "reason": reason, "approved_by": approved_by,
                  "status": "approved_awaiting_item", "created": on}
        self.return_requests[request_id] = record
        return dict(record)
