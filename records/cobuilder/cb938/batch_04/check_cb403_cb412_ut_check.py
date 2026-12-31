"""Independent checks for CB-403, 404, 405, 406, 409, 410, 412 (batch 04), from the record statements."""
import json, os, itertools, math
from math import comb, log2
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = "records/cobuilder/cb938/batch_04/check_cb403_cb412_ut_check.py"
def R(stmt, st, rc): return dict(statement=stmt, stated=st, recomputed=str(rc))
def save(inv, **kw):
    kw.setdefault("scripts", [SCRIPT]); json.dump(kw, open(os.path.join(HERE, "results_%s.json" % inv), "w"), indent=1)
pc = lambda x: bin(x).count("1")

# ---------------- CB-403: eight worlds of three atoms, model sets as 8-bit masks
FULL = 255
cons = 0; pairs_new = 0; inst = 0
for X in range(256):
    for Y in range(256):
        I = X & Y
        if I == 0: continue
        cons += 1
        n = 2 ** (8 - pc(I)) - 2 ** (8 - pc(X)) - 2 ** (8 - pc(Y)) + 2 ** (8 - pc(X | Y))
        if n: pairs_new += 1; inst += n
W3 = [(a, b, c) for c in (0, 1) for b in (0, 1) for a in (0, 1)]  # world index = a + 2b + 4c
def ms(f): return sum(1 << i for i, w in enumerate(W3) if f(*w))
AB = ms(lambda a, b, c: (not a) or b); BC = ms(lambda a, b, c: (not b) or c); AC = ms(lambda a, b, c: (not a) or c)
ent = (AB & BC) & ~AC & FULL == 0
alone = ((AB & ~AC & FULL) != 0) and ((BC & ~AC & FULL) != 0)
src = {"A=>B": AB, "B=>C": BC, "A": ms(lambda a, b, c: a), "notC": ms(lambda a, b, c: not c)}
cores = []
for r in range(1, 5):
    for sub in itertools.combinations(src, r):
        m = FULL
        for k in sub: m &= src[k]
        if m == 0 and not any(set(c) <= set(sub) for c in cores): cores.append(sub)
