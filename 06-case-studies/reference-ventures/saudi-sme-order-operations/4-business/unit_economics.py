#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Unit economics of the reference venture, from editable assumptions.

حاسبة اقتصاديات الوحدة للمشروع المرجعي، من افتراضات قابلة للتعديل.

    python3 unit_economics.py                                  base case, three scenarios, sensitivity, verdict
    python3 unit_economics.py --set agent.success_on_eligible=0.7   change one assumption for this run
    python3 unit_economics.py --assumptions my-store.json      your own copy of assumptions.json
    python3 unit_economics.py --formulas                       every formula, with the base-case numbers in it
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
GROUPS = ("customer", "agent", "venture", "pricing")
WEAK_SAVING_PCT = 10.0      # below this share of today's cost, the saving alone is not a reason to buy

FORMULAS = """\
Store (the customer), per month
  resolved            = inquiries x eligible_share x success_on_eligible
  failed attempts     = inquiries x eligible_share x (1 - success_on_eligible)
  handed to staff     = inquiries - resolved
  cost today          = inquiries x staff_minutes_per_inquiry x staff_minute_cost
  left with staff     = handed x (staff_minutes_per_inquiry x handover_time_ratio) x staff_minute_cost
                        + failed attempts x failed_extra_staff_minutes x staff_minute_cost
                        + inquiries x return_requests_share x approval_minutes x staff_minute_cost
  cost with service   = monthly_fee + left with staff
  real saving         = cost today - cost with service              (staff TIME freed; cash only if hours are cut)
  break-even success  = the success_on_eligible at which real saving = 0, holding everything else
  payback on set-up   = (setup_fee + own_setup_hours x staff_hour_cost) / real saving

Venture (the vendor)
  cost per message    = model calls x (in_tokens x in_price + out_tokens x out_price) / 1e6
                        + infrastructure_per_message + quality_review_share x quality_review_minutes x venture_minute_cost
  cost per resolved   = cost per message / (eligible_share x success_on_eligible)
  cost to serve       = inquiries x cost per message + hosting
                        + (support_hours + maintenance_hours) x venture_hour_cost
  gross margin        = monthly_fee - cost to serve
  acquisition (CAC)   = sales_hours_per_customer_won x venture_hour_cost + marketing_per_customer_won
  onboarding, net     = onboarding_hours x venture_hour_cost - setup_fee
  payback             = (CAC + onboarding, net) / gross margin
  lifetime value      = gross margin / monthly_churn
  break-even stores   = fixed_costs_per_month / gross margin        (ignores the cost of acquiring them)
  pilot running cost  = 2 weeks of comparing every draft (half a minute each) + 6 weeks of message costs
                        + 1.5 months of hosting                      (onboarding is counted separately)
"""


def load_assumptions(path=DEFAULT):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def set_value(assumptions, dotted, value):
    group, _, key = dotted.partition(".")
    if group not in GROUPS or key not in assumptions.get(group, {}):
        raise KeyError("no assumption named %s" % dotted)
    assumptions[group][key]["value"] = float(value)


def _values(a):
    return {g: {k: spec["value"] for k, spec in a[g].items()} for g in GROUPS}


def validate(v):
    c, ag, ve, pr = v["customer"], v["agent"], v["venture"], v["pricing"]
    for name in ("eligible_share", "success_on_eligible", "quality_review_share"):
        if not 0 <= ag[name] <= 1:
            raise ValueError("agent.%s must be between 0 and 1" % name)
    if not 0 < ag["eligible_share"] * ag["success_on_eligible"]:
        raise ValueError("eligible_share x success_on_eligible must be greater than 0")
    if not 0 <= c["return_requests_share"] <= 1 or not 0 <= ve["monthly_churn"] <= 1:
        raise ValueError("shares must be between 0 and 1")
    for group, values in v.items():
        for key, value in values.items():
            if value < 0:
                raise ValueError("%s.%s cannot be negative" % (group, key))
    if c["monthly_inquiries"] <= 0 or pr["monthly_fee"] <= 0:
        raise ValueError("monthly_inquiries and monthly_fee must be greater than 0")


