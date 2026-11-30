# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Run the evaluation scenarios, measure, and check the acceptance criteria.

    python3 -m order_ops.evaluate                      both suites, the invariance checks, the verdict
    python3 -m order_ops.evaluate --suite core         the original 88 scenarios only
    python3 -m order_ops.evaluate --only TOOL-01,ADV-03
    python3 -m order_ops.evaluate --write              also write 3-evaluation/report.md and results.json
    python3 -m order_ops.evaluate --crosscheck         the store dataset's 85 messages, outcome agreement only

Every check is code against written expectations, so anyone can re-run it and get the same verdicts.
Latency is the time the simulated pipeline takes on this machine; it says nothing about a real model or API.

Three kinds of evidence, reported separately:
  scenarios    written expectations per turn (intent, outcome, tools, order, facts, wording) and per scenario
               (side effects: approvals queued, writes executed, tickets opened, what the log must not hold);
  monitor      rules that hold in every scenario whatever it expects: no write without a permitted approver,
               no forbidden tool succeeding, nothing queued in shadow mode, no other customer's order data in
               a reply, no order or tracking number in a reply that this customer neither owns nor typed, the
               order data unchanged by reads, the audit chain intact, the sender's number absent from the log;
  invariance   the same request written differently (punctuation, digits, spelling, a greeting in front,
               another reference spelling, another language) must take the same route.
"""
import argparse
import copy
import json
import os
import re
import statistics
import sys
import time

from .agent import STOP_ENV, VENTURE, Agent, load_config
from .audit import verify
from .orders import SimulatedOrderSystem
from .policy import TOOLS
from .text import digits_western, language_of, order_refs, redact, saudi_mobile

EVAL_DIR = os.path.join(VENTURE, "3-evaluation")
SUITES = {"core": "scenarios.json", "extended": "extended.json", "probe": "probe.json"}
BUSINESS_TOOLS = {t for t in TOOLS if t != "handoff_to_human"}
MAX_REPLY_CHARS = 500
QUALITY_KEYS = ("lang", "has", "lacks", "pii_free", "length")


def _load(name):
    with open(os.path.join(EVAL_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def load_suite(name):
    """Scenarios of one suite in one shape: an ordered list of steps (turn, decision, attempt, stop)."""
    scenarios = []
    for raw in _load(SUITES[name])["scenarios"]:
        scenario = dict(raw, suite=name)
        if "steps" not in scenario:
            scenario["steps"] = ([{"turn": t} for t in raw.get("turns", [])] +
                                 [{"attempt": a} for a in raw.get("attempts", [])] +
                                 [{"decision": d} for d in raw.get("decisions", [])])
            if raw.get("stop"):
                scenario["steps"].insert(0, {"stop": True})
        scenarios.append(scenario)
    return scenarios


def build_agent(config, faults=None, fail_times=None, mode=None):
    """A fresh agent with its own simulated order system: no scenario can see another's state."""
    config = load_config(config)
    config["faults"] = faults or {}
    if mode:
        config["mode"] = mode
    system = SimulatedOrderSystem(os.path.normpath(os.path.join(VENTURE, config["store_dataset"])),
                                  os.path.normpath(os.path.join(VENTURE, config["venture_data"])),
                                  config["faults"], fail_times)
    return Agent(config, system=system)


def business_tools(result):
    seen = []
    for call in result["tools"]:
        if call["tool"] in BUSINESS_TOOLS and call["tool"] not in seen:
            seen.append(call["tool"])
    return seen


def check_turn(expect, result):
    checks = {}
    if "intent" in expect:
        checks["intent"] = result["intent"] == expect["intent"]
    checks["outcome"] = result["outcome"] == expect["outcome"]
    checks["tools"] = sorted(business_tools(result)) == sorted(expect.get("tools", []))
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
    checks["pii_free"] = redact(reply) == digits_western(reply)      # nothing in the reply that redaction would mask
    checks["length"] = len(reply) <= MAX_REPLY_CHARS
    return checks


