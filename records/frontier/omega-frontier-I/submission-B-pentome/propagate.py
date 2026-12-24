"""propagate.py -- the lift-tree instrument: exact orbit census of Sigma at any depth K >= 5 from the classified
census at depth 5 (computed exhaustively) and the proven lifting rules; the 12-family enters through its closed form.

Rules (Sections 2-4 of the write-up):
  G  (monodromy = I mod 3, fibre translation t != 0):      (L, n) -> (3L, 3n)                       [Lemma G, k >= 2]
  D  (monodromy with eigenvalues {1, -1}, t1 != 0):          L -> one D of length 3L + one G of length 6L  [Lemma D, k >= 2]
  H1 (the fixed points):                                     1 -> 1 + one G of length 8            [Lemma H, k >= 2]
  H2 (the 2-cycle):                                          2 -> 2 + one 4-cycle + one 12-cycle   [Lemma H]
  U4 (the 4-cycle):                                          4 -> three 12-cycles                  [lifting, Section 4]
  T12 (the twelve-family):  c12(k) = (3^(E_k) - 3)/6, E_k = 2k - max(2, ceil((2k-1)/3)); of these i_k = (3^(2k - max(2, m_(k+1))) - 3)/6 are
       I-type (their 9 lifts all stay in the family) and g_k = c12(k) - i_k are G-type (each gives three 36-cycles)  [Theorem T]
"""
import sys, math
from collections import Counter
sys.path.insert(0, '.')
import lift_analysis as LA

def m(k): return -(-(2 * k - 1) // 3)
def E(k): return 2 * k - max(2, m(k))
def c12(k): return (3 ** E(k) - 3) // 6
def i12(k): return (3 ** (2 * k - max(2, m(k + 1))) - 3) // 6
def g12(k): return c12(k) - i12(k)

def classify(J, t):
    I = (1, 0, 0, 1)
    if J == I: return 'G' if t != (0, 0) else 'I'
    a, b, c, d = J
    tr, det = (a + d) % 3, (a * d - b * c) % 3
    if tr == 0 and det == 2: return 'D'           # eigenvalues 1 and -1
    return 'H?'

def base(k0=5):
    rows = LA.analyse(k0, 1)
    state = Counter()
    for L, J, t, pred, kids in rows:
        if L == 12: continue                       # the twelve-family is carried by its closed form
        ty = classify(J, t)
        if L == 1: ty = 'H1'
        elif L == 2: ty = 'H2'
        elif L == 4: ty = 'U4'
        state[(ty, L)] += 1
    return state

def step(state, k):
    """state at depth k (without the twelve-family) -> state at depth k + 1"""
    new = Counter()
    for (ty, L), n in state.items():
        if ty == 'G': new[('G', 3 * L)] += 3 * n
        elif ty == 'D': new[('D', 3 * L)] += n; new[('G', 6 * L)] += n
        elif ty == 'H1': new[('H1', 1)] += n; new[('G', 8)] += n
        elif ty == 'H2': new[('H2', 2)] += n; new[('U4', 4)] += n        # its new 12-cycle is inside c12(k + 1)
        elif ty == 'U4': pass                                             # its three 12-cycles are inside c12(k + 1)
        else: raise ValueError('unclassified type %s at L=%d' % (ty, L))
    new[('G', 36)] += 3 * g12(k)                                          # children of the G-type 12-cycles
    return new

def census(K, k0=5):
    st = base(k0)
    for k in range(k0, K): st = step(st, k)
    out = Counter()
    for (ty, L), n in st.items(): out[L] += n
    out[12] += c12(K)
    return dict(sorted(out.items()))

if __name__ == '__main__':
    for K in map(int, sys.argv[1:]):
        c = census(K)
        print('K=%d orbits=%d states=%d' % (K, sum(c.values()), sum(L * n for L, n in c.items())))
        print('   ' + ' '.join('%d:%d' % kv for kv in c.items()))
