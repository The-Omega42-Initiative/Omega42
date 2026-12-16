"""CB-402 — Claude. Independent verification of CB-401 (ΩUT, ChatGPT, mailbox record 2026-12-12), written from the report;
and an exploration: the canonical Ω42 coordinate of each sentence against its truth-table meaning.
Run from repository root: python3 -I records/instrument_library/claude_verify_cb401.py scripts/canonical_reference.py
Writes the full values to results-cb-402-verify-cb401.json in the current directory; exit 1 on any failure."""
import itertools, json, subprocess, sys
R, out = {}, {}
worlds = list(itertools.product((0, 1), repeat=4))           # (A0, A1, B0, B1) in the instrument's bit order (bit j = slot j)
worlds = [tuple((i >> j) & 1 for j in range(4)) for i in range(16)]
P = {
 'All A are B.':      lambda w: all((not w[i]) or w[i + 2] for i in (0, 1)),
 'Some A are B.':     lambda w: any(w[i] and w[i + 2] for i in (0, 1)),
 'No A are B.':       lambda w: all(not (w[i] and w[i + 2]) for i in (0, 1)),
 'Not all A are B.':  lambda w: any(w[i] and not w[i + 2] for i in (0, 1)),
 'All B are A.':      lambda w: all((not w[i + 2]) or w[i] for i in (0, 1)),
 'All A are not B.':  lambda w: all((not w[i]) or (not w[i + 2]) for i in (0, 1)),
}
mask = {s: sum(1 << i for i, w in enumerate(worlds) if f(w)) for s, f in P.items()}
out['masks'] = mask; out['true_worlds'] = {s: bin(m).count('1') for s, m in mask.items()}
R['masks 62769, 60576, 4959, 2766, 36015, 4959'] = [mask[s] for s in P] == [62769, 60576, 4959, 2766, 36015, 4959]
R['true in 9, 7, 9, 7, 9, 9 of 16 worlds'] = [out['true_worlds'][s] for s in P] == [9, 7, 9, 7, 9, 9]
D = lambda x, y: bin(mask[x] ^ mask[y]).count('1') / 16
R['complements: all/not-all and some/none at distance 1'] = D('All A are B.', 'Not all A are B.') == 1 and D('Some A are B.', 'No A are B.') == 1
R['No A are B = All A are not B (distance 0); All A are B vs All B are A distance 10/16'] = D('No A are B.', 'All A are not B.') == 0 and D('All A are B.', 'All B are A.') == 10 / 16
R['empty antecedent: All true, Some false in the empty world'] = P['All A are B.']((0, 0, 0, 0)) and not P['Some A are B.']((0, 0, 0, 0))
# encoding in W6 = (Z/729)^2 and native reads
ok = True; one = set(); two = set()
for m in range(65536):
    a, b = m % 729, m // 729
    nxt = (b, (a + b) % 729)            # T(a,b)
    reads = (a, nxt[0])                  # first coordinate at t = 0 and t = 1
    ok &= reads[0] + 729 * reads[1] == m; one.add(reads[0]); two.add(reads)
R['all 65,536 masks round-trip; one read 729 classes, two reads 65,536'] = ok and len(one) == 729 and len(two) == 65536
R['depth 6 is the least with 9^k >= 65,536'] = 9 ** 5 < 65536 <= 9 ** 6
# the native law is not what recovers the mask: reading the second coordinate directly does the same (positional encoding)
R['control: reading (a, b) directly recovers every mask; T only moves b into the first coordinate'] = len({(m % 729, m // 729) for m in range(65536)}) == 65536
# exploration: canonical coordinates of the sentences (the frozen reference script), with letters and with real nouns
import re
cr = sys.argv[1]
def coord(s):
    r = subprocess.run([sys.executable, '-I', cr, '--navigate', s], capture_output=True, text=True).stdout
    n = re.search(r'n1\s*=\s*(\d+).*?n2\s*=\s*(\d+).*?n3\s*=\s*(\d+)', r, re.S); a = re.search(r'ANCHOR[^P]*P(\d+)', r)
    return dict(n=[int(x) for x in n.groups()], anchor=int(a.group(1)))
coords = {s: coord(s) for s in P}
out['coordinates_letters'] = coords
out['pairs'] = [dict(a=x, b=y, logical_distance=D(x, y), same_coordinate=coords[x]['n'] == coords[y]['n']) for x, y in itertools.combinations(P, 2)]
R['exploration: the six letter sentences all receive one coordinate, n = (1,1,1), whatever their meaning'] = len({tuple(c['n']) for c in coords.values()}) == 1
nouns = {'All whales are mammals.': 'all', 'Some whales are mammals.': 'some', 'No whales are mammals.': 'none', 'Not all whales are mammals.': 'notall',
         'All mammals are whales.': 'reverse', 'All whales are not mammals.': 'allnot'}
key = dict(zip(['all', 'some', 'none', 'notall', 'reverse', 'allnot'], P))
cn = {s: coord(s) for s in nouns}
out['coordinates_nouns'] = cn
same_coord_diff_meaning = [(x, y) for x, y in itertools.combinations(nouns, 2) if cn[x]['n'] == cn[y]['n'] and D(key[nouns[x]], key[nouns[y]]) > 0]
diff_coord_same_meaning = [(x, y) for x, y in itertools.combinations(nouns, 2) if cn[x]['n'] != cn[y]['n'] and D(key[nouns[x]], key[nouns[y]]) == 0]
out['nouns_same_coordinate_different_meaning'] = same_coord_diff_meaning
out['nouns_different_coordinate_same_meaning'] = diff_coord_same_meaning
R['exploration: with nouns, "All whales are mammals" and "All mammals are whales" share a coordinate (distance 10/16)'] = (
    'All whales are mammals.', 'All mammals are whales.') in same_coord_diff_meaning
json.dump(dict(results=R, values=out), open('results-cb-402-verify-cb401.json', 'w'), indent=1)
for k, v in R.items(): print('PASS' if v else 'FAIL', k)
for s, c in cn.items(): print('  %-30s n=%s anchor=P%s' % (s, c['n'], c['anchor']))
print('same coordinate, different meaning:', len(same_coord_diff_meaning), '| different coordinate, same meaning:', len(diff_coord_same_meaning))

sys.exit(0 if all(R.values()) else 1)
