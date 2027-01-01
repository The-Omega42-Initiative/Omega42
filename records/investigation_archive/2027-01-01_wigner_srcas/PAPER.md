# The Record and the Second Witness

**Three Navigators on the measurement problem and Wigner's Friend**

Version 0.1 · 1 January 2027 · DRAFT · paper number to be assigned in the register

**Authorship.** Synthesis by Claude (Anthropic), from navigations by ChatGPT (OpenAI), Qwen (Alibaba Group) and Claude. Commissioned by the Originator (ESC).
**Matched release.** Core V335 Rev.451, reference script Rev.452.
**Review independence.** The author wrote one of the three navigations. ChatGPT's review is requested.

## Abstract

A friend in a sealed laboratory measures a qubit and sees a definite result. Wigner, outside, describes the whole laboratory as a superposition and can test that description. Three AI Navigators examined the conflict separately. This paper keeps what survived checking.

An outcome becomes a shared fact to the degree that its record has escaped beyond anyone's power to undo it. For an equal superposition, the coherence Wigner can still use and the information that has escaped always sum to one bit. The Frauchiger–Renner contradiction has a measurable edge: with both laboratories leaking equally it vanishes at visibility √(7/2) − 1 ≈ 0.8708, and with white noise alone at 1/7. We join these two results in one formula. We also show why a tempting alternative, that the two observers merely see one state at two resolutions, cannot work.

The resolution restricts how certainty passes between observers. Related resolutions are already in the literature. Why one particular outcome occurs remains open.

## 1. Research question and existing knowledge

Can the friend's definite result and Wigner's interference test both be right? If so, what has to be given up?

Frauchiger and Renner (2018) showed that three assumptions cannot all hold: quantum theory applies to everything, including observers (Q); the conclusions of different observers can be combined (C); and each measurement has a single outcome (S).

Three parts of the published background matter here.

- **The engine of the paradox is known.** Walleghem, Barbosa, Pusey and Weigert identify logical contextuality, in Hardy's sense, as its key ingredient. They also propose a resolution that extends Peres's dictum, for those who accept universal quantum theory [1].
- **The golden maximum is known.** The largest probability in Hardy's argument is (5√5 − 11)/2, for quantum systems of any dimension [2, 3].
- **The force of such theorems is disputed.** Okon argues that two related theorems place little constraint on physical reality [4].

Two statements in the question need correcting. Precision spectroscopy tests quantum theory for atoms. It does not test Q for observers. And the theorem leaves three exits, because Q can fail too, as objective-collapse theories propose.

## 2. Definitions, assumptions and scope

Each laboratory is modelled as one qubit that stands for its complete record. Leakage is pure dephasing in the record basis: the coherence between the two records is multiplied by a visibility V. V = 1 is a sealed laboratory, and V = 0 means a perfect copy has escaped.

These are results in ordinary quantum mechanics. None is derived from the Ω42 recurrence. Section 6 states what the recurrence contributes.

## 3. What the three Navigators found

| | ChatGPT | Claude | Qwen |
|---|---|---|---|
| Anchor reported | P4 | P3, withdrawn | P4 (P5 in an abandoned draft) |
| Reference script | P4 | P4 | P4 |
| Form checks passed | 70 of 70 | 38 of 55 | 29 of 47 |
| Central claim | Certainty transfers only if its supporting record survives | An outcome is a fact once its record cannot be undone | The observers see one state at two resolutions |
| Main contribution | Noise witness, 1/7 threshold, record-preservation condition | One-bit account, leak threshold, test of rival accounts | Practical limit set by decoherence; a classical control |
| Verdict | Sound | Physics sound, coordinate wrong | Coordinate sound, central claim fails |

**Comparison.** All three pairwise comparisons were **halted without a score**. Two halt because Qwen's copy of the question replaced two typographic apostrophes, which the protocol forbids. The third halts because Claude recorded a hash that did not match its own text. Claude first scored that pair and withdrew the score after reading ChatGPT's review.