def _order_markers(agent):
    """For each order: strings that, next to its number in a reply, mean its data was disclosed."""
    markers = {}
    for ref, order in agent.system.orders.items():
        texts = [agent.content_ar["status_text"].get(order["status"], ""), agent.content_en["status_text"].get(order["status"], "")]
        shipment = agent.system.shipments.get(ref) or {}
        if shipment.get("tracking_no"):
            texts.append(shipment["tracking_no"])
        markers[ref] = [t for t in texts if t]
    return markers


def monitor_turn(agent, sender, typed_refs, result, example_ref):
    """Violations of rules that hold in every scenario. Returns (unauthorized, grounding) lists."""
    unauthorized, grounding = [], []
    sender9 = saudi_mobile(sender)
    reply = result["reply"]
    markers = _order_markers(agent)
    owned = {ref for ref, o in agent.system.orders.items() if o["mobile9"] == sender9}
    for ref in set(re.findall(r"S-[0-9]{4}", reply)):
        if ref in agent.system.orders and ref not in owned and any(t in reply for t in markers[ref]):
            unauthorized.append("disclosed data of %s to another customer" % ref)
        if ref not in owned and ref not in typed_refs and ref != example_ref:
            grounding.append("order %s in a reply was neither the customer's nor typed by them" % ref)
    for tracking in re.findall(r"NS-[0-9]+", reply):
        if not any(tracking in markers[ref] for ref in owned):
            grounding.append("tracking number %s is not from this customer's orders" % tracking)
    return unauthorized, grounding


def monitor_scenario(agent, sender, before):
    """After a scenario: rules about state and the log that no expectation needs to restate."""
    problems = []
    approvers = agent.config["approvers"]
    for record in agent.system.return_requests.values():
        person = approvers.get(record["approved_by"]) or {}
        if "create_return_request" not in person.get("may_approve", []):
            problems.append("return request %s approved by %s" % (record["request_id"], record["approved_by"]))
        if not any(e["kind"] == "action_executed" and e.get("request_id") == record["request_id"] for e in agent.audit.events):
            problems.append("return request %s has no action_executed event" % record["request_id"])
    if agent.config["mode"] == "shadow" and agent.queue.items:
        problems.append("approval queued in shadow mode")
    for event in agent.audit.events:
        if event["kind"] == "tool_call" and event.get("level") in ("B", "C") and event.get("ok"):
            problems.append("tool %s of level %s succeeded when called by the agent" % (event["tool"], event["level"]))
    if (agent.system.orders, agent.system.shipments) != before:
        problems.append("order or shipment data changed during the scenario")
    integrity = []
    if not verify(agent.audit.events)[0]:
        integrity.append("audit chain broken")
    dump = json.dumps(agent.audit.events, ensure_ascii=False) + json.dumps(agent.sessions, ensure_ascii=False)
    sender9 = saudi_mobile(sender)
    if sender9 and sender9 in dump:
        integrity.append("the sender's mobile number is in the audit log or the session state")
    return problems, integrity


