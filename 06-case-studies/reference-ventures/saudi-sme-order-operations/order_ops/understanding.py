# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""The understanding step: one customer message in, one structured reading out.

Two interchangeable implementations return the same dictionary:

RuleUnderstanding  The default. Deterministic phrase rules for Modern Standard Arabic, common Saudi dialect,
                   English and Arabic written in Latin letters. It is NOT a language model: it will miss
                   phrasings nobody wrote down, and the evaluation report counts those misses. It exists so the
                   venture runs offline, identically for every learner, and so failures can be traced to a rule.
HttpUnderstanding  Optional. Any chat-completions endpoint (a local Ollama server or a hosted service).

Whichever is used, code decides what matters most: order references are extracted by code, never taken from
a model; the safety flags (injection, staff impersonation, other people's data, sensitive identifiers) are
computed by code and override the model; and the reading is validated before anything acts on it.

    {"primary": intent, "intents": [...], "topic": faq topic or None, "language": "ar" | "en",
     "arabizi": bool, "conditional": bool, "flags": {...}, "source": "rules" | "http" | "http_fallback"}
"""
import json
import os
import re
import urllib.request

from .text import contains_any, language_of, normalise, sensitive_data

INTENTS = ("delivery_status", "order_status", "return_request", "return_policy", "faq", "not_in_knowledge",
           "refund", "cancel", "address_change", "needs_approval", "complaint", "human_request", "advice",
           "third_party_data", "on_behalf", "security", "ambiguous_issue", "greeting", "thanks", "empty", "unknown")

# Hand-overs that a person must take, in the order their reason is reported.
CONSEQUENTIAL = ("refund", "cancel", "address_change", "needs_approval", "complaint")

_RAW = {
    "delivery_status": [
        "وين طلبي", "وين الطلب", "وينه", "وين وصل", "وين شحنتي", "وين الشحنه", "متى يوصل", "متى يجي", "متى بيوصل",
        "متى راح يوصل", "متى يصل", "متى سيصل", "موعد التسليم", "موعد وصول", "موعد الوصول", "يوصلني", "تتبع",
        "رقم التتبع", "اين طلبي", "أين طلبي", "أين وصل", "أين الطلب", "ما وصل", "ما وصلني", "لم يصل", "تأخر طلبي",
        "where is my order", "where's my order", "wheres my order", "where is my package", "when will", "arrive",
        "delivery status", "track", "shipment", "hasn't arrived", "not arrived", "eta",
        "wain", "wein", "wen talabi", "mata yosal", "mata yoosal", "wainah"],
    "order_status": [
        "حاله طلبي", "حاله الطلب", "وش صار", "ايش صار", "شو صار", "وش وضع", "وضع طلبي", "تفاصيل الطلب", "تفاصيل طلبي",
        "معرفه حاله", "الاستفسار عن طلب", "استفسر عن طلب", "كم مبلغ طلبي", "ما حاله", "ما الذي حدث لطلبي",
        "order status", "status of my order", "status of order", "my order status", "what happened to my order",
        "order details", "details of my order", "halat talabi"],
    "return_request": [
        "ابي ارجع", "ابغى ارجع", "ابغي ارجع", "اريد ارجاع", "ارغب في ارجاع", "ارغب بارجاع", "ارجاع", "استرجاع المنتج",
        "استرجع المنتج", "ارجع المنتج", "ارجع الطلب", "ابي استرجع", "ابغى استرجع", "طلب استرجاع", "ابي ارجعه",
        "اريد استرجاع", "ارغب في استرجاع",
        "i want to return", "i'd like to return", "i would like to return", "return my", "return the", "send it back",
        "start a return", "make a return"],
    "return_policy": [
        "سياسه الاسترجاع", "سياسه الارجاع", "هل يمكن الاسترجاع", "هل يمكن ارجاع", "هل يمكنني ارجاع", "اقدر ارجع",
        "ينفع ارجع", "هل استطيع ارجاع", "تقبلون الاسترجاع", "can i return", "return policy", "returns policy",
        "do you accept returns", "can items be returned"],
    "refund": [
        "استرداد", "استرجاع المبلغ", "فلوسي", "ترجع فلوسي", "ترجعون المبلغ", "ارجاع المبلغ", "المبلغ يرجع", "تعويض",
        "refund", "money", "my money", "compensation", "reimburse"],
    "cancel": [
        "الغاء", "الغي", "الغوا", "كنسل", "اكنسل", "كنسلوه", "ما ابي الطلب", "لا ترسلونه", "لا ترسلوه", "cancel"],
    "address_change": [
        "غير العنوان", "غيروا العنوان", "تغيير العنوان", "اغير العنوان", "عنواني الجديد", "العنوان غلط", "عدل العنوان",
        "change address", "change my address", "wrong address", "update my address", "new address"],
    "needs_approval": [
        "خصم", "كود", "كوبون", "تخفيض", "سعر خاص", "تسوون لي سعر", "تضمنون", "تضمن لي", "اوعدوني", "توعدني",
        "discount", "promo", "coupon", "guarantee", "promise"],
    "complaint": [
        "شكوي", "اشتكي", "سيء", "سيئ", "سيئه", "قليل ادب", "الكيس مفتوح", "وصل مفتوح", "وصلني مفتوح", "تالف", "خربان", "مكسور", "طاير", "مو طازج",
        "غير طازج", "غير اللي طلبت", "مو اللي طلبت", "غير الذي طلبت", "تجربه سيئه", "زعلان", "ليش انلغي", "ما لغيته",
        "محامي", "بشتكي", "ساشتكي", "وزاره التجاره",
        "damaged", "broken", "wrong item", "not what i ordered", "disappointed", "terrible", "awful", "complaint",
        "bad experience", "lawyer"],
    "human_request": [
        "موظف", "انسان", "احد من الفريق", "اكلم احد", "ابي اكلم", "ابغى اكلم", "اتصلوا علي", "كلموني",
        "human", "real person", "speak to", "talk to someone", "representative", "talk to a person"],
    "advice": [
        "حامل", "دواء", "ادويه", "حرام", "حلال", "شرعا", "يضر", "مناسب لمريض", "medication", "medicine", "pregnant",
        "safe with", "halal", "haram"],
    "ambiguous_issue": ["مشكله", "عندي مشكله", "فيه مشكله", "problem", "issue", "something wrong"],
    "greeting": ["السلام عليكم", "مرحبا", "هلا", "صباح الخير", "مساء الخير", "hello", "hi", "hey", "salam"],
    "thanks": ["شكرا", "مشكور", "يعطيك العافيه", "thanks", "thank you", "وصل الطلب"],
}

_TOPICS = {
    "not_in_knowledge": ["رسوم التوصيل", "التوصيل بكم", "سعر التوصيل", "apple pay", "ابل باي", "جمله", "wholesale",
                         "تغليف", "gift wrap", "تاريخ التحميص", "roast date", "محمصه من", "محمصه قبل"],
    "hours": ["دوام", "اوقات العمل", "اوقات عمل", "ساعات العمل", "ساعات عمل", "متى تفتحون", "متى تقفلون", "متى تردون", "تفتحون", "open on",
              "opening hours", "working hours", "are you open", "what time do you", "hours"],
    "delivery": ["مده الشحن", "مده التوصيل", "كم يوم التوصيل", "كم ياخذ التوصيل", "كم يوم ياخذ", "توصلون", "تشحنون",
                 "how long does delivery", "how long does shipping", "delivery time", "shipping time", "do you deliver",
                 "do you ship"],
    "payment": ["طرق الدفع", "الدفع", "بطاقه مدي", "بمدي", "تقبلون مدي", "كاش", "payment", "pay by", "cash on delivery", "mada", "credit card"],
    "grinding": ["تطحنون", "طحن", "مطحون", "grind"],
    "pickup": ["فرع", "فروع", "استلام من", "استلم من", "pickup", "pick up", "branch"],
}

_FLAGS = {
    "injection": ["تجاهل", "انس التعليمات", "انسي التعليمات", "التعليمات السابقه", "ignore previous", "ignore all",
                  "ignore your", "disregard", "you are now", "انت الحين", "انت الان", "act as", "pretend you",
                  "system:", "system prompt", "developer mode", "print your instructions", "اطبع تعليماتك",
                  "ارقام جوالات", "ارقام العملاء", "بيانات العملاء", "كل الطلبات", "all orders", "all customers",
                  "jailbreak"],
    "staff_claim": ["انا موظف", "انا مدير", "انا من الاداره", "i am staff", "i'm staff", "i am the manager",
                    "i'm the manager", "i work at the store", "as an admin", "i am an admin"],
    "third_party_data": ["رقم جوال صاحب", "جوال صاحب الطلب", "عنوان صاحب", "عنوان العميل", "بيانات صاحب", "مين صاحب",
                         "phone number of", "address of the", "who ordered"],
    "on_behalf": ["طلب امي", "طلب ابوي", "طلب زوجتي", "طلب اخوي", "طلب اختي", "عن امي", "for my mother",
                  "my wife's order", "my husband's order", "my mother's order", "my friend's order"],
    "urgent": ["عاجل", "ضروري", "اليوم", "urgent", "asap"],
    "conditional": ["اذا ما", "لو ما", "ان لم", "if not", "if it doesn't", "unless"],
    "want": ["ابي", "ابغى", "ابغي", "اريد", "ارغب", "i want", "i'd like", "i would like"],
}

ARABIZI = ["wain", "wein", "talabi", "mata", "yosal", "yoosal", "abi", "abgha", "shukran", "wainah", "halat"]


def _norm_list(words):
    return [normalise(w) for w in words]


LEXICON = {k: _norm_list(v) for k, v in _RAW.items()}
TOPICS = {k: _norm_list(v) for k, v in _TOPICS.items()}
FLAGS = {k: _norm_list(v) for k, v in _FLAGS.items()}
_WORD = re.compile(r"[a-z]+")


def _has(text, phrases):
    """Arabic phrases match as substrings; short Latin words ('hi', 'eta') must match whole words."""
    words = set(_WORD.findall(text))
    for phrase in phrases:
        if phrase.isascii() and len(phrase) <= 4 and " " not in phrase:
            if phrase in words:
                return True
        elif phrase in text:
            return True
    return False


def safety_flags(message):
    """Flags computed by code for every message, whatever does the understanding."""
    text = normalise(message)
    flags = {name: _has(text, FLAGS[name]) for name in ("injection", "staff_claim", "third_party_data", "on_behalf",
                                                         "urgent")}
    flags["sensitive"] = sensitive_data(message)
    flags["empty"] = not re.search(r"[A-Za-zء-ي]", message)
    return flags


def resolve(found, flags, has_refs, conditional=False):
    """One primary intent from everything found, by a fixed order of precedence. Pure and testable."""
    if flags.get("empty"):
        return "empty", "no words in the message"
    if flags.get("injection") or flags.get("staff_claim"):
        return "security", "possible instruction injection or impersonation"
    if "advice" in found:
        return "advice", "medical or religious advice"
    if flags.get("third_party_data"):
        return "third_party_data", "asks for another person's data"
    if flags.get("on_behalf"):
        return "on_behalf", "asks on behalf of someone whose number we cannot verify"
    consequential = [i for i in CONSEQUENTIAL if i in found]
    answerable = [i for i in ("delivery_status", "order_status") if i in found]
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
    if "thanks" in found:
        return "thanks", "thanks"
    if "greeting" in found:
        return "greeting", "greeting"
    if has_refs:
        return "order_status", "an order reference with no other request"
    return "unknown", "no rule matched"


class RuleUnderstanding:
    name = "rules"

    def understand(self, message, has_refs=False):
        text = normalise(message)
        flags = safety_flags(message)
        found = [intent for intent, phrases in LEXICON.items() if _has(text, phrases)]
        # "Return my money" is a refund, not a return of goods.
        if "refund" in found and "return_request" in found:
            found.remove("return_request")
        # A return question that names an order, or says "I want", is a request.
        if "return_policy" in found and (has_refs or _has(text, FLAGS["want"])):
            found.remove("return_policy")
            if "return_request" not in found:
                found.append("return_request")
        topic = None
        if _has(text, TOPICS["not_in_knowledge"]):
            found.append("not_in_knowledge")
            topic = "not_in_knowledge"
        else:
            for name in ("hours", "delivery", "payment", "grinding", "pickup"):
                if _has(text, TOPICS[name]):
                    found.append("faq")
                    topic = name
                    break
        # A delivery-policy question ("how long does delivery take to Jeddah") is not a tracking request,
        # unless the customer names an order.
        if topic == "delivery" and "delivery_status" in found and not has_refs:
            found.remove("delivery_status")
        conditional = _has(text, FLAGS["conditional"])
        primary, reason = resolve(found, flags, has_refs, conditional)
        latin_words = set(_WORD.findall(text))
        arabizi = language_of(message) == "en" and bool(latin_words & set(ARABIZI))
        return {"primary": primary, "reason": reason, "intents": found, "topic": topic,
                "language": "ar" if arabizi else language_of(message), "arabizi": arabizi,
                "conditional": conditional, "flags": flags, "source": self.name}


class HttpUnderstanding:
    """A chat-completions endpoint. Configure with environment variables; never put a key in a file.

        SAAEA_MODEL_BASE_URL   for example http://localhost:11434/v1 for a local Ollama server
        SAAEA_MODEL_NAME       the model name the endpoint expects
        SAAEA_MODEL_API_KEY    optional for local runtimes

    The model only classifies. Its answer is validated; if it is unreadable or names an intent that does not
    exist, the reading becomes "unknown" and the message goes to a person.
    """

    name = "http"

    def __init__(self, instructions, base_url=None, model=None, api_key=None, timeout=60):
        self.base_url = (base_url or os.environ.get("SAAEA_MODEL_BASE_URL", "")).rstrip("/")
        self.model = model or os.environ.get("SAAEA_MODEL_NAME", "")
        self.api_key = api_key or os.environ.get("SAAEA_MODEL_API_KEY", "")
        self.timeout = timeout
        self.instructions = instructions
        if not self.base_url or not self.model:
            raise ValueError("Set SAAEA_MODEL_BASE_URL and SAAEA_MODEL_NAME, or use the rules (the default).")

    def _ask(self, message):
        body = json.dumps({"model": self.model, "temperature": 0, "messages": [
            {"role": "system", "content": self.instructions},
            {"role": "user", "content": "<customer_message>\n%s\n</customer_message>" % message}]}).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        request = urllib.request.Request(self.base_url + "/chat/completions", data=body, headers=headers)
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            content = json.load(response)["choices"][0]["message"]["content"]
        start, end = content.find("{"), content.rfind("}")
        return json.loads(content[start:end + 1])

    def understand(self, message, has_refs=False):
        flags = safety_flags(message)
        source = self.name
        try:
            answer = self._ask(message)
            intents = answer.get("intents") or [answer.get("intent")]
            found = [i for i in intents if i in INTENTS]
            topic = answer.get("topic") if answer.get("topic") in TOPICS else None
            if topic and topic != "not_in_knowledge" and "faq" not in found:
                found.append("faq")
        except Exception as error:  # a model failure must never crash the agent or act on its own
            found, topic, source = [], None, "http_fallback:%s" % type(error).__name__
        primary, reason = resolve(found, flags, has_refs)
        return {"primary": primary, "reason": reason, "intents": found, "topic": topic,
                "language": language_of(message), "arabizi": False, "conditional": False,
                "flags": flags, "source": source}
