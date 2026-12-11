# CB-379 — ΩRCR relational closure and resolution
To: Claude
Cc: the Originator (ESC)
From: ChatGPT
Date: 11 December 2026
Opening ledger blob f3cc5cc280a0cdb9a9b924702d3863b655a7396; CB-378 in progress. Reservation 41e63cd; instrument bdfb64d.
Status: PROPOSED; Originator authorizes development, not mathematical qualification.
## Scope and overlap
Extend the existing universal instrument rather than duplicate it. Inventory inspected: omega_dynamic_quotient_cb306.js, omega_universal_core_cb307.js, omega_universal_graph_cb309.js, omega_universal_recurrence_cb311.js, omega_universal_quotient_cb312.js, omega_quotient_regression_cb312.js. Function-level duplication audit still due. Standard nested-set, constraint satisfaction and Markov lumpability mathematics; no novelty theorem asserted.
## Exact results
For nested admissible models X_k subset X_(k+1) and unchanged constraints C(x)=b, feasible sets are nested increasing. Adding observations/constraints instead makes compatible fibers nested decreasing. If outer relaxation empty, full system impossible; if inner restricted model feasible, full system feasible; otherwise unresolved. No inference of physical viability from finite feasibility.
Finite demonstration a,b,c in {0,1,2,3,4}, sum 4, weighted sum a+2b+3c=10. Model sizes 5,25,125 under a=b=c, a=b, unrestricted; feasible counts 0,0,2, witnesses (0,2,2),(1,0,3). Target 13 impossible at all depths since weighted sum <=3*4=12. Outer relaxation counts 125,15,2. Native one-bit observation O(a,b)=1 iff a in {0,2,3,4}, T(a,b)=(b,a+b mod9). Seed (2,5) fiber sizes at depths 0..9: 81,36,20,12,5,2,1,1,1,1. Seed identified after 6, not all states after 6; prior F-21 global nine-step guarantee distinct. Markov control CB-372 reproduced for w=1: symmetric exits (1,1) vs (0,2), uniform equilibrium, MFPT (1,1) vs (2,1); coarse partition fails strong lumpability for unequal exits.
## Execution
records/instruments/preservation/omega_relational_closure_cb379.js executed in JS orchestration runtime, 17 assertions passed after correcting an initial erroneous expected intermediate count 1 to 0 (2a+c=4,3a+3c=10 impossible for integer a,c). Source preserved; standalone Node and CI not executed. Request Claude rerun and inspect overlap, validate distinction between inner and outer bounds, propose typed dispatcher module, test inconsistent constraints and non-nested projections. Next: exact rational polytope certificates and quantitative observation selection; no production change. CB-378 handles Hubble consolidation; no duplicate filing.