def compute(assumptions):
    v = _values(assumptions)
    validate(v)
    c, ag, ve, pr = v["customer"], v["agent"], v["venture"], v["pricing"]
    n, e, s = c["monthly_inquiries"], ag["eligible_share"], ag["success_on_eligible"]
    rate = e * s
    resolved, failed, handed = n * rate, n * e * (1 - s), n * (1 - rate)
    price_per_resolved = pr["monthly_fee"] / resolved

    # The venture's cost per resolved interaction: the toolkit calculator, unchanged.
    per = cost_per_resolved_task.compute(
        calls=ag["model_calls_per_message"], in_tokens=ag["input_tokens_per_call"], out_tokens=ag["output_tokens_per_call"],
        in_price=ag["price_per_million_input_tokens"], out_price=ag["price_per_million_output_tokens"],
        tool_cost=ag["infrastructure_per_message"], review_rate=ag["quality_review_share"],
        review_minutes=ag["quality_review_minutes"], minute_cost=ag["venture_minute_cost"],
        success_rate=rate, escalation_rate=0.0, escalation_cost=0.0, price=price_per_resolved)
    # A hand-over costs the venture nothing extra here: the ticket is automatic and the store's staff take the
    # message. That staff time, and the extra time after a failed attempt, is on the store's side below.

    # The store's side: the toolkit calculator, unchanged. It takes one figure for minutes per returned task,
    # so the extra minutes after failed attempts are averaged into it.
    minute = c["staff_minute_cost"]
    handover_minutes = c["staff_minutes_per_inquiry"] * c["handover_time_ratio"]
    returned_minutes = (handed * handover_minutes + failed * ag["failed_extra_staff_minutes"]) / handed if handed else 0.0
    approvals = n * c["return_requests_share"]
    store = buyer_return.compute(
        tasks=n, minutes_per_task=c["staff_minutes_per_inquiry"], minute_cost=minute, fee=pr["monthly_fee"],
        returned_tasks=handed, returned_minutes=returned_minutes, approvals=approvals,
        approval_minutes=c["approval_minutes"], setup=pr["setup_fee"] + c["own_setup_hours"] * c["staff_hour_cost"])
    # Break-even: the success rate on eligible messages at which the store's real saving is zero.
    # saving(s) = n*e*(h + x)*minute * s - [fee + approvals + n*(h - i)*minute + n*e*x*minute], linear in s.
    i, h, x = c["staff_minutes_per_inquiry"], handover_minutes, ag["failed_extra_staff_minutes"]
    fixed_gap = pr["monthly_fee"] + approvals * c["approval_minutes"] * minute + n * (h - i) * minute + n * e * x * minute
    per_point = n * e * (h + x) * minute
    break_even_success = fixed_gap / per_point if per_point else float("inf")

    # What the venture adds on top: a whole customer, and the whole company.
    serve_hours = ve["support_hours_per_customer"] + ve["maintenance_hours_per_customer"]
    cogs = n * per["cost_per_attempt"] + ve["hosting_per_customer"] + serve_hours * ve["venture_hour_cost"]
    contribution = pr["monthly_fee"] - cogs
    onboarding_net = ve["onboarding_hours"] * ve["venture_hour_cost"] - pr["setup_fee"]
    cac = ve["sales_hours_per_customer_won"] * ve["venture_hour_cost"] + ve["marketing_per_customer_won"]
    lifetime_months = 1.0 / ve["monthly_churn"] if ve["monthly_churn"] > 0 else float("inf")
    weekly = n / 4.33
    pilot = (2 * weekly * 0.5 * ve["venture_hour_cost"] / 60.0 + 6 * weekly * per["cost_per_attempt"]
             + 1.5 * ve["hosting_per_customer"])
    return {
        "resolution_rate": rate, "resolved_per_month": resolved, "failed_per_month": failed, "handed_per_month": handed,
        "cost_per_message": per["cost_per_attempt"], "model_cost_per_message": per["model_cost"],
        "cost_per_resolved": per["cost_per_resolved"], "price_per_resolved": price_per_resolved,
        "store_cost_today": store["cost_today"], "store_left_with_staff": store["left_with_staff"],
        "store_cost_with_service": store["cost_with_service"],
        "store_real_saving": store["real_saving"], "store_real_saving_pct": store["real_pct"],
        "store_hours_freed": (store["cost_today"] - store["left_with_staff"]) / minute / 60.0 if minute else 0.0,
        "store_payback_months": store["payback_months"],
        "store_break_even_success": break_even_success, "store_break_even_resolution": break_even_success * e,
        "revenue_per_customer": pr["monthly_fee"], "cogs_per_customer": cogs,
        "contribution_per_customer": contribution, "gross_margin_pct": 100.0 * contribution / pr["monthly_fee"],
        "onboarding_net_cost": onboarding_net, "cac": cac,
        "cac_payback_months": (cac + onboarding_net) / contribution if contribution > 0 else None,
        "lifetime_months": lifetime_months, "ltv": contribution * lifetime_months if contribution > 0 else 0.0,
        "ltv_to_cac": contribution * lifetime_months / (cac + onboarding_net) if contribution > 0 and cac + onboarding_net > 0 else None,
        "break_even_customers": ve["fixed_costs_per_month"] / contribution if contribution > 0 else None,
        "pilot_cost_to_venture": pilot, "pilot_fee": pr["pilot_fee"],
    }


