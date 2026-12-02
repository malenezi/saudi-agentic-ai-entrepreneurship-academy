#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Validator for the Opportunity Exchange registry. Standard library only.

    python3 tools/check_opportunities.py            # check records/ and examples/
    python3 tools/check_opportunities.py --summary  # counts by status and class

One JSON file per opportunity in `opportunities/records/`, named `<id>.json`.
The repository is public, so this tool refuses what must never be in it: a
confidential record, a contact detail, a long digit run (phone, registration
or account number), an exact SAR amount in an anonymized record, a record with
no written consent, and a status that skipped a step or lacks its evidence.

To also reject specific business names, point SAAEA_OPP_DENYLIST at a text
file (one name per line) kept OUTSIDE the repository. Exit code 1 on any problem.
"""

import collections
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "opportunities")

STATUSES = ["SUBMITTED", "SCREENING", "VALIDATED", "AVAILABLE", "MATCHED",
            "IN_DEVELOPMENT", "PILOTING", "RESOLVED", "REJECTED", "WITHDRAWN", "ARCHIVED"]
TRANSITIONS = {
    "SUBMITTED": {"SCREENING", "REJECTED", "WITHDRAWN"},
    "SCREENING": {"VALIDATED", "REJECTED", "WITHDRAWN"},
    "VALIDATED": {"AVAILABLE", "WITHDRAWN", "ARCHIVED"},
    "AVAILABLE": {"MATCHED", "WITHDRAWN", "ARCHIVED"},
    "MATCHED": {"IN_DEVELOPMENT", "AVAILABLE", "WITHDRAWN"},
    "IN_DEVELOPMENT": {"PILOTING", "WITHDRAWN", "ARCHIVED"},
    "PILOTING": {"RESOLVED", "WITHDRAWN", "ARCHIVED"},
    "RESOLVED": {"ARCHIVED"},
    "REJECTED": {"ARCHIVED"},
    "WITHDRAWN": {"ARCHIVED"},
    "ARCHIVED": set(),
}
VALIDATED_PLUS = {"VALIDATED", "AVAILABLE", "MATCHED", "IN_DEVELOPMENT", "PILOTING", "RESOLVED"}
MATCHED_PLUS = {"MATCHED", "IN_DEVELOPMENT", "PILOTING", "RESOLVED"}
CLASSES = ["public", "anonymized", "confidential-pointer"]
BANDS = ["under-5k", "5k-25k", "25k-100k", "over-100k"]  # SAR per month
FREQUENCY_UNITS = ["per-day", "per-week", "per-month"]
AVAILABILITY = ["none", "limited", "available"]
SENSITIVITY = ["public", "internal", "personal", "sensitive-personal"]
EVIDENCE_KINDS = ["interview", "observation", "document", "measurement"]

TEXT_FIELDS = ["industry", "business_function", "problem", "current_process", "limitations",
               "agentic_application", "human_oversight", "security_regulatory", "buyer", "pilot_scope"]
FIELDS = (["schema_version", "id", "classification", "status", "status_history", "consent",
           "frequency", "impact", "integrations", "data", "validation", "synthetic"] + TEXT_FIELDS)
POINTER_FIELDS = ["schema_version", "id", "classification", "status", "status_history", "consent",
                  "industry", "available_under_agreement"]
TOMBSTONE_FIELDS = ["schema_version", "id", "status", "status_history"]

MAX_TEXT = 1500
ID_RE = re.compile(r"^OPP-(\d{4}-\d{3}|EXAMPLE-\d{3})$")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
IBAN_RE = re.compile(r"\bSA\d{2}[0-9A-Z]{18,22}\b", re.I)
AMOUNT_RE = re.compile(r"\d[\d,.]*\s*(?:SAR|SR|ريال|ر\.س|riyal)|(?:SAR|SR)\s*\d", re.I)
URL_RE = re.compile(r"https?://|www\.", re.I)
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def is_date(value):
    try:
        datetime.date.fromisoformat(value)
        return isinstance(value, str) and len(value) == 10
    except (TypeError, ValueError):
        return False


def load_denylist():
    path = os.environ.get("SAAEA_OPP_DENYLIST")
    if not path:
        return []
    with open(path, encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip() and not line.startswith("#")]


def privacy_problems(record, denylist):
    found = []
    for text in strings(record):
        flat = re.sub(r"(?<=\d)[ \-](?=\d)", "", text.translate(DIGITS))
        if EMAIL_RE.search(text):
            found.append("contains an email address")
        if re.search(r"\d{9,}", flat):
            found.append("contains a digit run of nine or more (phone, registration or account number?)")
        if IBAN_RE.search(flat):
            found.append("contains what looks like an IBAN")
        for name in denylist:
            if name in text.lower():
                found.append("contains a name on the private denylist")
    return sorted(set(found))


def check_history(record, problems):
    history = record.get("status_history")
    if not isinstance(history, list) or not history:
        problems.append("status_history must be a non-empty list")
        return
    previous = None
    for step in history:
        if not isinstance(step, dict) or step.get("status") not in STATUSES or not is_date(step.get("date")):
            problems.append("each status_history step needs a known status and an ISO date")
            return
        if previous is None and step["status"] != "SUBMITTED":
            problems.append("status_history must start at SUBMITTED")
        if previous is not None and step["status"] not in TRANSITIONS[previous]:
            problems.append("illegal transition %s -> %s" % (previous, step["status"]))
        previous = step["status"]
    if previous != record.get("status"):
        problems.append("status does not match the last status_history step")


def check_text_fields(record, problems):
    for name in TEXT_FIELDS:
        value = record.get(name)
        if not isinstance(value, str) or not value.strip():
            problems.append("%s must be a non-empty string" % name)
        elif len(value) > MAX_TEXT:
            problems.append("%s is longer than %d characters" % (name, MAX_TEXT))
    frequency = record.get("frequency")
    if not (isinstance(frequency, dict) and isinstance(frequency.get("count"), int) and frequency["count"] > 0
            and frequency.get("unit") in FREQUENCY_UNITS and frequency.get("basis")):
        problems.append("frequency needs a positive integer count, a unit %s and a basis" % FREQUENCY_UNITS)
    impact = record.get("impact")
    if not (isinstance(impact, dict) and impact.get("band") in BANDS and impact.get("basis")
            and is_date(impact.get("date")) and impact.get("evidence") in ("claimed", "seen")):
        problems.append("impact needs a band %s, a basis, an ISO date and evidence 'claimed' or 'seen'" % BANDS)
    if not (isinstance(record.get("integrations"), list) and all(isinstance(i, str) for i in record["integrations"])):
        problems.append("integrations must be a list of strings")
    data = record.get("data")
    if not (isinstance(data, dict) and data.get("availability") in AVAILABILITY
            and data.get("sensitivity") in SENSITIVITY):
        problems.append("data needs availability %s and sensitivity %s" % (AVAILABILITY, SENSITIVITY))


def check_validation(record, problems):
    validation = record.get("validation")
    if not isinstance(validation, dict):
        problems.append("validation must be an object")
        return
    reviewers = validation.get("reviewers", [])
    evidence = validation.get("evidence", [])
    if not isinstance(reviewers, list) or not isinstance(evidence, list):
        problems.append("validation.reviewers and validation.evidence must be lists")
        return
    for item in evidence:
        if not (isinstance(item, dict) and item.get("kind") in EVIDENCE_KINDS and item.get("description")
                and isinstance(item.get("seen_by_reviewer"), bool)):
            problems.append("each evidence item needs a kind %s, a description and seen_by_reviewer" % EVIDENCE_KINDS)
            return
    status = record.get("status")
    if status in VALIDATED_PLUS:
        if len(set(reviewers)) < 2:
            problems.append("%s needs two distinct reviewers" % status)
        if not any(item["seen_by_reviewer"] for item in evidence):
            problems.append("%s needs at least one evidence item a reviewer has seen" % status)
        if record.get("impact", {}).get("evidence") != "seen":
            problems.append("%s needs impact evidence marked 'seen'" % status)
    if status in MATCHED_PLUS and validation.get("host_agreement_signed") is not True:
        problems.append("%s needs host_agreement_signed true" % status)


def check_record(record, where, denylist):
    problems = []
    if not isinstance(record, dict):
        return ["not a JSON object"]
    if record.get("schema_version") != "1":
        problems.append("schema_version must be '1'")
    if not ID_RE.match(str(record.get("id", ""))):
        problems.append("id must look like OPP-2027-001")
    if record.get("status") == "WITHDRAWN":
        extra = set(record) - set(TOMBSTONE_FIELDS)
        if extra:
            problems.append("a withdrawn record keeps only %s; remove %s" % (TOMBSTONE_FIELDS, sorted(extra)))
        check_history(record, problems)
        return problems
    classification = record.get("classification")
    if classification == "confidential":
        return ["confidential records must never be in the repository; use a confidential-pointer"]
    if classification not in CLASSES:
        return ["classification must be one of %s" % CLASSES]
    allowed = POINTER_FIELDS if classification == "confidential-pointer" else FIELDS
    unknown = set(record) - set(allowed)
    if unknown:
        problems.append("fields not allowed for %s: %s" % (classification, sorted(unknown)))
    if record.get("status") not in STATUSES:
        problems.append("status must be one of %s" % STATUSES)
    check_history(record, problems)
    consent = record.get("consent")
    if not (isinstance(consent, dict) and consent.get("written") is True and is_date(consent.get("date"))):
        problems.append("consent needs written true and an ISO date")
    if classification == "confidential-pointer":
        if record.get("available_under_agreement") is not True:
            problems.append("available_under_agreement must be true")
        if not isinstance(record.get("industry"), str) or not record["industry"].strip():
            problems.append("industry must be a non-empty string")
    else:
        check_text_fields(record, problems)
        check_validation(record, problems)
        if record.get("synthetic") is True and where == "records":
            problems.append("a synthetic record belongs in examples/, not records/")
        if classification == "anonymized":
            for text in strings(record):
                if AMOUNT_RE.search(text):
                    problems.append("anonymized records state impact as a band, not an exact SAR amount")
                    break
            if any(URL_RE.search(text) for text in strings(record)):
                problems.append("anonymized records carry no links")
    problems.extend(privacy_problems(record, denylist))
    return problems


def registry_files(root):
    for where in ("records", "examples"):
        folder = os.path.join(root, where)
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if name.endswith(".json"):
                yield where, os.path.join(folder, name)


def check_registry(root=REGISTRY, denylist=None):
    """Return (problems, records). Each problem is 'path: message'."""
    denylist = load_denylist() if denylist is None else denylist
    problems, records, seen = [], [], collections.Counter()
    for where, path in registry_files(root):
        label = os.path.relpath(path, root)
        try:
            with open(path, encoding="utf-8") as f:
                record = json.load(f)
        except (OSError, ValueError) as error:
            problems.append("%s: unreadable JSON (%s)" % (label, error))
            continue
        for message in check_record(record, where, denylist):
            problems.append("%s: %s" % (label, message))
        if isinstance(record, dict):
            if record.get("id") != os.path.basename(path)[:-5]:
                problems.append("%s: file name must be the record id" % label)
            seen[record.get("id")] += 1
            if where == "records":
                records.append(record)
    problems.extend("duplicate id %s" % key for key, count in seen.items() if count > 1)
    return problems, records


def summary(records):
    by_status = collections.Counter(r.get("status") for r in records)
    by_class = collections.Counter(r.get("classification", "withdrawn") for r in records)
    validated = sum(1 for r in records if r.get("status") in VALIDATED_PLUS)
    lines = ["%d opportunities, %d validated" % (len(records), validated)]
    lines += ["  %-15s %d" % (s, by_status[s]) for s in STATUSES if by_status[s]]
    lines += ["  class %-22s %d" % (c, n) for c, n in sorted(by_class.items())]
    return "\n".join(lines)


def main(argv):
    problems, records = check_registry()
    for line in problems:
        print(line)
    if "--summary" in argv:
        print(summary(records))
    else:
        print("%d record(s) checked: %d problem(s)" % (len(records), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
