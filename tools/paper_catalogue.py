"""CB540: build public paper catalogue from the authoritative register."""
import json, html, re, hashlib
from pathlib import Path

def build(root, out):
    base=Path(root)/"records/papers"
    reg=json.loads((base/"register.json").read_text(encoding="utf-8"))
    dest=Path(out)/"papers"
    dest.mkdir(exist_ok=True)
    rows=[]; cards=[]; seen=set()
    e=html.escape
    for p in reg["papers"]:
        ident=p["id"]
        if not re.fullmatch(r"OMEGA42-P[0-9]{4,}",ident) or ident in seen:
            raise ValueError("invalid or duplicate paper ID")
        seen.add(ident)
        if p.get("public_release") is not True: continue
        src=(base/p["path"]).resolve()
        if not src.is_relative_to(base.resolve()) or src.suffix!=".md" or not src.is_file():
            raise ValueError("invalid paper source: "+ident)
        data=src.read_bytes()
        name=ident+".md"
        (dest/name).write_bytes(data)
        row={k:p[k] for k in ("id","title","version","status")}
        row.update(path="papers/"+name,sha256=hashlib.sha256(data).hexdigest())
        rows.append(row)
        cards.append(f'<article class="card"><div class="eyebrow">{e(ident)} · {e(p["status"])} · v{e(p["version"])}</div><h3>{e(p["title"])}</h3><p>Publication is not verification or ratification.</p><a href="papers/{name}">Read paper (Markdown)</a> · <a href="submit.html">Question, test or improve this paper</a></article>')
    (Path(out)/"api/papers.json").write_text(json.dumps({"papers":rows},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return "".join(cards) or "<p>No papers registered for release.</p>"
