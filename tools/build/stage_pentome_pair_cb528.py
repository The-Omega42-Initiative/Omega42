"""Stage ratified H/I alongside original A-G; preserve CB505 and stable DOCX."""
import stage_pentome_pair as S
old=S.clauses
def clauses(text):
    h="## Placement H —"
    i="## Placement I —"
    end="## Integration instruction"
    if any(text.count(k)!=1 for k in (h,i,end)):
        raise ValueError("amendment boundaries not unique")
    a,b=text.split(h)
    hbody,tail=b.split(end)
    _,ibody=tail.split(i)
    out=old(a+"\n"+end+"\n")
    harvest=next(x for x in hbody.strip().splitlines() if x.startswith("**Research paper harvesting"))
    out["A"].append(harvest.replace("**",""))
    out["E"].append("PAPER HARVEST and ASSESS ASSIMILATION: NEW / EXTEND / DEFER / NONE; record reasons, evidence, affected components and required verification. Preserve frozen answer and signature.")
    rule=next(x for x in ibody.strip().splitlines() if x.startswith("Within existing placements"))
    out["C"].append(rule.split(" Candidate only;")[0])
    return out
S.clauses=clauses
S.MANIFEST="records/cobuilder/CB528_COMPATIBILITY_MANIFEST.json"
if __name__=="__main__": S.main()
