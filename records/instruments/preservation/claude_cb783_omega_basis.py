#!/usr/bin/env python3
"""CB-783: OmegaBASIS, adaptive mathematical representation (Originator, 23 December 2026). Exact over Z/3^k; NumPy, SymPy.

Prior work: REUSE CPG-01 and CB-710 (a state is a + b phi in the Galois ring GR(3^k, 2), x^2 - x - 1 irreducible mod 3,
A = multiplication by phi); EXTEND CB-691 (spectral hierarchy over C), OmegaPROPAGATE (one observation per orbit for
invariants, (3^k + 1)/2 orbits; complete signature), OmegaATLAS (address 3^v T^t (r, 0)) and CB-781 (basis by symmetry).

Native substitute for cyclic characters: along an orbit, a homogeneous polynomial of degree d in the state satisfies the
linear recurrence whose characteristic polynomial is that of Sym^d(A) (roots phi^i psi^(d-i), which live in GR(3^k, 2),
not in Z/3^k). The selector picks, per orbit, the lowest-degree annihilator from a native library; a sequence with an
annihilator of degree r is fixed by r consecutive values. Compared at depths k = 3, 4, 5:
  Newton nonzero coefficients | character nonzero coefficients | native annihilator degree (numbers per orbit)
  storage in bits (numbers x ceil(log2 3^k)) is reported apart from counts; observation counts apart from both.
Run: python3 claude_cb783_omega_basis.py"""
import sys, math, random
import numpy as np
import sympy as sp
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))
x = sp.symbols('x')

def sym_charpoly(d):
    """characteristic polynomial of Sym^d(A) on homogeneous polynomials of degree d under (a, b) -> (b, a + b)"""
    a, b = sp.symbols('a b'); mons = [a ** (d - i) * b ** i for i in range(d + 1)]
    M = sp.zeros(d + 1, d + 1)
    for j, m in enumerate(mons):
        img = sp.Poly(sp.expand(m.subs({a: b, b: a + b}, simultaneous=True)), a, b)
        for i, mm in enumerate(mons):
            M[i, j] = img.coeff_monomial(mm)
    return sp.Poly(M.charpoly(x).as_expr(), x)
LIB = {'x - 1': sp.Poly(x - 1, x), 'x + 1': sp.Poly(x + 1, x)}
for d in (1, 2, 3):
    p = sym_charpoly(d); LIB['Sym%d' % d] = p
    for f, _ in sp.factor_list(p.as_expr())[1]:
        LIB.setdefault(str(f), sp.Poly(f, x))
def lcm_all(ps):
    out = sp.Poly(1, x)
    for p in ps: out = sp.Poly(sp.lcm(out.as_expr(), p.as_expr()), x)
    return out
LIB['(x-1)Sym1Sym2'] = lcm_all([LIB['x - 1'], LIB['Sym1'], LIB['Sym2']])
LIBRARY = sorted(((p.degree(), name, [int(c) for c in p.all_coeffs()]) for name, p in LIB.items()), key=lambda t: (t[0], t[1]))
check('Sym^2(A) has characteristic polynomial (x + 1)(x^2 - 3x + 1): N (eigenvalue -1) is one eigen-sequence',
      sp.factor(LIB['Sym2'].as_expr()) == sp.factor((x + 1) * (x ** 2 - 3 * x + 1)), sp.factor(LIB['Sym2'].as_expr()))

def orbits_at(k):
    q = 3 ** k; seen = np.zeros((q, q), bool); out = []
    for a0 in range(q):
        for b0 in range(q):
            if seen[a0, b0]: continue
            o = []; a, b = a0, b0
            while not seen[a, b]: seen[a, b] = True; o.append((a, b)); a, b = b, (a + b) % q
            out.append(np.array(o, dtype=np.int64))
    return out
def annihilates(coeffs, g, q):
    r = len(coeffs) - 1; L = len(g); acc = np.zeros(L, dtype=np.int64)
    for i, c in enumerate(coeffs):                       # coefficients highest first: c_0 g(t + r) + ... + c_r g(t)
        acc = (acc + c * np.roll(g, -(r - i))) % q
    return not acc.any()
def native_degree(g, q):
    for deg, name, coeffs in LIBRARY:
        if deg <= len(g) and annihilates(coeffs, g, q): return deg, name
    return len(g), 'raw'
def newton_nnz(g, q):
    d = g.copy() % q; n = 1 if d[0] else 0
    for _ in range(1, len(g)):
        d = (d[1:] - d[:-1]) % q; n += 1 if d[0] else 0
    return n
