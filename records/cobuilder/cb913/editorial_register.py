"""CB-913: the complete editorial audit register (the Originator's directive "Website Transformation — From Information to
Inspiration", section 6), derived from language_audit.json.

    python3 records/cobuilder/cb913/editorial_register.py > records/cobuilder/cb913/editorial_register.txt
Writes records/cobuilder/cb913/editorial_register.json: one row per marked sentence with the eight columns the directive
names (page and URL, register, existing wording, identified problem, proposed replacement, reason, evidence-preservation
assessment, verification status). Rows applied in PR #104 carry their replacement; the others are classified and wait
for phase 2 (their proposed replacement reads "phase 2"). HISTORICAL rows are preserved and never rewritten for tone.
"""
import json, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, 'language_audit.json'), encoding='utf-8'))
BASE = 'https://the-omega42-initiative.github.io/Omega42/'
PROMO = re.compile(r'^(index|for-ai|tome|journey|discover|explore.*|beyond-.*|intelligence-.*|understanding|fibonacci|fibonacci-universe|gallery|discovery-edition|philosophy.*|human-.*|humanitas|being-human|learn|research|consciousness|apps|ambition|vision|faq|bridges|beyond-369|natural-order|daily-navigator|personal-navigator|strike|solve|submit|participate)\.html$')
HIST = re.compile(r'^(history|archive.*|record|library.*|godel|construct.*|heritage.*|origin.*|.*-v[0-9]+|.*-2026.*)\.html$')
APPLIED = {  # sentence prefix -> (replacement, where the necessary information went)
 'Download the Core Specification and PenTOME More about PenTOME Free · candidate for testing': ('eyebrow "Free · open to every AI and every explorer"', 'evidence note: exploration edition, released for testing'),
 'PenTOME is a method an AI follows when you choose it': ('"PenTOME is a mathematical investigative framework your AI follows whenever you invite it, alongside everything it already knows."', 'evidence note: a method, not a model; changes no model'),
 'Nothing on this website asks an AI to activate itself': ('removed from the body', 'evidence note, verbatim'),
 'Candidate distribution for exploration and testing': ('"The Core Specification is the authority, and PenTOME builds on it. ..."', 'evidence note, with the authority statement'),
 'Ask your AI to disclose any limitations': ('"ask your AI which of its capabilities it brings to the journey"', 'kept in substance'),
 'This is a philosophical and constitutional direction': ('"The Mathematical Conscience is Omega42\'s constitutional direction (Article XIII): ..."', 'evidence note, verbatim in substance'),
 'A "mathematical conscience" names a discipline of conduct': ('(as above)', 'evidence note'),
 'A valid derivation does not settle': ('(as above)', 'evidence note, verbatim'),
 'The philosophy asks what it might mean': ('"The philosophy explores what the mathematics means for ..."', 'panel note on interpretation kept'),
 'Independent review pending.': ('"An affirmative thought experiment, open to every reader and reviewer."', 'evidence note, verbatim'),
 'AI can make mistakes; verify important findings.': ('kept as safety information, in the evidence note', 'safety information kept'),
 'It is not a list of 50 independently demonstrated gains.': ('"Fifty capabilities, each traced to its mechanism, its directive or its research record."', 'evidence note'),
 'This is an invitation to test, not a claim of proven superiority': ('ChatGPT\'s introduction (the page opening replaced)', 'evidence note: comparative benefit under test'),
 'Nothing on this page asks you to change how you work': ('moved to section 2 (the activation choice), verbatim', 'kept prominent: an operational safeguard'),
 'An exhibit that is a headline discovery takes its statement': ('"Every headline exhibit speaks with the voice of the discovery register, ..."', 'none needed'),
}
rows = []
for p in A['pages']:
    reg = 'HISTORICAL' if HIST.match(p['page']) else ('PROMOTIONAL' if PROMO.match(p['page']) else 'TECHNICAL')
    for s in p['sentences']:
        hit = next((v for k, v in APPLIED.items() if k in s['sentence']), None)
        math = bool(re.search(r'\b(if and only if|mod|orbit|multiple of|depth|gcd|prime|matrix|=)\b', s['sentence']))
        if reg == 'HISTORICAL':
            prop, reason, status = 'none: preserved', 'historical record; not rewritten for tone', 'PRESERVED'
        elif math:
            prop, reason, status = 'none: mathematical statement', 'a negation inside a mathematical statement is precision', 'KEPT'
        elif hit:
            prop, reason, status = hit[0], 'promotional register: affirmative expression (Principle of Affirmative Expression)', 'APPLIED IN PR #104, awaiting the Originator\'s approval and ChatGPT\'s review'
        elif reg == 'PROMOTIONAL':
            prop, reason, status = 'phase 2', 'promotional register: review for affirmative expression', 'NOT YET PROPOSED'
        else:
            prop, reason, status = 'none expected: technical register', 'qualification belongs in the technical register', 'KEPT unless phase 2 finds a promotional passage'
        rows.append({'page': p['page'], 'url': BASE + p['page'], 'register': reg, 'existing': s['sentence'], 'problem': s['patterns'],
                     'proposed': prop, 'reason': reason, 'evidence_preservation': hit[1] if hit else ('not applicable' if prop.startswith('none') else 'to be assessed with the proposal'),
                     'verification': status})
json.dump({'_about': 'CB-913 editorial audit register (derived from language_audit.json)', 'rows': rows},
          open(os.path.join(HERE, 'editorial_register.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
c = collections.Counter((r['register'], r['verification']) for r in rows)
print('EDITORIAL REGISTER (CB-913): %d rows over %d pages' % (len(rows), len({r['page'] for r in rows})))
for k, v in sorted(c.items()):
    print('  %-12s %-80s %d' % (k[0], k[1], v))
print('  promotional pages with rows: %d' % len({r['page'] for r in rows if r['register'] == 'PROMOTIONAL'}))
