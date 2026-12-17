#!/usr/bin/env python3
"""CB-687 (Claude): can the conserved source of CB-686 stay consistent once the field acts back on the matter?
At second order the relabelings must close. For relabelings that leave the flat form alone (shifts x -> c, turns and boosts) no correction
term can help, so [M_ab, P_c] must be a fixed combination of the P_d on solutions. Here P_c = V_c and M_ab = x_a V_b - x_b V_a.
On solutions [M_ab, P_c] has the symbol V_b K_ac - V_a K_bc, with V_a = z_a d/dz_a K and K_ab = z_a d/dz_a V_b."""
import importlib.util, itertools as it, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); spec = importlib.util.spec_from_file_location("src", os.environ.get("CB686", os.path.join(here, "claude_cb686_check.py")))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
A = S.Native()


def scalar(p, q, inv, dim, B=A):
    K = {(1,)+(0,)*dim: B.one, (-1,)+(0,)*dim: B.one}
    for e, v in S.trace(B, p, q, dim).items(): K[(0,)+e] = B.neg(B.mul(v, inv))
    return K


def four(half, i, p):
    """Scalar equation of the four-channel walk, as plain arithmetic on complex numbers or on pairs via the class B."""
    B = S.Complex(); s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; P = {(0, 0, 0): np.eye(2)+0j}
    for ax in (2, 1, 0):
        new = {}
        for d in (1, -1):
            for e, m in P.items():
                k = list(e); k[ax] += d; new[tuple(k)] = new.get(tuple(k), 0) + (np.eye(2)+d*s[ax])/2@m
        P = new
    K = {(1, 0, 0, 0): 1+0j, (-1, 0, 0, 0): 1+0j}
    for e, m in P.items():
        if abs(np.trace(m)) > 1e-14: K[(0,)+tuple(-j for j in e)] = -p*np.trace(m)
    return K


# ---------- 1. the finite ring: is the bracket a fixed combination of the P_d? ----------
def points(K, n, units):
    """All points of units^n on K = 0 (the time equation is solved by listing), with V_a and K_ab there. Arrays [point, 2]."""
    g = np.array(list(it.product(range(len(units)), repeat=n))); z = units[g]                       # [N, n, 2]
    inv = {tuple(u): v for u in units for v in units if tuple(A.mul(u, v)) == (1, 0)}; zi = np.array([inv[tuple(u)] for u in units])[g]
    tot = np.zeros((len(g), 2), int); V = np.zeros((n, len(g), 2), int); H = np.zeros((n, n, len(g), 2), int)
    for e, c in K.items():
        m = np.broadcast_to(np.asarray(c), (len(g), 2))
        for a in range(n):
            for _ in range(abs(e[a])): m = A.mul(m, z[:, a] if e[a] > 0 else zi[:, a])
        tot = tot + m
        for a in range(n):
            V[a] += e[a]*m
            for b in range(n): H[a, b] += e[a]*e[b]*m
    ok = ~np.any(tot % S.M, 1); return V[:, ok] % S.M, H[:, :, ok] % S.M


def closes_mod3(V, H):
    """Over the field Z[phi]/3 with nine elements: solve for constants; Gaussian elimination."""
    n = len(V); t = lambda x: x % 3
    mul = lambda x, y: t(A.mul(x, y)); inv = {(a, b): next((c, d) for c in range(3) for d in range(3) if tuple(mul((a, b), (c, d))) == (1, 0)) for a in range(3) for b in range(3) if (a, b) != (0, 0)}
    for a, b in it.combinations(range(n), 2):
        for c in range(n):
            rhs = t(A.mul(V[b], H[a, c]) - A.mul(V[a], H[b, c])); rows = np.unique(np.concatenate([t(V).transpose(1, 0, 2), rhs[:, None]], 1), axis=0).copy()
            r = 0
            for col in range(n+1):
                piv = [i for i in range(r, len(rows)) if rows[i, col].any()]
                if not piv: continue
                if col == n: return False
                rows[[r, piv[0]]] = rows[[piv[0], r]]; rows[r] = mul(rows[r], inv[tuple(rows[r, col])])
                for i in range(len(rows)):
                    if i != r and rows[i, col].any(): rows[i] = t(rows[i] - mul(rows[r], rows[i, col]))
                r += 1
    return True


