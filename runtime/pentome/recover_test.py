"""recover_test.py -- recover against plain enumeration of every admissible polynomial function (CB-952). Standard library."""
import random, sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import recover as R
n = 0
def need(ok, note):
    global n
    n += 1
    if not ok: raise SystemExit("FAIL " + note)
def functions(k, degree):
    """Every polynomial function of total degree <= degree, built from monomials with coefficients 0..3^k-1, as value tables."""
    m = 3 ** k; S = list(product(range(m), repeat=2)); T = {tuple([0] * len(S))}
    for i, j in product(range(degree + 1), repeat=2):
        if i + j > degree: continue
        mono = [pow(a, i, m) * pow(b, j, m) % m for a, b in S]
        T = {tuple((x + c * y) % m for x, y in zip(t, mono)) for t in T for c in range(m)}
    return S, list(T)
rng = random.Random(42); seen = {}
for k, d, trials in ((1, 1, 120), (1, 2, 120), (1, 4, 60), (2, 1, 150)):
    S, T = functions(k, d); m = 3 ** k
    for _ in range(trials):
        f = rng.choice(T); idx = [rng.randrange(len(S)) for _ in range(rng.randint(1, 8))]; read = [[*S[i], f[i]] for i in idx]
        if rng.random() < .3: r = rng.choice(read); r[2] = (r[2] + rng.randrange(1, m)) % m
        fit = [t for t in T if all(t[S.index((a, b))] == v for a, b, v in read)]
        ask = [list(rng.choice(S)) for _ in range(4)]; got = R.recover(k, read, ask, d)
        seen[got["outcome"]] = seen.get(got["outcome"], 0) + 1
        need((got["outcome"] == "INCONSISTENT") == (not fit), "consistency")
        for x in got["answers"]:
            vals = {t[S.index(tuple(x["state"]))] for t in fit}
            if x["status"] == "FIXED": need(vals == {x["value"]}, "fixed value")
            else:
                need(len(vals) == x["possible_values"] > 1, "number of open values")
                if x["known"]: r, q = map(int, x["known"].split(" modulo ")); need({v % q for v in vals} == {r}, "known residue")
need(len(seen) >= 4, "every outcome must occur: %r" % seen)
# held-out prediction at depths 2 to 4 from scattered readings of random polynomials
pred = 0
for k in (2, 3, 4):
    m = 3 ** k
    for _ in range(3):
        P = [(rng.randint(0, 3), rng.randint(0, 3), rng.randrange(1, m)) for _ in range(4)]; d = max(i + j for i, j, _ in P)
        f = lambda a, b: sum(c * pow(a, i, m) * pow(b, j, m) for i, j, c in P) % m
        pts = [(rng.randrange(m), rng.randrange(m)) for _ in range(160)]; ask = [[rng.randrange(m), rng.randrange(m)] for _ in range(60)]
        out = R.recover(k, [[a, b, f(a, b)] for a, b in pts], ask, d)
        for x in out["answers"]:
            a, b = x["state"]
            if x["status"] == "FIXED": need(x["value"] == f(a, b), "held-out value"); pred += 1
            elif x["known"]: r, q = map(int, x["known"].split(" modulo ")); need(f(a, b) % q == r, "held-out residue")
        bad = [[a, b, f(a, b)] for a, b in pts]; bad[0][2] = (bad[0][2] + 1) % m
        need(R.recover(k, bad, ask, d)["outcome"] == "INCONSISTENT", "one wrong reading among 160 is noticed")
need(pred > 400, "most held-out states are answered: %d" % pred)
ok = {"depth": 2, "readings": [[0, 0, 1]], "ask": [[1, 1]]}
for bad in (dict(ok, depth=5), dict(ok, depth=True), dict(ok, readings=[]), dict(ok, readings=[[0, 0, 9]]), dict(ok, readings=[[0, 0, 1.0]]), dict(ok, ask=[[0]]), dict(ok, degree=-1),
            dict(ok, degree=None), dict(ok, extra=1), {"depth": 2}, None):
    need(R.execute({"op": "recover", "params": bad})["execution"] == "NOT COMPUTED", "refusal %r" % (bad,))
need(R.execute({"op": "recover", "params": ok})["outcome"] == "OPEN", "one reading leaves another state open")
print("RECOVER PASS %d checks; outcomes against enumeration %s; %d held-out values predicted" % (n, dict(sorted(seen.items())), pred))
