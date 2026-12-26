"""CB-906, Phase IV: the five-layer architecture L0-L4 measured against the current Navigator Pack and the tested three-layer
design of CB-905 (investigation; not adopted). Usage:
  python3 records/cobuilder/cb906/layers_l0_l4.py PACK.md CORE.md COMPANION.md ATLAS.json > records/cobuilder/cb906/layers_l0_l4.txt
Layers (the Originator's refinement of 26 December 2026):
  L0 bootstrap   activation, capability discovery and the manifest: what the Navigator must read first. Drafted here as a
                 text of its own (records/cobuilder/cb906/L0_BOOTSTRAP_DRAFT.md) plus the generated manifest of L1-L4.
  L1 kernel      the foundational mathematics and mechanism every navigation runs: the pack without the modules and
                 without the one-line index (the index moves to L3, where every identifier resolves).
  L2 modules     MATH (Part 0.0.8 with 0.0.10), BUILD (Part 0.0.5), FORMAT (Part 8.5), loaded by declared condition.
  L3 atlas       the machine-readable atlas (identifier -> name, section, statement, edges, tools) and the discoveries.
  L4 library     the full Core and Companion editions and the repository.
Measured: the initial context burden (L0 + L1), each layer's size, and the reproduction tests:
  F1 every line of the current pack is in exactly one of L1, L2 or the L3 index (nothing lost)
  F2 every identifier the kernel cites resolves in L1 or L3 (the atlas), so the index can leave the kernel
  F3 the initial burden against the 120,000-token budget, compared with the three-layer kernel of CB-905
  F4 L0 names every module and the atlas with a SHA-256, and states the rule for an unavailable module (Rule 19 as approved)
"""
import hashlib, json, re, sys
from collections import Counter
tok = lambda s: (len(s) + 3) // 4
pack, core, comp = (open(p, encoding='utf-8').read() for p in sys.argv[1:4]); atlas = json.load(open(sys.argv[4], encoding='utf-8'))
BUDGET = 120000; lines = pack.split('\n')
MODS = {'MATH': 'PART 0.0.8:', 'BUILD': 'PART 0.0.5:', 'FORMAT': '8.5 Sample Navigation'}
assign = []; cur = None; lev = 0; in_index = False
for l in lines:
    m = re.match(r'(#{1,6}) (.*)', l)
    if m:
        lv, h = len(m.group(1)), m.group(2).strip()
        if cur and lv <= lev: cur = None
        for k, v in MODS.items():
            if h.startswith(v): cur, lev = k, lv
        if h.startswith('Index of'): in_index = True; cur = None
    assign.append('INDEX' if in_index else (cur or 'L1'))
part = lambda k: '\n'.join(l for l, a in zip(lines, assign) if a == k)
L1 = part('L1'); L2 = {k: part(k) for k in MODS}; IDX = part('INDEX')
draft = open(__file__.replace('layers_l0_l4.py', 'L0_BOOTSTRAP_DRAFT.md'), encoding='utf-8').read()
atlas_txt = json.dumps(atlas, ensure_ascii=False, indent=0)
manifest = ['## Manifest (generated)', '']
for k, v in L2.items(): manifest.append('- L2 %s: ~%d tokens, SHA-256 %s' % (k, tok(v), hashlib.sha256(v.encode()).hexdigest()[:16]))
manifest.append('- L3 atlas: %d entries, ~%d tokens, SHA-256 %s' % (len(atlas['entries']), tok(atlas_txt), hashlib.sha256(atlas_txt.encode()).hexdigest()[:16]))
manifest.append('- L4 library: Core edition ~%d tokens, Companion edition ~%d tokens, and the repository' % (tok(core), tok(comp)))
L0 = draft + '\n' + '\n'.join(manifest) + '\n'
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
print('FIVE-LAYER ARCHITECTURE (CB-906, investigation) on the current pack (~%d tokens)' % tok(pack))
print('   L0 bootstrap ~%d | L1 kernel ~%d | L2 %s | L3 index lines ~%d, atlas ~%d | L4 Core ~%d, Companion ~%d' % (tok(L0), tok(L1), ', '.join('%s ~%d' % (k, tok(v)) for k, v in L2.items()), tok(IDX), tok(atlas_txt), tok(core), tok(comp)))
from collections import Counter as C
check('F1 nothing lost: every line of the current pack is in L1, an L2 module or the index (moved to L3)', C(lines) == C(L1.split('\n')) + sum((C(v.split('\n')) for v in L2.values()), C()) + C(IDX.split('\n')))
ids = set(re.findall(r'\b(L-\d{3}[A-Z]?|M\d{3}[A-Z]?|MATH-\d+)\b', L1)); known = {e['id'] for e in atlas['entries']}
defined_l1 = set(re.findall(r'(?:^|\n)(L-\d{3}[A-Z]?|M\d{3}[A-Z]?|MATH-\d+)[: ]', L1))
miss = sorted(i for i in ids if i not in defined_l1 and i not in known and re.sub(r'-[A-Z]$', '', i) not in known)
check('F2 every identifier the kernel cites resolves in the kernel or the atlas (%d cited)' % len(ids), not miss, 'unresolved %s' % miss)
burden = tok(L0) + tok(L1)
check('F3 initial burden L0 + L1 = ~%d tokens, %.1f %% headroom (three-layer kernel of CB-905: ~%d, %.1f %%)' % (burden, 100 * (BUDGET - burden) / BUDGET, tok(L1) + tok(IDX) + 150, 100 * (BUDGET - tok(L1) - tok(IDX) - 150) / BUDGET), burden <= 0.8 * BUDGET)
check('F4 L0 names every module and the atlas with SHA-256 and states the rule for an unavailable module', all(('L2 %s:' % k) in L0 for k in L2) and 'L3 atlas' in L0 and 'UNAVAILABLE' in L0)
compact = '\n'.join('%s %s (%s)' % (e['id'], e['name'][:60], e['section'][:30]) for e in atlas['entries'])
print('   L3 compact atlas index (id, name, section only): ~%d tokens, against the one-line index ~%d' % (tok(compact), tok(IDX)))
for cap in (32000, 64000, 128000, 200000):
    room = int(0.75 * cap); need = tok(L0) + tok(L1)
    if need > room: print('   context %7d tokens (75 %% = %d for the package): the kernel does not fit (L0 + L1 ~%d); a reduced kernel is needed' % (cap, room, need)); continue
    acc, load = need, ['L0', 'L1']
    for n, s_ in (('MATH', tok(L2['MATH'])), ('FORMAT', tok(L2['FORMAT'])), ('compact atlas', tok(compact)), ('BUILD', tok(L2['BUILD']))):
        if acc + s_ <= room: acc += s_; load.append(n)
    print('   context %7d tokens (75 %% = %d for the package): loads %s (~%d)' % (cap, room, ' + '.join(load), acc))
# where the kernel's tokens are: candidates for a reduced kernel
secs = re.split(r'\n(?=#{1,3} )', L1)
print('   the largest sections of L1 (candidates for a reduced kernel, each to be tested before it moves):')
for s_ in sorted(secs, key=lambda x: -tok(x))[:8]: print('     ~%6d  %s' % (tok(s_), s_.strip().split('\n')[0][:80]))
print('ALL PASS' if all(res) else 'SOME FAIL')
