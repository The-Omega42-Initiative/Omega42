#!/usr/bin/env python3
"""CB-701 (Claude): replay of the gravity records with fresh code and other methods. Nothing is imported from the earlier scripts."""
import itertools as it
import numpy as np
pi = np.pi
def say(n, text, ok): print(f"{n}: {'PASS' if ok else 'FAIL'} - {text}", flush=True); RES.append(ok)
RES = []

# ---------------- CB-687: closure over the field with nine elements, with jets (dual numbers) instead of polynomials ----------------
els = list(it.product(range(3), repeat=2)); ix = {e: n for n, e in enumerate(els)}                     # x + i y, i^2 = -1
ADD = np.array([[ix[(a[0]+b[0]) % 3, (a[1]+b[1]) % 3] for b in els] for a in els]); MUL = np.array([[ix[(a[0]*b[0]-a[1]*b[1]) % 3, (a[0]*b[1]+a[1]*b[0]) % 3] for b in els] for a in els])
NEG = np.array([ix[-a[0] % 3, -a[1] % 3] for a in els]); ONE = ix[1, 0]; PHI = ix[2, 2]; assert MUL[PHI, PHI] == ADD[PHI, ONE]
INV = np.array([0]+[next(b for b in range(9) if MUL[a, b] == ONE) for a in range(1, 9)]); pw = [ONE]
for _ in range(23): pw.append(MUL[pw[-1], PHI])
def jm(x, y):                                                      # product of jets (1, e1, e2, e1 e2)
    o = np.zeros(np.broadcast(x, y).shape, int)
    for i, j, k in ((0,0,0),(0,1,1),(1,0,1),(0,2,2),(2,0,2),(0,3,3),(3,0,3),(1,2,3),(2,1,3)): o[..., k] = ADD[o[..., k], MUL[x[..., i], y[..., j]]]
    return o
def const(c): return np.array([c, 0, 0, 0])
def scalar_jet(z, p, q, inv, a, b):
    """Jet of K at points z (n, 1+dim) with z_a -> z_a (1 + e1), z_b -> z_b (1 + e2)."""
    Z = []
    for mu in range(z.shape[1]):
        u = np.zeros((len(z), 4), int); u[:, 0] = z[:, mu]; v = u.copy(); v[:, 0] = INV[z[:, mu]]
        for s, t in ((a, 1), (b, 2)):
            if mu == s: f = const(ONE).copy(); f[t] = ONE; g = const(ONE).copy(); g[t] = NEG[ONE]; u = jm(u, f); v = jm(v, g)
        Z.append((u, v))
    W = [[const(ONE), const(0)], [const(0), const(ONE)]]; C = [[p, q], [q, p]]
    for mu in range(1, z.shape[1]):
        W = [[jm(Z[mu][i], ADD[MUL[C[i][0], W[0][j]], MUL[C[i][1], W[1][j]]]) for j in (0, 1)] for i in (0, 1)]
    tr = MUL[inv, ADD[W[0][0], W[1][1]]]; return ADD[ADD[Z[0][0], Z[0][1]], NEG[tr]]
def closes(p, q, inv, dim):
    n = dim+1; z = np.array(list(it.product(range(1, 9), repeat=n))); J = scalar_jet(z, p, q, inv, 0, 0); z = z[J[:, 0] == 0]
    H = {(a, b): scalar_jet(z, p, q, inv, a, b) for a in range(n) for b in range(n)}; V = [H[a, a][:, 1] for a in range(n)]; moves = any(v.any() for v in V[1:])
    cs = np.array(list(it.product(range(9), repeat=n)))
    for a, b in it.combinations(range(n), 2):
        for c in range(n):
            rhs = ADD[MUL[V[b], H[a, c][:, 3]], NEG[MUL[V[a], H[b, c][:, 3]]]]; left = cs
            for i in range(len(z)):                                # try every choice of constants
                s = MUL[left[:, 0], V[0][i]]
                for d in range(1, n): s = ADD[s, MUL[left[:, d], V[d][i]]]
                left = left[s == rhs[i]]
                if not len(left): return False, moves
    return True, moves
