"""CB-913: the ledger corrections and decision records authorized by the Originator on 27 December 2026.

    python3 records/cobuilder/cb913/ledger_corrections.py        applies them to records/cobuilder/ledger.json and
                                                                 records/cobuilder/cb912/reconciliation_items.json
Every change keeps the item's claim and evidence unchanged and appends to its note the old status, the new status, the date,
this record and the Originator's words. No item is deleted and no claim is rewritten. Idempotent: a note already carrying
the CB-913 marker is not changed twice.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
LED = os.path.join(HERE, '..', 'ledger.json'); ITEMS = os.path.join(HERE, '..', 'cb912', 'reconciliation_items.json')
AUTH_A = ("the Originator's authorization of 27 December 2026: 'You are authorized to correct the ledger status of the 30 matters already "
          "decided. Preserve their original decision dates, wording and evidence.'")
SRC = {  # group A: the decision on record (CB-912 decision register, group A)
 'CB-020': 'applied at the Originator\'s direction, 25 November 2026', 'CB-089': 'Core line ratified and applied (CB-091)',
 'CB-120': 'approved 5 December 2026', 'CB-121': 'approved 5 December 2026', 'CB-122': 'directed by the Originator 26 November 2026; live',
 'CB-155': 'a record of a certificate action; closed (CERT-0011 later withdrawn for CERT-0012 in PR #100)', 'CB-166': 'ratified 6 December 2026',
 'CB-172': 'published at the Originator\'s approval, 6 December 2026 (CB-174)', 'CB-174': 'published at the Originator\'s approval, 6 December 2026',
 'CB-176': 'the Originator\'s approval; merged', 'CB-183': 'ratified 7 December 2026', 'CB-185': 'merged (PR #28)',
 'CB-246': 'ratified 9 December 2026', 'CB-247': 'ratified 9 December 2026', 'CB-248': 'ratified 9 December 2026', 'CB-249': 'ratified 9 December 2026',
 'CB-250': 'ratified 9 December 2026', 'CB-251': 'ratified 9 December 2026', 'CB-319': 'ratified; merged (PR #43)', 'CB-355': 'ratified (CB-353)',
 'CB-399': 'ratified; merged (PR #63)', 'CB-632': 'merged with the Originator\'s approval (PR #71, #72)', 'CB-680': "'All ratified. Please proceed.' (17 December 2026)",
 'CB-682': "'All ratified. Please proceed.' (17 December 2026)", 'CB-739': 'ratified 19 December 2026', 'CB-742': 'ratified 19 December 2026; delivered as PR #81',
 'CB-743': 'ratified 19 December 2026; merged (PR #81)', 'CB-749': 'ratified 19 December 2026', 'CB-909': 'settled by PR #102 (merged) and the Originator\'s approval of 26 December 2026',
 'CB-910': 'the direction ratified; the constitutional integration approved 26 December 2026',
}
DONE_KEEP = {'CB-155'}   # a record, not a decision: stays DONE
DEC = {  # the 27 decisions, verbatim from the Originator's directive of 27 December 2026; (new status or None, words)
 'CB-025': (None, 'Retain all five services within software-only research scope. No collection of personal data, payment processing, clinical deployment or human-subject research without the appropriate independent reviews and my further authorization.'),
 'CB-085': ('RATIFIED', 'approve shared-branch overwrite protection and appropriate repository safeguards.'),
 'CB-368': (None, 'consolidate into the external AI access protocol.'),
 'CB-402': (None, 'close after confirming complete delivery.'),
 'CB-422': (None, 'retain the ratified principle and independently verify the format.'),
 'CB-426': (None, 'defer until CB-422 is verified.'),
 'CB-444': ('RATIFIED', 'approve the title Originator and Founding Research Director.'),
 'CB-610': (None, 'consolidate Vision and Constitution alignment.'), 'CB-611': (None, 'consolidate Vision and Constitution alignment.'),
 'CB-625': (None, 'reconcile obsolete website work and submit the ΩMEDIA charter for separate review.'),
 'CB-741': (None, 'reconcile obsolete website work and submit the ΩMEDIA charter for separate review.'),
 'CB-107': (None, 'prepare one consistent canonical Welcome across all distributions, coordinated with the identity package.'),
 'CB-184': ('OVERRIDDEN', 'retain the existing syllable-counting rule.'),
 'CB-736': ('RATIFIED', 'close with its ratification receipt.'),
 'CB-750': ('RATIFIED', 'retain the Universal Mathematical Trace Principle. Every substantive navigation must include a mathematical trace.'),
 'CB-823': (None, 'close after verified deployment of PR #103.'),
 'CB-902': (None, 'prepare the final-number correction with its complete coordinate-impact assessment.'),
 'CB-104': (None, 'submit the current P0108 unification gates for final review and adoption.'),
 'CB-163': (None, 'prioritize final independent verification and promotion to the findings register.'),
 'CB-809': (None, "obtain ChatGPT's independent recomputation before ratification."),
 'CB-880': (None, 'retain r = 4 as the provisional working model, while continuing the investigation of r = 6 and higher degrees. Do not establish a foundational selection before the mathematical evidence warrants it.'),
 'CB-169': ('RATIFIED', 'approve the trial design corrections.'),
 'CB-345': (None, 'coordinate the PenTOME qualification trial with the summary-kernel qualification programme.'),
}
for k in ('CB-026', 'CB-027', 'CB-038', 'CB-039'):
    DEC[k] = DEC['CB-025']
B = 'CB-160 CB-161 CB-296 CB-373 CB-409 CB-410 CB-411 CB-432 CB-435 CB-443 CB-452 CB-454 CB-459 CB-460 CB-462 CB-464 CB-466 CB-467 CB-468 CB-469 CB-472 CB-473 CB-474 CB-475 CB-476 CB-514 CB-566 CB-567 CB-658 CB-729 CB-734'.split()
MARK = 'CB-913'
d = json.load(open(LED, encoding='utf-8')); I = {e['id']: e for e in d['items']}
assert len(SRC) == 30 and len(DEC) == 27 and len(B) == 31
n_a = n_d = 0
for i, src in SRC.items():
    e = I[i]
    if MARK in (e.get('note') or ''):
        continue
    old = e.get('status'); new = old if i in DONE_KEEP else 'RATIFIED'
    e['status'] = new
    e['note'] = (e.get('note') or '') + ' | %s, 27 December 2026: status %s, under %s; the decision on record: %s.' % (
        MARK, ("corrected from '%s' to '%s'" % (old, new)) if new != old else "kept as '%s' (closed)" % old, AUTH_A, src)
    n_a += 1
for i, (new, words) in DEC.items():
    e = I[i]
    if MARK in (e.get('note') or ''):
        continue
    old = e.get('status')
    if new:
        e['status'] = new
    e['note'] = (e.get('note') or '') + " | %s, 27 December 2026: the Originator's decision, verbatim: '%s'%s" % (
        MARK, words, (" Status changed from '%s' to '%s'." % (old, new)) if new else ' Status unchanged until the decision is carried out.')
    n_d += 1
json.dump(d, open(LED, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
open(LED, 'a').write('\n')
R = json.load(open(ITEMS, encoding='utf-8')); RI = {it['id']: it for it in R['ledger_items']}
n_b = 0
for i in B:
    it = RI.get(i)
    if it is None or any(w.get('cb') == MARK for w in it['worked']):
        continue
    it['fields']['verification'] = 'QUEUED FOR INDEPENDENT VERIFICATION'
    it['fields']['ratification'] = 'DIRECTION APPROVED (an authorization to investigate, not a ratification of results)'
    it['worked'].append({'cb': MARK, 'date': '2026-12-27', 'action': 'moved to the verification queue (P5) on the Originator\'s instruction of 27 December 2026'})
    n_b += 1
for i in list(SRC) + list(DEC):
    it = RI.get(i)
    if it is None or any(w.get('cb') == MARK for w in it['worked']):
        continue
    it['fields']['ratification'] = 'RATIFIED' if I[i]['status'] == 'RATIFIED' else ('DECISION RECORDED' if i in DEC else it['fields']['ratification'])
    it['ledger_status'] = I[i]['status']
    it['worked'].append({'cb': MARK, 'date': '2026-12-27', 'action': 'ledger corrected or decision recorded (see the ledger note)'})
json.dump(R, open(ITEMS, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('CB-913 ledger: group A %d corrected; %d decisions recorded; group B %d queued' % (n_a, n_d, n_b))

# Priority P1 (CB-913 PENTOME_INTEGRATION_PROPOSAL section 4): integration field and class, by the content found on main
P1 = {
 'integrated': {'CB-157': 'L-511 in the Core', 'CB-365': 'deployed by CB-368', 'CB-461': 'Active Mathematical Discovery in the unified PenTOME',
                'CB-479': 'the Exoskeleton name in the unified PenTOME', 'CB-706': 'ΩRNP in the Core and the unified PenTOME', 'CB-709': 'immediate assimilation in the unified PenTOME',
                'CB-727': 'PR #78 merged', 'CB-737': 'Extended Navigation in the Core and the unified PenTOME'},
 'superseded': {'CB-214': 'the unified PenTOME build of 23 December 2026 (CB-770, PR #91)', 'CB-215': 'the unified PenTOME build of 23 December 2026 (CB-770, PR #91)'},
 'workflow': ['CB-498', 'CB-516', 'CB-016'],
 'module': ['CB-659', 'CB-661', 'CB-671', 'CB-673', 'CB-674', 'CB-675', 'CB-677', 'CB-679', 'CB-681', 'CB-707'],
 'unrelated': ['CB-025', 'CB-026', 'CB-036', 'CB-122', 'CB-150', 'CB-177', 'CB-186', 'CB-190', 'CB-248', 'CB-539', 'CB-616', 'CB-621'],
}
R = json.load(open(ITEMS, encoding='utf-8')); RI = {it['id']: it for it in R['ledger_items']}
n = 0
for kind, ids in P1.items():
    for i in (ids if isinstance(ids, list) else ids.keys()):
        it = RI.get(i)
        if it is None or any(w.get('cb') == MARK and w.get('p1') for w in it['worked']):
            continue
        if kind == 'integrated':
            it['fields']['integration'] = 'ON MAIN BY CONTENT (%s)' % ids[i]
        elif kind == 'superseded':
            it['disposition_candidate'] = 'SUPERSEDED by %s; provenance kept in the Archive' % ids[i]
        elif kind == 'module':
            it['p1_class'] = 'MODULE CANDIDATE (CB-913 PENTOME_INTEGRATION_PROPOSAL)'
        elif kind == 'workflow':
            it['p1_class'] = 'WORKFLOW, examined (CB-913 PENTOME_INTEGRATION_PROPOSAL section 4)'
        else:
            it['classes'] = [c for c in it['classes'] if c != 'P1']
            it['p1_class'] = 'RECLASSIFIED: not PenTOME (CB-913)'
        it['worked'].append({'cb': MARK, 'date': '2026-12-27', 'p1': kind, 'action': 'P1 triage applied'})
        n += 1
json.dump(R, open(ITEMS, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('CB-913 P1 triage applied to %d items' % n)