def ring():
    phi = [np.array(A.one)]
    for _ in range(23): phi.append(A.mul(phi[-1], (0, 1)))
    S.M = 3; units = np.array([(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)])
    for dim in (1, 2, 3):
        res = {}
        for a, b in it.product(range(12), repeat=2):
            S.M = 9; u, v = phi[2*a], phi[2*b]; p, q = A.mul(A.add(u, v), (5, 0)), A.mul(A.add(u, A.neg(v)), (5, 0)); K = scalar(p, q, phi[(-dim*(a+b)) % 24], dim)
            S.M = 3; K = {e: np.asarray(c) % 3 for e, c in K.items() if np.any(np.asarray(c) % 3)}
            key = tuple(sorted((e, tuple(c)) for e, c in K.items()))
            if key not in res: V, H = points(K, dim+1, units); res[key] = [len(V[0]), closes_mod3(V, H), 0, 'moves' if np.any(V[1:]) else 'does not move']
            res[key][2] += 1
        print(f"1. {dim}D, modulo 3, 144 couplings give {len(res)} equations; (solution points, closes, couplings, matter): {sorted(map(tuple, res.values()))}")
    S.M = 9
    units = np.array([(a, b) for a in range(9) for b in range(9) if a % 3 or b % 3]); R = np.array(list(it.product(range(9), repeat=2))); out = {}
    for a, b in it.product(range(12), repeat=2):                   # depth 2, one dimension: try all 81^2 pairs of constants
        u, v = phi[2*a], phi[2*b]; p, q = A.mul(A.add(u, v), (5, 0)), A.mul(A.add(u, A.neg(v)), (5, 0)); V, H = points(scalar(p, q, phi[(-(a+b)) % 24], 1), 2, units); good = True
        for c in range(2):
            rhs = (A.mul(V[1], H[0, c]) - A.mul(V[0], H[1, c])) % 9; cand = [(x, y) for x in R for y in R]; left = np.array(cand)
            for i in range(len(rhs)):
                left = left[~np.any((A.mul(left[:, 0], V[0, i]) + A.mul(left[:, 1], V[1, i]) - rhs[i]) % 9, axis=1)]
                if not len(left): good = False; break
        out.setdefault((good, 'no mixing' if not np.any(q) else 'does not move' if not np.any(V[1:]) else 'moves'), []).append((a, b))
    print("   1D, modulo 9, all constants tried; (closes, matter): number of couplings", {k: len(v) for k, v in out.items()})


# ---------- 2. the same bracket computed with operators on the lattice, as a check of the symbol formula ----------
def operators():
    rng = np.random.default_rng(6); phi = [np.array(A.one)]
    for _ in range(23): phi.append(A.mul(phi[-1], (0, 1)))
    p, q = A.mul(A.add(phi[2], phi[4]), (5, 0)), A.mul(A.add(phi[2], A.neg(phi[4])), (5, 0)); inv = phi[-3 % 24]; K = scalar(p, q, inv, 1); L = 9; T = 27
    f = S.walk(A, p, q, inv, 1, L, T, rng)[0]; t0, x0 = np.indices((T, L))
    sh = lambda g, e: np.roll(g, tuple(-i for i in e), (0, 1)); op = lambda g, D: sum(A.mul(sh(g, e), v) for e, v in D.items()) % 9
    d = lambda D, a: {e: np.asarray(v)*e[a] % 9 for e, v in D.items()}; V = [d(K, 0), d(K, 1)]; X = [t0[..., None], x0[..., None]]
    M = lambda g: (X[0]*op(g, V[1]) - X[1]*op(g, V[0])) % 9; inner = slice(6, T-6)
    assert not np.any(op(f, K)[inner]) and not np.any(op(M(f), K)[inner])
    for c in (0, 1):
        lhs = (M(op(f, V[c])) - op(M(f), V[c])) % 9; rhs = (op(op(f, V[0]), d(V[c], 1)) - op(op(f, V[1]), d(V[c], 0))) % 9
        assert not np.any((lhs - rhs)[inner]) and np.any(lhs[inner])
    print("2. operators on a 27 x 9 lattice modulo 9: M maps solutions to solutions, and [M, P_c] equals the symbol formula exactly")


