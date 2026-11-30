"""MF-01 candidate execution regression. Never runs certificate commands.
Run from proposal directory: python3 -m unittest -v test_observatory_mf01_evidence.py
The hardcoded criteria SHA is a candidate comparison pin, NOT a ratified trust root.
"""
import copy
import hashlib
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator, FormatChecker
from observatory_criteria_loader import load_registry
from observatory_execution_consistency import assess_execution

HERE = Path(__file__).resolve().parent
SOURCE_SHA = "2d413c848cb7f41362bcf057a9af8da70a2be1f2"
REGISTRY_SHA = "2ad3592d714773784bc66507294c294ba0ec54e4837895c9a3d4410223fe28c7"
RELEASE = "bf72fe90290481fbdd0194a3b57cf060105f9540"

def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

class MF01EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.criteria_bytes = (HERE / "observatory-mf01-criteria.json").read_bytes()
        cls.schema_bytes = (HERE / "observatory-criteria.schema.json").read_bytes()
        cls.verdict_schema = json.loads((HERE / "observatory-verdict.schema.json").read_text())
        cls.record = json.loads((HERE / "observatory-mf01-execution.json").read_text())
        cls.criteria = next(iter(load_registry(cls.criteria_bytes, cls.schema_bytes,
            trusted_sha256=REGISTRY_SHA,
            trusted_schema_sha256=hashlib.sha256(cls.schema_bytes).hexdigest(),
            trusted_release=RELEASE).values()))

    def test_source_blob_matches_pinned_release(self):
        candidates = [HERE.parent.parent / "tools" / "space_prob.py", HERE / "tools" / "space_prob.py"]
        source = next((p for p in candidates if p.exists()), None)
        self.assertIsNotNone(source, "requires a checked-out canonical source, not a downloaded assertion")
        self.assertEqual(git_blob(source.read_bytes()), SOURCE_SHA)

    def test_registry_candidate_digest(self):
        self.assertEqual(hashlib.sha256(self.criteria_bytes).hexdigest(), REGISTRY_SHA)
        self.assertEqual(self.criteria["resource_blob"], SOURCE_SHA)
        self.assertEqual(self.criteria["release_commit"], RELEASE)

    def test_evidence_schema_and_consistency(self):
        Draft202012Validator(self.verdict_schema, format_checker=FormatChecker()).validate(self.record)
        self.assertEqual(assess_execution(self.record, self.criteria), "CONSISTENT")
        self.assertEqual(self.record["evidence"]["exit_code"], 0)
        self.assertIn("SELFTEST: 8 of 8", self.record["evidence"]["actual_output"])

    def test_mutated_output_rejected(self):
        bad = copy.deepcopy(self.record)
        bad["evidence"]["actual_output"] += "fabricated line\n"
        self.assertEqual(assess_execution(bad, self.criteria), "INCONSISTENT")

    def test_untrusted_release_rejected(self):
        bad = copy.deepcopy(self.record)
        bad["release_commit"] = "0" * 40
        self.assertEqual(assess_execution(bad, self.criteria), "UNRESOLVED")

    def test_not_run_requires_no_execution_claim(self):
        bad = copy.deepcopy(self.record)
        bad["verdict"] = "NOT_RUN"
        self.assertFalse(Draft202012Validator(self.verdict_schema).is_valid(bad))

if __name__ == "__main__":
    unittest.main()
