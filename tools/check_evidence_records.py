#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Validator for venture evidence records (impact/records/, impact/examples/). Standard library only.

    python3 tools/check_evidence_records.py            # check records/ and examples/
    python3 tools/check_evidence_records.py --summary  # real records by stage and verification level

One JSON file per venture, named `<id>.json`. A record follows one venture
through five stages and says, for every piece of evidence, who stands behind
it: the founder alone (founder-reported), a named reviewer who saw the artifact
(reviewed), or two reviewers plus confirmation from the third party concerned
(verified). The level a stage shows is computed from its evidence, never typed.

The tool refuses what a public repository must not hold (contact details, long
digit runs, exact SAR amounts, records without written consent), stages reached
out of order, a reviewer who is also the founder, and simulated evidence
presented at any level above founder-reported. Exit code 1 on any problem.
"""

import collections
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_opportunities import AMOUNT_RE, load_denylist, privacy_problems  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "impact")

STAGES = ["opportunity", "agent", "deployment", "commercial", "sustained"]
STAGE_STATUSES = ["not-started", "in-progress", "reached", "stopped"]
LEVELS = ["founder-reported", "reviewed", "verified"]
ROUTES = ["founder-low-code", "founder-developer", "adopter"]
KINDS = ["interview", "observation", "document", "test-run", "audit-log", "agreement",
         "invoice", "measurement", "confirmation"]
CONFIRMERS = ["customer", "host-business", "specialist"]
# What a stage must show before it can be marked reached.
REQUIRED_KINDS = {
    "opportunity": {"interview", "observation"},
    "agent": {"test-run"},
    "deployment": {"audit-log", "agreement"},
    "commercial": {"agreement", "invoice"},
    "sustained": {"confirmation", "measurement"},
}
# In real records these stages count only with evidence someone other than the founder has seen.
REVIEW_REQUIRED = {"commercial", "sustained"}

ID_RE = re.compile(r"^VER-(\d{4}-\d{3}|EXAMPLE-\d{3})$")
OPP_RE = re.compile(r"^OPP-(\d{4}-\d{3}|EXAMPLE-\d{3})$")
CODE_RE = re.compile(r"^[A-Z][A-Z0-9-]{0,15}$")
FIELDS = ["schema_version", "id", "synthetic", "consent", "venture", "founder", "opportunity_id",
          "updated", "stages"]
STAGE_FIELDS = {"stage", "status", "date", "evidence", "gap"}
ITEM_FIELDS = {"id", "kind", "description", "source", "level", "reviewers", "confirmed_by",
               "date", "checkpoint"}
MAX_TEXT = 800


def is_date(value):
    try:
        datetime.date.fromisoformat(value)
        return isinstance(value, str) and len(value) == 10
    except (TypeError, ValueError):
        return False


def stage_level(stage):
    """The weakest level among a stage's evidence, or None when it has none."""
    levels = [LEVELS.index(item["level"]) for item in stage.get("evidence", [])
              if isinstance(item, dict) and item.get("level") in LEVELS]
    return LEVELS[min(levels)] if levels else None


def highest_reached(record):
    reached = [s["stage"] for s in record.get("stages", []) if isinstance(s, dict) and s.get("status") == "reached"]
    return reached[-1] if reached else None


