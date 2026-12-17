#!/usr/bin/env python3
"""CB-686 (Claude): is there a symmetric, exactly conserved energy-momentum for the two-channel native walk?
The walk: mix the two channels with a native coupling (p, q), move right/left along one axis; repeat for each axis.
Parts 1 and 2 are exact over Z[phi]/9 (NumPy integers). Part 4 is exact over Z[phi]/9 and then complex. The rest uses complex amplitudes."""
import itertools as it
import numpy as np
M = 9


# ---------- amplitudes: ring elements as integer arrays [..., 2], or complex arrays ----------
class Native:
    one, zero = (1, 0), (0, 0)
    def mul(s, x, y): x, y = np.asarray(x), np.asarray(y); a, b, c, d = x[..., 0], x[..., 1], y[..., 0], y[..., 1]; return np.stack([(a*c+b*d) % M, (a*d+b*c+b*d) % M], -1)
    def add(s, x, y): return (np.asarray(x)+np.asarray(y)) % M
    def null(s, x): return not np.any(np.asarray(x) % M)
    def neg(s, x): return (-np.asarray(x)) % M
    def random(s, rng, shape): return rng.integers(0, M, shape + (2,))


class Complex:
    one, zero = 1.+0j, 0j
    def mul(s, x, y): return np.asarray(x)*np.asarray(y)
    def add(s, x, y): return np.asarray(x)+np.asarray(y)
    def null(s, x): return np.abs(x).max() < 1e-13
    def neg(s, x): return -np.asarray(x)
    def random(s, rng, shape): return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def pmul(A, P, Q):                                                 # Laurent polynomials {exponent tuple: coefficient}
    out = {}
    for a, x in P.items():
        for b, y in Q.items():
            e = tuple(i+j for i, j in zip(a, b)); out[e] = A.add(out.get(e, A.zero), A.mul(x, y))
    return {e: c for e, c in out.items() if not A.null(c)}


def trace(A, p, q, dim):                                           # trace of the one-step matrix
    o = (0,)*dim; W = [[{o: A.one}, {}], [{}, {o: A.one}]]
    for ax in range(dim):
        R, L = tuple(+(i == ax) for i in range(dim)), tuple(-(i == ax) for i in range(dim))
        step = [[{R: p}, {R: q}], [{L: q}, {L: p}]]; new = [[{}, {}], [{}, {}]]
        for i, j, k in it.product(range(2), repeat=3):
            for e, c in pmul(A, step[i][k], W[k][j]).items(): new[i][j][e] = A.add(new[i][j].get(e, A.zero), c)
        W = new
    t = dict(W[0][0])
    for e, c in W[1][1].items(): t[e] = A.add(t.get(e, A.zero), c)
    return {tuple(-i for i in e): c for e, c in t.items() if not A.null(c)}   # as a shift of the argument of the field


def vector(A, K):
    """K(z') - K(z) = sum (w_a - 1) V^a, w = z'/z. V^a as {(offset of field 1, offset of field 2): coefficient}."""
    n = len(next(iter(K))); V = [{} for _ in range(n)]
    for a, c in K.items():
        done = [0]*n
        for mu in range(n):
            for m in (range(a[mu]) if a[mu] > 0 else range(a[mu], 0)):
                w = list(done); w[mu] = m
                key = (tuple(i-j for i, j in zip(w, a)), tuple(w)); cc = c if a[mu] > 0 else A.neg(c)
                V[mu][key] = A.add(V[mu].get(key, A.zero), cc)
            done[mu] = a[mu]
    return V


def walk(A, p, q, inv, dim, L, T, rng):
    """Both channels at times 0..T-1, with the common phase per step removed by inv."""
    f = [A.random(rng, (L,)*dim) for _ in range(2)]; out = [f]
    for _ in range(T-1):
        r, l = out[-1]
        for ax in range(dim):
            r, l = A.add(A.mul(r, p), A.mul(l, q)), A.add(A.mul(r, q), A.mul(l, p)); r, l = np.roll(r, 1, ax), np.roll(l, -1, ax)
        out.append([A.mul(r, inv), A.mul(l, inv)])
    return [np.stack([s[c] for s in out]) for c in range(2)]


