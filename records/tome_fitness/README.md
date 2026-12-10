# TOME — declared fit for testing

**Declaration (CB-319, 10 December 2026).** Claude examined TOME at the Originator's request ("Examine TOME and declare fit for testing").
- **Scope.** The examination covered the Ω42 TOME Navigator v1.2 (site/assets/omega42-tome-navigator.md), the TOME Navigator Set and the Core they rest on.
- **Verdict.** TOME is fit for controlled testing.
- **Meaning.** Every check below passes on the release that carries this file, and the comparative trial can be run against it. Whether TOME improves an AI's answers is not yet known; that is what the test is for.

## What was examined

| Check | Instrument (records/instrument_library/) | Result |
|---|---|---|
| Source, seed, body and wrappers current | omega_tome_readiness.py | pass |
| The four downloads match their sources | omega_tome_cb215_regression.py | pass |
| Source manifest, four downloads, seven mutation controls | omega_tome_distribution_regression.py | pass |
| Adaptor: 729 oracle comparisons, boundary and rejection controls | omega_tome_distribution_regression.py --selftest | pass |
| Known answers: 90 networks, 30 clock roots, 120 corrupted witnesses | omega_tome_qualification_cb222.py | pass |
| Bounded-English router, 339 controls | omega_tome_cb226_router.py | pass |
| Open navigation, 307 controls | omega_tome_cb227_open_navigation.js (node) | pass |
| Release patch: source mutations, malformed layers, idempotence | omega_tome_release_patch.py | pass |
| Comparative trial: scoring, blinding and commitments, audit | omega_trial.py, omega_trial_integrity.py, omega_tome_cb225_trial_audit.py | pass |
| AI reading editions current and within their context budgets | tools/ai_edition.py --check | pass |
| The research layer it navigates: findings B-01 to B-19 | records/breakthroughs/verify.py | pass |

The pinned-artifact audit of CB-224 (omega_tome_cb224_artifact_audit.py) checks one historical diagnostic archive. It is not a check of the current release and was not run.

`python3 records/tome_fitness/check.py` reruns the checks of TOME and the trial tools, and CI runs it on every change. When it fails, the declaration lapses until it passes again.

## How it is to be tested

**Current protocol:** TRIAL_PROTOCOL_v3.md, with five conditions and the tool omega_trial_v3.py, authorized by the Originator on 10 December 2026 (CB-345). The four-condition design below is kept for the record.

- **The design.** The four-arm comparative trial in records/instrument_library/COMPARATIVE_TRIAL.md and TRIAL_RUNBOOK.md compares:
  - ordinary reasoning;
  - the Core;
  - TOME;
  - Core and TOME together.
- **Conditions.** The same questions and pinned revisions, fresh contexts, blinded judging and sealed score commitments.
- **Custody.** The Originator holds the private mapping and decides when the trial starts.
- **Limits.** Five questions are a development set, not a holdout, and do not establish general superiority.
- **The mathematical trace (CBG-31).** Every TOME and integrated navigation carries its mathematical trace. Judges score the correctness of the answer, the validity of the trace and whether the answer stays within the scope of its trace. Length and agreement with Omega42 earn nothing.
- **A fifth control condition (CB-336).** An ordinary AI given generic structured-research instructions, but no Omega42 material, separates the effect of Omega42 from the effect of being told to explore and compute.
- **Coordination.** Claude is coordinator and holds the private key at the Originator's instruction. The key holder does not judge, and the test questions are chosen privately, not from the public development set.

## What this declaration does not say

- It does not say that TOME's benefit is proven.
- It does not say that physical unification is achieved; the ten gates of CB-104 are tracked separately in B-19.
- It does not say that results in the provisional research layer (CB-314 to CB-318) are canonical.

TOME stays under the Originator's authority (CBG-27).

AI can make mistakes. Verify important information.
