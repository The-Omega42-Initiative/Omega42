"""Linguistic stability study of the canonical extraction (canonical_reference.py at main ee69628)."""
import sys, unicodedata
from collections import Counter
import os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [os.path.join(REPO, 'scripts'), HERE]
import canonical_reference as cr
from linguistic_examination import fold  # the one fold, shared with the instrument

def project_domains():
    out = [l.split('\t', 1)[-1].strip() for l in open(os.path.join(REPO, 'records/conformance/practice_set.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    out += [l.split('| ', 1)[1].strip() for l in open(os.path.join(REPO, 'records/congruence/domains.txt'), encoding='utf-8') if '| ' in l and '@' not in l and not l.startswith('#')]
    return out
OWN = [l.strip() for l in open(os.path.join(HERE, 'study_corpus.txt'), encoding='utf-8') if l.strip()]
Q = OWN + project_domains()
nav = lambda q: cr.navigate(q)
anc = lambda q: nav(q)['anchor']

anc_amended = lambda q: cr.navigate(fold(q))['anchor']
counts = lambda r: (r['n1'], r['n2'], r['n3'])

print(f"Corpus: {len(Q)} questions ({len(OWN)} written for this study, rest from the project's practice set and congruence register)")
dist = Counter(anc(q) for q in Q)
print("Anchor distribution:", dict(sorted(dist.items())))

# 1. ASCII invariance of the amendment
ascii_q = [q for q in Q if q.isascii()]
changed = [q for q in ascii_q if counts(nav(fold(q))) != counts(nav(q))]
print(f"\n1. Fold leaves every ASCII question unchanged: {len(ascii_q)-len(changed)}/{len(ascii_q)}", changed[:3])
nonascii = [q for q in Q if not q.isascii()]
print(f"   Non-ASCII questions in corpus: {len(nonascii)}; counts changed by fold: {sum(counts(nav(fold(q)))!=counts(nav(q)) for q in nonascii)}", nonascii)

# 2. curly apostrophes
apos = [q for q in Q if "'" in q]
curly = lambda q: q.replace("'", "’")
flips = [q for q in apos if anc(curly(q)) != anc(q)]
cdiff = [q for q in apos if counts(nav(curly(q))) != counts(nav(q))]
print(f"\n2. Questions with an apostrophe: {len(apos)}. Typed with the curly apostrophe (phones, word processors):")
print(f"   counts change {len(cdiff)}/{len(apos)}; ANCHOR changes {len(flips)}/{len(apos)} ({len(flips)/len(apos):.0%})")
print(f"   with the fold: anchor changes {sum(anc_amended(curly(q))!=anc(q) for q in apos)}/{len(apos)}")
for q in flips[:6]: print(f"     {q!r}: P{anc(q)} -> P{anc(curly(q))}")

# 3. diacritics
pairs = [("What is naïve realism?","What is naive realism?"),("Is a café a place of rest?","Is a cafe a place of rest?"),
 ("What is the role of déjà vu?","What is the role of deja vu?"),("What is a fiancé's duty?","What is a fiance's duty?"),
 ("Why write a résumé?","Why write a resume?"),("What is the Zeitgeist of Zürich?","What is the Zeitgeist of Zurich?"),
 ("Who was Gödel?","Who was Godel?"),("What is Schrödinger's cat?","What is Schrodinger's cat?"),
 ("What is cooperation?","What is coöperation?"),("What is the encyclopædia?","What is the encyclopaedia?"),
 ("What is Erdős's conjecture?","What is Erdos's conjecture?"),("What is Ångström's unit?","What is Angstrom's unit?")]
d_flip = [(a,b) for a,b in pairs if anc(a)!=anc(b)]
d_cnt = [(a,b) for a,b in pairs if counts(nav(a))!=counts(nav(b))]
print(f"\n3. Accented vs unaccented spelling, {len(pairs)} pairs: counts differ {len(d_cnt)}/{len(pairs)}; ANCHOR differs {len(d_flip)}/{len(pairs)}")
print(f"   with the fold: anchor differs {sum(anc_amended(a)!=anc_amended(b) for a,b in pairs)}/{len(pairs)}")
for a,b in d_flip: print(f"     {a!r} P{anc(a)} vs {b!r} P{anc(b)}; extracted {' * '.join(nav(a)['content'])}")

# 4. fragility: does a one-unit change in a single count move the anchor?
def anchor_of(n1,n2,n3): return cr.determine_anchor(n1,n2,n3)[0]
frag = Counter()
for q in Q:
    r = nav(q); a = r['anchor']; n = [r['n1'], r['n2'], r['n3']]
    for i, name in enumerate(('n1 words','n2 letters','n3 syllables')):
        moved = False
        for d in (-1, 1):
            m = n[:]; m[i] += d
            if m[i] >= 0 and anchor_of(*m) != a: moved = True
        frag[name] += moved
print(f"\n4. Share of questions whose anchor moves if ONE count changes by one unit (either direction):")
for k in ('n1 words','n2 letters','n3 syllables'): print(f"   {k:13s} {frag[k]}/{len(Q)} ({frag[k]/len(Q):.0%})")
