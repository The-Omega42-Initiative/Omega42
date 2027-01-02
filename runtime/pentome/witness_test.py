"""witness_test.py -- witness against step-by-step simulation and the published observer results (CB-954). Standard library."""
import random, sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import witness as W
n = 0
def need(ok, note):
    global n
    n += 1
    if not ok: raise SystemExit("FAIL " + note)
def walk(u, a, b, m, T):
    out = []
    for _ in range(T): out.append(a); a, b = u * b % m, u * (a + b) % m
    return out
def run(**p): return W.execute({"op": "witness", "params": p})
rng = random.Random(954); seen = {}
for trial in range(700):
    k = rng.choice((1, 2, 2)); m = 3 ** k; un = [u for u in range(m) if u % 3]; laws = sorted(rng.sample(un, rng.randint(1, len(un))))
    sensor = rng.choice(("number", "marks", sorted(rng.sample(range(m), rng.randint(1, m - 1))))); e = rng.choice((0, 0, 1))
    u, a, b = rng.choice(laws), rng.randrange(m), rng.randrange(m); tick = sorted(rng.sample(range(40), rng.randint(0, 7)))
    name = rng.sample(range(100, 200), m); show = (lambda x: x) if sensor == "number" else (lambda x: name[x]) if sensor == "marks" else (lambda x: int(x in sensor))
    x = walk(u, a, b, m, 60); got = [show(x[t]) for t in tick]; damaged = False
    if got and rng.random() < .35:
        i = rng.randrange(len(got)); new = show(rng.randrange(m)); damaged = new != got[i]; got[i] = new
    kind = rng.randrange(4)
    claim = [{"law": rng.choice(laws)}, {"start": [rng.choice((a, rng.randrange(m))), b], "modulo": 3}, {"value": [rng.randrange(50), rng.randrange(m)]}, {"same": [rng.randrange(50), rng.randrange(50)]}][kind]
    r = run(depth=k, laws=laws, sensor=sensor, readings=[[t, v] for t, v in zip(tick, got)], claim=claim, errors=e)
    need(r["execution"] == "EXECUTED", str(r)); seen[r["verdict"]] = seen.get(r["verdict"], 0) + 1
    yes = no = 0
    for v, p, q in product(laws, range(m), range(m)):
        w = walk(v, p, q, m, 60)
        def match(D):          # D: positions trusted
            if sensor != "marks": return all(show(w[tick[i]]) == got[i] for i in D)
            return all((w[tick[i]] == w[tick[j]]) == (got[i] == got[j]) for i in D for j in D)
        idx = range(len(tick)); fit = match(idx) or e and any(match([i for i in idx if i != d]) for d in idx)
        if fit:
            h = [lambda: v == claim["law"], lambda: (p - claim["start"][0]) % 3 == 0 == (q - claim["start"][1]) % 3, lambda: w[claim["value"][0]] == claim["value"][1], lambda: w[claim["same"][0]] == w[claim["same"][1]]][kind]()
            yes, no = yes + h, no + (not h)
    need(r["cases_that_fit"] == yes + no, "number of fitting cases")
    need(r["verdict"] == ("INCOMPATIBLE" if not yes + no else "ENTAILED" if not no else "EXCLUDED" if not yes else "UNRESOLVED"), "verdict")
    if not damaged or e: need(r["verdict"] != "INCOMPATIBLE", "the true case was lost")
need(len(seen) == 4, "every verdict must occur: %r" % seen)
# published results (ChatGPT, 2 January 2027), each with its own request
six = [1, 2, 4, 5, 7, 8]; T = [1, 2, 3, 4]; w = walk(1, 2, 5, 9, 24); bits = [[t, int(x in T)] for t, x in enumerate(w)]
need([run(depth=2, laws=six, sensor=T, readings=bits[:j], claim={"start": [2, 5]})["verdict"] for j in (9, 10)] == ["UNRESOLVED", "ENTAILED"], "canonical start from ten yes/no readings")
marks = [[t, "m%d" % x] for t, x in enumerate(w)]
need([run(depth=2, laws=six, sensor="marks", readings=marks[:j], claim={"law": 1})["verdict"] for j in (8, 9)] == ["UNRESOLVED", "ENTAILED"], "the law from nine unnamed marks")
need("never" in run(depth=2, laws=six, sensor="marks", readings=marks, claim={"start": [2, 5]})["reading_on"], "unnamed marks never give the start")
z = walk(1, 3, 0, 9, 24); r = run(depth=2, laws=[1, 4, 7], sensor="number", readings=[[t, x] for t, x in enumerate(z)], claim={"law": 1})
need(r["verdict"] == "UNRESOLVED" and "never" in r["reading_on"] and "next_tick" not in r, "(3,0) hides the law for ever")
bad = [x[:] for x in bits[:12]]; bad[4][1] ^= 1
need(run(depth=2, laws=six, sensor=T, readings=bad, claim={"law": 1})["verdict"] == "INCOMPATIBLE" or run(depth=2, laws=six, sensor=T, readings=bad, claim={"start": [2, 5]})["verdict"] == "EXCLUDED", "one wrong bit misleads an exact witness")
need(run(depth=2, laws=six, sensor=T, readings=bad, claim={"start": [2, 5]}, errors=1)["verdict"] in ("UNRESOLVED", "ENTAILED"), "allowing one error keeps the truth")
need(run(depth=3, laws="all", sensor="number", readings=[[t, x] for t, x in enumerate(walk(10, 1, 4, 27, 4))], claim={"law": 10})["verdict"] == "ENTAILED", "four numbers give the law at depth 3")
for p in (dict(depth=4), dict(laws=[3]), dict(laws=[]), dict(sensor=[]), dict(sensor=list(range(9))), dict(readings=[[0, 9]]), dict(readings=[[0, 1], [0, 1]]), dict(claim={}), dict(claim={"law": 2}), dict(errors=3), dict(errors=True), dict(claim={"value": [1, 9]}), dict(extra=1)):
    q = dict(depth=2, laws=[1, 8], sensor="number", readings=[[0, 1]], claim={"law": 1}); q.update(p)
    need(run(**q)["execution"] == "NOT COMPUTED", "accepted a bad request: %r" % p)
# Many different reports, each forever compatible with both answers.
for k in (1, 2, 3):
    m = 3 ** k
    r = run(depth=k, laws=[1, m-1], sensor=[0], readings=[[0, 0]], claim={"law": 1})
    need(r["reading_on"].startswith("never") and "next_tick" not in r, "all groups mixed")
    good, bad = r["indistinguishable_pair"]
    need(good["law"] == 1 and bad["law"] == m-1, "opposite answers")
    def zero_report(c):
        a, b = c["start"]
        u = c["law"]
        for _ in range(8 * (m // 3)):
            yield a == 0
            a, b = u*b % m, u*(a+b) % m
    need(list(zero_report(good)) == list(zero_report(bad)), "identical full reports")
r = run(depth=2, laws=[1,8], sensor="number", readings=[], claim={"law":1})
need("some cases" in r["reading_on"] and "indistinguishable_pair" in r, "partly decidable")
r = run(depth=2, laws=[1,8], sensor="number", readings=[[0,2]], claim={"law":1})
need("every case" in r["reading_on"] and "indistinguishable_pair" not in r, "fully decidable")
print("witness_test PASS: %d checks; verdicts %s" % (n, seen))
