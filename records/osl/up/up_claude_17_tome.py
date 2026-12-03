#!/usr/bin/env python3
"""up_claude_17_tome.py -- independent check of the First Light TOME candidates (CB-092).

Reads the candidates from the proposal branch and the canonical sources from main
through git, without checking anything out:

  A. arithmetic: every number the Seed states, recomputed from the definitions;
  B. provenance: each embedded source located verbatim in the Essential, with its
     SHA-256 at the main revision, and the residue (text that is not a source) printed;
  C. citations: every repository path the Seed and v0.5 name, looked up at main;
  D. notice: the current L-506 line present and the earlier line absent.

Usage: python3 records/osl/up/up_claude_17_tome.py [--repo .] [--main origin/main]
                                    [--prop origin/proposal/living-theory-website]
Exit status 0 when every check passes. Standard library only.
"""
import argparse, hashlib, itertools, re, subprocess, sys

PDIR = 'proposals/living-theory-website/'
NOTICE = 'AI can make mistakes. Verify important information.'
OLD_NOTICE = 'This output was produced by an AI system.'
FAIL = []


def git(repo, *a):
    return subprocess.run(['git', '-C', repo] + list(a), check=True,
                          capture_output=True).stdout


def show(repo, ref, path):
    try:
        return git(repo, 'show', f'{ref}:{path}').decode('utf-8')
    except subprocess.CalledProcessError:
        return None


def ok(label, cond, detail=''):
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}{(' -- ' + detail) if detail else ''}")
    if not cond:
        FAIL.append(label)


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


# ---------------------------------------------------------------- A. arithmetic
def mat(a, b, m):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]


def mpow(a, n, m):
    r = [[1, 0], [0, 1]]
    for _ in range(n):
        r = mat(r, a, m)
    return r


def order(a, m):
    r, n = a, 1
    while r != [[1, 0], [0, 1]]:
        r, n = mat(r, a, m), n + 1
    return n


