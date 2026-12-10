# Ω42 instrument preservation archive

Originator directive, 8 December 2026 (CB-190). Instruments are created on the fly during research, not deferred where executable implementation is feasible. Save each new standalone instrument here (or in its required operational module location, with pinned archive record), record version, author, purpose, definitions, dependencies, reproduction command, actual test status, controls, limitations, review and ΩSL linkage where applicable. Register in applicable research CI; preserve superseded versions and failures. Update archive manifest, research record, mailbox/ledger and handover at each checkpoint under ΩRCP. If implementation is blocked, preserve a precise specification and blocker; do not pretend it is executable.

Existing 71 source paths are indexed at the immutable baseline commit and full Git blob SHA in inventory-2026-12-08.json. Resolve through pinned commits, not mutable branch filenames. This avoids duplicate embedding under L-493 and broken imports. New standalone instruments live here. Historical operational sources remain in place; append future versions, never erase prior references. This is a scoped inventory, not a complete historical census or verification certificate. Do not delete baseline history.

First instrument: omega_recovery_algebra.py. Run python3 records/instruments/preservation/omega_recovery_algebra.py and python3 -O on the same path. Local outputs in both modes: 16,160,1456,13120 graded basis states; cone 40401,10100 positive; ALGEBRA RECOVERY PASS. Independent review pending.


ΩIIP v0.1: see OMEGA_IIP.md, omega_iip.py and inventory-2026-12-08-iip.json. Run python3 -I records/instruments/preservation/omega_iip.py (repeat with -O). Research prototype; not canonical.


ΩIIP-II: omega_sign_lift.py; exact conditional sign lifting and loop parity, see inventory-2026-12-08-sign-lift.json. Not a full quotient solver.


ΩPBC v0.1: omega_pbc.py, exact weighted parity boundary certificates and legal gluing. See inventory-2026-12-08-pbc.json. Not a general constraint solver or full witness reconstruction.


ΩPBC-II: omega_pbc_penrose.py and omega_pbc_baseline.py; fixed-component contraction, witness reconstruction and conditional performance tests. See inventory-2026-12-08-pbc-penrose.json. No universal speedup.


ΩAIS v0.1: omega_ais.py, bounded prepared parity plan cache and routing heuristic. See inventory-2026-12-08-ais.json and mailbox report. Cost threshold not calibrated; not general TOME dispatch.


TOME consolidation: omega_ais_calibration.py (paired cost gate, not automatically dispatched) and omega_dual_parity.py (typed two-route mathematical pilot, not canonical navigation). See inventory-2026-12-08-tome-consolidation.json.


DNP conditional arithmetic and frozen claim audit: omega_dnp_audit.py. See inventory-2026-12-08-dnp-audit.json; not a canonical navigation or semantic certification.


ΩDNP comparative benchmark v0.1: omega_dnp_benchmark.py. Local fixture mode tested; --repository-reference actual reference replay pending. See inventory-2026-12-08-dnp-benchmark.json and mailbox report.


Comparative evaluation: omega_trial.py and COMPARATIVE_TRIAL.md. Synthetic machinery tests only; actual evaluation pending.


Trial integrity correction: omega_trial_integrity.py, TRIAL_RUNBOOK.md and records-template.json. Use wrapper for actual trial, retain legacy omega_trial.py as dependency; externally retain commitments. No actual outcome yet.


Native ray holonomy: omega_native_ray_holonomy.py; mod3 polar-pairing C4 and normalized C8 cover, depth pullback census. Conditional graph construction, not physical curvature.


Sparse normalized recurrence: omega_sparse_norm.py; primitive invariant and degree-four antipodal graph, flat local squares and global orientation twist. See provisional finding and inventory.


Local polar holonomy: omega_local_polar.py; three connections on sparse primitive quotient, odd-width obstruction and norm-selector count classification. See CB-203 provisional finding and inventory.


Selector refinement: omega_selector_tower.py; maximal norm selector and strict pullback obstruction, selector-level tests depths1–8. See inventory and provisional finding.


Variational selector: omega_selector_energy.py; exact threshold and degeneracy under assumed effective energy. See inventory and provisional finding.


Selector–matter response: omega_selector_matter.py; exact static pair minimization, degeneracy and induced interaction controls. See inventory and provisional finding.


Sparse Gaussian response: omega_sparse_response.py, NumPy required; inverse Hessian, screened attraction, T-cycle sector and zero-mode control. Chosen scalar model, not gravity.


Spectral dimension: omega_spectral_dimension.py, NumPy required; fixed domain fiber versus growing tribonacci orbit product. Conditional construction, no physical dimension claim.