def with_changes(assumptions, changes):
    copy = json.loads(json.dumps(assumptions))
    for key, value in changes.items():
        set_value(copy, key, value)
    return copy


def scenario_results(assumptions):
    return [(s["name"], compute(with_changes(assumptions, s["set"]))) for s in assumptions.get("scenarios", [])]


def sensitivity(assumptions):
    """One assumption at a time, low and high: (name, low, high, saving at low, saving at high, margin low, margin high)."""
    rows = []
    for key, (low, high) in assumptions.get("sensitivity", {}).get("ranges", {}).items():
        a, b = compute(with_changes(assumptions, {key: low})), compute(with_changes(assumptions, {key: high}))
        rows.append((key, low, high, a["store_real_saving"], b["store_real_saving"], a["gross_margin_pct"], b["gross_margin_pct"]))
    return sorted(rows, key=lambda r: -abs(r[4] - r[3]))


def verdict(r):
    """A plain sentence on whether the numbers, as assumed, make a case. Never a claim about a real store."""
    if r["store_real_saving"] <= 0:
        return "NO CASE at these assumptions: the store pays more with the service than without it."
    if r["contribution_per_customer"] <= 0:
        return "NO CASE at these assumptions: each store costs the venture more than it pays."
    if r["store_real_saving_pct"] < WEAK_SAVING_PCT:
        return ("WEAK CASE at these assumptions: the store's saving is %.0f%% of what the work costs it today, under the "
                "%.0f%% below which a saving alone is not a reason to buy. The offer would have to rest on answers outside "
                "working hours and on fewer wrong promises, which this calculator does not price." % (
                    r["store_real_saving_pct"], WEAK_SAVING_PCT))
    return "A case on paper at these assumptions (store saving %.0f%%). It is a projection until a store's own numbers replace them." % r["store_real_saving_pct"]


def _money(x):
    return "n/a" if x is None else "{:,.2f}".format(x) if abs(x) < 10 else "{:,.0f}".format(x)


def _months(x):
    return "never" if x is None else "%.1f" % x


def _count(x):
    return "n/a" if x is None else "%.0f" % x


def _success(r):
    s = r["store_break_even_success"]
    return "not reachable" if s > 1 else "%.0f%%" % (100 * s)


def base_rows(a, r):
    cur = a["currency"]
    return [
        ("Share of messages resolved without staff", "%.0f%% (%.0f a month)" % (100 * r["resolution_rate"], r["resolved_per_month"])),
        ("Venture cost per resolved interaction", "%s %s" % (cur, _money(r["cost_per_resolved"]))),
        ("Effective price per resolved interaction", "%s %s" % (cur, _money(r["price_per_resolved"]))),
        ("Store: cost of the work today", "%s %s a month" % (cur, _money(r["store_cost_today"]))),
        ("Store: cost with the service", "%s %s a month" % (cur, _money(r["store_cost_with_service"]))),
        ("Store: real saving", "%s %s a month (%.0f%%)" % (cur, _money(r["store_real_saving"]), r["store_real_saving_pct"])),
        ("Store: staff hours freed", "%.0f a month" % r["store_hours_freed"]),
        ("Store: break-even success on eligible messages", "%s (%.0f%% of all messages resolved)" % (
            _success(r), 100 * r["store_break_even_resolution"]) if r["store_break_even_success"] <= 1 else "not reachable at this price"),
        ("Store: payback on set-up", "%s months" % _months(r["store_payback_months"])),
        ("Venture: cost to serve one store", "%s %s a month" % (cur, _money(r["cogs_per_customer"]))),
        ("Venture: gross margin per store", "%s %s a month (%.0f%%)" % (cur, _money(r["contribution_per_customer"]), r["gross_margin_pct"])),
        ("Venture: acquisition cost (CAC)", "%s %s" % (cur, _money(r["cac"]))),
        ("Venture: onboarding cost after the set-up fee", "%s %s" % (cur, _money(r["onboarding_net_cost"]))),
        ("Venture: months to recover CAC and onboarding", _months(r["cac_payback_months"])),
        ("Venture: lifetime value to acquisition cost", "n/a" if r["ltv_to_cac"] is None else "%.1f" % r["ltv_to_cac"]),
        ("Venture: stores needed to cover fixed costs", _count(r["break_even_customers"])),
        ("Pilot: running cost to the venture against the pilot fee", "%s %s against %s %s" % (cur, _money(r["pilot_cost_to_venture"]), cur, _money(r["pilot_fee"]))),
    ]


