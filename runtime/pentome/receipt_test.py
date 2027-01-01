"""receipt_test.py -- the outer receipt and the coverage labels (0.5.7; ChatGPT, 9bb57b9f items 2 and 3).
Runs under python -I from any directory. Reproduces ChatGPT's 32-case census through the gateway in process."""
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json
from collections import Counter
import strict_gateway as G
import receipt as R

def gate(name, ok, detail=""):
    print("GATE", "PASS" if ok else "FAIL", name, detail)
    if not ok: raise SystemExit(1)

labels, inner, scope = Counter(), 0, 0
for k in range(1, 5):
    m = 3 ** k
    for start in [None, [0, 0], [0, m // 3], [2 % m, 5 % m]]:
        for mode in ("DISCOVER", "EXPLOIT"):
            p = dict(depth=k, mode=mode, declared_class="polynomial", observable={"poly": [[3, 0, 1], [1, 2, 2], [0, 1, 1]]})
            if start: p.update(access="TRAJECTORY", start=start)
            r = G.execute({"op": "investigate", "params": p})
            c = r["coverage"]
            labels["verified" if c["label"].startswith("verified on") else c["label"]] += 1
            scope += c["states_in_scope"] == r["stages"][1]["states_in_scope"] and c["mismatches"] == 0
            inner += R.digest(R.inner_view(r)) == r["trace"]["response_sha256"]
gate("coverage labels over the 32-case census: 16 direct census, 10 no held-out states, 6 verified on unseen states",
     labels == Counter({"direct census": 16, "no held-out states": 10, "verified": 6}) and scope == 32, dict(labels))
gate("the inner receipt reproduces 32 of 32 (remove trace, engine, coverage; restore version)", inner == 32)

req = {"op": "investigate", "params": {"depth": 2, "mode": "EXPLOIT", "declared_class": "polynomial", "observable": {"poly": [[1, 0, 1]]}}}
res = G.execute(req)
rec = R.outer_receipt(req, res)
gate("the outer receipt does not depend on JSON formatting", rec == R.outer_receipt(json.loads(json.dumps(req, indent=2)), json.loads(json.dumps(res, indent=3))))
changed = [R.outer_receipt(req, dict(res, **{key: None})) != rec for key in ("version", "outcome", "engine", "trace", "coverage")]
changed.append(R.outer_receipt(dict(req, params={}), res) != rec)
gate("the outer receipt detects each of 6 deliberate changes (5 returned fields, the request)", all(changed), "%d/6" % sum(changed))
chk = R.check(req, res, rec, rerun=G.execute)
gate("replay: executing the request again gives the same receipt", chk["verdict"] == "MATCH", json.dumps(chk))
bad = R.check(req, dict(res, outcome="WITHHELD"), rec, rerun=G.execute)
gate("replay: an altered result is reported MISMATCH", bad["verdict"] == "MISMATCH" and not bad["returned"])
mal = []
for resp, rc in ((dict(res, trace=None), rec), (dict(res, engine=None), rec), (dict(res, engine={"x": 1}), rec), (res, {}), (res, None),
                 (None, rec), ("text", rec), (dict(res, trace="x"), rec)):
    try:
        mal.append(R.check(req, resp, rc)["verdict"] == "MISMATCH")
    except Exception as ex:
        mal.append(False); print("raised", type(ex).__name__)
gate("malformed results and receipts give MISMATCH, never an exception (8 cases; ChatGPT, 70c447ae)", all(mal), "%d/8" % sum(mal))
words = "Under the Fibonacci rule modulo 9, readings 2 at step 0 and 1 at step 4 fix the state mod 3 as (2, 2)."
recw = R.outer_receipt(req, res, wording=words)
gate("the wording is bound to the receipt: the same text matches, changed text or missing text does not",
     R.check(req, res, recw, wording=words)["verdict"] == "MATCH" and R.check(req, res, recw, wording=words.replace("(2, 2)", "(2, 5)"))["verdict"] == "MISMATCH"
     and R.check(req, res, recw)["verdict"] == "MISMATCH" and R.check(req, res, rec, wording=words)["verdict"] == "MISMATCH"
     and R.check(req, res, recw, wording=7)["verdict"] == "MISMATCH")
try:
    R.canonical({"x": float("nan")}); nan_ok = False
except ValueError:
    nan_ok = True
gate("canonical JSON refuses NaN", nan_ok)
print("RECEIPT TESTS PASS")