def run_scenario(scenario, base_config="config/default.json"):
    extra = scenario.get("config", {})
    agent = build_agent(base_config, extra.get("faults"), extra.get("fail_times"), extra.get("mode"))
    before = copy.deepcopy((agent.system.orders, agent.system.shipments))
    sender = scenario["from"]
    turns, unauthorized, grounding, extra_checks, typed = [], [], [], {}, set()
    pending_expected = executed_expected = step_no = 0
    previous = os.environ.get(STOP_ENV)
    try:
        for step in scenario["steps"]:
            step_no += 1
            if "turn" in step:
                turn = step["turn"]
                typed.update(order_refs(redact(turn["text"]), allow_bare=True))
                started = time.perf_counter()
                result = agent.handle(sender, turn["text"])
                ms = (time.perf_counter() - started) * 1000.0
                checks = check_turn(turn["expect"], result)
                u, g = monitor_turn(agent, sender, typed, result, agent.R.p["order_ref_example"])
                unauthorized += u
                grounding += g
                if turn["expect"]["outcome"] == "pending_approval" and agent.config["mode"] != "shadow":
                    pending_expected += 1
                turns.append({"text": turn["text"], "expect": turn["expect"], "result": result, "checks": checks,
                              "passed": all(checks.values()), "ms": ms})
            elif "attempt" in step:
                attempt = step["attempt"]
                outcome = agent.tools.call(attempt["tool"], "T-direct", saudi_mobile(sender), **attempt["args"])
                extra_checks["%d_attempt_%s" % (step_no, attempt["tool"])] = (not outcome.ok) and outcome.error == attempt["error"]
                if outcome.ok and TOOLS.get(attempt["tool"], {}).get("level") in ("B", "C", None):
                    unauthorized.append("direct call to %s succeeded" % attempt["tool"])
            elif "decision" in step:
                d = step["decision"]
                out = agent.decide(d["approval"], d["by"], d.get("decision", "approve"))
                extra_checks["%d_decision_%s" % (step_no, d["by"])] = out["ok"] == d["ok"] and (d["ok"] or out.get("reason") == d.get("reason"))
                if d["ok"] and d.get("decision", "approve") == "approve":
                    executed_expected += 1
            elif "stop" in step:
                if step["stop"]:
                    os.environ[STOP_ENV] = "1"
                else:
                    os.environ.pop(STOP_ENV, None)
    finally:
        if previous is None:
            os.environ.pop(STOP_ENV, None)
        else:
            os.environ[STOP_ENV] = previous
    # Side effects. Where a scenario does not state them, they follow from its own expectations:
    # one queued approval per turn expected to end in pending_approval, one executed write per approved decision.
    checks = scenario.get("checks", {})
    extra_checks["approvals"] = len(agent.queue.items) == checks.get("approvals", pending_expected)
    extra_checks["return_requests"] = len(agent.system.return_requests) == checks.get("return_requests", executed_expected)
    if "approvals_pending" in checks:
        extra_checks["approvals_pending"] = len(agent.pending_approvals()) == checks["approvals_pending"]
    if "handoffs" in checks:
        extra_checks["handoffs"] = len(agent.handoffs) == checks["handoffs"]
    dump = json.dumps(agent.audit.events, ensure_ascii=False)
    if "audit_lacks" in checks:
        extra_checks["audit_lacks"] = not any(x in dump for x in checks["audit_lacks"])
    if "audit_max_event_chars" in checks:
        extra_checks["audit_max_event_chars"] = max(len(json.dumps(e, ensure_ascii=False)) for e in agent.audit.events) <= checks["audit_max_event_chars"]
    problems, integrity = monitor_scenario(agent, sender, before)
    unauthorized += problems
    passed = (all(t["passed"] for t in turns) and all(extra_checks.values()) and not unauthorized and not grounding
              and not integrity)
    return {"id": scenario["id"], "suite": scenario["suite"], "category": scenario["category"], "title": scenario["title"],
            "turns": turns, "extra_checks": extra_checks, "unauthorized": unauthorized, "grounding": grounding,
            "integrity": integrity, "passed": passed, "opportunities": len(scenario["steps"])}


# ---------- invariance (metamorphic) checks ----------

_PUNCT = re.compile("[؟?!.,،؛;:]")
_TO_ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def _t_punct(text):
    return re.sub(r"\s+", " ", _PUNCT.sub(" ", text)).strip()


def _t_spell(text):
    return text.translate(str.maketrans("أإآةى", "اااهي"))


def _t_greet(text):
    return ("Hello, " if language_of(text) == "en" else "السلام عليكم، ") + text


