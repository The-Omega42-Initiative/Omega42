#!/usr/bin/env python3
"""CB-752: a prototype of the Principle of Structural Fidelity (proposed by the Originator (ESC), 19 December 2026) as an
extension of OmegaSL Tier 2 (Companion Part 214; tools/osl.py). PROPOSED, not canonical.

The principle, in the Originator's words:
  "Every structural expression shall preserve, as far as its representation permits, the declared meaning,
   relationships, conditions, modality, epistemic status and operational intention of the original expression.
   Every transformation of that expression shall identify what it preserves, what it changes and what it cannot
   preserve. Mathematical validity, semantic fidelity, empirical evidence and operational execution shall be
   authenticated separately. Where meaning cannot be determined, the uncertainty shall remain explicit and the
   Aperture shall remain open."

It consolidates, in one frame, provisions already in the record:
  Core L-424 (a hash establishes exact textual identity only), L-425 (Central Claim Alignment: PRESERVED, MODIFIED
  in modal force, scope, polarity or relation, REPLACED; a CONSTRAINT CONFLICT disclosed), Step 14.1 (when no
  faithful answer exists, say so), Companion 214.7 ("Translation moves frames, not words, and reports every loss"),
  Companion 35.3 (translation and structural fidelity) and Core L-567 (three layers of the trace).

A FIDELITY frame (Tier 2 notation, one FIELD: value per line, closed by the Aperture mark OMEGA):
  SOURCE            the original expression, verbatim
  RENDERING         the transformed expression
  DIMENSIONS        the six the principle names; each is PRESERVED, CHANGED or LOST:
                    MEANING, RELATIONSHIPS, CONDITIONS, MODALITY, STATUS, INTENTION
  ALIGNMENT         PRESERVED | MODIFIED: one or more of MODAL FORCE, SCOPE, POLARITY, RELATION | REPLACED | UNRESOLVED
  AUTH-MATHEMATICAL PASS RECEIPT: x | FAIL | NOT VERIFIED | NOT APPLICABLE
  AUTH-SEMANTIC     the same values; a PASS needs a REVIEW receipt, never a hash or a recomputation
  AUTH-EMPIRICAL    the same values; a PASS needs an EVIDENCE receipt
  AUTH-OPERATIONAL  the same values; a PASS needs an EXECUTION receipt
  APERTURE          OPEN | CLOSED
Run: python3 claude_cb752_fidelity_frame.py   (standard library; finds tools/osl.py upward from this file)
"""
import os
import re
import sys

DIMS = ('MEANING', 'RELATIONSHIPS', 'CONDITIONS', 'MODALITY', 'STATUS', 'INTENTION')
STATES = ('PRESERVED', 'CHANGED', 'LOST')
MOD = ('MODAL FORCE', 'SCOPE', 'POLARITY', 'RELATION')
AUTH = {'AUTH-MATHEMATICAL': 'RECOMPUTE', 'AUTH-SEMANTIC': 'REVIEW', 'AUTH-EMPIRICAL': 'EVIDENCE', 'AUTH-OPERATIONAL': 'EXECUTION'}
VALUES = ('PASS', 'FAIL', 'NOT VERIFIED', 'NOT APPLICABLE')


def parse(text):
    F = {}
    for line in text.strip().split('\n'):
        line = line.strip()
        if line == 'OMEGA':
            F['OMEGA'] = True
            continue
        k, _, v = line.partition(':')
        F[k.strip()] = v.strip()
    return F


