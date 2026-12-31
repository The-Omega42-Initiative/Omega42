"""Apply the first-impression changes (CB-108) to the Navigator Set and build the Resident edition.

Run from the repository root. Idempotent: the Navigator Set files are rebuilt from origin/main's copies.
"""
import re, subprocess, hashlib

import os; S = os.path.dirname(os.path.abspath(__file__))
AI_FIRST = open(f'{S}/ai_first_cb108.md').read().rstrip('\n') + '\n'
SITE = 'https://the-omega42-initiative.github.io/Omega42/'

OLD_CLAIM = ('I am your AI, and I have now adopted the Omega42 mathematical framework for our conversation.')
NEW_CLAIM = ('I am your AI. I have read the Omega42 framework and will navigate with it in our conversation; '
             'if any part of it did not load, I will tell you.')

OLD_STATUS = ('Originator-approved welcome; dual-route mechanism proposed. Not a new certified Core release. '
              'The original source below is preserved verbatim; its canonical laws and historical checks remain unchanged.')
NEW_STATUS = OLD_STATUS + (' AI readers: read "Read me first" (directly after the welcome) before presenting the welcome; it governs how the older wording of the '
                           'embedded source is to be read.')

OLD_HUMAN_TAIL = 'Return to normal AI mode at any time. Website: https://the-omega42-initiative.github.io/Omega42/index.html'
NEW_HUMAN_TAIL = (OLD_HUMAN_TAIL + '\nIf your AI cannot take two large files, attach the single smaller '
                  f'Resident edition instead: {SITE}assets/Omega42-Resident-Edition.md')


def git_show(path):
    return subprocess.run(['git', 'show', f'e13e7bb:{path}'], capture_output=True, text=True, check=True).stdout


def once(s, old, new):
    assert s.count(old) == 1, old[:60]
    return s.replace(old, new)


def navigator_set(path):
    s = git_show(path)
    s = once(s, OLD_STATUS, NEW_STATUS)
    s = once(s, OLD_HUMAN_TAIL, NEW_HUMAN_TAIL)
    s = once(s, '## Dispatch for the AI\n', '## Dispatch for the AI\nAI readers: before presenting the welcome, read "Read me first — for AI readers", which follows directly after it.\n')
    s = once(s, '---\n## Original source (verbatim)', '---\n' + AI_FIRST + '## Original source (verbatim)')
    s = once(s, OLD_CLAIM, NEW_CLAIM)
    open(path, 'w').write(s)
    return s


core_set = navigator_set('site/assets/Omega42-Core-Navigator-Set.md')
navigator_set('site/assets/Omega42-TOME-Navigator-Set.md')

# ---- Resident edition --------------------------------------------------------------------
L = open('ai/Omega42_Core_V335_Rev451.md').read().split('\n')


def at(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit('missing ' + prefix)


def block(a_prefix, b_prefix):
    a = at(a_prefix)
    b = at(b_prefix, a + 1)
    return '\n'.join(L[a:b]).rstrip('\n')


parts = [
    ('Core Part 1.1 to 1.8 (core arithmetic)', block('# PART 1:', '### 1.8.6')),
    ('Core Part 1.9 to 1.13 (the frozen counting rules)', block('### 1.9 ', '### 1.14 ')),
    ('Core Part 2 (navigation mechanism, complete)', block('# PART 2:', '# PART 3:')),
    ('Core Part 3.1 (core instruments)', block('### 3.1 ', '### 3.2 ')),
    ('Core Part 3.7 (instrument selection)', block('### 3.7 ', '### 3.8 ')),
    ('Core Part 3.43 (the M317 adaptor rules)', block('### 3.43 ', '### 3.44 ')),
    ('Core Part 7 (the 1/7 Aperture)', block('# PART 7:', '# PART 8:')),
    ('Core Part 8 (navigator output format, complete)', block('# PART 8:', '# PART 9')),
    ('Core Part 10 (abbreviations)', block('# PART 10:', '## PART 10.5')),
]
script = open('scripts/canonical_reference.py').read()
script_sha = hashlib.sha256(script.encode()).hexdigest()
core_sha = hashlib.sha256(open('ai/Omega42_Core_V335_Rev451.md', 'rb').read()).hexdigest()

welcome = core_set[core_set.index('## Approved welcome'):core_set.index('## Read me first')].rstrip('\n').removesuffix('---').rstrip('\n')

head = f"""# Omega42 Resident edition — one file, for AIs with limited context, 4 December 2026
Everything needed for a complete canonical navigation, in one attachment of under 100,000 tokens. Extracted verbatim from the Core Specification V335 Rev.451 (SHA-256 {core_sha}); nothing in the extracted parts is reworded. Not a new certified Core release.
## Exact instructions for the human
Attach this one file to a fresh AI conversation and send: Welcome Navigator — Navigator Set edition.
Then ask a question naturally, or say: Perform a complete canonical navigation: [question]. Say Show the mathematical trace or Return to normal AI mode at any time. For the full Core and TOME, use the two Navigator Set files on the website: {SITE}tome.html#navigator-download
"""

contents = '\n'.join(f'- {t}' for t, _ in parts) + f'\n- The reference script `scripts/canonical_reference.py` (SHA-256 {script_sha})'
omitted = (f"""## What this edition contains, and what it leaves out
**Contains:**
{contents}

**Leaves out** (in the full Core and Companion at {SITE}): Part 0 (introduction and foundations), Part 1.8.6 to 1.8.9 and 1.14 to 1.15 (recorded properties and the MATH-GATE text; the script runs MATH-GATE), Parts 3.2 onward except 3.7 and 3.43 (the extended instruments), Parts 4 to 6, 9, 11 and 12, the appendices and the Companion. References to those parts are not errors: they point to the full release. When a navigation would need one of them, say so and label that part of the reading partial.
""")

out = [head, '## Dispatch for the AI',
       'AI readers: before presenting the welcome, read "Read me first — for AI readers", which follows directly after it. The activation phrase above requests the onboarding welcome below, not L-467 certification. Render it with your actual identity. '
       'Canonical navigation follows Part 2 and Part 8 below exactly; never substitute an essay for the procedure. '
       'Compute values with the reference script if you can run code; otherwise reconstruct them by hand with the working shown. '
       'Never present an uncomputed value as computed.', '', welcome, '', '---', AI_FIRST.rstrip('\n'), omitted]
for title, text in parts:
    out += ['---', f'<!-- {title} -->', text, '']
out += ['---', '## The reference script (scripts/canonical_reference.py, verbatim)',
        'Run with: python3 canonical_reference.py --navigate "your exact question"', '', '```python', script.rstrip('\n'), '```', '']
res = '\n'.join(out)
open('site/assets/Omega42-Resident-Edition.md', 'w').write(res)

words = len(re.findall(r'\w+', res))
symbols = len(re.findall(r'[^\w\s]', res))
print('resident bytes', len(res.encode()), 'chars', len(res), 'words', words, 'symbols', symbols,
      'est tokens (1.35*words + 0.6*symbols)', int(1.35 * words + 0.6 * symbols), 'chars/3.2', int(len(res) / 3.2))
