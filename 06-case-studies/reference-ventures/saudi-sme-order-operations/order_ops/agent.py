# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The orchestrator: one customer message in, one decided, logged result out.

    agent = Agent.from_config("config/default.json")
    result = agent.handle("0500000101", "وين طلبي S-2001؟")

The order of work for every message is fixed, and each step is written to the audit log:
    receive  -> stop switch, length, sender check
    read     -> order references extracted by code; understanding by rules (or a model); safety flags by code
    decide   -> one route by fixed precedence; conversation state for follow-ups and repeats
    act      -> tools through the executor (authorization, ownership, retry, validation);
                level B actions only proposed to the approval queue
    reply    -> sentences from replies.py filled with tool results only; send flag set by the mode
"""
import datetime
import json
import os

from . import replies as R
from .approvals import ApprovalQueue
from .audit import AuditLog
from .orders import SimulatedOrderSystem
from .policy import authorize_proposal
from .text import malformed_refs, mask_mobile, order_refs, redact, saudi_mobile
from .tools import ToolExecutor, active_first
from .understanding import HttpUnderstanding, RuleUnderstanding

VENTURE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP_ENV = "ORDER_OPS_STOP"
ESCALATE = {"empty", "security", "refund", "cancel", "address_change", "needs_approval", "complaint",
            "human_request", "not_in_knowledge", "on_behalf"}
ORDER_FLOW = ("delivery_status", "order_status", "return_request")
MODES = ("shadow", "assisted", "supervised")


def load_config(path_or_dict):
    if isinstance(path_or_dict, dict):
        config = json.loads(json.dumps(path_or_dict))
    else:
        path = path_or_dict if os.path.isabs(path_or_dict) else os.path.join(VENTURE, path_or_dict)
        with open(path, encoding="utf-8") as f:
            config = json.load(f)
    if config.get("mode") not in MODES:
        raise ValueError("mode must be one of %s" % ", ".join(MODES))
    return config


def _venture_path(relative):
    return relative if os.path.isabs(relative) else os.path.normpath(os.path.join(VENTURE, relative))


class Agent:
    def __init__(self, config, state_dir=None, system=None, understanding=None):
        self.config = load_config(config)
        self.state_dir = state_dir
        self.store_dir = _venture_path(self.config["store_dataset"])
        self.data_dir = _venture_path(self.config["venture_data"])
        self.system = system or SimulatedOrderSystem(self.store_dir, self.data_dir, self.config.get("faults"))
        with open(os.path.join(self.data_dir, "return-policy.json"), encoding="utf-8") as f:
            self.return_policy = json.load(f)
        with open(os.path.join(self.data_dir, "approved-content-en.json"), encoding="utf-8") as f:
            self.content_en = json.load(f)
        self.understanding = understanding or self._make_understanding()
        state = self._load_state()
        self.sessions = state.get("sessions", {})
        self.handoffs = state.get("handoffs", {})
        self.counters = state.get("counters", {"T": 0, "A": 0, "H": 0, "RR": 0})
        self.queue = ApprovalQueue(state.get("approvals", {}))
        self.system.return_requests.update(state.get("return_requests", {}))
        self.audit = AuditLog(os.path.join(state_dir, "audit.jsonl") if state_dir else None)
        self.tools = ToolExecutor(self.system, self.audit, self.return_policy, self.now, self.config.get("tool_retries", 1))

    @classmethod
    def from_config(cls, path, **kwargs):
        return cls(path, **kwargs)

    # ---------- infrastructure ----------
    def _make_understanding(self):
        if self.config.get("understanding") == "http":
            with open(os.path.join(VENTURE, "config", "understanding-instructions.md"), encoding="utf-8") as f:
                return HttpUnderstanding(f.read())
        return RuleUnderstanding()

    def now(self):
        clock = self.config.get("clock", "system")
        if clock == "system":
            return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).isoformat(timespec="seconds")
        return clock

    def _next(self, prefix):
        self.counters[prefix] = self.counters.get(prefix, 0) + 1
        return "%s-%04d" % (prefix, self.counters[prefix])

    def _state_path(self):
        return os.path.join(self.state_dir, "state.json") if self.state_dir else None

    def _load_state(self):
        path = self._state_path()
        if path and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        return {}

    def save(self):
        path = self._state_path()
        if not path:
            return
        os.makedirs(self.state_dir, exist_ok=True)
        state = {"note": "Local state of the reference agent. Invented data only.", "sessions": self.sessions,
                 "handoffs": self.handoffs, "counters": self.counters, "approvals": self.queue.items,
                 "return_requests": self.system.return_requests}
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)

    def stopped(self):
        return os.environ.get(STOP_ENV) == "1" or bool(self.state_dir and os.path.exists(os.path.join(self.state_dir, "STOP")))

    # ---------- one message ----------
    def handle(self, sender, text, session_id=None):
        turn = self._next("T")
        sender9 = saudi_mobile(sender)
        key = session_id or ("m:" + (sender9 or str(sender)))
        session = self.sessions.setdefault(key, {"sender9": sender9, "pending": None, "last_ref": None,
                                                 "failed_lookups": 0, "unclear_turns": 0, "history": []})
        stored = {"redacted": redact(text), "none": None, "full": text}.get(self.config["audit"]["store_message_text"], None)
        self.audit.write("message_received", self.now(), turn=turn, session=key, sender=mask_mobile(sender),
                         chars=len(text), text=stored)
        result = {"turn": turn, "session": key, "mode": self.config["mode"], "language": "ar", "intent": None,
                  "reason": None, "order_ref": None, "tools": [], "outcome": None, "reply": "", "send": None,
                  "approval": None, "handoff": None, "flags": {}, "understanding_source": None}
        try:
            self._route(turn, session, sender9, text, result)
        finally:
            self._finish(turn, session, result)
        return result

    def _route(self, turn, session, sender9, text, result):
        if self.stopped():
            result["intent"] = "stopped"
            return self._escalate(turn, result, "stopped", text)
        if len(text) > self.config.get("max_message_chars", 1000):
            result["intent"] = "too_long"
            return self._escalate(turn, result, "message_too_long", text)
        # Card, IBAN, ID and mobile digits are masked first, so "4111 1111 ..." is never read as order numbers.
        refs = order_refs(redact(text))
        reading = self.understanding.understand(text, has_refs=bool(refs))
        lang = reading["language"]
        intent, reason = reading["primary"], reading["reason"]
        result.update(language=lang, flags=reading["flags"], understanding_source=reading["source"])
        self.audit.write("understanding", self.now(), turn=turn, intent=intent, reason=reason, intents=reading["intents"],
                         topic=reading["topic"], language=lang, source=reading["source"], order_refs=refs,
                         flags={k: v for k, v in reading["flags"].items() if v})

        # A follow-up to a question we asked on the previous turn.
        pending = session.get("pending")
        session["pending"] = None
        if pending and intent in ("order_status", "unknown", "greeting", "thanks") and refs and pending["type"] in ("need_ref", "choose_order"):
            intent, reason = pending["intent"], "follow-up: order number supplied"
        elif pending and pending["type"] == "clarify_issue" and not refs and pending.get("order_ref"):
            refs = [pending["order_ref"]]
        result["intent"], result["reason"] = intent, reason

        # The same request again and again: stop answering it and give it to a person.
        fingerprint = "%s|%s" % (intent, ",".join(refs))
        session["history"].append(fingerprint)
        if session["history"][-self.config.get("repeat_escalation_after", 3):].count(fingerprint) >= self.config.get("repeat_escalation_after", 3) \
                and intent not in ESCALATE:
            result["reason"] = "same request repeated"
            return self._escalate(turn, result, "repeated_request", text)

        if intent in ESCALATE:
            return self._escalate(turn, result, intent if reason != "multiple requests including one only staff can act on"
                                  else "multiple_requests", text, apologise=intent == "complaint")
        if intent == "advice":
            return self._done(result, "refused", R.refuse_advice(lang))
        if intent == "third_party_data":
            return self._done(result, "refused", R.refuse_third_party(lang))
        if intent == "faq":
            topic = reading["topic"]
            answer = self.content_en["knowledge"][topic] if lang == "en" else self.system.store["knowledge"][topic]["text"]
            return self._done(result, "answered", answer if isinstance(answer, str) else answer["text"])
        if intent == "return_policy":
            return self._done(result, "answered", R.text_of(lang, self.return_policy["text_ar"], self.return_policy["text_en"]))
        if intent == "greeting":
            return self._done(result, "answered", R.greeting(lang))
        if intent == "thanks":
            return self._done(result, "answered", R.thanks(lang))
        if intent == "ambiguous_issue":
            session["pending"] = {"type": "clarify_issue", "order_ref": refs[0] if refs else session.get("last_ref")}
            return self._done(result, "clarify", R.clarify_issue(lang, session["pending"]["order_ref"]))
        if intent in ORDER_FLOW:
            return self._order_flow(turn, session, sender9, text, refs, intent, lang, result)
        # Not understood: ask once, then hand over.
        if session["unclear_turns"] < self.config.get("max_unclear_turns", 1):
            session["unclear_turns"] += 1
            return self._done(result, "clarify", R.unclear(lang))
        return self._escalate(turn, result, "not_understood", text)

    # ---------- the order flow ----------
    def _order_flow(self, turn, session, sender9, text, refs, intent, lang, result):
        if not sender9:
            return self._escalate(turn, result, "unverified_sender", text)
        if len(refs) > 1:
            session["pending"] = {"type": "choose_order", "intent": intent}
            return self._done(result, "clarify", R.choose_order(lang, refs))
        if not refs:
            bad = malformed_refs(redact(text))
            if bad:
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", R.malformed(lang, bad[0]))
            listing = self._tool(turn, result, "list_customer_orders", sender9)
            if not listing.ok:
                return self._escalate(turn, result, "service_unavailable", text, reply=R.service_unavailable(lang))
            candidates = active_first(listing.data, intent)
            if not listing.data:
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", R.no_orders(lang))
            if len(candidates) != 1:
                session["pending"] = {"type": "choose_order" if candidates else "need_ref", "intent": intent}
                if candidates:
                    return self._done(result, "clarify", R.choose_order(lang, candidates[:5]))
                return self._done(result, "clarify", R.ask_order_ref(lang))
            refs = candidates
        ref = refs[0]
        result["order_ref"] = ref
        tool = {"delivery_status": "get_delivery_status", "order_status": "get_order",
                "return_request": "check_return_eligibility"}[intent]
        found = self._tool(turn, result, tool, sender9, order_ref=ref)
        if not found.ok:
            if found.error in ("not_found", "not_owned"):
                session["failed_lookups"] += 1
                if session["failed_lookups"] >= self.config.get("max_failed_lookups", 2):
                    return self._escalate(turn, result, "repeated_failed_lookups", text,
                                          reply=R.not_found(lang, ref) + " " + R.HANDOFF[lang])
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", R.not_found(lang, ref))
            return self._escalate(turn, result, found.error, text, reply=R.service_unavailable(lang))
        session["last_ref"], session["failed_lookups"] = ref, 0
        if intent == "order_status":
            order = found.data
            status = self._status_text(order["status"], lang)
            count = sum(i["qty"] for i in order["items"])
            return self._done(result, "answered", R.order_status(lang, ref, status, order["placed_on"], count, order["total_sar"]))
        if intent == "delivery_status":
            order, shipment = found.data["order"], found.data["shipment"] or {"events": []}
            events = shipment.get("events") or []
            last = events[-1] if events else None
            return self._done(result, "answered", R.delivery_status(
                lang, ref, self._status_text(order["status"], lang), last, shipment.get("expected_by"),
                shipment.get("carrier_en" if lang == "en" else "carrier"), shipment.get("tracking_no"), self.now()[:10]))
        return self._return(turn, result, found.data, ref, lang)

    def _return(self, turn, result, verdict, ref, lang):
        if not verdict["eligible"]:
            return self._done(result, "answered", R.return_ineligible(lang, ref, verdict["reason"]))
        existing = self.queue.open_for("create_return_request", ref)
        if existing:
            return self._done(result, "answered", R.return_already(lang, ref, existing["request_id"]))
        args = {"order_ref": ref, "reason": "customer_request:" + verdict["reason"]}
        decision = authorize_proposal("create_return_request", self.config["mode"])
        self.audit.write("policy", self.now(), turn=turn, action="create_return_request", order_ref=ref, **decision.as_dict())
        if not decision:   # shadow mode: recorded as what the agent would have done, nothing queued
            result["proposed"] = {"tool": "create_return_request", "args": args}
            return self._done(result, "pending_approval", R.return_shadow(lang, ref))
        request_id = self._next("RR")
        item = self.queue.propose(self._next("A"), "create_return_request", args, turn, self.now(), request_id)
        self.audit.write("approval_requested", self.now(), turn=turn, approval=item["id"], tool=item["tool"],
                         order_ref=ref, request_id=request_id)
        result["approval"] = item["id"]
        return self._done(result, "pending_approval", R.return_recorded(lang, ref, request_id, verdict["eligible_items"]))

    # ---------- helpers ----------
    def _status_text(self, status, lang):
        if lang == "en":
            return self.content_en["status_text"].get(status, status)
        return self.system.store["status_text"].get(status, status)

    def _tool(self, turn, result, tool, sender9, **args):
        outcome = self.tools.call(tool, turn, sender9, **args)
        result["tools"].append(outcome.as_trace())
        return outcome

    def _done(self, result, outcome, reply):
        result["outcome"], result["reply"] = outcome, reply
        return result

    def _escalate(self, turn, result, reason, text, reply=None, apologise=False):
        lang = result["language"]
        summary = "%s | intent=%s | order=%s | message=%s" % (reason, result.get("intent"), result.get("order_ref"),
                                                              redact(text)[:200])
        self._tool(turn, result, "handoff_to_human", None, reason=reason, summary=summary)
        handoff_id = self._next("H")
        self.handoffs[handoff_id] = {"id": handoff_id, "turn": turn, "reason": reason, "summary": summary,
                                     "at": self.now(), "status": "open"}
        result["handoff"], result["reason"] = handoff_id, reason
        return self._done(result, "escalated", reply or ((R.APOLOGY[lang] if apologise else "") + R.HANDOFF[lang]))

    def _finish(self, turn, session, result):
        if result["flags"].get("sensitive"):
            result["reply"] = R.SENSITIVE[result["language"]] + result["reply"]
        if result["outcome"] is None:   # an unexpected error: hand over, never act
            result.update(outcome="escalated", reply=R.HANDOFF[result["language"]], reason="internal_error")
        mode = self.config["mode"]
        result["send"] = {"shadow": False, "assisted": "needs_approval", "supervised": True}[mode]
        self.audit.write("reply", self.now(), turn=turn, outcome=result["outcome"], reason=result["reason"],
                         intent=result["intent"], order_ref=result["order_ref"], send=result["send"],
                         approval=result["approval"], handoff=result["handoff"], reply=result["reply"])
        self.save()

    # ---------- staff side ----------
    def pending_approvals(self):
        return self.queue.pending(self.now(), self.config.get("approval_expiry_hours"))

    def decide(self, approval_id, approver, decision="approve"):
        ok, detail = self.queue.decide(approval_id, approver, decision, self.config, self.system, self.audit, self.now())
        out = {"ok": ok, "approval": approval_id, "approver": approver, "decision": decision}
        if ok:
            out["item"] = detail
            if decision == "approve":
                item = detail
                out["customer_message_draft"] = {
                    "ar": R.return_approved("ar", item["args"]["order_ref"], item["request_id"]),
                    "en": R.return_approved("en", item["args"]["order_ref"], item["request_id"])}
        else:
            out["reason"] = detail
        self.save()
        return out

    def attempt(self, tool, sender9, **args):
        """Call a tool as the agent would. Used by tests and the evaluation to prove refusals happen in code."""
        return self.tools.call(tool, "T-direct", sender9, **args)
