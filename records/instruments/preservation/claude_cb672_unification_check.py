#!/usr/bin/env python3
"""CB-672 (Claude): what the native law fixes about interaction, and one coupled model tested in motion.
Part 1 is exact, standard library. Parts 2 to 4 use NumPy. Run: python3 claude_cb672_unification_check.py"""
import itertools as it
import numpy as np

# ---------- Part 1: couplings of two native systems, R = Z[phi]/9, the law is multiplication by phi ----------
R = list(it.product(range(9), repeat=2))
mul = lambda x, y: ((x[0]*y[0] + x[1]*y[1]) % 9, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % 9)
add = lambda x, y: ((x[0] + y[0]) % 9, (x[1] + y[1]) % 9)
N = lambda x: (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % 9


def part1():
    for x, y in it.product(R, repeat=2):                           # uncoupled: the receiver never sees the source
        assert mul((0, 1), y) == (y[1], (y[0] + y[1]) % 9)
    units = [x for x in R if N(x) % 3]
    sym = [(p, q) for p, q in it.product(R, repeat=2) if N(add(p, q)) % 3 and N(add(p, ((-q[0]) % 9, (-q[1]) % 9))) % 3]
    keep = []
    basis = [(1, 0), (0, 1)]
    probes = [(x, (0, 0)) for x in R] + [((0, 0), y) for y in R] + [(x, y) for x in basis + [(1, 1)] for y in basis + [(1, 1)]]
    for p, q in sym:
        if all((N(add(mul(p, x), mul(q, y))) + N(add(mul(q, x), mul(p, y))) - N(x) - N(y)) % 9 == 0 for x, y in probes):
            keep.append((p, q))
    for p, q in keep:                                              # full check on all 6561 joint states
        assert all((N(add(mul(p, x), mul(q, y))) + N(add(mul(q, x), mul(p, y))) - N(x) - N(y)) % 9 == 0 for x, y in it.product(R, repeat=2))
    act = [c for c in keep if c[1] != (0, 0)]
    gl2 = (81 - 1)*(81 - 9)*9**4
    responses = {q for p, q in act}
    print(f"1. units {len(units)}; reversible couplings that commute with the law {gl2}; exchange-symmetric {len(sym)}; "
          f"also keeping N(x)+N(y): {len(keep)}; of these, interacting {len(act)}, with {len(responses)} different receiver responses q")


# ---------- Parts 2 to 4: one Hamiltonian, matter psi, phase links A with field E, scalar f with momentum p ----------
def sh(u, a, n=1):
    return np.roll(u, -n, axis=a)                                  # value at x + n*axis


class Model:
    """H = sum|psi_x - U psi_y|^2 + e2/2 |E|^2 + 1/(2 e2)|dA|^2 + 1/2|p|^2 + 1/2|df|^2 + g sum f (rho - mean rho)"""
    def __init__(s, q, e2, g):
        s.q, s.e2, s.g = q, e2, g
        lam = 4*np.sin(np.pi*np.arange(q)/q)**2
        s.lam = lam[:, None, None] + lam[None, :, None] + lam[None, None, :]

    def green(s, r):
        k = np.fft.fftn(r); k[0, 0, 0] = 0
        l = s.lam.copy(); l[0, 0, 0] = 1
        return np.fft.ifftn(k/l).real

    def rho(s, z): return np.abs(z[0])**2
    def div(s, E): return sum(E[a] - np.roll(E[a], 1, axis=a) for a in range(3))
    def curl2(s, A):                                               # d* d A
        out = np.zeros_like(A)
        for a, b in it.permutations(range(3), 2):
            F = A[a] + sh(A[b], a) - sh(A[a], b) - A[b]
            out[a] += F - np.roll(F, 1, axis=b)
        return out

    def start(s, psi, A=None):
        r = np.abs(psi)**2; G = s.green(r - r.mean())
        E = np.array([G - sh(G, a) for a in range(3)])             # div E = rho - mean rho
        return [psi.astype(complex), np.zeros((3,)+psi.shape) if A is None else A.copy(), E, -s.g*G, np.zeros(psi.shape)]

    def energy(s, z):
        psi, A, E, f, p = z; r = s.rho(z)
        hop = sum((np.abs(psi - np.exp(1j*A[a])*sh(psi, a))**2).sum() for a in range(3))
        mag = sum(((A[a] + sh(A[b], a) - sh(A[a], b) - A[b])**2).sum() for a, b in ((0, 1), (0, 2), (1, 2)))
        return hop + s.e2/2*(E**2).sum() + mag/(2*s.e2) + (p**2).sum()/2 + sum(((f - sh(f, a))**2).sum() for a in range(3))/2 + s.g*(f*(r - r.mean())).sum()

    def edges(s, z, t, a, c):
        psi, A, E = z[0], z[1], z[2]
        m = np.zeros(psi.shape); i = [None]*3; i[a] = slice(None); m += (np.arange(s.q) % 3 == c)[tuple(i)]
        y = sh(psi, a); U = np.exp(1j*A[a]); h = (1 + np.exp(-2j*t))/2; k = (1 - np.exp(-2j*t))/2
        nx = np.where(m > 0, h*psi + k*U*y, psi); ny = h*y + k*U.conj()*psi
        E[a] += np.where(m > 0, np.abs(nx)**2 - np.abs(psi)**2, 0)
        mr = np.roll(m, 1, axis=a)
        z[0] = np.where(mr > 0, np.roll(ny, 1, axis=a), nx)

    def step(s, z, t):
        h = t/2
        def kick(t):
            r = s.rho(z)
            z[2] -= t/s.e2*s.curl2(z[1])
            z[4] -= t*(sum(2*z[3] - sh(z[3], a) - np.roll(z[3], 1, axis=a) for a in range(3)) + s.g*(r - r.mean()))
            z[0] = z[0]*np.exp(-1j*t*s.g*z[3])
        def drift(t):
            z[1] += t*s.e2*z[2]; z[3] += t*z[4]
        kick(h); drift(h)
        seq = [(a, c) for a in range(3) for c in range(3)]
        for a, c in seq: s.edges(z, h, a, c)
        for a, c in reversed(seq): s.edges(z, h, a, c)
        drift(h); kick(h)


def part2():
    q, rng = 6, np.random.default_rng(672)
    psi = rng.normal(size=(q,)*3) + 1j*rng.normal(size=(q,)*3); psi /= np.sqrt((np.abs(psi)**2).mean())*2
    A = rng.normal(size=(3, q, q, q))*.6                           # curved, not gauge-trivial
    M = Model(q, 1.5, .8)
    drift = []
    for dt in (.02, .01, .005):
        z = M.start(psi, A); e0 = M.energy(z); n0 = M.rho(z).sum(); worst = 0
        for _ in range(round(2/dt)):
            M.step(z, dt); worst = max(worst, abs(M.energy(z) - e0))
        gauss = np.abs(M.div(z[2]) - M.rho(z) + M.rho(z).mean()).max()
        drift.append(worst/abs(e0)); last = (gauss, abs(M.rho(z).sum() - n0))
    back = [x.copy() for x in z]
    for _ in range(round(2/dt)): M.step(back, -dt)
    rev = np.abs(back[0] - psi).max()
    chi = rng.normal(size=(q,)*3)
    z2 = M.start(psi, A); z2[0] = z2[0]*np.exp(1j*chi); z2[1] = z2[1] + np.array([chi - sh(chi, a) for a in range(3)])
    for _ in range(round(2/dt)): M.step(z2, dt)
    cov = max(np.abs(z2[0]*np.exp(-1j*chi) - z[0]).max(), np.abs(z2[2] - z[2]).max(), np.abs(z2[3] - z[3]).max())
    print(f"2. curved start, time 2: Gauss error {last[0]:.1e}, norm error {last[1]:.1e}, reversed-run error {rev:.1e}, gauge-covariance error {cov:.1e}")
    print(f"   relative energy error at steps .02, .01, .005: {drift[0]:.2e}, {drift[1]:.2e}, {drift[2]:.2e}; ratios {drift[0]/drift[1]:.2f}, {drift[1]/drift[2]:.2f} (second order: 4)")


def part3():
    q = 81; M = Model(q, 1, 0); d = np.zeros((q,)*3); d[0, 0, 0] = 1
    G = M.green(d - d.mean())[:, 0, 0]
    assert all(G[r] > G[r+1] for r in range(q//2))
    print("3. Green function along an axis, side 81, strictly decreasing to the antipode; 4*pi*r*(G(r)-G(2r))*2 at r = 2, 4, 8:",
          [round(float(8*np.pi*r*(G[r] - G[2*r])), 3) for r in (2, 4, 8)], "(inverse distance: 1)")
    for e2, g in ((1., 0.), (0., 1.), (1., 1.), (1., 1.5)):
        near, far = ((e2 - g*g)*G[r] for r in (3, 6))
        print(f"   e^2 = {e2}, g^2 = {g*g}: interaction energy at 3 minus at 6 = {near - far:+.5f} ->", "repel" if near - far > 1e-12 else "attract" if near - far < -1e-12 else "no force")


def part4():
    q = 24; x = np.arange(q) - q//2 + .5; X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    w = 2.2; lump = lambda c: np.exp(-((X - c)**2 + Y**2 + Z**2)/(2*w*w))
    psi = lump(-4.) + lump(4.); psi /= np.sqrt((psi**2).sum()/2)
    out = {}
    for name, e2, g in (("free", 1e-12, 0.), ("vector only", 24., 0.), ("scalar only", 1e-12, 24**.5), ("equal couplings", 24., 24**.5)):
        M = Model(q, e2, g); z = M.start(psi)
        sep = lambda: (np.abs(X)*M.rho(z)).sum()/M.rho(z).sum()*2
        s0 = sep()
        for _ in range(150): M.step(z, .02)
        gauss = np.abs(M.div(z[2]) - M.rho(z) + M.rho(z).mean()).max()
        out[name] = sep() - s0
        print(f"4. {name:16s} change of separation after time 3: {sep() - s0:+.4f}  relative to free: {out[name] - out['free']:+.4f}  (Gauss error {gauss:.0e})")
    assert out["vector only"] > out["free"] > out["scalar only"]


if __name__ == "__main__":
    part1(); part2(); part3(); part4()
