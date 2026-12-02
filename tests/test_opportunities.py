# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Tests for the Opportunity Exchange validator (tools/check_opportunities.py).

They prove the registry's rules behave as written: what a public repository
must refuse, which status steps are legal, and what each later status needs.
They prove nothing about whether any opportunity is real.
"""
import copy
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_opportunities as exchange  # noqa: E402

with open(os.path.join(ROOT, "opportunities", "examples", "OPP-EXAMPLE-001.json"), encoding="utf-8") as _f:
    EXAMPLE = json.load(_f)


def problems_of(record, where="records", denylist=()):
    return exchange.check_record(record, where, list(denylist))


def at(status, **changes):
    """The example moved to a status along the legal path, with the evidence that status needs."""
    path = ["SUBMITTED", "SCREENING", "VALIDATED", "AVAILABLE", "MATCHED", "IN_DEVELOPMENT", "PILOTING", "RESOLVED"]
    record = copy.deepcopy(EXAMPLE)
    record["synthetic"] = False
    record["status_history"] = [{"status": s, "date": "2027-01-%02d" % (i + 1)} for i, s in
                                enumerate(path[:path.index(status) + 1])]
    record["status"] = status
    record["validation"] = {"reviewers": ["R1", "R2"], "host_agreement_signed": True,
                            "evidence": [{"kind": "observation", "description": "Walked the process on site",
                                          "seen_by_reviewer": True}]}
    record["impact"]["evidence"] = "seen"
    record.update(changes)
    return record


class RecordRules(unittest.TestCase):
    def test_example_is_valid_in_examples_but_not_in_records(self):
        self.assertEqual(problems_of(EXAMPLE, "examples"), [])
        self.assertTrue(any("examples/" in p for p in problems_of(EXAMPLE, "records")))

    def test_confidential_is_refused_outright(self):
        record = dict(EXAMPLE, classification="confidential")
        self.assertIn("never be in the repository", problems_of(record)[0])

    def test_every_status_on_the_legal_path_validates(self):
        for status in ["SUBMITTED", "SCREENING", "VALIDATED", "AVAILABLE", "MATCHED",
                       "IN_DEVELOPMENT", "PILOTING", "RESOLVED"]:
            record = at(status)
            if status in ("SUBMITTED", "SCREENING"):
                record["validation"] = {"reviewers": [], "evidence": [], "host_agreement_signed": False}
                record["impact"]["evidence"] = "claimed"
            self.assertEqual(problems_of(record), [], status)

    def test_skipped_and_illegal_steps_are_refused(self):
        record = at("SCREENING")
        record["status_history"].append({"status": "AVAILABLE", "date": "2027-02-01"})
        record["status"] = "AVAILABLE"
        self.assertTrue(any("illegal transition SCREENING -> AVAILABLE" in p for p in problems_of(record)))
        record = at("SUBMITTED")
        record["status_history"][0]["status"] = "SCREENING"
        record["status"] = "SCREENING"
        self.assertTrue(any("must start at SUBMITTED" in p for p in problems_of(record)))

    def test_status_must_match_history(self):
        record = at("SCREENING")
        record["status"] = "SUBMITTED"
        self.assertTrue(any("does not match" in p for p in problems_of(record)))

    def test_validated_needs_two_reviewers_and_seen_evidence(self):
        record = at("VALIDATED")
        record["validation"]["reviewers"] = ["R1", "R1"]
        self.assertTrue(any("two distinct reviewers" in p for p in problems_of(record)))
        record = at("VALIDATED")
        record["validation"]["evidence"][0]["seen_by_reviewer"] = False
        self.assertTrue(any("evidence item a reviewer has seen" in p for p in problems_of(record)))
        record = at("VALIDATED")
        record["impact"]["evidence"] = "claimed"
        self.assertTrue(any("impact evidence" in p for p in problems_of(record)))

    def test_matched_needs_signed_host_agreement(self):
        record = at("MATCHED")
        record["validation"]["host_agreement_signed"] = False
        self.assertTrue(any("host_agreement_signed" in p for p in problems_of(record)))
        self.assertEqual(problems_of(at("AVAILABLE", validation=dict(at("AVAILABLE")["validation"],
                                                                      host_agreement_signed=False))), [])

    def test_consent_is_required(self):
        record = at("SUBMITTED")
        record["consent"] = {"written": False, "date": "2027-01-01"}
        self.assertTrue(any("consent" in p for p in problems_of(record)))
        del record["consent"]
        self.assertTrue(any("consent" in p for p in problems_of(record)))

    def test_unknown_fields_and_bad_values_are_refused(self):
        record = at("SUBMITTED")
        record["owner_phone"] = "x"
        self.assertTrue(any("not allowed" in p for p in problems_of(record)))
        record = at("SUBMITTED")
        record["impact"]["band"] = "huge"
        self.assertTrue(any("impact needs a band" in p for p in problems_of(record)))
        record = at("SUBMITTED")
        record["problem"] = "x" * 1501
        self.assertTrue(any("longer than" in p for p in problems_of(record)))


class PublicRepositoryPrivacy(unittest.TestCase):
    def refused(self, text, classification="public"):
        record = at("SUBMITTED", classification=classification, problem=text)
        return problems_of(record)

    def test_contact_details_and_long_digit_runs(self):
        self.assertTrue(any("email" in p for p in self.refused("Write to owner@example.com")))
        self.assertTrue(any("digit run" in p for p in self.refused("Call 0557777777")))
        self.assertTrue(any("digit run" in p for p in self.refused("Call 055 777 7777")))
        self.assertTrue(any("digit run" in p for p in self.refused("اتصل على ٠٥٥٧٧٧٧٧٧٧")))
        self.assertTrue(any("digit run" in p for p in self.refused("CR 1010123456")))
        self.assertTrue(any("IBAN" in p for p in self.refused("SA0380000000608010167519")))

    def test_ordinary_numbers_pass(self):
        self.assertEqual(self.refused("About 120 messages a day, two staff, 40 orders"), [])

    def test_anonymized_forbids_exact_amounts_and_links(self):
        self.assertTrue(any("band" in p for p in self.refused("Costs 12,500 SAR a month", "anonymized")))
        self.assertTrue(any("band" in p for p in self.refused("يكلف ٣٠٠٠ ريال", "anonymized")) or
                        any("band" in p for p in self.refused("يكلف 3000 ريال", "anonymized")))
        self.assertTrue(any("links" in p for p in self.refused("See https://shop.example", "anonymized")))
        self.assertEqual(self.refused("Costs 12,500 SAR a month", "public"), [])

    def test_private_denylist_is_applied_from_outside_the_repository(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "names.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write("# private\nMahmasa Sidra\n")
            os.environ["SAAEA_OPP_DENYLIST"] = path
            try:
                names = exchange.load_denylist()
                self.assertTrue(any("denylist" in p for p in problems_of(
                    at("SUBMITTED", problem="Mahmasa Sidra loses orders"), denylist=names)))
            finally:
                del os.environ["SAAEA_OPP_DENYLIST"]
        self.assertEqual(exchange.load_denylist(), [])


class PointersAndWithdrawal(unittest.TestCase):
    POINTER = {"schema_version": "1", "id": "OPP-2027-007", "classification": "confidential-pointer",
               "status": "SUBMITTED", "status_history": [{"status": "SUBMITTED", "date": "2027-01-05"}],
               "consent": {"written": True, "date": "2027-01-05"}, "industry": "Logistics",
               "available_under_agreement": True}

    def test_pointer_is_valid_and_carries_nothing_else(self):
        self.assertEqual(problems_of(self.POINTER), [])
        leaky = dict(self.POINTER, problem="Trucks wait at the gate")
        self.assertTrue(any("not allowed for confidential-pointer" in p for p in problems_of(leaky)))

    def test_withdrawn_record_is_a_tombstone(self):
        tomb = {"schema_version": "1", "id": "OPP-2027-007", "status": "WITHDRAWN",
                "status_history": [{"status": "SUBMITTED", "date": "2027-01-05"},
                                   {"status": "WITHDRAWN", "date": "2027-01-09"}]}
        self.assertEqual(problems_of(tomb), [])
        self.assertTrue(any("keeps only" in p for p in problems_of(dict(tomb, problem="still here"))))


class RegistryOnDisk(unittest.TestCase):
    def test_the_shipped_registry_is_clean_and_honestly_empty(self):
        problems, records = exchange.check_registry(denylist=[])
        self.assertEqual(problems, [])
        self.assertEqual(records, [], "records/ must stay empty until a real, consented opportunity exists")
        self.assertEqual(exchange.summary(records).splitlines()[0], "0 opportunities, 0 validated")

    def test_file_name_and_duplicates(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "records"))
            record = at("SUBMITTED", id="OPP-2027-001")
            for name in ("OPP-2027-001.json", "OPP-2027-002.json"):
                with open(os.path.join(root, "records", name), "w", encoding="utf-8") as f:
                    json.dump(record, f)
            problems, _ = exchange.check_registry(root, denylist=[])
            self.assertTrue(any("file name must be the record id" in p for p in problems))
            self.assertTrue(any("duplicate id" in p for p in problems))

    def test_every_field_the_validator_knows_is_documented(self):
        with open(os.path.join(ROOT, "opportunities", "README.md"), encoding="utf-8") as f:
            text = f.read()
        for field in exchange.FIELDS + exchange.POINTER_FIELDS:
            self.assertIn("`%s`" % field, text, field)
        for status in exchange.STATUSES:
            self.assertIn(status, text, status)


if __name__ == "__main__":
    unittest.main()
