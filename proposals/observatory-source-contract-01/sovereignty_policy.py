"""Proposal only. Pure policy reducer; authentication must be supplied by trusted host.
Never derive authority from submitted JSON. No canonical writes."""
OPS = {"ORIGINATOR_VETO":"VETOED","ORIGINATOR_OVERRIDE":"OVERRIDDEN",
       "ORIGINATOR_SUSPEND":"SUSPENDED","ORIGINATOR_REINSTATE":"UNDER_REVIEW",
       "ORIGINATOR_RATIFY":"RATIFIED"}
def apply(record, operation, *, authenticated_originator=False):
    if authenticated_originator is not True:
        raise PermissionError("Trusted Originator authentication required")
    if operation not in OPS:
        raise ValueError("Unknown operation")
    if operation == "ORIGINATOR_REINSTATE" and record["status"] != "SUSPENDED":
        raise ValueError("Not suspended")
    return {**record, "status": OPS[operation],
            "history": [*record.get("history", []),
                        {"operation":operation,"previous":record["status"],
                         "next":OPS[operation]}]}
def self_test():
    original={"status":"UNDER_REVIEW","evidence":"unchanged","history":[]}
    n=0
    for op in OPS:
        try: apply(original,op)
        except PermissionError: n+=1
        else: raise AssertionError("Unauthorized operation accepted")
        start={**original,"status":"SUSPENDED"} if op=="ORIGINATOR_REINSTATE" else original
        out=apply(start,op,authenticated_originator=True)
        assert out["status"]==OPS[op] and out["evidence"]==start["evidence"]
        assert len(out["history"])==1 and start["history"]==[]
        n+=1
    print(f"{n} policy checks passed")
if __name__=="__main__": self_test()
