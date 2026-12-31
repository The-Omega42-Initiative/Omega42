# cb333: orbits of T(a,b)=(b,a+b) on (Z/9)^2, A^12=-I, observation candidates.
# cb294: P=[[2,1],[1,1]] acting on (Z/3^k)^2: cycle-length histogram (states), order, P=J A^2 J, P^n(1,0).
import json
from collections import Counter
def cycles(m, f):
    seen, hist = set(), Counter()
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            s, L = (a, b), 0
            while True:
                seen.add(s); s = f(s, m); L += 1
                if s == (a, b): break
            hist[L] += L
    return hist
T = lambda s, m: (s[1], (s[0] + s[1]) % m)
P = lambda s, m: ((2*s[0] + s[1]) % m, (s[0] + s[1]) % m)
h9 = cycles(9, T)
def it(s, n, m):
    for _ in range(n): s = T(s, m)
    return s
a12 = all(it((a, b), 12, 9) == ((-a) % 9, (-b) % 9) for a in range(9) for b in range(9))
# observation: first coordinate a only -> candidates per value; a then next first coord b -> unique
c1 = max(Counter(a for a in range(9) for b in range(9)).values())
c2 = max(Counter((a, it((a, b), 1, 9)[0]) for a in range(9) for b in range(9)).values())
out = {"cb333": {"states_by_cycle_length": dict(h9), "A12_minus_I": a12, "one_obs_candidates": c1, "two_obs_candidates": c2}}
cb294 = []
for k in range(1, 5):
    m = 3**k
    h = cycles(m, P)
    cb294.append({"k": k, "m": m, "states_by_len": dict(sorted(h.items()))})
# P = J A^2 J, A^2=[[1,1],[1,2]]
JA2J = [[2, 1], [1, 1]]
fib = [0, 1]
for _ in range(40): fib.append(fib[-1] + fib[-2])
pn, ok = (1, 0), True
for n in range(1, 15):
    pn = (2*pn[0] + pn[1], pn[0] + pn[1])
    ok &= pn == (fib[2*n+1], fib[2*n]) and pn[0]**2 - pn[0]*pn[1] - pn[1]**2 == 1
out["cb294"] = {"hist": cb294, "Pn_equals_F2n1_F2n_and_invariant": ok}
print(json.dumps(out))
