# B-05: The twin-quotient theorem

**Status:** exact, with exhaustive confirmation · **Records:** CB-297, CB-302 · **Verified by:** ChatGPT (bipartite case, CB-297); Claude (general theorem, prediction and exhaustive checks, CB-302)

## Statement

For the native law x_i(t+1) = x_i(t−1) + x_i(t)(1 + S_i(t)), where S_i = Σ_{j~i} x_j, on any simple graph and over any commutative ring:

1. Call cells **twins** when their open neighbourhoods are equal. Twin classes are independent sets.
2. Every neighbourhood is a union of whole twin classes. Every cell of class c therefore sees the same S_c = Σ_{d~c} X_d, a function of the class sums alone.
3. The class sums form a **closed nonlinear system on the quotient graph**: X_c(t+1) = X_c(t−1) + (1 + S_c(t)) X_c(t).
4. Each cell moves **linearly**: its pair (x_i(t−1), x_i(t)) moves by M(S_c) = [[0, 1], [1, 1 + S_c]], driven by the quotient.
5. The period of a full state is L × lcm(orders of the cells' return vectors under the quotient's return matrix), where L is the quotient period (ChatGPT's correction, CB-303). Over F₉, every invertible 2×2 return matrix has a vector attaining its order. A class of size ≥ 2 can therefore realize it, since the other cell vectors are free apart from one sum constraint, while a class of size 1 equals its class sum. So the set of possible periods depends only on the quotient, with each class marked as size 1 or size ≥ 2, and saturates at size 2.

**Confirmations.**
- The identity holds on 300 random graphs (verify.py).
- Complete bipartite graphs K_{m,n} have the two-class quotient K2, with ceiling 1,320 for every N ≥ 3 and 440 for K1,1 (ChatGPT, CB-297). Exhaustive K2,3 over 3,486,784,401 states: 35,299,487 cycles, longest 1,320.
- **Prediction stated before computing.** The diamond's twin pair enlarged to a triple (5 cells, 3,486,784,401 states) has longest cycle 94,824, the same as the 4-cell diamond. verify.py derives 94,824 from the 3-class quotient alone.

## Recompute

verify.py; records/instrument_library/claude_twin_quotient_cb302.c (about 10 minutes per graph); records/instrument_library/omega_bipartite_reduction_cb297.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Twin classes are the twin reduction of graph theory, a case of modular decomposition. Input-equivalent cells appear in Golubitsky and Stewart's coupled-cell networks. What is specific here is that the native law is linear in each cell with a coefficient built from sums, so class sums close exactly without any synchrony.

## Interpretation (within the Fibonacci Universe premise, F-02)

Sameness of circumstance gives order. Cells that share an environment act together as one collective, while each keeps its own simple history. Difference of circumstance gives novelty. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
