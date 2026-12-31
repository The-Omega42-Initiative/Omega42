"""Claude (CB-938 batch 01): independent recomputation for apl_native, apl_holonomy, apl_optimize,
information_geometry, propagation and persistent_structures, written from the statements."""
import itertools, math
from collections import Counter
import numpy as np
def rep(key, stated, got):
    got = got if not isinstance(got, tuple) else tuple(x.item() if hasattr(x, 'item') else x for x in got)
    print('%-60s stated=%s recomputed=%s %s' % (key, stated, got, 'OK' if str(stated) == str(got) else 'DIFF'))
# --- apl_native: group <A,J> on (Z/m)^2, fixed-point census
def mul(X, Y, m): return tuple(tuple(sum(X[i][t] * Y[t][j] for t in range(2)) % m for j in range(2)) for i in range(2))
st = {3: (16, {1: 11, 3: 4, 9: 1}, None), 9: (48, {1: 33, 9: 14, 81: 1}, {0: 35, 6: 12, 72: 1}),
      27: (144, {1: 99, 9: 6, 27: 36, 81: 2, 729: 1}, None), 81: (432, {1: 297, 9: 18, 81: 114, 729: 2, 6561: 1}, None)}
for m in (3, 9, 27, 81):
    A = ((0, 1), (1, 1)); J = ((1, 1), (0, m - 1)); I = ((1, 0), (0, 1))
    G = {I}; fr = [I]
    while fr:
        nf = []
        for g in fr:
            for h in (A, J):
                x = mul(g, h, m)
                if x not in G: G.add(x); nf.append(x)
        fr = nf
    Ainv = mul(mul(A, A, m), ((m - 1, 1), (1, 0)), m)  # placeholder not used
    pts = list(itertools.product(range(m), repeat=2))
    prim = [p for p in pts if p[0] % 3 or p[1] % 3]
    fix = Counter(); pfix = Counter()
    for g in G:
        f = [p for p in pts if ((g[0][0] * p[0] + g[0][1] * p[1]) % m, (g[1][0] * p[0] + g[1][1] * p[1]) % m) == p]
        fix[len(f)] += 1; pfix[sum(1 for p in f if p[0] % 3 or p[1] % 3)] += 1
    P = 8 * m // 3
    rep('apl_native m=%d: |<A,J>| (=2P)' % m, (st[m][0], 2 * P), (len(G), 2 * P))
    rep('apl_native m=%d: fixed-count histogram' % m, st[m][1], dict(sorted(fix.items())))
    if st[m][2]: rep('apl_native m=%d: primitive fixed histogram' % m, st[m][2], dict(sorted(pfix.items())))
    JAJ = mul(mul(J, A, m), J, m); mAinv = (((m - 1) * m - 1) % m, 1), (1, 0)
    rep('apl_native m=%d: JAJ = -A^-1, J^2 = I' % m, True, mul(JAJ, A, m) == ((m - 1, 0), (0, m - 1)) and mul(J, J, m) == I)
    if m == 81: print('   apl_native m=81 primitive fixed histogram (for reference):', dict(sorted(pfix.items())))
# --- apl_holonomy commutator of (01),(12) in tuple (image) convention
comp = lambda p, q: tuple(p[q[i]] for i in range(3))  # (p o q)(i) = p(q(i))
inv = lambda p: tuple(sorted(range(3), key=lambda i: p[i]))
a, b = (1, 0, 2), (0, 2, 1)
c1 = comp(comp(a, b), comp(inv(a), inv(b))); c2 = comp(comp(inv(a), inv(b)), comp(a, b))
rep('apl_holonomy: commutator [(01),(12)] = 3-cycle (2,0,1)', (2, 0, 1), c1 if c1 == (2, 0, 1) else c2)
# apl_holonomy theorem on random small graphs (own seeds): solutions = forest transport with root in common fixed set
import random
rnd = random.Random(938); S3 = list(itertools.permutations(range(3))); ok = 0; tests = 0
for _ in range(200):
    n = rnd.randint(2, 5); E = [(rnd.randrange(n), rnd.randrange(n), rnd.choice(S3)) for _ in range(rnd.randint(1, 7))]
    brute = sum(1 for x in itertools.product(range(3), repeat=n) if all(x[v] == g[x[u]] for u, v, g in E))
    # forest transport
    adj = {i: [] for i in range(n)}
    for u, v, g in E: adj[u].append((v, g)); adj[v].append((u, inv(g)))
    p = {}; total = 1
    for r in range(n):
        if r in p: continue
        p[r] = (0, 1, 2); st_ = [r]; comp_ = [r]
        while st_:
            u = st_.pop()
            for v, g in adj[u]:
                if v not in p: p[v] = comp(g, p[u]); st_.append(v); comp_.append(v)
        loops = [comp(inv(p[v]), comp(g, p[u])) for u, v, g in E if u in comp_]
        total *= sum(1 for s in range(3) if all(h[s] == s for h in loops))
    tests += 1; ok += total == brute
