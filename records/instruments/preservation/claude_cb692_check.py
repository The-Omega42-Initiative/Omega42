#!/usr/bin/env python3
"""CB-692 (Claude): the determinant of the matter as the action of one tensor field (Sakharov's idea). Does it fix G?
Part 1: the native four-channel walk of CB-686. Parts 2-4: the most favorable case, a scalar on a lattice with four equal directions in
imaginary time, with an explicit nonlinear coupling to a metric g = 1 + h:
 S = 1/2 sum [ sqrt(g) g^ab d_a f d_b f + sqrt(g) m^2 f^2 + xi sqrt(g) R f^2 ],  Gamma = 1/2 log det K(g).
Wanted: Gamma = sum [ Lam sqrt(g) - B sqrt(g) R ] at long waves, B = 1/(16 pi G)."""
import itertools as it
import numpy as np


def walk_stress():
    """First order: the mean stress <T^ab> = -integral V^a V^b / K. It must be proportional to the long-wave metric diag(1, -cos th, ...)."""
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; P = {(0, 0, 0): np.eye(2)+0j}
    for ax in (2, 1, 0):
        new = {}
        for d in (1, -1):
            for e, m in P.items(): k = list(e); k[ax] += d; new[tuple(k)] = new.get(tuple(k), 0) + (np.eye(2)+d*s[ax])/2@m
        P = new
    half = {e: np.trace(m)/2 for e, m in P.items() if abs(np.trace(m)) > 1e-14}
    for th in (.3, .6, .9, 1.2):
        row = []
        for n, nt in ((32, 160), (48, 240)):
            x = 2*np.pi*(np.arange(n)+.5)/n - np.pi; k = np.stack(np.meshgrid(x, x, x, indexing="ij")); A = 0; dA = 0
            for e, c in half.items(): ph = c*np.exp(-1j*sum(a*b for a, b in zip(e, k))); A = A + ph; dA = dA + (-1j*e[0])*ph
            A, dA = A.real, dA.real; t = 2*np.pi*(np.arange(nt)+.5)/nt - np.pi; w = t + 1j*.8*np.sin(t); jac = 1 + 1j*.8*np.cos(t); T00 = T11 = 0   # path between the two poles
            for wi, j in zip(w, jac):
                K = 2*np.cos(wi) - 2*np.cos(th)*A; T00 += np.mean((2*np.sin(wi))**2/K)*j/nt; T11 += np.mean((2*np.cos(th)*dA)**2/K)*j/nt
            row.append((T00, T11))
        (a, b) = row[-1]; err = max(abs(row[0][0]-a), abs(row[0][1]-b)); f = b/a/(-np.cos(th))
        print(f"1. walk, mixing {th}: <T^00> = {a:.4f}, <T^11> = {b:.4f} (grid change {err:.0e}); ratio over the metric's ratio = {f.real:+.3f}{f.imag:+.3f}i (1 needed)")


def modes():
    z = lambda: np.zeros((4, 4)); m = {}
    e = z(); e[0, 1] = e[1, 0] = 1; m["shear xy"] = e
    m["shear xx-yy"] = np.diag([1., -1, 0, 0]); m["trace"] = np.diag([1., 1, 1, 0])
    e = z(); e[0, 3] = e[3, 0] = 1; m["label xz"] = e; m["label zz"] = np.diag([0., 0, 0, 1]); return m


def einstein(e, q):
    """e.G(q).e with G the linear Einstein tensor."""
    q2 = q@q; t = np.trace(e); v = e@q; Ric = (q2*e - np.outer(v, q) - np.outer(q, v) + np.outer(q, q)*t)/2; return np.sum(e*(Ric - np.eye(4)/2*np.trace(Ric)))


