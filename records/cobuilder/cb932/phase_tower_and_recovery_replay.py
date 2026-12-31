"""phase_tower_and_recovery_replay.py -- independent replay of ChatGPT's phase tower obstruction and complementary
character recovery (records/investigation_archive/2026-12-31_phase_tower_obstruction.md, _phase_recovery.md), CB-932.
The recovery is computed with ΩCOMPLETION v0.3's linear frames (PenTOME 0.5.4 and later), not new code: the fibre of
the observations y_i = j_i t mod L is the kernel of the 1-column matrix (j_i), so its size is gcd(L, j_1, ..., j_m).
Python 3, standard library."""
import sys
from math import gcd
sys.path.insert(0, __file__.rsplit('/', 4)[0] + '/runtime/pentome/instruments')
import omegacompletion_ext as X
# tower: odd j (antipode preserved), faithful gcd(j, L) = 1; compatibility j_{k+1} = 3 j_k mod L_{k+1}
rows = []
for k in range(1, 8):
    L = 8 * 3 ** (k - 1)
    odd = sum(1 for j in range(L) if j % 2)
    faithful = sum(1 for j in range(L) if j % 2 and gcd(j, L) == 1)
    # every compatible lift from level k is 3 j_k mod 3L: never coprime to 3L
    lifts_faithful = sum(1 for j in range(L) if j % 2 and gcd((3 * j) % (3 * L), 3 * L) == 1)
    rows.append((k, L, odd, faithful, lifts_faithful))
print("tower (k, L, odd, faithful, faithful compatible lifts):", rows)
# recovery: fibre sizes by the ΩCOMPLETION linear frame against direct enumeration
bad = cases = 0
for L in (8, 24, 72, 216):
    for j in range(L):
        enum = sum(1 for t in range(L) if (j * t) % L == 0)
        bad += X.linear_fibre_size([[j]], L) != enum or enum != gcd(L, j); cases += 1
for L in (8, 24, 72):
    for a in range(L):
        for b in range(0, L, 1 if L <= 24 else 5):
            enum = sum(1 for t in range(L) if (a * t) % L == 0 and (b * t) % L == 0)
            bad += X.linear_fibre_size([[a], [b]], L) != enum or enum != gcd(gcd(L, a), b); cases += 1
print("recovery: fibre sizes by linear frame, by enumeration and by gcd agree:", bad == 0, "| cases", cases)
# the worked example: L = 24, j = (3, 8), t = 5 -> y = (15, 16); t = 3 y1 - y2 mod 24
print("example L=24, j=(3,8), t=5: y =", (15 % 24, 40 % 24), "| Bezout recovery 3*y1 - y2 mod 24 =", (3 * 15 - 16) % 24)
