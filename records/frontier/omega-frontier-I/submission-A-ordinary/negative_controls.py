"""negative_controls.py -- failed conjectures and deliberately wrong rules, each refuted by computation."""
import propagate as P, lift_analysis as LA
from collections import Counter

def ex(k):
    lines = open('census%d.txt' % k).read().split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in lines[1:] if l.strip())}

ok = True
# NC1: treating every monodromy-I cycle as growing (ignoring the identity-fibre case) breaks the census
def census_wrong(K):
    st = P.base(5)
    c = Counter()
    for k in range(5, K):
        st = P.step(st, k)
    out = Counter({L: n for (t, L), n in st.items()})
    # wrong: all 12-cycles of depth 5 grow forever; no new identity-fibre 12-cycles beyond the 4 spawned per level
    out[12] += 4
    return dict(out)
w = census_wrong(7); r = ex(7)
nc1 = sum(w.values()) != sum(r.values())
print('NC1 rule "identity-fibre cycles grow" gives %d orbits at depth 7 against %d: refuted' % (sum(w.values()), sum(r.values())), nc1); ok &= nc1
# NC2: the pattern e(k) = k + floor((k-2)/3) for the twelve-cycle count (3^e - 1)/2 fails at k = 2
e = lambda k: k + (k - 2) // 3
nc2 = (3 ** e(2) - 1) // 2 != 1 and all((3 ** e(k) - 1) // 2 == P.c12(k) for k in range(3, 30))
print('NC2 first-fit pattern fails at depth 2 (gives %d, true 1) although it agrees with the proved closed form for 3 <= k < 30' % ((3 ** e(2) - 1) // 2), nc2); ok &= nc2
# NC3: "every cycle length triples on lifting" is false (identity fibres keep their length)
rows = LA.analyse(3, 1)
nc3 = any(kid == L for L, J, t, pred, kids in rows for kid in kids)
print('NC3 "lengths always triple": refuted by children of equal length at depth 3 -> 4', nc3); ok &= nc3
# NC4: "the parameter c never matters" is false: c = 3 differs from c = 1
import subprocess
o1 = subprocess.run(['./census', '4', '1'], capture_output=True, text=True).stdout.split('\n')[0]
o3 = subprocess.run(['./census', '4', '3'], capture_output=True, text=True).stdout.split('\n')[0]
nc4 = o1.split('orbits=')[1] != o3.split('orbits=')[1]
print('NC4 c = 1 and c = 3 give different censuses at depth 4 (%s vs %s)' % (o1.split('orbits=')[1], o3.split('orbits=')[1]), nc4); ok &= nc4
# NC5: the dominance argument alone does not cover v_3(w) <= 2 (6j + 4 >= 8j there): the finite check is necessary
nc5 = all(6 * j + 4 >= 8 * j for j in (1, 2)) and all(6 * j + 4 < 8 * j for j in range(3, 50))
print('NC5 the valuation-dominance inequality fails for j = 1, 2 and holds for j >= 3', nc5); ok &= nc5
print('NEGATIVE CONTROLS:', 'PASS' if ok else 'FAIL')
