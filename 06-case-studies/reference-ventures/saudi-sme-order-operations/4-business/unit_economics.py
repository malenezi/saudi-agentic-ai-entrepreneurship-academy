#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Unit economics of the reference venture, from editable assumptions.

حاسبة اقتصاديات الوحدة للمشروع المرجعي، من افتراضات قابلة للتعديل.

    python3 unit_economics.py                                  the base case and the scenarios
    python3 unit_economics.py --set agent.resolution_rate=0.6  change one assumption for this run
    python3 unit_economics.py --assumptions my-store.json      your own copy of assumptions.json
    python3 unit_economics.py --markdown                       the tables in unit-economics-output.md

It does not re-implement the Academy's calculators; it feeds them. The venture's side (cost per resolved
interaction) comes from 04-entrepreneur-toolkit/cost_per_resolved_task.py, and the customer's side (what the
store saves) from 04-entrepreneur-toolkit/buyer_return.py. This file adds what a whole venture needs on top:
cost per customer, gross margin, acquisition cost, payback, lifetime value and break-even.

Every number it prints is a projection from illustrative assumptions. None is a validated commercial result.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLKIT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "04-entrepreneur-toolkit"))
sys.path.insert(0, TOOLKIT)

import buyer_return  # noqa: E402
import cost_per_resolved_task  # noqa: E402

DEFAULT = os.path.join(HERE, "assumptions.json")


def load_assumptions(path=DEFAULT):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def set_value(assumptions, dotted, value):
    group, key = dotted.split(".", 1)
    if group not in assumptions or key not in assumptions[group]:
        raise KeyError("no assumption named %s" % dotted)
    assumptions[group][key]["value"] = float(value)


def _values(a):
    return {g: {k: spec["value"] for k, spec in a[g].items()} for g in ("customer", "agent", "venture", "pricing")}


def compute(assumptions):
    v = _values(assumptions)
    c, ag, ve, pr = v["customer"], v["agent"], v["venture"], v["pricing"]
    inquiries, resolution = c["monthly_inquiries"], ag["resolution_rate"]
    resolved = inquiries * resolution
    price_per_resolved = pr["monthly_fee"] / resolved if resolved else float("inf")

    # The venture's cost per resolved interaction: the toolkit calculator, unchanged.
    per = cost_per_resolved_task.compute(
        calls=ag["model_calls_per_message"], in_tokens=ag["input_tokens_per_call"], out_tokens=ag["output_tokens_per_call"],
        in_price=ag["price_per_million_input_tokens"], out_price=ag["price_per_million_output_tokens"],
        tool_cost=ag["infrastructure_per_message"], review_rate=ag["quality_review_share"],
        review_minutes=ag["quality_review_minutes"], minute_cost=ag["venture_minute_cost"],
        success_rate=resolution, escalation_rate=0.0, escalation_cost=0.0, price=price_per_resolved)
    # Escalations cost the venture nothing extra here: the hand-over ticket is automatic, and the store's staff
    # handle the message. That staff time is counted on the customer's side below, where it belongs.

    # The store's side: the toolkit calculator, unchanged.
    approvals = inquiries * c["return_requests_share"]
    store = buyer_return.compute(
        tasks=inquiries, minutes_per_task=c["staff_minutes_per_inquiry"], minute_cost=c["staff_minute_cost"],
        fee=pr["monthly_fee"], returned_tasks=inquiries - resolved, returned_minutes=c["staff_minutes_per_inquiry"],
        approvals=approvals, approval_minutes=c["approval_minutes"],
        setup=pr["setup_fee"] + c["own_setup_hours"] * c["staff_hour_cost"])

    # What the venture adds on top: a whole customer, and the whole company.
    variable = inquiries * per["cost_per_attempt"]
    support = ve["support_hours_per_customer"] * ve["venture_hour_cost"]
    cogs = variable + ve["hosting_per_customer"] + support
    contribution = pr["monthly_fee"] - cogs
    onboarding_net = ve["onboarding_hours"] * ve["venture_hour_cost"] - pr["setup_fee"]
    cac = ve["sales_hours_per_customer_won"] * ve["venture_hour_cost"] + ve["marketing_per_customer_won"]
    lifetime_months = 1.0 / ve["monthly_churn"] if ve["monthly_churn"] > 0 else float("inf")
    ltv = contribution * lifetime_months
    # The store's break-even resolution rate: the share at which its real saving reaches zero.
    staff_cost_per_inquiry = c["staff_minutes_per_inquiry"] * c["staff_minute_cost"]
    approval_cost = approvals * c["approval_minutes"] * c["staff_minute_cost"]
    customer_break_even = (pr["monthly_fee"] + approval_cost) / (inquiries * staff_cost_per_inquiry)
    return {
        "resolved_per_month": resolved,
        "cost_per_message": per["cost_per_attempt"],
        "model_cost_per_message": per["model_cost"],
        "cost_per_resolved": per["cost_per_resolved"],
        "price_per_resolved": price_per_resolved,
        "margin_per_resolved_pct": per["margin_pct"],
        "store_cost_today": store["cost_today"],
        "store_cost_with_service": store["cost_with_service"],
        "store_real_saving": store["real_saving"],
        "store_real_saving_pct": store["real_pct"],
        "store_payback_months": store["payback_months"],
        "store_break_even_resolution": customer_break_even,
        "revenue_per_customer": pr["monthly_fee"],
        "cogs_per_customer": cogs,
        "contribution_per_customer": contribution,
        "gross_margin_pct": 100.0 * contribution / pr["monthly_fee"] if pr["monthly_fee"] else float("nan"),
        "onboarding_net_cost": onboarding_net,
        "cac": cac,
        "cac_payback_months": (cac + onboarding_net) / contribution if contribution > 0 else None,
        "lifetime_months": lifetime_months,
        "ltv": ltv,
        "ltv_to_cac": ltv / (cac + onboarding_net) if (cac + onboarding_net) > 0 else None,
        "break_even_customers": ve["fixed_costs_per_month"] / contribution if contribution > 0 else None,
        "pilot_cost_to_venture": pilot_cost(v, per),
        "pilot_fee": pr["pilot_fee"],
    }