Green scaling: omega_green_scaling.py, NumPy required; compensated massless Green differences on CB-208 product, 2D/3D comparison. Numerical evidence, not gravity.


Metric response: omega_metric_response.py, NumPy required; weighted and diagonal couplings, off-axis Green differences and metric control. Constant flat metric; not gravity.


Responsive metric: omega_responsive_metric.py, NumPy required; norm-indexed conductivity, chosen warped continuum volume metric, flat and balanced probe controls. Not discrete curvature or physical gravity.


Joint static response: omega_joint_response.py, NumPy required; stable constrained affine conductance model, probe feedback and implicit susceptibility. Not time dynamics or gravity.


Localized response: omega_localized_response.py, NumPy/SciPy; TOME manual calibration, typed static localized response and covariance. See inventory and provisional finding.


TOME qualification: omega_tome_readiness.py, omega_realworld_pilot.py, omega_applied_benchmarks.py; source/iterator controls and typed practical applications. See inventory and mailbox. No automatic TOME certification or public release.

CB-215: omega_tome_distribution_regression.py and exact omega_tome_cb215_adaptor.py; scoped selftest passed, full pinned replay pending. See inventory-2026-12-08-cb215.json and mailbox.

CB-215 original recovered: omega_tome_cb215_regression.py and omega_tome_release_patch.py (archival, do not reapply). See inventory-2026-12-08-cb215-original.json.

CB-216 ΩARD v0.1: omega_ard.py; deterministic priority and gate blocker dispatch, stdlib, both isolated modes pass. See inventory-2026-12-08-ard.json and PROVISIONAL-CB-216. No release authority.

CB-217 ΩARD v0.2: omega_ard_v02.py; pinned evidence replay and typed impulse/clock/native closure; stdlib, 24 controls both isolated modes, see inventory-2026-12-08-ard-v02.json and PROVISIONAL-CB-217. Preserve v0.1. No authority or release claim.

CB-218 ΩARD v0.3: omega_ard_v03.py; typed route planning, native closure lift and dependency revocation; both isolated modes 159 controls pass. See inventory-2026-12-08-ard-v03.json and PROVISIONAL-CB-218. Preserve older versions.

CB-219 ΩARD v0.4: omega_ard_v04.py; exact rational DC network and clock interval dual execution; both isolated modes pass 21 controls. See inventory-2026-12-08-ard-v04.json and PROVISIONAL-CB-219. Preserve prior versions.

CB-220 ΩARD v0.5: omega_ard_v05.py and exact ard_v05_grid.json, ard_v05_clock.json; solver-independent witness checker, 27 controls both isolated modes and separate solver-free validation. See inventory-2026-12-08-ard-v05.json. Certificates have no trailing newline; preserve exact bytes. Producer selftest depends on pinned v0.4.

CB-221 ΩARD v0.6: omega_ard_v06.py; pinned v0.5 checker, certificate-bound event replay and revocation, both isolated modes 13 controls pass. See inventory-2026-12-08-ard-v06.json and PROVISIONAL-CB-221. Preserve prior versions.

CB-222 omega_tome_qualification_cb222.py: known-answer network/clock and corrupted-witness tests, both isolated modes PASS; pinned remote distribution diagnostic workflow and successful run recorded in inventory-2026-12-08-cb222.json. No release qualification.

CB-224 omega_tome_cb224_artifact_audit.py: independent exact archive and OOXML/three embedded source checks; both isolated modes PASS against artifact 16200831005. External pinned ZIP required; not unconditional research CI. Inventory-2026-12-08-cb224.json (lowercase inventory filename) records source and permanent proposal commit bb762f0d.

CB-225 omega_tome_cb225_trial_audit.py --selftest: 16 controls pass both isolated modes, prospective trial record integrity only; see inventory-2026-12-08-cb225.json and PROVISIONAL-CB-225. No actual model trials.

CB-226 omega_tome_cb226_router.py: bounded English routing to pinned CB-215 adaptor, 339 controls both isolated modes; see inventory-2026-12-08-cb226.json and PROVISIONAL-CB-226. General semantic navigation and fresh-model comparative qualification outstanding.

CB-227 omega_tome_cb227_open_navigation.js: 307 controls in JavaScript runtime, exact source preserved; Node CLI and research CI not run. See inventory-2026-12-08-cb227.json and PROVISIONAL-CB-227.

CB-229 omega_tome_cb229_discovery.js and omega_tome_cb229_tower.js: 21710 actual JS runtime controls; node CLI and research CI not run; inventory-2026-12-08-cb229.json, PROVISIONAL-CB-229. No independent comparative trial.

