# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Text handling done in code before any matching, tool call or log entry.

The normalisation follows the Course 2 reference agent (03-courses/02-build/labs/reference/order_agent/text.py)
and adds Unicode compatibility folding, removal of invisible and direction-control characters, and ta marbuta
folding; a test keeps the shared part in step. Order references follow the invented store's format, "S-2001",
in the spellings customers use for it (see the store dataset's failure cases F-001 to F-003). A store with
another format changes ORDER_REF_FORMAT and the patterns below, and the order_ref pattern in policy.ARG_SCHEMAS.
"""
import re
import unicodedata

ORDER_REF_FORMAT = "S-%s"
_TASHKEEL = re.compile("[ً-ْـ]")
_FOLD = str.maketrans("أإآىیکة", "اااييكه")      # alef forms, final ya, Persian ya and kaf, ta marbuta
_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
# Zero-width and direction-control characters: invisible to a reader, able to hide or reorder text.
_INVISIBLE = re.compile("[​-‏‪-‮⁠-⁩﻿­]")
_CONTROL = re.compile("[\x00-\x08\x0b-\x1f\x7f]")
_ARABIC_LETTER = re.compile("[ء-ي]")
_LATIN_LETTER = re.compile("[A-Za-z]")
_WORDLIKE = re.compile("[A-Za-z0-9ء-ي]")

# Written as an order reference: "S-2001", "S2001", "s_2001", "S 2001" (capital S only before a space,
# so that "it's 2026" is not one), "#S2005", "#2005".
_EXPLICIT_REF = re.compile(r"(?<![A-Za-z0-9'’])(?:#\s?[sS]?[-_]?|[sS][-_]?|S\s)([0-9]{4})(?![0-9])")
# Four digits right after a word that says "order" or "number": "طلبي رقم 2003", "order 2001".
_CONTEXT_REF = re.compile(
    r"(?:(?<![ء-ي])(?:[وفبل]|ال|لل|بال)?(?:طلب|رقم|اوردر)[ء-ي]{0,4}|\border|\bnumber|\bno\.?)"
    r"\s*[:#]?\s*([0-9]{4})(?![0-9])", re.I)
_BARE_REF = re.compile(r"(?<![A-Za-z0-9])([0-9]{4})(?![0-9])")
_BAD_REF = re.compile(r"(?<![A-Za-z0-9'’])(?:#\s?[sS]?[-_]?|[sS][-_]?|S\s)([0-9]{1,3}|[0-9]{5,6})(?![0-9])")

_IBAN = re.compile(r"\bSA[0-9]{2}(?:[ -]?[0-9]){18,22}\b", re.I)
_MOBILE = re.compile(r"(?<![0-9])(?:\+|00)?(?:966[ -]?|0)?5(?:[ -]?[0-9]){8}(?![0-9])")
_LONG_NUMBER = re.compile(r"(?<![0-9])[0-9](?:[ -]?[0-9]){12,18}(?![0-9])")     # 13 to 19 digits: a payment card, or like one
_NATIONAL_ID = re.compile(r"(?<![0-9])[12][0-9]{9}(?![0-9])")


def clean(text):
    """Compatibility-fold (full-width digits, presentation forms), drop invisible and control characters."""
    text = unicodedata.normalize("NFKC", str(text))
    return _CONTROL.sub(" ", _INVISIBLE.sub("", text))


def digits_western(text):
    """Arabic-Indic and Persian digits to 0-9. Done in code, never left to a model."""
    return clean(text).translate(_DIGITS)


def normalise(text):
    """Lower-case Latin; drop diacritics and tatweel; unify alef, ya, kaf and ta marbuta; Western digits;
    single spaces."""
    return " ".join(_TASHKEEL.sub("", digits_western(text)).translate(_FOLD).lower().split())


def language_of(text):
    """'ar' or 'en'. Arabic written in Latin letters (Arabizi) is answered in Arabic by the caller."""
    words = _EXPLICIT_REF.sub(" ", digits_western(text))          # an order number alone says nothing about language
    arabic, latin = len(_ARABIC_LETTER.findall(words)), len(_LATIN_LETTER.findall(words))
    return "en" if latin > arabic else "ar"


def has_words(text):
    """False for a message with no letter and no digit ("؟؟؟", an emoji, nothing)."""
    return bool(_WORDLIKE.search(digits_western(text)))


def order_refs(text, allow_bare=False):
    """Order references in the order they appear, as 'S-dddd', without repeats.

    A four-digit number counts when it is written as a reference ("S-2001", "#2001"), when it follows a word
    for order or number ("طلبي رقم ٢٠٠٣"), or when the message is nothing but the number. Other four-digit
    numbers (a year, a price, part of a phone or card number) do not, unless `allow_bare` is set, which the
    agent does only when it has just asked the customer for an order number.

    Pass text through redact() first, as the agent does, so that card, IBAN, identity and mobile digits are
    masked before this function sees them.
    """
    western = _TASHKEEL.sub("", digits_western(text)).translate(_FOLD)      # case kept: "S 2001" needs its capital
    found = []
    for pattern in (_EXPLICIT_REF, _CONTEXT_REF):
        found += [(m.start(1), m.group(1)) for m in pattern.finditer(western)]
    only = re.sub(r"[^0-9A-Za-zء-ي]+", "", western)
    if allow_bare or re.fullmatch(r"[0-9]{4}", only):
        found += [(m.start(1), m.group(1)) for m in _BARE_REF.finditer(western)]
    refs = []
    for _, number in sorted(found):
        ref = ORDER_REF_FORMAT % number
        if ref not in refs:
            refs.append(ref)
    return refs


def malformed_refs(text):
    """Attempts at an order reference with the wrong number of digits: "S-20", "#123456"."""
    return [m.group(0).strip() for m in _BAD_REF.finditer(digits_western(text))]


def sensitive_data(text):
    """Kinds of sensitive identifiers in a message: IBAN, payment-card-like number, national or iqama number."""
    western = _MOBILE.sub(" ", _IBAN.sub(" [IBAN] ", digits_western(text)))
    kinds = ["iban"] if "[IBAN]" in western else []
    if _LONG_NUMBER.search(western):
        kinds.append("card")
    if _NATIONAL_ID.search(_LONG_NUMBER.sub(" ", western)):
        kinds.append("national_id")
    return kinds


def redact(text, limit=None):
    """The message as it may be logged, shown to staff or searched for order numbers.

    Masks IBANs, mobile numbers (keeping two digits), any run of 13 to 19 digits whether or not it passes a card
    check, and ten-digit identity numbers; removes invisible and direction-control characters; cuts to `limit`.
    It does not find names or addresses: redacted text is not anonymous text.
    """
    western = digits_western(text)
    western = _IBAN.sub("[IBAN]", western)
    western = _MOBILE.sub(lambda m: "[MOBILE *%s]" % mask_mobile(m.group(0))[-2:], western)
    western = _LONG_NUMBER.sub("[CARD]", western)
    western = _NATIONAL_ID.sub("[ID]", western)
    if limit is not None and len(western) > limit:
        western = western[:limit] + "…[+%d]" % (len(western) - limit)
    return western


def saudi_mobile(number):
    """The nine digits of a Saudi mobile ('5XXXXXXXX') from any common spelling, or ''."""
    found = re.sub(r"[^0-9]", "", digits_western(number))
    for prefix in ("00966", "966", "0"):
        if found.startswith(prefix) and len(found) - len(prefix) == 9:
            found = found[len(prefix):]
            break
    return found if len(found) == 9 and found.startswith("5") else ""


def mask_mobile(number):
    """Keep the last two digits only, as the Course 2 agent does."""
    found = re.sub(r"[^0-9]", "", digits_western(number))
    return "*" * max(len(found) - 2, 0) + found[-2:]