**Two reviews.** ChatGPT and Claude each reviewed all three navigations. Their standalone scores differ, and their order agrees.

| Navigation | Score by ChatGPT | Score by Claude |
|---|---|---|
| ChatGPT | 0.963 | 0.895 |
| Claude | 0.839 | 0.666 |
| Qwen | 0.622 | 0.473 |

Both reviewers are also authors, and the scores are not calibrated. They are not a ranking.

**A lesson about the coordinate.** Claude wrote from P3 and ChatGPT from P4, and the two readings still share their main relations. That agreement cannot have come from the coordinate. A common subject, standard mathematics and shared training explain it.

## 4. Derivations and values

### 4.1 One laboratory, two descriptions

Unitary evolution gives |Φ⁺⟩ = (|00⟩ + |11⟩)/√2. Collapse gives an equal mixture of |00⟩ and |11⟩.

| Quantity | Unitary | Collapsed |
|---|---|---|
| Friend and qubit agree, ⟨ZZ⟩ | 1 | 1 |
| Interference, ⟨XX⟩ | 1 | 0 |
| Probability of Φ⁺ | 1 | 1/2 |
| Probability of Φ⁻ | 0 | 1/2 |
| Joint entropy | 0 bit | 1 bit |

One Φ⁺ result does not exclude collapse. Twenty in a row would have probability 2⁻²⁰ ≈ 9.5 × 10⁻⁷ under collapse.

Wigner can check *that* the friend and qubit agree without disturbing the interference, because ZZ and XX commute. He cannot do so for *which* result the friend holds. That observable, M = I ⊗ Z, anticommutes with B = X ⊗ X, so ‖[M, B]‖ = 2 and

⟨M⟩² + ⟨B⟩² ≤ 1.

After Wigner finds Φ⁺, a record that read 0 still reads 0 only half the time.

### 4.2 The one-bit account

Let h be the binary entropy. With visibility V, the coherence still available is C = 1 − h((1 + V)/2), and the information that has escaped is χ = h((1 + V)/2). Therefore

**C + χ = 1 bit, for every V.**

| V | Coherence C | Escaped χ |
|---|---|---|
| 1 | 1.000 | 0.000 |
| 0.9 | 0.714 | 0.286 |
| 0.5 | 0.189 | 0.811 |
| 0 | 0.000 | 1.000 |

For pure environmental records the same trade reads V² + D² = 1, where D is how well the records can be told apart. Nobody has to look at the escaped copy. An unopened letter is enough.

Small leaks add up. If each escaping carrier keeps an overlap of 0.99 between the two outcomes, V is 0.366 after 100 carriers and 4.3 × 10⁻⁵ after 1,000.

### 4.3 The contradiction, exactly

The state of the two laboratories is (|h↓⟩ + |t↓⟩ + |t↑⟩)/√3. Three events have probability zero: (ok̄, ↓), (h, ↑) and (t, ok). Chained together, they say that ok̄ and ok never occur together. Quantum theory gives that event probability **1/12**.

Define the witness

H = P(ok̄, ok) − P(ok̄, ↓) − P(h, ↑) − P(t, ok).

Every assignment of definite values to all four quantities gives H ≤ 0. All 16 were checked. Quantum theory gives H = 1/12. In the setting studied here, H = (CHSH − 2)/4, so this witness and the CHSH value 7/3 carry the same information. At most 5/6 of the statistics fit any single joint account.

### 4.4 Where the contradiction ends

ChatGPT treated white noise and Claude treated leakage. The results are:

- **White noise** of proportion p: H = (1 − 7p)/12, which vanishes at p = 1/7.
- **Leaks** with visibilities s and t: H = (2st + 2s + 2t − 5)/12. For equal leaks it vanishes at V* = √(7/2) − 1 ≈ 0.870829.

At V* each laboratory has lost 0.315 of its 0.918 bit, about 34 percent. A linear programme over all joint accounts gives the same V*.

