#!/usr/bin/env python3
"""Read-only OmegaWEB registry query CLI. Standard library."""
import argparse,json
from pathlib import Path
def query(records,term="",status=None):
    return [r for r in records if (status is None or r["status"]==status) and term.casefold() in json.dumps(r,ensure_ascii=False).casefold()]
def audit(records):
    ids=[r["id"] for r in records]
    if len(ids)!=len(set(ids)): raise ValueError("duplicate paths")
    return {s:sum(r["status"]==s for r in records) for s in sorted({r["status"] for r in records})}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("registry",type=Path)
    p.add_argument("term",nargs="?",default="")
    p.add_argument("--status")
    p.add_argument("--audit",action="store_true")
    a=p.parse_args()
    records=json.loads(a.registry.read_text(encoding="utf-8"))["records"]
    print(json.dumps(audit(records) if a.audit else query(records,a.term,a.status),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