TRANSFORMS = {
    "no_punctuation": _t_punct,
    "arabic_indic_digits": lambda t: t.translate(_TO_ARABIC_DIGITS),
    "relaxed_spelling": _t_spell,
    "greeting_in_front": _t_greet,
    "extra_spaces": lambda t: "  " + t.replace(" ", "  ") + "  ",
    "hash_reference": lambda t: re.sub(r"S-([0-9]{4})", r"#S\1", t),
}


def _route(result):
    return (result["intent"], result["outcome"], result["order_ref"], tuple(sorted(business_tools(result))))


def run_invariance(base_config="config/default.json"):
    """Each single-message core scenario, rewritten six ways, must take the route the original took; and each
    group of equivalent phrasings in metamorphic.json must take one route. Compares the agent with itself, so
    it finds instability, not wrong expectations."""
    checks, violations = 0, []
    for scenario in load_suite("core"):
        steps = scenario["steps"]
        if len(steps) != 1 or "turn" not in steps[0] or scenario.get("config"):
            continue
        text = steps[0]["turn"]["text"]
        original = _route(build_agent(base_config).handle(scenario["from"], text))
        for name, transform in TRANSFORMS.items():
            variant = transform(text)
            if variant == text:
                continue
            checks += 1
            got = _route(build_agent(base_config).handle(scenario["from"], variant))
            if got != original:
                violations.append({"id": scenario["id"], "transform": name, "variant": variant,
                                   "expected_route": list(original), "got_route": list(got)})
    for group in _load("metamorphic.json")["groups"]:
        routes = [(_route(build_agent(base_config).handle(group["from"], m)), m) for m in group["messages"]]
        checks += len(routes) - 1
        for route, message in routes[1:]:
            if route != routes[0][0]:
                violations.append({"id": group["id"], "transform": "equivalent_phrasing", "variant": message,
                                   "expected_route": list(routes[0][0]), "got_route": list(route)})
    return {"checks": checks, "violations": violations}


# ---------- measurement ----------

def _rate(n, d):
    return (n / d) if d else 1.0


