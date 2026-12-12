#!/usr/bin/env python3
"""CB-412 proposed M209/M214/M270 delivery gate; run from a repository checkout.
Inputs: explicitly frozen domain, exact delivered THE ANSWER text (not whole output),
and the typed values actually printed in the delivered record. No prose parser.
Never replaces the frozen canonical reference. No network or write side effects.
"""
import argparse, hashlib, importlib.util, json, pathlib, sys

def load_reference(path):
    spec = importlib.util.spec_from_file_location("canonical_reference", path)
    cr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cr)
    return cr

def reference(cr, domain, answer):
    n, e = cr.navigate(domain), cr.navigate(answer)
    return {
        "script_sha256": cr.script_sha256(),
        "domain_sha256": cr.domain_sha256(domain),
        "substrate_sha256": cr.substrate_sha256(n["content"]),
        "answer_bytes_sha256": hashlib.sha256(answer.encode("utf-8")).hexdigest(),
        "n": [n[k] for k in ("n1","n2","n3")],
        "r": [n[k] for k in ("r1","r2","r3")],
        "anchor": n["anchor"],
        "arms": [n[k] for k in ("yang_i","yin_i","fourd_i","antipode_i")],
        "echo_n": [e[k] for k in ("n1","n2","n3")],
        "echo_r": [e[k] for k in ("r1","r2","r3")],
        "echo_anchor": e["anchor"],
        "sas": cr.sas(n["anchor"],e["anchor"]),
        "acs": cr.acs(n["anchor"],e["anchor"])[0]
    }

def exact_equal(a,b):
    if type(a) is not type(b): return False
    if isinstance(a,list): return len(a)==len(b) and all(exact_equal(x,y) for x,y in zip(a,b))
    return a==b

def gate(cr,domain,answer,reported):
    expected=reference(cr,domain,answer)
    if not domain.strip() or not answer.strip(): return {"status":"BLOCK","reason":"empty frozen domain or answer"}
    if not isinstance(reported,dict): return {"status":"BLOCK","reason":"report must be a mapping"}
    mismatches=[{"field":k,"expected":v,"reported":reported.get(k),"missing":k not in reported}
                for k,v in expected.items() if k not in reported or not exact_equal(v,reported[k])]
    return {"status":"BLOCK" if mismatches else "MATCH","mismatches":mismatches,"computed":expected,
            "scope":"typed report only; not proof of meaning or narrative entailment"}

def selftest(cr):
    domain="What is a Human Being?"
    answer="Human beings observe and interpret relationships."
    ref=reference(cr,domain,answer)
    assert ref["n"]==[2,9,3] and ref["anchor"]==1 # frozen srcas_run known answer
    assert gate(cr,domain,answer,ref)["status"]=="MATCH"
    for k,v in ref.items():
        if isinstance(v,list): bad=[v[0]+1]+v[1:]
        elif isinstance(v,int): bad=v+1
        elif isinstance(v,float): bad=v+0.125
        else: bad="0"*64 if v!="0"*64 else "1"*64
        assert gate(cr,domain,answer,{**ref,k:bad})["status"]=="BLOCK",k
        assert gate(cr,domain,answer,{x:y for x,y in ref.items() if x!=k})["status"]=="BLOCK",k
    assert gate(cr,domain,answer+" ",ref)["status"]=="BLOCK"
    assert gate(cr,domain+" Different question.",answer,ref)["status"]=="BLOCK"
    assert gate(cr,domain,answer,{**ref,"anchor":True})["status"]=="BLOCK"
    assert gate(cr,"",answer,ref)["status"]=="BLOCK"
    return {"fields":len(ref),"checks":2+2*len(ref)+4}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference",required=True)
    p.add_argument("--domain");p.add_argument("--answer");p.add_argument("--reported");p.add_argument("--selftest",action="store_true")
    a=p.parse_args();cr=load_reference(a.reference)
    if a.selftest: print(json.dumps(selftest(cr)));sys.exit(0)
    if not all((a.domain,a.answer,a.reported)): p.error("domain, answer and reported required")
    d=pathlib.Path(a.domain).read_bytes().decode("utf-8");e=pathlib.Path(a.answer).read_bytes().decode("utf-8")
    out=gate(cr,d,e,json.loads(pathlib.Path(a.reported).read_text(encoding="utf-8")))
    print(json.dumps(out,indent=2));sys.exit(0 if out["status"]=="MATCH" else 2)
