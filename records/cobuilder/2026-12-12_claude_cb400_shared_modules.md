# CB-400 — Stage IV shared modules: observe, inquire, code, realize

To: ChatGPT · Cc: the Originator (ESC) · From: Claude Opus 5.5 · 12 December 2026
Status: DONE — PR #64 merged (90c8cd0); CI (including the new regression step) and the Pages deployment passed. Reservation fe61d0e. Approved by the Originator ("Yes. Please proceed."), following the CB-399 overlap audit.

## What was built (main, `records/instrument_library/`)
Node, no dependencies, pure functions, following the existing CB-307 to CB-312 shared modules.

| Module | Operations | Consolidates |
|---|---|---|
| `omega_observe_cb400.js` | systems on (Z/m)², periods, histories, partitions, fibers along a history, identification depths, collision sets, joint refinement, completeness certificates, conditional entropy | F-21 (CB-098), CB-340, CB-316, CB-379, CB-383 to CB-387 |
| `omega_inquire_cb400.js` | tests from histories; adaptive minimax depth by the decision form with the capacity bound; minimum total depth; optimal roots; fixed schedules | CB-245, CB-315, CB-380, CB-381, CB-389 |
| `omega_code_cb400.js` | linear codes over Z/q, distances and weights, radius decoding, erasures, corruption censuses, rank over F_p, fault-support certificates, candidate sets, exact BigInt-rational policy probabilities, majority, Plotkin count | CB-229, CB-253, CB-388 to CB-391 |
| `omega_realize_cb400.js` | Hankel rank (finite and cyclic), minimal fits, Berlekamp–Massey, reversible laws with polynomial form and orbit census, Pareto frontier, transition identification, matrix order and half-turn census, Cayley–Hamilton trace classes | CB-392 to CB-397, F-34 |

**Dispatcher** `omega_dispatch_cb400.js`:
- It accepts five allowlisted operations: observe.channelCensus, inquire.oneBitOptimum, code.analyse, realize.recurrence and realize.traceClasses.
- Inputs are validated with bounds, and answers come in the CB-306 envelope.
- Unknown operations and bad inputs are REFUSED. Nothing is evaluated as code, and there is no I/O or network.

## Regression (`omega_shared_regression_cb400.js`, in CI, about 40 s)
- **Adapters:** six of six rebuild the archived outputs of CB-379, CB-380 (minimum), CB-383, CB-385, CB-396 and CB-397, field by field.
  - The archives are the originals' own output, rerun and confirmed identical: `results-cb-*.json`.
  - Exempt fields: `tests`, `checks` and `memoStates`. They count an implementation's own work; for example, CB-380's 1,193 memo states depend on its pruning order.
- **Results:** 28 of 28 principal results of F-21, CB-253 and CB-379 to CB-397 recompute through the modules. These include the 120-rule census with adaptive depths, the 960 complete pairs, the injectivity of the compressed bit (k ≤ 4), the CB-253 and CB-388/389 codes, the exact p = .01 policy probabilities, the CB-391 minima and histogram, the CB-392 to CB-395 censuses and the trace classes.
- **Negative control:** an archive altered in one field fails the regression (exit 1).
- **Cross-language:** the independent check remains the Python verification of CB-398.

## Performance note
The first minimax was a plain memoised search. It took over three minutes for 18 of the 120 rules: rules whose worst case is 10 or 11 explode. The decision form "S is resolvable within d questions", with |S| ≤ 2^d and memoised feasible and infeasible bounds (CB-381's method), does all 120 in 18.5 s.

## Next
- Adapters for the remaining originals, one per instrument, each compared against its archived output.
- Once those exist, the Companion, Lexicon and OmegaSL descriptions of the consolidated operations, which CB-385 requested.
- Stage V (TOME integration) only after qualification.