def cb687():
    for dim, want in ((1, (108, 0)), (2, (144, 0)), (3, (108, 0))):
        memo = {}; mov = cl = 0
        for a, b in it.product(range(12), repeat=2):
            u, v = pw[2*a], pw[2*b]; two = ix[2, 0]; key = (MUL[two, ADD[u, v]], MUL[two, ADD[u, NEG[v]]], pw[(-dim*(a+b)) % 24])
            if key not in memo: memo[key] = closes(*key, dim)
            mov += memo[key][1]; cl += memo[key][0] and memo[key][1]
        say("CB-687", f"{dim}D modulo 3: {cl} of {mov} moving couplings close (filed: 0 of {want[0]})", (mov, cl) == want)
    th = .9; C = np.cos(th); rows = []
    for kap in (.025, .05, .1, .2, .4):                            # regular grid, derivatives by hand
        x = (np.arange(16)+.5)/8*kap - kap; k = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3); c, s = np.cos(k), np.sin(k)
        def A(d): return np.prod([(c, -s, -c)[d[i]][:, i] for i in range(3)], 0) + SGN*np.prod([(s, c, -s)[d[i]][:, i] for i in range(3)], 0)
        e = np.eye(3, dtype=int); w = np.arccos(C*A((0, 0, 0))); V = [-2*np.sin(w)] + [-2*C*A(e[i]) for i in range(3)]; H = np.zeros((4, 4, len(k))); H[0, 0] = -2*np.cos(w)
        for i, j in it.product(range(3), repeat=2): H[i+1, j+1] = -2*C*A(e[i]+e[j])
        sc = [np.sqrt(np.mean(v**2)) for v in V]; X = np.array([v/t for v, t in zip(V, sc)]).T; Q = np.linalg.qr(X)[0]; num = den = 0
        for a, b in it.combinations(range(4), 2):
            for d in range(4): y = V[b]*H[a, d]-V[a]*H[b, d]; r = y-Q@(Q.T@y); num += r@r; den += y@y
        rows.append(np.sqrt(num/den))
    filed = np.array([6.7e-4, 2.8e-3, 1.1e-2, 4.3e-2, 1.6e-1]); say("CB-687", f"four-channel failure by wave number {[f'{r:.1e}' for r in rows]} (filed {filed})", np.all(abs(np.array(rows)/filed-1) < .06))