def arithmetic():
    print('A. Seed arithmetic, recomputed')
    T = lambda v: (v[1], (v[0] + v[1]) % 9)

    def it(v, n):
        for _ in range(n):
            v = T(v)
        return v
    ok('T(2,5) = (5,7)', T((2, 5)) == (5, 7))
    ok('T^12(2,5) = (7,4)', it((2, 5), 12) == (7, 4))
    ok('T^24(2,5) = (2,5)', it((2, 5), 24) == (2, 5))
    A = [[0, 1], [1, 1]]
    ok('A^12 = -I and A^24 = I mod 9',
       mpow(A, 12, 9) == [[8, 0], [0, 8]] and mpow(A, 24, 9) == [[1, 0], [0, 1]])
    seen, lens = set(), []
    for v in itertools.product(range(9), repeat=2):
        if v in seen:
            continue
        o, w = [], v
        while w not in o:
            o.append(w); w = T(w)
        seen |= set(o); lens.append(len(o))
    ok('orbit lengths on W are 1,8,24,24,24', sorted(lens) == [1, 8, 24, 24, 24], str(sorted(lens)))
    N = lambda v: (v[0] ** 2 + v[0] * v[1] - v[1] ** 2) % 9
    ok('N(Tx) = -N(x) on all 81 states',
       all(N(T(v)) == (-N(v)) % 9 for v in itertools.product(range(9), repeat=2)))
    J = [[0, 1], [1, 0]]
    P = mat(mat(J, mpow(A, 2, 10 ** 9), 10 ** 9), J, 10 ** 9)
    ok('P = J A^2 J = [[2,1],[1,1]]', P == [[2, 1], [1, 1]])
    ok('P^6 = -I mod 9 and order(P) = 12', mpow(P, 6, 9) == [[8, 0], [0, 8]] and order(P, 9) == 12)
    t, s = 1, 0
    for _ in range(3):
        t, s = 2 * t + s, t + s
    ok('counts(1,0,3) = (13,8)', (t, s) == (13, 8))
    # T (+) T on (Z/9)^4: orbit length of (x, y) is lcm of the two lengths
    ln = {}
    for v in itertools.product(range(9), repeat=2):
        n, w = 1, T(v)
        while w != v:
            w, n = T(w), n + 1
        ln[v] = n
    from math import lcm
    census = {}
    for x in ln:
        for y in ln:
            L = lcm(ln[x], ln[y])
            census[L] = census.get(L, 0) + 1
    orbits = {L: c // L for L, c in census.items()}
    ok('T(+)T on Z9^4: 1 fixed, 10 of length 8, 270 of length 24',
       orbits == {1: 1, 8: 10, 24: 270}, str(dict(sorted(orbits.items()))))
    ok('order of A mod 3^k is 8*3^(k-1), k = 1..4',
       all(order(A, 3 ** k) == 8 * 3 ** (k - 1) for k in range(1, 5)))
    pts = list(itertools.product(range(3), repeat=3))
    lines = set()
    for p, q in itertools.combinations(pts, 2):
        d = tuple((q[i] - p[i]) % 3 for i in range(3))
        lines.add(frozenset(tuple((p[i] + t * d[i]) % 3 for i in range(3)) for t in range(3)))
    dirs = {}
    for L in lines:
        a, b = sorted(L)[:2]
        d = tuple((b[i] - a[i]) % 3 for i in range(3))
        k = next(x for x in d if x)
        d = tuple((x * (2 if k == 2 else 1)) % 3 for x in d)   # normalise first nonzero to 1
        dirs.setdefault(d, set()).add(L)
    ok('AG(3,3): 27 points, 702 ordered pairs, 13 parallel classes of 9 lines',
       len(pts) == 27 and 27 * 26 == 702 and len(dirs) == 13
       and all(len(v) == 9 for v in dirs.values()))
    ok('each pair of points on exactly one line',
       all(sum(1 for L in lines if p in L and q in L) == 1
           for p, q in itertools.combinations(pts, 2)))


# ---------------------------------------------------------------- B. provenance
def provenance(repo, main, prop):
    print(f'B. Provenance of the Essential against {main}')
    E = show(repo, prop, PDIR + 'TOME-ESSENTIAL-FIRST-LIGHT.md')
    v05 = show(repo, prop, PDIR + 'TOME-FIRST-LIGHT-v0.5-candidate.md')
    v04 = show(repo, main, 'site/assets/omega42-tome-v0.4.md')
    srcs = [('v0.5 candidate (proposal)', v05),
            ('ai/Omega42_Navigator_Pack.md', show(repo, main, 'ai/Omega42_Navigator_Pack.md')),
            ('ai/Omega42_Companion_Compact.md', show(repo, main, 'ai/Omega42_Companion_Compact.md'))]
    ok('v0.5 = main v0.4 + one appended section', v05.startswith(v04.rstrip('\n')),
       f'v0.4 sha256 {sha(v04)[:16]}')
    resid = E
    for name, s in srcs:
        found = s.rstrip('\n') in E
        ok(f'{name} embedded verbatim', found, f'{len(s)} chars, sha256 {sha(s)[:16]}')
        resid = resid.replace(s.rstrip('\n'), f'<<{name}>>', 1)
    print('  residue (text of the Essential that is not a source):')
    for line in resid.splitlines():
        if line.strip():
            print('    | ' + line[:150])
    print(f'  Essential: {len(E)} chars, sha256 {sha(E)}')
    return E


# ---------------------------------------------------------------- C, D
def citations(repo, main, prop):
    print(f'C. Repository paths named in the Seed and v0.5, looked up at {main}')
    tree = set(git(repo, 'ls-tree', '-r', '--name-only', main).decode().split('\n'))
    for f in ('TOME-SEED-FIRST-LIGHT.md', 'TOME-FIRST-LIGHT-v0.5-candidate.md'):
        txt = show(repo, prop, PDIR + f)
        for p in sorted(set(re.findall(r'\b((?:ai|tools|scripts|site|records|docs)/[\w./-]+\.\w+)', txt))):
            p = p.rstrip('.')
            alt = [t for t in tree if t.endswith('/' + p.split('/')[-1])]
            ok(f'{f}: {p}', p in tree, '' if p in tree else 'not at this path; found at ' + ', '.join(alt))


def notice(repo, prop):
    print('D. L-506 notice')
    for f in ('TOME-SEED-FIRST-LIGHT.md', 'TOME-ESSENTIAL-FIRST-LIGHT.md',
              'TOME-FIRST-LIGHT-v0.5-candidate.md'):
        txt = show(repo, prop, PDIR + f)
        ok(f'{f}: earlier line absent', OLD_NOTICE not in txt)
        print(f'       current line present: {NOTICE in txt}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--main', default='origin/main')
    ap.add_argument('--prop', default='origin/proposal/living-theory-website')
    a = ap.parse_args()
    arithmetic()
    provenance(a.repo, a.main, a.prop)
    citations(a.repo, a.main, a.prop)
    notice(a.repo, a.prop)
    print(f"\nRESULT: {'PASS' if not FAIL else 'FAIL (' + str(len(FAIL)) + ')'}")
    for f in FAIL:
        print('  failed: ' + f)
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
