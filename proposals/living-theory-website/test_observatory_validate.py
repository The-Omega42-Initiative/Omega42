"""Synthetic regression tests; no mathematical certificates executed.
Run with python3 -m unittest discover -s . -p test_observatory_validate.py
Repeat with python3 -O.
"""
import importlib.util
import json
import pathlib
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("validator", pathlib.Path(__file__).with_name("observatory-validate.py"))
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name)
        self.register = self.root / "register.json"
        self.register.write_text(json.dumps({"results": [{"id": "TEST-1"}]}))
        self.resource = self.root / "resource.txt"
        self.resource.write_bytes(b"synthetic fixture")
        self.manifest = {"schema_version": 1, "status": "PROPOSAL_NOT_DEPLOYED",
                         "canonical_register": {"blob": validator.blob(self.register.read_bytes()), "count": 1},
                         "resources": [{"path": self.resource.name, "git_blob": validator.blob(self.resource.read_bytes())}]}

    def run_validation(self):
        (self.root / "observatory-resource-manifest.json").write_text(json.dumps(self.manifest))
        validator.validate(self.root, self.register)

    def test_valid(self):
        self.run_validation()

    def test_resource_tamper(self):
        self.resource.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "resource mismatch"):
            self.run_validation()

    def test_register_tamper(self):
        self.register.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "register mismatch"):
            self.run_validation()

    def test_duplicate_ids(self):
        self.register.write_text(json.dumps({"results": [{"id": "TEST-1"}, {"id": "TEST-1"}]}))
        self.manifest["canonical_register"] = {"blob": validator.blob(self.register.read_bytes()), "count": 2}
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            self.run_validation()

    def test_duplicate_resource(self):
        self.manifest["resources"] *= 2
        with self.assertRaisesRegex(ValueError, "duplicate resource"):
            self.run_validation()

    def test_traversal(self):
        self.manifest["resources"][0]["path"] = "../resource.txt"
        with self.assertRaisesRegex(ValueError, "invalid or duplicate"):
            self.run_validation()

    def test_wrong_schema(self):
        self.manifest["schema_version"] = 2
        with self.assertRaisesRegex(ValueError, "unsupported schema"):
            self.run_validation()

    def test_wrong_status(self):
        self.manifest["status"] = "RATIFIED"
        with self.assertRaisesRegex(ValueError, "unexpected status"):
            self.run_validation()

if __name__ == "__main__":
    unittest.main()