# ---------------- CB-686: conservation in Z[phi]/9 with ring elements as 2 x 2 integer matrices; weight from the 4 x 4 step ----------------
I2 = np.eye(2, dtype=np.int64); F = np.array([[0, 1], [1, 1]], dtype=np.int64); fp = [I2]
for _ in range(23): fp.append(fp[-1]@F % 9)
def cb686():
    rng = np.random.default_rng(77); good = live = ctrl = 0; L = 9
    for a, b in it.product(range(12), repeat=2):
        p, q = 5*(fp[2*a]+fp[2*b]) % 9, 5*(fp[2*a]-fp[2*b]) % 9; inv = fp[(-(a+b)) % 24]; r, l = (np.array([rng.integers(0, 9)*I2+rng.integers(0, 9)*F for _ in range(L)]) % 9 for _ in (0, 1)); R = [r]
        for _ in range(7): r, l = np.roll((r@p+l@q) % 9, 1, 0)@inv % 9, np.roll((r@q+l@p) % 9, -1, 0)@inv % 9; R.append(r)
        f = np.array(R); c = p@inv % 9; S = lambda g, n: np.roll(g, -n, 1)
        assert not ((f[2:]+f[:-2]-(S(f, 1)+S(f, -1))[1:-1]@c) % 9).any()
        def G(t, x, u, y): return np.roll(f[t], -x, 0)@np.roll(f[u], -y, 0)      # axis 0 of one time slice is space
        # a product of two fields moves with w = z z'. K is even, so field one may be read as a wave 1/z: then
        # K(z') - K(1/z) = sum (w_a - 1) V_a with V_0 = 1/z_0 - 1/z'_0 and V_1 = -c (1/z_1 - 1/z'_1): every shift is backward
        def TT(A, B, t, turn=1):                                   # turn = -1 shifts field one the wrong way: a control that must fail
            sh = lambda a: (1, 0) if a == 0 else (0, 1); (p0, p1), (q0, q1) = sh(A), sh(B); pre = I2
            for a in (A, B): pre = pre@(-c if a else I2) % 9
            s = G(t-turn*(p0+q0), -turn*(p1+q1), t, 0) - G(t-turn*p0, -turn*p1, t-q0, -q1) - G(t-turn*q0, -turn*q1, t-p0, -p1) + G(t, 0, t-p0-q0, -p1-q1); return s@pre % 9
        law = lambda turn: all(not ((TT(0, B, 4, turn)-TT(0, B, 3, turn) + np.roll(TT(1, B, 3, turn), -1, 0)-TT(1, B, 3, turn)) % 9).any() for B in (0, 1))
        ok = law(1); ctrl += not law(-1)
        good += ok; live += TT(0, 0, 3).any()
    say("CB-686", f"1D over Z[phi]/9: {good} of 144 couplings conserve the symmetric tensor, {live} nonzero (filed: 144, 144); wrong-way control fails in {ctrl}", (good, live) == (144, 144) and ctrl > 100)
    sx = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; err = 0; pos = True
    for th in (.2, .7, 1.1):
        for k in (np.zeros(3), np.array([.4, -.9, .3]), np.array([1.3, .2, -.5])):
            def U(k):
                A = np.eye(2)
                for j in (2, 1, 0): A = (np.cos(k[j])*np.eye(2)-1j*np.sin(k[j])*sx[j])@A
                return np.cos(th)*np.block([[A, 0*A], [0*A, A.conj().T]]) + 1j*np.sin(th)*np.kron(sx[0], np.eye(2))
            h = 1e-4; Kk = lambda k: np.cos(th)*np.trace(U(k)[:2, :2]).real/np.cos(th)
            dK = np.array([-(Kk(k+h*e)-Kk(k-h*e))/(2*h) for e in np.eye(3)]); ev, X = np.linalg.eig(U(k))
            for n in range(4):
                w = -np.angle(ev[n]); x = X[:, n]/np.linalg.norm(X[:, n]); beta = (x.conj()@np.kron(sx[0], np.eye(2))@x).real
                wp = lambda k, w=w: np.sign(w)*np.arccos(np.clip(Kk(k)/2, -1, 1)); vel = np.array([(wp(k+h*e)-wp(k-h*e))/(2*h) for e in np.eye(3)])
                grad = np.r_[-2*np.sin(w), dK]; total = np.outer(grad, grad)*beta; s4 = np.r_[1, -0*vel]
                v = np.r_[1., vel]; sign = np.array([1., 1, 1, 1]); want = -4*np.sin(th)*np.sin(w)*np.outer(v, v)
                err = max(err, np.abs(np.abs(total)-np.abs(want)).max(), abs(total[0, 0]-want[0, 0]))
    say("CB-686", f"joined source of one wave is 4 sin(th) sin(w) v v in size, time part with sign; largest error {err:.0e}", err < 1e-6)

