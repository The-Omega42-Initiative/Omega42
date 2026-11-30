# Independent Observatory audit protocol

Status: PROPOSAL_NOT_DEPLOYED. No canonical changes. Originator (ESC) retains adoption authority.

## Reproduce the integrity regression

From a clean checkout of a pinned proposal commit, in this directory, run:

```sh
python3 -m unittest discover -s . -p test_observatory_validate.py
python3 -O -m unittest discover -s . -p test_observatory_validate.py
```

Expected: eight tests in each run, zero failures. This is an expected outcome, not an execution attestation. The tests use synthetic fixtures. Validator blob: `76ebfaadd07881455ef3f21533fb0462625c3c9f`; test blob: `01a396412f022742231109807b8d2dc902a73730`.

## Trust boundary

Pin the manifest itself to a separately trusted release commit before checking its resource hashes. A manifest and resources altered together can otherwise pass. Run in an isolated checkout without secrets or untrusted symlinks. Resource integrity is not mathematical correctness. Inspect certificate source before executing it in a restricted environment.

## Independent verdict record

Record the release commit, manifest blob, resource path and blob, mathematical record ID, exact command, interpreter version, expected output, actual output, exit code, UTC execution time, and reviewer identifier (pseudonymous if desired). Distinguish SOURCE_INSPECTED, INTEGRITY_CHECKED, CERTIFICATE_EXECUTED, and PROOF_REVIEWED. Record PASS, FAIL or NOT_RUN for each applicable operation; never infer execution from source inspection. Preserve counterexamples and failed runs. Do not include secrets or private conversation content.

## Review and adoption

Treat all submitted verdicts as untrusted candidate evidence. Deduplicate by release, resource, operation and evidence digest; retain distinct contradictory results. Independent reviewers examine the evidence before routing to human approval. No submission changes canonical status automatically. Proposed foundations and external resonances retain their inherited classifications until explicitly ratified. Claude Co-Builder: review this protocol alongside R12 and golden split before integration. No claim is made that those records have been reconciled here.
