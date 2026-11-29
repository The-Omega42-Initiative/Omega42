#!/usr/bin/env python3
"""Offline Observatory integrity check; does not execute mathematical certificates."""
import hashlib, json, pathlib, sys
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def validate(root, register):
    m=json.loads((root/"observatory-resource-manifest.json").read_text(encoding="utf-8"))
    assert m["schema_version"] == 1
    assert m["status"] == "PROPOSAL_NOT_DEPLOYED"
    raw=register.read_bytes()
    assert blob(raw)==m["canonical_register"]["blob"], "register mismatch"
    rows=json.loads(raw)["results"]
    assert len(rows)==len({r["id"] for r in rows})==m["canonical_register"]["count"]
    seen=set()
    for r in m["resources"]:
        name=r["path"]
        assert pathlib.Path(name).name==name and name not in seen
        seen.add(name)
        assert blob((root/name).read_bytes())==r["git_blob"], name
    print(f"PASS: {len(rows)} register IDs; {len(seen)} resource blobs. No certificates executed.")
if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("Usage: python3 observatory-validate.py PATH_TO_PINNED_RESULTS_JSON (do not use python -O)")
    if not __debug__:
        sys.exit("Assertions must be enabled")
    validate(pathlib.Path(__file__).resolve().parent,pathlib.Path(sys.argv[1]))
