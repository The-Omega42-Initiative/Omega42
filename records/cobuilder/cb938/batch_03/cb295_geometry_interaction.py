# Independent recomputation of CB-295 cycle censuses (except the seeded random nulls).
# Ring R_k = Z[phi]/3^k, phi^2 = phi+1, element a+b*phi encoded a + m*b (m=3^k).
import json
from collections import Counter
def ring(m):
    n = m*m
    add = [[0]*n for _ in range(n)]; mul = [[0]*n for _ in range(n)]
    for u in range(n):
        a, b = u % m, u // m
        for v in range(n):
            c, d = v % m, v // m
            add[u][v] = (a+c) % m + m*((b+d) % m)
            mul[u][v] = (a*c + b*d) % m + m*((a*d + b*c + b*d) % m)
    return n, add, mul
def census(N, succ):
    seen = bytearray(N); lens = Counter()
    for s in range(N):
        if seen[s]: continue
        t, L = s, 0
        while not seen[t]:
            seen[t] = 1; t = succ(t); L += 1
        assert t == s  # bijection: every cycle closes at its start
        lens[L] += 1
    return {"states": N, "cycles": sum(lens.values()), "longest": max(lens), "c42": lens.get(42, 0)}
out = {}
def two_register(m, f):
    n, add, mul = ring(m)
    F = [f(y, mul) for y in range(n)]
    return census(n*n, lambda s: (s % n)*n + add[s // n][F[s % n]])  # s = x*n + y -> (y, x+f(y))
out["quad3"] = two_register(3, lambda y, mul: mul[y][y])
out["quad9"] = two_register(9, lambda y, mul: mul[y][y])
out["quad27"] = two_register(27, lambda y, mul: mul[y][y])
out["linear9"] = two_register(9, lambda y, mul: y)
out["cube9"] = two_register(9, lambda y, mul: mul[mul[y][y]][y])
n, add, mul = ring(3)
def cells(c, force):
    # state = (prev_0..prev_{c-1}, cur_0..cur_{c-1}) base 9; new_i = prev_i + cur_i + force_i(cur)
    def succ(s):
        d = []; t = s
        for _ in range(2*c): d.append(t % 9); t //= 9
        p, x = d[:c], d[c:]
        y = [add[add[p[i]][x[i]]][force(i, x)] for i in range(c)]
        r = 0
        for v in reversed(x + y): r = r*9 + v
        return r
    return census(9**(2*c), succ)
out["uncoupled2"] = cells(2, lambda i, x: 0)
out["ring2"] = cells(2, lambda i, x: mul[x[1-i]][x[1-i]])
slots = {"triangle": [[1, 2], [0, 2], [0, 1]], "path": [[1, 1], [0, 2], [1, 1]], "directed": [[1, 1], [2, 2], [0, 0]]}
for name, sl in slots.items():
    out[name] = cells(3, lambda i, x, sl=sl: mul[x[sl[i][0]]][x[sl[i][1]]])
# counterexample: norm-square class under z = x*y? record: x=[1,0], y=[1,0] -> z=[2,0]: 1+1 additive
# class read as N^2 in Z[phi]/9 (the two-register depth-2 ring); x=y=1, z = x + y (additive step)
N9 = lambda a, b: (a*a + a*b - b*b) % 9
z = (1 + 1) % 9
out["counterexample"] = {"z": [z, 0], "class_x_times_y": (N9(1, 0)**2 * N9(1, 0)**2) % 9, "class_z": (N9(z, 0)**2) % 9}
print(json.dumps(out))