CB-230 omega_tome_cb230_timing_angular.js and omega_tome_cb230_depth_patch.js: 31006 JS runtime checks; node CLI and CI not run; inventory-2026-12-08-cb230.json, PROVISIONAL-CB-230.

CB-231 omega_tome_cb231_reciprocal.js: 4854 JS runtime checks, node CLI and CI not run; inventory-2026-12-08-cb231.json, PROVISIONAL-CB-231.

CB-232 omega_tome_cb232_depth_curvature.js: 4826 JS runtime checks, Node CLI and CI not run; inventory-2026-12-09-cb232.json, PROVISIONAL-CB-232.

CB-233 omega_tome_cb233_native_triplets.js: 20627 JS runtime checks, Node CLI and CI not run; inventory-2026-12-09-cb233.json, PROVISIONAL-CB-233.

CB-234 omega_tome_cb234_orientation_multiface.js and omega_tome_cb234_flat_certificate.js: 315 JS controls and 59049 flat candidates, Node/CI not run; inventory-2026-12-09-cb234.json, PROVISIONAL-CB-234.

CB-235 omega_tome_cb235_structural_escape.js and omega_tome_cb235_orbit_escape.js: 949 JS controls; 15 exact solves; Node/CI not run; inventory-2026-12-09-cb235.json, PROVISIONAL-CB-235.

CB-236 omega_tome_cb236_penrose_escape.js: 50560 JS controls, 16 certified cut optima; Node/CI not run; inventory-2026-12-09-cb236.json, PROVISIONAL-CB-236.

CB-237 omega_tome_cb237_inflation_elimination.js: 501 JS controls, 36 exact runs, 4 width-limited; Node/CI not run; inventory-2026-12-09-cb237.json, PROVISIONAL-CB-237.

CB-238 omega_tome_cb238_structural_memory.js: 1158 JS controls, 12 exact completed runs, 4 width-limited; Node/CI not run; inventory-2026-12-09-cb238.json, PROVISIONAL-CB-238.

CB-239 omega_tome_cb239_incremental.js: 1273 JS controls (actualChecks), 60 updates/fresh controls; Node/CI not run; inventory-2026-12-09-cb239.json, PROVISIONAL-CB-239.

CB-240 omega_tome_cb240_portable_memory.js and omega_tome_cb240_example.json: 180 JS controls, 12 transfer cases, 96 corruption rejections; Node/CI not run; inventory-2026-12-09-cb240.json, PROVISIONAL-CB-240.

CB-241 omega_tome_cb241_reader.py: actual Python -I/-I -O, 24 updates, cross-language original fixture, log and expected model archived; inventory-2026-12-09-cb241.json, PROVISIONAL-CB-241.

CB-242 omega_tome_cb242_output_identity.js and examples.json: 42 JS +2 Python hash checks, proposal and registry abstract; inventory-2026-12-09-cb242.json, PROVISIONAL-CB-242.

CB-243 omega_tome_cb243_reliability.js: 482 JS controls; 24 valid, 264 defective not verified; inventory-2026-12-09-cb243.json, PROVISIONAL-CB-243.

CB-244 omega_tome_cb244_speculation.js and omega_tome_cb244_discriminating.js: 21610 JS checks; 729 defective variants rejected; inventory-2026-12-09-cb244.json, PROVISIONAL-CB-244.

CB-245 omega_tome_cb245_uncertainty_dispatch.js: 19926 JS controls; 162 adaptive/fixed instances; inventory-2026-12-09-cb245.json, PROVISIONAL-CB-245.

CB-246 omega_tome_cb246_collective.js and direct.js: 138 JS checks plus direct control; inventory-2026-12-09-cb246.json, PROVISIONAL-CB-246.

CB-248 omega_tome_cb248_project_synthesis.js: 229 JS checks; synthetic corpus, inventory-2026-12-09-cb248.json, PROVISIONAL-CB-248.

CB-249 omega_tome_cb249_daily_synthesis.js: 15 synthetic checks; inventory-2026-12-09-cb249.json, PROVISIONAL-CB-249.

CB-250 omega_tome_cb250_frontpage.js: 12 JS checks, pinned frontier register audit; inventory-2026-12-09-cb250.json, PROVISIONAL-CB-250.

CB-251 omega_tome_cb251_benchmark.js: 112 JS checks; 48 synthetic base tasks and representation controls; inventory-2026-12-09-cb251.json, PROVISIONAL-CB-251.

CB-252 omega_tome_cb252_flourishing.js: 12 JS checks, illustrative multiobjective model; inventory-2026-12-09-cb252.json, PROVISIONAL-CB-252.

