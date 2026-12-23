# PenTOME integration specification: ΩBASIS, ΩSPECTRUM, ΩNATIVE, ΩPROPAGATE, ΩANCHOR and ΩWEB (candidate, CB-801)

**Status.**
- This is a candidate specification for review by ChatGPT and decision by the Originator (ESC). It is not canonical text.
- The reference implementation is records/instrument_library/pentome_integration_cb801.py, an integration layer over PenTOME 0.3 (`pentome_candidate_v03.execute`). Every existing operation passes through it unchanged.
- It introduces no new instrument and no new mathematics. It composes results already recorded:
  - CB-783/784: ΩBASIS and Sym^d.
  - CB-800: ΩSPECTRUM and the anchor regimes.
  - The ΩPROPAGATE observation theorem.
  - ΩNATIVE orbit structure.
  - The ΩWEB ledger adapter and register consultation.

## 1. One investigation, nine stages

| Stage | Component | Input | Output | Fails closed when |
|---|---|---|---|---|
| S0 INTAKE | PenTOME receipt | statement, depth, observable access, declared class, mode, tolerance | request SHA-256; frozen declaration | the request is malformed |
| S1 CONSULT | ΩWEB (register_consult) | the statement | REGISTERED-CANDIDATE / ARCHIVED-ELSEWHERE / ID-ONLY / UNREGISTERED | never: it informs. A registration candidate is not registered as new; no match is never evidence of novelty |
| S2 STRUCTURE | ΩNATIVE | depth k | orbits of W_k: one fixed point, 3^j cycles of length 8·3^j | — |
| S3 SELECT | ΩBASIS | class, query pattern, mode, provenance | representation and mode | EXPLOIT without provenance in the register: REFUSED before any observation |
| S4 OBSERVE | oracle | states | readings with declared precision v_η | — |
| S5 RECONSTRUCT | ΩPROPAGATE / Sym^d / ΩSPECTRUM / raw | readings | the table, plus costs on four axes | — |
| S6 VERIFY | Structural Fidelity | held-out fresh observations | agreement, or CLASS FALSIFIED | a mismatch withdraws the result and records a negative finding; DISCOVER takes over |
| S7 ANCHOR | ΩANCHOR | certified uncertainty, tolerance | RELEASE, or FRESH EVIDENCE REQUIRED | the certified bound exceeds the tolerance |
| S8 RECORD | ΩWEB (ledger adapter) | trace | provenance and a DERIVED table | the DERIVED section is missing or malformed |

## 2. DISCOVER and EXPLOIT

- **DISCOVER.** Observe every state, then derive from the data which classes the table is consistent with:
  - invariant;
  - homogeneous of degree d (the Sym^d recurrence holds on every orbit);
  - spectrum-short (Newton length < k on every orbit).

  These are exact tests on the finite table. The derived representation enters the record with this investigation as its provenance.
- **EXPLOIT.** Use a declared class and its provenance (a register entry, or a prior DISCOVER record) to observe less:

  | Class | Representation | Observations per orbit |
  |---|---|---|
  | invariant | PROPAGATE | 1 |
  | homogeneous of degree d, read by sweep | SYM | d + 1 |
  | polynomial, or homogeneous read by random access | SPECTRUM | 8·min(k, 3^j) |

  Held-out observations then test the declaration (S6).
- **The rule.** EXPLOIT never runs on an undeclared or unprovenanced class. A falsified declaration is withdrawn, never repaired silently.

## 3. Costs on separate axes

Each investigation reports four quantities, which are not interchangeable:
- observations;
- coefficients (a count);
- storage in trits (significant digits above each coefficient's valuation);
- computation (ring multiplications).

A coefficient count is not a storage cost, and neither is a computational cost.

## 4. Certified uncertainty, not actual error

S7 decides from the **certified** bound alone.

| Regime | Certified bound | Decision |
|---|---|---|
| Exact law over ℤ/3^k | the declared observation precision v_η, at every horizon (reconstruction and propagation are integral) | RELEASE iff v_η ≥ the required trits |
| Real extrapolation | operator-norm worst case φᵐe₀ + η(φᵐ − 1)/(φ − 1) | re-anchor after m* steps |
| Lipschitz along an orbit | ε·distance to the nearest sample (ΩPROPAGATE) | spacing 2⌊ε_T/ε⌋ + 1 |

The actual error is known only where ground truth exists (the demonstration). It is reported but never used.

- The real bound is a worst case. Typical errors are smaller, and errors along the contracting eigenvector shrink.
- Non-integral matrices need not expand every vector.

## 5. Cross-depth refinement

Refinement from depth k to k + 1 reuses the depth-k ΩSPECTRUM coefficients only for **projection-compatible** observables, that is, f_(k+1) mod 3^k = f_k ∘ reduction. Integer polynomials qualify; floor(a/3) does not.

- **What refinement preserves.** Refined coefficients keep their previous residues.
- **What refinement adds.**
  - Existing coefficients can acquire further ternary digits.
  - New coefficients can appear: some at higher n, and some whose residue was 0 at depth k.
- **Effect on storage.** Storage therefore grows even where the coefficient count barely changes.

## 6. Provenance, DERIVED and duplication

- Every derived quantity in the record enters the DERIVED table: source revision, quantity, original value, recompute, recomputed value, verdict.
- The ledger adapter enforces the structure. Recomputation by the reviewer remains a separate requirement.
- S1 prevents duplication: a statement already registered is reported as such, not filed as new.
- S1 does not establish novelty. The three readings stay distinct:
  - confirmed registration (read and confirmed);
  - association;
  - unresolved (no match, or an identifier only).

## 7. Proposed PenTOME placement

- **Placement D (Instrument Selection Logic):** S3, with the DISCOVER/EXPLOIT rule.
- **Placement C (PenTOME investigation, after Step 13):** S2–S6.
- **Placement E (PENTOME MATHEMATICAL TRACE):** S0, S7 and S8, with the four cost axes and the anchor decision.
- **The Companion:** the regime table of §4 and the cross-depth rule of §5.

Exact wording, numbering and release go through the established gates and the Originator's authorization.

## 8. Open items

- A stochastic noise model; the bounds here are worst case.
- Anchoring against an unknown constant bias, which return differences cannot see.
- A held-out sampling policy with a stated detection probability. The demonstration uses a fixed number of uniformly drawn states, and the full set where falsification must be certain.
- Serialised oracles. `execute` refuses `investigate` over JSON, because observations cannot be serialised in the receipt.
