"""CB-902 Part B: the lens applied to the PenTOME Navigator (scripts/canonical_reference.py, frozen; read-only here).
Corpus: the distinct H1 titles of every Markdown record under records/ (real project text).
B1 geometry of the coordinate: anchor = majority of cpp(n1), cpp(n2), cpp(n3), cpp(n) = digital_root(5n). So the anchor is
   the reversed vortex circuit applied to counts mod 9, it can take only the values 1..9 of the 24 positions, and the full
   navigation output (arms, CCD, PAB, Moebius) is a function of the anchor. Checked on the corpus.
B2 invariance: rates at which the anchor and (n1, n2, n3) are unchanged under: upper case; doubled whitespace; NFD
   normalization; added trailing punctuation; an inserted stopword; reversed word order; one content word deleted; one
   letter changed.
B3 resolution: entropy of the anchor (maximum log3 9 = 2 trits) and of (n1, n2, n3); collision counts.
B4 sensitivity: how often deleting one content word changes the anchor, against 8/9 for a random relabeling.
B5 cost: time per navigate() on the corpus; profile; an equivalent fast path for the coordinate only (counts and anchor), and
   memoization; outputs compared field by field on every title.
"""
import sys, glob, re, time, math, random, unicodedata, cProfile, pstats, io, functools
from collections import Counter
sys.path.insert(0, '../../../scripts')
import canonical_reference as C
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
titles = set()
for f in glob.glob('../../../records/**/*.md', recursive=True):
    try:
        for line in open(f, encoding='utf-8'):
            if line.startswith('# '): titles.add(line[2:].strip()); break
    except Exception: pass
titles = sorted(t for t in titles if t)
nav = {t: C.navigate(t) for t in titles}
anch = Counter(v['anchor'] for v in nav.values())
ok = set(anch) <= set(range(1, 10))
ok &= all(v['anchor'] == C.determine_anchor(v['n1'] % 9 + 9, v['n2'] % 9 + 9, v['n3'] % 9 + 9)[0] for v in nav.values())
ok &= all(C.cpp(n) == [9, 5, 1, 6, 2, 7, 3, 8, 4][n % 9] for n in range(0, 200))
same_fn = {}
for v in nav.values():
    key = v['anchor']; val = (v['yang_i'], v['yin_i'], v['fourd_i'], v['antipode_i'], v['ccd'], v['pab'], v['mobius'])
    same_fn.setdefault(key, set()).add(val)
ok &= all(len(s) == 1 for s in same_fn.values())
check('B1 %d titles: anchors used %s (only 1..9 reachable); coordinate depends on counts mod 9 only; arms, CCD, PAB, Moebius are functions of the anchor' % (len(titles), dict(sorted(anch.items()))), ok)
SW = 'the'
def tr_upper(t): return t.upper()
def tr_ws(t): return re.sub(' ', '  ', t)
def tr_nfd(t): return unicodedata.normalize('NFD', t)
def tr_punct(t): return t + '.'
def tr_stop(t):
    w = t.split(' '); return ' '.join(w[:1] + [SW] + w[1:])
def tr_rev(t): return ' '.join(reversed(t.split(' ')))
rr = random.Random(902)
def tr_delword(t):
    c = C.navigate(t)['content']
    if len(c) < 2: return None
    w = rr.choice(c); return re.sub(r'\b%s\b' % re.escape(w), '', t, count=1, flags=re.I)
def tr_letter(t):
    pos = [i for i, ch in enumerate(t) if ch.isalpha() and ch.lower() in 'aeiou']
    if not pos: return None
    i = rr.choice(pos); return t[:i] + ('x' if t[i].lower() != 'x' else 'y') + t[i + 1:]
trans = [('upper case', tr_upper), ('doubled spaces', tr_ws), ('NFD', tr_nfd), ('trailing period', tr_punct), ('inserted stopword', tr_stop),
         ('reversed word order', tr_rev), ('one content word deleted', tr_delword), ('one vowel replaced', tr_letter)]
