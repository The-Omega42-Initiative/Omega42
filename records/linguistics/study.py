#!/usr/bin/env python3
"""records/linguistics/study.py -- the linguistic study of the amendment of 6 December 2026 (CB-137, CB-152, CB-153, CB-154; Originator, 6 December 2026).

Compares the Rev.449 reference script with the current one on (1) the questions written for the study
(study_corpus.txt), (2) the practice set and the congruence register, and (3) every QUESTION/DOMAIN VERBATIM
line stored in the repository outside archive/. Reports how typography, accents, contractions and modal verbs
move the anchor, and which stored questions the amendment re-addresses (each is re-derived before any comparison, M270).

    git show ee69628:scripts/canonical_reference.py > /tmp/rev449.py
    python3 records/linguistics/study.py /tmp/rev449.py > records/linguistics/study.txt
    python3 records/linguistics/study.py --selftest
Standard library only.
"""
import importlib.util, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


CUR = load(os.path.join(ROOT, 'scripts', 'canonical_reference.py'), 'cr_current')
sig = lambda m, q: (lambda r: (r['n1'], r['n2'], r['n3'], r['anchor']))(m.navigate(q))
ACCENT_PAIRS = [("What is naïve realism?", "What is naive realism?"), ("Is a café a place of rest?", "Is a cafe a place of rest?"),
                ("What is the role of déjà vu?", "What is the role of deja vu?"), ("What is a fiancé's duty?", "What is a fiance's duty?"),
                ("Why write a résumé?", "Why write a resume?"), ("What is the Zeitgeist of Zürich?", "What is the Zeitgeist of Zurich?"),
                ("Who was Gödel?", "Who was Godel?"), ("What is Schrödinger's cat?", "What is Schrodinger's cat?"),
                ("What is cooperation?", "What is coöperation?"), ("What is the encyclopædia?", "What is the encyclopaedia?"),
                ("What is Erdős's conjecture?", "What is Erdos's conjecture?"), ("What is Ångström's unit?", "What is Angstrom's unit?")]


def own():
    """the 120 questions written for the study, then the practice set and the congruence register (145 in all)"""
    q = [l.strip() for l in open(os.path.join(HERE, 'study_corpus.txt'), encoding='utf-8') if l.strip()]
    q += [l.split('\t', 1)[-1].strip() for l in open(os.path.join(ROOT, 'records/conformance/practice_set.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    q += [l.split('| ', 1)[1].strip() for l in open(os.path.join(ROOT, 'records/congruence/domains.txt'), encoding='utf-8') if '| ' in l and '@' not in l and not l.startswith('#')]
    return q


def stored():
    out = subprocess.run(['git', '-C', ROOT, 'grep', '-h', '-o', '-E', r'^(QUESTION VERBATIM|DOMAIN VERBATIM)( \(L-499\))?: .+', '--', ':!archive'],
                         capture_output=True, text=True).stdout.splitlines()
    return sorted({re.sub(r'^[^:]+: ', '', l) for l in out})


def report(old):
    Q = own()
    L = ['LINGUISTIC STUDY (amendment of 6 December 2026): the Rev.449 reference script against the amended one; %d study questions, %d stored' % (len(Q), len(stored()))]
    apos = [q for q in Q if "'" in q]
    curly = lambda q: q.replace("'", '’')
    for label, m in (('Rev.449', old), ('current', CUR)):
        a = sum(m.navigate(curly(q))['anchor'] != m.navigate(q)['anchor'] for q in apos)
        d = sum(m.navigate(x)['anchor'] != m.navigate(y)['anchor'] for x, y in ACCENT_PAIRS)
        L.append('%-8s curly apostrophe moves the anchor in %d of %d apostrophe questions; an accent in %d of %d pairs' % (label, a, len(apos), d, len(ACCENT_PAIRS)))
    S = stored()
    ch = [(q, sig(old, q), sig(CUR, q)) for q in S if sig(old, q) != sig(CUR, q)]
    L.append('stored questions in the repository: %d; counts change %d; anchor changes %d (re-derived before comparison, M270)'
             % (len(S), len(ch), sum(a[3] != b[3] for _, a, b in ch)))
    for q, a, b in ch:
        L.append('  P%d -> P%d  n %s -> %s | %s' % (a[3], b[3], a[:3], b[:3], q[:100]))
    return '\n'.join(L)


def selftest():
    checks = [
        ('accented and plain spellings share an anchor', all(CUR.navigate(x)['anchor'] == CUR.navigate(y)['anchor'] for x, y in ACCENT_PAIRS)),
        ('curly and straight apostrophes share an anchor', all(CUR.navigate(q.replace("'", '\u2019'))['anchor'] == CUR.navigate(q)['anchor'] for q in own() if "'" in q)),
        ('every modal is a stopword: should and must read alike', sig(CUR, 'Should I be free?') == sig(CUR, 'Must I be free?')),
        # negative control: a change of content words must still move the counts, or the checks above prove nothing
        ('negative control: a content change still moves the counts', sig(CUR, 'What is love?') != sig(CUR, 'What is the meaning of love?')),
    ]
    for label, c in checks:
        print('%-60s %s' % (label, 'PASS' if c else 'FAIL'))
    ok = all(c for _, c in checks)
    print('LINGUISTIC STUDY SELFTEST:', 'PASS' if ok else 'FAIL'); return ok


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    print(report(load(sys.argv[1], 'cr_rev449')))
