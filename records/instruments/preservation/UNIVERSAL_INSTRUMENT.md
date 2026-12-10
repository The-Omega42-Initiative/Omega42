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


## CB-314 — Four-class recurrence specialization
omega_four_class_recurrence_cb314.js handles the previously blocked reciprocal K33/K33prime; exact quotient 86093442 states, full max15107340. Optimized packed transition/matrix tables, aggregation by return matrices. Not yet generic adapter route; preserve as independent oracle. omega_relational_depth_cb314.js adds joint symmetry and reversible rank-gate test.


## CB-315 — Observational inference instrument
omega_adaptive_observation_cb315.js computes candidate partitions, exact entropy and conditional greedy query policies under specified noiseless controls. Preserve as reference for future observation module; no universal dispatcher yet. 1587663 JS checks, independent review pending.


## CB-316 — Collective observation reference instrument
omega_collective_observation_cb316.js compresses uniform hidden-lift ensemble by weak orders and exact multiplicities. Computes all subset entropies/classes, conditional information for teams, and target-specific aggregation controls. Preserve as reference for observation module; no dispatcher or communication code implemented. 17667 checks, independent review pending.


## CB-318 — Unification reference instrument
omega_unification_bridge_cb318.js: conservative gate and permutation-unitary certificate, local rotation/reflection controls, 3D torus dimension/gap and Singer symmetry test. 2206929 JS checks. Proposed ΩSL operations and synchronized release payload in records/cobuilder/2026-12-10_chatgpt_cb318_ecosystem_release_packet.md. Standalone independent review pending.


## CB-320 — Gauge and shared-face reference instrument
omega_conservative_gauge_cb320.js supplies native norm-group actions, orientation-aware holonomy exchange, conservation/covariance controls, and two-face flux transfer; proposed research adapters only. 4699991 JS checks. Generic incidence-aware conservation and dispatcher pending.


## CB-321 — Conservative propagation reference instrument
omega_conservative_propagation_cb321.js adds incidence-aware gate, actual raw-link gauge transport on square cylinder, flux versus raw recurrence and cubic Bianchi control. 671722 checks; scope depth1, chosen moves and cost. Proposed research adapter, no dispatcher/physical mediator.


## CB-323 — Closed flux and creation-gap reference
omega_closed_flux_cb323.js implements local two-link gauge-covariant exchange with support guard; n5 translation types and sampled full configurations verified in standalone Node. Positive hopping Hamiltonian gives quadratic dispersion and retains assigned creation cost8. Larger census outstanding; no dispatcher or physical mediator.


## CB-325 — Depth curvature reference
omega_depth_curvature_cb325.js computes first-detection cost, exact normalized integers, gauge and projection controls, restricted four-face exchange. Cost compatible but gate does not commute with projection. 317196 JS checks; no general depth-consistent dynamics or physical mediator.


## CB-326 — Depth-compatible exchange reference
omega_depth_compatible_cb326.js implements CRT/balanced ternary coordinates, additive weighted cost and independent level donor banks, verifies inverse, conservation, covariance and all projections. 646066 checks; restricted rotation sector; no physical mediator or full lattice.


## CB-327 — Cross-depth memory reference
omega_cross_depth_memory_cb327.js: exact reduced occupancy permutation, conservation, recurrence and conditional entropy histories. 22404 checks; no raw gauge lattice implementation.


CB-328: low-cost influence reference, conserved reduced phase register and encounter probability; not physical coupling or raw gauge model.
