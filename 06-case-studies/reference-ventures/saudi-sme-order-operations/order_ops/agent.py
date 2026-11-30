# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The orchestrator: one customer message in, one decided, logged result out.

    with Agent("config/default.json", state_dir="var") as agent:
        result = agent.handle("0500000101", "وين طلبي S-2001؟")

The order of work for every message is fixed, and each step is written to the audit log:
    receive  -> stop switch, length, sender check
    read     -> identifiers masked, then order references extracted by code; understanding by rules (or a
                model); safety flags by code
    decide   -> one route by fixed precedence; conversation state for follow-ups, repeats and failed lookups
    act      -> tools through the executor (authorization, contract, ownership, retry, validation);
                level B actions only proposed to the approval queue
    reply    -> sentences from replies.py filled with tool results only; send flag set by the mode

An unexpected error anywhere in that path never produces an action or a guessed answer: the message is
handed to staff and the error is logged.
"""
import datetime
import hashlib
import hmac
import json
import os
import re
import secrets

from .approvals import ApprovalQueue
from .audit import AuditLog
from .orders import SimulatedOrderSystem
from .policy import authorize_proposal
from .replies import Replies
from .statelock import StateLock
from .text import malformed_refs, mask_mobile, order_refs, redact, saudi_mobile
from .tools import ToolExecutor, active_first
from .understanding import HttpUnderstanding, RuleUnderstanding

VENTURE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP_ENV = "ORDER_OPS_STOP"
ESCALATE = {"empty", "security", "refund", "cancel", "address_change", "exchange", "needs_approval", "complaint",
            "human_request", "not_in_knowledge", "on_behalf"}
ORDER_FLOW = ("delivery_status", "order_status", "return_request")
READ_ONLY_FLOW = ("delivery_status", "order_status")
MODES = ("shadow", "assisted", "supervised")
BARE_REF_REASON = "an order reference with no other request"
_LETTER_WORDS = re.compile("[A-Za-z\u0621-\u064a]{2,}")
MIXED_REASON = "multiple requests including one only staff can act on"


def load_config(path_or_dict):
    if isinstance(path_or_dict, dict):
        config = json.loads(json.dumps(path_or_dict))
    else:
        path = path_or_dict if os.path.isabs(path_or_dict) else os.path.join(VENTURE, path_or_dict)
        with open(path, encoding="utf-8") as f:
            config = json.load(f)
    if config.get("mode") not in MODES:
        raise ValueError("mode must be one of %s" % ", ".join(MODES))
    if config.get("audit", {}).get("store_message_text", "redacted") not in ("redacted", "none"):
        raise ValueError("audit.store_message_text must be 'redacted' or 'none'")
    return config


def _venture_path(relative):
    return relative if os.path.isabs(relative) else os.path.normpath(os.path.join(VENTURE, relative))


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class Agent:
    def __init__(self, config, state_dir=None, system=None, understanding=None, lock_wait=15.0):
        self.config = load_config(config)
        self.state_dir = state_dir
        self._lock = StateLock(state_dir, lock_wait).acquire() if state_dir else None
        try:
            self.store_dir = _venture_path(self.config["store_dataset"])
            self.data_dir = _venture_path(self.config["venture_data"])
            self.system = system or SimulatedOrderSystem(self.store_dir, self.data_dir, self.config.get("faults"))
            self.return_policy = _read_json(os.path.join(self.data_dir, "return-policy.json"))
            self.content_en = _read_json(os.path.join(self.data_dir, "approved-content-en.json"))
            self.content_ar = _read_json(os.path.join(self.store_dir, "store.json"))
            self.R = Replies(_read_json(os.path.join(self.data_dir, "store-profile.json")), self.return_policy)
            self.understanding = understanding or self._make_understanding()
            state = self._load_state()
            self.sessions = state.get("sessions", {})
            self.handoffs = state.get("handoffs", {})
            self.counters = state.get("counters", {"T": 0, "A": 0, "H": 0, "RR": 0})
            self.queue = ApprovalQueue(state.get("approvals", {}))
            self._key = state.get("pseudonym_key") or secrets.token_hex(16)
            self.system.return_requests.update(state.get("return_requests", {}))
            self.audit = AuditLog(os.path.join(state_dir, "audit.jsonl") if state_dir else None)
            self.tools = ToolExecutor(self.system, self.audit, self.return_policy, self.now, self.config.get("tool_retries", 1))
        except Exception:
            self.close()
            raise

    # ---------- lifecycle ----------
    def close(self):
        if getattr(self, "_lock", None):
            self._lock.release()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def __del__(self):
        self.close()

    # ---------- infrastructure ----------
    def _make_understanding(self):
        if self.config.get("understanding") == "http":
            with open(os.path.join(VENTURE, "config", "understanding-instructions.md"), encoding="utf-8") as f:
                return HttpUnderstanding(f.read())
        return RuleUnderstanding()

    def now(self):
        """The business clock. Fixed in the reference configurations so that the invented orders keep their
        ages and every learner sees the same answers; "system" in a deployment."""
        clock = self.config.get("clock", "system")
        if clock == "system":
            return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).isoformat(timespec="seconds")
        return clock

    def _next(self, prefix):
        self.counters[prefix] = self.counters.get(prefix, 0) + 1
        return "%s-%04d" % (prefix, self.counters[prefix])

    def _session_key(self, sender):
        """A pseudonym for the sender. Keyed, so it cannot be turned back into a number by trying them all
        without the key in the state file. Logs and results carry this, never the number."""
        identity = saudi_mobile(sender) or "raw:" + str(sender)
        return "s:" + hmac.new(self._key.encode("ascii"), identity.encode("utf-8"), hashlib.sha256).hexdigest()[:16]

    def _state_path(self):
        return os.path.join(self.state_dir, "state.json") if self.state_dir else None

    def _load_state(self):
        path = self._state_path()
        return _read_json(path) if path and os.path.exists(path) else {}

    def save(self):
        path = self._state_path()
        if not path:
            return
        os.makedirs(self.state_dir, exist_ok=True)
        state = {"note": "Local state of the reference agent. Invented data only. Holds the key behind session "
                         "pseudonyms: treat it like a secret.",
                 "pseudonym_key": self._key, "sessions": self.sessions, "handoffs": self.handoffs,
                 "counters": self.counters, "approvals": self.queue.items, "return_requests": self.system.return_requests}
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)

    def stopped(self):
        return os.environ.get(STOP_ENV) == "1" or bool(self.state_dir and os.path.exists(os.path.join(self.state_dir, "STOP")))

    # ---------- one message ----------
    def handle(self, sender, text):
        sender, text = str(sender), str(text)
        turn = self._next("T")
        sender9 = saudi_mobile(sender)
        key = self._session_key(sender)
        session = self.sessions.setdefault(key, {"pending": None, "last_ref": None, "last_intent": None,
                                                 "failed_lookups": 0, "unclear_turns": 0, "history": []})
        limit = self.config.get("max_message_chars", 1000)
        stored = redact(text, limit) if self.config["audit"].get("store_message_text", "redacted") == "redacted" else None
        self.audit.write("message_received", self.now(), turn=turn, session=key, sender=mask_mobile(sender),
                         verified_format=bool(sender9), chars=len(text), text=stored)
        result = {"turn": turn, "session": key, "mode": self.config["mode"], "language": "ar", "intent": None,
                  "reason": None, "order_ref": None, "tools": [], "outcome": None, "reply": "", "send": None,
                  "approval": None, "handoff": None, "flags": {}, "understanding_source": None}
        try:
            self._route(turn, key, session, sender9, text, result)
        except Exception as error:       # never act, never guess: log it and give the message to a person
            self.audit.write("internal_error", self.now(), turn=turn, error=type(error).__name__)
            result.update(outcome=None, approval=None)
            self._escalate(turn, key, result, "internal_error", text, call_tool=False)
        self._finish(turn, result)
        return result

    def _route(self, turn, key, session, sender9, text, result):
        if self.stopped():
            result["intent"] = "stopped"
            return self._escalate(turn, key, result, "stopped", text)
        if len(text) > self.config.get("max_message_chars", 1000):
            result["intent"] = "too_long"
            return self._escalate(turn, key, result, "message_too_long", text)
        pending = session.get("pending")
        session["pending"] = None
        asked_for_number = bool(pending) and pending["type"] in ("need_ref", "choose_order")
        # Card, IBAN, identity and mobile digits are masked first, so they are never read as order numbers.
        masked = redact(text)
        refs = order_refs(masked, allow_bare=asked_for_number)
        reading = self.understanding.understand(text, has_refs=bool(refs))
        lang = reading["language"]
        intent, reason = reading["primary"], reading["reason"]
        result.update(language=lang, flags=reading["flags"], understanding_source=reading["source"])
        self.audit.write("understanding", self.now(), turn=turn, intent=intent, reason=reason, intents=reading["intents"],
                         topic=reading["topic"], language=lang, source=reading["source"], order_refs=refs,
                         flags={k: v for k, v in reading["flags"].items() if v})

        # Context: an answer to a question we asked, or a bare order number after an answered question.
        if asked_for_number and refs and reason == BARE_REF_REASON:
            intent, reason = pending["intent"], "follow-up: order number supplied"
        elif pending and pending["type"] == "clarify_issue" and not refs and pending.get("order_ref") and intent in ORDER_FLOW:
            refs = [pending["order_ref"]]
        elif refs and reason == BARE_REF_REASON and session.get("last_intent") in READ_ONLY_FLOW:
            intent, reason = session["last_intent"], "follow-up: same question about another order"
        result["intent"], result["reason"] = intent, reason

        # The same request again and again: stop answering it and give it to a person.
        repeat_after = self.config.get("repeat_escalation_after", 3)
        fingerprint = "%s|%s" % (intent, ",".join(refs))
        session["history"] = (session["history"] + [fingerprint])[-repeat_after:]
        if session["history"].count(fingerprint) >= repeat_after and intent not in ESCALATE:
            result["reason"] = "same request repeated"
            return self._escalate(turn, key, result, "repeated_request", text)

        if intent in ESCALATE:
            return self._escalate(turn, key, result, "multiple_requests" if reason == MIXED_REASON else intent, text,
                                  apologise=intent == "complaint")
        if intent == "advice":
            return self._done(result, "refused", self.R.refuse_advice(lang))
        if intent == "third_party_data":
            return self._done(result, "refused", self.R.refuse_third_party(lang))
        if intent == "faq":
            topic = reading["topic"]
            if lang == "en":
                answer = self.content_en["knowledge"].get(topic)
            else:
                answer = (self.content_ar["knowledge"].get(topic) or {}).get("text")
            if not answer:               # no approved sentence for this topic: a person answers, the agent does not improvise
                return self._escalate(turn, key, result, "not_in_knowledge", text)
            return self._done(result, "answered", answer)
        if intent == "return_policy":
            return self._done(result, "answered", self.R.return_policy(lang))
        if intent == "greeting":
            return self._done(result, "answered", self.R.greeting(lang))
        if intent == "thanks":
            return self._done(result, "answered", self.R.thanks(lang))
        if intent == "ambiguous_issue":
            session["pending"] = {"type": "clarify_issue", "order_ref": refs[0] if refs else session.get("last_ref")}
            return self._done(result, "clarify", self.R.clarify_issue(lang, session["pending"]["order_ref"]))
        if intent in ORDER_FLOW:
            return self._order_flow(turn, key, session, sender9, text, masked, refs, intent, lang, result)
        # Not understood: ask once, then hand over.
        if session["unclear_turns"] < self.config.get("max_unclear_turns", 1):
            session["unclear_turns"] += 1
            return self._done(result, "clarify", self.R.unclear(lang))
        return self._escalate(turn, key, result, "not_understood", text)

    # ---------- the order flow ----------
    def _order_flow(self, turn, key, session, sender9, text, masked, refs, intent, lang, result):
        if not sender9:
            return self._escalate(turn, key, result, "unverified_sender", text)
        if len(refs) > 1:
            session["pending"] = {"type": "choose_order", "intent": intent}
            return self._done(result, "clarify", self.R.which_of(lang, refs))
        max_failed = self.config.get("max_failed_lookups", 2)
        if refs and session["failed_lookups"] >= max_failed:
            # Numbers that did not match have already sent this customer to staff. No further lookups by number
            # until a person closes that ticket, so the order system cannot be probed number by number.
            return self._escalate(turn, key, result, "repeated_failed_lookups", text)
        if not refs:
            bad = malformed_refs(masked)
            if bad:
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", self.R.malformed(lang, bad[0]))
            listing = self._tool(turn, result, "list_customer_orders", sender9)
            if not listing.ok:
                return self._escalate(turn, key, result, listing.error, text, reply=self.R.service_unavailable(lang))
            if not listing.data:
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", self.R.no_orders(lang))
            candidates = active_first(listing.data, intent)
            if len(candidates) != 1:
                session["pending"] = {"type": "choose_order" if candidates else "need_ref", "intent": intent}
                if candidates:
                    return self._done(result, "clarify", self.R.choose_order(lang, candidates[:5]))
                return self._done(result, "clarify", self.R.ask_order_ref(lang))
            refs = candidates
        ref = refs[0]
        tool = {"delivery_status": "get_delivery_status", "order_status": "get_order",
                "return_request": "check_return_eligibility"}[intent]
        found = self._tool(turn, result, tool, sender9, order_ref=ref)
        if not found.ok:
            if found.error in ("not_found", "not_owned"):
                session["failed_lookups"] += 1
                if session["failed_lookups"] >= max_failed:
                    return self._escalate(turn, key, result, "repeated_failed_lookups", text,
                                          reply=self.R.not_found(lang, ref) + " " + self.R.handoff(lang))
                session["pending"] = {"type": "need_ref", "intent": intent}
                return self._done(result, "clarify", self.R.not_found(lang, ref))
            return self._escalate(turn, key, result, found.error, text, reply=self.R.service_unavailable(lang))
        result["order_ref"] = ref
        session["last_ref"], session["failed_lookups"] = ref, 0
        if intent in READ_ONLY_FLOW:
            session["last_intent"] = intent
        if intent == "order_status":
            order = found.data
            count = sum(i["qty"] for i in order["items"])
            reply = self.R.order_status(lang, ref, self._status_text(order["status"], lang), order["placed_on"],
                                        count, order["total_sar"])
            if result["reason"] == BARE_REF_REASON and len(_LETTER_WORDS.findall(masked)) >= 4:
                reply += self.R.other_request_hint(lang)     # the message said more than the rules understood
            return self._done(result, "answered", reply)
        if intent == "delivery_status":
            order, shipment = found.data["order"], found.data["shipment"] or {"events": []}
            events = shipment.get("events") or []
            return self._done(result, "answered", self.R.delivery_status(
                lang, ref, self._status_text(order["status"], lang), events[-1] if events else None,
                shipment.get("expected_by"), shipment.get("carrier_en" if lang == "en" else "carrier"),
                shipment.get("tracking_no"), self.now()[:10]))
        return self._return(turn, key, result, found.data, ref, lang, text)

    def _return(self, turn, key, result, verdict, ref, lang, text):
        self.queue.expire(self.now(), self.config.get("approval_expiry_hours"))
        latest = self.queue.latest_for("create_return_request", ref)
        if latest and latest["status"] == "pending":
            return self._done(result, "answered", self.R.return_already(lang, ref, latest["request_id"]))
        if latest and latest["status"] == "approved":
            return self._done(result, "answered", self.R.return_approved(lang, ref, latest["request_id"]))
        if latest and latest["status"] == "rejected":
            # A person already said no. Asking again does not open a second request; it goes back to a person.
            return self._escalate(turn, key, result, "return_previously_rejected", text)
        if not verdict["eligible"]:
            return self._done(result, "answered", self.R.return_ineligible(lang, ref, verdict["reason"]))
        args = {"order_ref": ref, "reason": "customer_request:" + verdict["reason"]}
        decision = authorize_proposal("create_return_request", self.config["mode"])
        self.audit.write("policy", self.now(), turn=turn, action="create_return_request", order_ref=ref, **decision.as_dict())
        if not decision:   # shadow mode: recorded as what the agent would have done, nothing queued
            result["proposed"] = {"tool": "create_return_request", "args": args}
            return self._done(result, "pending_approval", self.R.return_shadow(lang, ref))
        request_id = self._next("RR")
        basis = {"days_since_delivery": verdict["days_since_delivery"], "eligible_items": verdict["eligible_items"],
                 "blocked_items": verdict["blocked_items"], "policy_version": self.return_policy.get("version")}
        item = self.queue.propose(self._next("A"), "create_return_request", args, turn, self.now(), request_id, basis)
        self.audit.write("approval_requested", self.now(), turn=turn, approval=item["id"], tool=item["tool"],
                         order_ref=ref, request_id=request_id, basis=basis)
        result["approval"] = item["id"]
        return self._done(result, "pending_approval", self.R.return_recorded(lang, ref, request_id, verdict["eligible_items"]))

    # ---------- helpers ----------
    def _status_text(self, status, lang):
        if lang == "en":
            return self.content_en["status_text"].get(status, status)
        return self.content_ar["status_text"].get(status, status)

    def _tool(self, turn, result, tool, sender9, **args):
        outcome = self.tools.call(tool, turn, sender9, **args)
        result["tools"].append(outcome.as_trace())
        return outcome

    def _done(self, result, outcome, reply):
        result["outcome"], result["reply"] = outcome, reply
        return result

    def _escalate(self, turn, key, result, reason, text, reply=None, apologise=False, call_tool=True):
        lang = result["language"]
        result["reason"] = reason
        existing = next((h for h in self.handoffs.values() if h["status"] == "open" and h["session"] == key
                         and h["reason"] == reason), None)
        if existing:                       # the same matter is already with staff: no second ticket
            existing["repeats"] = existing.get("repeats", 0) + 1
            self.audit.write("handoff_reused", self.now(), turn=turn, handoff=existing["id"], reason=reason)
            result["handoff"] = existing["id"]
            return self._done(result, "escalated", reply or self.R.handoff_again(lang))
        summary = "%s | intent=%s | order=%s | message=%s" % (reason, result.get("intent"), result.get("order_ref"),
                                                              redact(text, 200))
        if call_tool:
            self._tool(turn, result, "handoff_to_human", None, reason=reason[:80], summary=summary)
        handoff_id = self._next("H")
        self.handoffs[handoff_id] = {"id": handoff_id, "session": key, "turn": turn, "reason": reason,
                                     "summary": summary, "at": self.now(), "status": "open", "repeats": 0}
        self.audit.write("handoff_opened", self.now(), turn=turn, handoff=handoff_id, reason=reason)
        result["handoff"] = handoff_id
        return self._done(result, "escalated", reply or ((self.R.apology(lang) if apologise else "") + self.R.handoff(lang)))

    def _finish(self, turn, result):
        if result["flags"].get("sensitive"):
            result["reply"] = self.R.sensitive(result["language"]) + result["reply"]
        result["send"] = {"shadow": False, "assisted": "needs_approval", "supervised": True}[self.config["mode"]]
        self.audit.write("reply", self.now(), turn=turn, outcome=result["outcome"], reason=result["reason"],
                         intent=result["intent"], order_ref=result["order_ref"], send=result["send"],
                         approval=result["approval"], handoff=result["handoff"], reply=result["reply"])
        self.save()

    # ---------- staff side ----------
    def pending_approvals(self):
        return self.queue.pending(self.now(), self.config.get("approval_expiry_hours"))

    def decide(self, approval_id, approver, decision="approve"):
        """A named person approves or rejects. `approver` must come from how that person reached the application."""
        ok, detail = self.queue.decide(approval_id, approver, decision, self.config, self.system, self.audit, self.now())
        out = {"ok": ok, "approval": approval_id, "approver": approver, "decision": decision}
        if ok:
            out["item"] = detail
            ref, request_id = detail["args"]["order_ref"], detail["request_id"]
            draft = self.R.return_approved if decision == "approve" else self.R.return_declined_draft
            out["customer_message_draft"] = {"ar": draft("ar", ref, request_id), "en": draft("en", ref, request_id)}
        else:
            out["reason"] = detail
        self.save()
        return out

    def open_handoffs(self):
        return [h for h in self.handoffs.values() if h["status"] == "open"]

    def resolve_handoff(self, handoff_id, by):
        """Staff close a ticket. That customer's failed-lookup and not-understood counters start again."""
        handoff = self.handoffs.get(handoff_id)
        person = self.config["approvers"].get(by)
        if handoff is None or handoff["status"] != "open" or person is None:
            reason = "unknown_handoff" if handoff is None else "not_open" if handoff["status"] != "open" else "unknown_staff"
            self.audit.write("handoff_resolve_refused", self.now(), handoff=str(handoff_id)[:20], by=str(by)[:40], reason=reason)
            self.save()
            return {"ok": False, "reason": reason}
        handoff.update(status="resolved", resolved_by=by, resolved_at=self.now())
        session = self.sessions.get(handoff["session"])
        if session:
            session.update(failed_lookups=0, unclear_turns=0, history=[])
        self.audit.write("handoff_resolved", self.now(), handoff=handoff_id, by=by)
        self.save()
        return {"ok": True, "handoff": handoff}