def validate(F):
    P = []
    if not F.get('OMEGA'):
        P.append('no Aperture mark')
    for k in ('SOURCE', 'RENDERING', 'DIMENSIONS', 'ALIGNMENT', 'APERTURE') + tuple(AUTH):
        if not F.get(k):
            P.append('missing ' + k)
    dims = dict(re.findall(r'([A-Z]+)=([A-Z]+)', F.get('DIMENSIONS', '')))
    for d in DIMS:   # what it preserves, changes and cannot preserve: all six declared
        if dims.get(d) not in STATES:
            P.append('dimension %s not declared PRESERVED, CHANGED or LOST' % d)
    al = F.get('ALIGNMENT', '')
    if al.startswith('MODIFIED'):
        named = [m for m in MOD if m in al]
        if not named:
            P.append('MODIFIED names no dimension of L-425 (modal force, scope, polarity, relation)')
    elif al not in ('PRESERVED', 'REPLACED', 'UNRESOLVED'):
        P.append('ALIGNMENT %r is not one of L-425' % al)
    # alignment must agree with the declared dimensions
    if al == 'PRESERVED' and any(dims.get(d) != 'PRESERVED' for d in ('MEANING', 'RELATIONSHIPS', 'MODALITY', 'STATUS')):
        P.append('PRESERVED alignment with a changed or lost core dimension')
    if al.startswith('MODIFIED') and 'MODAL FORCE' in al and dims.get('MODALITY') == 'PRESERVED':
        P.append('a change of modal force declared while MODALITY is PRESERVED')
    for k, receipt in AUTH.items():   # four channels, each with its own kind of receipt
        v = F.get(k, '')
        base = next((x for x in VALUES if v.startswith(x)), None)
        if base is None:
            P.append('%s value %r' % (k, v))
            continue
        if base == 'PASS':
            m = re.search(r'RECEIPT:\s*([A-Z]+)\b', v)
            if not m or m.group(1) != receipt:
                P.append('%s PASS needs a %s receipt' % (k, receipt))
            if k == 'AUTH-SEMANTIC' and re.search(r'\b(HASH|SHA-?256|RECOMPUTE)\b', v):
                P.append('a hash or recomputation cannot authenticate meaning (L-424)')
    if al == 'UNRESOLVED':   # where meaning cannot be determined
        if F.get('APERTURE') != 'OPEN':
            P.append('UNRESOLVED meaning with the Aperture closed')
        if F.get('AUTH-SEMANTIC', '').startswith('PASS'):
            P.append('UNRESOLVED meaning cannot pass semantic authentication')
    if any(dims.get(d) == 'LOST' for d in DIMS) and al == 'PRESERVED':
        P.append('a loss reported under PRESERVED')
    return P


res = []


def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))


GOOD = '''SOURCE: The structure requires a return after twenty-four steps.
RENDERING: Die Struktur verlangt eine Rueckkehr nach vierundzwanzig Schritten.
DIMENSIONS: MEANING=PRESERVED RELATIONSHIPS=PRESERVED CONDITIONS=PRESERVED MODALITY=PRESERVED STATUS=PRESERVED INTENTION=PRESERVED
ALIGNMENT: PRESERVED
AUTH-MATHEMATICAL: PASS RECEIPT: RECOMPUTE python3 tools/osl.py --say "P0 N"
AUTH-SEMANTIC: PASS RECEIPT: REVIEW back-translation by an independent translator (Companion 35.3)
AUTH-EMPIRICAL: NOT APPLICABLE
AUTH-OPERATIONAL: NOT APPLICABLE
APERTURE: CLOSED
OMEGA'''
check('a faithful translation with separate receipts passes', not validate(parse(GOOD)), validate(parse(GOOD)))
SOFT = GOOD.replace('verlangt', 'profitiert oft von').replace('ALIGNMENT: PRESERVED', 'ALIGNMENT: MODIFIED: MODAL FORCE').replace(
    'MODALITY=PRESERVED', 'MODALITY=CHANGED').replace('MEANING=PRESERVED', 'MEANING=CHANGED')
