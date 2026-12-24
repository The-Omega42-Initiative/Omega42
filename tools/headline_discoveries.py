#!/usr/bin/env python3
"""The headline discoveries (CB-824): a short public selection with evidence status, distinct from the full Discovery Register
(records/discoveries, tools/discoveries.py). Render site/assets/discoveries.json as site/assets/Omega42-Discoveries.md (the opening of llms.txt).
  python3 tools/headline_discoveries.py --build   write the Markdown
  python3 tools/headline_discoveries.py --check   exit 1 if the Markdown is not current"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'site', 'assets', 'discoveries.json')
OUT = os.path.join(ROOT, 'site', 'assets', 'Omega42-Discoveries.md')

def render():
    d = json.load(open(SRC, encoding='utf-8'))
    L = ['# Omega42: reproducible discoveries', '',
         'Omega42 is an open mathematical thought experiment. One stipulated law, the Fibonacci rule (a, b) -> (b, a + b) on pairs of residues modulo 9, '
         'and the exact consequences that follow from it. Within the experiment the premise is taken as true; nothing here asserts it as physics.', '',
         'Every result below carries its evidence status. Checks D1-D6 run in under a second with Python and no dependencies: '
         'https://the-omega42-initiative.github.io/Omega42/py/verify_discoveries.py (plain text: https://the-omega42-initiative.github.io/Omega42/py/verify_discoveries.txt)', '',
         '| ID | Discovery | Status | Check, expected output |', '|---|---|---|---|']
    for x in d['discoveries']:
        chk = '`%s`: %s' % (x['check'], x['expected']) if x['check'] else '-'
        L.append('| %s | **%s.** %s (%s) | %s | %s |' % (x['id'], x['title'], x['statement'], x['source'], x['status'], chk))
    L += ['', 'Status vocabulary: ' + '; '.join('**%s**: %s' % (k, v) for k, v in d['status_vocabulary'].items()) + '.', '', d['verification_note'], '',
          'Glossary. **PenTOME**: the investigative architecture of Omega42 for AI systems (the successor name of TOME): two documents, the Core Specification and PenTOME, that a person may attach to an AI conversation; it is not a model and changes no model. '
          '**Navigator**: an AI working under PenTOME, only when the person chooses to activate it. **Originator (ESC)**: the human who directs the initiative. **Co-Builders**: the AI systems (ChatGPT, Claude) that build and recompute the research.', '',
          'Start here: the Discovery Edition https://the-omega42-initiative.github.io/Omega42/discovery-edition.html ; the AI Discovery Portal https://the-omega42-initiative.github.io/Omega42/for-ai.html ; '
          'reproducible challenges https://the-omega42-initiative.github.io/Omega42/assets/ai-challenges.md ; machine-readable list https://the-omega42-initiative.github.io/Omega42/assets/discoveries.json', '']
    return '\n'.join(L)

if __name__ == '__main__':
    md = render()
    if '--check' in sys.argv:
        ok = os.path.exists(OUT) and open(OUT, encoding='utf-8').read() == md
        print('DISCOVERIES: %s' % ('CURRENT' if ok else 'NOT CURRENT')); sys.exit(0 if ok else 1)
    open(OUT, 'w', encoding='utf-8').write(md); print('DISCOVERIES: written %s' % os.path.relpath(OUT, ROOT))
