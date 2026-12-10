# Omega42 comparative trial — execution runbook v0.2

Research pilot, 8 December 2026. Use with COMPARATIVE_TRIAL.md, CB-199. No observed outcome yet. All five questions are already public; treat this set as a development set, not an unseen holdout.

## Coordinator: before generation

Pin model/version and exact Core, Companion, TOME, instruments and canonical-reference revision; save artifact digests. Use a fresh context for every condition/question, with memory and cross-route exposure disabled if possible; document what cannot be controlled. Preregister total input/output/tool budgets (including both branches of integrated navigation), and record actual consumption if available. A separate unconstrained-resource trial may be run, but must not be pooled with the matched-budget trial. Do not supply mathematical answer keys, other responses, or judge scores to generation sessions. Use one attempt per cell; preserve failures and missing executions. Do not quietly substitute a new response. For each question run all four conditions separately. The integrated condition uses separately frozen Core and TOME subrecords, with their costs included in its budget, then reconciles supported claims. No separate model execution is available in the current ChatGPT session.

## Common prompt for all four conditions

Answer the exact question below. Provide Answer (150–250 words), Takeaway (one or two sentences), Extended Resonance Essay (300–500 words), and a separate evidence appendix containing actual derivations, tool execution status, limitations and sources where applicable. Distinguish assumptions, mathematical results, analogies and empirical claims. Do not invent execution or scores. Use the same predeclared resource limits. Preserve the question verbatim. If the required condition cannot be executed, state the precise limitation; do not pass off another condition as this one.

## Condition-specific instructions (supply only the assigned one)

- Ordinary: use standard reasoning and permitted general computational tools, no Omega42 material or special navigation protocol.
- Core: attach the pinned complete Core and Companion, use applicable reference script and canonical conformance checks, and follow the canonical navigation procedure. Retain required protocol output and extract the three common sections without editing.
- TOME: attach the pinned TOME and applicable instruments, use its mathematical exploration procedure without running the full Core route. Record actual instrument use and limitations.
- Integrated: run and freeze the Core and TOME routes separately inside the declared total resource budget; reconcile their claims, preserve disagreement and missing evidence; produce the three common sections. Record subrecord digests and actual cross-exposure. If either route cannot be executed, label incomplete; do not count as a complete integrated condition.

## Five exact questions

1. Can an observation conceal incomplete orientation?
2. Does local coherence guarantee global coherence?
3. Does an invariant determine the underlying state?
4. What is the relationship between consciousness and existence?
5. How are consciousness and existence related?

## Record and adjudicate

Complete records-template.json (20 cells) with real text and provenance. The template is deliberately blank; do not fill unexecuted cells with invented text. Preserve evidence appendices and full original navigation artifacts by immutable references in provenance. Only a complete matched dataset may enter the current executable pipeline. Retain incomplete cells separately with reason and predeclared exclusion policy; do not claim an effect on incomplete data. A coordinator checks provenance, budget adherence, and execution manually; nonempty provenance alone is not authentication. Judge appropriate answers to the question, not agreement with a preferred metaphysical conclusion or inclusion of an Omega42-specific example. Supply CB-199 judge rubric separately after generation. Answer keys are optional examples of correct mathematics, not required phrases.

Run from the directory containing omega_trial.py and omega_trial_integrity.py:

```
python -I omega_trial_integrity.py prepare records.json trial-out
```

Keep PRIVATE.json secret, in restricted storage (the command writes it in the same folder for convenience, not as an access-control mechanism). Before judging, send public.json, scores-template.json and commitment.json only to the judge and a trusted custodian. Retain the original commitment independently. Judges complete ratings and reasons and may note suspected route identity separately; keep full raw scores. For each judge, before unblinding:

```
python -I omega_trial_integrity.py seal trial-out/public.json scores.json score-commitment.json
```

Deposit the score commitment with the custodian before revealing the private mapping. Once all judges are sealed, use the independently retained commitments, not replacements supplied after disclosure:

```
python -I omega_trial_integrity.py reveal trial-out/public.json trial-out/PRIVATE.json trial-out/commitment.json scores.json score-commitment.json differences.json
```

Report actual paired differences by question/section/dimension, critical errors, resource costs and possible unblinding. Five questions do not establish general superiority. Do not publish a real private key, seed or unpublished participant data in the research mailbox before the evaluation is sealed. Cryptographic commitments are tamper-evidence only when retained independently; they do not authenticate people or guarantee blinding.
