#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Check that the counts written as text in the READMEs, the identity page and the infographic match the repository.

    python3 tools/check_figures.py

The landing pages take their counts from the catalog when they are built, but the READMEs, ecosystem/README.md and
the infographic carry them as words or digits ("Fifteen bilingual templates", «ست وثمانون بطاقة», "87 cards"). When a
card, a template or a hub record is added, those words go stale without anyone noticing: on 6 December 2026 four had
(86 cards for 87, 288 resources for 291, 17 exercises for 18, 72 hub records for 121).

Each claim below names a file, a pattern that captures the number as written (digits, English words or Arabic
words), and what it counts. The truth comes from tools/build_catalog.py, hub/resources.json and the library's
diagrams.json. A pattern that no longer matches is an error too, so a reworded sentence is not silently unchecked.
Historical statements (the roadmap's "closed at 86 cards under the freeze") are deliberately not listed.
Standard library only. Exits 1 on any mismatch.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EN = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
      "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
      "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
      "eighty": 80, "ninety": 90, "hundred": 100}
AR = {"واحد": 1, "واحدة": 1, "أحد": 1, "إحدى": 1, "اثنا": 2, "اثنتا": 2, "اثنان": 2, "اثنتان": 2, "اثني": 2, "اثنتي": 2,
      "ثلاث": 3, "ثلاثة": 3, "أربع": 4, "أربعة": 4, "خمس": 5, "خمسة": 5, "ست": 6, "ستة": 6, "سبع": 7, "سبعة": 7,
      "ثمان": 8, "ثماني": 8, "ثمانية": 8, "تسع": 9, "تسعة": 9, "عشر": 10, "عشرة": 10,
      "عشرون": 20, "عشرين": 20, "ثلاثون": 30, "ثلاثين": 30, "أربعون": 40, "أربعين": 40, "خمسون": 50, "خمسين": 50,
      "ستون": 60, "ستين": 60, "سبعون": 70, "سبعين": 70, "ثمانون": 80, "ثمانين": 80, "تسعون": 90, "تسعين": 90,
      "مئة": 100, "مائة": 100}
DIACRITICS = re.compile(r"[ً-ْـ]")


def number(text):
    """'87', 'Eighty-six', «ست وثمانون», «الخمسة عشر», «ثمانٍ» -> int. Raises ValueError if a word is unknown."""
    text = text.strip()
    if text.isdigit():
        return int(text)
    total = 0
    if re.search(r"[A-Za-z]", text):
        for word in re.split(r"[\s-]+", text.lower()):
            if word and word != "and":
                total += EN[word]
        return total
    for word in DIACRITICS.sub("", text).split():
        if word.startswith("و") and word not in AR:
            word = word[1:]
        if word.startswith("ال") and word not in AR:
            word = word[2:]
        total += AR[word]
    return total


