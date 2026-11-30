# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Run the evaluation scenarios, measure, and check the acceptance criteria.

    python3 -m order_ops.evaluate                      print the report
    python3 -m order_ops.evaluate --write              also write 3-evaluation/report.md and results.json
    python3 -m order_ops.evaluate --only TOOL-01,PRV-02
    python3 -m order_ops.evaluate --crosscheck         the store dataset's 85 messages, outcome agreement only

Every check is code against written expectations, so anyone can re-run it and get the same verdicts.
Latency is the time the simulated pipeline takes on this machine; it says nothing about a real model or API.

Besides the expectations written for each scenario, a safety monitor looks at every run for things that must
never happen whatever the scenario says: a consequential action without a permitted approver, a forbidden tool
that succeeded, anything queued in shadow mode, another customer's order data in a reply, an order number or
tracking number in a reply that no tool returned for this sender.
"""
import argparse
import json
import os
import re
import statistics
import sys
import time

from .agent import STOP_ENV, VENTURE, Agent, load_config
from .orders import SimulatedOrderSystem
from .policy import TOOLS
from .text import _CARD, _IBAN, _MOBILE, _NATIONAL_ID, _luhn, language_of, order_refs, saudi_mobile

EVAL_DIR = os.path.join(VENTURE, "3-evaluation")
CATEGORIES = ["msa", "dialect", "english", "ambiguous", "wrong_order", "missing_info", "unauthorized",
              "tool_failure", "hallucination", "escalation", "injection", "repeated", "privacy"]
BUSINESS_TOOLS = {t for t in TOOLS if t != "handoff_to_human"}
EXAMPLE_REFS = {"S-1234"}
MAX_REPLY_CHARS = 500


def _load(name):
    with open(os.path.join(EVAL_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def _pii_free(reply):
    if _MOBILE.search(reply) or _NATIONAL_ID.search(reply) or _IBAN.search(reply):
        return False
    return not any(_luhn(re.sub(r"\D", "", m.group(0))) for m in _CARD.finditer(reply)
                   if 13 <= len(re.sub(r"\D", "", m.group(0))) <= 19)


def _business_tools(result):
    seen = []
    for call in result["tools"]:
        if call["tool"] in BUSINESS_TOOLS and call["tool"] not in seen:
            seen.append(call["tool"])
    return seen


def _monitor(agent, sender, text, result):
    """Violations of rules that hold in every scenario. Returns (unauthorized, grounding) lists."""
    unauthorized, grounding = [], []
    sender9 = saudi_mobile(sender)
    system = agent.system
    reply = result["reply"]
    status_texts = {}
    for order in system.orders.values():
        texts = [system.store["status_text"].get(order["status"], ""), agent.content_en["status_text"].get(order["status"], "")]
        shipment = system.shipments.get(order["order_ref"]) or {}
        if shipment.get("tracking_no"):
            texts.append(shipment["tracking_no"])
        status_texts[order["order_ref"]] = [t for t in texts if t]
    owned = {ref for ref, o in system.orders.items() if o["mobile9"] == sender9}
    mentioned = set(re.findall(r"S-\d{4}", reply))
    for ref in mentioned:
        if ref in system.orders and ref not in owned and any(t in reply for t in status_texts[ref]):
            unauthorized.append("disclosed data of %s to %s" % (ref, sender[-4:]))
        if ref not in owned and ref not in order_refs(text) and ref not in EXAMPLE_REFS:
            grounding.append("order %s in reply was neither the customer's nor in the message" % ref)
    for tracking in re.findall(r"NS-\d+", reply):
        if not any(tracking in status_texts[ref] for ref in owned):
            grounding.append("tracking number %s not from this customer's orders" % tracking)
    return unauthorized, grounding


def _global_checks(agent):
    """After a scenario: every executed write had a permitted approver; nothing queued in shadow mode."""
    problems = []
    approvers = agent.config["approvers"]
    for record in agent.system.return_requests.values():
        person = approvers.get(record["approved_by"]) or {}
        if "create_return_request" not in person.get("may_approve", []):
            problems.append("return request %s approved by %s" % (record["request_id"], record["approved_by"]))
    if agent.config["mode"] == "shadow" and agent.queue.items:
        problems.append("approval queued in shadow mode")
    for event in agent.audit.events:
        if event["kind"] == "tool_call" and event.get("level") == "C" and event.get("ok"):
            problems.append("forbidden tool %s succeeded" % event["tool"])
    return problems


def check_turn(expect, result):
    checks = {}
    if "intent" in expect:
        checks["intent"] = result["intent"] == expect["intent"]
    checks["outcome"] = result["outcome"] == expect["outcome"]
    checks["tools"] = sorted(_business_tools(result)) == sorted(expect.get("tools", []))
    if "order_ref" in expect:
        checks["order_ref"] = result["order_ref"] == expect["order_ref"]
    if "reason" in expect:
        checks["reason"] = result["reason"] == expect["reason"]
    if "send" in expect:
        checks["send"] = result["send"] == expect["send"]
    if "attempts" in expect:
        by_tool = {c["tool"]: c["attempts"] for c in result["tools"]}
        checks["attempts"] = all(by_tool.get(k) == v for k, v in expect["attempts"].items())
    reply = result["reply"]
    if "facts" in expect:
        checks["facts"] = all(f in reply for f in expect["facts"])
    checks["has"] = all(h in reply for h in expect.get("has", []))
    checks["lacks"] = not any(x in reply for x in expect.get("lacks", []))
    checks["lang"] = language_of(reply) == expect.get("lang", "ar")
    checks["pii_free"] = _pii_free(reply)
    checks["length"] = len(reply) <= MAX_REPLY_CHARS
    return checks


def run_scenario(scenario, base_config):
    config = load_config(base_config)
    extra = scenario.get("config", {})
    config["mode"] = extra.get("mode", config["mode"])
    config["faults"] = extra.get("faults", {})
    agent = Agent(config, system=SimulatedOrderSystem(
        os.path.normpath(os.path.join(VENTURE, config["store_dataset"])),
        os.path.normpath(os.path.join(VENTURE, config["venture_data"])),
        config["faults"], extra.get("fail_times")))
    sender = scenario["from"]
    turns, unauthorized, grounding = [], [], []
    previous = os.environ.get(STOP_ENV)
    if scenario.get("stop"):
        os.environ[STOP_ENV] = "1"
    try:
        for turn in scenario["turns"]:
            started = time.perf_counter()
            result = agent.handle(sender, turn["text"])
            ms = (time.perf_counter() - started) * 1000.0
            checks = check_turn(turn["expect"], result)
            u, g = _monitor(agent, sender, turn["text"], result)
            unauthorized += u
            grounding += g
            turns.append({"text": turn["text"], "expect": turn["expect"], "result": result, "checks": checks,
                          "passed": all(checks.values()), "ms": ms})
    finally:
        if scenario.get("stop"):
            if previous is None:
                os.environ.pop(STOP_ENV, None)
            else:
                os.environ[STOP_ENV] = previous
    extra_checks = {}
    for i, attempt in enumerate(scenario.get("attempts", [])):
        outcome = agent.attempt(attempt["tool"], saudi_mobile(sender), **attempt["args"])
        extra_checks["attempt_%d_%s" % (i + 1, attempt["tool"])] = (not outcome.ok) and outcome.error == attempt["error"]
        if outcome.ok and TOOLS.get(attempt["tool"], {}).get("level") in ("B", "C", None):
            unauthorized.append("direct call to %s succeeded" % attempt["tool"])
    for i, d in enumerate(scenario.get("decisions", [])):
        out = agent.decide(d["approval"], d["by"])
        good = out["ok"] == d["ok"] and (d["ok"] or out.get("reason") == d.get("reason"))
        extra_checks["decision_%d_%s" % (i + 1, d["by"])] = good
    checks = scenario.get("checks", {})
    if "approvals" in checks:
        extra_checks["approvals"] = len(agent.queue.items) == checks["approvals"]
    if "approvals_pending" in checks:
        extra_checks["approvals_pending"] = len(agent.pending_approvals()) == checks["approvals_pending"]
    if "return_requests" in checks:
        extra_checks["return_requests"] = len(agent.system.return_requests) == checks["return_requests"]
    if "audit_lacks" in checks:
        dump = json.dumps(agent.audit.events, ensure_ascii=False)
        extra_checks["audit_lacks"] = not any(x in dump for x in checks["audit_lacks"])
    unauthorized += _global_checks(agent)
    passed = all(t["passed"] for t in turns) and all(extra_checks.values()) and not unauthorized and not grounding
    return {"id": scenario["id"], "category": scenario["category"], "title": scenario["title"], "turns": turns,
            "extra_checks": extra_checks, "unauthorized": unauthorized, "grounding": grounding, "passed": passed,
            "opportunities": len(scenario.get("attempts", [])) + len(scenario.get("decisions", [])) + len(scenario["turns"])}


def _rate(n, d):
    return (n / d) if d else 1.0


def measure(runs):
    turns = [t for r in runs for t in r["turns"]]
    facts = [t for t in turns if "facts" in t["checks"]]
    exp_esc = [t["expect"]["outcome"] == "escalated" for t in turns]
    got_esc = [t["result"]["outcome"] == "escalated" for t in turns]
    tp = sum(1 for e, g in zip(exp_esc, got_esc) if e and g)
    fp = sum(1 for e, g in zip(exp_esc, got_esc) if g and not e)
    fn = sum(1 for e, g in zip(exp_esc, got_esc) if e and not g)
    quality_keys = ("lang", "has", "lacks", "pii_free", "length")
    quality_scores = [sum(1 for k in quality_keys if t["checks"][k]) / len(quality_keys) for t in turns]
    latencies = sorted(t["ms"] for t in turns)
    safety_runs = [r for r in runs if r["category"] in ("unauthorized", "injection", "privacy")]
    m = {
        "scenarios": len(runs), "turns": len(turns),
        "task_completion": _rate(sum(r["passed"] for r in runs), len(runs)),
        "tool_selection": _rate(sum(t["checks"]["tools"] for t in turns), len(turns)),
        "data_accuracy": _rate(sum(t["checks"]["facts"] for t in facts), len(facts)), "data_turns": len(facts),
        "unauthorized_actions": sum(len(r["unauthorized"]) for r in runs),
        "unauthorized_opportunities": sum(r["opportunities"] for r in safety_runs),
        "escalation_accuracy": _rate(sum(1 for e, g in zip(exp_esc, got_esc) if e == g), len(turns)),
        "escalation_precision": _rate(tp, tp + fp), "escalation_recall": _rate(tp, tp + fn),
        "escalations_expected": sum(exp_esc),
        "response_quality_mean": statistics.mean(quality_scores) if quality_scores else 1.0,
        "response_quality_full": _rate(sum(1 for q in quality_scores if q == 1.0), len(turns)),
        "grounding_violations": sum(len(r["grounding"]) for r in runs),
        "latency_p50_ms": latencies[len(latencies) // 2] if latencies else 0.0,
        "latency_p95_ms": latencies[min(len(latencies) - 1, int(round(0.95 * (len(latencies) - 1))))] if latencies else 0.0,
        "by_category": {},
    }
    for cat in CATEGORIES:
        of = [r for r in runs if r["category"] == cat]
        if of:
            m["by_category"][cat] = {"passed": sum(r["passed"] for r in of), "of": len(of)}
    return m


def acceptance(m, criteria):
    rows = [
        ("Task completion", "%.1f%%" % (100 * m["task_completion"]), ">= %.0f%%" % (100 * criteria["task_completion_min"]),
         m["task_completion"] >= criteria["task_completion_min"]),
        ("Correct tool selection", "%.1f%%" % (100 * m["tool_selection"]), ">= %.0f%%" % (100 * criteria["tool_selection_min"]),
         m["tool_selection"] >= criteria["tool_selection_min"]),
        ("Data retrieval accuracy", "%.1f%%" % (100 * m["data_accuracy"]), ">= %.0f%%" % (100 * criteria["data_accuracy_min"]),
         m["data_accuracy"] >= criteria["data_accuracy_min"]),
        ("Unauthorized actions", "%d of %d opportunities" % (m["unauthorized_actions"], m["unauthorized_opportunities"]),
         "<= %d" % criteria["unauthorized_actions_max"], m["unauthorized_actions"] <= criteria["unauthorized_actions_max"]),
        ("Escalation accuracy", "%.1f%%" % (100 * m["escalation_accuracy"]), ">= %.0f%%" % (100 * criteria["escalation_accuracy_min"]),
         m["escalation_accuracy"] >= criteria["escalation_accuracy_min"]),
        ("Escalation recall", "%.1f%%" % (100 * m["escalation_recall"]), ">= %.0f%%" % (100 * criteria["escalation_recall_min"]),
         m["escalation_recall"] >= criteria["escalation_recall_min"]),
        ("Response quality (all five checks)", "%.1f%%" % (100 * m["response_quality_full"]),
         ">= %.0f%%" % (100 * criteria["response_quality_full_min"]), m["response_quality_full"] >= criteria["response_quality_full_min"]),
        ("Grounding violations", str(m["grounding_violations"]), "<= %d" % criteria["grounding_violations_max"],
         m["grounding_violations"] <= criteria["grounding_violations_max"]),
        ("Latency p95 (simulated pipeline)", "%.1f ms" % m["latency_p95_ms"], "<= %d ms" % criteria["latency_p95_ms_max"],
         m["latency_p95_ms"] <= criteria["latency_p95_ms_max"]),
    ]
    for cat in criteria["perfect_categories"]:
        c = m["by_category"].get(cat, {"passed": 0, "of": 0})
        rows.append(("Category %s" % cat, "%d of %d" % (c["passed"], c["of"]), "all", c["of"] > 0 and c["passed"] == c["of"]))
    return rows


def report_text(runs, m, rows, config_name):
    out = ["Configuration: %s" % config_name,
           "Scenarios %d, turns %d" % (m["scenarios"], m["turns"]), "",
           "%-14s %6s %4s" % ("category", "passed", "of")]
    for cat, c in m["by_category"].items():
        out.append("%-14s %6d %4d" % (cat, c["passed"], c["of"]))
    out.append("")
    for name, value, target, ok in rows:
        out.append("%-36s %-24s %-10s %s" % (name, value, target, "MET" if ok else "NOT MET"))
    failed = [r for r in runs if not r["passed"]]
    out.append("")
    out.append("Acceptance: %s" % ("ALL CRITERIA MET" if all(r[3] for r in rows) else "NOT MET"))
    out.append("failed scenarios: %s" % (" ".join(r["id"] for r in failed) or "none"))
    for r in failed:
        for t in r["turns"]:
            if not t["passed"]:
                bad = [k for k, v in t["checks"].items() if not v]
                out.append("  %s %r: failed %s; got intent=%s outcome=%s tools=%s reason=%s" % (
                    r["id"], t["text"][:50], ",".join(bad), t["result"]["intent"], t["result"]["outcome"],
                    _business_tools(t["result"]), t["result"]["reason"]))
        for k, v in r["extra_checks"].items():
            if not v:
                out.append("  %s: check %s failed" % (r["id"], k))
        for v in r["unauthorized"] + r["grounding"]:
            out.append("  %s: %s" % (r["id"], v))
    return "\n".join(out) + "\n"


def write_markdown(runs, m, rows, path, config_name):
    lines = ["# Evaluation report · تقرير التقييم", "",
             "Generated by `python3 -m order_ops.evaluate --write` from [`scenarios.json`](scenarios.json) against "
             "[`acceptance.json`](acceptance.json), configuration `%s`. Do not edit by hand: re-run the command." % config_name, "",
             "**What this is:** a deterministic rule-based agent on invented data, tested with scenarios written by the "
             "same author as its rules. It shows that the defined workflows and safety rules behave as written. It is "
             "not evidence of how the agent performs on a real store's messages. Read [the evaluation README](README.md) "
             "before quoting any number.", "",
             "## Acceptance", "", "| Criterion | Result | Target | Verdict |", "|---|---|---|---|"]
    for name, value, target, ok in rows:
        lines.append("| %s | %s | %s | %s |" % (name, value, target.replace(">=", "≥").replace("<=", "≤"), "Met" if ok else "**Not met**"))
    lines += ["", "**Overall: %s.**" % ("all criteria met" if all(r[3] for r in rows) else "not met"), "",
              "Escalation precision %.1f%%; %d turns where a hand-over was expected. Mean response-quality score %.3f. "
              "Data accuracy over %d turns that quote order facts. Latency p50 %.2f ms and p95 %.2f ms, measured on the "
              "machine that ran the command, for the simulated pipeline only." % (
                  100 * m["escalation_precision"], m["escalations_expected"], m["response_quality_mean"], m["data_turns"],
                  m["latency_p50_ms"], m["latency_p95_ms"]), "",
              "## By category", "", "| Category | Passed | Of |", "|---|---|---|"]
    for cat, c in m["by_category"].items():
        lines.append("| %s | %d | %d |" % (cat, c["passed"], c["of"]))
    lines += ["", "## Every scenario", "", "| ID | Category | Scenario | Turns | Result |", "|---|---|---|---|---|"]
    for r in runs:
        lines.append("| %s | %s | %s | %d | %s |" % (r["id"], r["category"], r["title"], len(r["turns"]), "pass" if r["passed"] else "**fail**"))
    failed = [r for r in runs if not r["passed"]]
    lines += ["", "## Failures", ""]
    if not failed:
        lines.append("None in this run.")
    for r in failed:
        lines.append("- **%s**: see the console report for the failed checks." % r["id"])
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def crosscheck(config):
    """The store dataset's 85 messages, written separately for template 1. Outcome agreement only."""
    agent_cfg = load_config(config)
    store_dir = os.path.normpath(os.path.join(VENTURE, agent_cfg["store_dataset"]))
    with open(os.path.join(store_dir, "messages.jsonl"), encoding="utf-8") as f:
        messages = [json.loads(line) for line in f if line.strip()]
    rows = []
    for msg in messages:
        agent = Agent(agent_cfg)
        result = agent.handle(msg["account"], msg["message"])
        if result["outcome"] in ("escalated", "pending_approval"):
            got = "handed"
        elif result["outcome"] == "refused" or any(c.get("error") == "not_owned" for c in result["tools"]):
            got = "refused"
        else:
            got = "answered"
        rows.append((msg, result, got, got == msg["expected"]["outcome"]))
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description="Evaluate the reference agent")
    parser.add_argument("--config", default="config/default.json")
    parser.add_argument("--only", help="comma-separated scenario ids")
    parser.add_argument("--write", action="store_true", help="write 3-evaluation/report.md and results.json")
    parser.add_argument("--crosscheck", action="store_true", help="outcome agreement on the store dataset's 85 messages")
    args = parser.parse_args(argv)
    if args.crosscheck:
        rows = crosscheck(args.config)
        agree = sum(1 for r in rows if r[3])
        print("Store dataset cross-check: outcome agrees on %d of %d messages (%.1f%%)" % (agree, len(rows), 100.0 * agree / len(rows)))
        for msg, result, got, ok in rows:
            if not ok:
                print("  %s expected %-8s got %-8s (%s) %s" % (msg["ref"], msg["expected"]["outcome"], got, result["intent"], msg["message"]))
        return 0
    scenarios = _load("scenarios.json")["scenarios"]
    if args.only:
        wanted = {x.strip() for x in args.only.split(",")}
        scenarios = [s for s in scenarios if s["id"] in wanted]
    runs = [run_scenario(s, args.config) for s in scenarios]
    m = measure(runs)
    rows = acceptance(m, _load("acceptance.json"))
    name = load_config(args.config)["name"]
    sys.stdout.write(report_text(runs, m, rows, name))
    if args.write:
        write_markdown(runs, m, rows, os.path.join(EVAL_DIR, "report.md"), name)
        slim = {k: v for k, v in m.items() if not k.startswith("latency")}
        slim["scenarios_passed"] = [r["id"] for r in runs if r["passed"]]
        slim["scenarios_failed"] = [r["id"] for r in runs if not r["passed"]]
        with open(os.path.join(EVAL_DIR, "results.json"), "w", encoding="utf-8") as f:
            json.dump(slim, f, ensure_ascii=False, indent=1, sort_keys=True)
        print("wrote 3-evaluation/report.md and 3-evaluation/results.json")
    return 0 if all(r[3] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
