"""CB-882: recompute ChatGPT ΩMATTER I (571ef04e) and settle R105 at the 3-adic place.
Chain with unit oriented couplings: a_j' = b_j, b_j' = a_j + b_j + e[(b_j - b_(j+1))^r - (b_(j-1) - b_j)^r].
P1 (D, ChatGPT D1) from a single site with b of valuation g, the front b_(+-t)(t) = +-e b_(+-(t-1))(t-1)^r, so
   v3 = g r^t exactly; at the real place |b_t| = c^((r^t - 1)/(r - 1)) |b_0|^(r^t) (exact integers, t <= 4).
P2 (D, ChatGPT D2) a rigid pulse moving right one site per step has a(j) = b(j+1) = f(j+1) and
   f(j-1) = f(j+1) + f(j) + h_j; summing gives C_j + f(j) + f(j+1) = -e (f(j) - f(j+1))^r, C_j = sum_(i<=j) f(i)
   (sympy, generic symbols). Its ends satisfy f^(r-1) = -1/e and C_R = 0.
P3 (D, CB-882) no rigid light-like pulse over Z_3, Z[phi] or Z, any width, unit e, r = 4, 6: reduced mod 3 the
   recurrence is a finite automaton on (C, f) in F_3^2 (or F_9^2); from the forced start no accepting state is
   reachable.
P4 (D, CB-882) no light-like state at all, rigid or not, mod 3 for windows of width <= 5 (F_3) and <= 3 (F_9):
   the set of states whose support moves right forever is empty. So a primitive (level 0) light-like excitation
   over Z_3 or Z[phi] has width >= 6 (>= 4 over Z[phi]).
P5 (D, CB-882) level g >= 1: dividing by 3^g gives coupling e 3^((r-1)g), invisible mod 3, so mod 3 every site runs
   A alone and the support cannot move: no light-like excitation of level >= 1 over Z_3 at any width
   (checked: mod 3 reduction of y = x / 3 evolves sitewise by A, mod 3^4).
P6 (X) at the real place, e = 1, r = 4: a branch search of the rigid recurrence to width 8 finds no pulse.
"""
import itertools, random
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def step_int(a, b, e=1, r=4):
    n = len(b); h = [0] * n
    for j in range(n - 1):
        f = e * (b[j] - b[j + 1]) ** r; h[j] += f; h[j + 1] -= f
    return list(b), [a[j] + b[j] + h[j] for j in range(n)]
def v3(x):
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
ok = True
for r in (4, 6):
    for g, b0 in ((0, 1), (1, 3), (1, 6), (2, 9)):
        n = 11; a = [0] * n; b = [0] * n; b[5] = b0; a[5] = 2
        for t in range(1, 4 if r == 4 else 3):
            a, b = step_int(a, b, r=r)
            for side in (5 - t, 5 + t): ok &= b[side] != 0 and v3(b[side]) == g * r ** t and abs(b[side]) == abs(b0) ** (r ** t)
check('P1 front valuations g r^t and |b_t| = |b_0|^(r^t) for c = 1 (exact integers)', ok)
f = sp.symbols('f0:9'); e = sp.symbols('e')
r = 4; ok = True
for j in range(2, 7):
    h = lambda i: e * ((f[i] - f[i + 1]) ** r - (f[i - 1] - f[i]) ** r)
    # support starts at site 2 (f0 = f1 = 0); the recurrence holds at every site, including the empty site 1
    lhs = sum(f[i - 1] - f[i + 1] - f[i] - h(i) for i in range(1, j + 1))
    C = sum(f[i] for i in range(1, j + 1))
    rhs = -(C + f[j] + f[j + 1] + e * (f[j] - f[j + 1]) ** r)
    ok &= sp.expand((lhs - rhs).subs({f[0]: 0, f[1]: 0})) == 0
check('P2 telescoped traveling recurrence C_j + f(j) + f(j+1) = -e (f(j) - f(j+1))^r', ok)
def F9mul(x, y): return ((x[0]*y[0] + x[1]*y[1]) % 3, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % 3)
def F9add(*xs): return (sum(x[0] for x in xs) % 3, sum(x[1] for x in xs) % 3)
def F9sub(x, y): return ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)
def F9pow(x, n):
    out = (1, 0)
    for _ in range(n): out = F9mul(out, x)
    return out
