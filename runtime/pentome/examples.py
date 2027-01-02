"""examples.py -- worked PenTOME examples, executed, not illustrated (CB-924).

    python3 pentome/examples.py > EXAMPLES.md

Every number in EXAMPLES.md comes from running this file. package.py verify runs it again in a fresh directory and
requires the same text (gate G11), so the examples are also reproducible tests. Standard library only.
"""
import json, os, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "instruments"))

def run(cmd, request):
    r = subprocess.run([sys.executable, "-I", str(ROOT / "evaluate.py"), cmd], input=json.dumps(request) if not isinstance(request, str) else request,
                       capture_output=True, text=True, env={"PATH": os.environ.get("PATH", "")})
    return json.loads(r.stdout)

out = []
w = out.append
w("# PenTOME: worked examples\n")
w("Every value below was produced by running `python3 pentome/examples.py`. Run it yourself and compare: `package.py verify` does this and requires the same text.\n")

w("## 1. Learn a hidden quantity from a few states, then check it on all the others\n")
w("A hidden polynomial observable of the state (a, b) of the Fibonacci law at depth 3, that is mod 27, is to be recovered. The engine observes it on part of the 729 states, reconstructs it in a native basis, and checks the reconstruction on every remaining eligible state before it releases anything.\n")
req = {"op": "investigate", "params": {"depth": 3, "mode": "EXPLOIT", "declared_class": "polynomial", "observable": {"poly": [[3, 0, 1], [1, 2, 2], [0, 1, 1]]}}}
r = run("investigate", req)
w("Request: `%s`\n" % json.dumps(req))
for s in r["stages"]:
    w("- **%s**: %s" % (s["stage"], ", ".join("%s %s" % (k, v) for k, v in s.items() if k != "stage")))
w("\nOutcome: **%s**, verification %s. Costs: %s.\n" % (r["outcome"], r["verification"], ", ".join("%s %s" % kv for kv in r["costs"].items())))
w("Reading: %d observations sufficed for a quantity defined on 729 states; the release decision rests on %d further checks with %d mismatches. The trace records the request and response hashes, so another party can confirm it is this execution.\n"
  % (r["costs"]["observations"], r["costs"]["verification_observations"], [s for s in r["stages"] if s["stage"] == "S6 VERIFY"][0]["mismatches"]))

w("## 2. The gateway refuses what lies outside its verified scope\n")
for label, bad in [("an unknown mode", dict(req, params=dict(req["params"], mode="TYPO"))),
                   ("a depth outside 1 to 4", dict(req, params=dict(req["params"], depth=9))),
                   ("malformed input", "not json")]:
    r = run("investigate", bad)
    w("- %s: `%s`" % (label, json.dumps(r)))
w("\nNothing is executed in these cases. A refusal is an answer: it says the question lies outside the verified scope.\n")

w("## 3. A graded geometry: two anticommuting operations on the Fibonacci world\n")
for k in (1, 2):
    r = run("adinkra", {"op": "adinkra", "depth": k})
    w("- depth %d: %s" % (k, ", ".join("%s %s" % (key, r[key]) for key in ("status", "graded_states", "squares", "clifford_checks", "projection_checks"))))
w("\nThe native antipode x → −x, with an adopted binary grading and sign, gives two operations Q1 and Q2 with Q1² = Q2² = 1 and Q1Q2 = −Q2Q1 on every state: a finite signed geometry of the kind used for supersymmetry diagrams (Adinkras). The grading is adopted, not derived; that boundary is part of the result.\n")

w("## 4. Repair a damaged record by completion (ΩCOMPLETION)\n")
import omegacompletion as C
H = [(p, q) for p in range(9) for q in range(9)]
def seq(h, n):
    a, b = 1, 1
    for _ in range(n): a, b = b, (h[0] * b + h[1] * a) % 9
    return a
F = C.Frame("order-2 laws mod 9", H, seq, lambda h: seq(h, 12))
true = (1, 1); shown = [0, 1, 3, 4]   # term 2 is erased
fib = F.fibre([(i, seq(true, i)) for i in shown])
w("Hypotheses: all %d laws x(n+2) = p·x(n+1) + q·x(n) mod 9 from the start (1, 1). Observed terms %s, term 2 erased.\n" % (len(H), shown))
w("- laws left: %d; the erased term in every one of them: %s; the 12th term predicted: %s" % (len(fib), sorted({seq(h, 2) for h in fib}), sorted({seq(h, 12) for h in fib})))
w("- information resolution: %.3f trits (log3 of %d / %d)\n" % (C.trits(len(H), len(fib)), len(H), len(fib)))
w("Reading: when the law is known to be of this form, four surviving terms determine it, the erased term and the future. When the form is wrong, the fibre comes back empty or ambiguous instead of inventing a repair.\n")

