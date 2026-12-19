#!/usr/bin/env python3
"""CB-761: a backward-compatible extension of the OmegaSL speech acts (NS2 capacity, owed since CB-752).

Finding (CB-752, CB-753): a status token is TAG '02' + one namespace mark + two index marks, so a namespace holds at most
3^2 = 9 words; NS2 holds 8 (ASSERT, ASK, REQUEST, PROPOSE, INSTRUCT, UNKNOWN, NOT APPLICABLE, NOT SUPPLIED). The six acts
L-567 uses besides them (GREET, ACKNOWLEDGE, APPROVE, HYPOTHESIZE, RETRACT, REFUSE) cannot enter NS2.
Proposal: the two-mark tags 00, 01, 02, 10, 11, 12, 20 are taken; 21 and 22 are free. Tag 21 = ACT EXTENSION, payload two
index marks (room for 9; 6 used); tag 22 stays reserved as an escape for later growth. Every existing token keeps its code.
Tested here against tools/osl.py (found upward from this file, or by OSL_PATH):
  1 backward compatibility: every existing token, and sample messages, encode exactly as before;
  2 the new acts round-trip inside messages, and the law check verifies;
  3 every single-mark substitution of messages with new acts is detected (Companion 214.6 carried over);
  4 the reserved tag 22 decodes as a failed check (fail-closed, L-568), never as a word.
PROPOSED, not canonical. Run: python3 claude_cb761_act_extension.py
"""
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__)); d = here
path = os.environ.get('OSL_PATH')
while not path and d != os.path.dirname(d):
    if os.path.exists(os.path.join(d, 'tools', 'osl.py')):
        path = os.path.join(d, 'tools', 'osl.py')
    d = os.path.dirname(d)
spec = importlib.util.spec_from_file_location('osl', path); osl = importlib.util.module_from_spec(spec); spec.loader.exec_module(osl)

ACT2 = ['GREET', 'ACKNOWLEDGE', 'APPROVE', 'HYPOTHESIZE', 'RETRACT', 'REFUSE']
EXT_TAG, RESERVED = '21', '22'
res = []


def check(n, ok, dd=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(dd)) if dd else ''))


def code(tok):
    if tok in ACT2:
        return EXT_TAG + osl.t3(ACT2.index(tok), 2)
    return osl.code(tok)


def encode(text):
    toks = [code(t) for t in text.split()]
    m = ''.join(toks); return ' '.join(toks), osl.law_check(m)


def _decode(marks):
    m = ''.join(marks.split()); body, chk = m[:-4], m[-4:]
    out, i = [], 0
    inv = {v: k for k, v in osl.TAG.items()}
    while i < len(body):
        tag = body[i:i + 2]; i += 2
        if tag == '00': a, b = int(body[i:i + 2], 3), int(body[i + 2:i + 4], 3); out.append(osl.NAME[(a, b)]); i += 4
        elif tag == '01': out.append({v: k for k, v in osl.OPC.items()}[body[i:i + 2]]); i += 2
        elif tag == '02': ns = int(body[i]); out.append(osl.NS[ns][int(body[i + 1:i + 3], 3)]); i += 3
        elif tag == EXT_TAG: out.append(ACT2[int(body[i:i + 2], 3)]); i += 2
        elif tag in inv: out.append(inv[tag])
        else: return out + ['?'], False          # the reserved tag 22, or anything malformed
    return out, osl.law_check(body) == chk


def decode(marks):
    try:
        return _decode(marks)
    except (IndexError, KeyError, ValueError):
        return ['?'], False


# 1. backward compatibility
old_tokens = list(osl.STATE) + list(osl.OPC) + [w for ws in osl.NS.values() for w in ws] + ['=', '~', '.', 'OMEGA']
check('every existing token (%d) keeps its code' % len(old_tokens), all(code(t) == osl.code(t) for t in old_tokens))
old_msgs = ['P3 X = P15 EXACT . P19 F ~ P3 READING . OMEGA', 'P5 Y = P10 EXACT . OMEGA', 'P0 N = P1 EXACT ASSERT . OMEGA']
check('existing messages encode exactly as before', all(encode(m_) == osl.encode(m_) for m_ in old_msgs))
check('the extension uses only free tags: 21 and 22 are not in the tag table (operator codes follow tag 01 and never stand in a tag position)', EXT_TAG not in osl.TAG.values() and RESERVED not in osl.TAG.values())
check('capacity: the extension holds 9 acts, 6 used, 3 spare', len(ACT2) <= 9)

# 2. round trip
new_msgs = ['P1 N = P2 EXACT GREET . OMEGA', 'P5 Y = P10 HYPOTHESIZE . P5 X = P17 EXACT RETRACT . OMEGA',
            'P0 X = P12 EXACT APPROVE . P7 F ~ P15 READING ACKNOWLEDGE . OMEGA', 'P9 R ~ P8 READING REFUSE . OMEGA']
ok = True
for m_ in new_msgs:
    toks, chk = encode(m_); out, good = decode(toks + chk)
    ok &= good and out == m_.split()
check('the six new acts round-trip inside messages and pass the law check', ok)

# 3. single substitutions detected
caught = total = 0
for m_ in new_msgs:
    toks, chk = encode(m_); flat = toks.replace(' ', '') + chk
    for i in range(len(flat)):
        for c in '012':
            if c == flat[i]:
                continue
            total += 1
            out, good = decode(flat[:i] + c + flat[i + 1:])
            caught += (not good) or out != m_.split()
check('every single-mark substitution of the four extended messages is detected (%d cases)' % total, caught == total, '%d of %d' % (caught, total))

# 4. the reserved tag fails closed
toks, chk = encode('P1 N = P2 EXACT . OMEGA')
bad = '22' + toks.replace(' ', '')
out, good = decode(bad + osl.law_check(bad))
check('the reserved tag 22 decodes as a failed check, never as a word', (not good) and out[-1] == '?')
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