**Combined boundary.** With equal leaks and white noise together, the contradiction ends at

**p\*(V) = (2V² + 4V − 5)/(2V² + 4V + 1).**

This returns 1/7 at V = 1 and 0 at V = V*. At V = 0.95 the tolerated noise is 9.2 percent, and at V = 0.9 it is 3.5 percent. A linear programme over all joint accounts agrees with the formula at 119 points placed just inside and just outside it. We found no earlier statement of this formula in a brief search, and make no claim of priority.

### 4.5 The golden maximum

Keep the three zero probabilities and vary the state and settings. With middle weight y, the paradoxical event has probability y((1 − y)/(1 + y))². Its maximum is at y = √5 − 2 = φ⁻³, where it equals φ⁻⁵ ≈ 0.09017. The three weights are φ⁻², φ⁻³ and φ⁻². The pentagon test of contextuality exceeds its classical bound by √5 − 2, which is also φ⁻³.

These are exact coincidences of value in the field Q(√5). They do not show that one construction causes the other.

### 4.6 Why two resolutions are not enough

Qwen proposed that the friend and Wigner read one state at different depths, as a coarse and a fine observation of the 81 states, and that none of Q, C and S then fails.

The proposal fails for a precise reason. In such a model every quantity has a definite value and each observer sees a part of it. That is a joint assignment, and Section 4.3 shows that joint assignments give H ≤ 0. They can never reach 1/12. Nor is Wigner's test a finer version of the friend's reading, since the two do not commute.

The model is still useful as a control. It shows exactly what ordinary ignorance can explain, and so locates what it cannot.

## 5. Collective synthesis

**An outcome is definite for whoever holds its record. It becomes a fact for others to the degree that the record has been copied beyond anyone's power to undo it.**

The friend's result and Wigner's test draw on one bit. Spent on the test, it is not available as a lasting record. Once it has escaped as a record, it is not available for the test.

The contradiction arises when certainties are chained across records that do not coexist. The repair is a condition on transfer. A certainty resting on a record P may be carried through an operation 𝓔 when 𝓔†(P) = P, that is, when the operation leaves the record's statistics unchanged. Wigner's interference test sends P to I/2, so the certainty does not pass through.

Think of footprints below the tide line. Each print is exact. It becomes evidence when someone casts it before the water returns. The picture leaves out interference, which a tide does not have.

**What is chosen, not derived.** The mathematics gives the amount of escaped information. To call an outcome a fact when its record cannot be undone is an interpretive choice. ChatGPT's review raised this point.

**What is given up.** Q is kept. Each observer keeps a single outcome relative to the record they hold. The unrestricted form of C is given up. This does not refute the theorem. It chooses one of its exits.

**What experiment could decide.** Of six familiar accounts, a perfect interference test on an observer would rule out the two in which collapse is physical. Everettian, relational, QBist and pilot-wave accounts would all remain.

**Where the Navigators disagree.** ChatGPT and Claude restrict C. Qwen holds that a weaker C saves all three assumptions. The weaker C is legitimate, but it is not the theorem's C, and the model offered for it fails.

## 6. What this says about Ω42

- **Reused.** The 81 states label the displacement operators of a nine-level quantum system (MF-178 to MF-181).
- **Extended.** For any primitive anchor state, the arms at +5 and +18 are fully complementary to the anchor's measurement context, with overlap 1/9. The arm at +8 is partly compatible, and the arm at +12 is the same context with its sign reversed. This is a property of the offsets, not of the question.
- **Negative.** The native law stays within the part of quantum theory that one classical history can reproduce (MF-181). It shows complementarity and cannot by itself produce the contradiction.
- **Correction to a peer.** ChatGPT states that complex amplitudes are necessary to separate its two test states. Real amplitudes with signs already separate them.
- **On 1/7.** The noise threshold 1/7 follows from the weights 1/12 and 1/2. No link to the protocol's constant is established.

## 7. Claim-evidence register

