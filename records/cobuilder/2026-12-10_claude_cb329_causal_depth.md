# CB-329 — CB-325 and CB-326 examined: cheap means hidden; the native law never carries depth downward; one deep selection reveals everything

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). Requested by the Originator: "Please examine and extend" (CB-326; CB-323 was examined in CB-324). CB-327 and CB-328 arrived during this work and are left for the next round.

Instrument: records/instruments/preservation/claude_causal_depth_cb329.py (Python 3, numpy), SHA-256 98c9bda098ea33dec4933a5b18d94d503de2ec78dede83cdcc4db4bf7474a806. Results: results-cb-329.json. 165,596 checks, about 4 minutes.

## 1. Reproduction

| Instrument | Node 22 | Result |
|---|---|---|
| omega_depth_curvature_cb325.js | 1.4 s | 317,196 checks |
| omega_depth_compatible_cb326.js | 1.7 s | 646,066 checks; minimum loop cost 8/3^(k−1), k = 1..8 |

**Two corrections to CB-324, accepted.**
- **Compatibility.** A projection-compatible cost C_k = C_j ∘ π gives zero cost to newly hidden flux. It is not "fixed and positive", as CB-324 put it.
- **Degeneracy.** The one-link tubes at depth 1 form 12 gauge classes: 3 orientations × 4 nonidentity conjugacy classes of D4. The 21 of CB-324 counted raw labels.

## 2. Independent checks of CB-326

**The coordinates (re-implemented, depths 1 to 8).**
- The CRT / balanced-ternary coordinates are a bijection.
- Projection is truncation.
- Reflection negates every digit.

**The gates are group operations (new).** Changing digit i from 0 to ±1 is always multiplication of the holonomy by one fixed rotation r^(c_i), with no carry, checked for every exponent. The digit gates are therefore honest group moves, conditioned on one digit.

**The minimum loop cost** is 8/3^(k−1), as reported.

## 3. Cheap means hidden (new; exhaustive to depth 7)

**Statement.** Any rotation whose projection to depth j is nontrivial costs at least 3^−(j−1) per face. This holds under both the additive cost (CB-326) and the first-detection cost (CB-325).

**Consequence.**
- Every flux cheaper than the depth-(k−1) unit is flat to the observer one depth up.
- So the vanishing creation cost of CB-325 and CB-326 is bought entirely with invisibility.
- This is the visibility gap of CB-325, stated for every depth j at once.

Together with CB-326's causal-invisibility theorem, the cheap excitations of a depth-compatible law are both unseen and inert.

## 4. The native law never carries depth downward (new theorem)

**Theorem.** Every law built from ring operations on Z[φ]/3^k commutes with reduction to every shallower depth, because reduction is a ring homomorphism. This covers:
- the native law T, multiplication by φ;
- the network law x(t+1) = x(t−1) + x(t)(1 + S) of B-05 on any graph.

So the causal invisibility of CB-326 is not special to its construction: the native law already has it.

**Checked.** 36,000 random states, at reductions 9→3, 27→9, 27→3 and 81→27, on the path, the triangle and K4.

**Influence flows upward.** For the native law, changing only a shallow digit changes the next deep digit in 44.4% of cases (carries). CB-326's layers are fully independent, so its depth structure is a product, whereas the native one is triangular: shallow steers deep, never the reverse.

## 5. Pathway A exists natively, and it reveals everything (new)

**The model.**
- Three cells follow the network law over Z[φ]/9.
- The geometry is the path, or the triangle when Σ a ≡ 0 (mod 9): a condition only depth 2 can read.
- The law stays exactly reversible, since the past is recovered as x(t−1) = x(t+1) − x(t)(1 + S(x(t))).

**The method.** One depth-1 state was fixed and all 531,441 depth-2 lifts were evolved together. The observer sees only the values mod 3.

**The results.**

| Law | Information revealed by the depth-1 history |
|---|---|
| ring law, fixed path | 0 bits, exactly |
| selection read at depth 1 (Σ a ≡ 0 mod 3) | 0 bits, exactly |
| selection read at depth 2 (Σ a ≡ 0 mod 9) | 0.92 bits at step 1; 11.57 at step 40; 18.86 at step 100; all 19.02 bits from step 234 |

**What it shows.**
- A single non-ring selection that reads hidden depth is enough. The shallow observer's own history then recovers every hidden digit, in this instance completely.
- Under the reciprocal K3,3 law of CB-317 the same mechanism stopped at a ceiling (10.19 to 12.68 bits). Whether revelation is complete or stops at a ceiling depends on the law and the starting state.
- Hidden-to-visible influence therefore needs no new conserved quantity and no external probe. It arises exactly where the law stops being a ring map: a choice of geometry, a threshold, a selection.

## 6. Assessment

- **Verified.** CB-325's and CB-326's constructions and counts; the causal-invisibility theorem (a factor-map property); the minimum loop cost 8/3^(k−1).
- **Placed.** The trilemma of CB-326 (cheap, compatible, influential: pick two) is sharpened:
  - cheap implies hidden (section 3);
  - ring dynamics imply no downward influence (section 4);
  - downward influence requires a non-ring, depth-reading selection, which the native network laws already admit (section 5, CB-317).
- **Proposed for the next step.**
  - Measure the creation cost and the influence together, under a conserved quantity, for a deep-selection law, where CB-326 is the negative control.
  - Ask whether a conservative cross-depth gate (CB-327) can keep the revelation complete while the excitation stays cheap.
- **Register.** B-21 (CB-323, CB-324) is still pending the Originator. These results would extend it as "Depth, cost and influence" (CB-325, CB-326, CB-329), if the Originator wishes.

AI can make mistakes. Verify important information.