AW = r"[؀-ۿ]+(?: [؀-ۿ]+)?"      # one or two Arabic words
# (file, pattern with a group n, what it counts)
CLAIMS = [
    ("README.en.md", r"All (?P<n>\d+) SAAEA resources", "items"),
    ("README.en.md", r"\| (?P<n>\d+) external resources", "hub"),
    ("README.en.md", r"The (?P<n>\d+) lessons regrouped", "lesson"),
    ("README.en.md", r"\| (?P<n>\w+) domains: establishment", "domains"),
    ("README.en.md", r"\| (?P<n>\w+) bilingual templates", "templates"),
    ("README.en.md", r"bilingual templates, (?P<n>\w+) calculators", "calculator"),
    ("README.en.md", r"\[(?P<n>\w+) founder agents\]", "agent"),
    ("README.en.md", r"\| \[(?P<n>\w+) labs\]", "labs"),
    ("README.en.md", r"\[(?P<n>\w+) agent templates\]", "workflow"),
    ("README.en.md", r"\[(?P<n>[\w-]+) exercises\]", "exercise"),
    ("README.en.md", r"\| (?P<n>\w+) operating cases from public sources", "cases"),
    ("README.en.md", r"public sources \((?P<n>\w+) Saudi\)", "saudi_cases"),
    ("README.en.md", r"evidence levels, (?P<n>[\w-]+) sourced venture pages", "company"),
    ("README.en.md", r"\| (?P<n>[\w-]+) standard cards", "method"),
    ("README.en.md", r"a template and an example, (?P<n>\w+) diagrams", "diagrams"),
    ("README.md", r"موارد المرجع كلها \((?P<n>\d+) مورداً\)", "items"),
    ("README.md", r"\| (?P<n>\d+) مورداً من خارج المرجع", "hub"),
    ("README.md", r"الدروس (?P<n>%s) مرتبةً" % AW, "lesson"),
    ("README.md", r"\| (?P<n>%s) مجالاً: التأسيس" % AW, "domains"),
    ("README.md", r"\| (?P<n>%s) قالباً ثنائي اللغة" % AW, "templates"),
    ("README.md", r"ثنائي اللغة، و(?P<n>\S+) حاسبات", "calculator"),
    ("README.md", r"\[(?P<n>%s) وكيلاً للمؤسس\]" % AW, "agent"),
    ("README.md", r"\| \[(?P<n>%s) مختبرات\]" % AW, "labs"),
    ("README.md", r"\[(?P<n>%s) قوالب وكلاء\]" % AW, "workflow"),
    ("README.md", r"\[(?P<n>%s) تمريناً\]" % AW, "exercise"),
    ("README.md", r"\| (?P<n>%s) حالة تشغيل من مصادر" % AW, "cases"),
    ("README.md", r"\((?P<n>\S+) منها سعودية\)", "saudi_cases"),
    ("README.md", r"بمستويات دليل، و(?P<n>%s) صفحة شركات" % AW, "company"),
    ("README.md", r"\| (?P<n>%s) بطاقة موحّدة" % AW, "method"),
    ("README.md", r"قالب ومثال، و(?P<n>%s) مخططاً" % AW, "diagrams"),
    ("ecosystem/README.md", r"\| الدروس (?P<n>%s) مرتبةً" % AW, "lesson"),
    ("ecosystem/README.md", r"\| (?P<n>%s) مجالاً، والسجل" % AW, "domains"),
    ("ecosystem/README.md", r"\| القوالب (?P<n>%s)، والحاسبات" % AW, "templates"),
    ("ecosystem/README.md", r"، والحاسبات (?P<n>\S+)، ووكلاء", "calculator"),
    ("ecosystem/README.md", r"ووكلاء المؤسس (?P<n>%s) \|" % AW, "agent"),
    ("ecosystem/README.md", r"وقوالب الوكلاء (?P<n>\S+)، والتمارين", "workflow"),
    ("ecosystem/README.md", r"، والتمارين (?P<n>%s)، والمشروع" % AW, "exercise"),
    ("ecosystem/README.md", r"\| (?P<n>%s) حالة تشغيل، ومسارات" % AW, "cases"),
    ("ecosystem/README.md", r"\| (?P<n>%s) بطاقة \|" % AW, "method"),
    ("ecosystem/README.md", r"المقررات الأربعة، والدروس (?P<n>%s)، والساعات" % AW, "lesson"),
    ("ecosystem/README.md", r"The four courses, (?P<n>\d+) lessons", "lesson"),
    ("assets/infographics/README.md", r"\): (?P<n>\d+) مجالاً", "domains"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) وكيلاً", "agent"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) قالباً", "templates"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) حاسبات", "calculator"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) مختبرات", "labs"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) مورداً في مركز الموارد", "hub"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) بطاقة منهجية", "method"),
    ("assets/infographics/README.md", r"، و(?P<n>\d+) حالة تشغيل", "cases"),
    ("assets/infographics/README.md", r"في (?P<n>\d+) ساعة و\d+ درساً", "hours"),
    ("assets/infographics/README.md", r"ساعة و(?P<n>\d+) درساً", "lesson"),
]
# The infographic's own text: the same counts in both SVGs. A change here means re-exporting the PNG and WebP.
for lang, labels in (("en", {"domains": "Saudi market", "agent": "founder", "templates": "bilingual", "calculator": "interactive",
                             "labs": "practical labs,", "hub": "verified external"}),
                     ("ar", {"domains": "مجالاً للمعرفة", "agent": "وكيلاً", "templates": "قالباً", "calculator": "حاسبات",
                             "labs": "مختبرات عملية", "hub": "مورداً خارجياً"})):
    svg = "assets/infographics/saaea-infographic-%s.svg" % lang
    for key, label in labels.items():
        CLAIMS.append((svg, r">(?P<n>\d+)</text>\s*<text[^>]*>%s</text>" % re.escape(label), key))
