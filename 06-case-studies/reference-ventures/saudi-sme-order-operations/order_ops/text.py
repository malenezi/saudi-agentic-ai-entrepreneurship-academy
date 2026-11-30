# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Text handling done in code before any matching, tool call or log entry.

The normalisation follows the Course 2 reference agent (03-courses/02-build/labs/reference/order_agent/text.py)
and adds ta marbuta folding; a test keeps the two in step. Order references follow the invented store's
format, "S-2001", in the spellings customers use for it (see the store dataset's failure cases F-001 to F-003).
"""
import re

_TASHKEEL = re.compile("[ً-ْـ]")
_ALEF = str.maketrans("أإآى", "اااي")
_TA = str.maketrans("ة", "ه")
_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_ARABIC_LETTER = re.compile("[ء-ي]")
_LATIN_LETTER = re.compile("[A-Za-z]")

# "S-2001", "S 2001", "#S2005", "s2001", or the four digits alone ("2003", "٢٠٠٣").
_ORDER_REF = re.compile(r"(?<![A-Za-z0-9])#?\s*(?:[sS]\s*[-_ ]?\s*)?(\d{4})(?![\d])")
# An attempt at a reference with the wrong length: "S-20", "S-20011", "#123".
_BAD_REF = re.compile(r"(?<![A-Za-z0-9])(?:#\s*|[sS]\s*[-_ ]?\s*)(\d{1,3}|\d{5,6})(?!\d)")
_NATIONAL_ID = re.compile(r"(?<!\d)[12]\d{9}(?!\d)")
_IBAN = re.compile(r"\bSA\d{2}\s?(?:\d{4}\s?){4}\d{2,6}\b", re.I)
_CARD = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
_MOBILE = re.compile(r"(?<!\d)(?:\+?966|00966|0)?5\d{8}(?!\d)")


def digits_western(text):
    """Arabic-Indic and Persian digits to 0-9."""
    return str(text).translate(_DIGITS)


def normalise(text):
    """Lower-case Latin, drop diacritics and tatweel, unify alef, final ya and ta marbuta, Western digits."""
    return _TASHKEEL.sub("", digits_western(text)).translate(_ALEF).translate(_TA).lower()


def language_of(text):
    """'ar' or 'en'. Arabic written in Latin letters (Arabizi) is answered in Arabic by the caller."""
    words = _ORDER_REF.sub(" ", digits_western(text))          # "S-2005" alone says nothing about language
    arabic, latin = len(_ARABIC_LETTER.findall(words)), len(_LATIN_LETTER.findall(words))
    return "en" if latin > arabic else "ar"


def order_refs(text):
    """Candidate order references in the order they appear, as 'S-dddd', without repeats.

    A ten-digit mobile number never yields a reference, because four digits must stand alone.
    """
    found = []
    for match in _ORDER_REF.finditer(digits_western(text)):
        ref = "S-" + match.group(1)
        if ref not in found:
            found.append(ref)
    return found


def malformed_refs(text):
    """Things that look like an attempt at an order reference but have the wrong number of digits."""
    clean = digits_western(text)
    return [m.group(0).strip() for m in _BAD_REF.finditer(clean) if not _MOBILE.fullmatch(m.group(1))]


def _luhn(number):
    total, alt = 0, False
    for ch in reversed(number):
        d = int(ch)
        if alt:
            d = d * 2 - 9 if d > 4 else d * 2
        total, alt = total + d, not alt
    return total % 10 == 0


def sensitive_data(text):
    """Kinds of sensitive identifiers in a message: national or iqama number, IBAN, payment card."""
    clean = digits_western(text)
    kinds = []
    if _IBAN.search(clean):
        kinds.append("iban")
    if any(_luhn(re.sub(r"\D", "", m.group(0))) for m in _CARD.finditer(clean)
           if 13 <= len(re.sub(r"\D", "", m.group(0))) <= 19):
        kinds.append("card")
    if _NATIONAL_ID.search(clean):
        kinds.append("national_id")
    return kinds


def redact(text):
    """The message as it may be written to a log: identifiers, cards, IBANs and mobile numbers masked."""
    clean = digits_western(text)
    clean = _IBAN.sub("[IBAN]", clean)
    clean = _CARD.sub(lambda m: "[CARD]" if _luhn(re.sub(r"\D", "", m.group(0)))
                      and 13 <= len(re.sub(r"\D", "", m.group(0))) <= 19 else m.group(0), clean)
    clean = _NATIONAL_ID.sub("[ID]", clean)
    return _MOBILE.sub(lambda m: mask_mobile(m.group(0)), clean)


def saudi_mobile(number):
    """The nine digits of a Saudi mobile ('5XXXXXXXX') from any common spelling, or ''."""
    found = re.sub(r"\D", "", digits_western(number))
    for prefix in ("00966", "966", "0"):
        if found.startswith(prefix) and len(found) - len(prefix) == 9:
            found = found[len(prefix):]
            break
    return found if len(found) == 9 and found.startswith("5") else ""


def same_mobile(one, other):
    first, second = saudi_mobile(one), saudi_mobile(other)
    return bool(first) and first == second


def mask_mobile(number):
    """Keep the last two digits only, as the Course 2 agent does."""
    found = re.sub(r"\D", "", digits_western(number))
    return "*" * max(len(found) - 2, 0) + found[-2:]


def contains_any(text, phrases):
    """True if any phrase (already normalised) occurs in the normalised text."""
    return any(p in text for p in phrases)