def gamma2(n, m2, q, es, xi, link):
    """Second order of Gamma per site for h = e cos(q.x). link = 'mid': metric sampled at the middle of a link; 'ends': h averaged over its two ends."""
    x = 2*np.pi*(np.arange(n)+.5)/n - np.pi; hx = x[n//2:] if not np.any(q[:3]) else x            # n even; every term is even in k_x, k_y, k_w then
    ks = np.meshgrid(hx, hx, hx, x, indexing="ij", sparse=True)
    a = [k - p/2 for k, p in zip(ks, q)]; b = [k + p/2 for k, p in zip(ks, q)]
    G = lambda k: 1/(sum(4*np.sin(u/2)**2 for u in k) + m2)
    G0 = G(ks); GG = G(a)*G(b); F = G0.mean(); L = np.array([(4*np.sin(u/2)**2*G0).mean() for u in ks]); C = np.array([[(np.sin(u)*np.sin(v)*G0).mean() if i == j else 0. for j, v in enumerate(ks)] for i, u in enumerate(ks)]); qh = 2*np.sin(q/2); wl = np.cos(q/2) if link == "ends" else np.ones(4); out = []   # off-diagonal means vanish by symmetry
    for e in es:
        t = np.trace(e); g1 = t/2*np.eye(4) - e; s2 = t*t/8 - np.sum(e*e)/4; g2 = s2*np.eye(4) - t/2*e + e@e; R1 = (qh@qh)*t - qh@e@qh
        v = t/2*m2 + xi*R1
        for i in range(4):
            if g1[i, i]: v = v + g1[i, i]*wl[i]*4*np.sin(a[i]/2)*np.sin(b[i]/2)
            for j in range(i):
                if g1[i, j]: v = v + g1[i, j]*(np.sin(a[i])*np.sin(b[j]) + np.sin(a[j])*np.sin(b[i]))
        loop = -(np.broadcast_to(v, GG.shape)**2*GG).mean()/8
        contact = .25*(sum(g2[i, i]*L[i]*wl[i]**2 for i in range(4)) + sum(2*g2[i, j]*C[i, j] for i in range(4) for j in range(i)) + s2*m2*F) - .125*F*xi*einstein(e, qh)
        out.append(loop+contact)
    return np.array(out)


def curvature_term(n, m2, d, es, xi, link):
    d = d/np.linalg.norm(d); s = .25*np.sqrt(m2); f = [gamma2(n, m2, h*d, es, xi, link) for h in (0, s, 2*s)]; a, b = (f[1]-f[0])/s**2, (f[2]-f[0])/(4*s**2); return f[0], (4*a-b)/3


def best_case():
    ms = modes(); es = list(ms.values()); z = np.array([0., 0, 0, 1]); n = 32; m2 = .25
    x = 2*np.pi*(np.arange(n)+.5)/n - np.pi; F = (1/(sum(4*np.sin(u/2)**2 for u in np.meshgrid(x, x, x, x, indexing="ij", sparse=True)) + m2)).mean(); lam = (1+m2*F)/4
    g0, _ = curvature_term(n, m2, z, es, 0, "mid"); want = np.array([lam*(np.trace(e)**2/8 - np.sum(e*e)/4)/2 for e in es])
    print(f"2. constant term, m^2 = {m2}: Lam from first order {lam:.4f}; second order measured/needed:", {k: f"{a:+.4f}/{b:+.4f}" for k, a, b in zip(ms, g0, want)})
    print("3. B from each kind of wave (all shear and trace values should agree, the two label values should be 0)")
    for link in ("mid", "ends"):
        for xi in (0, 1/6, 1/4):
            _, c = curvature_term(n, m2, z, es, xi, link); E = [einstein(e, z) for e in es]
            print(f"   {link:4s} xi {xi:.3f}:", {k: round(float(4*v/(w if abs(w) > 1e-12 else 1)), 4) for k, v, w in zip(ms, c, E)})
    # the same shear measured along a diagonal direction
    d = np.array([0, 0, 1., 1]); _, c = curvature_term(n, m2, d, [es[0], es[1]], 0, "mid"); print("   wave along a diagonal, mid, xi 0: B from shear xy, xx-yy:", np.round([4*v/einstein(e, d/np.sqrt(2)) for v, e in zip(c, es)], 4))
    _, c32 = curvature_term(32, m2, z, es, 0, "mid"); _, c24 = curvature_term(24, m2, z, es, 0, "mid"); print(f"   grid 24 against 32: largest change {np.abs(c32-c24).max():.0e}")


def check():
    """Known continuum value: the second derivative of B in m^2 tends to (1/6 - xi)/(32 pi^2 m^2) for light matter, whatever the lattice."""
    z = np.array([0., 0, 0, 1]); ms = modes(); es = [ms["shear xy"], ms["trace"], ms["label xz"], ms["label zz"]]; E = np.array([einstein(e, z) for e in es]); E[2:] = 1
    for link, xi in (("mid", 0), ("ends", 0), ("mid", 1/4)):
        for m2, n in ((.1, 52), (.05, 72), (.025, 96)):
            h = m2/4; B = [4*curvature_term(n, m, z, es, xi, link)[1]/E for m in (m2-h, m2, m2+h)]; dd = (B[0]-2*B[1]+B[2])/h**2
            f = lambda m: 1/(32*np.pi**2)*m*np.log(m); unit = (f(m2-h)-2*f(m2)+f(m2+h))/h**2
            print(f"4. check, {link}, xi {xi:.2f}, m^2 = {m2}: measured 1/6 - xi (exact {1/6-xi:+.4f}): shear {dd[0]/unit:+.4f}, trace {dd[1]/unit:+.4f}; label waves (exact 0) {dd[2]/unit:+.4f}, {dd[3]/unit:+.4f}", flush=True)


if __name__ == "__main__":
    walk_stress(); best_case(); check()
