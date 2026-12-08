# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Tests that keep the venture journey's adopted Arabic terms from drifting back to the wording they replaced.

The adopted terms and the count of places changed are in reports/terminology-standardization-report-ar.md.
A retired phrase fails the build wherever it appears in published, teaching or operating content. Records of
the past are left as they were written and are not read here: the changelog, the audit and release reports,
recorded runs, real-model runs, datasets, the not-adopted registers, the terminology exercise's own samples,
the video scripts and the release history at the end of the roadmap.

They prove the wording is consistent. They prove nothing about whether a sentence reads well.
"""
import os
import re
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AR = "؀-ۿ"

TEXT_TYPES = (".md", ".html", ".py", ".json", ".js", ".yml", ".yaml", ".svg", ".txt")

HISTORICAL = re.compile(
    r"^(CHANGELOG\.md|ECOSYSTEM_AUDIT_REPORT\.md|VENTURE_TOOLKIT_REPORT\.md|RELEASE-READINESS\.md"
    r"|reports/|tests/|tools/video_series/|assets/vendor/"
    r"|pages/(CHANGELOG|ECOSYSTEM_AUDIT_REPORT|VENTURE_TOOLKIT_REPORT|RELEASE-READINESS|ROADMAP)\.html$|pages/reports/)"
    r"|/recorded-runs/|/real-model-runs/|/audit-logs/|/datasets/|not-adopted\.(md|html)$|b6-terminology/|\.n8n\.json$"
)

# Retired wording -> the adopted term it must not replace again.
RETIRED = {
    "ما تخرج به / تخرج بـ": (r"ما تخرج به|تخرج بـ", "المخرج الرئيس"),
    "يُحسم التقدم": (r"[يت]ُ?حسم التقدم", "يُقاس التقدم"),
    "منشأة دفعت": (r"(?<![%s])منشأة دفعت" % AR, "إثبات سداد المنشأة مقابل التجربة"),
    "شروط موقّعة": (r"شروط(?: (?:ال)?تجربة)?(?: مدفوعة)? (?:ال)?موقّعة", "اتفاق موثّق وموقّع"),
    "وفر مَقيس": (r"وفر (?:ال)?مَ?قيس", "وفورات تشغيلية مقاسة وموثّقة"),
    "دليل المشكلة": (r"(?<![%s])دليل المشكلة" % AR, "دليل مثبت على المشكلة"),
    "وكيل يؤدي العمل الفعلي": (r"يؤدي العمل الفعلي", "وكيل ذكي ينفّذ عملاً فعلياً بالتوازي مع الموظفين"),
    "وكيل في وضع الظل (اسم البوابة)": (r"(?<![%s])وكيل في وضع الظل" % AR, "تشغيل الوكيل في وضع الظل داخل منشأة حقيقية"),
    "متابعة اليوم 180": (r"متابعة اليوم 180", "تقييم الاستمرارية وقياس النتائج في اليوم 180"),
    "تجربة مدفوعة": (r"(?:تجرب[%s]*|تجارب)(?: أولى| واحدة)? (?:ال)?مدفوعة" % AR, "تجربة تشغيلية مدفوعة"),
    "اجتياز بوابة الاجتياز": (r"(?:اجتياز|اجتاز|يجتز) بوابة الاجتياز", "عبور بوابة الاجتياز"),
}

# Pages where a numbered gate can only be one of the journey's three passage gates.
JOURNEY_PAGES = (
    "README.md", "START-HERE.md", "journey/README.md", "journey/gates.md", "journey/1-find.md", "journey/2-build.md",
    "journey/3-sell.md", "journey/4-operate.md", "journey/session-plan.md", "challenge/README.md",
    "challenge/host-agreement-sheet.md", "impact/README.md", "impact/evidence-record.md", "diagnostic/README.md",
    "opportunities/README.md",
)


def tracked():
    out = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True)
    return [f for f in out.splitlines() if f.endswith(TEXT_TYPES) and not HISTORICAL.search(f)]


def current_text(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        text = f.read()
    if path == "ROADMAP.md":  # the release history below this heading is a record
        text = text.split("\n## Release history", 1)[0]
    return text


class RetiredTerms(unittest.TestCase):
    def test_no_retired_wording_in_current_content(self):
        found = []
        for path in tracked():
            try:
                text = current_text(path)
            except UnicodeDecodeError:
                continue
            for number, line in enumerate(text.splitlines(), 1):
                if '<a id="' in line:  # the old heading anchors are kept so that earlier links still land
                    continue
                for name, (pattern, adopted) in RETIRED.items():
                    if re.search(pattern, line):
                        found.append("%s:%d: «%s» → «%s»" % (path, number, name, adopted))
        self.assertEqual(found, [], "\n" + "\n".join(found[:40]))


class JourneyGates(unittest.TestCase):
    GATES = current_text("journey/gates.md")

    def test_gate_headings_carry_the_adopted_names(self):
        for heading in ("## بوابة الاجتياز 1: دليل مثبت على المشكلة",
                        "## بوابة الاجتياز 2: تشغيل الوكيل في وضع الظل داخل منشأة حقيقية",
                        "## بوابة الاجتياز 3: إثبات سداد المنشأة مقابل التجربة",
                        "## تقييم الاستمرارية وقياس النتائج في اليوم 180"):
            self.assertIn(heading + "\n", self.GATES, heading)

    def test_earlier_anchors_still_land(self):
        for anchor in ("البوابة-1-دليل-المشكلة", "البوابة-2-وكيل-في-وضع-الظل", "البوابة-3-منشأة-دفعت", "متابعة-اليوم-180"):
            self.assertIn('<a id="%s"></a>' % anchor, self.GATES, anchor)

    def test_numbered_gates_are_named_passage_gates_on_journey_pages(self):
        bare = re.compile(r"(?<![%s])(?:ال|لل|وال)بواب(?:ة|تان|تين) [123](?!\d)" % AR)
        found = ["%s: %s" % (page, m.group(0)) for page in JOURNEY_PAGES for m in bare.finditer(current_text(page))]
        self.assertEqual(found, [])

    def test_stage_table_uses_the_adopted_terms(self):
        table = current_text("journey/README.md")
        for term in ("المخرج الرئيس", "بوابة الاجتياز", "وكيل ذكي ينفّذ عملاً فعلياً بالتوازي مع الموظفين",
                     "تجربة تشغيلية مدفوعة باتفاق موثّق وموقّع", "وفورات تشغيلية مقاسة وموثّقة",
                     "اكتشف", "ابنِ", "بِع", "شغّل"):
            self.assertIn(term, table, term)

    def test_landing_table_agrees_with_the_journey_table(self):
        landing = current_text("README.md")
        for term in ("دليل مثبت على المشكلة", "تشغيل الوكيل في وضع الظل داخل منشأة حقيقية",
                     "إثبات سداد المنشأة مقابل التجربة", "تقييم الاستمرارية وقياس النتائج في اليوم 180",
                     "يُقاس التقدم"):
            self.assertIn(term, landing, term)


if __name__ == "__main__":
    unittest.main()
