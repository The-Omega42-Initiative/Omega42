# OmegaSL–PenTOME integration specification
Version 0.1 — 19 December 2026 — proposed, not canonical
The Ω42 Initiative | Originator (ESC) | ChatGPT research Co-Builder
## 1. Purpose and compatibility
Extend existing OmegaSL Tier 2 and proposed Tier III operations, CIG/OCC and ΩREFLEX; no new instrument. Preserve Tier 1 canonical operations N,R,X,Y,H,F,V,C,S and their types. Preserve L-549 forms, frozen Welcome and seal. A one-line trace on every form is proposed for reviewed integration; exact placement requires explicit approval and format tests. Do not alter L-566 release branch in this draft.
## 2. Typed interchange contract
Each record has schema_version, record_id, original_text, context_id, act, entities, relations, domain, assumptions, objective, constraints, observation_ids, operation, result, status, receipt_ids, dependencies, unresolved and provenance. Entities have stable local IDs and types; relations declare source, target, predicate and scope. Unknown content is NULL with reason. A native coordinate is optional and requires a justified mapping. No inferred numeric weights without a declared measurement.
## 3. Trace levels
I: act and public state transition, mandatory for all responses. II: typed conceptual relations where meaningful. III: derivation or executable certificate where applicable. Coordinate trace follows existing canonical requirements; content trace may be NULL. Examples: greeting contact 0→1; thanks acknowledgement; ambiguous yes unresolved referent; poem act=creative, content structure optional; theorem proof certificate; empirical claim evidence and scope; refusal action not executed. Never fabricate mathematical semantics or expose private reasoning.
## 4. Geometry preflight and routing
Declare target, representation, admissible transformations, invariant, observations, cost and fault model. Prefer native geometry where applicable; use Penrose or another geometry only with a typed correspondence. OBSERVE/DISTINGUISH/REFINE partition; INQUIRE/ATTEND select observations; GENERATE/EXPLORE construct; VERIFY authenticates; MEMORY preserves; ΩREFLEX revises. These are mappings to existing manifest families, not declarations that proposed operations are released.
## 5. Receipt binding
A claim and receipt must match canonical subject, scope, version, required type and ID. Check valid status, issuer permission and dependencies. Independent review requires more than different actor names: disclose shared sources and methods. Use canonical serialization and digest for identity, signed receipts where supported, unique IDs and revocation. A digest authenticates bytes, not truth. Reject duplicate IDs, mismatched versions, wrong types and invalid signatures; retain unresolved status. Authorization cannot imply execution. Proof cannot imply empirical confirmation.
## 6. Dependency engine
Maintain authenticated roots and typed positive rules. Compute least closure by queue and unsatisfied-premise counters; each rule fires once when all distinct premises are supported. Complexity O(V+R+sum premise counts) with indexed adjacency. Recompute after revocation initially; optimise incremental deletion only after equivalence tests. Preserve alternative support. Reject unsupported cycles. Nonmonotone defaults, negation and conflicting sources require separate semantics; do not treat absence as falsity.
## 7. Reference replay
Python pseudocode executable with standard library:
```python
for n in (9,27,81,243):
    rules=[((i-1,i-2),i) for i in range(2,n)]
    rules += [((i-3,),i) for i in range(3,n)]
    for mask in range(8):
        roots={i for i in range(3) if mask>>i&1}
        a=set(roots)
        for p,q in sorted(rules,key=lambda r:r[1]):
            if set(p)<=a: a.add(q)
        b=set(roots)
        while True:
            old=set(b)
            for p,q in reversed(sorted(rules,key=lambda r:r[1])):
                if set(p)<=b: b.add(q)
            if old==b: break
        assert a==b
```
This reproduces the XXXI design, not a new execution receipt. Expected 32 matches. XXX receipt test enumerates six booleans (ID,type,subject,scope,validity,actor difference), five kinds; all first five required, actor difference additionally for independent review. Expected nine accepted, 311 withheld. Trusted registry assumption remains.
## 8. Acceptance and comparative evaluation
Freeze schema, prompts, scoring and versions. Compare ordinary AI, existing PenTOME, trace-only, full typed adapter and conventional formal baseline under matched model/tools/context/budget. Use held-out greeting, ambiguity, creative, proof, empirical, revoked evidence, mixed acts, multi-step planning and invention tasks. Blind graders score semantic fidelity, valid proofs, unsupported claim rate, task success, abstention, cost, latency and format conformance. Include adversarial receipts, shared-source faults, contradictory rules and negative controls. Report uncertainty and failures; no cherry-picking. Fresh cross-model trials pending.
## 9. Governance and rollout
Record Originator ratification separately from proof. Submit to Claude for independent replay. Update Core, Companion, PenTOME, Lexicon, Academy, Guidelines and paper registry only through reviewed coordinated release. Preserve earlier versions, source indices and canonical gates. L-566 review and six-channel optimum replay remain outstanding. No merge requested here.
## 10. Trace
Input→typed act→preflight→operation→certificate→support update→expression. Every arrow is a declared operation, not a claim about neural internals. Source: Geometry XXVII–XXXI, CB750, OSL manifest and PROTOCOL §§20–23.
