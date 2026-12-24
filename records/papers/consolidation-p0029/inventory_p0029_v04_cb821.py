#!/usr/bin/env python3
"""CB-821: reconcile Appendix A of P0029 with the current tree and records/papers/register.json."""
import json, re, pathlib, subprocess
root = pathlib.Path(__file__).resolve().parents[3]
p29 = (root / "records/papers/drafts/OMEGA42-P0029.md").read_text(encoding="utf-8")
appA = p29.split("## Appendix A")[1].split("## Appendix B")[0]
rows = re.findall(r"^\| `([^`]+)` \| (.*?) \| (.*?) \|$", appA, re.M)
print("Appendix A rows:", len(rows), "unique paths:", len({r[0] for r in rows}))
missing = [r[0] for r in rows if not (root / r[0]).exists()]
print("Appendix A paths missing from tree:", missing)
reg = json.loads((root / "records/papers/register.json").read_text(encoding="utf-8"))
entries = reg if isinstance(reg, list) else reg.get("papers", reg.get("entries", []))
bypath = {}
for e in entries:
    if e.get("path"):
        bypath["records/papers/" + e["path"].lstrip("./")] = e
print("register entries:", len(entries), "with a path:", len(bypath))
mism = []
for path, title, status in rows:
    m = re.match(r"(OMEGA42-P\d{4}) (\w+); verification: (.+)", status)
    if not m: continue
    e = bypath.get(path)
    if e is None: mism.append((path, "no register entry by path")); continue
    rid = e.get("id"); st = e.get("status"); ver = (e.get("cobuilder_verification") or {}).get("status")
    if (rid, st, ver) != m.groups():
        mism.append((path, m.groups(), (rid, st, ver)))
print("Appendix A status lines that differ from the register:", len(mism))
for x in mism: print("  ", x)
p29e = [e for e in entries if (e.get("id") or e.get("paper_id")) == "OMEGA42-P0029"]
print("register P0029:", {"version": p29e[0].get("version"), "status": p29e[0].get("status"), "verification": p29e[0]["cobuilder_verification"]["status"], "public_release": p29e[0].get("public_release")} if p29e else None)
md_rp = sorted(str(p.relative_to(root)) for p in (root / "records/papers").rglob("*.md"))
md_rs = sorted(str(p.relative_to(root)) for p in (root / "research/papers").rglob("*.md")) if (root / "research/papers").exists() else []
print("Markdown under records/papers:", len(md_rp), " under research/papers:", len(md_rs), " total:", len(md_rp) + len(md_rs))
inA = {r[0] for r in rows}
notA = [p for p in md_rp + md_rs if p not in inA]
print("Markdown files under the two trees not in Appendix A:", len(notA))
for p in notA: print("  ", p)
docsA = [r[0] for r in rows if r[0].startswith("docs/")]
print("Appendix A docs/ entries:", len(docsA))
