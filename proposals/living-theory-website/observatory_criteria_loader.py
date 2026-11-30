"""Candidate registry loader. Trust pins must come from an independent release channel."""
import hashlib
import json
import re
from jsonschema import Draft202012Validator

def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result

def _decode(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)

def load_registry(raw, schema_raw, *, trusted_sha256, trusted_schema_sha256, trusted_release):
    """Return criteria indexed by (resource path, blob, command); never execute."""
    for data, pin in ((raw, trusted_sha256), (schema_raw, trusted_schema_sha256)):
        if not re.fullmatch(r"[0-9a-f]{64}", pin) or hashlib.sha256(data).hexdigest() != pin:
            raise ValueError("Untrusted bytes")
    schema = _decode(schema_raw)
    registry = _decode(raw)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(registry)
    if registry["release_commit"] != trusted_release:
        raise ValueError("Release mismatch")
    index = {}
    for entry in registry["entries"]:
        path = entry["resource_path"]
        if any(part in ("", ".", "..") for part in path.split("/")) or ":" in path:
            raise ValueError("Noncanonical resource path")
        key = (path, entry["resource_blob"], entry["command"])
        if key in index:
            raise ValueError("Conflicting certificate criteria")
        index[key] = dict(entry, release_commit=trusted_release)
    return index