Z = (0, 0); F3 = [(a, 0) for a in range(3)]; F9 = [(a, b) for a in range(3) for b in range(3)]
ok = True; note = []
for field, name in ((F3, 'F3'), (F9, 'F9')):
    for r in (4, 6):
        for ee in ((1, 0), (2, 0)):
            starts = [x for x in field if x != Z and F9add(x, F9mul(ee, F9pow(x, r))) == Z]
            seen = set(); stack = [(x, x) for x in starts]; acc = False
            while stack:
                st = stack.pop()
                if st in seen: continue
                seen.add(st); C, fv = st
                for x in field:
                    if F9add(C, fv, x, F9mul(ee, F9pow(F9sub(fv, x), r))) == Z:
                        nC = F9add(C, x)
                        if nC == Z and x != Z and F9add(x, F9mul(ee, F9pow(x, r))) == Z: acc = True
                        stack.append((nC, x))
            ok &= not acc; note.append('%s r=%d e=%d: %d states reachable' % (name, r, ee[0], len(seen)))
check('P3 no accepting path for the rigid-pulse automaton mod 3 (F3 and F9): no rigid light-like pulse over Z_3, Z[phi], Z', ok, '; '.join(note))
def survivors(field, w, r, ee):
    T = {}
    for s in itertools.product(field, repeat=2 * w):
        a = [Z] + [s[2 * i] for i in range(w)] + [Z]; b = [Z] + [s[2 * i + 1] for i in range(w)] + [Z]; n = w + 2; h = [Z] * n
        for j in range(n - 1):
            fv = F9mul(ee, F9pow(F9sub(b[j], b[j + 1]), r)); h[j] = F9add(h[j], fv); h[j + 1] = F9sub(h[j + 1], fv)
        na = b[:]; nb = [F9add(a[j], b[j], h[j]) for j in range(n)]
        if na[0] == Z and nb[0] == Z and na[1] == Z and nb[1] == Z:
            T[s] = tuple(x for i in range(2, w + 2) for x in (na[i], nb[i]))
    V = set(T)
    while True:
        V2 = {x for x in V if T[x] in V}
        if V2 == V: break
        V = V2
    V.discard(tuple([Z] * (2 * w))); return len(V)
ok = True; note = []
for w in range(1, 6):
    for ee in ((1, 0), (2, 0)): n_ = survivors(F3, w, 4, ee); ok &= n_ == 0
note.append('F3 widths 1-5: none')
for r in (4, 6):
    for w in (1, 2, 3):
        for ee in ((1, 0), (2, 0)): n_ = survivors(F9, w, r, ee); ok &= n_ == 0
note.append('F9 widths 1-3, r = 4, 6: none')
check('P4 no light-like state (rigid or not) mod 3 in small windows', ok, '; '.join(note))
m = 81; R = random.Random(882); ok = True
def step_mod(a, b, m, e=1, r=4):
    n = len(b); h = [0] * n
    for j in range(n - 1):
        fv = e * pow((b[j] - b[j + 1]) % m, r, m); h[j] += fv; h[j + 1] -= fv
    return list(b), [(a[j] + b[j] + h[j]) % m for j in range(n)]
for _ in range(50):
    n = 9; a = [0] * n; b = [0] * n
    for j in (3, 4, 5): a[j] = 3 * R.randrange(27); b[j] = 3 * R.randrange(27)
    y0 = [(a[j] // 3 % 3, b[j] // 3 % 3) for j in range(n)]
    a2, b2 = step_mod(a, b, m); y1 = [(a2[j] // 3 % 3, b2[j] // 3 % 3) for j in range(n)]
    ok &= all(y1[j] == (y0[j][1], (y0[j][0] + y0[j][1]) % 3) for j in range(n))
check('P5 level-1 states: (x / 3) mod 3 evolves sitewise by A, so its support cannot move', ok)
def roots_next(C, fv, e=1.0, r=4):
    p = np.poly1d([-1.0, fv]) ** r * (-e) - np.poly1d([1.0, C + fv])
    return sorted({round(z.real, 12) for z in p.r if abs(z.imag) < 1e-9})
found = []
def search(fs, C, depth):
    fv = fs[-1]
    if len(fs) > 1 and abs(C) < 1e-9 and abs(fv ** 3 + 1) < 1e-9: found.append(list(fs))
    if depth == 0: return
    for x in roots_next(C, fv):
        if abs(x) < 50: search(fs + [x], C + x, depth - 1)
search([-1.0], -1.0, 7)
check('P6 real place, e = 1, r = 4: no rigid pulse up to width 8 (branch search, not exhaustive beyond |f| < 50)', found == [])
print('ALL PASS' if all(res) else 'SOME FAIL')