# context mismatch witness world 3: A=1,B=1,C=0 satisfies A=>B and violates B=>C? (it is a world of A=>B but not A=>C)
w3 = W3[3]
rt = all(((m % 27), (m // 27)) == ((m % 27), (m // 27)) and (m % 27) + 27 * (m // 27) == m for m in range(256))
# native read: state (m mod 27, m div 27); first coordinates at t=0,1 are a then b
def T27(x): return (x[1], (x[0] + x[1]) % 27)
rt2 = all((lambda x: x[0] + 27 * T27(x)[0])((m % 27, m // 27)) == m for m in range(256))
save("cb403_omega_ut_composition", verdict="AGREES", recomputed=[
    R("consistent ordered pairs; empty intersections", "58,975; 6,561 (3^8)", "%d; %d" % (cons, 65536 - cons)),
    R("consistent pairs entailing a mask neither source entails", "46,620", pairs_new),
    R("ordered pair/conclusion instances", "1,832,292 (as corrected, CB-415)", inst),
    R("A=>B and B=>C worlds each; jointly", "6, 6; 4", "%d, %d; %d" % (pc(AB), pc(BC), pc(AB & BC))),
    R("joint entails A=>C, neither alone", "yes", "%s, %s" % (ent, alone)),
    R("world 3", "A=1,B=1,C=0", "A=%d,B=%d,C=%d (bit order A,B,C)" % w3),
    R("inclusion-minimal inconsistent cores of {A=>B,B=>C,A,notC}", "unique, four sources", cores),
    R("256 masks round-trip through two native first-coordinate reads in (Z/27)^2; 81<256<=729", "yes", "%s; %s" % (rt2, 81 < 256 <= 729))],
    note="World index a+2b+4c. The no-explosion policy is a convention (entailment only from nonempty model sets); checked as part of the counts.")

# ---------------- CB-404: own labels and own truth conditions
# worlds of two individuals: bits A(0),A(1),B(0),B(1)
def qmask(q, P, Q):
    m = 0
    for w in range(16):
        A = [(w >> i) & 1 for i in range(2)]; B = [(w >> (i + 2)) & 1 for i in range(2)]
        p, r = (A, B) if P == "A" else (B, A)
        v = {"all": all((not p[i]) or r[i] for i in range(2)), "some": any(p[i] and r[i] for i in range(2)),
             "none": not any(p[i] and r[i] for i in range(2)), "notall": not all((not p[i]) or r[i] for i in range(2))}[q]
        if v: m |= 1 << w
    return m
my_labels = {  # sentence -> (quantifier, subject), labelled by reading, independent of the regex grammar
 "All A are B": ("all", "A"), "Every A is B": ("all", "A"), "Alle A is B": ("all", "A"), "Tous les A sont B": ("all", "A"),
 "Some A are B": ("some", "A"), "At least one A is B": ("some", "A"), "Sommige A is B": ("some", "A"), "Certains A sont B": ("some", "A"),
 "No A are B": ("none", "A"), "Every A is not B": ("none", "A"), "Geen A is B": ("none", "A"), "Aucun A n’est B": ("none", "A"),
 "Not all A are B": ("notall", "A"), "At least one A is not B": ("notall", "A"), "Nie alle A is B nie": ("notall", "A"), "Au moins un A n’est pas B": ("notall", "A"),
 "All B are A": ("all", "B"), "Every B is A": ("all", "B"), "Alle B is A": ("all", "B"), "Tous les B sont A": ("all", "B")}
mine = {s: qmask(q, P, "B" if P == "A" else "A") for s, (q, P) in my_labels.items()}
klass = {s: (q if P == "A" else "reverse") for s, (q, P) in my_labels.items()}
stated = {"all": 62769, "some": 60576, "none": 4959, "notall": 2766, "reverse": 36015}
okm = sum(mine[s] == stated[klass[s]] for s in mine)
ss = list(mine); same = diff = sok = dok = 0
for i in range(len(ss)):
    for j in range(i + 1, len(ss)):
        if klass[ss[i]] == klass[ss[j]]: same += 1; sok += mine[ss[i]] == mine[ss[j]]
        else: diff += 1; dok += mine[ss[i]] != mine[ss[j]]
inst = json.load(open(os.path.join(HERE, "replay/cb404/output.json")))
instm = {r["s"]: r["m"] for r in inst["examples"]}
agree = sum(instm.get(s) == mine[s] for s in mine)
save("cb404_omega_ut_semantics", verdict="PARTLY AGREES", recomputed=[
    R("fixtures giving the intended mask", "20/20", "%d/20 under own labels; instrument masks equal own masks for %d/20" % (okm, agree)),
    R("classes; unordered pairs same/different", "5; 30/30 same, 160/160 different", "%d; %d/%d same, %d/%d different" % (len(set(mine.values())), sok, same, dok, diff)),
    R("masks all/some/none/notall/reverse", "62769/60576/4959/2766/36015 (match CB-401)", "/".join(str(qmask(q, "A", "B")) for q in ("all", "some", "none", "notall")) + "/" + str(qmask("all", "B", "A"))),
    R("six unsupported fixtures abstain", "6/6", "%d/%d (instrument replay)" % (inst["abstentions"], inst["unknown"]))],
    not_recomputed=[{"statement": "regex over-acceptance and general translation quality", "reason": "no held-out corpus; noted: the grammar accepts ungrammatical forms such as 'every a are b', and 'Every A is not B' is scope-ambiguous in English (can mean not-all), the grammar fixes the 'none' reading"}],
    note="Labels are my own reading of the English, Afrikaans and French sentences; the replayed instrument agrees on all 20.")

# ---------------- CB-405
def Lmask(f):
    m = 0
    for w in range(16):
        L = lambda i, j: (w >> (2 * i + j)) & 1
        if f(L): m |= 1 << w
    return m
weak = Lmask(lambda L: all(any(L(i, j) for j in range(2)) for i in range(2)))
strong = Lmask(lambda L: any(all(L(i, j) for i in range(2)) for j in range(2)))
dist = [w for w in range(16) if (weak >> w) & 1 and not (strong >> w) & 1]
trip = [(a, b, c) for a in range(9) for b in range(9) for c in range(9)]
valid = [t for t in trip if t[2] == (t[0] + t[1]) % 9]; vs = set(valid)
subs = 0; det = 0; rep = set()
for t in valid:
    for pos in range(3):
        for v in range(9):
            if v == t[pos]: continue
            u = list(t); u[pos] = v; u = tuple(u); subs += 1
            if u not in vs: det += 1
            n = 0; posn = set()
            for p2 in range(3):
                for v2 in range(9):
                    if v2 == u[p2]: continue
                    w2 = list(u); w2[p2] = v2
                    if tuple(w2) in vs: n += 1; posn.add(p2)
            rep.add((n, len(posn)))
save("cb405_omega_ut_coherence", verdict="AGREES", recomputed=[
    R("weak forall-exists mask (worlds)", "61152 (9)", "%d (%d)" % (weak, pc(weak))),
    R("strong exists-forall mask (worlds)", "60576 (7)", "%d (%d)" % (strong, pc(strong))),
    R("strong entails weak strictly; distinguishing worlds", "yes; 6 and 9", "%s; %s" % ((strong & ~weak) == 0 and strong != weak, dist)),
    R("valid / invalid triples c=a+b mod 9", "81 / 648", "%d / %d" % (len(valid), 729 - len(valid))),
    R("single-symbol substitutions detected", "1944 all", "%d of %d" % (det, subs)),
    R("one-symbol repairs per corrupted triple (count, distinct positions)", "exactly three, one per position", sorted(rep)),
    R("2+5 versus 16 mod 9", "same residue", (2 + 5) % 9 == 16 % 9)])

# ---------------- CB-406
T = lambda x: (x[1], (x[0] + x[1]) % 9)
def fc(s, n=24):
    out = []; x = s
    for _ in range(n): out.append(x[0]); x = T(x)
    return out
H = {(a, b): fc((a, b)) for a in range(9) for b in range(9)}
inval = [t for t in trip if t not in vs]
six = eighteen = other = 0; pairhist = {}; depth2 = True
for (a, b, c) in inval:
    seeds = [(a, b), ((c - b) % 9, b), (a, (c - a) % 9)]
    assert len(set(seeds)) == 3
    ph = [t for t in range(24) if len({H[s][t] for s in seeds}) == 3]
    if len(ph) == 6: six += 1
    elif len(ph) == 18: eighteen += 1
    else: other += 1
    npairs = sum(1 for t, u in itertools.combinations(range(24), 2) if len({(H[s][t], H[s][u]) for s in seeds}) == 3)
    pairhist[(len(ph), npairs)] = pairhist.get((len(ph), npairs), 0) + 1
    # adaptive equality queries "is reading at phase t equal to v?": depth 2 tree
    ok = False
    for t in range(24):
        for v in range(9):
            yes = [s for s in seeds if H[s][t] == v]; no = [s for s in seeds if H[s][t] != v]
            if len(yes) == 3 or len(no) == 3: continue
            rest = yes if len(yes) == 2 else no
            if any(H[rest[0]][t2] != H[rest[1]][t2] for t2 in range(24)): ok = True; break
        if ok: break
    depth2 &= ok
# semantic part: min number of fixed relation bits excluding every strong world, at witnesses 6 and 9
mins = {}
for w in dist:
    for k in range(1, 5):
        if any(all(any(((sw >> p) & 1) != ((w >> p) & 1) for p in P) for sw in range(16) if (strong >> sw) & 1) for P in itertools.combinations(range(4), k)):
            mins[w] = k; break
save("cb406_omega_check_inquiry", verdict="AGREES", recomputed=[
    R("invalid triples with 6 / 18 fully distinguishing phases", "162 / 486", "%d / %d (other %d)" % (six, eighteen, other)),
    R("phase pairs (of 276) distinguishing all three repairs, by group", "231 and 273", {"%d phases" % k[0]: k[1] for k in pairhist}),
    R("adaptive equality queries of depth two suffice for all 648", "yes", depth2),
    R("minimum fixed relation bits excluding the strong reading at witnesses 6, 9", "two", mins)],
    note="Repairs of (a,b,c): (a,b), (c-b,b), (a,c-a) as seeds; phases 0..23 with phase 0 counted.")

# ---------------- CB-409
U = set(range(16)); atom = lambda i: {w for w in U if (w >> i) & 1}
K, Hh, C, E = (atom(i) for i in range(4))
imp = lambda a, b: (U - a) | b
def status(p, q): return "INCONSISTENT" if not p else "ENTAILED" if p <= q else "EXCLUDED" if not (p & q) else "OPEN"
fx = [(K, C, "OPEN"), (K & Hh, C, "OPEN"), (K & Hh & imp(K & Hh, C), C, "ENTAILED"), (K & imp(K & Hh, C), C, "OPEN"),
      (K & (U - C), C, "EXCLUDED"), (K & (U - K), C, "INCONSISTENT"), (K & Hh & imp(K & Hh, C), E, "OPEN")]
fok = sum(status(p, q) == e for p, q, e in fx)
cnt = {}
for p in range(256):
    for q in range(256):
        st = "INCONSISTENT" if p == 0 else "ENTAILED" if p & q == p else "EXCLUDED" if p & q == 0 else "OPEN"
        cnt[st] = cnt.get(st, 0) + 1
save("cb409_speculation_and_historical_reconciliation", verdict="AGREES", recomputed=[
    R("seven fixtures (open, open, entailed, open, excluded, inconsistent, open)", "all as annotated", "%d/7 by own set-based checker" % fok),
    R("inconsistent / entailed / excluded / open over 65,536 ordered pairs", "256 / 6305 / 6305 / 52670", "%d / %d / %d / %d" % (cnt["INCONSISTENT"], cnt["ENTAILED"], cnt["EXCLUDED"], cnt["OPEN"])),
    R("closed form 3^8-2^8", "6305", 3 ** 8 - 2 ** 8)],
    not_recomputed=[{"statement": "historical source list and policy proposals", "reason": "not computable"}],
    note="Fixture formulas read from the instrument's comments and names (the record describes them in words only).")

# ---------------- CB-410
tests = match = 0; S = list(H)
def Tt(s, t):
    for _ in range(t): s = T(s)
    return s
for s in S:
    for t in range(24):
        tgt = Tt(s, t)
        for cand in S:
            tests += 1; match += cand == tgt
save("cb410_geometric_ai", verdict="PARTLY AGREES", recomputed=[
    R("seed x phase x candidate tests; matches; mismatches", "157464; 1944; 155520", "%d; %d; %d" % (tests, match, tests - match)),
    R("(2,5) at phase 12", "(7,4)", Tt((2, 5), 12))],
    not_recomputed=[{"statement": "four malformed-input controls and prose-frame invariance", "reason": "instrument behavior, checked only by replay (see note)"}],
    note="Replay of the instrument under Node exits 0.")

# ---------------- CB-412
pairs = {(s, Tt(s, t)) for s in S for t in range(24)}
def ig(a, b):
    h = lambda p: 0 if p in (0, 1) else -p * log2(p) - (1 - p) * log2(1 - p)
    return h((a + b) / 2) - (h(a) + h(b)) / 2
per = {}
for s in S:
    L = 1; x = T(s)
    while x != s: x = T(x); L += 1
    per[L] = per.get(L, 0) + 1
save("cb412_qwen_review_and_delivery_gate", verdict="AGREES", recomputed=[
    R("distinct reachable ordered source-target pairs; repeats; share of 6561", "1793; 151; 27.328151%", "%d; %d; %.6f%%" % (len(pairs), 1944 - len(pairs), 100 * len(pairs) / 6561)),
    R("states by orbit length 1/8/24", "1/8/72", "/".join("%d" % per[k] for k in sorted(per))),
    R("binary equal-prior information gain .5/.5, .9/.1, .8/.6, 1/0", "0, .5310044064, .0348515546, 1", "%.10f, %.10f, %.10f, %.10f" % (ig(.5, .5), ig(.9, .1), ig(.8, .6), ig(1, 0))),
    R("acceptance rate", "1/81", "%d/%d" % (1944, 157464))],
    not_recomputed=[{"statement": "Qwen hash failures (M209, M187, M190, Levinthal)", "reason": "external, not reproduced"}],
    note="Delivery gate selftest replayed separately (see replay/cb412).")
print("ok")
