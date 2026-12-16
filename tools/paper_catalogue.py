"""CB540: build public paper catalogue from the authoritative register.
CB-634: richer cards (subject, subtitle, revision note, Co-Builder verification, peer review, release) and subject filters."""
import json, html, re, hashlib
from pathlib import Path

LABELS = {
    "mathematical-foundations": "Mathematical foundations",
    "mathematical-physics": "Mathematical physics",
    "consciousness-and-mind": "Consciousness and mind",
    "philosophy": "Philosophy",
    "methodology": "Methodology",
    "comparative-mathematical-metaphysics": "Comparative research",
    "historical-architecture": "History and architecture",
}


def label(c):
    return LABELS.get(c, c.replace("-", " ").capitalize())


def build(root, out):
    base=Path(root)/"records/papers"
    reg=json.loads((base/"register.json").read_text(encoding="utf-8"))
    dest=Path(out)/"papers"
    dest.mkdir(exist_ok=True)
    rows=[]; cards=[]; seen=set(); cats=[]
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
        for k in ("subtitle","category","cross_categories","cobuilder_verification","peer_review","revision_note"):
            if k in p: row[k]=p[k]
        rows.append(row)
        cat=p.get("category","other"); allc=[cat]+list(p.get("cross_categories",[]))
        for c in allc:
            if c not in cats: cats.append(c)
        ver=p.get("cobuilder_verification") or {"status":"Not yet","note":""}
        sub=f'<p><i>{e(p["subtitle"])}</i></p>' if p.get("subtitle") else ""
        note=f'<p class="note">{e(p["revision_note"])}</p>' if p.get("revision_note") else ""
        cards.append(
            f'<article class="card paper-card-x" data-cats="{e(" ".join(allc), quote=True)}">'
            f'<div class="eyebrow">Ω42-{e(ident.split("-")[1])} · {e(label(cat))} · v{e(p["version"])} · {e(p["status"])}</div>'
            f'<h3>{e(p["title"])}</h3>{sub}{note}'
            f'<dl class="paper-status"><dt>Co-Builder mathematical verification</dt><dd>{e(ver["status"])}'
            + (f' <span class="note">({e(ver["note"])})</span>' if ver.get("note") and ver["status"]!="Not yet" else "") +
            f'</dd><dt>Independent human peer review</dt><dd>{e(p.get("peer_review","Not yet"))}</dd>'
            f'<dt>Public release</dt><dd>Authorized</dd></dl>'
            f'<a href="papers/{name}">Read the paper (Markdown)</a> · <a href="submit.html">Question, test or improve this paper</a></article>')
    (Path(out)/"api/papers.json").write_text(json.dumps({"papers":rows},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if not cards:
        return "<p>No papers registered for release.</p>"
    filt=('<div class="ctas" role="group" aria-label="Filter papers by subject" id="paper-filters">'
          '<button type="button" class="btn ghost" data-cat="" aria-pressed="true">All subjects</button>'
          + "".join(f'<button type="button" class="btn ghost" data-cat="{e(c, quote=True)}" aria-pressed="false">{e(label(c))}</button>' for c in cats)
          + '</div>')
    script=('<script>(function(){var g=document.getElementById("paper-filters");if(!g)return;'
            'g.addEventListener("click",function(ev){var b=ev.target.closest("button");if(!b)return;var c=b.getAttribute("data-cat");'
            '[].forEach.call(g.querySelectorAll("button"),function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});'
            '[].forEach.call(document.querySelectorAll(".paper-card-x"),function(a){a.hidden=!!c&&(" "+a.getAttribute("data-cats")+" ").indexOf(" "+c+" ")<0;});});})();</script>')
    legend=('<p class="note">Co-Builder verification means a second AI reproduced or checked the mathematics. It is not independent human peer review. '
            'Publication is not verification or ratification.</p>')
    return filt+legend+'<div class="grid2" id="paper-cards">'+"".join(cards)+'</div>'+script
