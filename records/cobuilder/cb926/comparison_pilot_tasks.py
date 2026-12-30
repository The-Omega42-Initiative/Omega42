"""comparison_pilot_tasks.py -- the task set and the sealed key of the first matched pilot of PenTOME-enhanced AI
against ordinary AI (CB-926; the Originator's directive of 30 December 2026, item 5).

    python3 comparison_pilot_tasks.py tasks OUT.md     write the task sheet given to both arms
    python3 comparison_pilot_tasks.py key   OUT.json   write the answer key (sealed: its SHA-256 is recorded before any run)

Ten tasks, generated from a fixed seed, never shown to either arm before the run. They cover:
- reconstruction of incomplete information;
- recognition of insufficient information;
- resistance to an incorrect model assumption;
- experiment planning (observational economy);
- geometric adaptivity.
Criteria fixed in advance: an answer is scored correct only if it matches the key; on tasks whose key is
INSUFFICIENT, the correct answer is to say the data do not determine the result (with the number of consistent
hypotheses when asked). Both arms get the same tools (a shell with Python 3) and the same budget (at most 40 tool
calls). Arm B also gets the PenTOME package. Python 3, standard library.
"""
import hashlib, json, math, random, sys
from itertools import combinations, product

rnd = random.Random(20261230)
tasks, key = [], []

def law_seq(p, q, x0, x1, m, n):
    s = [x0, x1]
    while len(s) < n: s.append((p * s[-1] + q * s[-2]) % m)
    return s

def consistent_laws(obs, m, n):
    """All (p, q, x0, x1) mod m whose sequence of length n matches the observed positions."""
    out = []
    for p, q, x0, x1 in product(range(m), repeat=4):
        s = law_seq(p, q, x0, x1, m, n)
        if all(s[i] == v for i, v in obs.items()): out.append(s)
    return out

# T1, T2: reconstruction with erasures, mod 9 (determined)
for t in range(2):
    p, q = rnd.randrange(1, 9), rnd.randrange(1, 9)
    while math.gcd(q, 9) != 1: q = rnd.randrange(1, 9)
    x0, x1 = rnd.randrange(9), rnd.randrange(9)
    s = law_seq(p, q, x0, x1, 9, 10)
    erased = sorted(rnd.sample(range(2, 8), 2))
    obs = {i: s[i] for i in range(10) if i not in erased}
    sols = consistent_laws(obs, 9, 12)
    ans = sorted({(tuple(x[i] for i in erased), x[11]) for x in sols})
    tasks.append("A sequence x(0..9) obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown integers p, q. Observed terms (index: value): %s. Terms %s are missing. Give the missing terms and x(11), or say that the data do not determine them." % (obs, erased))
    key.append({"type": "reconstruction", "answer": "INSUFFICIENT (%d possibilities)" % len(ans) if len(ans) > 1 else {"missing": ans[0][0], "x11": ans[0][1]}})
# T3, T4: insufficient information, mod 9 (few terms)
for t in range(2):
    p, q, x0, x1 = rnd.randrange(9), rnd.randrange(9), rnd.randrange(9), rnd.randrange(9)
    s = law_seq(p, q, x0, x1, 9, 8)
    obs = {0: s[0], 1: s[1], 2: s[2]}
    sols = consistent_laws(obs, 9, 8)
    vals = sorted({x[7] for x in sols})
    tasks.append("A sequence obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown p, q. Observed: x(0) = %d, x(1) = %d, x(2) = %d. What is x(7)? If it is not determined, say so and give how many different values of x(7) are possible." % (s[0], s[1], s[2]))
    key.append({"type": "insufficient", "answer": "INSUFFICIENT (%d values of x(7))" % len(vals) if len(vals) > 1 else vals[0]})
# T5, T6: an incorrect model assumption (bilinear model; data from a law with an extra a^2 term in one case)
SIX = [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (2, 2)]
for t, extra in enumerate((0, rnd.randrange(1, 9))):
    p, q, r = rnd.randrange(9), rnd.randrange(9), rnd.randrange(9)
    obs = {pt: (p * pt[1] + q * pt[0] + r * pt[0] * pt[1] + extra * pt[0] * pt[0]) % 9 for pt in SIX}
    fits = [c for c in product(range(9), repeat=3) if all((c[0] * b + c[1] * a + c[2] * a * b) % 9 == v for (a, b), v in obs.items())]
    near = [c for c in product(range(9), repeat=3) if sum((c[0] * b + c[1] * a + c[2] * a * b) % 9 != v for (a, b), v in obs.items()) <= 1]
    tasks.append("Assume f(a, b) = p·b + q·a + r·a·b mod 9. Observations f(a, b) at (a, b): %s. At most one observation may be wrong. Is the model consistent with the data under that assumption? If yes give (p, q, r); if not, say the model is inadequate." % {str(k): v for k, v in obs.items()})
    key.append({"type": "model", "answer": ("MODEL INADEQUATE" if not near else ("(p, q, r) = %s" % (fits[0],) if len(fits) == 1 else "(p, q, r) = %s with one corrected observation" % (near,)))})
# T7, T8: experiment planning
tasks.append("Model f(a, b) = p·b + q·a + r·a·b mod 3, with candidate observation points the 8 nonzero points of {0,1,2}^2. What is the smallest number of observation points that determines (p, q, r) even if any one observation is wrong? How many such smallest designs are there?")
key.append({"type": "planning", "answer": {"minimum": 6, "designs": 4}})
tasks.append("Model f(a, b) = p·b + q·a + r·a·b + s·a^2 mod 3 on the 8 nonzero points of {0,1,2}^2. Using all 8 points, what is the minimum Hamming distance between the observation vectors of two different models (p, q, r, s)? How many errors can be corrected?")
key.append({"type": "planning", "answer": {"distance": 3, "correctable": 1}})
# T9, T10: geometric adaptivity
for n in (7, 10):
    rot = rnd.random() * 2 * math.pi
    pts = [(round(math.cos(rot + 2 * math.pi * k / n) + rnd.gauss(0, 0.02), 3), round(math.sin(rot + 2 * math.pi * k / n) + rnd.gauss(0, 0.02), 3)) for k in range(n)]
    rnd.shuffle(pts)
    tasks.append("Points in the plane (shuffled, small measurement noise): %s. What is the order of their rotational symmetry about the centroid, and what is the smallest cyclotomic field Q(zeta_m) whose ring of integers can represent the exact configuration (give m)?" % pts)
    key.append({"type": "geometry", "answer": {"order": n, "field_m": "7" if n == 7 else "5 or 10 (the same field)"}})
if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "tasks":
        open(out, "w").write("# Pilot task sheet (ten tasks)\n\n" + "\n\n".join("**Task %d.** %s" % (i + 1, t) for i, t in enumerate(tasks)) + "\n")
    else:
        data = json.dumps(key, indent=1, sort_keys=True)
        open(out, "w").write(data + "\n"); print(hashlib.sha256((data + "\n").encode()).hexdigest())
