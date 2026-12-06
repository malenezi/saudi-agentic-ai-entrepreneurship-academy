# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Tests for the venture evidence record validator (tools/check_evidence_records.py).

They prove the record's rules behave as written: stages in order, levels that
need reviewers, simulated evidence kept at founder-reported, and what a public
repository must refuse. They prove nothing about any venture.
"""
import contextlib
import copy
import io
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_evidence_records as ver  # noqa: E402

with open(os.path.join(ROOT, "impact", "examples", "VER-EXAMPLE-001.json"), encoding="utf-8") as _f:
    EXAMPLE = json.load(_f)

SOURCE = "06-case-studies/reference-ventures/saudi-sme-order-operations/VERIFICATION.md"


def item(n, kind, level="founder-reported", reviewers=(), **extra):
    entry = {"id": "E%d" % n, "kind": kind, "description": "An artifact", "source": SOURCE,
             "level": level, "reviewers": list(reviewers), "date": "2027-01-10"}
    entry.update(extra)
    return entry


def real(reached_through, levels="reviewed"):
    """A real record with every stage up to `reached_through` reached, each with the kinds it needs."""
    record = copy.deepcopy(EXAMPLE)
    record.update(id="VER-2027-001", synthetic=False, updated="2027-12-31")
    reviewers = {"founder-reported": [], "reviewed": ["R1"], "verified": ["R1", "R2"]}[levels]
    n = 0
    stages = []
    for name in ver.STAGES:
        if ver.STAGES.index(name) > ver.STAGES.index(reached_through):
            stages.append({"stage": name, "status": "not-started", "evidence": [], "gap": "Nothing yet"})
            continue
        evidence = []
        for kind in sorted(ver.REQUIRED_KINDS[name]):
            checkpoints = [90, 180] if name == "sustained" else [None]
            for cp in checkpoints:
                n += 1
                extra = {"checkpoint": cp} if cp else {}
                if levels == "verified":
                    extra["confirmed_by"] = "customer"
                evidence.append(item(n, kind, levels, reviewers, **extra))
        stages.append({"stage": name, "status": "reached", "date": "2027-02-01", "evidence": evidence})
    record["stages"] = stages
    return record


def problems_of(record, where="records"):
    return ver.check_record(record, where)


def has(problems, text):
    return any(text in p for p in problems)


class ExampleAndFolders(unittest.TestCase):
    def test_example_is_valid_in_examples_only(self):
        self.assertEqual(problems_of(EXAMPLE, "examples"), [])
        self.assertTrue(has(problems_of(EXAMPLE, "records"), "real ventures only"))

    def test_example_shows_its_highest_stage_and_level(self):
        self.assertEqual(ver.highest_reached(EXAMPLE), "agent")
        self.assertEqual(ver.stage_level(EXAMPLE["stages"][1]), "founder-reported")

    def test_repository_folders_pass(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ver.main([]), 0)

    def test_simulated_evidence_cannot_be_raised(self):
        record = copy.deepcopy(EXAMPLE)
        record["stages"][1]["evidence"][0].update(level="reviewed", reviewers=["R1"])
        self.assertTrue(has(problems_of(record, "examples"), "simulated evidence stays founder-reported"))


class StageRules(unittest.TestCase):
    def test_every_stage_can_be_reached_in_a_real_record(self):
        for stage in ver.STAGES:
            self.assertEqual(problems_of(real(stage)), [], stage)

    def test_stages_must_be_five_and_in_order(self):
        record = real("agent")
        record["stages"][0], record["stages"][1] = record["stages"][1], record["stages"][0]
        self.assertTrue(has(problems_of(record), "five stages in order"))

    def test_no_stage_moves_while_an_earlier_one_is_open(self):
        record = real("agent")
        record["stages"][0].update(status="in-progress", gap="More interviews")
        self.assertTrue(has(problems_of(record), "cannot be reached while opportunity is in-progress"))

    def test_a_stopped_stage_closes_the_rest(self):
        record = real("opportunity")
        record["stages"][1] = {"stage": "agent", "status": "stopped", "date": "2027-03-01",
                               "evidence": [item(9, "test-run")], "gap": "Evaluation failed; venture stopped"}
        self.assertEqual(problems_of(record), [])
        record["stages"][2] = {"stage": "deployment", "status": "in-progress", "evidence": [], "gap": "x"}
        self.assertTrue(has(problems_of(record), "cannot be in-progress while agent is stopped"))

    def test_reached_needs_its_kinds_of_evidence(self):
        record = real("commercial")
        record["stages"][3]["evidence"] = [e for e in record["stages"][3]["evidence"] if e["kind"] != "invoice"]
        self.assertTrue(has(problems_of(record), "commercial: reached needs evidence of kind ['invoice']"))

    def test_sustained_needs_both_checkpoints(self):
        record = real("sustained")
        record["stages"][4]["evidence"] = [e for e in record["stages"][4]["evidence"] if e["checkpoint"] == 90]
        self.assertTrue(has(problems_of(record), "both day 90 and day 180"))

    def test_open_stage_states_its_gap_and_empty_stage_holds_nothing(self):
        record = real("agent")
        del record["stages"][2]["gap"]
        self.assertTrue(has(problems_of(record), "says in gap"))
        record = real("agent")
        record["stages"][2]["evidence"] = [item(50, "document")]
        self.assertTrue(has(problems_of(record), "not started holds no evidence"))

    def test_commercial_and_sustained_need_a_reviewer_in_real_records(self):
        self.assertEqual(problems_of(real("deployment", "founder-reported")), [])
        self.assertTrue(has(problems_of(real("commercial", "founder-reported")),
                            "counts only with evidence a reviewer has seen"))


class LevelRules(unittest.TestCase):
    def test_verified_needs_two_reviewers_and_a_confirmer(self):
        self.assertEqual(problems_of(real("sustained", "verified")), [])
        record = real("opportunity", "verified")
        record["stages"][0]["evidence"][0]["reviewers"] = ["R1", "R1"]
        self.assertTrue(has(problems_of(record), "two distinct reviewers"))
        record = real("opportunity", "verified")
        del record["stages"][0]["evidence"][0]["confirmed_by"]
        self.assertTrue(has(problems_of(record), "needs confirmed_by"))

    def test_founder_cannot_review_and_founder_reported_lists_no_reviewer(self):
        record = real("opportunity")
        record["stages"][0]["evidence"][0]["reviewers"] = ["F1"]
        self.assertTrue(has(problems_of(record), "cannot review their own evidence"))
        record = real("opportunity", "founder-reported")
        record["stages"][0]["evidence"][0]["reviewers"] = ["R1"]
        self.assertTrue(has(problems_of(record), "lists no reviewers"))

    def test_weakest_level_is_what_a_stage_shows(self):
        record = real("opportunity")
        record["stages"][0]["evidence"][0].update(level="founder-reported", reviewers=[])
        self.assertEqual(ver.stage_level(record["stages"][0]), "founder-reported")


class PublicRepositoryRules(unittest.TestCase):
    def test_contact_details_and_amounts_are_refused(self):
        record = real("opportunity")
        record["stages"][0]["evidence"][0]["description"] = "Owner at owner@example.com paid 4,500 SAR"
        found = problems_of(record)
        self.assertTrue(has(found, "email address"))
        self.assertTrue(has(found, "exact SAR amount"))

    def test_sources_stay_inside_the_repository(self):
        for source in ("https://example.com/invoice", "../outside.md", "impact/missing.md"):
            record = real("opportunity")
            record["stages"][0]["evidence"][0]["source"] = source
            self.assertTrue(problems_of(record), source)

    def test_consent_and_codes_not_names(self):
        record = real("opportunity")
        record["consent"]["written"] = False
        self.assertTrue(has(problems_of(record), "consent"))
        record = real("opportunity")
        record["founder"] = "Sara Alqahtani"
        self.assertTrue(has(problems_of(record), "founder must be a code"))

    def test_updated_cannot_predate_the_evidence(self):
        record = real("opportunity")
        record["updated"] = "2027-01-01"
        self.assertTrue(has(problems_of(record), "updated is earlier"))


if __name__ == "__main__":
    unittest.main()
