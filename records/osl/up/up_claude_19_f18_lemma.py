#!/usr/bin/env python3
"""up_claude_19_f18_lemma.py -- the structure lemma behind F-18 (CB-094).

Lemma checked: for N = 3^k and the MF-186 kernel U_N (the quantization of A^2 = [[1,1],[1,2]]),
U_N^t |j> has uniform magnitude 3^(-(k-v)/2) on exactly one coset {m = m0 mod 3^v} of size 3^(k-v),
v = min(k, v_3(F_2t)), and zero elsewhere; after removing the phase at m0, the phase is
exp(2 pi i Q(x) / 3^(k-v)) for x = (m - m0)/3^v with Q quadratic, Q(x) = q2 x^2 + q1 x, q2 a unit mod 3.

Given the lemma, F-18 follows: write x = 3^(k-c-v) h + l' (h the top c digits, l' the free lower
digits). The cross term 2 q2 3^(k-c-v) h l' / 3^(k-v) = 2 q2 h l' / 3^c is a bilinear character of
Z/3^c x Z/3^(k-c-v); the other terms are local. Its matrix has rank 3^min(c, k-c-v) with equal
singular values, so S = log2 3 * max(0, min(c, k-c-v)) bits.

Negative control: a kernel with the x^2 coefficient divisible by 3 (here the shift permutation, a
monomial matrix) must fail the "support 3^(k-v)" clause for v = 0.
Usage: python3 up_claude_19_f18_lemma.py
"""
import numpy as np


def kernel(N):
    j = np.arange(N)[:, None]; m = j.T
    return np.exp(2j * np.pi * ((j * j - j * m + pow(2, -1, N) * m * m) % N) / N) / np.sqrt(N)


def v3(n, cap):
    if n == 0:
        return cap
    c = 0
    while n % 3 == 0:
        n //= 3; c += 1
    return min(c, cap)


def check_state(psi, k, v):
    N = 3 ** k
    sup = np.nonzero(np.abs(psi) > 1e-9)[0]
    size = 3 ** (k - v)
    if len(sup) != size:
        return False
    if not np.allclose(np.abs(psi[sup]), size ** -0.5, atol=1e-9):
        return False
    m0 = sup[0]
    if v and any((m - m0) % 3 ** v for m in sup):
        return False
    if v == k:
        return True
    # phase as a function of x: second differences must be constant and give a unit q2 mod 3
    M = 3 ** (k - v)
    xs = [(m - m0) // 3 ** v % M for m in sup]
    ph = {x: np.angle(psi[m] / psi[m0]) / (2 * np.pi) * M for x, m in zip(xs, sup)}
    d2 = [(ph[(x + 2) % M] - 2 * ph[(x + 1) % M] + ph[x]) for x in range(M)]
    r = [round(d) for d in d2]
    if not all(abs(d - rr) < 1e-6 for d, rr in zip(d2, r)):
        return False
    q = {rr % M for rr in r}
    return len(q) == 1 and (q.pop() // 1) % 3 != 0          # 2*q2 constant, unit mod 3


def main():
    ok = total = 0
    for k in range(2, 6):
        N = 3 ** k
        U = kernel(N)
        F = [0, 1]
        for _ in range(2 * 4 * 3 ** (k - 1) + 4):
            F.append(F[-1] + F[-2])
        X = np.eye(N, dtype=complex)
        for t in range(1, 4 * 3 ** (k - 1) + 1):
            X = U @ X
            v = v3(F[2 * t], k)
            for j in range(N):
                total += 1
                ok += check_state(X[:, j], k, v)
    print(f'lemma (coset support of size 3^(k-v), flat magnitude, quadratic phase with unit coefficient): {ok} of {total}')
    Sh = np.roll(np.eye(9), 1, axis=0)
    ctrl = check_state(Sh[:, 0].astype(complex), 2, 0)
    print(f'negative control (shift permutation passes the v = 0 clause): {ctrl}')
    print(f"LEMMA: {'PASS' if ok == total and not ctrl else 'FAIL'}")


if __name__ == '__main__':
    main()