def check_item(item, stage_name, record, real, seen_ids, problems):
    where = "%s evidence" % stage_name
    if not isinstance(item, dict):
        problems.append("%s: each item must be an object" % where)
        return
    extra = set(item) - ITEM_FIELDS
    if extra:
        problems.append("%s %s: unknown fields %s" % (where, item.get("id"), sorted(extra)))
    item_id = item.get("id")
    if not isinstance(item_id, str) or not re.match(r"^E\d{1,3}$", item_id):
        problems.append("%s: id must look like E1" % where)
    elif item_id in seen_ids:
        problems.append("%s: evidence id %s is used twice" % (where, item_id))
    seen_ids.add(item_id)
    label = "%s %s" % (where, item_id)
    if item.get("kind") not in KINDS:
        problems.append("%s: kind must be one of %s" % (label, KINDS))
    for name in ("description", "source"):
        value = item.get(name)
        if not isinstance(value, str) or not value.strip():
            problems.append("%s: %s must be a non-empty string" % (label, name))
        elif len(value) > MAX_TEXT:
            problems.append("%s: %s is longer than %d characters" % (label, name, MAX_TEXT))
    source = item.get("source", "")
    if isinstance(source, str) and source and source not in ("held-by-founder", "held-by-reviewer"):
        if source.startswith(("/", "http:", "https:")) or ".." in source.split("/"):
            problems.append("%s: source must be a repository path, held-by-founder or held-by-reviewer" % label)
        elif not os.path.exists(os.path.join(ROOT, source.split("#")[0])):
            problems.append("%s: source %s does not exist in the repository" % (label, source))
    if not is_date(item.get("date")):
        problems.append("%s: date must be an ISO date" % label)
    level = item.get("level")
    reviewers = item.get("reviewers", [])
    if level not in LEVELS:
        problems.append("%s: level must be one of %s" % (label, LEVELS))
        return
    if not isinstance(reviewers, list) or not all(isinstance(r, str) and CODE_RE.match(r) for r in reviewers):
        problems.append("%s: reviewers must be a list of codes such as R1 (no names)" % label)
        return
    if record.get("founder") in reviewers:
        problems.append("%s: the founder cannot review their own evidence" % label)
    if level == "founder-reported" and reviewers:
        problems.append("%s: founder-reported evidence lists no reviewers; raise its level instead" % label)
    if level == "reviewed" and len(set(reviewers)) < 1:
        problems.append("%s: reviewed needs a reviewer who saw the artifact" % label)
    if level == "verified":
        if len(set(reviewers)) < 2:
            problems.append("%s: verified needs two distinct reviewers" % label)
        if item.get("confirmed_by") not in CONFIRMERS:
            problems.append("%s: verified needs confirmed_by, one of %s" % (label, CONFIRMERS))
    elif "confirmed_by" in item:
        problems.append("%s: confirmed_by belongs to verified evidence only" % label)
    if source == "held-by-reviewer" and level == "founder-reported":
        problems.append("%s: an artifact held by a reviewer has been seen; mark it reviewed" % label)
    if not real and level != "founder-reported":
        problems.append("%s: simulated evidence stays founder-reported; nobody independent can review an invented venture" % label)
    if stage_name == "sustained" and item.get("checkpoint") not in (90, 180):
        problems.append("%s: sustained-impact evidence needs checkpoint 90 or 180" % label)
    elif stage_name != "sustained" and "checkpoint" in item:
        problems.append("%s: checkpoint belongs to sustained-impact evidence only" % label)


def check_stages(record, real, problems):
    stages = record.get("stages")
    if not isinstance(stages, list) or [s.get("stage") if isinstance(s, dict) else None for s in stages] != STAGES:
        problems.append("stages must list the five stages in order: %s" % STAGES)
        return
    seen_ids = set()
    blocked = None  # the first stage that is not reached
    for stage in stages:
        name = stage["stage"]
        extra = set(stage) - STAGE_FIELDS
        if extra:
            problems.append("%s: unknown fields %s" % (name, sorted(extra)))
        status = stage.get("status")
        if status not in STAGE_STATUSES:
            problems.append("%s: status must be one of %s" % (name, STAGE_STATUSES))
            continue
        evidence = stage.get("evidence", [])
        if not isinstance(evidence, list):
            problems.append("%s: evidence must be a list" % name)
            continue
        for item in evidence:
            check_item(item, name, record, real, seen_ids, problems)
        if status == "not-started" and evidence:
            problems.append("%s: a stage not started holds no evidence" % name)
        if status in ("reached", "stopped") and not is_date(stage.get("date")):
            problems.append("%s: a %s stage needs the date it was decided" % (name, status))
        if status != "reached" and not (isinstance(stage.get("gap"), str) and stage["gap"].strip()):
            problems.append("%s: a stage not reached says in gap what evidence is missing" % name)
        if blocked is not None and status != "not-started":
            problems.append("%s: cannot be %s while %s is %s" % (name, status, blocked[0], blocked[1]))
        if status == "reached":
            kinds = {item.get("kind") for item in evidence if isinstance(item, dict)}
            missing = REQUIRED_KINDS[name] - kinds
            if missing:
                problems.append("%s: reached needs evidence of kind %s" % (name, sorted(missing)))
            if name == "sustained":
                checkpoints = {item.get("checkpoint") for item in evidence if isinstance(item, dict)}
                if not {90, 180} <= checkpoints:
                    problems.append("sustained: reached needs evidence at both day 90 and day 180")
            if real and name in REVIEW_REQUIRED and stage_level(stage) == "founder-reported":
                problems.append("%s: in a real record this stage counts only with evidence a reviewer has seen" % name)
        elif blocked is None:
            blocked = (name, status)


