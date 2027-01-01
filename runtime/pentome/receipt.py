"""Detached outer receipt for a PenTOME result (0.5.7; ChatGPT, 9bb57b9f item 2). Python 3, standard library only.

A response carries two digests made by the engine:
  request_sha256         over the normalized parameters (the gateway adds verification = EXHAUSTIVE)
  trace.request_sha256   over the normalized envelope {"op": "investigate", "params": ...}
  trace.response_sha256  the INNER receipt: made by the 0.4 engine before the 0.5 wrapper changed "version" and added
                         "engine", and before the gateway added "coverage". It reproduces from the returned JSON by
                         removing "trace", "engine" and "coverage" and restoring "version" to engine.engine_version.
The returned JSON as a whole is not covered by any of them. The outer receipt covers it:
  submitted   SHA-256 of the request exactly as submitted (canonical JSON)
  returned    SHA-256 of the entire returned JSON, trace included (canonical JSON)
  package     SHA-256 of the package's VERSION.json (null when run from the source tree, not from a package)
Canonical JSON: sorted keys, ASCII escaping, separators "," and ":", no NaN or infinity.

The receipt checks consistency against a receipt kept earlier. It does not certify who made a result, nor that the
mathematics is true.
"""
import hashlib
import json
from pathlib import Path

SPEC = "outer-v1"
ROOT = Path(__file__).resolve().parent


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def package_digest(root=ROOT):
    v = root.parent / "VERSION.json"
    return hashlib.sha256(v.read_bytes()).hexdigest() if v.is_file() else None


def outer_receipt(request, response, package=None):
    return {"spec": SPEC, "submitted": digest(request), "returned": digest(response),
            "package": package_digest() if package is None else package}


def inner_view(response):
    """The returned JSON as the 0.4 engine digested it (see above)."""
    r = {k: v for k, v in response.items() if k not in ("trace", "engine", "coverage")}
    r["version"] = response["engine"]["engine_version"]
    return r


def check(request, response, receipt, rerun=None):
    """Compare a kept receipt with a request and a result. With rerun (a function request -> response), the request is
    executed again and the new result must give the same receipt. Returns a dict of named checks and a verdict."""
    out = {"spec": receipt.get("spec") == SPEC,
           "submitted": receipt.get("submitted") == digest(request),
           "returned": receipt.get("returned") == digest(response),
           "package": receipt.get("package") == package_digest()}
    if "trace" in response and "engine" in response:
        out["inner"] = digest(inner_view(response)) == response["trace"].get("response_sha256")
    if rerun is not None:
        out["replay"] = digest(rerun(request)) == receipt.get("returned")
    out["verdict"] = "MATCH" if all(out.values()) else "MISMATCH"
    return out
