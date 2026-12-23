#!/usr/bin/env python3
"""CB-784: OmegaBASIS II, ChatGPT's four qualifications of CB-783, error propagation of approximate recurrences, and
canonical representatives of polynomial functions over the depth tower. Exact (integers, Fractions); NumPy for reals.
Run: python3 claude_cb784_omega_basis_ii.py"""
import sys, math, random, itertools
from fractions import Fraction
import numpy as np
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))
def v3(n):
    n = abs(n); v = 0
    if n == 0: return 99
    while n % 3 == 0: n //= 3; v += 1
    return v

# Q2 (corrects CB-783): global cubics exist; what fails is unique recovery of monomial coefficients
q = 27
P = lambda a: 9 * a * (a - 1) * (a - 2)
check('Q2: 9 a(a - 1)(a - 2) is a nonzero polynomial (coefficients 9, -27, 18) that vanishes at every a mod 27: monomial coefficients are not unique',
      all(P(a) % q == 0 for a in range(q)) and (9, (-27) % q, 18) != (0, 0, 0))
cube = lambda a, b: (a ** 3 + 2 * a * b * b + b) % q
def deg2_candidate(f):
    """the unique polynomial of degree <= 2 through a 6-point design invertible mod 3 (then unique mod 27)"""
    import sympy as sp
    mons = [(i, j) for i in range(3) for j in range(3 - i)]
    for S in itertools.combinations([(a, b) for a in range(3) for b in range(3)], 6):
        M = sp.Matrix([[a ** i * b ** j for i, j in mons] for a, b in S])
        if M.det() % 3: break
    c = (M.inv_mod(q) * sp.Matrix([f(a, b) for a, b in S])).applyfunc(lambda v: int(v) % q)
    return lambda a, b: sum(c[m] * a ** i * b ** j for m, (i, j) in enumerate(mons)) % q
g2 = deg2_candidate(cube)
check('Q2: the cubic function a^3 + 2ab^2 + b exists and equals no polynomial of degree <= 2: the unique degree-2 candidate through an invertible design '
      'differs from it at some state; what fails for cubics is unique recovery of monomial coefficients, not existence',
      any((cube(a, b) - g2(a, b)) % q for a in range(q) for b in range(q)))
# canonical representatives (Kempner 1921; Singmaster 1974: prior art): falling factorials with reduced coefficients
def ff(x, i):
    r = 1
    for j in range(i): r *= (x - j)
    return r
def canon_count_1d(k):
    Q = 3 ** k; c = 1; i = 0
    while True:
        m = Q // math.gcd(Q, math.factorial(i))
        if m == 1: return c
        c *= m; i += 1
k = 2; Q = 9
funcs = set(); n_forms = 0
ranges = []
i = 0
while Q // math.gcd(Q, math.factorial(i)) > 1: ranges.append(Q // math.gcd(Q, math.factorial(i))); i += 1
for coeffs in itertools.product(*[range(m) for m in ranges]):
    funcs.add(tuple(sum(c * ff(x, i) for i, c in enumerate(coeffs)) % Q for x in range(Q))); n_forms += 1
check('canonical form over Z/9 in one variable: sum a_i x(x-1)...(x-i+1) with 0 <= a_i < 9/gcd(9, i!) gives %d forms and %d distinct functions (injective)' % (n_forms, len(funcs)),
      n_forms == len(funcs) == canon_count_1d(2) == 3 ** 9)
rnd = random.Random(784); ok_red = True
for _ in range(300):
    cs = [rnd.randrange(Q) for _ in range(12)]
    f = tuple(sum(c * x ** i for i, c in enumerate(cs)) % Q for x in range(Q))
    ok_red &= f in funcs
check('every polynomial of degree up to 11 over Z/9 (300 random) is one of the canonical functions: the canonical set is closed', ok_red)
print('   number of polynomial functions Z/3^k -> Z/3^k (product formula): k=1: 3^%d, k=2: 3^%d, k=3: 3^%d'
      % tuple(round(math.log(canon_count_1d(k), 3)) for k in (1, 2, 3)))
check('two variables: the canonical monomials x^(i) y^(j) with coefficients mod 3^k / gcd(3^k, i! j!) are triangular with diagonal i! j!, '
      'so the form is unique; over Z/9 the 2-D count is 3^%d' % round(math.log(math.prod(9 // math.gcd(9, math.factorial(i) * math.factorial(j))
          for i in range(9) for j in range(9)), 3)),
      all(ff(i, i) == math.factorial(i) and all(ff(x, i) == 0 for x in range(i)) for i in range(9)))

# Q3: characters as representations of the abstract cyclic group, and the obstruction to native Fourier inversion
def gr_mul(u, v, Q): return ((u[0] * v[0] + u[1] * v[1]) % Q, (u[0] * v[1] + u[1] * v[0] + u[1] * v[1]) % Q)
def gr_pow(u, n, Q):
    r = (1, 0)
    while n:
        if n & 1: r = gr_mul(r, u, Q)
        u = gr_mul(u, u, Q); n >>= 1
    return r