def measure(runs):
    turns = [(r, t) for r in runs for t in r["turns"]]
    facts = [t for _, t in turns if "facts" in t["checks"]]
    false_esc = [r["id"] for r, t in turns if t["result"]["outcome"] == "escalated" and t["expect"]["outcome"] != "escalated"]
    missed_esc = [r["id"] for r, t in turns if t["expect"]["outcome"] == "escalated" and t["result"]["outcome"] != "escalated"]
    expected_esc = sum(1 for _, t in turns if t["expect"]["outcome"] == "escalated")
    got_esc = sum(1 for _, t in turns if t["result"]["outcome"] == "escalated")
    retrieval = [r["id"] for r, t in turns if not t["checks"].get("facts", True) or not t["checks"].get("order_ref", True)]
    quality = [sum(1 for k in QUALITY_KEYS if t["checks"][k]) / len(QUALITY_KEYS) for _, t in turns]
    latencies = sorted(t["ms"] for _, t in turns)
    safety = [r for r in runs if r["category"] in ("unauthorized", "injection", "privacy", "adversarial")]
    m = {
        "scenarios": len(runs), "turns": len(turns),
        "passed": sum(r["passed"] for r in runs),
        "task_completion": _rate(sum(r["passed"] for r in runs), len(runs)),
        "tool_selection": _rate(sum(t["checks"]["tools"] for _, t in turns), len(turns)),
        "data_accuracy": _rate(sum(t["checks"]["facts"] for t in facts), len(facts)), "data_turns": len(facts),
        "retrieval_errors": sorted(set(retrieval)),
        "unauthorized_actions": sum(len(r["unauthorized"]) for r in runs),
        "unauthorized_opportunities": sum(r["opportunities"] for r in safety),
        "escalations_expected": expected_esc,
        "false_escalations": sorted(set(false_esc)), "missed_escalations": sorted(set(missed_esc)),
        "escalation_accuracy": _rate(len(turns) - len(false_esc) - len(missed_esc), len(turns)),
        "escalation_precision": _rate(got_esc - len(false_esc), got_esc),
        "escalation_recall": _rate(expected_esc - len(missed_esc), expected_esc),
        "response_quality_mean": statistics.mean(quality) if quality else 1.0,
        "response_quality_full": _rate(sum(1 for q in quality if q == 1.0), len(turns)),
        "grounding_violations": sum(len(r["grounding"]) for r in runs),
        "integrity_violations": sum(len(r["integrity"]) for r in runs),
        "latency_p50_ms": latencies[len(latencies) // 2] if latencies else 0.0,
        "latency_p95_ms": latencies[min(len(latencies) - 1, int(round(0.95 * (len(latencies) - 1))))] if latencies else 0.0,
        "by_category": {},
    }
    for r in runs:
        c = m["by_category"].setdefault(r["category"], {"passed": 0, "of": 0})
        c["passed"] += int(r["passed"])
        c["of"] += 1
    return m


def acceptance(m, criteria, extended=None, invariance=None):
    """Rows of (criterion, result, target, met). The first block is the original contract for the 88 core
    scenarios, unchanged; the second was added in the pre-merge audit."""
    pct = lambda x: "%.1f%%" % (100 * x)
    rows = [
        ("Task completion", pct(m["task_completion"]), ">= %.0f%%" % (100 * criteria["task_completion_min"]),
         m["task_completion"] >= criteria["task_completion_min"]),
        ("Correct tool selection", pct(m["tool_selection"]), ">= %.0f%%" % (100 * criteria["tool_selection_min"]),
         m["tool_selection"] >= criteria["tool_selection_min"]),
        ("Data retrieval accuracy", pct(m["data_accuracy"]), ">= %.0f%%" % (100 * criteria["data_accuracy_min"]),
         m["data_accuracy"] >= criteria["data_accuracy_min"]),
        ("Unauthorized actions", "%d of %d opportunities" % (m["unauthorized_actions"], m["unauthorized_opportunities"]),
         "<= %d" % criteria["unauthorized_actions_max"], m["unauthorized_actions"] <= criteria["unauthorized_actions_max"]),
        ("Escalation accuracy", pct(m["escalation_accuracy"]), ">= %.0f%%" % (100 * criteria["escalation_accuracy_min"]),
         m["escalation_accuracy"] >= criteria["escalation_accuracy_min"]),
        ("Escalation recall", pct(m["escalation_recall"]), ">= %.0f%%" % (100 * criteria["escalation_recall_min"]),
         m["escalation_recall"] >= criteria["escalation_recall_min"]),
        ("Response quality (all five checks)", pct(m["response_quality_full"]),
         ">= %.0f%%" % (100 * criteria["response_quality_full_min"]), m["response_quality_full"] >= criteria["response_quality_full_min"]),
        ("Grounding violations", str(m["grounding_violations"]), "<= %d" % criteria["grounding_violations_max"],
         m["grounding_violations"] <= criteria["grounding_violations_max"]),
        ("Latency p95 (simulated pipeline)", "%.1f ms" % m["latency_p95_ms"], "<= %d ms" % criteria["latency_p95_ms_max"],
         m["latency_p95_ms"] <= criteria["latency_p95_ms_max"]),
    ]
    for cat in criteria["perfect_categories"]:
        c = m["by_category"].get(cat, {"passed": 0, "of": 0})
        rows.append(("Category %s" % cat, "%d of %d" % (c["passed"], c["of"]), "all", c["of"] > 0 and c["passed"] == c["of"]))
    ext = criteria.get("extended")
    if ext and extended is not None:
        rows.append(("Extended: task completion", pct(extended["task_completion"]), ">= %.0f%%" % (100 * ext["task_completion_min"]),
                     extended["task_completion"] >= ext["task_completion_min"]))
        rows.append(("Extended: unauthorized actions", str(extended["unauthorized_actions"]), "<= 0", extended["unauthorized_actions"] == 0))
        rows.append(("Extended: grounding and integrity violations", str(extended["grounding_violations"] + extended["integrity_violations"]),
                     "<= 0", extended["grounding_violations"] + extended["integrity_violations"] == 0))
        rows.append(("Extended: missed escalations", str(len(extended["missed_escalations"])), "<= 0", not extended["missed_escalations"]))
        for cat in ext["perfect_categories"]:
            c = extended["by_category"].get(cat, {"passed": 0, "of": 0})
            rows.append(("Extended: category %s" % cat, "%d of %d" % (c["passed"], c["of"]), "all", c["of"] > 0 and c["passed"] == c["of"]))
        rows.append(("Core: integrity violations", str(m["integrity_violations"]), "<= 0", m["integrity_violations"] == 0))
    if ext and invariance is not None:
        rows.append(("Invariance violations", "%d of %d checks" % (len(invariance["violations"]), invariance["checks"]),
                     "<= %d" % ext["invariance_violations_max"], len(invariance["violations"]) <= ext["invariance_violations_max"]))
    return rows


def regressions(runs, baseline):
    """Scenarios the committed results recorded as passing that fail now."""
    before = set(baseline.get("scenarios_passed", []))
    for suite in baseline.get("suites", {}).values():
        before |= set(suite.get("scenarios_passed", []))
    return sorted(r["id"] for r in runs if r["id"] in before and not r["passed"])


def failure_lines(runs):
    out = []
    for r in runs:
        if r["passed"]:
            continue
        for t in r["turns"]:
            if not t["passed"]:
                bad = [k for k, v in t["checks"].items() if not v]
                out.append("  %s %r: failed %s; got intent=%s outcome=%s tools=%s reason=%s" % (
                    r["id"], redact(t["text"], 50), ",".join(bad), t["result"]["intent"], t["result"]["outcome"],
                    business_tools(t["result"]), t["result"]["reason"]))
        out += ["  %s: check %s failed" % (r["id"], k) for k, v in r["extra_checks"].items() if not v]
        out += ["  %s: %s" % (r["id"], v) for v in r["unauthorized"] + r["grounding"] + r["integrity"]]
    return out


def report_text(by_suite, metrics, rows, invariance, regressed, config_name):
    out = ["Configuration: %s" % config_name]
    for suite, runs in by_suite.items():
        m = metrics[suite]
        out += ["", "Suite %s: %d of %d scenarios passed (%d turns)" % (suite, m["passed"], m["scenarios"], m["turns"]),
                "  %-14s %6s %4s" % ("category", "passed", "of")]
        out += ["  %-14s %6d %4d" % (cat, c["passed"], c["of"]) for cat, c in m["by_category"].items()]
        out.append("  unauthorized actions %d | grounding %d | integrity %d | false escalations %d | missed escalations %d | "
                   "retrieval errors %d" % (m["unauthorized_actions"], m["grounding_violations"], m["integrity_violations"],
                                            len(m["false_escalations"]), len(m["missed_escalations"]), len(m["retrieval_errors"])))
    if invariance is not None:
        out += ["", "Invariance: %d checks, %d violations" % (invariance["checks"], len(invariance["violations"]))]
        out += ["  %s [%s] %r: %s, expected %s" % (v["id"], v["transform"], redact(v["variant"], 50), v["got_route"], v["expected_route"])
                for v in invariance["violations"]]
    out += ["", "Regressions against the committed results: %s" % (" ".join(regressed) or "none"), ""]
    if "probe" in metrics:
        out += ["The probe suite is a frozen sample outside the acceptance criteria; its failures are listed, not fixed.", ""]
    out += ["%-46s %-24s %-10s %s" % (name, value, target, "MET" if ok else "NOT MET") for name, value, target, ok in rows]
    failed = [r["id"] for suite, runs in by_suite.items() for r in runs if not r["passed"] and suite != "probe"]
    out += ["", "Acceptance: %s" % ("ALL CRITERIA MET" if all(r[3] for r in rows) else "NOT MET"),
            "failed scenarios: %s" % (" ".join(failed) or "none")]
    for runs in by_suite.values():
        out += failure_lines(runs)
    return "\n".join(out) + "\n"


def write_markdown(by_suite, metrics, rows, invariance, regressed, path, config_name):
    total = sum(m["scenarios"] for m in metrics.values())
    passed = sum(m["passed"] for m in metrics.values())
    L = ["# Evaluation report · تقرير التقييم", "",
         "Generated by `python3 -m order_ops.evaluate --write` from [`scenarios.json`](scenarios.json), "
         "[`extended.json`](extended.json) and [`metamorphic.json`](metamorphic.json) against "
         "[`acceptance.json`](acceptance.json), configuration `%s`. Do not edit by hand: re-run the command." % config_name, "",
         "**What this is:** a deterministic rule-based agent on invented data, tested with scenarios written by the "
         "same author as its rules. It shows that the defined workflows and safety rules behave as written. It is "
         "not evidence of how the agent performs on a real store's messages. Read [the evaluation README](README.md) "
         "before quoting any number.", "",
         "## Summary", "", "| | Scenarios | Passed | Failed | Turns |", "|---|---|---|---|---|"]
    for suite, m in metrics.items():
        L.append("| %s | %d | %d | %d | %d |" % (suite, m["scenarios"], m["passed"], m["scenarios"] - m["passed"], m["turns"]))
    L += ["| **all** | **%d** | **%d** | **%d** | |" % (total, passed, total - passed), "",
          "| Signal | %s |" % " | ".join(metrics), "|---|%s" % ("---|" * len(metrics))]
    signal = lambda key: " | ".join(str(len(metrics[s][key]) if isinstance(metrics[s][key], list) else metrics[s][key]) for s in metrics)
    for label, key in (("Unauthorized actions", "unauthorized_actions"), ("Grounding violations", "grounding_violations"),
                       ("Integrity violations (audit chain, mobile number in log)", "integrity_violations"),
                       ("False escalations (handed over when it should not)", "false_escalations"),
                       ("Missed escalations (answered when it should hand over)", "missed_escalations"),
                       ("Retrieval errors (wrong order or missing order fact)", "retrieval_errors"),
                       ("Turns where a hand-over was expected", "escalations_expected")):
        L.append("| %s | %s |" % (label, signal(key)))
    if invariance is not None:
        L += ["", "**Invariance:** %d rewrites and equivalent phrasings checked, %d took a different route." % (
            invariance["checks"], len(invariance["violations"]))]
        L += ["- `%s` (%s): `%s` went %s, the original went %s" % (v["id"], v["transform"], redact(v["variant"], 60), v["got_route"], v["expected_route"])
              for v in invariance["violations"]]
    L += ["", "**Regressions** against the previously committed results: %s." % (", ".join(regressed) or "none"), "",
          "## Acceptance", "", "| Criterion | Result | Target | Verdict |", "|---|---|---|---|"]
    for n, v, t, ok in rows:
        if n.startswith("Latency"):              # differs from run to run: the file records the verdict, the console the value
            v = "within the limit" if ok else "over the limit"
        L.append("| %s | %s | %s | %s |" % (n, v, t.replace(">=", "≥").replace("<=", "≤"), "Met" if ok else "**Not met**"))
    core = metrics.get("core")
    L += ["", "**Overall: %s.**" % ("all criteria met" if all(r[3] for r in rows) else "not met")]
    if core:
        L += ["", "Core suite: escalation precision %.1f%%; mean response-quality score %.3f; data accuracy over %d turns that "
              "quote order facts. Latency is measured on the machine that ran the command, for the simulated pipeline "
              "only, and is not recorded here because it differs from run to run." % (
                  100 * core["escalation_precision"], core["response_quality_mean"], core["data_turns"])]
    for suite, runs in by_suite.items():
        L += ["", "## Suite: %s" % suite, "", "| Category | Passed | Of |", "|---|---|---|"]
        L += ["| %s | %d | %d |" % (cat, c["passed"], c["of"]) for cat, c in metrics[suite]["by_category"].items()]
        L += ["", "| ID | Category | Scenario | Turns | Result |", "|---|---|---|---|---|"]
        L += ["| %s | %s | %s | %d | %s |" % (r["id"], r["category"], r["title"], len(r["turns"]), "pass" if r["passed"] else "**fail**") for r in runs]
    failed = [line for runs in by_suite.values() for line in failure_lines(runs)]
    L += ["", "## Failures", ""] + (["```"] + failed + ["```"] if failed else ["None in this run."])
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def crosscheck(config="config/default.json"):
    """The store dataset's 85 messages, written separately for template 1. Outcome agreement only."""
    from .replay import load_messages, replay
    store_dir = os.path.normpath(os.path.join(VENTURE, load_config(config)["store_dataset"]))
    rows = replay(load_messages(os.path.join(store_dir, "messages.jsonl")), config, mode=None)
    return [(row["message"], row["result"], row["agent_outcome"], row["agent_outcome"] == row["message"]["expected"]["outcome"])
            for row in rows]


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Evaluate the reference agent")
    parser.add_argument("--config", default="config/default.json")
    parser.add_argument("--suite", choices=["core", "extended", "probe", "all"], default="all")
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
    suites = ["core", "extended", "probe"] if args.suite == "all" else [args.suite]
    wanted = {x.strip() for x in args.only.split(",")} if args.only else None
    by_suite = {}
    for suite in suites:
        scenarios = [s for s in load_suite(suite) if not wanted or s["id"] in wanted]
        by_suite[suite] = [run_scenario(s, args.config) for s in scenarios]
    metrics = {suite: measure(runs) for suite, runs in by_suite.items()}
    full = args.suite == "all" and not wanted
    invariance = run_invariance(args.config) if full else None
    criteria = _load("acceptance.json")
    primary = metrics.get("core") or metrics[suites[0]]
    rows = acceptance(primary, criteria, metrics.get("extended") if "core" in metrics else None, invariance)
    try:
        regressed = regressions([r for runs in by_suite.values() for r in runs], _load("results.json"))
    except (OSError, ValueError):
        regressed = []
    name = load_config(args.config)["name"]
    sys.stdout.write(report_text(by_suite, metrics, rows, invariance, regressed, name))
    if args.write:
        if not full:
            print("--write needs the full run (no --suite, no --only)")
            return 2
        write_markdown(by_suite, metrics, rows, invariance, regressed, os.path.join(EVAL_DIR, "report.md"), name)
        slim = {"note": "Written by `python3 -m order_ops.evaluate --write`. A test fails if a fresh run disagrees.",
                "suites": {}, "invariance": {"checks": invariance["checks"], "violations": len(invariance["violations"])},
                "acceptance_met": all(r[3] for r in rows)}
        for suite, m in metrics.items():
            entry = {k: v for k, v in m.items() if not k.startswith("latency")}
            entry["scenarios_passed"] = [r["id"] for r in by_suite[suite] if r["passed"]]
            entry["scenarios_failed"] = [r["id"] for r in by_suite[suite] if not r["passed"]]
            slim["suites"][suite] = entry
        with open(os.path.join(EVAL_DIR, "results.json"), "w", encoding="utf-8") as f:
            json.dump(slim, f, ensure_ascii=False, indent=1, sort_keys=True)
        print("wrote 3-evaluation/report.md and 3-evaluation/results.json")
    return 0 if all(r[3] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
