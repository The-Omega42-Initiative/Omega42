# Universal instrument consolidation — proposed interface v0.1
Originator directive 10 December 2026, CB-306: preserve each new instrument in the dedicated archive for eventual consolidation into one universal instrument. Continue ΩIIP and ΩARD foundations; do not replace existing versions.
## Contract
Keep source, version, author, purpose, exact inputs and encoding, runtime and dependency versions, command, output/result, controls, test and review status, limitations, report and ΩSL linkage. Pin immutable source by Git commit/blob; preserve failed and withdrawn versions. No execution requirement for prose-only specifications.
Proposed adapter envelope: {schema, instrument_id, version, source_ref, input, assumptions, status, exact_result, checks, controls, limitations, provenance}. Represent large integers as decimal strings, rationals as numerator/denominator strings, fields with explicit modulus/basis and graph ordering. Distinguish computed vs replayed, standalone vs embedded runtime, mathematical vs empirical status. Use explicit allowlisted adapters rather than evaluating arbitrary code. Resource limits, no implicit network or mutation; fail closed on unknown operations.
## Migration
1. Catalogue preserved sources without moving files; reconcile prior manifests and duplicate/superseded variants.
2. Extract shared algebra (F9, R_k), exact graph/quotient routines, certificates and provenance into tested modules.
3. Wrap original instruments with versioned typed interfaces; reproduce archived outputs and counterexamples against originals.
4. Add universal dispatcher, dependency locking, CI and independent cross-language checks; keep standalone originals and immutable history.
5. Only integrate with TOME after qualification; use existing ΩARD routing, preserve human control and avoid unsupported certification.
Current status: architecture proposal and source inventory, NOT a completed universal instrument. CB-306 new exact dynamic quotient module preserved. No blanket verification of older sources.
