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
  wording     optional: SHA-256 of the plain-language text shown with the result (UTF-8, NFC), so that a change of
              wording is detected as well as a change of the mathematics (ChatGPT, 70c447ae). The receipt checks that the
              words are the ones kept; whether they say what the result says is a separate check.
Canonical JSON: sorted keys, ASCII escaping, separators "," and ":", no NaN or infinity.

The receipt checks consistency against a receipt kept earlier. It does not certify who made a result, nor that the
mathematics is true.
"""
import hashlib
import json
import unicodedata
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


def wording_digest(text):
    if type(text) is not str:
        raise ValueError("wording must be text")
    return hashlib.sha256(unicodedata.normalize("NFC", text).encode("utf-8")).hexdigest()


def outer_receipt(request, response, package=None, wording=None):
    rec = {"spec": SPEC, "submitted": digest(request), "returned": digest(response),
           "package": package_digest() if package is None else package}
    if wording is not None:
        rec["wording"] = wording_digest(wording)
    return rec


def inner_view(response):
    """The returned JSON as the 0.4 engine digested it (see above). None when the response lacks a well-formed engine
    record (0.5.7: a malformed field is a mismatch, never an exception; ChatGPT, 70c447ae)."""
    eng = response.get("engine") if isinstance(response, dict) else None
    if not isinstance(eng, dict) or type(eng.get("engine_version")) is not str:
        return None
    r = {k: v for k, v in response.items() if k not in ("trace", "engine", "coverage")}
    r["version"] = eng["engine_version"]
    return r


def _safe(f, *a):
    try:
        return f(*a)
    except (ValueError, TypeError, KeyError, AttributeError):
        return None


def check(request, response, receipt, rerun=None, wording=None):
    """Compare a kept receipt with a request and a result. With rerun (a function request -> response), the request is
    executed again and the new result must give the same receipt. With wording, the text shown with the result must be
    the text kept. Returns a dict of named checks and a verdict. Malformed input gives MISMATCH, never an exception."""
    if not isinstance(receipt, dict):
        return {"receipt": False, "verdict": "MISMATCH"}
    d_resp = _safe(digest, response)
    out = {"spec": receipt.get("spec") == SPEC,
           "submitted": (_safe(digest, request) or 0) == receipt.get("submitted"),
           "returned": d_resp is not None and d_resp == receipt.get("returned"),
           "package": receipt.get("package") == package_digest()}
    if isinstance(response, dict) and ("trace" in response or "engine" in response):
        view, tr = inner_view(response), response.get("trace")
        out["inner"] = view is not None and isinstance(tr, dict) and _safe(digest, view) == tr.get("response_sha256")
    if "wording" in receipt or wording is not None:
        out["wording"] = (_safe(wording_digest, wording) or 0) == receipt.get("wording")
    if rerun is not None:
        out["replay"] = (_safe(lambda: digest(rerun(request))) or 0) == receipt.get("returned")
    out["verdict"] = "MATCH" if all(out.values()) else "MISMATCH"
    return out