def check_record(record, where, denylist=()):
    if not isinstance(record, dict):
        return ["not a JSON object"]
    problems = []
    if record.get("schema_version") != "1":
        problems.append("schema_version must be '1'")
    if not ID_RE.match(str(record.get("id", ""))):
        problems.append("id must look like VER-2027-001")
    missing = [f for f in FIELDS if f not in record]
    if missing:
        problems.append("missing fields %s" % missing)
    extra = sorted(set(record) - set(FIELDS))
    if extra:
        problems.append("unknown fields %s" % extra)
    synthetic = record.get("synthetic")
    if not isinstance(synthetic, bool):
        problems.append("synthetic must be true or false")
    real = synthetic is False
    is_example = str(record.get("id", "")).startswith("VER-EXAMPLE-")
    if where == "records" and (synthetic is not False or is_example):
        problems.append("records/ holds real ventures only; simulated records belong in examples/")
    if where == "examples" and (synthetic is not True or not is_example):
        problems.append("examples/ holds simulated records only, with VER-EXAMPLE ids")
    consent = record.get("consent")
    if not (isinstance(consent, dict) and consent.get("written") is True and is_date(consent.get("date"))):
        problems.append("consent needs written true and an ISO date")
    venture = record.get("venture")
    if not (isinstance(venture, dict) and isinstance(venture.get("label"), str) and venture["label"].strip()
            and isinstance(venture.get("sector"), str) and venture["sector"].strip()
            and venture.get("route") in ROUTES):
        problems.append("venture needs a label, a sector and a route %s" % ROUTES)
    if not (isinstance(record.get("founder"), str) and CODE_RE.match(record["founder"])):
        problems.append("founder must be a code such as F1 (no names)")
    opp = record.get("opportunity_id")
    if opp is not None and not OPP_RE.match(str(opp)):
        problems.append("opportunity_id must be null or an Opportunity Exchange id")
    if not is_date(record.get("updated")):
        problems.append("updated must be an ISO date")
    check_stages(record, real, problems)
    dates = [s.get("date") for s in record.get("stages", []) if isinstance(s, dict) and is_date(s.get("date"))]
    dates += [i.get("date") for s in record.get("stages", []) if isinstance(s, dict)
              for i in s.get("evidence", []) if isinstance(i, dict) and is_date(i.get("date"))]
    if is_date(record.get("updated")) and any(d > record["updated"] for d in dates):
        problems.append("updated is earlier than a date inside the record")
    problems.extend(privacy_problems(record, list(denylist)))
    if any(AMOUNT_RE.search(text) for text in _strings(record)):
        problems.append("contains an exact SAR amount; use the price and revenue bands of the impact ledger")
    return problems


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def load(folder):
    path = os.path.join(FOLDER, folder)
    found = []
    if not os.path.isdir(path):
        return found
    for name in sorted(os.listdir(path)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(path, name), encoding="utf-8") as f:
            try:
                record = json.load(f)
            except ValueError as error:
                found.append((name, None, ["not valid JSON: %s" % error]))
                continue
        problems = []
        if isinstance(record, dict) and name != "%s.json" % record.get("id"):
            problems.append("file name must be <id>.json")
        found.append((name, record, problems))
    return found


def main(argv):
    denylist = load_denylist()
    failures = 0
    real = []
    for folder in ("records", "examples"):
        for name, record, problems in load(folder):
            if record is not None:
                problems = problems + check_record(record, folder, denylist)
            for problem in problems:
                print("impact/%s/%s: %s" % (folder, name, problem))
            failures += len(problems)
            if folder == "records" and record is not None and not problems:
                real.append(record)
    if "--summary" in argv:
        by_stage = collections.Counter(highest_reached(r) or "none" for r in real)
        by_level = collections.Counter(item["level"] for r in real for s in r["stages"] for item in s["evidence"])
        print("Real venture evidence records: %d" % len(real))
        for stage in ["none"] + STAGES:
            print("  highest stage reached, %s: %d" % (stage, by_stage[stage]))
        total = sum(by_level.values())
        for level in LEVELS:
            print("  evidence items %s: %d of %d" % (level, by_level[level], total))
    if failures:
        print("%d problem(s)" % failures)
        return 1
    print("Evidence records: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