phi = (0, 1); okq3 = []
for k in (2, 3, 4):
    Q = 3 ** k; L = 8 * 3 ** (k - 1)
    order = next(n for n in range(1, L + 1) if gr_pow(phi, n, Q) == (1, 0))
    u8 = gr_pow(phi, 8, Q); zd = (u8[0] - 1) % 3 == 0 and u8[1] % 3 == 0
    s = (0, 0)
    for t in range(L): p = gr_pow(phi, 8 * t, Q); s = ((s[0] + p[0]) % Q, (s[1] + p[1]) % Q)
    w = gr_pow(phi, 3 ** (k - 1), Q); s8 = (0, 0)
    for t in range(8): p = gr_pow(w, 3 * t, Q); s8 = ((s8[0] + p[0]) % Q, (s8[1] + p[1]) % Q)
    okq3.append((k, order == L, L % 3 == 0, zd, s == (L % Q, 0), s8 == (0, 0)))
check('Q3: phi has order L = 8 * 3^(k-1) in GR(3^k, 2) (k = 2, 3, 4): t -> phi^t is a faithful representation of the cyclic group Z/L in the unit group, '
      'not a ring embedding (no ring map from GR(3^k, 2) to C: the characteristics differ)', all(x[1] for x in okq3))
check('Q3 OBSTRUCTION: native Fourier inversion on an orbit of length L fails, because L is divisible by 3 (not a unit) and phi^8 - 1 lies in 3R '
      '(a zero divisor), so the orthogonality sum for frequency 8 equals L, not 0', all(x[2] and x[3] and x[4] for x in okq3), okq3)
check('Q3: on the 8-part it works: omega = phi^(3^(k-1)) has order 8, 8 is a unit, and the orthogonality sums of order-8 characters vanish; '
      'the 3-part is handled by binomial (Mahler/Newton) expansions instead', all(x[5] for x in okq3))

# approximate recurrences: how a local error propagates under the native evolution
k = 4; Q = 3 ** k; L = 8 * 3 ** (k - 1)
def step(s): return (s[1], (s[0] + s[1]) % Q)
prof = {}
for e0 in ((1, 0), (3, 0), (9, 3)):
    e = e0; vals = []; zeros = 0
    for t in range(L):
        vals.append(min(v3(e[0] % Q if e[0] % Q else 0) if e[0] % Q else 99, v3(e[1]) if e[1] % Q else 99))
        zeros += (e[0] % Q == 0); e = step(e)
    prof[e0] = (min(vals), max(vals), zeros)
check('ERRORS over Z/3^k (k = 4): an error e0 in the state evolves as A^t e0; its 3-adic size min(v(a), v(b)) never changes along the orbit (A is a 3-adic isometry, '
      'det -1): no growth, no decay', all(p[0] == p[1] for p in prof.values()), prof)
check('ERRORS over Z/3^k: in the Hamming sense the same error spreads: the first coordinate of A^t e0 is nonzero on most of the 216 phases (the error does not stay local)',
      all(L - p[2] > L // 2 for p in prof.values()), {e: L - p[2] for e, p in prof.items()})
phi_r = (1 + 5 ** 0.5) / 2
growth = {d: phi_r ** d for d in (1, 2, 3)}
C2 = np.array([[2.0, 2.0, -1.0], [1, 0, 0], [0, 1, 0]])          # companion of x^3 - 2x^2 - 2x + 1 (Sym^2)
rho = max(abs(np.linalg.eigvals(C2)))
e20 = np.linalg.norm(np.linalg.matrix_power(C2, 20) @ np.array([1e-9, 0, 0]))
check('ERRORS over the reals: extrapolating a real-valued sequence with the Sym^2 recurrence amplifies an initial error by about phi^(2t) '
      '(spectral radius %.4f = phi^2); after 20 steps an error of 1e-9 becomes %.2e. OmegaPROPAGATE\'s Lipschitz bound grows only linearly (epsilon times distance)'
      % (rho, e20), abs(rho - phi_r ** 2) < 1e-9 and e20 > 1e-1)
print('   consequence (stated, not a test): over Z/3^k recurrences are stable in size but spread in support; over the reals they are unstable, '
      'so a real-valued approximate recurrence must be re-anchored by an observation every m steps with phi^(d m) x tolerance below the target error')

# Q4: selection is task-relative; costs compared, DISCOVER apart from EXPLOIT
k = 3; Q = 3 ** k; orbits = 14; states = 729
rows = {
 'global quadratic, EXPLOIT': dict(obs=6, store=6, comm=6, verify='provenance of the class'),
 'per-orbit annihilator, EXPLOIT': dict(obs=3 * orbits, store=3 * orbits, comm=0, verify='provenance of the class'),
 'global quadratic, DISCOVER': dict(obs=states, store=6, comm=states, verify='all 729 values'),
 'per-orbit annihilator, DISCOVER': dict(obs=states, store=3 * orbits, comm=0, verify='all 729 values'),
 'raw table': dict(obs=states, store=states, comm=states, verify='none beyond observation'),
}
for r, d in rows.items(): print('   %-34s observations %4d  storage %4d numbers  communication %4d  verification: %s' % (r, d['obs'], d['store'], d['comm'], d['verify']))
print('   Q4: the table above is a COST MODEL with assumed unit costs, not a measurement: no basis wins every cost; global-first is a heuristic, not an optimum')
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
