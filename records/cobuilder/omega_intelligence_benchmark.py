"""Validate proposed benchmark manifest and summarize paired binary outcomes."""
import json
from pathlib import Path
def validate(d):
    if len(set(d["arms"]))!=5:raise ValueError("arms")
    ids=[t["id"] for t in d["tasks"]]
    if len(ids)!=len(set(ids)) or not ids:raise ValueError("task IDs")
    if any(not t["prompt"] or not t["key"] for t in d["tasks"]):raise ValueError("missing fields")
def paired(a,b):
    if len(a)!=len(b) or not a or any(x not in (0,1) for x in a+b):raise ValueError("paired binary scores")
    win=sum(y>x for x,y in zip(a,b));loss=sum(y<x for x,y in zip(a,b))
    return dict(n=len(a),wins=win,losses=loss,ties=len(a)-win-loss,difference=(win-loss)/len(a))
if __name__=="__main__":
    validate(json.loads(Path(__file__).with_name("omega_intelligence_benchmark_pilot.json").read_text()))
    if paired([0,1,1,0],[1,0,1,1])!=dict(n=4,wins=2,losses=1,ties=1,difference=.25):raise RuntimeError("selftest")
    print("PASS")
