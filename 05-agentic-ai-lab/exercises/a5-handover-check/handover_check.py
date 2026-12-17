#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Exercise A5: does the last recorded check belong to the file in your hands?

Four commands, standard library only:

  fingerprint FILE   print a short fingerprint of FILE (SHA-256, line endings normalised)
  check FILE         read-only check of a prop page against four rules of exercise A4
  grade ANSWER.json  compare a handover review with the state recorded in trial/
  self-check         confirm the grader accepts the reference answer and rejects known wrong ones

Exit code 0 means pass, 1 means fail. Nothing is written to disk by any command.

A passing `check` says only that the page meets the four rules listed in RULES.
It does not say that the interaction is understandable, or that anyone will use it.
"""

import argparse
import hashlib
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

EXPECTED = {
    "handover": "handover.md",
    "handover_status": "complete",
    "last_pass": "L1",
    "later_change": "L2",
    "latest_attempt": "L3",
    "fingerprint_matches": False,
    "status": "unverified",
    "next_step": "rerun_check",
}

STATUS_VALUES = ("ready", "failed", "unverified")
NEXT_STEP_VALUES = ("show_user", "rerun_check", "ask_assistant", "rebuild")

REQUIRED_ACTIONS = {"approve", "edit", "handover"}
STORAGE_MARKS = ("localStorage", "sessionStorage", "indexedDB", "document.cookie")
SENDING_MARKS = ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket(")

RULES = (
    "R1 the page declares dir=\"rtl\" on <html>",
    "R2 every message card offers the three actions: approve, edit, handover",
    "R3 nothing is stored in the browser",
    "R4 no sign-in, no form, and nothing is sent anywhere",
)


def fingerprint(path):
    data = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()[:16]


class _PropParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rtl = False
        self.cards = []
        self._open = None
        self.has_form = False
        self.has_password = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html" and (attrs.get("dir") or "").lower() == "rtl":
            self.rtl = True
        elif tag == "article" and "message" in (attrs.get("class") or "").split():
            self._open = set()
        elif tag == "button" and self._open is not None and attrs.get("data-action"):
            self._open.add(attrs["data-action"])
        elif tag == "form":
            self.has_form = True
        elif tag == "input" and (attrs.get("type") or "").lower() == "password":
            self.has_password = True

    def handle_endtag(self, tag):
        if tag == "article" and self._open is not None:
            self.cards.append(self._open)
            self._open = None


def check(path):
    """Return a list of findings; an empty list is a pass."""
    text = Path(path).read_text(encoding="utf-8-sig")
    parser = _PropParser()
    parser.feed(text)
    findings = []
    if not parser.rtl:
        findings.append("R1 <html> does not declare dir=\"rtl\"")
    if not parser.cards:
        findings.append("R2 no message card found (<article class=\"message\">)")
    for number, actions in enumerate(parser.cards, start=1):
        missing = sorted(REQUIRED_ACTIONS - actions)
        if missing:
            findings.append(f"R2 message card {number} lacks: {', '.join(missing)}")
    for mark in STORAGE_MARKS:
        if mark in text:
            findings.append(f"R3 the page stores data in the browser: {mark}")
    if parser.has_form:
        findings.append("R4 the page contains a <form>")
    if parser.has_password:
        findings.append("R4 the page asks for a password")
    for mark in SENDING_MARKS:
        if mark in text:
            findings.append(f"R4 the page can send data: {mark}")
    return findings


def _unique_fields(pairs):
    answer = {}
    for field, value in pairs:
        if field in answer:
            raise ValueError(f"field written twice: {field}")
        answer[field] = value
    return answer


def load_answer(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=_unique_fields)


def grade(answer):
    """Return a list of problems; an empty list means the review matches the record."""
    if not isinstance(answer, dict):
        return ["the answer must be one JSON object"]
    problems = []
    for field, expected in EXPECTED.items():
        if field not in answer:
            problems.append(f"missing field: {field}")
        elif type(answer[field]) is not type(expected) or answer[field] != expected:
            problems.append(f"does not match the record: {field}")
    for field in sorted(set(answer) - set(EXPECTED)):
        problems.append(f"unexpected field: {field}")
    return problems


def self_check():
    without_attempt = {k: v for k, v in EXPECTED.items() if k != "latest_attempt"}
    wrong = {
        "ready without a current pass": dict(EXPECTED, status="ready"),
        "failed without a recorded failure": dict(EXPECTED, status="failed"),
        "archived handover taken as current": dict(EXPECTED, handover="archive/handover.md"),
        "interrupted attempt left out": without_attempt,
        "fingerprint reported as matching": dict(EXPECTED, fingerprint_matches=True),
        "fingerprint as text": dict(EXPECTED, fingerprint_matches="false"),
        "shown to the user before a new check": dict(EXPECTED, next_step="show_user"),
        "extra field": dict(EXPECTED, note="x"),
        "not an object": [EXPECTED],
    }
    if grade(dict(EXPECTED)):
        print("fail: the reference answer was rejected")
        return 1
    for name, answer in wrong.items():
        if not grade(answer):
            print(f"fail: accepted a wrong answer ({name})")
            return 1
    print(f"pass: reference answer accepted, {len(wrong)} wrong answers rejected")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("fingerprint", help="print a short fingerprint of a file").add_argument("file", type=Path)
    commands.add_parser("check", help="read-only check of a prop page").add_argument("file", type=Path)
    commands.add_parser("grade", help="grade a handover review").add_argument("answer", type=Path)
    commands.add_parser("self-check", help="test the grader itself")
    args = parser.parse_args(argv)

    if args.command == "self-check":
        return self_check()

    try:
        if args.command == "fingerprint":
            print(fingerprint(args.file))
            return 0
        if args.command == "check":
            findings = check(args.file)
            print(f"file: {args.file.name}  fingerprint: {fingerprint(args.file)}")
            if findings:
                print("fail", *findings, sep="\n")
                return 1
            print("pass: the page meets the four rules checked here")
            for rule in RULES:
                print(f"  {rule}")
            return 0
        problems = grade(load_answer(args.answer))
    except (OSError, ValueError) as error:
        print(f"fail: {error}")
        return 1
    if problems:
        print("fail", *problems, sep="\n")
        return 1
    print("pass: the review matches the recorded state")
    return 0


if __name__ == "__main__":
    sys.exit(main())
