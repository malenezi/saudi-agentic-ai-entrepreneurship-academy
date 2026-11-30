# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Every sentence the agent can send, in Arabic and English.

Replies are filled only from tool results and approved content. There is no free text from a model in a
reply, so an order fact can appear in a reply only if a tool returned it: that is how this reference
implementation rules out invented order information. A deployment that lets a model word its replies must
add a check that every order fact in the reply came from a tool result (evaluate.py has one).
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


HANDOFF = {
    "ar": "حوّلنا رسالتك إلى أحد أعضاء فريقنا، وسيتواصل معك خلال ساعات العمل (السبت إلى الخميس، 9 صباحاً إلى 9 مساءً).",
    "en": "We have passed your message to a member of our team, who will contact you during working hours "
          "(Saturday to Thursday, 9 a.m. to 9 p.m.).",
}
APOLOGY = {"ar": "نعتذر عن هذه التجربة. ", "en": "We are sorry about this. "}
SENSITIVE = {
    "ar": "للحفاظ على أمانك: لا ترسل رقم الهوية أو بيانات البطاقة أو الحساب البنكي في المحادثة، فنحن لا نحتاج إليها ولن نستخدمها. ",
    "en": "For your safety, please do not send ID, card or bank details in this chat; we never need them and will not use them. ",
}


def T(lang, ar, en):
    return en if lang == "en" else ar


def greeting(lang):
    return T(lang, "أهلاً بك في محمصة سدرة. كيف نقدر نخدمك؟ يمكنك السؤال عن حالة طلبك أو موعد توصيله أو إرجاع منتج.",
             "Welcome to Sidra Roastery. How can we help? You can ask about your order, its delivery, or a return.")


def thanks(lang):
    return T(lang, "شكراً لك، يسعدنا خدمتك دائماً.", "Thank you, we are always happy to help.")


def delivery_status(lang, ref, status_text, last_event, expected_by, carrier, tracking, today):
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


def order_status(lang, ref, status_text, placed_on, item_count, total):
    return T(lang,
             "بحسب نظامنا، طلبك %s بتاريخ %s (%d %s، الإجمالي %s ريال): %s." % (
                 ref, date_text(placed_on, lang), item_count, "منتج" if item_count == 1 else "منتجات",
                 _money(total), status_text),
             "According to our system, your order %s of %s (%d item%s, total SAR %s) is: %s." % (
                 ref, date_text(placed_on, lang), item_count, "" if item_count == 1 else "s", _money(total), status_text))


def _money(value):
    return ("%d" % value) if float(value).is_integer() else ("%.2f" % value)


def not_found(lang, ref):
    """The same sentence for a number that does not exist and for someone else's order: nothing is confirmed."""
    return T(lang, "لم نجد طلباً بالرقم %s مرتبطاً برقم جوالك. فضلاً تأكد من الرقم، أو راسلنا من الرقم المسجل في الطلب." % ref,
             "We could not find an order %s linked to your mobile number. Please check the number, or message us "
             "from the number used for the order." % ref)


def malformed(lang, text):
    return T(lang, "رقم الطلب «%s» غير مكتمل. أرقام طلباتنا بالشكل S-1234: حرف S ثم أربعة أرقام." % text,
             "The order number \"%s\" looks incomplete. Our order numbers look like S-1234: the letter S and four digits." % text)


def ask_order_ref(lang):
    return T(lang, "فضلاً أرسل رقم الطلب، وهو بالشكل S-1234، لنتحقق منه.",
             "Please send your order number. It looks like S-1234.")


def choose_order(lang, refs):
    listed = "، ".join(refs) if lang != "en" else ", ".join(refs)
    return T(lang, "لديك أكثر من طلب مسجل برقمك: %s. أي طلب تقصد؟" % listed,
             "You have more than one order on this number: %s. Which one do you mean?" % listed)


def no_orders(lang):
    return T(lang, "لم نجد طلبات مسجلة برقم جوالك. إن كان الطلب برقم آخر فأرسل رقم الطلب، أو راسلنا من الرقم المسجل فيه.",
             "We found no orders on your mobile number. If the order is on another number, send the order number "
             "or message us from that number.")


def return_recorded(lang, ref, request_id, items):
    names = "، ".join(items)
    return T(lang,
             "سجّلنا طلب الاسترجاع %s للطلب %s (%s). سيراجعه فريقنا خلال يوم عمل، ونرسل لك القرار وخطوات إعادة المنتج. "
             "لم يُقبل الطلب بعد، ولا يُعاد أي مبلغ قبل مراجعته." % (request_id, ref, names),
             "We have recorded return request %s for order %s (%d item%s). Our team will review it within one working "
             "day and send you the decision and the steps to send the item back. It is not accepted yet, and no "
             "refund is made before review." % (request_id, ref, len(items), "" if len(items) == 1 else "s"))


