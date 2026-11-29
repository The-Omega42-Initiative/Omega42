#!/usr/bin/env python3
"""Offline Observatory integrity check; does not execute mathematical certificates."""
import hashlib, json, pathlib, sys
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate(root, register):
    m=json.loads((root/"observatory-resource-manifest.json").read_text(encoding="utf-8"))
    require(m["schema_version"] == 1, "unsupported schema")
    require(m["status"] == "PROPOSAL_NOT_DEPLOYED", "unexpected status")
    raw=register.read_bytes()
    require(blob(raw)==m["canonical_register"]["blob"], "register mismatch")
    rows=json.loads(raw)["results"]
    require(len(rows)==len({r["id"] for r in rows})==m["canonical_register"]["count"], "register count or duplicate ID mismatch")
    seen=set()
    for r in m["resources"]:
        name=r["path"]
        require(pathlib.Path(name).name==name and name not in seen and name not in ("", ".", ".."), "invalid or duplicate resource path")
        seen.add(name)
        require(blob((root/name).read_bytes())==r["git_blob"], "resource mismatch: "+name)
    print(f"PASS: {len(rows)} register IDs; {len(seen)} resource blobs. No certificates executed.")
if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("Usage: python3 observatory-validate.py PATH_TO_PINNED_RESULTS_JSON")
    validate(pathlib.Path(__file__).resolve().parent,pathlib.Path(sys.argv[1]))