CLAIMS += [
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+) cards · \d+ diagrams<", "method"),
    ("assets/infographics/saaea-infographic-en.svg", r">\d+ cards · (?P<n>\d+) diagrams<", "diagrams"),
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+) operating cases, \d+ Saudi<", "cases"),
    ("assets/infographics/saaea-infographic-en.svg", r">\d+ operating cases, (?P<n>\d+) Saudi<", "saudi_cases"),
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+) lessons, organized by topic<", "lesson"),
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+) labs · \d+ n8n templates<", "labs"),
    ("assets/infographics/saaea-infographic-en.svg", r">\d+ labs · (?P<n>\d+) n8n templates<", "workflow"),
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+)</text>\s*<text[^>]*>lessons</text>", "lesson"),
    ("assets/infographics/saaea-infographic-en.svg", r">(?P<n>\d+)</text>\s*<text[^>]*>hours</text>", "hours"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+) بطاقة و\d+ مخططاً<", "method"),
    ("assets/infographics/saaea-infographic-ar.svg", r">\d+ بطاقة و(?P<n>\d+) مخططاً<", "diagrams"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+) حالة تشغيل، منها \d+ سعودية<", "cases"),
    ("assets/infographics/saaea-infographic-ar.svg", r">\d+ حالة تشغيل، منها (?P<n>\d+) سعودية<", "saudi_cases"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+) درساً مرتبةً بحسب الموضوع<", "lesson"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+) مختبرات و\d+ قوالب n8n<", "labs"),
    ("assets/infographics/saaea-infographic-ar.svg", r">\d+ مختبرات و(?P<n>\d+) قوالب n8n<", "workflow"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+)</text>\s*<text[^>]*>درساً</text>", "lesson"),
    ("assets/infographics/saaea-infographic-ar.svg", r">(?P<n>\d+)</text>\s*<text[^>]*>ساعة تدريبية</text>", "hours"),
]


def course_hours():
    """Total hours of the four courses, from the «**المدة:** N ساعة» line at the head of each syllabus."""
    total = 0
    for course in ("01-opportunity", "02-build", "03-launch", "04-scale-and-govern"):
        with open(os.path.join(ROOT, "03-courses", course, "syllabus.md"), encoding="utf-8") as f:
            text = f.read()
        m = re.search(r"\*\*المدة:\*\* (\d+) ساعة", text)
        if not m:
            raise ValueError("no hours line in %s syllabus" % course)
        total += int(m.group(1))
    return total


def truth():
    import build_catalog
    counts = dict(build_catalog.counts())
    with open(os.path.join(ROOT, "hub", "resources.json"), encoding="utf-8") as f:
        counts["hub"] = len(json.load(f)["resources"])
    with open(os.path.join(ROOT, "09-methodology-library", "diagrams", "diagrams.json"), encoding="utf-8") as f:
        counts["diagrams"] = len(json.load(f)["diagrams"])
    counts["hours"] = course_hours()
    return counts


def problems(claims=CLAIMS, counts=None):
    counts = counts or truth()
    found, cache = [], {}
    for rel, pattern, key in claims:
        if rel not in cache:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                cache[rel] = f.read()
        m = re.search(pattern, cache[rel])
        if not m:
            found.append("%s: the sentence for %s was not found; reword the pattern in tools/check_figures.py" % (rel, key))
            continue
        try:
            written = number(m.group("n"))
        except KeyError as e:
            found.append("%s: cannot read the number %r (%s)" % (rel, m.group("n"), e))
            continue
        if written != counts[key]:
            found.append("%s: says %s (%d) for %s; the repository has %d" % (rel, m.group("n"), written, key, counts[key]))
    return found


def main():
    found = problems()
    for problem in found:
        print(problem)
    print("figures: %d claims, %s" % (len(CLAIMS), "%d mismatch(es)" % len(found) if found else "all match"))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
