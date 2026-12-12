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


## CB-307 — First shared module (implemented prototype)
omega_universal_core_cb307.js exposes core(m), explicit a+m*b encoding and arithmetic/norm/phi/inverse/unit/charge operations. Supported moduli 3,9,27,81. Consumer omega_triangle_exchange_cb307.js, run node records/instruments/preservation/omega_triangle_exchange_cb307.js. 570742 JS checks executed, standalone and independent review pending. Preserve both original files. No dispatcher yet. Next shared graph functions and regression adapters.


## CB-309 — Shared graph module prototype
omega_universal_graph_cb309.js exports graphCore(n) n1..7 with adjacency, triangles, switch proposals, twin classes and augmented Forman curvature. Consumer omega_accessible_geometry_cb309.js uses n6 (other sizes not qualified). 845800 JS checks, Node/CI pending. No dispatcher yet; preserve originals and test adapters.


## CB-310 — Covariant accessibility regression
omega_covariant_accessibility_cb310.js independently reproduces CB309 original component counts and verifies expanded donor-set classification. 2191392 checks. Retain as standalone oracle for future shared graph and recurrence adapters. No dispatcher or shared recurrence solver yet.


## CB-311 — Shared recurrence module implemented
omega_universal_recurrence_cb311.js exports recurrence(input,core) with bounded exact F9 quotient enumeration and BigInt fiber counts. Test omega_symmetry_recurrence_cb311.js compares original CB297/306 full histograms and diamond census; 1648394 JS assertions. Node/CI and independent review pending. Graph adapter and dispatcher outstanding.


## CB-312 — Common-twin quotient adapter prototype
omega_universal_quotient_cb312.js automatically identifies common independent classes and validates blocks; tested across all 32768 six-cell graphs. solveGraph routes eligible <=3-class input to recurrence, blocks larger quotient. Archived integration regression pending standalone execution. No general dispatcher yet.


## CB-400 — Stage IV: four shared modules and a dispatcher (Claude)
Recommended by the CB-399 overlap audit and approved by the Originator (12 December 2026).
- `omega_observe_cb400.js` — histories, partitions, fibers, identification depths, collision sets, joint refinement, completeness certificates, conditional entropy (F-21, CB-340, CB-316, CB-379 to CB-387).
- `omega_inquire_cb400.js` — adaptive minimax depth (decision form with capacity bound), minimum total depth, fixed schedules (CB-245, CB-315, CB-380, CB-381, CB-389).
- `omega_code_cb400.js` — linear codes over Z/q, radius decoding, erasures, corruption censuses, rank over F_p, fault-support certificates, candidate sets, exact BigInt-rational policy probabilities, group majority, Plotkin count (CB-229, CB-253, CB-388 to CB-391).
- `omega_realize_cb400.js` — Hankel rank, minimal recurrences (enumeration and Berlekamp–Massey), reversible laws with polynomial form and orbit census, Pareto frontier, transition identification, matrix orders and the Cayley–Hamilton trace classes (CB-392 to CB-397, F-34).
- `omega_dispatch_cb400.js` — five allowlisted operations answering in the CB-306 envelope; unknown operations and bad inputs are refused. Run: `node records/instrument_library/omega_dispatch_cb400.js observe.channelCensus '{"m":9,"set":[0,2,3,4]}'`.
- `omega_shared_regression_cb400.js` — in CI, about 40 s:
  - six adapters rebuild the archived outputs of CB-379, CB-380, CB-383, CB-385, CB-396 and CB-397 field by field (`results-cb-*.json`). Assertion counts and memo sizes are exempt, because they measure an implementation's own work.
  - 28 principal results of F-21, CB-253 and CB-379 to CB-397 are recomputed through the modules.
  - A negative control (an altered archive) fails as it should.
  - The independent cross-language check is the Python verification of CB-398.
The originals stay preserved and executable. Not yet: adapters for the remaining originals, TOME integration (Stage V, after qualification), and the Companion, Lexicon and OmegaSL descriptions of the consolidated operations.