def tensor(A, V, f1, f2, t, dim):
    """T^ab at time t: minus the product of the kernels V^a and V^b, applied to the pair of fields."""
    n = dim+1; out = {}; at = {}
    def get(f, o, tag):
        if (tag, o) not in at: at[tag, o] = np.roll(f[t+o[0]], tuple(-i for i in o[1:]), tuple(range(dim)))
        return at[tag, o]
    for a in range(n):
        for b in range(a, n):
            ker = {}
            for (x1, y1), c1 in V[a].items():
                for (x2, y2), c2 in V[b].items():
                    k = (tuple(map(sum, zip(x1, x2))), tuple(map(sum, zip(y1, y2)))); ker[k] = A.add(ker.get(k, A.zero), A.mul(c1, c2))
            s = 0*f1[0]
            for (x, y), c in ker.items():
                if not A.null(c): s = A.add(s, A.mul(A.mul(get(f1, x, 1), get(f2, y, 2)), c))
            out[a, b] = out[b, a] = A.neg(s)
    return out


def test(A, p, q, inv, dim, L, rng, conj=False):
    c = trace(A, p, q, dim); K = {(1,)+(0,)*dim: A.one, (-1,)+(0,)*dim: A.one}
    for e, v in c.items(): K[(0,)+e] = A.neg(A.mul(v, inv))
    f = walk(A, p, q, inv, dim, L, 8, rng); worst = 0; size = 0; tot = []
    for g in f:                                                    # every component obeys the scalar equation K = 0
        s = 0*g[0]
        for e, v in K.items(): s = A.add(s, A.mul(np.roll(g[3+e[0]], tuple(-i for i in e[1:]), tuple(range(dim))), v))
        assert A.null(s)
    V = vector(A, K); Ts = []
    for t in (3, 4):
        parts = [tensor(A, V, np.conj(g) if conj else g, g, t, dim) for g in f]
        Ts.append({k: A.add(parts[0][k], parts[1][k]) for k in parts[0]})
    T0, T1 = Ts
    for b in range(dim+1):
        d = A.add(T1[0, b], A.neg(T0[0, b]))
        for i in range(dim): d = A.add(d, A.add(np.roll(T0[i+1, b], -1, i), A.neg(T0[i+1, b])))
        assert A.null(d) if not conj else np.abs(d).max() < 1e-11; worst = max(worst, np.abs(d).max())
    return T0, T1, worst


def native():
    A = Native(); phi = [np.array(A.one)]
    for _ in range(23): phi.append(A.mul(phi[-1], (0, 1)))
    rng = np.random.default_rng(1)
    for dim, L, cases in ((1, 9, list(it.product(range(12), repeat=2))), (2, 5, list(it.product(range(12), repeat=2))), (3, 4, [(a, b) for a, b in it.product(range(12), repeat=2) if (5*a+b) % 6 == 0])):
        n = live = 0
        for a, b in cases:
            u, v = phi[2*a], phi[2*b]; p, q = A.mul(A.add(u, v), (5, 0)), A.mul(A.add(u, A.neg(v)), (5, 0))
            T0, _, _ = test(A, p, q, phi[(-dim*(a+b)) % 24], dim, L, rng); n += 1; live += any(np.any(x) for x in T0.values())
        print(f"1. {dim} space dimension(s), Z[phi]/9: {n} couplings tested, {live} with a nonzero tensor; symmetric and exactly conserved in all")


def real():
    A = Complex(); rng = np.random.default_rng(2)
    for dim, L in ((1, 16), (2, 8), (3, 6)):
        for th in (.3, .9, 1.4):
            T0, T1, w = test(A, np.cos(th)+0j, 1j*np.sin(th), 1+0j, dim, L, rng, conj=True)
            e = [T0[0, 0].sum(), T1[0, 0].sum()]; assert e[0].real > 0 and abs(e[0]-e[1]) < 1e-10*abs(e[0]) and abs(e[0].imag) < 1e-10*abs(e[0])
            print(f"2. complex amplitudes, {dim}D, mixing {th}: conservation error {w:.0e}, total T^00 = {e[0].real:.3f}, change {abs(e[0]-e[1]):.0e}, lowest local value {T0[0,0].real.min():+.2f}")