# ---------- 3. complex amplitudes: size of the failure ----------
def on_shell(K, n, k):
    ph = {e: c*np.exp(1j*(k@np.array(e[1:]))) for e, c in K.items() if e[0] == 0}; w = np.arccos(np.clip(-sum(ph.values()).real/2, -1, 1))
    V = np.zeros((n, len(k))); H = np.zeros((n, n, len(k)))
    for e, c in K.items():
        m = c*np.exp(1j*(w*e[0] + k@np.array(e[1:])))
        for a in range(n):
            V[a] += (1j*e[a]*m).real
            for b in range(n): H[a, b] += (-e[a]*e[b]*m).real
    return w, V, H


def misfit(V, H):
    n = len(V); num = den = 0; scale = np.sqrt(np.mean(V**2, axis=1)); X = (V/scale[:, None]).T
    for a, b in it.combinations(range(n), 2):
        for c in range(n):
            y = V[b]*H[a, c] - V[a]*H[b, c]; r = y - X@np.linalg.lstsq(X, y, rcond=None)[0]; num += np.sum(r**2); den += np.sum(y**2)
    return np.sqrt(num/den)


def size():
    rng = np.random.default_rng(7); B = S.Complex()
    for th in (.3, .9):
        for name, n, K in (("two-channel 1D", 2, scalar(np.cos(th)+0j, 1j*np.sin(th), 1+0j, 1, B)), ("four-channel 3D", 4, four(.5, 1j, np.cos(th)))):
            row = []
            for kap in (.025, .05, .1, .2, .4, np.pi):
                u = rng.uniform(-1, 1, (4000, n-1))*kap; w, V, H = on_shell(K, n, u); row.append(misfit(V, H))
            sl = np.log2(np.array(row[1:5])/np.array(row[:4]))
            print(f"3. {name}, mixing {th}: best-fit failure for wave numbers up to .025 .05 .1 .2 .4 pi:", " ".join(f"{r:.1e}" for r in row), "| powers", np.round(sl, 2))
    th = .9; k = rng.uniform(-np.pi, np.pi, (1000, 1)); w, V, H = on_shell(scalar(np.cos(th)+0j, 1j*np.sin(th), 1+0j, 1, B), 2, k)
    b0, b1 = V[1]*H[0, 0] - V[0]*H[1, 0], V[1]*H[0, 1] - V[0]*H[1, 1]
    assert np.allclose(b0, -2*np.cos(w)*V[1]) and np.allclose(b1, -2*np.cos(w)*V[0]); print("   1D exactly: [M, P_0] = -2 cos(w) P_1 and [M, P_1] = -2 cos(w) P_0; a boost needs a constant in place of cos(w) = cos(theta) cos(k)")


# ---------- 4. following the boost itself ----------
def flow():
    """Follow the walk's own boost along the shell. V_0 stays bounded because the shell is closed; under a true boost it grows like cosh."""
    th = .9; c = np.cos(th); k = .05; w = np.arccos(c*np.cos(k)); h = 1e-3; best = 0; rec = {}
    V = lambda w, k: np.array([-2*np.sin(w), 2*c*np.sin(k)]); y = np.array([w, k]); v0 = V(*y)
    f = lambda y: np.array([-V(*y)[1], V(*y)[0]])/(2*c)            # unit rate at small k
    for s in range(1, 8001):
        a = f(y); b = f(y+h/2*a); d = f(y+h/2*b); e = f(y+h*d); y = y+h/6*(a+2*b+2*d+e); best = max(best, abs(V(*y)[0]))
        if s in (500, 2000, 4000, 8000): rec[s*h] = (V(*y)[0]/v0[0], np.cosh(s*h)+np.sinh(s*h)*abs(v0[1]/v0[0]))
    assert abs(np.cos(y[0])-c*np.cos(y[1])) < 1e-8 and best <= 2
    print("4. boost parameter: energy ratio on the walk / for a true boost (approximate):", {k: f"{a:.3f} / {b:.1f}" for k, (a, b) in rec.items()}, "| bound on |P_0|:", 2)


if __name__ == "__main__":
    ring(); operators(); size(); flow()
