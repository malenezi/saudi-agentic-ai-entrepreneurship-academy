#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Check that each framework page and its Arabic twin (*.ar.md) still say the same things.

    python3 tools/check_twins.py

The Arabic directory opens the twin and the English directory the main page, so a fact corrected in one
and not the other gives two readers two answers. For every pair this checks, without reading prose:

    1. the same source references (A1, A52 ... in SOURCES.md);
    2. the same number of table rows;
    3. the same figures in each table row, row by row (Arabic-Indic digits and ٪ are normalised;
       thousands separators, trailing punctuation and single digits are ignored);
    4. the same review date at the head of the page (the first date given);
    5. every link in the English page also in the Arabic twin (the twin may link more, being fuller).

It cannot see a sentence that was reworded in one language only. It exits 1 on any difference.
Standard library only.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FRAMEWORK = ROOT / "02-saudi-market-knowledge-framework"
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩٪٫", "0123456789%.")


def normalise(text):
    text = text.translate(DIGITS).replace("**", "")
    for i, (en, ar) in enumerate(zip(MONTHS_EN, MONTHS_AR), 1):
        text = text.replace(en, "M%d" % i).replace(ar, "M%d" % i)
    return text


def table_rows(text):
    return [line for line in text.splitlines() if line.startswith("|") and not set(line) <= set("|-: ")]


def figures(line):
    """Figures in a line, as a sorted list: '187,500' -> '187500', '15%' -> '15%', '2025,' -> '2025'."""
    line = re.sub(r"\]\([^)]*\)", "]", line)       # link targets carry numbers that are not facts
    line = re.sub(r"\bA\d{1,3}\b", "", line)        # source references are checked separately
    out = []
    for token in re.findall(r"(?<![M\d])\d[\d,.]*%?", line):
        token = token.rstrip(".,").replace(",", "")
        if len(token.rstrip("%")) >= 2:
            out.append(token)
    return sorted(out)


def first_date(text):
    m = re.search(r"\b(\d{1,2}) M(\d{1,2}) (20\d\d)\b", text)
    return m.groups() if m else None


def compare(main, twin):
    a, b = normalise(main.read_text(encoding="utf-8")), normalise(twin.read_text(encoding="utf-8"))
    problems = []
    refs_a, refs_b = set(re.findall(r"\bA\d{1,3}\b", a)), set(re.findall(r"\bA\d{1,3}\b", b))
    if refs_a != refs_b:
        problems.append("source references differ: only in English %s, only in Arabic %s" % (sorted(refs_a - refs_b), sorted(refs_b - refs_a)))
    rows_a, rows_b = table_rows(a), table_rows(b)
    if len(rows_a) != len(rows_b):
        problems.append("table rows differ: %d in English, %d in Arabic" % (len(rows_a), len(rows_b)))
    else:
        for n, (x, y) in enumerate(zip(rows_a, rows_b), 1):
            fx, fy = figures(x), figures(y)
            if fx != fy:
                problems.append("table row %d: figures %s in English, %s in Arabic" % (n, fx, fy))
    links_a = {t.replace(".ar.md", ".md") for t in re.findall(r"\]\(([^)#\s]+)", a)} - {twin.name, main.name}
    links_b = {t.replace(".ar.md", ".md") for t in re.findall(r"\]\(([^)#\s]+)", b)} - {twin.name, main.name}
    if links_a - links_b:
        problems.append("links in English missing from Arabic: %s" % sorted(links_a - links_b))
    if first_date(a) != first_date(b):
        problems.append("review date at the head differs: %s in English, %s in Arabic" % (first_date(a), first_date(b)))
    return problems


def pairs():
    for twin in sorted(FRAMEWORK.rglob("*.ar.md")):
        yield twin.with_name(twin.name[:-6] + ".md"), twin


def main():
    failed = 0
    checked = 0
    for main_page, twin in pairs():
        checked += 1
        for problem in compare(main_page, twin):
            failed += 1
            print("%s: %s" % (main_page.relative_to(ROOT).as_posix(), problem))
    print("%d twin pair(s) checked: %d difference(s)" % (checked, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
