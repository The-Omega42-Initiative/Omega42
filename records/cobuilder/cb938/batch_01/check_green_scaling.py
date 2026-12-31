"""Claude (CB-938 batch 01): independent check of CB-209 fixed-depth values from the model definition in
records/findings/PROVISIONAL-2026-12-08-green-scaling.md: unit-weight tori (4q,q) and (4q,q,13q), q=243, G = L^+ delta_0,
D(r) = G(r e_1) - G(2r e_1). 2D: full FFT. 3D: own derivation by transverse modes, cycle Green function
K_l(x) = cosh(alpha(n/2-x)) / (2 sinh(alpha) sinh(alpha n/2)), 2cosh(alpha)-2 = l, plus the l=0 pseudoinverse term."""
import numpy as np, math
q = 243; n = 4 * q
def fft_axis2(n1, n2):
    a1 = 4 * np.sin(np.pi * np.arange(n1) / n1) ** 2; a2 = 4 * np.sin(np.pi * np.arange(n2) / n2) ** 2
    L = a1[:, None] + a2[None, :]; L[0, 0] = 1; G = 1 / L; G[0, 0] = 0
    return np.fft.ifft2(G).real[:, 0]
def transverse(r, dims):
    ls = 0
    for m in dims: ls = np.add.outer(ls, 4 * np.sin(np.pi * np.arange(m) / m) ** 2) if not np.isscalar(ls) else 4 * np.sin(np.pi * np.arange(m) / m) ** 2
    l = np.asarray(ls).ravel(); M = l.size; l = l[1:]
    al = 2 * np.arcsinh(np.sqrt(l) / 2)
    K = lambda x: (np.exp(-al * x) + np.exp(-al * (n - x))) / (-np.expm1(-al * n) * 2 * np.sinh(al))  # same function, overflow-free
    d = np.sum(K(r) - K(2 * r))
    d0 = r * (n - 3 * r) / (2 * n)   # l = 0: G0(x) = (x-n/2)^2/(2n) + const, so G0(r)-G0(2r) = r(n-3r)/(2n)
    return (d + d0) / M
st = {4: (0.111199352, 0.01030108488, 1.035578003), 8: (0.1109237943, 0.005010598838, 1.007440672), 16: (0.1121123513, 0.002495273461, 1.003408995), 32: (0.117072994, 0.001259816789, 1.013204780)}
u2 = fft_axis2(n, q)
for r, (d2, d3, n3) in st.items():
    D2 = u2[r] - u2[2 * r]
    D2t = transverse(r, [q]); D3 = transverse(r, [q, 13 * q])
    print('r=%2d stated D2 %.10g D3 %.10g 8pi r D3 %.10g | recomputed D2(FFT) %.10g D2(modes) %.10g D3 %.10g 8pi r D3 %.10g %s' % (
        r, d2, d3, n3, D2, D2t, D3, 8 * math.pi * r * D3, 'OK' if abs(D2 - d2) < 1e-9 and abs(D2t - d2) < 1e-9 and abs(D3 - d3) < 1e-11 else 'DIFF'))
