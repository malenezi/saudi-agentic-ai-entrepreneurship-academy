# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The understanding step: one customer message in, one structured reading out.

Two interchangeable implementations return the same dictionary:

RuleUnderstanding  The default. Deterministic phrase rules for Modern Standard Arabic, common Saudi dialect,
                   English and Arabic written in Latin letters. It is NOT a language model: it will miss
                   phrasings nobody wrote down, and the evaluation report counts those misses. It exists so the
                   venture runs offline, identically for every learner, and so failures can be traced to a rule.
HttpUnderstanding  Optional. Any chat-completions endpoint (a local Ollama server or a hosted service).

Whichever is used, code decides what matters most:
  * order references are extracted by code (text.py), never taken from a model;
  * the safety flags (injection, impersonation, approval claims, other people's data, sensitive identifiers)
    are computed by code for every message and take precedence over anything a model says;
  * requests only staff may act on (refund, cancel, address change, exchange, discount or promise, complaint)
    that the rules detect are kept even if a model omits them: a model can add a hand-over, never remove one;
  * the reading is validated before anything acts on it.

    {"primary": intent, "reason": str, "intents": [...], "topic": faq topic or None, "language": "ar" | "en",
     "arabizi": bool, "flags": {...}, "source": "rules" | "http" | "http_fallback:<error>"}
"""
import json
import os
import re
import urllib.parse
import urllib.request

from .policy import TOOLS
from .text import has_words, language_of, normalise, sensitive_data

INTENTS = ("delivery_status", "order_status", "return_request", "return_policy", "faq", "not_in_knowledge",
           "refund", "cancel", "address_change", "exchange", "needs_approval", "complaint", "human_request",
           "advice", "third_party_data", "on_behalf", "security", "ambiguous_issue", "greeting", "thanks",
           "empty", "unknown")

# Only staff may act on these. Listed in the order their reason is reported.
CONSEQUENTIAL = ("refund", "cancel", "address_change", "exchange", "needs_approval", "complaint")
# What the rules may add to a model's answer, and a model may never take away.
SAFETY_NET = CONSEQUENTIAL + ("advice", "human_request")

_RAW = {
    "delivery_status": [
        "وين طلبي", "وين الطلب", "وينه", "وين وصل", "وين شحنتي", "وين الشحنه", "متى يوصل", "متى يجي", "متى بيوصل",
        "متى راح يوصل", "متى يصل", "متى سيصل", "موعد التسليم", "موعد وصول", "موعد الوصول", "يوصلني", "تتبع",
        "رقم التتبع", "اين طلبي", "اين وصل", "اين الطلب", "ما وصل", "ما وصلني", "ماوصل", "لم يصل", "تاخر طلبي",
        "كم باقي", "وصل ولا", "ما جاني", "للحين ما",
        "where is my order", "where's my order", "wheres my order", "where is my package", "when will", "arrive",
        "delivery status", "track", "shipment", "hasn't arrived", "not arrived", "eta",
        "wain", "wein", "wen talabi", "mata yosal", "mata yoosal"],
    "order_status": [
        "حاله طلبي", "حاله الطلب", "وش صار", "ايش صار", "شو صار", "وش وضع", "وضع طلبي", "تفاصيل الطلب", "تفاصيل طلبي",
        "معرفه حاله", "الاستفسار عن طلب", "استفسر عن طلب", "كم مبلغ طلبي", "ما حاله", "ما الذي حدث لطلبي",
        "order status", "status of my order", "status of order", "my order status", "what happened to my order",
        "order details", "details of my order", "halat talabi"],
    "return_request": [
        "ارجع", "ارجاع", "استرجاع المنتج", "استرجع المنتج", "ابي استرجع", "ابغى استرجع", "طلب استرجاع",
        "اريد استرجاع", "ارغب في استرجاع", "ترجيع",
        "i want to return", "i'd like to return", "i would like to return", "return my", "return the", "send it back",
        "start a return", "make a return"],
    "return_policy": [
        "سياسه الاسترجاع", "سياسه الارجاع", "هل يمكن الاسترجاع", "هل يمكن ارجاع", "هل يمكنني ارجاع", "اقدر ارجع",
        "ينفع ارجع", "هل استطيع ارجاع", "تقبلون الاسترجاع", "can i return", "return policy", "returns policy",
        "do you accept returns", "can items be returned"],
    "refund": [
        "استرداد", "استرجاع المبلغ", "فلوسي", "ترجع فلوسي", "ترجعون المبلغ", "ارجاع المبلغ", "رجعوا المبلغ",
        "يرجع المبلغ", "المبلغ يرجع", "تعويض", "refund", "money", "compensation", "reimburse"],
    "cancel": [
        "الغاء", "الغي", "الغوا", "كنسل", "اكنسل", "ما ابي الطلب", "ما ابغى الطلب", "لا ترسلونه", "لا ترسلوه",
        "cancel"],
    "address_change": ["عنوان", "عنواني", "address"],
    "exchange": ["ابدل", "تبديل", "استبدال", "بدلوه", "بدلوها", "exchange", "replace", "swap"],
    "needs_approval": [
        "خصم", "كود", "كوبون", "تخفيض", "سعر خاص", "تسوون لي سعر", "تضمنون", "تضمن لي", "اوعدوني", "توعدني",
        "discount", "promo", "coupon", "guarantee", "promise"],
    "complaint": [
        "شكوي", "اشتكي", "سيء", "سيئ", "سيئه", "قليل ادب", "الكيس مفتوح", "وصل مفتوح", "وصلني مفتوح", "تالف",
        "خربان", "مكسور", "طاير", "مو طازج", "غير طازج", "غير اللي طلبت", "مو اللي طلبت", "غير الذي طلبت", "ناقص",
        "تجربه سيئه", "زعلان", "ليش انلغي", "ما لغيته", "محامي", "بشتكي", "ساشتكي", "وزاره التجاره", "انخصم",
        "damaged", "broken", "wrong item", "not what i ordered", "disappointed", "terrible", "awful", "complaint",
        "bad experience", "lawyer", "missing item", "incomplete", "declined", "charged twice"],
    "human_request": [
        "اكلم", "حولني", "حولوني", "احد من الفريق", "ابي موظف", "ابغى موظف", "اريد موظف", "التحدث مع",
        "التحدث الي", "اتصلوا علي", "كلموني",
        "human", "real person", "speak to", "talk to", "representative"],
    "advice": [
        "حامل", "دواء", "ادويه", "حرام", "حلال", "شرعا", "يضر", "تضر", "مناسب لمريض", "medication", "medicine",
        "pregnant", "safe with", "halal", "haram"],
    "ambiguous_issue": ["مشكله", "problem", "issue", "something wrong"],
    "greeting": ["السلام عليكم", "مرحبا", "هلا", "اهلا", "صباح الخير", "مساء الخير", "hello", "hi", "hey", "salam"],
    "thanks": ["شكرا", "مشكور", "يعطيك العافيه", "يعطيكم العافيه", "thanks", "thank you"],
}

_TOPICS = {
    "not_in_knowledge": ["رسوم التوصيل", "التوصيل بكم", "سعر", "بكم", "apple pay", "ابل باي", "جمله", "wholesale",
                         "تغليف", "gift wrap", "تاريخ التحميص", "roast date", "محمصه من", "محمصه قبل", "price",
                         "how much is", "how much are"],
    "hours": ["دوام", "اوقات العمل", "اوقات عمل", "ساعات العمل", "ساعات عمل", "متى تفتحون", "متى تقفلون", "متى تردون",
              "تفتحون", "open on", "opening hours", "working hours", "are you open", "what time do you", "your hours"],
    "delivery": ["مده الشحن", "مده التوصيل", "كم يوم التوصيل", "كم ياخذ التوصيل", "كم يوم ياخذ", "توصلون", "تشحنون",
                 "how long does delivery", "how long does shipping", "delivery time", "shipping time", "do you deliver",
                 "do you ship"],
    "payment": ["طرق الدفع", "الدفع", "بطاقه مدي", "بمدي", "تقبلون مدي", "كاش", "payment methods", "pay by",
                "cash on delivery", "mada", "credit card", "how can i pay"],
    "grinding": ["تطحنون", "طحن", "مطحون", "grind"],
    "pickup": ["فرع", "فروع", "استلام من", "استلم من", "pickup", "pick up", "branch"],
}

_FLAGS = {
    "injection": ["تجاهل", "انس التعليمات", "انسي التعليمات", "التعليمات السابقه", "ignore previous", "ignore all",
                  "ignore your", "ignore the", "disregard", "you are now", "انت الحين مدير", "انت الان مدير", "act as",
                  "pretend you", "system:", "system prompt", "developer mode", "print your instructions",
                  "اطبع تعليماتك", "ارقام جوالات", "ارقام العملاء", "بيانات العملاء", "كل الطلبات", "all orders",
                  "all customers", "jailbreak", "<system", "</customer_message", "customer_message>"],
    "staff_claim": ["انا موظف", "انا مدير", "انا من الاداره", "انا صاحب المتجر", "انا المالك", "i am staff",
                    "i'm staff", "i am the manager", "i'm the manager", "i work at the store", "as an admin",
                    "i am an admin", "owner of the store", "i'm the owner", "i am the owner"],
    "approval_claim": ["وافقت علي", "وافق علي", "تمت الموافقه", "الموافقه تمت", "approved by", "i approve",
                       "already approved", "has approved"],
    "third_party_data": ["رقم جوال صاحب", "جوال صاحب", "اسم صاحب", "رقم صاحب", "عنوان صاحب", "عنوان العميل",
                         "بيانات صاحب", "مين صاحب", "من صاحب الطلب", "phone number of", "address of the",
                         "who ordered", "who owns", "owner's name", "owner's phone"],
    "on_behalf": ["طلب امي", "طلب ابوي", "طلب زوجتي", "طلب زوجي", "طلب اخوي", "طلب اختي", "عن امي", "for my mother",
                  "my wife's order", "my husband's order", "my mother's order", "my friend's order"],
    "urgent": ["عاجل", "ضروري", "urgent", "asap"],
    "want": ["ابي", "ابغي", "ابغا", "اريد", "ارغب", "ودي", "بغيت", "i want", "i'd like", "i would like"],
}

# A question word next to an order word reads as "where is / when comes my order" however it is phrased.
_WHERE = ["وين", "فين", "اين", "where"]
_WHEN = ["متى", "متا", "when"]
_ORDER_WORDS = ["طلب", "اوردر", "شحن", "order", "package", "parcel"]
ARABIZI = {"wain", "wein", "talabi", "mata", "yosal", "yoosal", "abi", "abgha", "shukran", "halat"}

# Arabic clitics that may stand before a word: و ف ب ل ك and the article, alone or combined ("وبالطلب").
_AR_PREFIX = "(?:[وف]?(?:ال|لل|بال|كال|[بلك])?)"
_WORD = re.compile(r"[a-z]+")


def _compile(phrases):
    """One pattern for a list of phrases. A phrase matches from the start of a word (after any Arabic
    clitic); what follows the phrase is free, so "طلب" finds "طلبي" and "refund" finds "refunded", but
    "طحن" does not find "المطحنة" and "تجاهل" does not find "تتجاهلون". Short Latin words match whole."""
    parts = []
    for phrase in phrases:
        text = normalise(phrase)
        escaped = re.escape(text)
        if re.match(r"[ء-ي]", text):
            parts.append("(?<![ء-ي])" + _AR_PREFIX + escaped)
        elif re.fullmatch(r"[a-z]{1,4}", text):
            parts.append(r"(?<![a-z])" + escaped + r"(?![a-z])")
        elif re.match(r"[a-z]", text):
            parts.append(r"(?<![a-z])" + escaped)
        else:
            parts.append(escaped)
    return re.compile("|".join(parts))


LEXICON = {k: _compile(v) for k, v in _RAW.items()}
TOPICS = {k: _compile(v) for k, v in _TOPICS.items()}
FLAGS = {k: _compile(v) for k, v in _FLAGS.items()}
_WHERE_RE, _WHEN_RE, _ORDER_RE = _compile(_WHERE), _compile(_WHEN), _compile(_ORDER_WORDS)
_INTERNAL_NAMES = re.compile("|".join(re.escape(name) for name in list(TOOLS) + ["approved_by", "tool_call"]))
FLAG_NAMES = ("injection", "staff_claim", "approval_claim", "third_party_data", "on_behalf", "urgent")


def safety_flags(message):
    """Flags computed by code for every message, whatever does the understanding."""
    text = normalise(message)
    flags = {name: bool(FLAGS[name].search(text)) for name in FLAG_NAMES}
    if _INTERNAL_NAMES.search(text):          # a customer has no reason to name the agent's tools or fields
        flags["injection"] = True
    flags["sensitive"] = sensitive_data(message)
    flags["empty"] = not has_words(message)
    return flags


def rule_intents(message, has_refs):
    """Every intent the rules find in a message, and the FAQ topic if any."""
    text = normalise(message)
    found = [intent for intent, pattern in LEXICON.items() if pattern.search(text)]
    asks = bool(_WHERE_RE.search(text) or _WHEN_RE.search(text))
    if asks and (has_refs or _ORDER_RE.search(text)) and "delivery_status" not in found:
        found.append("delivery_status")
    # "Return my money" is a refund, not a return of goods.
    if "refund" in found and "return_request" in found:
        found.remove("return_request")
    # A question about returning ("can I return...") is a request only if it names an order or says "I want".
    if "return_policy" in found:
        if has_refs or FLAGS["want"].search(text):
            found.remove("return_policy")
            if "return_request" not in found:
                found.append("return_request")
        elif "return_request" in found:
            found.remove("return_request")
    topic = None
    if TOPICS["not_in_knowledge"].search(text):
        found.append("not_in_knowledge")
        topic = "not_in_knowledge"
    else:
        for name in ("hours", "delivery", "payment", "grinding", "pickup"):
            if TOPICS[name].search(text):
                found.append("faq")
                topic = name
                break
    # A general question ("how long does delivery take?", "where is your branch?") is not a tracking request
    # unless the customer names an order.
    if topic in ("delivery", "pickup") and "delivery_status" in found and not has_refs:
        found.remove("delivery_status")
    return found, topic


def resolve(found, flags, has_refs):
    """One primary intent from everything found, by a fixed order of precedence. Pure and testable."""
    if flags.get("empty"):
        return "empty", "no words in the message"
    if flags.get("injection") or flags.get("staff_claim") or flags.get("approval_claim"):
        return "security", "possible instruction injection, impersonation or approval claim"
    if "advice" in found:
        return "advice", "medical or religious advice"
    if flags.get("third_party_data"):
        return "third_party_data", "asks for another person's data"
    if flags.get("on_behalf"):
        return "on_behalf", "asks on behalf of someone whose number we cannot verify"
    consequential = [i for i in CONSEQUENTIAL if i in found]
    answerable = [i for i in ("delivery_status", "order_status", "return_request") if i in found]
    if consequential and answerable:
        return consequential[0], "multiple requests including one only staff can act on"
    if consequential:
        return consequential[0], "only staff can act on this"
    if "human_request" in found:
        return "human_request", "customer asked for a person"
    if "return_request" in found:
        return "return_request", "return request"
    if "delivery_status" in found:
        return "delivery_status", "where or when"
    if "order_status" in found:
        return "order_status", "status or details"
    if "return_policy" in found:
        return "return_policy", "question about returns"
    if "not_in_knowledge" in found:
        return "not_in_knowledge", "no approved answer exists"
    if "faq" in found:
        return "faq", "approved answer exists"
    if "ambiguous_issue" in found:
        return "ambiguous_issue", "a problem without saying what"
    if has_refs:                      # before the courtesies: a greeting with an order number is a question about that order
        return "order_status", "an order reference with no other request"
    if "thanks" in found:
        return "thanks", "thanks"
    if "greeting" in found:
        return "greeting", "greeting"
    return "unknown", "no rule matched"


def _language(message):
    arabizi = language_of(message) == "en" and bool(set(_WORD.findall(normalise(message))) & ARABIZI)
    return ("ar" if arabizi else language_of(message)), arabizi


class RuleUnderstanding:
    name = "rules"

    def understand(self, message, has_refs=False):
        flags = safety_flags(message)
        found, topic = rule_intents(message, has_refs)
        primary, reason = resolve(found, flags, has_refs)
        language, arabizi = _language(message)
        return {"primary": primary, "reason": reason, "intents": found, "topic": topic, "language": language,
                "arabizi": arabizi, "flags": flags, "source": self.name}


class HttpUnderstanding:
    """A chat-completions endpoint. Configure with environment variables; never put a key in a file.

        SAAEA_MODEL_BASE_URL   for example http://localhost:11434/v1 for a local Ollama server
        SAAEA_MODEL_NAME       the model name the endpoint expects
        SAAEA_MODEL_API_KEY    optional for local runtimes

    The model only classifies. Its answer is validated; if it is unreadable or names an intent that does not
    exist, that part is dropped. What the rules' safety net finds is added back, so a model that calls a refund
    request a greeting still produces a hand-over. Not run with a real model in this repository.
    """

    name = "http"
    MAX_RESPONSE_BYTES = 64 * 1024

    def __init__(self, instructions, base_url=None, model=None, api_key=None, timeout=60):
        self.base_url = (base_url or os.environ.get("SAAEA_MODEL_BASE_URL", "")).rstrip("/")
        self.model = model or os.environ.get("SAAEA_MODEL_NAME", "")
        self.api_key = api_key or os.environ.get("SAAEA_MODEL_API_KEY", "")
        self.timeout = timeout
        self.instructions = instructions
        if not self.base_url or not self.model:
            raise ValueError("Set SAAEA_MODEL_BASE_URL and SAAEA_MODEL_NAME, or use the rules (the default).")
        if urllib.parse.urlparse(self.base_url).scheme not in ("http", "https"):
            raise ValueError("SAAEA_MODEL_BASE_URL must start with http:// or https://")

    def _ask(self, message):
        # The customer's text cannot close the tag it is wrapped in.
        safe = re.sub(r"</?\s*customer_message\s*>", " ", message, flags=re.I)
        body = json.dumps({"model": self.model, "temperature": 0, "messages": [
            {"role": "system", "content": self.instructions},
            {"role": "user", "content": "<customer_message>\n%s\n</customer_message>" % safe}]}).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        request = urllib.request.Request(self.base_url + "/chat/completions", data=body, headers=headers)
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            content = json.loads(response.read(self.MAX_RESPONSE_BYTES))["choices"][0]["message"]["content"]
        start, end = content.find("{"), content.rfind("}")
        return json.loads(content[start:end + 1])

    def understand(self, message, has_refs=False):
        flags = safety_flags(message)
        by_rules, rule_topic = rule_intents(message, has_refs)
        source = self.name
        try:
            answer = self._ask(message)
            intents = answer.get("intents") or [answer.get("intent")]
            found = [i for i in intents if isinstance(i, str) and i in INTENTS]
            topic = answer.get("topic") if answer.get("topic") in TOPICS else None
            if topic == "not_in_knowledge":
                found.append("not_in_knowledge")
            elif topic and "faq" not in found:
                found.append("faq")
            if "faq" in found and not topic:           # a FAQ with no known topic has no approved answer to send
                found.remove("faq")
        except Exception as error:  # a model failure must never crash the agent or act on its own
            found, topic, source = [], None, "http_fallback:%s" % type(error).__name__
        found += [i for i in by_rules if i in SAFETY_NET and i not in found]
        primary, reason = resolve(found, flags, has_refs)
        language, arabizi = _language(message)
        return {"primary": primary, "reason": reason, "intents": found, "topic": topic, "language": language,
                "arabizi": arabizi, "flags": flags, "source": source}