rates = {}
for name, f in trans:
    a_same = c_same = tot = 0
    for t in titles:
        u = f(t)
        if u is None: continue
        v, w = nav[t], C.navigate(u); tot += 1
        a_same += v['anchor'] == w['anchor']; c_same += (v['n1'], v['n2'], v['n3']) == (w['n1'], w['n2'], w['n3'])
    rates[name] = (tot, a_same / tot, c_same / tot)
    print('   %-26s n = %4d  anchor unchanged %6.2f %%  counts unchanged %6.2f %%' % (name, tot, 100 * a_same / tot, 100 * c_same / tot))
ok = all(rates[k][2] == 1.0 for k in ('doubled spaces', 'NFD', 'inserted stopword', 'reversed word order'))
# attribute every non-invariant case under upper case and trailing period
up_bad = [t for t in titles if (nav[t]['n1'], nav[t]['n2'], nav[t]['n3']) != tuple(C.navigate(t.upper())[k] for k in ('n1', 'n2', 'n3'))]
pe_bad = [t for t in titles if (nav[t]['n1'], nav[t]['n2'], nav[t]['n3']) != tuple(C.navigate(t + '.')[k] for k in ('n1', 'n2', 'n3'))]
up_explained = all(re.search(r"['\u2019]s\b", t, re.I) for t in up_bad)
pe_explained = all(re.search(r'\d$', t) for t in pe_bad) and all(not re.search(r'\d$', t) or t in pe_bad or C.navigate(t)['n1'] == C.navigate(t + '.')['n1'] for t in titles)
ok &= up_explained and pe_explained
demo = [(x, C.navigate(x)['content']) for x in ('in 2026', 'in 2026.', "Claude's pilot", "CLAUDE'S PILOT")]
check('B2 invariant under spacing, NFD, stopwords and word order; two defects: %d titles change under upper case (all contain a possessive), %d under a trailing period (all end in a digit)' % (len(up_bad), len(pe_bad)), ok, str(demo))
def H(counter):
    n = sum(counter.values()); return -sum(c / n * math.log(c / n, 3) for c in counter.values())
trip = Counter((v['n1'], v['n2'], v['n3']) for v in nav.values())
Ha, Ht = H(anch), H(trip)
coll = sum(c for c in trip.values() if c > 1)
expected = {k: len(titles) / 9 for k in range(1, 10)}
chi2 = sum((anch.get(k, 0) - e) ** 2 / e for k, e in expected.items())
check('B3 resolution: anchor entropy %.3f of 2 trits; count-triple entropy %.2f trits over %d distinct triples; %d titles share a triple; anchor chi-square %.1f on 8 d.f.' % (Ha, Ht, len(trip), coll, chi2), True)
ch = rates['one content word deleted'][1]
check('B4 sensitivity: deleting one content word keeps the anchor in %.1f %% of titles (random relabeling: 11.1 %%)' % (100 * ch), True)
t0 = time.perf_counter()
for t in titles: C.navigate(t)
t_full = (time.perf_counter() - t0) / len(titles)
pr = cProfile.Profile(); pr.enable()
for t in titles[:400]: C.navigate(t)
pr.disable(); s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats('cumulative').print_stats(12)
top = [l for l in s.getvalue().splitlines() if 'canonical_reference.py' in l][:8]
print('   profile (cumulative, first 400 titles):'); [print('     ' + re.sub(r'\s+', ' ', l.strip())[:150]) for l in top]
def coord_fast(t):
    content = C.extract_content_words(C.spnp(t)); n1, n2, n3 = C.compute_encodings(content)
    a = C.determine_anchor(n1, n2, n3)[0]; return a, n1, n2, n3
coord_cached = functools.lru_cache(maxsize=None)(coord_fast)
t0 = time.perf_counter()
for t in titles: coord_fast(t)
t_fast = (time.perf_counter() - t0) / len(titles)
for t in titles: coord_cached(t)
t0 = time.perf_counter()
for _ in range(5):
    for t in titles: coord_cached(t)
t_cache = (time.perf_counter() - t0) / (5 * len(titles))
ok = all(coord_fast(t) == (nav[t]['anchor'], nav[t]['n1'], nav[t]['n2'], nav[t]['n3']) for t in titles)
check('B5 cost: navigate %.3f ms per title; coordinate-only path %.3f ms (%.1fx, identical on all %d titles); memoized repeat %.4f ms' % (1000 * t_full, 1000 * t_fast, t_full / t_fast, len(titles), 1000 * t_cache), ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