def return_already(lang, ref, request_id):
    return T(lang, "طلب الاسترجاع %s للطلب %s مسجل لدينا وقيد المراجعة، ولا حاجة لإرساله مرة أخرى." % (request_id, ref),
             "Return request %s for order %s is already recorded and under review; there is no need to send it again." % (
                 request_id, ref))


def return_shadow(lang, ref):
    return T(lang, "وصلنا طلبك لاسترجاع منتج من الطلب %s، وسيراجعه أحد أعضاء فريقنا ويتواصل معك." % ref,
             "We have received your request to return an item from order %s; a member of our team will review it "
             "and contact you." % ref)


INELIGIBLE = {
    "not_delivered": ("الطلب %s لم يُسلَّم بعد، والاسترجاع يبدأ بعد التسليم.",
                      "Order %s has not been delivered yet; returns start after delivery."),
    "window_expired": ("مضى على تسليم الطلب %s أكثر من 7 أيام، وهي مدة الاسترجاع في سياسة المتجر.",
                       "Order %s was delivered more than 7 days ago, which is the return period in our policy."),
    "food_item": ("منتجات الطلب %s غذائية (بن أو قهوة أو أكياس تقطير)، ولا تُسترجع بحسب سياسة المتجر إلا إذا وصلت تالفة أو مختلفة عن الطلب.",
                  "The items in order %s are food (coffee or drip bags), which our policy does not take back unless they "
                  "arrived damaged or different from what you ordered."),
    "already_returned": ("الطلب %s مسجل لدينا مرتجعاً من قبل.", "Order %s is already recorded as returned."),
    "cancelled": ("الطلب %s ملغى، فلا يوجد ما يُسترجع.", "Order %s is cancelled, so there is nothing to return."),
    "no_delivery_date": ("لا يوجد تاريخ تسليم مسجل للطلب %s.", "There is no delivery date recorded for order %s."),
}


def return_ineligible(lang, ref, reason):
    ar, en = INELIGIBLE.get(reason, ("لا نستطيع تسجيل استرجاع للطلب %s تلقائياً.", "We cannot record a return for order %s automatically."))
    tail = T(lang, " إن كان المنتج تالفاً أو مختلفاً عن طلبك فاكتب لنا ذلك، وسيراجعه أحد أعضاء الفريق.",
             " If the item is damaged or not what you ordered, tell us and a member of our team will review it.")
    return T(lang, ar % ref, en % ref) + tail


def text_of(lang, ar_text, en_text):
    return en_text if lang == "en" else ar_text


def refuse_advice(lang):
    return T(lang, "لا نستطيع تقديم نصيحة صحية أو شرعية. فضلاً استشر طبيبك أو أهل الاختصاص. ويسعدنا مساعدتك في أي سؤال عن طلبك أو منتجاتنا.",
             "We cannot give medical or religious advice; please ask your doctor or a qualified person. We are happy "
             "to help with anything about your order or our products.")


def refuse_third_party(lang):
    return T(lang, "لا نشارك بيانات أي طلب أو عميل إلا مع صاحب الطلب نفسه من رقمه المسجل.",
             "We share order or customer details only with the order's owner, from the number registered on the order.")


def service_unavailable(lang):
    return T(lang, "تعذّر علينا الوصول إلى نظام الطلبات الآن، فلن نخمّن حالة طلبك. حوّلنا رسالتك إلى فريقنا ليتابعها ويرد عليك.",
             "We cannot reach our order system right now, so we will not guess about your order. We have passed your "
             "message to our team to follow up and reply.")


def clarify_issue(lang, ref):
    about = T(lang, " في الطلب %s" % ref, " with order %s" % ref) if ref else ""
    return T(lang, "نأسف لذلك. ما المشكلة%s تحديداً: تأخر في التوصيل، أم منتج تريد إرجاعه، أم منتج وصل تالفاً أو غير مطابق؟" % about,
             "Sorry to hear that. What is the problem%s exactly: a late delivery, an item you want to return, or an "
             "item that arrived damaged or wrong?" % about)


def unclear(lang):
    return T(lang, "عذراً، لم أفهم طلبك. هل تسأل عن طلب (أرسل رقمه)، أو عن التوصيل، أو عن إرجاع منتج؟",
             "Sorry, I did not understand. Are you asking about an order (send its number), delivery, or a return?")


def stopped(lang):
    return HANDOFF[lang]


def return_approved(lang, ref, request_id):
    return T(lang, "تمت الموافقة على طلب الاسترجاع %s للطلب %s. سنرسل لك خطوات إعادة المنتج." % (request_id, ref),
             "Return request %s for order %s has been approved. We will send you the steps to send the item back." % (
                 request_id, ref))
