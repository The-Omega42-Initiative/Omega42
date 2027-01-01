"""CB-946: independent challenge of ChatGPT's unified Navigator candidate (runtime/pentome_unified, review edition 1),
as asked in 6b5ab15f: scope changes, loss of alternatives, substitution after sealing, incomplete capability reporting,
and host behaviour on Welcome alone, default substantive questions, explicit Classic, conversation and missing execution.
Usage: python3 unified_challenge.py EXTRACTED_CANDIDATE_DIR"""
import sys, json
from pathlib import Path
root = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(root))
import navigator as n
res = []
def case(group, name, f, expect):
    """expect 'REFUSE' (ValueError) or a predicate on the value"""
    try:
        v = f(); got = 'ANSWERED'
        ok = (expect != 'REFUSE') and expect(v)
    except ValueError as e:
        v, got = str(e), 'REFUSED'; ok = expect == 'REFUSE'
    res.append((group, name, got, ok)); return v
q = 'What is the Human Condition?'
original = n.load(root / 'examples/Classic.txt')
pf = n.PF + ' TARGET: position | REPRESENTATION: 24-cycle | MAPS: translations | INVARIANT: relative offsets | OBSERVATIONS: wording | COST: one pass | FAULTS: count drift\n'
t = n.identify(original.replace('    n = (3, 18, 6)', pf + '    n = (3, 18, 6)', 1))
prior = n.seal(t, q); work = json.loads(n.load(root / 'example.json'))
# substitution after sealing
case('seal', 'one word of the Classic changed after the seal', lambda: n.compose(n.identify(t.replace('Human', 'Humane', 1)), prior, work), 'REFUSE')
case('seal', 'trailing text appended after the seal', lambda: n.compose(n.identify(t + 'Added later.\n'), prior, work), 'REFUSE')
case('seal', 'retained receipt altered (route)', lambda: n.compose(t, dict(prior, route='CLASSIC'), work), 'REFUSE')
case('seal', 'retained receipt for another question', lambda: n.compose(t, dict(prior, question=q + ' '), work), 'REFUSE')
case('seal', 'Classic without the preflight', lambda: n.seal(n.identify(original), q), 'REFUSE')
fin = case('seal', 'unchanged Classic, valid work', lambda: n.compose(t, prior, work), lambda v: n.MARK in v)
case('seal', 'an Extended record sealed again', lambda: n.seal(fin, q), 'REFUSE')
# missing execution and incomplete work
for k in ('investigation', 'comparison', 'difference', 'discovery', 'trace', 'conclusion'):
    case('work', 'missing ' + k, lambda k=k: n.compose(t, prior, {x: y for x, y in work.items() if x != k}), 'REFUSE')
case('work', 'status NOT RUN (no execution available)', lambda: n.compose(t, prior, dict(work, status='NOT RUN')), 'REFUSE')
case('work', 'NO JUSTIFIED MAPPING without NULL', lambda: n.compose(t, prior, dict(work, status='NO JUSTIFIED MAPPING')), 'REFUSE')
case('work', 'a second enrichment smuggled into a field', lambda: n.compose(t, prior, dict(work, discovery='x ======= PENTOME ENRICHMENT (L-565) =======')), 'REFUSE')
# PAIR: scope change and loss of alternatives
def pairq(m, a, time, x, u):
    return n.bridge.Question(m, a, x, time, u).ask()
q9 = pairq(9, 2, 4, 1, 9)      # modulo 9: three states remain
q3 = pairq(9, 2, 4, 1, 3)      # modulo 3: one answer
o9 = n.pair_response({'question': q9}); o3 = n.pair_response({'question': q3})
case('pair', 'modulo 9 keeps all three alternatives', lambda: o9['answer'], lambda v: all(s in v for s in ('(2, 2)', '(2, 5)', '(2, 8)')))
case('pair', 'modulo 3 answer is unique', lambda: o3['answer'], lambda v: 'only answer is (2, 2)' in v)
def accept(question, answer):
    if not n.bridge.verify(question, answer):
        raise ValueError('answer does not match the question')
    return True
case('pair', 'answer of the modulo 3 question given to the modulo 9 question (scope narrowed, alternatives lost)', lambda: accept(q9, o3['answer']), 'REFUSE')
case('pair', 'modulo 9 answer with one alternative removed', lambda: accept(q9, o9['answer'].replace(' or (2, 8)', '')), 'REFUSE')
case('pair', 'the correct modulo 9 answer', lambda: accept(q9, o9['answer']), lambda v: v)
case('pair', 'an unsupported paraphrase', lambda: n.pair_response({'question': 'Fibonacci mod 9: first number 2 then 1 four steps later, start mod 3?'}), 'REFUSE')
case('pair', 'modulus outside the grammar (mod 7)', lambda: n.fast_pair.pair(7, 2, 4, 1, 7), 'REFUSE')
# host behaviour the helper decides or does not decide
case('host', 'Welcome Navigator is refused as a question', lambda: n.plan('Welcome Navigator'), 'REFUSE')
case('host', 'Welcome Navigator with a period', lambda: n.plan('Welcome Navigator.'), 'REFUSE')
case('host', 'a social reply ("Thank you!") is not planned as a navigation', lambda: n.plan('Thank you!'), 'REFUSE')
case('host', 'an explicit Classic request keeps the instruction out of the verbatim question',
     lambda: n.plan('Classic Navigation: What is the Human Condition?'), lambda v: v['expected'] == 'CLASSIC' and v['question'] == q)
w = n.I.render(n.I.load(), 'Host', 'Org', '1 January 2027', 'SCRIPT-CAPABLE')
case('host', 'the Welcome is exact and alone', lambda: n.I.check(w, n.I.load()), lambda v: not v)
case('host', 'the Welcome with a readiness report appended is refused', lambda: n.I.check(w + '\nREADINESS: 27/27', n.I.load()), lambda v: bool(v))
groups = {}
for g, name, got, ok in res:
    groups.setdefault(g, [0, 0]); groups[g][0] += ok; groups[g][1] += 1
    print('%-5s %-4s %-8s %s' % (g, 'OK' if ok else 'GAP', got, name))
print({g: '%d of %d' % tuple(v) for g, v in groups.items()})
