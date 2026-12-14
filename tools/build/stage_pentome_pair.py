"""CB-505: stage the CB-504 insertions through the existing authored-document build kit.
This creates unzipped P and C candidates outside the repository, never replaces STABLE files.
Usage: python tools/build/stage_pentome_pair.py --repo . --stage /absolute/new/directory
Without --stage, perform the same in-memory amendment and validation in a temporary directory.
"""
import argparse, hashlib, html, json, re, sys, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from dx import Doc
from docedit import tools

CORE="docs/Omega42_Core_Specification_V335_Rev451_STABLE.docx"
COMP="docs/Omega42_Companion_Document_V335_Rev451_STABLE.docx"
RECORD="records/cobuilder/CB504_CORE_PENTOME_INTEGRATION.md"
MANIFEST="records/cobuilder/CB504_COMPATIBILITY_MANIFEST.json"
ANCHORS=[
 ("P","A","Purpose (L-522)."),
 ("P","B","Note to an AI reader."),
 ("P","C","Strike alternative phrasing. Different anchor"),
 ("P","D","Instruments are selected based on domain characteristics"),
 ("P","E","STABILITY: [unanimous"),
 ("P","F_SR","======= END SR-CAS ASSESSMENT REPORT ======="),
 ("P","F_SN","======= END SNCA ASSESSMENT REPORT ======="),
 ("C","G","This Companion Document is the intellectual architecture"),
]
def require(ok,msg):
    if not ok: raise ValueError(msg)
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def paragraphs(doc):
    return [doc.x[a:b] for a,b in doc.paras()]
def clauses(text):
    matches=list(re.finditer(r"(?m)^Placement ([A-G]):[^\n]*\n",text))
    require([m.group(1) for m in matches]==list("ABCDEFG"),"unexpected placement headings")
    out={}
    for j,m in enumerate(matches):
        end=matches[j+1].start() if j+1<len(matches) else text.index("## Integration instruction")
        out[m.group(1)]=[s for s in text[m.end():end].strip().splitlines() if s and not s.startswith("## ")]
    require(all(out.values()),"empty amendment")
    # F is one authored paragraph covering two review jurisdictions. Place its
    # respective parts in the two original report sections, without changing their formats.
    f=out.pop("F")
    require(len(f)==1 and f[0].count("For SR-CAS,")==1,"unexpected review text")
    sn,sr=f[0].split("For SR-CAS,",1)
    out["F_SN"]=[sn.rstrip()]
    out["F_SR"]=["PenTOME review supplement. For SR-CAS,"+sr]
    # Editorial implementation instruction belongs in the build record, not the Core.
    out["E"]=[out["E"][0].split(" Update checkers together with",1)[0]]
    return out
def amend(root,target):
    require(not sys.flags.optimize,"run Python without -O")
    manifest=json.loads((root/MANIFEST).read_text(encoding="utf-8"))
    pins={x["path"]:x["git_blob"] for group in ("base","candidate") for x in manifest[group]["files"]}
    for p in (CORE,COMP,RECORD):
        require(blob((root/p).read_bytes())==pins[p],"pinned input mismatch: "+p)
    changes=clauses((root/RECORD).read_text(encoding="utf-8"))
    report={"status":"STAGED_NOT_QUALIFIED","placements":[],"input_blobs":{p:pins[p] for p in (CORE,COMP,RECORD)}}
    for label,path in (("P",CORE),("C",COMP)):
        folder=target/label;folder.mkdir()
        with zipfile.ZipFile(root/path) as z:
            for entry in z.infolist():
                p=Path(entry.filename)
                require(not p.is_absolute() and ".." not in p.parts,"unsafe ZIP member")
            z.extractall(folder)
        D=Doc(str(folder)); original=paragraphs(D)
        selected=[(key,anchor) for side,key,anchor in ANCHORS if side==label]
        for key,anchor in selected:
            hits=[t for a,b,t in D.all() if t.startswith(anchor)]
            require(len(hits)==1,"anchor must be unique: "+anchor)
            require(all(not any(t==line for a,b,t in D.all()) for line in changes[key]),"duplicate insertion: "+key)
        # Use ordinary body style, not heading/report delimiter style.
        style=next(t for a,b,t in D.all() if t.startswith(selected[0][1]))
        # Exact prefix offsets avoid substring matches inside embedded source.
        sa,sb,_=next((a,b,t) for a,b,t in D.all() if t==style)
        src=D.x[sa:sb]
        ppr=re.search(r"<w:pPr>.*?</w:pPr>",src,re.S)
        rpr=re.search(r"<w:rPr>.*?</w:rPr>",src[ppr.end() if ppr else 0:],re.S)
        for key,anchor in selected:
            matches=[(a,b) for a,b,t in D.all() if t.startswith(anchor)]
            require(len(matches)==1,"anchor changed or ambiguous: "+anchor)
            _,b=matches[0]
            out="".join("<w:p>"+(ppr.group(0) if ppr else "")+"<w:r>"+(rpr.group(0) if rpr else "")+'<w:t xml:space="preserve">'+html.escape(t,quote=False)+"</w:t></w:r></w:p>" for t in changes[key])
            D.x=D.x[:b]+out+D.x[b:]
            report["placements"].append({"document":label,"placement":key,"anchor":anchor,"inserted_paragraphs":len(changes[key])})
        # Every original paragraph must survive byte-for-byte, in sequence.
        amended=paragraphs(D);j=0;extra=[]
        for p in amended:
            if j<len(original) and p==original[j]:j+=1
            else:extra.append(Doc.text(p))
        expected=[line for key,anchor in selected for line in changes[key]]
        require(j==len(original),"original paragraph changed or lost")
        require(sorted(extra)==sorted(expected),"unexpected inserted paragraph content")
        ET.fromstring(D.x)
        D.save()
        report[label]={"original_paragraphs":len(original),"staged_paragraphs":len(amended),"inserted":len(extra),"document_xml_sha256":hashlib.sha256(Path(D.path).read_bytes()).hexdigest()}
    (target/"CB505_STAGE_RECEIPT.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--repo",type=Path,default=Path("."));p.add_argument("--stage",type=Path)
    a=p.parse_args();root=a.repo.resolve()
    if a.stage:
        dest=a.stage.resolve()
        require(not dest.exists(),"stage path must not exist")
        require(root!=dest and root not in dest.parents,"stage must be outside repository")
        with tempfile.TemporaryDirectory(dir=dest.parent,prefix=".cb505-") as tmp:
            target=Path(tmp)/"pair";target.mkdir()
            report=amend(root,target)
            target.rename(dest)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            report=amend(root,Path(tmp))
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