w("## 5. Plan an experiment before taking data (ΩCOMPLETION v0.3)\n")
import omegacompletion_ext as X
GRID = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
basis = [lambda x: x[1], lambda x: x[0], lambda x: x[0] * x[1]]
w("Declared model: f(a, b) = p·b + q·a + r·a·b mod 9 (the Fibonacci step is p = q = 1, r = 0). Candidate observations: the 8 nonzero points of {0, 1, 2}².\n")
w("- information needed: %d coefficients; all 8 points give distance %d (one error corrected, three detected)" % (len(basis), X.design_distance(basis, GRID, 9)))
pl = X.plan(basis, GRID, 3, errors=1)
w("- smallest design that still corrects one error: %d observations; %d optimal designs, for example %s" % (pl["minimum_observations"], len(pl["optimal_designs"]), list(pl["optimal_designs"][0])))
wa = X.wrong_acceptance(basis, pl["optimal_designs"][0], 9, lambda x: x[0] * x[0])
w("- risk if the model is wrong (the truth has an extra a² term): %d of %d received words are wrongly accepted (%.1f %%); clean words wrongly accepted: %d\n" % (wa["accepted"], wa["accepted"] + wa["rejected"], 100 * wa["rate"], wa["accepted_clean"]))
w("Reading: the plan states, before any data, how many observations are needed, which ones, how many errors they survive, and how often a wrong model would slip through. The last number is the one most plans omit. These are standard coding-theory results (ChatGPT's Geometrical Intelligence V, VI and VIII), packaged as one declared procedure.\n")

w("## 6. Ask for what you did not read (0.5.8)\n")
rq = {"op": "recover", "params": {"depth": 2, "degree": 1, "readings": [[0, 0, 4], [1, 0, 6], [0, 3, 7]], "ask": [[2, 0], [0, 1]]}}
w("Three readings of an unknown quantity modulo 9, assumed linear in the state: value 4 at (0, 0), 6 at (1, 0) and 7 at (0, 3). Request: `%s`\n" % json.dumps(rq))
r = run("recover", rq)
for x in r["answers"]: w("- state %s: %s" % (x["state"], ", ".join("%s %s" % kv for kv in x.items() if kv[0] != "state")))
w("- %s" % r["meaning"])
rq["params"]["readings"] += [[2, 0, 1]]
r = run("recover", rq); w("- with a fourth reading, 1 at (2, 0): %s (%s)\n" % (r["outcome"], r["meaning"]))
w("Reading: the first asked state is settled. The second is not, because a step of 3 in b shows its coefficient only modulo 3. A reading that contradicts the others is reported, and no value is returned.\n")

w("## 7. Does a certainty survive the step? (0.5.8)\n")
S9 = [(a, b) for a in range(9) for b in range(9)]
r = run("transfer", {"op": "transfer", "params": {"kind": "map", "records": [(a + b) % 9 for a, b in S9], "facts": [a for a, b in S9]}})
w("- is a recoverable from a + b alone, modulo 9? %s; conflicting states %s" % (r["verdict"], [list(S9[i]) for i in r["conflict"]["states"]]))
Z = [[1, 0], [0, 0]]
r = run("transfer", {"op": "transfer", "params": {"kind": "channel", "kraus": [[[1, 0], [0, 0]], [[0, 1], [0, 0]]], "P": Z, "Q": Z}})
w("- a reset to 0: %s; probability preserved on every input: %s\n" % (r["verdict"], r["probability_preserved_on_every_input"]))

w("## 8. What does a record settle? (0.5.9)\n")
w("A witness sees only whether the number showing is 1, 2, 3 or 4. The law is one of the six unit multiples of the Fibonacci step modulo 9. The true case is the canonical one, law 1 from (2, 5).\n")
T = [1, 2, 3, 4]; x, y, seq = 2, 5, []
for _ in range(24): seq.append(x); x, y = y, (x + y) % 9
for n in (4, 9, 10):
    r = run("witness", {"op": "witness", "params": {"depth": 2, "laws": "all", "sensor": T, "readings": [[t, int(v in T)] for t, v in enumerate(seq[:n])], "claim": {"start": [2, 5]}}})
    w("- after %d answers, \"it started at (2, 5)\": %s; %d of %d cases fit%s" % (n, r["verdict"], r["cases_that_fit"], r["cases_tried"], "; read tick %d next, which leaves at most %d undecided" % (r["next_tick"]["tick"], r["next_tick"]["cases_left_at_worst"]) if "next_tick" in r else ""))
r = run("witness", {"op": "witness", "params": {"depth": 2, "laws": [1, 4, 7], "sensor": "number", "readings": [[0, 3], [1, 0], [2, 3]], "claim": {"law": 1}}})
w("- numbers 3, 0, 3 and the claim \"the law is 1\" among 1, 4 and 7: %s; further reading %s\n" % (r["verdict"], r["reading_on"]))
w("Reading: the verdict speaks for the witness, not for the world. The start was (2, 5) all along.\n")

w("## 9. With an AI\n")
w("Attach `navigator/Omega42-Unified-Core.md` and `navigator/Omega42-Unified-PenTOME.md` to a fresh conversation, type **Welcome Navigator**, and ask in ordinary language. Before investigating, the AI should follow ASSIMILATION.md: run the readiness tests if it can execute code, and declare what it can and cannot do in that session. Every substantive answer ends with its mathematical trace.\n")
print("\n".join(out))