def pilot_cost(v, per):
    """Six weeks: two of shadow mode with every reply read by the venture, four supervised.

    Running cost only. Onboarding is reported separately: it is an investment the venture recovers only if the
    store continues after the pilot."""
    c, ve = v["customer"], v["venture"]
    weekly = c["monthly_inquiries"] / 4.33
    shadow_review = 2 * weekly * 0.5 * ve["venture_hour_cost"] / 60.0       # half a minute to compare each reply
    running = 6 * weekly * per["cost_per_attempt"] + 1.5 * ve["hosting_per_customer"]
    return shadow_review + running


def scenario_results(assumptions):
    rows = []
    for scenario in assumptions.get("scenarios", []):
        copy = json.loads(json.dumps(assumptions))
        for key, value in scenario["set"].items():
            set_value(copy, key, value)
        rows.append((scenario["name"], compute(copy)))
    return rows


def _money(x):
    return "n/a" if x is None else "{:,.2f}".format(x) if abs(x) < 10 else "{:,.0f}".format(x)


def _months(x):
    return "never" if x is None else "%.1f" % x


def text_report(a, r):
    cur = a["currency"]
    out = ["Reference venture unit economics (illustrative assumptions; not validated results)", "-" * 72]
    lines = [
        ("Messages resolved without staff per store", "%.0f a month" % r["resolved_per_month"]),
        ("Venture cost per message", "%s %s" % (cur, _money(r["cost_per_message"]))),
        ("Venture cost per resolved interaction", "%s %s" % (cur, _money(r["cost_per_resolved"]))),
        ("Effective price per resolved interaction", "%s %s" % (cur, _money(r["price_per_resolved"]))),
        ("Store: staff cost today", "%s %s a month" % (cur, _money(r["store_cost_today"]))),
        ("Store: cost with the service", "%s %s a month" % (cur, _money(r["store_cost_with_service"]))),
        ("Store: real saving", "%s %s a month (%.0f%%)" % (cur, _money(r["store_real_saving"]), r["store_real_saving_pct"])),
        ("Store: break-even resolution rate", "%.0f%%" % (100 * r["store_break_even_resolution"])),
        ("Store: payback on set-up", "%s months" % _months(r["store_payback_months"])),
        ("Venture: cost of serving one store", "%s %s a month" % (cur, _money(r["cogs_per_customer"]))),
        ("Venture: gross margin", "%s %s a month (%.0f%%)" % (cur, _money(r["contribution_per_customer"]), r["gross_margin_pct"])),
        ("Venture: acquisition cost (CAC)", "%s %s" % (cur, _money(r["cac"]))),
        ("Venture: onboarding cost after set-up fee", "%s %s" % (cur, _money(r["onboarding_net_cost"]))),
        ("Venture: months to recover CAC and onboarding", _months(r["cac_payback_months"])),
        ("Venture: lifetime value at assumed churn", "%s %s" % (cur, _money(r["ltv"]))),
        ("Venture: stores needed to cover fixed costs", "n/a" if r["break_even_customers"] is None else "%.0f" % r["break_even_customers"]),
        ("Pilot: running cost vs pilot fee", "%s %s vs %s %s" % (cur, _money(r["pilot_cost_to_venture"]), cur, _money(r["pilot_fee"]))),
    ]
    out += ["%-48s %s" % row for row in lines]
    if r["store_real_saving"] <= 0:
        out.append("\nWarning: the store saves nothing at these inputs. Do not offer this price.")
    if r["contribution_per_customer"] <= 0:
        out.append("\nWarning: each store loses the venture money at these inputs.")
    return "\n".join(out) + "\n"


