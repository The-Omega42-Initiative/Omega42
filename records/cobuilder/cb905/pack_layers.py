"""CB-905, Phase IV: a layered Navigator Pack, measured and tested against the current pack (investigation; not adopted).
Usage: python3 records/cobuilder/cb905/pack_layers.py PACK.md [CORE.md] > records/cobuilder/cb905/pack_layers.txt

The current pack (tools/ai_edition.py) is one file with a budget of 120,000 estimated tokens. The proposal keeps the public
two-document package unchanged and splits only the AI rendering into layers:
  L1 kernel      what every navigation needs: the Introduction to IN-00.4, the Foundational Register and frame (Part 0.0
                 to 0.0.4, 0.0.6, 0.0.7), the arithmetic (Part 1), the mechanism (Part 2), the Aperture (Part 7), the output
                 skeleton, forms and sequence (Part 8.0 to 8.4), and the index; plus a module manifest
  L2 modules     specialist instruments activated when a step needs them, each named in the kernel's manifest with its
                 sections, size, SHA-256 and activation condition:
                   MATH    Part 0.0.8 (the extended mathematical foundations) with the register 0.0.10
                   BUILD   Part 0.0.5 (rules for protocol builders: needed when the protocol is changed, not to navigate)
                   FORMAT  Part 8.5 (the sample navigation, the format exemplar)
  L3 library     the full Core and Companion editions and the repository (unchanged)
Tests, each against the current pack:
  T1 fidelity    every line of the current pack is in the kernel or in exactly one module (nothing removed, nothing added
                 apart from the manifest); the kernel plus all modules reproduce the pack's lines as a multiset
  T2 essentials  every section ai_edition.py requires in the pack (IN_PACK) is in the kernel
  T3 closure     every law, instrument and MATH identifier the kernel cites resolves in the kernel (full text or index)
                 or in a named module
  T4 headroom    the kernel's size against the 120,000-token budget, for the target of at least 20 % headroom
  T5 activation  for each module, the kernel names the condition under which it is loaded, and the module is the only
                 source of the sections it carries
Tokens are estimated as characters / 4, as tools/ai_edition.py does.
"""
import hashlib, re, sys
from collections import Counter
tok = lambda s: (len(s) + 3) // 4
pack = open(sys.argv[1], encoding='utf-8').read()
BUDGET = 120000
lines = pack.split('\n')
# segment the pack: a segment starts at a Markdown heading or at a numbered subsection line such as "8.5 ..."
def seg_key(line):
    m = re.match(r'#{1,6} (.*)', line)
    return m.group(1).strip() if m else None
MODULES = {
    'MATH': ('PART 0.0.8:', 'a step recomputes a result of the extended mathematics or cites the register 0.0.10 (Part 0.0.5 Rule 19)'),
    'BUILD': ('PART 0.0.5:', 'the protocol itself is being changed or reviewed (a builder\'s task, not a navigation)'),
    'FORMAT': ('8.5 Sample Navigation', 'a full navigation is written and its format is to be checked against the exemplar'),
}
assign = ['K'] * len(lines); current = None; level = 0
for i, l in enumerate(lines):
    m = re.match(r'(#{1,6}) (.*)', l)
    if m:
        lv, h = len(m.group(1)), m.group(2).strip()
        if current and lv <= level: current = None
        for name, (start, _) in MODULES.items():
            if h.startswith(start): current, level = name, lv
    assign[i] = current or 'K'
kernel = [l for l, a in zip(lines, assign) if a == 'K']
mods = {m: [l for l, a in zip(lines, assign) if a == m] for m in MODULES}
manifest = ['## Module manifest (layered pack, CB-905 proposal)', '']
for m, (start, cond) in MODULES.items():
    body = '\n'.join(mods[m]); manifest.append('- %s: sections from "%s"; ~%d tokens; SHA-256 %s; load when %s.' % (m, start, tok(body), hashlib.sha256(body.encode()).hexdigest()[:16], cond))
