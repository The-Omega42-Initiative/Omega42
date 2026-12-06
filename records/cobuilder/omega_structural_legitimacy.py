"""Proposed evidence checklist; does not authenticate evidence or prove claims."""
LEVELS=("observation","reproduction","derivation","robustness","transfer","external_correspondence")
def assess(evidence):
    if set(evidence)-set(LEVELS): raise ValueError("unknown evidence category")
    for key,refs in evidence.items():
        if not isinstance(refs,(list,tuple)) or any(not isinstance(r,str) or not r.strip() for r in refs):
            raise ValueError("expected nonempty reference strings")
    present=tuple(k for k in LEVELS if evidence.get(k))
    missing=tuple(k for k in LEVELS if not evidence.get(k))
    return {"documented":present,"missing":missing,"verified":False}
def selftest():
    cases=[({},()),({"derivation":["proof"]},("derivation",)),({"external_correspondence":["trial"]},("external_correspondence",))]
    for e,want in cases:
        r=assess(e)
        if r["documented"]!=want or r["verified"]: raise RuntimeError("classification failure")
    for e in ({"unknown":["x"]},{"observation":[""]},{"transfer":"x"}):
        try: assess(e)
        except ValueError: continue
        raise RuntimeError("invalid input accepted")
    print("6/6 PASS")
if __name__=="__main__": selftest()