def text_report(a, r):
    out = ["Reference venture unit economics: ILLUSTRATIVE assumptions, not validated results", "-" * 78]
    out += ["%-58s %s" % row for row in base_rows(a, r)]
    out += ["", verdict(r)]
    return "\n".join(out) + "\n"


def markdown(a, base, scenarios, sens):
    cur = a["currency"]
    out = ["<!-- Generated by `python3 unit_economics.py --markdown > unit-economics-output.md`. Do not edit by hand. -->", "",
           "All figures are projections from the illustrative assumptions in `assumptions.json`. None is a measured result.", "",
           "| Base case (illustrative) | Value |", "|---|---|"]
    out += ["| %s | %s |" % row for row in base_rows(a, base)]
    out += ["", "**%s**" % verdict(base), "",
            "| Scenario (illustrative) | Resolved | Store saving | Break-even success | Gross margin | CAC payback (months) | Stores to break even |",
            "|---|---|---|---|---|---|---|"]
    for name, r in scenarios:
        out.append("| %s | %.0f%% | %s %s (%.0f%%) | %s | %.0f%% | %s | %s |" % (
            name, 100 * r["resolution_rate"], cur, _money(r["store_real_saving"]), r["store_real_saving_pct"], _success(r),
            r["gross_margin_pct"], _months(r["cac_payback_months"]), _count(r["break_even_customers"])))
    out += ["", "| One assumption changed (illustrative) | Low | High | Store saving at low | Store saving at high | Margin at low | Margin at high |",
            "|---|---|---|---|---|---|---|"]
    for key, low, high, s_low, s_high, m_low, m_high in sens:
        out.append("| `%s` | %g | %g | %s %s | %s %s | %.0f%% | %.0f%% |" % (key, low, high, cur, _money(s_low), cur, _money(s_high), m_low, m_high))
    return "\n".join(out) + "\n"


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Unit economics of the reference venture")
    parser.add_argument("--assumptions", default=DEFAULT)
    parser.add_argument("--set", action="append", default=[], metavar="GROUP.KEY=VALUE")
    parser.add_argument("--markdown", action="store_true")
    parser.add_argument("--formulas", action="store_true")
    args = parser.parse_args(argv)
    try:
        a = load_assumptions(args.assumptions)
        for item in args.set:
            key, _, value = item.partition("=")
            set_value(a, key.strip(), value)
        base = compute(a)
        scenarios, sens = scenario_results(a), sensitivity(a)
    except (KeyError, ValueError, OSError) as error:
        print("Error: %s" % error, file=sys.stderr)
        return 2
    if args.formulas:
        sys.stdout.write(FORMULAS)
        return 0
    if args.markdown:
        sys.stdout.write(markdown(a, base, scenarios, sens))
        return 0
    sys.stdout.write(text_report(a, base))
    cur = a["currency"]
    print("\nScenarios (illustrative; each changes the base case as stated in assumptions.json)")
    print("%-42s %9s %16s %11s %8s %8s" % ("", "resolved", "store saving", "break-even", "margin", "stores"))
    for name, r in scenarios:
        print("%-42s %8.0f%% %9s (%3.0f%%) %11s %7.0f%% %8s" % (
            name, 100 * r["resolution_rate"], _money(r["store_real_saving"]), r["store_real_saving_pct"], _success(r),
            r["gross_margin_pct"], _count(r["break_even_customers"])))
    print("\nSensitivity: one assumption at a time (store saving in %s a month)" % cur)
    for key, low, high, s_low, s_high, _, _ in sens:
        print("  %-38s %6g -> %8s   %6g -> %8s" % (key, low, _money(s_low), high, _money(s_high)))
    print("\nFormulas: --formulas. Assumptions: assumptions.json (every value has a unit, a basis and a note).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
