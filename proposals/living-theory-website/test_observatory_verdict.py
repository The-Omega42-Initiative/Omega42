"""Synthetic schema regression fixtures; never execute submitted commands."""
import copy
import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

SCHEMA = json.loads(Path(__file__).with_name("observatory-verdict.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())

def fixture():
    return dict(schema_version=1, release_commit="a"*40, manifest_blob="b"*40,
                resource_blob="c"*40, resource_path="records/math/results.json",
                record_id="MF-01", operation="CERTIFICATE_EXECUTED", verdict="PASS",
                reviewer="synthetic-reviewer", evidence=dict(notes="Synthetic fixture",
                command="never executed", interpreter="Python", expected_output="ok",
                actual_output="ok", exit_code=0, executed_at="2026-11-30T05:30:00Z"))

class VerdictTests(unittest.TestCase):
    def test_valid_execution(self):
        self.assertTrue(VALIDATOR.is_valid(fixture()))

    def test_valid_not_run(self):
        v = fixture()
        v.update(verdict="NOT_RUN", evidence={"notes":"Not executed"})
        self.assertTrue(VALIDATOR.is_valid(v))

    def test_missing_execution_fields(self):
        for key in ("command","interpreter","expected_output","actual_output","exit_code","executed_at"):
            with self.subTest(key=key):
                v = fixture()
                del v["evidence"][key]
                self.assertFalse(VALIDATOR.is_valid(v))

    def test_not_run_with_execution_fields(self):
        for key in ("actual_output","exit_code","executed_at"):
            with self.subTest(key=key):
                v = fixture()
                v.update(verdict="NOT_RUN", evidence={"notes":"",key:v["evidence"][key]})
                self.assertFalse(VALIDATOR.is_valid(v))

    def test_invalid_paths(self):
        for path in ("../secret","a/../secret","/absolute","a\\b",""):
            with self.subTest(path=path):
                v = fixture()
                v["resource_path"] = path
                self.assertFalse(VALIDATOR.is_valid(v))

    def test_invalid_timestamp(self):
        v = fixture()
        v["evidence"]["executed_at"] = "not a date"
        self.assertFalse(VALIDATOR.is_valid(v))

    def test_unknown_fields(self):
        v = fixture()
        v["ratified"] = True
        self.assertFalse(VALIDATOR.is_valid(v))

    def test_invalid_fingerprint(self):
        v = fixture()
        v["release_commit"] = "latest"
        self.assertFalse(VALIDATOR.is_valid(v))

if __name__ == "__main__":
    unittest.main()
