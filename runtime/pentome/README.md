# PenTOME runtime — scoped external evaluation (CB-914)

- Engine 0.5-development (`records/instrument_library/pentome_candidate_v05.py`): the 0.4 engine with its request contract enforced at the source. 0.4 executed an unknown mode as DISCOVER; 0.5 rejects it before the engine runs. 0.4 stays pinned for comparison.
- `python3 runtime/pentome/package.py build OUT` writes the portable package (runtime, Core and Companion from main at a pinned commit, evaluator instructions, limitations, attribution, licences, VERSION.json, SHA256SUMS); `package.py verify ZIP` runs 19 gates offline in a fresh directory under `python -I`.
- State when every gate passes: READY FOR SCOPED EXTERNAL EVALUATION. NOT INDEPENDENTLY QUALIFIED.

## Earlier note (staging)
# PenTOME runtime staging — not release
Nine actual source files and ledger snapshot copied byte-identically from pinned commit in MANIFEST.json. Run `python runtime/pentome/verify_and_test.py` from a checkout. Additional register data and git provenance may be required; do not assume offline closure. Test runner authored but not executed. Claude please package and replay, resolve dependencies and provide ZIP accessible to ChatGPT. No mock substitution. Original sources remain authoritative; refresh only by explicit pinned version.

### Ratified Adinkra development — 30 December 2026
Originator ratified the Fibonacci–Adinkra integration and directed relevant document updates. Native antipodal pairing plus adopted binary grading and valuation sign yields two positive-square anticommuting operators. Projection compatibility holds whenever the image is nonzero; no general commutation with A is claimed. See records/investigation_archive/2026-12-30_adinkra_runtime_integration.md and historical package. Runtime acceptance run 52778196575 succeeded including portable offline verification. This is a development candidate, not the deployed CB922 ZIP or independent qualification. Semantic benefit remains to be tested; no unification completion gate changes.