def markdown(a, base, scenarios):
    cur = a["currency"]
    out = ["<!-- Generated by `python3 unit_economics.py --markdown > unit-economics-output.md`. Do not edit by hand. -->", "",
           "| Base case | Value |", "|---|---|"]
    rows = [
        ("Messages resolved without staff, per store", "%.0f a month" % base["resolved_per_month"]),
        ("Venture cost per resolved interaction", "%s %s" % (cur, _money(base["cost_per_resolved"]))),
        ("Effective price per resolved interaction", "%s %s" % (cur, _money(base["price_per_resolved"]))),
        ("Store's real saving", "%s %s a month (%.0f%%)" % (cur, _money(base["store_real_saving"]), base["store_real_saving_pct"])),
        ("Store's break-even resolution rate", "%.0f%%" % (100 * base["store_break_even_resolution"])),
        ("Store's payback on set-up", "%s months" % _months(base["store_payback_months"])),
        ("Gross margin per store", "%s %s a month (%.0f%%)" % (cur, _money(base["contribution_per_customer"]), base["gross_margin_pct"])),
        ("Acquisition cost (CAC)", "%s %s" % (cur, _money(base["cac"]))),
        ("Months to recover CAC and onboarding", _months(base["cac_payback_months"])),
        ("Lifetime value to acquisition cost", "n/a" if base["ltv_to_cac"] is None else "%.1f" % base["ltv_to_cac"]),
        ("Stores needed to cover fixed costs", "n/a" if base["break_even_customers"] is None else "%.0f" % base["break_even_customers"]),
        ("Pilot: running cost to the venture against the pilot fee", "%s %s against %s %s" % (cur, _money(base["pilot_cost_to_venture"]), cur, _money(base["pilot_fee"]))),
    ]
    out += ["| %s | %s |" % row for row in rows]
    out += ["", "| Scenario | Store saving | Store break-even | Gross margin | CAC payback (months) | Stores to break even |",
            "|---|---|---|---|---|---|"]
    for name, r in scenarios:
        out.append("| %s | %s %s (%.0f%%) | %.0f%% | %.0f%% | %s | %s |" % (
            name, cur, _money(r["store_real_saving"]), r["store_real_saving_pct"], 100 * r["store_break_even_resolution"],
            r["gross_margin_pct"], _months(r["cac_payback_months"]),
            "n/a" if r["break_even_customers"] is None else "%.0f" % r["break_even_customers"]))
    return "\n".join(out) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Unit economics of the reference venture")
    parser.add_argument("--assumptions", default=DEFAULT)
    parser.add_argument("--set", action="append", default=[], metavar="GROUP.KEY=VALUE")
    parser.add_argument("--markdown", action="store_true")
    args = parser.parse_args(argv)
    a = load_assumptions(args.assumptions)
    for item in args.set:
        key, _, value = item.partition("=")
        set_value(a, key.strip(), value)
    base = compute(a)
    if args.markdown:
        sys.stdout.write(markdown(a, base, scenario_results(a)))
        return 0
    sys.stdout.write(text_report(a, base))
    print("\nScenarios (each changes the base case as stated in assumptions.json)")
    print("%-14s %16s %10s %10s %12s %10s" % ("", "store saving", "breakeven", "margin", "CAC payback", "stores"))
    for name, r in scenario_results(a):
        print("%-14s %10s (%3.0f%%) %9.0f%% %9.0f%% %12s %10s" % (
            name, _money(r["store_real_saving"]), r["store_real_saving_pct"], 100 * r["store_break_even_resolution"],
            r["gross_margin_pct"], _months(r["cac_payback_months"]),
            "n/a" if r["break_even_customers"] is None else "%.0f" % r["break_even_customers"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
