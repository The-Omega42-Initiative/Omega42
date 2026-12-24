"""table.py -- for every beta (unit) with e0 >= 2 at p = 3, 5, 7 (beta < p^3) and control cases with e0 = 1: the first
depth at which census(F_{beta,p^j}) and census(F_{beta,0}) differ, for j = 1, 2, 3 (depth <= Kmax), with e0 and v_p(a)."""
import sys
from search import census, e0
import twist
Kmax = {3: 7, 5: 5, 7: 4}
rows = []
for p in (3, 5, 7):
    cands = [b for b in range(1, p ** 3) if b % p and e0(p, b)[2] >= 2]
    ctrl = [b for b in range(1, 3 * p) if b % p and e0(p, b)[2] == 1][:3]
    for b in cands + ctrl:
        o, eps, e = e0(p, b)
        f, lam, mu = twist.normal_form(b); a = f[0].get((3, 2), twist.K(0)) / lam; va = twist.vK(a, p, b)
        firsts = []
        for j in (1, 2, 3):
            fd = next((k for k in range(j + 1, Kmax[p] + 1) if census(p, k, b, p ** j) != census(p, k, b, 0)), None)
            firsts.append(fd if fd else '-(<=%d)' % Kmax[p])
        rows.append((p, b, o, eps, e, va, firsts))
        print('p=%d beta=%-3d o=%-2d eps=%+d e0=%d v(a)=%-3s first differing depth j=1,2,3: %s' % (p, b, o, eps, e, va, firsts), flush=True)