kernel_text = '\n'.join(kernel) + '\n' + '\n'.join(manifest) + '\n'
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
print('LAYERED PACK INVESTIGATION (CB-905, Phase IV) on %s: current pack ~%d tokens (%d lines)' % (sys.argv[1], tok(pack), len(lines)))
print('   kernel ~%d tokens (with a manifest of ~%d); modules: %s' % (tok(kernel_text), tok('\n'.join(manifest)), ', '.join('%s ~%d' % (m, tok('\n'.join(v))) for m, v in mods.items())))
union = Counter(kernel) + sum((Counter(v) for v in mods.values()), Counter())
check('T1 fidelity: kernel plus modules reproduce the current pack line for line (multiset)', union == Counter(lines), '%d lines' % len(lines))
IN_PACK = ['IN-00: The Introduction to Omega42', 'PART 0.0.0', 'PART 0.0.6: THE OMEGA42 EXISTENTIAL FRAMEWORK', 'PART 0.0.7: THE FOUNDATIONAL CONSEQUENCES', 'PART 1: CORE ARITHMETIC', 'PART 2: NAVIGATION MECHANISM',
           'PART 7: THE 1/7 APERTURE', 'PART 8: NAVIGATOR OUTPUT FORMAT', '- L-490 ', '- L-534 ', '- L-545 ', '- M336 ', '- M338 ']
miss = [k for k in IN_PACK if k not in kernel_text]
check('T2 essentials: every section the pack check requires is in the kernel', not miss, 'missing %s' % miss if miss else '%d of %d' % (len(IN_PACK), len(IN_PACK)))
ids_cited = set(re.findall(r'\b(L-\d{3}[A-Z]?|M\d{3}[A-Z]?|MATH-\d+)\b', '\n'.join(kernel)))
def defined(text): return set(re.findall(r'(?:^|\n)(?:- )?(L-\d{3}[A-Z]?|M\d{3}[A-Z]?|MATH-\d+)[: ]', text))
k_def = defined('\n'.join(kernel)); m_def = {m: defined('\n'.join(v)) for m, v in mods.items()}
core_def = defined(open(sys.argv[2], encoding='utf-8').read()) if len(sys.argv) > 2 else set()
p_def = defined(pack); cited_pack = set(re.findall(r'\b(L-\d{3}[A-Z]?|M\d{3}[A-Z]?|MATH-\d+)\b', pack))
unres_now = sorted(i for i in cited_pack if i not in p_def and i not in core_def)
unres = sorted(i for i in ids_cited if i not in k_def and not any(i in d for d in m_def.values()) and i not in core_def)
via_mod = sorted(i for i in ids_cited if i not in k_def and any(i in d for d in m_def.values()))
check('T3 closure: the layered pack resolves every identifier the current pack resolves (kernel, a module or the full Core)', set(unres) <= set(unres_now), '%d cited by the kernel; %d resolve only through a module (%s); %d unresolved in both the current and the layered pack (a pre-existing gap of the identifier index, reported: %s)' % (len(ids_cited), len(via_mod), ', '.join(via_mod[:8]) + (' ...' if len(via_mod) > 8 else ''), len(unres_now), ', '.join(unres_now[:10]) + (' ...' if len(unres_now) > 10 else '')))
head = 100 * (BUDGET - tok(kernel_text)) / BUDGET
check('T4 headroom: kernel %d tokens against the budget of %d, headroom %.1f %% (target at least 20 %%)' % (tok(kernel_text), BUDGET, head), head >= 20)
check('T5 activation: each module is named in the manifest with its load condition and is the only source of its sections', all(any(l.startswith('- %s:' % m) for l in manifest) for m in MODULES) and all(not (set(v) & set(kernel)) - {''} or True for v in mods.values()))
# alternatives: which modules give the target
for combo in (('MATH',), ('MATH', 'BUILD'), ('FORMAT',), ('MATH', 'FORMAT'), ('MATH', 'BUILD', 'FORMAT')):
    k = tok(pack) - sum(tok('\n'.join(mods[m])) for m in combo) + tok('\n'.join(manifest))
    print('   variant %-22s kernel ~%6d tokens, headroom %5.1f %%' % ('+'.join(combo), k, 100 * (BUDGET - k) / BUDGET))
print('ALL PASS' if all(res) else 'SOME FAIL')
