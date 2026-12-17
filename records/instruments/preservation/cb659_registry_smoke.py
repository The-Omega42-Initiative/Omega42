"""CB659 smoke checks, execute from pinned CB524 instrument directory.
Not a full algorithm qualification or ordinary AI benchmark."""
import json
import pentome_unified_cb524 as U
requests={
"pentome.population":{"depth":8},
"pentome.retrieve":{"depth":3,"index":0},
"pentome.locate":{"depth":2,"point":["0","0"]},
"pentome.infer":{"depth1":["1/2","1/2"],"depth2":["1/4","1/4","1/4","1/8","1/8"]},
"pentome.inquire":{"codes":["00","01","10","11"]},
"pentome.residual":{"depth":3,"values":[[0,2]]},
"pentome.weighted_inquire":{"depth":2,"horizon":8},
"pentome.graph":{"vertices":3,"modulus":9,"edges":[[0,1,2],[1,2,3],[2,0,3]]},
"pentome.cyclotomic_retrieve":{"depth":3,"index":0},
"pentome.cyclotomic_orders":{"depth":2},
"observe.channelCensus":{"m":9,"set":[0,2,3,4]},
"inquire.oneBitOptimum":{"set":[0,2,3,4]},
"code.analyse":{"q":3,"rows":[[1,0],[0,1],[1,1]]},
"realize.recurrence":{"p":3,"sequence":[1,1,2,0,2,2,1,0,1,1,2,0],"maxOrder":4},
"realize.traceClasses":{"m":9,"n":24},
"observe.historyPartition":{"histories":[[1],[1],[2]]},
"inquire.minimaxExperiment":{"predictions":[[0,0,0],[0,1,1]]},
"code.compatibleHistories":{"histories":[[0,0],[1,1]],"observed":[0,1],"errors":1},
"realize.shortestFinitePath":{"transitions":[[1],[1],[2]],"start":0,"target":2}
}
registry=U.execute({"operation":"registry","input":{}})
assert set(registry["result"])==set(requests)
out={}
for op,inp in requests.items():
    q={"operation":op,"input":inp};r=U.execute(q)
    valid=r.get("receipt",{}).get("request_sha256")==U.digest(q) and r.get("receipt",{}).get("response_sha256")==U.digest({k:v for k,v in r.items() if k!="receipt"})
    out[op]={"execution":r["execution"],"receipt_valid":valid,"input":inp,"response":r}
print(json.dumps({"registry_count":len(requests),"executed":sum(x["execution"]=="EXECUTED" for x in out.values()),"valid_receipts":sum(x["receipt_valid"] for x in out.values()),"cases":out},indent=2))
