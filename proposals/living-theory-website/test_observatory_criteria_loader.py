"""Synthetic adversarial tests; no certificate commands are executed."""
import hashlib
import json
from pathlib import Path
import unittest
from jsonschema import ValidationError
from observatory_criteria_loader import load_registry

SCHEMA = Path(__file__).with_name("observatory-criteria.schema.json").read_bytes()
RELEASE = "a" * 40
def digest(raw):
    return hashlib.sha256(raw).hexdigest()

class CriteriaLoaderTests(unittest.TestCase):
    def setUp(self):
        self.entry = dict(resource_blob="b"*40, resource_path="certs/check.py",
                          command="python check.py", mode="exact", exit_code=0, output="OK")
        self.registry = dict(schema_version=1, release_commit=RELEASE, entries=[self.entry])

    def load(self, raw=None, **overrides):
        if raw is None:
            raw = json.dumps(self.registry).encode()
        args = dict(trusted_sha256=digest(raw), trusted_schema_sha256=digest(SCHEMA),
                    trusted_release=RELEASE)
        args.update(overrides)
        return load_registry(raw, SCHEMA, **args)

    def test_valid(self):
        index = self.load()
        self.assertEqual(index[("certs/check.py", "b"*40, "python check.py")]["release_commit"], RELEASE)

    def test_wrong_pins(self):
        for field in ("trusted_sha256", "trusted_schema_sha256"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.load(**{field: "0"*64})

    def test_wrong_release(self):
        with self.assertRaises(ValueError):
            self.load(trusted_release="c"*40)

    def test_duplicate_keys(self):
        raw = json.dumps(self.registry).replace('"schema_version": 1', '"schema_version": 1, "schema_version": 1').encode()
        with self.assertRaises(ValueError):
            self.load(raw)

    def test_conflicting_entries(self):
        self.registry["entries"].append(dict(self.entry, output="different"))
        with self.assertRaises(ValueError):
            self.load()

    def test_noncanonical_paths(self):
        for path in ("a//b", "a/./b", "a/../b", "/a", "C:/a"):
            self.entry["resource_path"] = path
            with self.subTest(path=path), self.assertRaises((ValueError, ValidationError)):
                self.load()

    def test_mode_contract(self):
        self.entry["mode"] = "exit_only"
        with self.assertRaises(ValidationError):
            self.load()
        del self.entry["output"]
        self.assertEqual(len(self.load()), 1)
        self.entry["mode"] = "exact"
        with self.assertRaises(ValidationError):
            self.load()

if __name__ == "__main__":
    unittest.main()
