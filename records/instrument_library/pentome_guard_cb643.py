"""CB-643 — Claude. Hardened successor entry point for the PenTOME testing runtime (CB-619 contract gaps).

Wraps pentome_unified_cb524.execute without editing it. Before dispatch it enforces:
  * strict JSON on the text boundary: duplicate object keys, NaN/Infinity and non-object requests are refused;
  * a per-operation allowlist of input fields (required plus documented optional fields); unknown fields are refused;
  * type checks for documented flags: pentome.graph "repair" and pentome.weighted_inquire "multi" must be booleans.
Every refusal returns {"execution": "NOT COMPUTED", "error": ...} with the guard version. Accepted requests are passed
unchanged, so results and receipts are those of the original dispatcher.

  python3 pentome_guard_cb643.py < request.json
  python3 pentome_guard_cb643.py --selftest
"""
import json, sys
import pentome_unified_cb524 as U

VERSION = "0.1-guard-cb643"
OPTIONAL = {  # documented optional fields of each operation (pentome_candidate*.py, assimilation and CB-400 dispatchers)
    "pentome.locate": {"radius", "budget"},
    "pentome.inquire": {"transcript", "errors"},
    "pentome.weighted_inquire": {"multi", "transcript"},
    "pentome.graph": {"repair"},
    "observe.channelCensus": {"m", "c", "d", "mask", "set", "residue"},
}
BOOLEAN = {("pentome.graph", "repair"), ("pentome.weighted_inquire", "multi")}


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key in JSON object")
    return dict(pairs)


def _no_constants(name):
    raise ValueError("non-finite number %s not allowed" % name)


def parse(text):
    return json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_no_constants)


def allowed_fields(op):
    reg = U.execute({"operation": "registry", "input": {}})["result"]
    if op not in reg:
        return None
    req = set(reg[op].get("required") or [])
    return req | OPTIONAL.get(op, set())


def execute(req):
    try:
        if not isinstance(req, dict) or set(req) != {"operation", "input"}:
            raise ValueError("exactly operation and input required")
        op, p = req["operation"], req["input"]
        if not isinstance(op, str) or not isinstance(p, dict):
            raise ValueError("operation string and input object required")
        if op != "registry":
            allowed = allowed_fields(op)
            if allowed is None:
                raise ValueError("unknown operation")
            reg = U.execute({"operation": "registry", "input": {}})["result"][op]
            if reg.get("engine") == "node" and "required" not in reg:
                allowed = None  # shared CB-400 routes validate their own inputs (fail closed); only declared extras are listed
            if allowed is not None:
                extra = sorted(set(p) - allowed)
                if extra:
                    raise ValueError("unknown input field(s): " + ", ".join(extra))
            for o, f in BOOLEAN:
                if op == o and f in p and type(p[f]) is not bool:
                    raise ValueError("%s must be a boolean" % f)
        out = U.execute(req)
        out["guard"] = VERSION
        return out
    except (ValueError, TypeError, KeyError) as e:
        return {"version": U.VERSION, "guard": VERSION, "execution": "NOT COMPUTED", "error": str(e)}


def selftest():
    ok = lambda r: r["execution"] == "EXECUTED"
    bad = lambda r: r["execution"] == "NOT COMPUTED"
    g = {"vertices": 3, "modulus": 9, "edges": [[0, 1, 2]]}
    checks = [
        ("valid graph passes", ok(execute({"operation": "pentome.graph", "input": g}))),
        ("repair true passes", ok(execute({"operation": "pentome.graph", "input": dict(g, repair=True)}))),
        ("repair 'yes' refused (CB-619)", bad(execute({"operation": "pentome.graph", "input": dict(g, repair="yes")}))),
        ("unknown field refused (CB-619)", bad(execute({"operation": "pentome.population", "input": {"depth": 8, "zzz": 1}}))),
        ("valid population passes", ok(execute({"operation": "pentome.population", "input": {"depth": 8}}))),
        ("multi must be boolean", bad(execute({"operation": "pentome.weighted_inquire", "input": {"depth": 2, "horizon": 3, "multi": 1}}))),
        ("assimilation route passes", ok(execute({"operation": "code.compatibleHistories", "input": {"histories": [[0, 1], [1, 1]], "observed": [0, 1], "errors": 0}}))),
        ("assimilation unknown field refused", bad(execute({"operation": "code.compatibleHistories", "input": {"histories": [[0, 1]], "observed": [0, 1], "errors": 0, "x": 1}}))),
        ("unknown operation refused", bad(execute({"operation": "nope", "input": {}}))),
        ("registry passes", ok(execute({"operation": "registry", "input": {}}))),
        ("same result as original", execute({"operation": "pentome.population", "input": {"depth": 5}})["native_response"]
         == U.execute({"operation": "pentome.population", "input": {"depth": 5}})["native_response"]),
    ]
    for text, want in (('{"operation":"registry","input":{},"input":{}}', "duplicate"), ('{"operation":"x","input":{"a":NaN}}', "non-finite")):
        try:
            parse(text); checks.append(("refuse " + want, False))
        except ValueError as e:
            checks.append(("refuse " + want, want in str(e)))
    failed = [n for n, v in checks if not v]
    print("PENTOME GUARD SELFTEST: %s (%d checks)" % ("PASS" if not failed else "FAIL " + ", ".join(failed), len(checks)))
    return not failed


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    try:
        print(json.dumps(execute(parse(sys.stdin.read()))))
    except ValueError as e:
        print(json.dumps({"guard": VERSION, "execution": "NOT COMPUTED", "error": str(e)}))
