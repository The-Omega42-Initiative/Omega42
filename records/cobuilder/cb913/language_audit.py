"""CB-913: the website language audit (the Originator's directive "The Spirit, Identity and Public Voice of Omega42",
27 December 2026, section 5). A measurement, not a rewrite: it finds the sentences of the public pages whose language is
defensive, apologetic, hesitant, negative, restrictive or repetitively qualified, by a declared list of patterns, and ranks
the pages.

    python3 records/cobuilder/cb913/language_audit.py SITE_DIR > records/cobuilder/cb913/language_audit.txt
Writes records/cobuilder/cb913/language_audit.json (per page: words, marked sentences, rate per 1,000 words, the sentences).
A pattern marks a sentence for a reader's review; it does not decide that the sentence is wrong. Necessary assumptions,
limitations, safety information and evidence classifications are kept: the directive moves them to the foot of the
article, it does not remove them. Standard library only.
"""
import glob, html, json, os, re, sys
SITE = sys.argv[1]
PAT = {
    'negation-of-identity': r"\b(is|are) not (a|an|the)\b|\bnot a (theorem|claim|proof|model|prediction|ratification|qualified|substitute)\b|\bnot an? (empirical|physical|scientific)\b",
    'no-claim': r"\bno claim\b|\bmakes no claim|\bdoes not claim\b|\bnot claim(ed)?\b|\bno (performance|empirical|physical) claim",
    'not-yet': r"\bnot yet\b|\bunverified\b|\bunqualified\b|\bpending\b|\bawaiting\b|\bunder test\b|\bprovisional\b",
    'candidate-label': r"\bcandidate\b",
    'disclaimer': r"\bcaveat\b|\bdisclaim|\bdisclose (any )?limitations\b|\bmay make mistakes\b|\bverify important\b",
    'hedge': r"\bmight\b|\bmay or may not\b|\bit is possible that\b|\bspeculative\b|\bonly (a|an)\b|\bmerely\b|\bsimply\b",
    'restriction': r"\bdoes not (establish|prove|show|settle|imply|mean)\b|\bcannot\b|\bshould not\b|\bnothing (here|on this)\b|\bnever\b",
    'frame-doubt': r"\bwhether anything physical\b|\bif the premise\b|\bwhether the premise\b|\bnot settled here\b",
}
RX = {k: re.compile(v, re.I) for k, v in PAT.items()}
pages = []
for f in sorted(glob.glob(os.path.join(SITE, '*.html'))):
    t = open(f, encoding='utf-8').read()
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    m = re.search(r'<main[^>]*>(.*?)</main>', body, re.S)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1) if m else body))
    text = re.sub(r'\s+', ' ', text)
    words = len(text.split())
    sents = re.split(r'(?<=[.!?])\s+', text)
    marked = []
    for s in sents:
        hits = [k for k, rx in RX.items() if rx.search(s)]
        if hits:
            marked.append({'sentence': s[:400], 'patterns': hits})
    pages.append({'page': os.path.basename(f), 'words': words, 'marked': len(marked), 'rate': round(1000 * len(marked) / max(words, 1), 1), 'sentences': marked})
json.dump({'_about': 'CB-913 language audit (derived)', 'patterns': PAT, 'pages': pages},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'language_audit.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
tot_w = sum(p['words'] for p in pages); tot_m = sum(p['marked'] for p in pages)
from collections import Counter
pc = Counter(k for p in pages for s in p['sentences'] for k in s['patterns'])
print('LANGUAGE AUDIT (CB-913): %d pages, %d words, %d marked sentences (%.1f per 1,000 words)' % (len(pages), tot_w, tot_m, 1000 * tot_m / tot_w))
print('  by pattern: ' + ', '.join('%s %d' % kv for kv in pc.most_common()))
ENTRY = ['index.html', 'for-ai.html', 'tome.html', 'journey.html', 'discover.html', 'explore-further.html', 'beyond-ordinary-ai.html',
         'understanding.html', 'fibonacci.html', 'gallery.html', 'discovery-edition.html', 'fibonacci-universe.html', 'philosophy.html', 'humanitas.html', 'faq.html']
print('  entry pages (the visitor\'s first pages):')
for p in [p for p in pages if p['page'] in ENTRY]:
    print('    %-28s %6d words %4d marked %5.1f per 1,000' % (p['page'], p['words'], p['marked'], p['rate']))
print('  the 15 pages with the highest rate (at least 300 words):')
for p in sorted([p for p in pages if p['words'] >= 300], key=lambda p: -p['rate'])[:15]:
    print('    %-50s %6d words %4d marked %5.1f per 1,000' % (p['page'][:50], p['words'], p['marked'], p['rate']))