def particle():
    """One wave: total T^ab against (velocity a)(velocity b)(4 sin^2 w)(total norm)."""
    from math import cos, sin
    A = Complex(); dim, L, th = 3, 6, .9; p, q = cos(th)+0j, 1j*sin(th); n = 2*np.pi*np.array([1, 2, 0])/L
    def W(k):
        m = np.eye(2)
        for s in k: m = np.diag([np.exp(-1j*s), np.exp(1j*s)])@np.array([[p, q], [q, p]])@m
        return m
    ev, U = np.linalg.eig(W(n)); x = np.indices((L,)*dim); wave = np.exp(1j*np.tensordot(n, x, 1)); c = trace(A, p, q, dim)
    K = {(1, 0, 0, 0): 1, (-1, 0, 0, 0): 1, **{(0,)+e: -v for e, v in c.items()}}; V = vector(A, K)
    for i in range(2):
        w = -np.angle(ev[i]); om = lambda k: np.arccos(np.trace(W(k)).real/2)*np.sign(w); h = 1e-5
        v = np.array([1.]+[(om(n+h*e)-om(n-h*e))/(2*h) for e in np.eye(3)])
        f = [np.stack([U[j, i]*wave*ev[i]**t for t in range(8)]) for j in range(2)]
        Ts = [tensor(A, V, np.conj(g), g, 3, dim) for g in f]; tot = np.array([[sum(T[a, b].sum() for T in Ts) for b in range(4)] for a in range(4)])
        want = np.outer(v, v)*4*np.sin(w)**2*L**3*np.sum(abs(U[:, i])**2)
        assert np.allclose(tot, want, atol=1e-5*abs(want).max()); print(f"   single wave, frequency {w:+.3f}: total T^ab = v^a v^b * 4 sin^2(w) * norm, agreed to 1e-5; T^00 = {tot[0,0].real:.2f}")


def isotropy():
    """Curvature of the frequency at rest: how the walk responds to a push in each direction."""
    from math import cos, sin
    X = np.array([[0, 1], [1, 0]]); 
    def om(k, th):
        W = np.eye(2)
        for s in k: W = np.diag([np.exp(-1j*s), np.exp(1j*s)])@(cos(th)*np.eye(2)+1j*sin(th)*X)@W
        return np.arccos(np.clip(np.trace(W).real/2, -1, 1))
    for th in (.1, .3, .9):
        h = 1e-3; H = np.array([[(om(h*(i+j), th)-om(h*(i-j), th)-om(h*(j-i), th)+om(-h*(i+j), th))/(4*h*h) for j in np.eye(3)] for i in np.eye(3)])
        print(f"3. 3D, mixing {th}: response to pushes along its three principal directions {np.round(np.linalg.eigvalsh(H), 3)}")