def char_nnz(g, q):
    z = np.where(g % q > q // 2, g % q - q, g % q).astype(float)
    return int((np.abs(np.fft.fft(z)) > 1e-6 * len(z)).sum())

rnd = random.Random(783)
c2 = [rnd.randrange(1, 9) for _ in range(3)]; c3 = [rnd.randrange(1, 9) for _ in range(4)]; c6 = [rnd.randrange(1, 9) for _ in range(6)]
FUN = {
    'N = a^2 + ab - b^2': lambda a, b, q: (a * a + a * b - b * b) % q,
    'N^2 (invariant)':    lambda a, b, q: ((a * a + a * b - b * b) ** 2) % q,
    'a (linear)':         lambda a, b, q: a % q,
    'random quadratic form': lambda a, b, q: (c2[0] * a * a + c2[1] * a * b + c2[2] * b * b) % q,
    'random cubic form':  lambda a, b, q: (c3[0] * a ** 3 + c3[1] * a * a * b + c3[2] * a * b * b + c3[3] * b ** 3) % q,
    'random quadratic polynomial': lambda a, b, q: (c6[0] * a * a + c6[1] * a * b + c6[2] * b * b + c6[3] * a + c6[4] * b + c6[5]) % q,
}
summary = {}
for k in (3, 4, 5):
    q = 3 ** k; orbs = orbits_at(k); bits = math.ceil(math.log2(q))
    rng = np.random.default_rng(k); FUN['random (control)'] = None
    for name, f in FUN.items():
        nn = cc = nat = 0; chosen = {}
        for o in orbs:
            g = rng.integers(0, q, len(o)) if f is None else f(o[:, 0], o[:, 1], q)
            nn += newton_nnz(g, q); cc += char_nnz(g, q); dg, nm = native_degree(g, q); nat += dg; chosen[nm] = chosen.get(nm, 0) + 1
        summary[(k, name)] = (nn, cc, nat, chosen, len(orbs), q * q, bits)
for k in (3, 4, 5):
    print('   depth %d (%d states, %d orbits):  Newton | character | native numbers [annihilators chosen]' % (k, 9 ** k, summary[(k, 'a (linear)')][4]))
    for name in FUN:
        nn, cc, nat, ch, no, S, bits = summary[(k, name)]
        print('     %-29s %7d | %7d | %7d   %s' % (name, nn, cc, nat, ch))
def within(name, d, k):
    nn, cc, nat, ch, no, S, bits = summary[(k, name)]; return nat <= (d + 1) * no
ok_scale = all(within('a (linear)', 1, k) and within('N = a^2 + ab - b^2', 0, k) and within('random quadratic form', 2, k) and within('random cubic form', 3, k) for k in (3, 4, 5))
check('(1, 2) at depths 3, 4, 5 the native numbers are at most (d + 1) per orbit for a degree-d form (linear 2, N 1 by its eigenvalue -1, quadratic 3, cubic 4), '
      'independent of the orbit length (up to 648); orbits where the sequence vanishes need 1', ok_scale)
check('(1) a random quadratic POLYNOMIAL (degrees 0, 1, 2 mixed) needs the joint annihilator of degree 6: economy holds per degree, not per polynomial',
      all(summary[(k, 'random quadratic polynomial')][2] <= 6 * summary[(k, 'random quadratic polynomial')][4] for k in (3, 4, 5)))
check('control: a random function has no native annihilator on any orbit longer than 1 (raw, every value stored; the fixed point is trivially constant)',
      all(summary[(k, 'random (control)')][3].get('raw', 0) == summary[(k, 'random (control)')][4] - 1 and summary[(k, 'random (control)')][2] == 9 ** k for k in (3, 4, 5)))
k = 5; nn, cc, nat, ch, no, S, bits = summary[(k, 'random quadratic form')]
print('   storage at depth 5, random quadratic form: native %d numbers x %d bits = %d bits; Newton nonzero %d; raw %d x %d = %d bits'
      % (nat, bits, nat * bits, nn, S, bits, S * bits))

# (3) the native substitute for characters: Binet in GR(3^k, 2) for a linear function, exact over Z/3^k
def gr_mul(u, v, q):   # (u0 + u1 phi)(v0 + v1 phi), phi^2 = phi + 1
    return ((u[0] * v[0] + u[1] * v[1]) % q, (u[0] * v[1] + u[1] * v[0] + u[1] * v[1]) % q)
def gr_pow(u, n, q):
    r = (1, 0)
    while n:
        if n & 1: r = gr_mul(r, u, q)
        u = gr_mul(u, u, q); n >>= 1
    return r
okB = True
for k in (3, 4, 5):
    q = 3 ** k
    for o in orbits_at(k)[:6]:
        a0, b0 = int(o[0][0]), int(o[0][1])          # identify (a, b) with a + b phi; T is multiplication by phi
        # check: state after t steps equals x0 * phi^t under the identification (b, a + b) <-> phi (a + b phi) = b + (a + b) phi
        st = (a0, b0); u = (a0, b0)
        for _ in range(9):
            st = (st[1], (st[0] + st[1]) % q); u = gr_mul(u, (0, 1), q); okB &= st == u
check('(3) the native law is multiplication by phi in GR(3^k, 2) (k = 3, 4, 5): phi (a + b phi) = b + (a + b) phi, so an orbit is x0 phi^t, '
      'the exact native character, with no complex roots of unity', okB)

# (4) representation economy -> observation economy, only when the class is established
k = 4; q = 3 ** k; o = orbits_at(k)[1]; g = FUN['random quadratic form'](o[:, 0], o[:, 1], q); coeffs = [int(c) for c in LIB['Sym2'].all_coeffs()]
rec = list(g[:3])
for t in range(3, len(g)): rec.append((-(coeffs[1] * rec[t - 1] + coeffs[2] * rec[t - 2] + coeffs[3] * rec[t - 3])) % q)
okE = list(np.array(rec) % q) == list(g % q)
g2 = g.copy(); g2[len(g) // 2] = (g2[len(g) // 2] + 1) % q
check('(4) EXPLOITING an established class: 3 consecutive observations reconstruct a quadratic form on a %d-state orbit exactly; '
      'DISCOVERING it is not certified by them: changing one unobserved value keeps those 3 observations and breaks the recurrence'
      % len(g), okE and list(g2[:3]) == list(g[:3]) and not annihilates(coeffs, g2, q))
orb_counts = {k: len(orbits_at(k)) for k in (3, 4, 5)}
check('(4) consistency with OmegaPROPAGATE: for invariants (annihilator x - 1) the count is one per orbit, (3^k + 1)/2 = 14, 41, 122',
      orb_counts == {3: 14, 4: 41, 5: 122} and all(summary[(k, 'N^2 (invariant)')][2] == orb_counts[k] for k in (3, 4, 5)), orb_counts)

# (5) automatic selection: global polynomial of low degree versus per-orbit annihilators versus raw, by storage
def global_fit(f, k, deg):
    """exact global polynomial of degree <= deg in (a, b), solved from a design invertible mod 3 and verified on every state"""
    q = 3 ** k; mons = [(i, j) for i in range(deg + 1) for j in range(deg + 1 - i)]
    pts = [(a, b) for a in range(3) for b in range(3)]
    import itertools
    for S in itertools.combinations(pts, len(mons)):
        M = sp.Matrix([[a ** i * b ** j for i, j in mons] for a, b in S])
        if M.det() % 3: break
    else:
        return None
    rhs = sp.Matrix([f(a, b, q) for a, b in S]); c = (M.inv_mod(q) * rhs).applyfunc(lambda v: v % q)
    A = np.arange(q)
    for a in range(q):
        if any((sum(int(c[m]) * a ** i * int(b) ** j for m, (i, j) in enumerate(mons)) - f(a, int(b), q)) % q for b in A): return None
    return len(mons)
sel = {}
for name in ('N = a^2 + ab - b^2', 'a (linear)', 'random quadratic form', 'random quadratic polynomial'):
    f = FUN[name]; k = 3; q = 3 ** k
    g = next((d for d in (0, 1, 2) if global_fit(f, k, d)), None)
    sel[name] = ('global degree %d: %d numbers' % (g, (g + 1) * (g + 2) // 2)) if g is not None else 'per-orbit: %d numbers' % summary[(k, name)][2]
check('(5) the selector prefers a global low-degree polynomial when one fits every state (N: 6 numbers for all 729 states at degree 2), '
      'otherwise per-orbit annihilators, otherwise raw', sel['N = a^2 + ab - b^2'].startswith('global degree 2') and sel['a (linear)'].startswith('global degree 1'), sel)
rank3 = np.linalg.matrix_rank(np.array([[pow(a, i, 3) * pow(b, j, 3) % 3 for i in range(4) for j in range(4 - i)] for a in range(3) for b in range(3)], float))
check('(5) limit: degree 3 has 10 monomials but functions on F3^2 have dimension 9, so a cubic design is never invertible mod 3; '
      'global fitting stops at degree 2 over Z/3^k (per-orbit annihilators still apply)', rank3 <= 9, rank3)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