rep('apl_holonomy: transport/fixed-set count = brute force (200 own graphs)', 200, ok)
# --- apl_optimize: star of 8 leaves, q=3, peak bucket sizes
q = 3
rep('apl_optimize: center-first peak rows (q^9) / leaf-first (q^2) / factor', (19683, 9, 2187), (q ** 9, q ** 2, q ** 9 // q ** 2))
# --- information_geometry: response peaks and F27 sharply 2-transitive affine group
def lap_eigs(n):
    a = 4 * np.sin(np.pi * np.arange(n) / n) ** 2
    return a[:, None, None] + a[None, :, None] + a[None, None, :]
peaks = []
for n in (3, 5):
    for mu in (0.0, 0.5):
        d = np.zeros((n, n, n)); d[0, 0, 0] = 1; d -= d.mean()
        L = lap_eigs(n) + mu * mu; f = np.fft.fftn(d); f[0, 0, 0] = 0; L[0, 0, 0] = 1
        u = math.log2(9) * np.fft.ifftn(f / L).real  # source = erasure deficit p log2 9 with p=1 at one site, centered
        peaks.append(round(float(u[0, 0, 0]), 10))
rep('information_geometry: peaks (n3 mu0, n3 mu.5, n5 mu0, n5 mu.5)', [0.5739781896, 0.5437030368, 0.6596517870, 0.6149440915], peaks)
# --- propagation: n=81, 4 pi r^2 (u(r)-u(r+1)) along an axis
n = 81; d = np.zeros((n, n, n)); d[0, 0, 0] = 1; d -= d.mean(); L = lap_eigs(n); L[0, 0, 0] = 1
f = np.fft.fftn(d); f[0, 0, 0] = 0; u = np.fft.ifftn(f / L).real
rep('propagation n=81: 4 pi r^2 (u_r - u_{r+1}), r=1..7', [.542542, .771204, .820414, .841433, .85856, .8732, .885129],
    [round(float(4 * np.pi * r * r * (u[r, 0, 0] - u[r + 1, 0, 0])), 6) for r in range(1, 8)])
# reciprocal energy stability threshold a > g^2/lambda1: Hessian of [[L, -g],[ -g, a]] in each mode is PD iff a*lam > g^2
lam1 = 4 * math.sin(math.pi / 9) ** 2; g = 0.7
rep('propagation: stability iff a > g^2/lambda1 (n=9 sample)', (True, False), (min(np.linalg.eigvalsh([[lam1, -g], [-g, g * g / lam1 * 1.01]])) > 0, min(np.linalg.eigvalsh([[lam1, -g], [-g, g * g / lam1 * 0.99]])) > 0))
# --- persistent structures: Gaussian trial energy and threshold coefficient
gg = 1.3; R = 6 * math.pi * math.sqrt(2 * math.pi) / gg ** 2
E = lambda R: 3 / (4 * R * R) - gg * gg / (4 * math.pi * math.sqrt(2 * math.pi) * R)
h = 1e-4 * R
rep('persistent: dE/dR = 0 at R=6 pi sqrt(2pi)/g^2, E<0', (True, True), (abs((E(R + h) - E(R - h)) / (2 * h)) < 1e-9, E(R) < 0))
# Monte Carlo free check of Gaussian kinetic and Coulomb constants by radial quadrature
r = np.linspace(1e-6, 12, 400001); dr = r[1] - r[0]; Rg = 1.0
psi = (np.pi * Rg * Rg) ** -0.75 * np.exp(-r * r / (2 * Rg * Rg)); dpsi = -r / Rg ** 2 * psi
kin = 0.5 * np.sum(dpsi ** 2 * 4 * np.pi * r * r) * dr
# <1/|x-y|> for two densities of per-axis variance R^2/2: difference variance R^2 -> sqrt(2/pi)/R
sig = Rg; dens = (2 * np.pi * sig * sig) ** -1.5 * np.exp(-r * r / (2 * sig * sig)); inv_r = np.sum(dens / r * 4 * np.pi * r * r) * dr
rep('persistent: kinetic 3/(4R^2) and pair term g^2/(4 pi sqrt(2pi) R) at R=1', (round(0.75, 6), round(1 / (4 * math.pi * math.sqrt(2 * math.pi)), 6)), (round(kin, 6), round(inv_r / (8 * math.pi), 6)))
# lattice threshold: quadratic coefficient lambda1/2 - 2 g^2/(N lambda1) for psi=(u+eps phi)/norm
for nn in (3, 9):
    N = nn ** 3; lam = 4 * math.sin(math.pi / nn) ** 2; gc = lam * math.sqrt(N) / 2
    ev = lap_eigs(nn)
    x = np.arange(nn); phi = np.cos(2 * np.pi * x / nn)[:, None, None] * np.ones((1, nn, nn)); phi /= np.linalg.norm(phi)
    def En(eps, gq):
        p = np.ones((nn, nn, nn)) / math.sqrt(N) + eps * phi; p /= np.linalg.norm(p)
        Lp = np.fft.ifftn(np.fft.fftn(p) * ev).real; dd = p * p; dd = dd - dd.mean()
        fd = np.fft.fftn(dd); e2 = ev.copy(); e2[0, 0, 0] = 1; fd[0, 0, 0] = 0
        return float(np.sum(p * Lp) / 2 - gq * gq / 2 * np.sum(dd * np.fft.ifftn(fd / e2).real))
    eps = 1e-4; got = []
    for gq in (0.5 * gc, 2 * gc):
        got.append(round((En(eps, gq) - En(0, gq)) / eps ** 2 / (lam / 2 - 2 * gq * gq / (N * lam)), 3))
    rep('persistent n=%d: E quadratic coeff / formula at g=gc/2, 2gc' % nn, [1.0, 1.0], got)