def even():
    """Four channels: each axis moves along its own spin direction; two mirror halves joined by a native coupling."""
    class NativeBar(Native):
        def bar(s, x): x = np.asarray(x); return np.stack([(x[..., 0]+x[..., 1]) % M, (-x[..., 1]) % M], -1)
    class ComplexBar(Complex):
        def bar(s, x): return np.conj(x)
    R = NativeBar(); phi = [np.array((1, 0))]
    for _ in range(23): phi.append(R.mul(phi[-1], (0, 1)))
    i9 = phi[6]; assert R.null(R.add(R.mul(i9, i9), (1, 0))) and R.null(R.add(R.bar(i9), i9))
    def build(A, i, half, p, q):
        one, z = np.asarray(A.one), np.asarray(A.zero); n = A.neg; m = A.mul; h = np.asarray(half)
        spin = [((z, one), (one, z)), ((z, n(i)), (i, z)), ((one, z), (z, n(one)))]
        proj = [[[[m(h, A.add(one if a == b else z, sg(s[a][b]))) for b in range(2)] for a in range(2)] for sg in (lambda x: x, n)] for s in spin]
        def half_step(f, sign, ax, L):                             # forward for one spin direction, backward for the other
            out = [0*f[0], 0*f[1]]
            for k, d in ((0, 1), (1, -1)):
                for a in range(2): out[a] = A.add(out[a], np.roll(A.add(m(f[0], proj[ax][k][a][0]), m(f[1], proj[ax][k][a][1])), sign*d, ax))
            return out
        def step(f, L):
            u, l = f[:2], f[2:]; Au, Al = u, l
            for ax in (2, 1, 0): Au = half_step(Au, 1, ax, L)
            for ax in (0, 1, 2): Al = half_step(Al, -1, ax, L)
            return [A.add(m(Au[a], p), m(l[a], q)) for a in range(2)] + [A.add(m(u[a], q), m(Al[a], p)) for a in range(2)]
        P = [[{(0, 0, 0): one}, {}], [{}, {(0, 0, 0): one}]]       # symbol of the moving part
        for ax in (2, 1, 0):
            new = [[{}, {}], [{}, {}]]
            for a, b, c in it.product(range(2), repeat=3):
                st = {tuple(d*(j == ax) for j in range(3)): proj[ax][k][a][c] for k, d in ((0, 1), (1, -1)) if not A.null(proj[ax][k][a][c])}
                for e, v in pmul(A, st, P[c][b]).items(): new[a][b][e] = A.add(new[a][b].get(e, z), v)
            P = new
        K = {(1, 0, 0, 0): one, (-1, 0, 0, 0): one}
        for a in range(2):
            for e, v in P[a][a].items(): k = (0,)+tuple(-j for j in e); K[k] = A.add(K.get(k, z), n(m(v, p)))
        return step, {e: v for e, v in K.items() if not A.null(v)}
    def run(A, i, half, p, q, L, rng, mixed=False, start=None):
        step, K = build(A, i, half, p, q); fs = [start or [A.random(rng, (L,)*3) for _ in range(4)]]
        for _ in range(7): fs.append(step(fs[-1], L))
        f = [np.stack([s[c] for s in fs]) for c in range(4)]; V = vector(A, K); Ts = []
        for g in f:
            s = 0*g[0]
            for e, v in K.items(): s = A.add(s, A.mul(np.roll(g[3+e[0]], tuple(-j for j in e[1:]), (0, 1, 2)), v))
            assert np.abs(s).max() < 1e-12
        for t in (3, 4):
            pairs = ((0, 2), (1, 3), (2, 0), (3, 1)) if mixed else ((0, 0), (1, 1), (2, 2), (3, 3))
            ps = [tensor(A, V, A.bar(f[x]), f[y], t, 3) for x, y in pairs]; T = ps[0]
            for x in ps[1:]: T = {k: A.add(T[k], x[k]) for k in T}
            Ts.append(T)
        for b in range(4):
            d = A.add(Ts[1][0, b], A.neg(Ts[0][0, b]))
            for j in range(3): d = A.add(d, A.add(np.roll(Ts[0][j+1, b], -1, j), A.neg(Ts[0][j+1, b])))
            assert np.abs(d).max() < 1e-9
        # the same source in the form the CB-683 operator accepts: J_ab = eta_a eta_b S_a S_b T^ab, then sum_a eta_a B_a J_ab = 0
        eta = (1, -1, -1, -1); sh = lambda x, a, n: x if a == 0 else np.roll(x, -n, a-1)
        def J(a, b, n): return A.mul(sh(sh(Ts[n][a, b], a, 1), b, 1), A.one if eta[a]*eta[b] == 1 else A.neg(A.one))
        for b in range(1, 4):                                      # J at time n is T one step later when an index is 0
            tot = A.add(J(0, b, 1), A.neg(J(0, b, 0)))
            for a in range(1, 4): tot = A.add(tot, A.mul(A.add(J(a, b, 0), A.neg(sh(J(a, b, 0), a, -1))), A.neg(A.one)))
            assert np.abs(tot).max() < 1e-9
        return Ts, K
    rng = np.random.default_rng(4); live = [0, 0]
    for a in range(12):
        u, v = phi[2*a], phi[(-2*a) % 24]; p, q = R.mul(R.add(u, v), (5, 0)), R.mul(R.add(u, R.neg(v)), (5, 0))
        for L in (4, 5):
            for mx in (False, True): Ts, _ = run(R, i9, (5, 0), p, q, L, rng, mx); live[mx] += any(np.any(x) for x in Ts[0].values())
    print(f"4. four-channel walk over Z[phi]/9 in 3D: 12 native couplings on lattices of side 4 and 5, all symmetric, exactly conserved and accepted by the CB-683 divergence condition; nonzero of 24: plain {live[0]}, joined {live[1]}")
    A = ComplexBar()
    for th in (.3, .9):
        Ts, K = run(A, 1j, .5, np.cos(th)+0j, 1j*np.sin(th), 6, rng); e = [T[0, 0].sum() for T in Ts]; assert e[0].real > 0 and abs(e[0]-e[1]) < 1e-9*abs(e[0])
        om = lambda k: np.arccos(-sum(v*np.exp(1j*np.dot(x[1:], k)) for x, v in K.items() if x[0] == 0).real/2); h = 1e-3
        H = np.array([[(om(h*(i+j))-om(h*(i-j))-om(h*(j-i))+om(-h*(i+j)))/(4*h*h) for j in np.eye(3)] for i in np.eye(3)])
        print(f"   complex, mixing {th}: total T^00 = {e[0].real:.1f}, change {abs(e[0]-e[1]):.0e}; response along the principal directions {np.round(np.linalg.eigvalsh(H), 4)}; 1/tan = {1/np.tan(th):.4f}")
    # one wave: weight of the plain source and of the joined source (one mirror half against the other)
    L = 6; x = np.indices((L,)*3); bad = []
    for th in (.3, .9, 1.4):
        step, K = build(A, 1j, .5, np.cos(th)+0j, 1j*np.sin(th))
        om = lambda k: np.arccos(-sum(v*np.exp(1j*np.dot(y[1:], k)) for y, v in K.items() if y[0] == 0).real/2)
        for n in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 2, 1)):
            k = 2*np.pi*np.array(n)/L; w = np.exp(1j*np.tensordot(k, x, 1)); U = np.zeros((4, 4), complex)
            for c in range(4):
                g = step([w if j == c else 0*w for j in range(4)], L)
                for j in range(4): U[j, c] = g[j][0, 0, 0]
            ev, vec = np.linalg.eig(U); vg = np.array([1.]+[(om(k+1e-5*e)-om(k-1e-5*e))/2e-5 for e in np.eye(3)])
            for c in range(4):
                f = -np.angle(ev[c]); u = vec[:, c]/np.linalg.norm(vec[:, c])/L**1.5; vel = vg*np.array([1]+[np.sign(f)]*3)
                for mx, weight in ((False, 4*np.sin(f)**2), (True, -4*np.sin(th)*np.sin(f))):
                    T = run(A, 1j, .5, np.cos(th)+0j, 1j*np.sin(th), L, rng, mx, [u[j]*w for j in range(4)])[0][0]
                    bad.append(max(abs(T[a, b].sum()-weight*vel[a]*vel[b]) for a in range(4) for b in range(4)))
    print(f"5. single waves, 3 couplings, 4 momenta, 4 modes: plain source weighs 4 sin^2(w), joined source weighs 4 sin(theta) sin(w) in size; largest error {max(bad):.0e}")
    assert max(bad) < 1e-6