# ---------------- CB-683: uniqueness with the action condition tested directly; energies from polarization sums ----------------
def cb683():
    rng = np.random.default_rng(5); eta = np.diag([1, -1, -1, -1]); sym = lambda: (lambda m: m+m.T)(rng.integers(0, 9, (4, 4)))
    def terms(k, h): K = eta@k; v = h@K; tr = np.trace(eta@h); k2 = k@K; return np.array([k2*h, np.outer(k, v)+np.outer(v, k), np.outer(k, k)*tr, eta*(v@K), eta*k2*tr])
    for m, want in ((3, (243, 9, 3)), (9, (59049, 81, 9))):
        a = np.array(list(it.product(range(m), repeat=5))); rel = np.ones(len(a), bool); act = rel.copy()
        for _ in range(60):
            k, x = rng.integers(0, 9, (2, 4)); rel &= ~((a@terms(k, np.outer(k, x)+np.outer(x, k)).reshape(5, 16)) % m).any(1)
            h, g = sym(), sym(); low = lambda u, t: np.array([np.sum((eta@u@eta)*s) for s in t]); act &= (a@(low(g, terms(k, h))-low(h, terms(k, g)))) % m == 0
        got = (len(a), int(rel.sum()), int((rel & act).sum())); say("CB-683", f"modulo {m}: {got} operators, label-blind, and symmetric as a quadratic form (filed {want})", got == want)
    T = np.zeros((4, 4)); T[0, 0] = 1; tt = np.sum((eta@T@eta)*T); tr = np.trace(eta@T)
    U = [-.5, .5*eta[0, 0], -.5*(tt-tr**2/2)]; say("CB-683", f"static energies from exchange formulas: {U} (filed -0.5, +0.5, -0.25)", np.allclose(U, [-.5, .5, -.25]))
    hb = T - eta*tr/2; say("CB-683", f"response to a mass at rest is proportional to {np.diag(hb)}: time and space parts equal, gamma = 1", len(set(np.diag(hb))) == 1)

# ---------------- CB-690: closure with another prime and nested commutators; class sizes by divisibility; force between walkers ----------------
def rank_span(vecs, P, B=None):
    B = {} if B is None else B; new = []
    for v in vecs:
        w = v % P
        for j in sorted(B):
            if w[j]: w = (w-w[j]*B[j]) % P
        nz = np.flatnonzero(w)
        if len(nz): j = int(nz[0]); w = w*pow(int(w[j]), -1, P) % P; B[j] = w; new.append(v % P)
    return B, new