CB-253 omega_tome_cb253_ballot.js: 37346 JS controls, native public tally redundancy; inventory-2026-12-09-cb253.json, PROVISIONAL-CB-253.


CB-306 Originator reaffirms permanent archive of every new instrument for eventual universal consolidation. See UNIVERSAL_INSTRUMENT.md (proposed interface), inventory-2026-12-10-cb306.json (101 existing executable sources pinned at baseline plus new module), omega_dynamic_quotient_cb306.js and results-cb-306.json. 1929069 JS checks, standalone Node/CI and independent review pending. Preserve original files and all failures; no claim of universal runner completion.


CB-307: omega_universal_core_cb307.js shared algebra v0.1 and omega_triangle_exchange_cb307.js; 570742 JS assertions, exact 70-graph census, local norm exchange. Both original module and consumer archived; run node records/instruments/preservation/omega_triangle_exchange_cb307.js. See inventory-2026-12-10-cb307.json. Node CLI/CI and Claude verification pending.


CB-309: omega_universal_graph_cb309.js shared graph module and omega_accessible_geometry_cb309.js, 845800 JS checks, 709791 exact full accessible components under independently selectable original gates. See records/instruments/preservation/inventory-2026-12-10-cb309.json. Node/CI pending, Claude review requested. Original instruments unchanged.


CB-310: omega_covariant_accessibility_cb310.js, exact S6-covariant donor-set census and fixed-support/energy classification; 2191392 JS assertions; records/instruments/preservation/inventory-2026-12-10-cb310.json. Independent review and Node/CI pending. Original instruments retained.


CB-311: omega_universal_recurrence_cb311.js and omega_symmetry_recurrence_cb311.js; exact recurrence regression, homogeneous K33 symmetry obstruction. 1648394 JS checks, inventory records/instruments/preservation/inventory-2026-12-10-cb311.json. Standalone Node/CI pending.


CB-312: omega_hidden_depth_cb312.js, omega_universal_quotient_cb312.js, omega_quotient_regression_cb312.js; 2124094 executed JS checks, full Node adapter regression pending. records/instruments/preservation/inventory-2026-12-10-cb312.json. Original sources preserved.


CB-314: omega_relational_depth_cb314.js and omega_four_class_recurrence_cb314.js; exact rank gate/observation and four-class census. 88786614 JS checks. records/instruments/preservation/inventory-2026-12-10-cb314.json; Node/CI and independent review pending.


CB-315: omega_adaptive_observation_cb315.js, exact ten-partition observational equivalence and adaptive query policy. 1587663 JS assertions; records/instruments/preservation/inventory-2026-12-10-cb315.json. Node/CI and independent review pending. Original instruments retained.


CB-316: omega_collective_observation_cb316.js, exact weighted weak-order subset census, collective conditional information and aggregation control. 17667 checks; records/instruments/preservation/inventory-2026-12-10-cb316.json. Node/CI and Claude review pending. Earlier instruments retained.


CB-318: omega_unification_bridge_cb318.js, 2206929 JS checks; finite conserved unitary lift, gauge obstruction and locality controls. records/instruments/preservation/inventory-2026-12-10-cb318.json; Node/CI and Claude review pending.


CB-320: omega_conservative_gauge_cb320.js, 4699991 JS checks; orientation-covariant holonomy exchange, shared-edge conservation negative and two-face flux transport. Independent Node/CI pending; original instruments retained.


CB-321: omega_conservative_propagation_cb321.js, 671722 JS checks, incidence-aware exchange, raw-link ladder and cube Bianchi control. records/instruments/preservation/inventory-2026-12-10-cb321.json. Independent review/Node/CI pending; original instruments retained.


CB-323: omega_closed_flux_cb323.js, 2681 standalone Node checks; closed-loop translation, gauge covariance, hopping versus creation gap. Larger runs timed out; reduced scope explicit. Claude/CI pending. Original instruments retained.


CB-325: omega_depth_curvature_cb325.js, 317196 JS checks; depth-filtered cost, visibility-gap tradeoff, weighted exchange and projection counterexample. Independent Node/CI pending; original instruments retained.


CB-326: omega_depth_compatible_cb326.js, 646066 JS checks; balanced digit additive cost, exact projection commutation and causal invisibility. Node/CI and independent review pending.


CB-327: omega_cross_depth_memory_cb327.js; 22404 checks, conservative occupancy exchange and memory. Independent review pending.


CB-328: omega_low_cost_influence_cb328.js; 18444 checks. Reduced detector model. Independent review pending.