check('"requires" -> "often benefits from" declared as MODIFIED: MODAL FORCE passes', not validate(parse(SOFT)), validate(parse(SOFT)))
cases = [
    ('a softening hidden under PRESERVED fails', SOFT.replace('ALIGNMENT: MODIFIED: MODAL FORCE', 'ALIGNMENT: PRESERVED')),
    ('MODIFIED without its dimension fails', SOFT.replace('MODIFIED: MODAL FORCE', 'MODIFIED')),
    ('a change of modal force with MODALITY PRESERVED fails', SOFT.replace('MODALITY=CHANGED', 'MODALITY=PRESERVED')),
    ('an undeclared dimension fails', GOOD.replace(' INTENTION=PRESERVED', '')),
    ('semantic PASS on a hash fails (L-424)', GOOD.replace('REVIEW back-translation by an independent translator (Companion 35.3)', 'REVIEW SHA-256 of both texts match')),
    ('semantic PASS on a recomputation receipt fails', GOOD.replace('RECEIPT: REVIEW back-translation', 'RECEIPT: RECOMPUTE back-translation')),
    ('mathematical PASS without a receipt fails', GOOD.replace('AUTH-MATHEMATICAL: PASS RECEIPT: RECOMPUTE python3 tools/osl.py --say "P0 N"', 'AUTH-MATHEMATICAL: PASS')),
    ('empirical PASS on a review receipt fails', GOOD.replace('AUTH-EMPIRICAL: NOT APPLICABLE', 'AUTH-EMPIRICAL: PASS RECEIPT: REVIEW the panel agreed')),
    ('UNRESOLVED meaning with the Aperture closed fails', GOOD.replace('ALIGNMENT: PRESERVED', 'ALIGNMENT: UNRESOLVED').replace(
        'AUTH-SEMANTIC: PASS RECEIPT: REVIEW back-translation by an independent translator (Companion 35.3)', 'AUTH-SEMANTIC: NOT VERIFIED')),
    ('UNRESOLVED meaning with semantic PASS fails', GOOD.replace('ALIGNMENT: PRESERVED', 'ALIGNMENT: UNRESOLVED').replace('APERTURE: CLOSED', 'APERTURE: OPEN')),
    ('a LOST dimension under PRESERVED fails', GOOD.replace('INTENTION=PRESERVED', 'INTENTION=LOST')),
    ('no Aperture mark fails', GOOD.replace('\nOMEGA', '')),
]
for name, t in cases:
    check(name, bool(validate(parse(t))), validate(parse(t))[:1])
UNRES = GOOD.replace('ALIGNMENT: PRESERVED', 'ALIGNMENT: UNRESOLVED').replace('APERTURE: CLOSED', 'APERTURE: OPEN').replace(
    'AUTH-SEMANTIC: PASS RECEIPT: REVIEW back-translation by an independent translator (Companion 35.3)', 'AUTH-SEMANTIC: NOT VERIFIED').replace(
    'MEANING=PRESERVED', 'MEANING=LOST')
check('UNRESOLVED meaning, Aperture OPEN, semantic NOT VERIFIED passes (uncertainty kept explicit)', not validate(parse(UNRES)), validate(parse(UNRES)))

# ---- the mathematical channel, exact: OmegaSL transmission detects every single substitution (Companion 214.6) ----
d = os.path.dirname(os.path.abspath(__file__))
while d != os.path.dirname(d) and not os.path.exists(os.path.join(d, 'tools', 'osl.py')):
    d = os.path.dirname(d)
sys.path.insert(0, os.path.join(d, 'tools'))
import osl  # noqa: E402
stmt = 'P5 Y = P10 EXACT . OMEGA'
toks, chk = osl.encode(stmt)
marks = toks.replace(' ', '') + chk
caught = total = raised = 0
for i in range(len(marks)):              # every position, the four check marks included
    for c in '012':
        if c == marks[i]:
            continue
        total += 1
        try:
            out, ok = osl.decode(marks[:i] + c + marks[i + 1:])
        except (IndexError, KeyError, ValueError):
            raised += 1; caught += 1     # rejected, but by an exception: the decoder does not fail closed
            continue
        caught += (not ok) or out != stmt.split()
check('transmission: every one of the %d single-mark substitutions of "%s" is detected' % (total, stmt),
      caught == total, '%d of %d detected; %d of them by an exception in osl.decode' % (caught, total, raised))
print('FINDING osl.decode raises on %d of %d corrupted inputs instead of returning ok=False (fail-closed repair proposed, CB-752)' % (raised, total))
out, ok = osl.decode(marks)
check('transmission: the unaltered statement decodes exactly and passes the law check', ok and out == stmt.split())
check('the arithmetic of the statement: Yang of P5 is P10 (osl.OPS)', osl.OPS['Y'](osl.P[5]) == osl.P[10])
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