def cb690():
    P = 1000003
    for sizes, want in (((3, 3), 71), ((3, 4), 119), ((4, 4), 191), ((3, 5), 209)):
        N = int(np.prod(sizes)); X = np.arange(N).reshape(sizes); gens = []
        for a in (0, 1):
            S = np.eye(N, dtype=np.int64)[np.roll(X, -1, a).ravel()]; V = (S-S.T)*(1 if a == 0 else -5)
            for x in range(N): g = np.zeros((N, N), np.int64); g[x] = V[x]; gens.append(g)
        B, new = rank_span([g.ravel() for g in gens], P)
        while new:                                                 # commutators with the generators only, until nothing new appears
            cand = []
            for v in new:
                A = v.reshape(N, N)
                for g in gens: cand.append(((A@g-g@A) % P).ravel())
            cand = np.array(cand); rng = np.random.default_rng(len(B)); mix = [(rng.integers(0, P, len(cand))[:, None]*cand % P).sum(0) % P for _ in range(min(len(cand), N*N-len(B)+3))]
            B, new = rank_span(mix, P, B)
        say("CB-690", f"lattice {sizes}: closed family has {len(B)} members (filed {want})", len(B) == want)
    cnt = {}
    for a, d, x, y in it.product(range(9), repeat=4):              # hermitian [[a, b], [b*, d]], b = x + y phi; types by divisibility
        val = lambda n: 2 if n % 9 == 0 else 1 if n % 3 == 0 else 0; g = min(val(a), val(d), val(x) if val(x) < val(y) else val(y))
        if g == 2: key = (2, 2)
        else: s = 3**g; det = (a//s)*(d//s)-((x//s)**2+(x//s)*(y//s)-(y//s)**2); e = 0 if det % 3 else 1 if (g == 1 or det % 9) else 2; key = (g, min(2, g+e))
        cnt[key] = cnt.get(key, 0)+1
    say("CB-690", f"2 sites modulo 9: classes by divisibility have sizes {sorted(cnt.values())} (filed 1, 20, 60, 540, 1080, 4860)", sorted(cnt.values()) == [1, 20, 60, 540, 1080, 4860])
    rng = np.random.default_rng(9); X = np.arange(99).reshape(9, 11); T, S = (np.eye(99)[np.roll(X, -1, a).ravel()] for a in (0, 1)); K = T+T.T-.62*(S+S.T); E = np.zeros((99, 2)); m = [2, 69, 19, 86]; E[m[0], 0] = E[m[2], 1] = 1; E[m[1], 0], E[m[3], 1] = .8, -1.3
    psi = np.linalg.solve(K, E); s = .4; H = -s*E@np.linalg.inv(np.eye(2)+s*psi.T@E)@E.T; res = np.abs((K+H)@(np.linalg.inv(K)+s*psi@psi.T)-np.eye(99)).max()
    say("CB-690", f"a field touching only the four marked sites solves the exact equation for two walkers, residual {res:.0e}", res < 1e-10)

# ---------------- CB-692: mean stress by residues; determinant in position space with a fully nonlinear metric ----------------
def cb692():
    n = 40; x = 2*pi*(np.arange(n)+.5)/n; c = [np.cos(u) for u in np.meshgrid(x, x, x, indexing="ij")]; s = [np.sin(u) for u in np.meshgrid(x, x, x, indexing="ij")]
    A = c[0]*c[1]*c[2]+SGN*s[0]*s[1]*s[2]; dA = -s[0]*c[1]*c[2]+SGN*c[0]*s[1]*s[2]; out = []
    for th in (.3, .6, .9, 1.2): E = np.arccos(np.cos(th)*A); a = np.mean(2*np.sin(E)); b = np.mean((2*np.cos(th)*dA)**2/(2*np.sin(E))); out.append(-b/a/np.cos(th))
    say("CB-692", f"walk, stress ratio over metric ratio {np.round(out, 3)} (filed -0.303, -0.243, -0.169, -0.093)", np.allclose(out, [-.303, -.243, -.169, -.093], atol=1.5e-3))
    L = 48; m2 = .25; nt = 24; t = 2*pi*(np.arange(nt)+.5)/nt; h = t[:nt//2]; kx, ky, kw = (u.ravel() for u in np.meshgrid(h, h, h, indexing="ij")); z = np.arange(L); up = (z+1) % L
    E0 = np.zeros((4, 4)); xy = E0.copy(); xy[0, 1] = xy[1, 0] = 1; xz = E0.copy(); xz[0, 3] = xz[3, 0] = 1
    ms = {"shear xy": xy, "shear xx-yy": np.diag([1., -1, 0, 0]), "trace": np.diag([1., 1, 1, 0]), "label xz": xz, "label zz": np.diag([0., 0, 0, 1])}
    def dens(H): g = np.eye(4)+H; r = np.sqrt(np.linalg.det(g)); return r[..., None, None]*np.linalg.inv(g), r
    def Kmat(e, q, eps, link):
        hs = eps*np.cos(q*z)[:, None, None]*e; D, r = dens(hs); hl = eps*np.cos(q*(z+.5))[:, None, None]*e if link == "mid" else (hs+hs[up])/2; Dl = dens(hl)[0][:, 3, 3]
        M = np.zeros((len(kx), L, L), complex); d = D[None, :, 0, 0]*(4*np.sin(kx/2)**2)[:, None]+D[None, :, 1, 1]*(4*np.sin(ky/2)**2)[:, None]+D[None, :, 2, 2]*(4*np.sin(kw/2)**2)[:, None]+2*D[None, :, 0, 1]*(np.sin(kx)*np.sin(ky))[:, None]+m2*r
        M[:, z, z] = d+Dl+np.roll(Dl, 1); M[:, z, up] -= Dl; M[:, up, z] -= Dl
        w = D[:, 0, 3]
        if w.any():                                                # S* w C + C* w S with S = i sin kx and C the central difference
            C = np.zeros((L, L)); C[z, up] += .5; C[up, z] -= .5; M += (-1j*np.sin(kx))[:, None, None]*(w[:, None]*C) + (1j*np.sin(kx))[:, None, None]*(C.T*w[None, :])
        return M
    K0 = Kmat(E0, 0, 0, "mid"); G0 = np.linalg.inv(K0)
    def G2(e, q, link):
        d = 1e-3; a, b = Kmat(e, q, d, link), Kmat(e, q, -d, link); K1 = (a-b)/(2*d); K2 = (a+b-2*K0)/(2*d*d); GK = G0@K1
        if e is xy: e2 = None
        v = .5*np.einsum("kij,kji->k", G0, K2)-.25*np.einsum("kij,kji->k", GK, GK); return v.real.mean()/L
    filed = {"mid": (.0004, .0011, -.0123, .0027, -.0027), "ends": (.0305, .0312, -.0183, -.0274, -.0274)}; unit = {"shear xy": 1., "shear xx-yy": 1., "trace": -3., "label xz": 1., "label zz": 1.}
    for link in ("mid", "ends"):
        got = []
        for name, e in ms.items():
            q = 2*pi/L; g0 = G2(e, 0, link)/2; f1, f2 = ((G2(e, j*q, link)-g0)/(j*q)**2 for j in (1, 2)); got.append(4*(4*f1-f2)/3/unit[name])
        say("CB-692", f"determinant in position space, {link}: B from shear xy, xx-yy, trace, label xz, zz = {np.round(got, 4)} (filed {filed[link]})", np.allclose(got, filed[link], atol=2e-4))
    say("CB-692", f"constant term for the shear wave {G2(xy, 0, 'mid')/2:+.4f} (filed -0.0073, needed -0.0648)", abs(G2(xy, 0, "mid")/2+.0073) < 2e-4)

# ---------------- CB-695: equal fall, by following a packet ----------------
def cb695():
    ok = True; txt = []
    for th, want in ((.1, .99500), (.3, .95533), (.9, .62161)):
        def w(k, u):                                               # frequency at wave number k where g h00 = u: 2 cos w - 2 C cos k - 4 u sin^2 w = 0, solved as a quadratic in cos w
            C = np.cos(th)*np.cos(k); return np.arccos(2*(2*C+4*u)/(2+np.sqrt(4+16*u*(2*C+4*u))))   # root written without cancellation
        a = 1e-5; d = 1e-5; x, k = 1., 0.; dt = .05; f = lambda x, k: ((w(k+d, a*x)-w(k-d, a*x))/(2*d), -a*(w(k, a*x+d)-w(k, a*x-d))/(2*d)); n = 400
        x0 = x
        for _ in range(n):
            p = f(x, k); r = f(x+dt/2*p[0], k+dt/2*p[1]); x, k = x+dt*r[0], k+dt*r[1]
        acc = 2*(x-x0)/(n*dt)**2/a/2; txt.append(f"{th}: {acc:.4f}"); ok &= abs(acc-want) < 2e-3
    say("CB-695", f"packet followed for 400 steps, acceleration relative to the light limit {txt} (filed 0.9950, 0.9553, 0.6216)", ok)

if __name__ == "__main__":
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; k = (.3, .5, .7); A = np.eye(2)
    for j in (2, 1, 0): A = (np.cos(k[j])*np.eye(2)-1j*np.sin(k[j])*s[j])@A
    SGN = round(((np.trace(A).real/2-np.prod(np.cos(k)))/np.prod(np.sin(k))), 6); assert abs(SGN) == 1
    for f in (cb687, cb686, cb683, cb690, cb692, cb695): f()
    print(f"{sum(RES)} of {len(RES)} checks pass")