def cayley():
    """ChatGPT's CB-684 field on C3^3, modulo 9. Eliminating p gives (1+L)(x' + x_) = 2(1-L)x, again one scalar equation."""
    A = Native(); rng = np.random.default_rng(5); nb = [tuple(s*(j == a) for j in range(3)) for a in range(3) for s in (1, -1)]
    lap = lambda x: (6*x - sum(np.roll(x, s, a) for a in range(3) for s in (1, -1))) % M
    K = {(t, 0, 0, 0): np.array((7, 0)) for t in (1, -1)}; K[0, 0, 0, 0] = np.array((10 % M, 0))
    for e in nb:
        K[(0,)+e] = np.array((-2 % M, 0))
        for t in (1, -1): K[(t,)+e] = np.array((-1 % M, 0))
    V = vector(A, K); live = 0
    for _ in range(20):
        x, p = rng.integers(0, M, (2, 3, 3, 3)); xs = [x]
        for _ in range(7):
            t = (x - lap(x) + 2*p) % M; X = t.copy()
            for j in range(1, 6): t = -lap(t) % M; X = (X + t) % M
            p = (X - x - p) % M; x = X; xs.append(x)
        f = np.stack([np.stack(xs), 0*np.stack(xs)], -1)
        assert A.null(sum(A.mul(np.roll(f[3+e[0]], tuple(-j for j in e[1:]), (0, 1, 2)), v) for e, v in K.items()))
        T0, T1 = (tensor(A, V, f, f, t, 3) for t in (3, 4)); live += any(np.any(v) for v in T0.values())
        for b in range(4):
            d = T1[0, b] - T0[0, b]
            for i in range(3): d = d + np.roll(T0[i+1, b], -1, i) - T0[i+1, b]
            assert A.null(d)
    print(f"6. CB-684 field on C3^3 modulo 9: 20 random states, symmetric tensor exactly conserved, {live} nonzero")


if __name__ == "__main__":
    native(); real(); particle(); isotropy(); even(); cayley()