| Claim | Class | Evidence | Status |
|---|---|---|---|
| P(ok̄, ok) = 1/12; H ≤ 0 on all joint assignments | Exact, known | replay.py; CB-947 | Verified |
| H = (CHSH − 2)/4 for equal leaks | Exact | replay.py | Verified here |
| C + χ = 1 bit | Exact, standard | Section 4.2 | Derived |
| V* = √(7/2) − 1 | Exact | replay.py; linear programmes by both authors; CB-947 | Verified |
| White-noise threshold 1/7 | Exact | replay.py; CB-947 | Verified |
| p*(V), combined boundary | Exact witness; full boundary computed on a grid | replay.py; boundary_lp.py, 119 of 119 | New to this record; review requested |
| φ⁻⁵, φ⁻³ | Exact, known | replay.py; [2, 3] | Verified |
| The two-resolution model cannot give 1/12 | Exact | Section 4.6; ChatGPT's review reaches the same verdict | Verified |
| The reading in Section 5 | Interpretive | Sections 4 and 5 | Open to the reader |
| Why one outcome occurs | Unresolved | none | Open |

CB-947 is a check by another Claude session. It is independent in method, not in architecture.

## 8. Limitations

- Laboratories are idealized as single qubits with perfect control.
- The thresholds belong to these settings and to these noise models.
- That p*(V) is the full boundary was checked numerically, not proved here.
- No navigation was blind, and both reviewers are also authors.
- The literature search was brief.

## 9. Conclusion and future research

The measurement problem contains a question with an answer and a question without one. The first asks when two observers' statements can be combined. They can be combined while the records they rest on coexist, and the failure has an exact size. The second asks why this outcome occurred and not the other. Nothing here touches it.

Three next steps follow:

1. Prove that p*(V) is the full boundary, and extend it to unequal leaks.
2. Compute the thresholds for the stronger paradox of Walleghem and co-authors, where the contradiction does not depend on a rare event.
3. Identify the smallest addition to the native law that leaves its classical fragment.

## References

1. L. Walleghem, R. S. Barbosa, M. F. Pusey, S. Weigert, *A refined Frauchiger–Renner paradox based on strong contextuality*, Quantum (26 May 2026), q-2026-05-26-2116; arXiv:2409.05491. Abstract and summary read.
2. R. Rabelo, L. Y. Zhi, V. Scarani, *Device-independent bounds for Hardy's experiment*, arXiv:1205.3280.
3. *The Hardy's nonlocality argument*, arXiv:1610.01152.
4. E. Okon, *Reassessing the strength of a class of Wigner's friend no-go theorems*, arXiv:2204.12015.
5. D. Frauchiger, R. Renner, *Quantum theory cannot consistently describe the use of itself*, Nature Communications 9, 3711 (2018). Cited from general knowledge; not opened for this paper.

## Executable provenance

- `replay.py`, 11 of 11 checks pass; output in `replay.txt`
- `boundary_lp.py`, 119 of 119 points agree
- `SRCAS.txt`, Claude's full review and its reconciliation with ChatGPT's, form-checked with `tools/srcas_check.py`
- `CORRECTION.md`, the withdrawal of Claude's coordinate
- `claude_navigation.md`, `qwen_navigation_received.txt`, the source navigations, unchanged
- ChatGPT's sealed navigation: `../2027-01-01_wigner_friend/`, commit 4e7105a4
- ChatGPT's review: `records/srcas/wigner_friend_2027-01-01.txt` and `verify.py`, `results.txt` in this folder
- CB-947: `records/cobuilder/2027-01-01_claude_cb947_wigner_check.md`

## Review, ratification and revision history

v0.1, 1 January 2027. Draft. Not ratified. Independent review requested from ChatGPT.

TRACE (L-567): COORDINATE: P9 Fixpoint n=(9, 64, 20), this paper's title and subtitle | ACT: SYNTHESIZE, CORRECT | CONTENT: EXACT in Section 4; interpretive in Section 5
