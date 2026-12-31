"""Upsert verdict objects (JSON list on stdin) into verdicts_07.json, keeping batch order."""
import json, sys
B = json.load(open("records/cobuilder/cb938/batch_07.json"))
P = "records/cobuilder/cb938/verdicts_07.json"
try: V = {v["investigation"]: v for v in json.load(open(P))}
except FileNotFoundError: V = {}
base = lambda x: {"investigation": x["investigation"], "files": x["files"], "commits": x["commits"],
  "verdict": "NOT YET RECOMPUTED", "recomputed": [], "not_recomputed": [{"statement": "all", "reason": "not reached in this pass"}],
  "scripts": [], "prior": "", "contribution": "", "superseded_by": "", "significance": "", "destination": "", "note": ""}
for n in json.loads(sys.stdin.read() or "[]"):
    x = next(b for b in B if b["investigation"] == n["investigation"])
    e = V.get(n["investigation"]) or base(x); e.update(n); e["files"] = x["files"]; e["commits"] = x["commits"]; V[n["investigation"]] = e
out = [V.get(b["investigation"]) or base(b) for b in B]
json.dump(out, open(P, "w"), indent=1, ensure_ascii=False); json.load(open(P))
print(sum(1 for o in out if not (o["verdict"] == "NOT YET RECOMPUTED" and o["not_recomputed"][0]["reason"] == "not reached in this pass")), "of", len(out), "done")
