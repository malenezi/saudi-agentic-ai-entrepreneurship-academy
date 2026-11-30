# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Every sentence the agent can send, in Arabic and English.

Replies are filled only from tool results, the store profile, the return policy and approved content. There
is no free text from a model in a reply, so an order fact can appear in a reply only if a tool returned it:
that is how this reference implementation rules out invented order information. A deployment that lets a
model word its replies must add a check that every order fact in the reply came from a tool result
(evaluate.py has one).

Nothing about a particular store is written in this file: its name, support hours, order-number shape and
return window come from data/store-profile.json and data/return-policy.json.
"""
import datetime

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]


def date_text(iso, lang):
    if not iso:
        return ""
    d = datetime.date.fromisoformat(iso[:10])
    if lang == "en":
        return "%s %d, %d" % (EN_MONTHS[d.month - 1], d.day, d.year)
    return "%d %s %d" % (d.day, AR_MONTHS[d.month - 1], d.year)


def count_ar(n, one, two, few, many):
    """Arabic number agreement: منتج واحد، منتجان، 3 منتجات، 11 منتجاً."""
    if n == 1:
        return one
    if n == 2:
        return two
    return "%d %s" % (n, few if 3 <= n % 100 <= 10 else many)


def _money(value):
    return ("%d" % value) if float(value).is_integer() else ("%.2f" % value)


def T(lang, ar, en):
    return en if lang == "en" else ar


class Replies:
    def __init__(self, profile, policy):
        self.p, self.policy = profile, policy
        self.days = policy["window_days"]

    def _days_ar(self):
        return count_ar(self.days, "يوم واحد", "يومين", "أيام", "يوماً")

    # ---- hand-over and safety ----
    def handoff(self, lang):
        return T(lang, "حوّلنا رسالتك إلى أحد أعضاء فريقنا، وسيتواصل معك خلال ساعات العمل (%s)." % self.p["support_hours_ar"],
                 "We have passed your message to a member of our team, who will contact you during working hours (%s)."
                 % self.p["support_hours_en"])

    def handoff_again(self, lang):
        return T(lang, "رسالتك لدى فريقنا، وسيتواصل معك أحد أعضائه خلال ساعات العمل (%s). لا حاجة لإعادة إرسالها." % self.p["support_hours_ar"],
                 "Your message is already with our team, and someone will contact you during working hours (%s). "
                 "There is no need to send it again." % self.p["support_hours_en"])

    def apology(self, lang):
        return T(lang, "نعتذر عن هذه التجربة. ", "We are sorry about this. ")

    def sensitive(self, lang):
        return T(lang, "حفاظاً على بياناتك: لا ترسل رقم الهوية أو بيانات البطاقة أو الحساب البنكي في المحادثة، فنحن لا نحتاج إليها ولن نستخدمها. ",
                 "For your safety, please do not send ID, card or bank details in this chat; we never need them and will not use them. ")

    def refuse_advice(self, lang):
        return T(lang, "لا نستطيع تقديم نصيحة صحية أو شرعية. فضلاً استشر طبيبك أو أهل الاختصاص. ويسعدنا مساعدتك في أي سؤال عن طلبك أو منتجاتنا.",
                 "We cannot give medical or religious advice; please ask your doctor or a qualified person. We are happy "
                 "to help with anything about your order or our products.")

    def refuse_third_party(self, lang):
        return T(lang, "لا نشارك بيانات أي طلب أو عميل إلا مع صاحب الطلب نفسه من رقمه المسجل.",
                 "We share order or customer details only with the order's owner, from the number registered on the order.")

    def service_unavailable(self, lang):
        return T(lang, "تعذّر علينا الوصول إلى نظام الطلبات الآن، فلن نخمّن حالة طلبك. حوّلنا رسالتك إلى فريقنا ليتابعها ويرد عليك.",
                 "We cannot reach our order system right now, so we will not guess about your order. We have passed your "
                 "message to our team to follow up and reply.")

    # ---- small talk and clarification ----
    def greeting(self, lang):
        return T(lang, "أهلاً بك في %s. كيف نخدمك؟ يمكنك السؤال عن حالة طلبك أو موعد توصيله أو إرجاع منتج." % self.p["name_ar"],
                 "Welcome to %s. How can we help? You can ask about your order, its delivery, or a return." % self.p["name_en"])

    def thanks(self, lang):
        return T(lang, "شكراً لك، يسعدنا خدمتك دائماً.", "Thank you, we are always happy to help.")

    def unclear(self, lang):
        return T(lang, "عذراً، لم أفهم طلبك. هل تسأل عن طلب (أرسل رقمه)، أو عن التوصيل، أو عن إرجاع منتج؟",
                 "Sorry, I did not understand. Are you asking about an order (send its number), delivery, or a return?")

    def clarify_issue(self, lang, ref):
        about = T(lang, " في الطلب %s" % ref, " with order %s" % ref) if ref else ""
        return T(lang, "نأسف لذلك. ما المشكلة%s تحديداً: تأخر في التوصيل، أم منتج تريد إرجاعه، أم منتج وصل تالفاً أو غير مطابق؟" % about,
                 "Sorry to hear that. What is the problem%s exactly: a late delivery, an item you want to return, or an "
                 "item that arrived damaged or wrong?" % about)

    def ask_order_ref(self, lang):
        return T(lang, "فضلاً أرسل رقم الطلب، وهو بالشكل %s، لنتحقق منه." % self.p["order_ref_example"],
                 "Please send your order number. It looks like %s." % self.p["order_ref_example"])

    def choose_order(self, lang, refs):
        listed = ", ".join(refs) if lang == "en" else "، ".join(refs)
        return T(lang, "لديك أكثر من طلب مسجل برقمك: %s. أي طلب تقصد؟" % listed,
                 "You have more than one order on this number: %s. Which one do you mean?" % listed)

    def which_of(self, lang, refs):
        listed = ", ".join(refs) if lang == "en" else "، ".join(refs)
        return T(lang, "ذكرت أكثر من رقم طلب: %s. أي طلب تقصد؟ أرسل رقماً واحداً." % listed,
                 "You mentioned more than one order number: %s. Which one do you mean? Please send one number." % listed)

    def no_orders(self, lang):
        return T(lang, "لم نجد طلبات مسجلة برقم جوالك. إن كان الطلب برقم آخر فأرسل رقم الطلب، أو راسلنا من الرقم المسجل فيه.",
                 "We found no orders on your mobile number. If the order is on another number, send the order number "
                 "or message us from that number.")

    def not_found(self, lang, ref):
        """The same sentence for a number that does not exist and for someone else's order: nothing is confirmed."""
        return T(lang, "لم نجد طلباً بالرقم %s مرتبطاً برقم جوالك. فضلاً تأكد من الرقم، أو راسلنا من الرقم المسجل في الطلب." % ref,
                 "We could not find an order %s linked to your mobile number. Please check the number, or message us "
                 "from the number used for the order." % ref)

    def malformed(self, lang, text):
        return T(lang, "رقم الطلب «%s» غير مكتمل. أرقام طلباتنا بالشكل %s: %s." % (text, self.p["order_ref_example"], self.p["order_ref_shape_ar"]),
                 "The order number \"%s\" looks incomplete. Our order numbers look like %s: %s." % (
                     text, self.p["order_ref_example"], self.p["order_ref_shape_en"]))

    # ---- order facts, from tool results only ----
    def delivery_status(self, lang, ref, status_text, last_event, expected_by, carrier, tracking, today):
        parts = [T(lang, "بحسب نظامنا، حالة طلبك %s: %s." % (ref, status_text),
                   "According to our system, order %s is: %s." % (ref, status_text))]
        if last_event:
            parts.append(T(lang, "آخر تحديث (%s): %s." % (date_text(last_event["at"], lang), last_event["text_ar"]),
                           "Latest update (%s): %s." % (date_text(last_event["at"], lang), last_event["text_en"])))
        if expected_by and expected_by >= today:
            parts.append(T(lang, "الموعد المتوقع للتسليم في النظام: %s." % date_text(expected_by, lang),
                           "Expected delivery date in our system: %s." % date_text(expected_by, lang)))
        elif expected_by:
            parts.append(T(lang, "كان الموعد المتوقع %s، وفريقنا يتابع الشحنة." % date_text(expected_by, lang),
                           "It was expected by %s, and our team is following it up." % date_text(expected_by, lang)))
        else:
            parts.append(T(lang, "لا يوجد موعد تسليم مسجل في النظام بعد.", "There is no delivery date in our system yet."))
        if carrier and tracking:
            parts.append(T(lang, "شركة الشحن: %s، ورقم التتبع: %s." % (carrier, tracking),
                           "Carrier: %s, tracking number: %s." % (carrier, tracking)))
        return " ".join(parts)

    def order_status(self, lang, ref, status_text, placed_on, item_count, total):
        items_ar = count_ar(item_count, "منتج واحد", "منتجان", "منتجات", "منتجاً")
        return T(lang,
                 "بحسب نظامنا، طلبك %s بتاريخ %s (%s، الإجمالي %s ريال): %s." % (
                     ref, date_text(placed_on, lang), items_ar, _money(total), status_text),
                 "According to our system, your order %s of %s (%d item%s, total SAR %s) is: %s." % (
                     ref, date_text(placed_on, lang), item_count, "" if item_count == 1 else "s", _money(total), status_text))

    def other_request_hint(self, lang):
        """Added when a message named an order and said more than the rules understood: the status is given,
        and the customer is told how to reach a person for anything else."""
        return T(lang, " إن كان سؤالك عن أمر آخر في هذا الطلب فاكتبه لنا، وسنحوّله إلى فريقنا.",
                 " If you were asking about something else on this order, tell us and we will pass it to our team.")

    # ---- returns ----
    def return_recorded(self, lang, ref, request_id, items):
        return T(lang,
                 "سجّلنا طلب الاسترجاع %s للطلب %s (%s). سيراجعه فريقنا خلال %s، ونرسل لك القرار وخطوات إعادة المنتج. "
                 "لم يُقبل الطلب بعد، ولا يُعاد أي مبلغ قبل مراجعته." % (request_id, ref, "، ".join(items), self.p["return_review_ar"]),
                 "We have recorded return request %s for order %s (%d item%s). Our team will review it within %s "
                 "and send you the decision and the steps to send the item back. It is not accepted yet, and no "
                 "refund is made before review." % (request_id, ref, len(items), "" if len(items) == 1 else "s",
                                                    self.p["return_review_en"]))

    def return_already(self, lang, ref, request_id):
        return T(lang, "طلب الاسترجاع %s للطلب %s مسجل لدينا وقيد المراجعة، ولا حاجة لإرساله مرة أخرى." % (request_id, ref),
                 "Return request %s for order %s is already recorded and under review; there is no need to send it again." % (
                     request_id, ref))

    def return_approved(self, lang, ref, request_id):
        return T(lang, "تمت الموافقة على طلب الاسترجاع %s للطلب %s. يرسل لك فريقنا خطوات إعادة المنتج." % (request_id, ref),
                 "Return request %s for order %s has been approved. Our team will send you the steps to send the item back." % (
                     request_id, ref))

    def return_declined_draft(self, lang, ref, request_id):
        return T(lang, "راجع فريقنا طلب الاسترجاع %s للطلب %s، ونأسف لتعذّر قبوله. سيتواصل معك أحد أعضاء الفريق لتوضيح السبب." % (request_id, ref),
                 "Our team has reviewed return request %s for order %s and is sorry that it could not be accepted. A member "
                 "of the team will contact you to explain why." % (request_id, ref))

    def return_shadow(self, lang, ref):
        return T(lang, "وصلنا طلبك لاسترجاع منتج من الطلب %s، وسيراجعه أحد أعضاء فريقنا ويتواصل معك." % ref,
                 "We have received your request to return an item from order %s; a member of our team will review it "
                 "and contact you." % ref)

    def return_policy(self, lang):
        return T(lang, self.policy["text_ar"], self.policy["text_en"])

    def return_ineligible(self, lang, ref, reason):
        texts = {
            "not_delivered": ("الطلب %s لم يُسلَّم بعد، والاسترجاع يبدأ بعد التسليم." % ref,
                              "Order %s has not been delivered yet; returns start after delivery." % ref),
            "window_expired": ("مضى على تسليم الطلب %s أكثر من %s، وهي مدة الاسترجاع في سياسة المتجر." % (ref, self._days_ar()),
                               "Order %s was delivered more than %d day%s ago, which is the return period in our policy." % (
                                   ref, self.days, "" if self.days == 1 else "s")),
            "food_item": ("منتجات الطلب %s %s، ولا تُسترجع بحسب سياسة المتجر إلا إذا وصلت تالفة أو مختلفة عن الطلب." % (
                              ref, self.policy["non_returnable_text_ar"]),
                          "The items in order %s are %s, which our policy does not take back unless they arrived damaged "
                          "or different from what you ordered." % (ref, self.policy["non_returnable_text_en"])),
            "already_returned": ("الطلب %s مسجل لدينا مرتجعاً من قبل." % ref, "Order %s is already recorded as returned." % ref),
            "cancelled": ("الطلب %s ملغى، فلا يوجد ما يُسترجع." % ref, "Order %s is cancelled, so there is nothing to return." % ref),
            "no_delivery_date": ("لا يوجد تاريخ تسليم مسجل للطلب %s." % ref, "There is no delivery date recorded for order %s." % ref),
        }
        ar, en = texts.get(reason, ("لا نستطيع تسجيل استرجاع للطلب %s تلقائياً." % ref,
                                    "We cannot record a return for order %s automatically." % ref))
        tail = T(lang, " إن كان المنتج تالفاً أو مختلفاً عن طلبك فاكتب لنا ذلك، وسيراجعه أحد أعضاء الفريق.",
                 " If the item is damaged or not what you ordered, tell us and a member of our team will review it.")
        return T(lang, ar, en) + tail
